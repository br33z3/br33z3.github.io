---
title: "ZQAgent Backdoor: What ARTEX Left on a Linux Server"
short_title: "ZQAgent Backdoor"
description: "The ZQAgent backdoor was planted by the ARTEX AI framework on a Belgian Linux server, NVISO says. How it hides as dbus-daemon, persists, and how to hunt it."
date: 2026-11-30
order: 124
image: /assets/images/experimental/zqagent-linux-backdoor-artex-fog0003.png
image_alt: "ZQAgent backdoor found on a Linux server after an ARTEX AI framework intrusion"
tags: [ZQAgent, Linux malware, ARTEX, FOG0003, NVISO, threat hunting, threat intelligence]
tldr:
  - "ZQAgent is a Linux backdoor that NVISO found during an incident response case in Belgium, published on 23 November 2026. NVISO says the ARTEX AI framework deployed it to give the operator persistent access."
  - "It runs from an anonymous in-memory file, disguises its command line as dbus-daemon, time-stomps its files, and persists twice: through a systemd service called 'Device event journal daemon' and a cron @reboot entry."
  - "NVISO currently associates its infrastructure with a cluster it calls FOG0003. Team Cymru data suggests the same backdoor was likely used against government and human-rights organisations in Asia; that part is not confirmed compromise."
  - "Hunt for processes whose executable is /memfd:a (deleted), dbus-daemon processes not backed by the real binary, new systemd units and cron @reboot lines. NVISO published three YARA rules and ten indicators."
faq:
  - q: "What is the ZQAgent backdoor?"
    a: "ZQAgent is a Linux backdoor documented by NVISO on 23 November 2026. It gives an operator remote command execution, file operations, process control and TCP and UDP tunnelling, and it was found on a compromised server in Belgium."
  - q: "Is ZQAgent part of ARTEX?"
    a: "No. ARTEX is an AI-driven offensive framework, and NVISO says ARTEX deployed ZQAgent onto the server. NVISO believes this was the result of operator-specific instructions rather than a default ARTEX behaviour."
  - q: "Who is FOG0003?"
    a: "FOG0003 is the label NVISO uses for the activity cluster it currently associates with ZQAgent's command-and-control infrastructure. NVISO does not tie it to a named country or to other ARTEX operators such as VAPOR PANDA."
  - q: "How does ZQAgent hide on Linux?"
    a: "It copies itself into an anonymous memory file so the process executable shows as /memfd:a (deleted), spoofs its command line to look like a dbus-daemon session bus, and time-stomps the files it stages on disk."
  - q: "How does ZQAgent persist after a reboot?"
    a: "It installs a systemd service described as 'Device event journal daemon' that restarts every 30 seconds if it stops, and it adds a cron @reboot entry. For non-root users it uses a user systemd unit and enables lingering so the service survives logout."
  - q: "How can I detect ZQAgent?"
    a: "Look for processes whose exe link points to /memfd:a (deleted), processes named dbus-daemon that are not backed by /usr/bin/dbus-daemon, unexpected systemd units and @reboot cron lines, and traffic to the C2 indicators NVISO published. NVISO also released three YARA rules."
  - q: "Which organisations were targeted by ZQAgent?"
    a: "NVISO confirmed one intrusion in Belgium. Similar samples were reported from Taiwan, and NVISO says Team Cymru network data suggests likely use against government and human-rights organisations in Asia, which is suspected targeting rather than confirmed compromise."
  - q: "How do you remove ZQAgent from a server?"
    a: "Isolate the host, kill the memfd-backed process, delete the systemd unit, the cron entry and the copied binary, then find and close the initial access route and rotate every credential and SSH key on or reachable from the host. Rebuilding from a clean image is the safer option."
---

Until now, the public cases of attackers using the ARTEX AI framework looked noisy and short-lived: fast bursts of commands, then known tools or web shells. On a Linux server in Belgium, ARTEX left something quieter behind, a custom backdoor built to survive reboots and pass as a system daemon.

The ZQAgent backdoor is a Linux implant that NVISO's incident responders found on a compromised server in Belgium and published on 23 November 2026; NVISO says ARTEX deployed it to give the operator long-term access, and it currently links the backdoor's infrastructure to an activity cluster it tracks as FOG0003. The backdoor runs from memory, poses as dbus-daemon and installs two separate persistence mechanisms.

This article explains what ZQAgent does, how it fits next to earlier ARTEX cases, and the exact host and network signals defenders can hunt for today.

* TOC
{:toc}

## What is the ZQAgent backdoor?

ZQAgent is a stealthy remote-access backdoor for Linux. A backdoor is a program that gives an attacker a hidden way back into a system without going through normal authentication.

NVISO researcher Maxime Thiebaut of the NVISO CSIRT described it in a blog post titled "ARTEX leads to persistent ZQAgent backdoor", with a German version co-authored by Kilian Neumair. NVISO says the name comes from ARTEX artifacts found with it.

According to NVISO, ZQAgent offers arbitrary command execution, file system operations and network tunnelling. NVISO's opcode table lists more than 30 operator commands, from directory listing and file reads to process control and shell sessions.

<figure>
  <img src="/assets/images/experimental/zqagent-linux-backdoor-artex-fog0003-key-numbers.svg" alt="Four headline figures on ZQAgent: over 30 commands, two persistence paths, 30 second restart, three YARA rules" width="1200" height="675" loading="lazy">
  <figcaption>ZQAgent is small in footprint but built for staying power. Data: NVISO.</figcaption>
</figure>

### What is ARTEX, briefly?

ARTEX is an autonomous, multi-agent offensive framework driven by large language models. Google Threat Intelligence Group (GTIG) describes it as an LLM pentesting and command-and-control platform written in Go with a web console, whose original repository was removed in October 2026.

This site has covered the framework itself in [why ARTEX is so popular with attackers](/experimental/artex-framework-why-so-popular/) and Microsoft's view in [the ARTEX detection guide](/experimental/artex-detection-microsoft-hunting-guide/). ZQAgent is a separate program that ARTEX put onto the server.

## Why does ZQAgent matter?

NVISO's key point is about behaviour, not code. It says a persistent backdoor is a deviation from the autonomous way LLM-driven tools currently operate, and it believes ZQAgent was deployed because of operator-specific instructions.

In other words, someone told the AI framework to plant long-term access. NVISO says it is concerned this points to a shift, and expects ransomware and espionage operators to adopt LLM tooling in the same way.

Other vendors have described ARTEX intrusions as fast and loud. GTIG reported command bursts of roughly 2 to 25 seconds and says ARTEX trades stealth for speed. ZQAgent is the opposite: built to blend in and stay.

## How did NVISO find it?

NVISO found ZQAgent on a compromised Linux server during an incident response engagement in Belgium. The post calls it a recent engagement but gives no intrusion dates, dwell time or detection trigger.

The initial access vector for this case is not described. NVISO notes in general terms that LLM-driven intrusions often start with exploitation or compromised credentials and then abuse misconfigurations and leftover credentials. Threadlinqs, which summarised the report, also flags that the entry point is not stated.

After the engagement, NVISO says it confirmed that all known samples, including public ones on VirusTotal, used the same command-and-control (C2) server. A C2 server is the machine an attacker uses to send commands to infected hosts.

## How does ZQAgent work?

The backdoor follows a clear sequence from staging to persistence to C2. Each step is designed to make the process look like part of a normal Linux system.

<figure>
  <img src="/assets/images/experimental/zqagent-linux-backdoor-artex-fog0003-infection-chain.svg" alt="Six-stage diagram of ZQAgent staging, memfd execution, dbus-daemon spoofing, systemd, cron and C2" width="1200" height="675" loading="lazy">
  <figcaption>Every stage borrows the name or shape of a legitimate Linux component. Data: NVISO.</figcaption>
</figure>

### Staging and time-stomping

NVISO says ZQAgent was initially seen at `/tmp/zqa/systemd-timesyncd`, a name that imitates the real time-sync service. All staged artifacts were time-stomped, which means their file timestamps were changed so they do not stand out in a timeline.

### Running from memory

ZQAgent copies itself into an anonymous memory file using memfd. A memfd is a Linux feature that creates a file that exists only in RAM. The running process then points to `/memfd:a (deleted)` instead of a file on disk, and restarts as a detached process.

This matters for responders. A file-based scan of the disk will not find the running copy, and the process link to its executable looks deleted.

### Posing as dbus-daemon

The process rewrites its command line to imitate a session D-Bus daemon. D-Bus is the message bus most Linux desktops and many servers use for inter-process communication, so a dbus-daemon process looks routine in a process list.

NVISO notes the disguised process is not linked to the real dbus-daemon executable. That mismatch is the core of most detection logic for this backdoor.

### Commands and tunnelling

The operator can change directories, list, move, rename and delete files, read the first 2,048 bytes of a file, create directories and check the user context. It can also list, kill and launch processes, including memory-only processes.

For network access, ZQAgent manages blocking and non-blocking TCP and UDP connections. That lets the operator use the server as a relay into the internal network, a technique known as protocol tunnelling. It can also open an interactive shell with `/bin/bash`, falling back to `/bin/sh`.

### C2 traffic and configuration

NVISO says the configuration is encrypted and only decrypted when used. C2 messages travel as plain HTTP/1.1 requests built from a fixed template, with several layers of encryption inside, including ChaCha20 variants.

## How does ZQAgent persist?

ZQAgent can install two independent persistence mechanisms, and an operator command can enable, disable or check them. Removing only one leaves the other in place.

### The systemd service

As root, ZQAgent copies itself to `/usr/lib/systemd/` under an attacker-chosen name and writes a unit file to `/etc/systemd/system/`. The unit's description reads "Device event journal daemon", it restarts every 30 seconds if stopped, and its output is discarded.

As a normal user, it uses `$HOME/.local/share/` for the binary and a user unit under `$HOME/.config/systemd/user/`. It then runs `loginctl enable-linger` so the user service keeps running after the user logs out.

### The cron entry

As root, it writes a file to `/etc/cron.d/` with an `@reboot` line that launches the binary and discards output. Non-root users get the same entry added to their personal crontab.

## Who is behind ZQAgent, and who is affected?

NVISO's wording is careful: it currently associates the C2 infrastructure with FOG0003. NVISO does not name a country or link FOG0003 to other ARTEX operators. Threadlinqs points out that NVISO does not tie FOG0003 to VAPOR PANDA.

The confirmed victim count is one: the Belgian server NVISO investigated. Similar samples were reported from Taiwan, but Mallory, which aggregated the story, notes that sample uploads alone do not prove victims there.

NVISO also says network data from Team Cymru suggests FOG0003 likely used ZQAgent in Asia against government and human-rights organisations. Treat this as suspected targeting. Neither NVISO nor the trackers we read published a count of compromised organisations.

### How to check your exposure

You are in scope if you run internet-facing Linux servers, especially ones that have been probed by AI-driven tools or that hold reusable credentials. Check your logs and DNS for the C2 indicators below, then run the host hunts in the detection section.

## How does ZQAgent compare with earlier ARTEX cases?

Each vendor that has published on ARTEX has seen a different kind of follow-on access. The differences help explain why NVISO treats ZQAgent as new.

<figure>
  <img src="/assets/images/experimental/zqagent-linux-backdoor-artex-fog0003-timeline.svg" alt="Timeline of ARTEX reports from CrowdStrike, Google GTIG and NVISO between October and November 2026" width="1200" height="675" loading="lazy">
  <figcaption>ZQAgent is the first public ARTEX case built around a custom Linux implant. Data: CrowdStrike, Google GTIG, NVISO, Spectrum.</figcaption>
</figure>

| Report | Date | Actor label | What kept access | Scale reported |
|---|---|---|---|---|
| CrowdStrike, VAPOR PANDA | 29 Oct 2026 | VAPOR PANDA (China-nexus) | BLOODALCHEMY backdoor after ARTEX | 200+ organisations targeted, post-exploitation at 9 |
| Google GTIG, ARTEX and Friends | 31 Oct 2026 | Several, incl. UNC7228 | ARTEX itself: SSH keys, new admin accounts, JSP web shells, cloud jump hosts | Multiple incident response cases |
| NVISO, ZQAgent | 23 Nov 2026 | FOG0003 (unattributed) | Custom ZQAgent Linux backdoor, systemd plus cron | 1 confirmed intrusion |

The CrowdStrike case is covered in detail in [VAPOR PANDA's 200-target ARTEX campaign](/experimental/vapor-panda-artex-ai-agents-200-organisations/), and cloud-side ARTEX activity in [the Kubernetes AI agent attacks article](/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks/).

### What is actually different here?

In the CrowdStrike case, persistence came from an older, known backdoor. In the GTIG cases, ARTEX itself created persistence, but with common tools like SSH keys and web shells. ZQAgent is a purpose-built implant with in-memory execution and process masquerading.

The sources do not agree on everything. GTIG lists persistence as an ARTEX capability, while NVISO calls a persistent backdoor a deviation for LLM tools. The two statements can both hold: SSH keys and accounts are routine, a stealth implant is not.

## How do you detect ZQAgent?

Detection works best on Linux process telemetry, because the binary hides in memory and borrows legitimate names. auditd is the Linux kernel's audit system, and it can record every program execution with the real executable path.

<figure>
  <img src="/assets/images/experimental/zqagent-linux-backdoor-artex-fog0003-hunting-layers.svg" alt="Five hunting layers for ZQAgent: process exe, name mismatch, systemd units, cron entries and network logs" width="1200" height="675" loading="lazy">
  <figcaption>No single signal is enough; the name mismatch plus a new unit is the strongest pairing. Based on NVISO, Threadlinqs and Spectrum guidance.</figcaption>
</figure>

### Host signals

- **Memory-backed executables:** processes whose `/proc/<pid>/exe` link resolves to `/memfd:a (deleted)`. Threadlinqs warns that runc, containerd and some browsers also use memfd, so expect false positives.
- **dbus-daemon impostors:** a process whose name or command line is dbus-daemon while its executable is not `/usr/bin/dbus-daemon`.
- **Systemd units:** new units with the description "Device event journal daemon", `Restart=always` and output sent to null, in system or user unit folders.
- **Cron:** new files in `/etc/cron.d/` or crontab lines with `@reboot` pointing into `/usr/lib/systemd/` or `.local/share`.
- **Staging:** anything under `/tmp/zqa/`, and binaries in `/usr/lib/systemd/` that no package owns.

### Log sources

Spectrum's write-up lists the useful log sources: auditd execve records with the exe field, EDR process and file events, the systemd journal, firewall and proxy logs, and DNS. NVISO published three YARA rules, one for the binary and two for the unit and cron files.

### Indicators published by NVISO

NVISO's table has ten entries. Two network indicators are the C2 IP address `37.122.150[.]15` and the domain `bloonspace[.]com`. One SHA-256 is `c5d1358ece7dff7834507a29f59fdc35a1a2afa3045ae8d754fb497f6f999296`. Use the [NVISO post](https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/) for the full list and YARA rules. Spectrum marks the indicators hunt-only because infrastructure may rotate.

### MITRE ATT&CK techniques

NVISO's YARA metadata tags T1071.001 (web protocols), T1543.002 (systemd service) and T1053.003 (cron). Threadlinqs and Spectrum add T1620 (reflective code loading), T1036.005 (match legitimate name), T1070.006 (timestomp), T1573.001 (symmetric cryptography), T1572 (protocol tunnelling) and T1059.004 (Unix shell). The broader signals of AI-driven intrusions are covered in [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## How do you mitigate and remove it?

1. **Block and search for the C2 indicators** in firewall, proxy and DNS logs, going back as far as your retention allows.
2. **Hunt every internet-facing Linux host** for memfd executables, dbus-daemon name mismatches, new systemd units and @reboot cron entries.
3. **Isolate any hit before cleaning it.** NVISO describes containment as isolating the initial access route first, then revoking compromised and staged credentials, then removing artifacts.
4. **Remove both persistence paths,** the unit file and the cron entry, plus the copied binary and any user linger setting. Rebuilding from a clean image is safer than manual cleanup.
5. **Rotate credentials** on and reachable from the host: SSH keys, service accounts, API tokens and cloud keys. Spectrum notes that credential rotation and reboot are what evict agentic intrusions.
6. **Shrink the exposed surface.** NVISO recommends more segmentation, mandatory asset telemetry and external attack-surface management, and much faster response times.
7. **Collect Linux process telemetry by default.** Without auditd or EDR exe fields, the memfd and masquerading signals are invisible. Linux EDR blind spots are covered in [the io_uring EDR evasion article](/experimental/io-uring-edr-evasion-linux-blind-spot/).

## What is still unknown?

- **Initial access:** NVISO does not say how the attacker got onto the Belgian server.
- **Dwell time and data loss:** no dates or impact are published for the intrusion.
- **Who FOG0003 is:** the cluster is unattributed, and its link to other ARTEX users is not established.
- **Scope in Asia:** the government and human-rights targeting rests on network data that suggests, not confirms, compromise.
- **Who wrote ZQAgent:** NVISO's text does not say whether ARTEX generated the backdoor or the operator supplied a pre-built binary.
- **Counts differ between trackers:** Threadlinqs lists 17 indicators behind a partial paywall while NVISO's own table has 10.

## The bottom line

ZQAgent shows an AI-driven intrusion ending the old-fashioned way: with a quiet, custom implant built to outlive the noisy part of the attack. Defenders who only hunt for ARTEX's fast bursts will miss it. The reliable signals are on the Linux host: a memfd process wearing a dbus-daemon name, a new journal-sounding service, and a cron line that runs at boot.

## Sources

- [NVISO: ARTEX leads to persistent ZQAgent backdoor, by Maxime Thiebaut (23 November 2026)](https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/)
- [Threadlinqs: ARTEX leads to persistent ZQAgent backdoor (FOG0003) (23 November 2026)](https://intel.threadlinqs.com/threat/TL-2026-6710)
- [Spectrum Security: FOG0003 ZQAgent Linux backdoor (24 November 2026)](https://www.spectrum.security/threats/fog0003-zqagent-linux-backdoor)
- [Mallory: ARTEX framework deploys ZQAgent backdoor (24 November 2026)](https://mallory.ai/stories/01a20de1-8533-7742-a12c-9a1123d22ab2)
- [CrowdStrike: VAPOR PANDA uses ARTEX to scale global campaign (29 October 2026)](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)
- [Google Threat Intelligence Group: ARTEX and friends enter agentic offensive frameworks (31 October 2026)](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)
- [Cyware Weekly Threat Intelligence, 21 to 27 November 2026](https://www.cyware.com/resources/threat-briefings/weekly-threat-briefing/cyware-weekly-threat-intelligence-november-27-2026)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
