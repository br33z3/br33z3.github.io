---
title: "TSGA Backdoor: Check Point Gateways Hacked, ESXi Wiped"
short_title: "TSGA Backdoor"
description: "The TSGA backdoor was planted on Check Point gateways via PHP2Shell and a root bug, then a wiper hit ESXi. What Check Point found and how to hunt for it."
date: 2026-11-30
order: 135
image: /assets/images/experimental/tsga-backdoor-check-point-gateways-php2shell-wiper.png
image_alt: "TSGA backdoor on a Check Point gateway leading to a wiped VMware ESXi host"
tags: [TSGA backdoor, Check Point, PHP2Shell, CVE-2026-123039, PhiliKit, VMware ESXi, wiper malware]
tldr:
  - "Check Point Research says attackers used PHP2Shell against unpatched Mobile Access portals on Check Point gateways from late October 2026, then took root with a new local bug, CVE-2026-123039."
  - "On compromised gateways they installed TSGA, a Linux backdoor with Check Point-specific features such as config theft and firewall log tampering, plus an embedded proxy called TSProxy."
  - "In at least one Israeli victim the attackers moved over SSH to a VMware ESXi host and ran destroy_v6, a wiper that zero-fills and deletes files and leaves a Hebrew political note."
  - "Check Point links TSGA to the PhiliKit malware family but says it cannot attribute the operation with high confidence. Patch with the November Jumbo Hotfix and check /var/log/dynamicCli.log."
faq:
  - q: "What is the TSGA backdoor?"
    a: "TSGA is a Linux backdoor that Check Point Research found on compromised Check Point Security Gateways in late 2026. It runs as a process named slot_CPconfigdaemon and offers encrypted remote access, configuration theft, process injection and tampering with binary firewall logs."
  - q: "What is CVE-2026-123039?"
    a: "CVE-2026-123039 is a local privilege escalation in the Gaia DynamicCLI service, rated CVSS 7.8. The root-owned dynamic_server process accepted commands over a world-writable local socket without checking who sent them, so any local user could run commands as root."
  - q: "Which Check Point versions are affected by CVE-2026-123039?"
    a: "Check Point's advisory sk1000362 lists R82.20, R82.10, R82, R81.20, R81.10 and R81. Fixes ship in Jumbo Hotfix takes for R82.20, R82.10, R82 and R81.20; R81.10 and R81 are end of support and have no listed fix."
  - q: "How did attackers get into the Check Point gateways?"
    a: "Check Point Research says initial access came through PHP2Shell exploitation of internet-facing Mobile Access portals, associated with CVE-2026-109618 and CVE-2026-109619. The attackers then used CVE-2026-123039 to move from the portal service account to root."
  - q: "What does the destroy_v6 wiper do?"
    a: "destroy_v6 is a Linux wiper that walks a target directory, overwrites each file with zeros and deletes it, regardless of extension. A fast mode skips the overwrite. It drops a note called DREAM_ANNEXATION.txt that rejects ransom negotiation."
  - q: "Who is behind the TSGA backdoor attacks?"
    a: "Nobody has been named with confidence. Check Point links TSGA to the PhiliKit family, which ESET associated with the China-nexus group UNC5221, but says the evidence does not allow a high-confidence assessment and lists a false flag as one possibility."
  - q: "How do I check whether my Check Point gateway was compromised?"
    a: "Look for PHP session files containing the upload_progress_pwn marker, unexpected CPconfigdaemon processes or files, zz*.tpl files in the portal template directory, unusual entries in /var/log/dynamicCli.log, gaps in firewall logs and SSH from the gateway to ESXi hosts."
  - q: "Is CVE-2026-123039 in the CISA KEV catalog?"
    a: "The Hacker News reported that CISA added CVE-2026-123039 to its Known Exploited Vulnerabilities catalog on 13 November 2026 with a 16 November federal deadline. Check Point itself says it saw active exploitation against about two dozen customers."
---

A firewall was the way in, and a VMware host was the casualty. Check Point Research says attackers broke into unpatched Check Point gateways through their VPN portals, took root, planted a backdoor called TSGA and, at one Israeli victim, wiped a VMware ESXi server behind the firewall.

In short: the TSGA backdoor is a Linux implant built for Check Point gateways, installed after PHP2Shell exploitation of Mobile Access portals and a root bug tracked as CVE-2026-123039. Check Point links it to the PhiliKit malware family but will not attribute the attacks with confidence. Anyone running an internet-facing Mobile Access portal should patch and hunt now.

* TOC
{:toc}

## What happened to Check Point gateways?

On 12 November 2026 Check Point Research published an analysis of attacks against its own customers' Security Gateways. The attackers targeted gateways with the Mobile Access portal enabled, the web front end that gives remote users browser-based VPN access.

According to the report, activity from one IP address began in late October, about a week after a security fix became available. The first wave on 30 October hit Israeli organisations, some of which suffered destructive activity. A second wave on 2 November returned to some of the same Israeli targets and spread to organisations in several countries and sectors, with no destruction seen.

Check Point says neither wave showed a clear sector preference, which points to opportunistic scanning for vulnerable portals rather than a hand-picked target list.

### Why it matters now

A perimeter firewall sees all traffic, holds VPN and network configuration, and is often trusted by internal systems. An attacker with root on it can read that configuration, hide in it and use it as a launch point inward. That is exactly what Check Point describes here.

## What is PHP2Shell and how was it used?

PHP2Shell is the name for two critical PHP memory-handling bugs, CVE-2026-109618 and CVE-2026-109619, that PHP fixed on 21 October 2026. CISA added both to its Known Exploited Vulnerabilities (KEV) catalog on 26 October, according to BleepingComputer, which also cites Amazon threat intelligence saying exploitation started four days before PHP's patches.

The Mobile Access portal runs on PHP, so it inherited the problem. Check Point Research says the activity it saw is consistent with PHP2Shell, and that early signs were PHP session files carrying an upload_progress_pwn marker in the portal's temporary directory, alongside hundreds of Apache and PHP worker crashes in the same window.

The same PHP bugs were chained with a Linux kernel flaw against Palo Alto firewalls in the same weeks, as covered in our article on [Fragnesia and PAN-OS root access](/experimental/fragnesia-cve-2026-46300-pan-os-firewall-root/). A follow-on PHP session bug is explained in our [phpAfterShell write-up](/experimental/phpaftershell-cve-2026-126714-php-session-rce/).

## How did the attack work, step by step?

Check Point's report lays out a full chain from the internet-facing portal to a wiped hypervisor. The steps below are a conceptual summary for defenders, not a recipe.

<figure>
  <img src="/assets/images/experimental/tsga-backdoor-check-point-gateways-php2shell-wiper-attack-chain.svg" alt="Seven-stage attack chain from the Mobile Access portal to a wiped VMware ESXi host." width="1200" height="675" loading="lazy">
  <figcaption>Each stage used something already present on the gateway or the network, until the final wiper. Data: Check Point Research.</figcaption>
</figure>

### 1. Initial access through the portal

The attackers exploited PHP2Shell on the Mobile Access portal and gained code execution as the portal's service account. That account is not root, so they needed a second bug.

### 2. Web shells in the template folder

They wrote PHP web shells named zz*.tpl into the portal's login-page template directory. A web shell is a small script on a web server that lets an attacker run commands through ordinary HTTP requests. Check Point says each started as a minimal command shell and was later replaced by a fuller one protected by a hardcoded key, able to run commands, evaluate PHP and upload files.

### 3. Root through CVE-2026-123039

Next came CVE-2026-123039, a local privilege escalation in the Gaia DynamicCLI service. Gaia is the operating system on Check Point appliances. Check Point's advisory sk1000362 explains that a root process called dynamic_server listened on a local socket that any user could write to, and ran whatever command it received as root. With a foothold as the portal account, that was enough.

### 4. TSGA and TSProxy

With root, the attackers launched TSGA from /tmp and the implant relocated itself to a boot persistence location, running as slot_CPconfigdaemon. It also dropped TSProxy as /lib/libcpfwcommon.so. Both are described in detail below.

### 5. Internal discovery with gogo

They then ran gogo, an open-source network scanner, from the gateway to map internal hosts and services. Check Point notes that CISA advisory AA25-022A has previously reported gogo in intrusions.

### 6. SSH to VMware ESXi

From the gateway, they connected over SSH to a VMware ESXi host, authenticating with the vpxuser account, a built-in ESXi service account named in Check Point's report. The gateway had become a trusted jump host into the virtualisation layer.

### 7. The wiper

Finally they staged and ran destroy_v6 on the ESXi host. The report says it left a politically themed note called DREAM_ANNEXATION.txt in each directory it processed.

## What is the TSGA backdoor?

TSGA is a Linux backdoor written for Check Point gateways. Check Point describes it as a passive implant, meaning it waits for the operator to connect rather than calling out on a schedule.

### TSGA capabilities

According to Check Point Research, TSGA offers:

- encrypted, authenticated remote access over TCP port 11072 and a local Unix socket at /tmp/.p_sock;
- an interactive shell, arbitrary command execution and running Python or Perl scripts;
- file transfer to paths the operator chooses;
- theft of selected or complete appliance configuration;
- persistence designed to survive backups and snapshots;
- process injection and tampering with binary firewall logs.

The report notes one difference from the earlier PhiliKit build it compared: TSGA listens on all IPv4 interfaces, while that PhiliKit sample listened only on loopback. Check Point does not describe the encryption scheme or exactly how the snapshot persistence and log tampering work.

### What is TSProxy?

TSProxy is a shared library embedded inside TSGA. It is injected into selected appliance processes and hooks their networking functions. Connections carrying a special marker are handed to the attacker as an encrypted SOCKS-style proxy; everything else passes through untouched.

The practical effect is that the attacker can reach the gateway through services that are supposed to be exposed, without opening an obvious new listening port.

<figure>
  <img src="/assets/images/experimental/tsga-backdoor-check-point-gateways-php2shell-wiper-key-numbers.svg" alt="Key figures for the TSGA backdoor campaign: waves, affected Gaia versions, C2 port and CVSS." width="1200" height="675" loading="lazy">
  <figcaption>The root bug spans six Gaia releases, two of them out of support with no listed fix. Data: Check Point sk1000362 and research report.</figcaption>
</figure>

## What does the destroy_v6 wiper do?

destroy_v6 is a Linux ELF wiper. Check Point's analysis says it takes a target directory, walks it recursively and, by default, overwrites each file with zeros before deleting it, whatever the extension. A fast mode skips the overwrite, and an option excludes chosen directories.

The note it drops is written in Hebrew, references the Israeli-Palestinian conflict, includes a timestamp and rejects any ransom negotiation. BleepingComputer and Check Point both say it uses the name of Dream Security, an Israeli company that had recently published research on China-nexus actors exploiting PHP2Shell on Palo Alto devices. Check Point says the timing raises the possibility of retaliation but does not establish a motive.

There is no decryptor because nothing is encrypted. On an ESXi host, zero-filled and deleted virtual machine files mean recovery depends on backups stored somewhere the attacker could not reach.

## Who is behind the TSGA attacks?

Check Point does not name an actor with confidence, and neither do we.

### The PhiliKit link

Check Point assesses TSGA and TSProxy as Check Point-specific parts of the PhiliKit malware family. PhiliKit is a backdoor and installer previously seen on Ivanti VPN appliances, which ESET associated with the China-nexus group UNC5221. The evidence is strong at the code level: Check Point says TSProxy and PhiliKit's libdssafe.so share operator credentials, transport secrets, activation values and even the same TLS certificate and private key.

UNC5221 is the group Google now tracks as ARMORY CASTLE, covered in our article on [the ARMORY CASTLE vCenter zero-day](/experimental/vcenter-zero-day-armory-castle-bonesaw-cve-2026-123890/). Sources differ on dates here: The Hacker News says ESET first documented PhiliKit in June 2026, while Check Point cites ESET's APT activity report for Q4 2025 to Q1 2026.

### Why Check Point will not attribute it

Other clues point the same way: attacker servers hosted on LightNode VPS, which Check Point says has been linked to China-nexus actors, and scanning concentrated between 00:00 and 09:00 UTC, which is working hours in China.

But several features do not fit UNC5221's known behaviour: the destructive wiper, the focus on Israel and the political Hebrew note. Check Point says the evidence does "not allow us to assess with high confidence" what the operation was, and lists three scenarios: the actor ran the whole campaign, it only sold or handed off access, or the campaign was a false flag. It adds that the destruction may have been a smoke screen.

## Who is affected and how do you check exposure?

You are most exposed if you run a Check Point Security Gateway with the Mobile Access portal reachable from the internet and had not patched by late October 2026.

For the root bug, Check Point's advisory lists these Gaia versions and fixes:

| Version | Status | Fixed in |
|---|---|---|
| R82.20 | Affected | Jumbo Hotfix Take 14 |
| R82.10 | Affected | Jumbo Hotfix Take 52 |
| R82 | Affected | Jumbo Hotfix Take 132 |
| R81.20 | Affected | Jumbo Hotfix Take 174 |
| R81.10 | Affected, end of support | No fix listed |
| R81 | Affected, end of support | No fix listed |

The advisory names Force Firewalls, Management and Log Servers, Multi-Domain servers and Maestro Orchestrator among affected products. It says Spark Firewalls and Smart-1 Cloud are not affected.

To confirm the fix, Check Point says the socket /tmp/dynamic_socket should show permissions 0660, owned by root and the config group, not world-writable 0777.

<figure>
  <img src="/assets/images/experimental/tsga-backdoor-check-point-gateways-php2shell-wiper-timeline.svg" alt="Timeline from PHP2Shell fixes on 21 October to the TSGA report and KEV listing in November 2026." width="1200" height="675" loading="lazy">
  <figcaption>Attackers moved within about a week of the PHP fixes; the gateway root bug was fixed weeks later. Data: Check Point Research, BleepingComputer, The Hacker News.</figcaption>
</figure>

## How do you detect the TSGA backdoor?

Check Point's report and advisory give enough to build a focused hunt. Start with gateways that had an exposed Mobile Access portal at any point since mid-October.

### On the gateway

- **PHP session files.** Search the portal's temporary directory for session files containing upload_progress_pwn. The report found them under /opt/CPcvpn-R81.20/tmp/.
- **Crash spikes.** Hundreds of Apache or PHP worker segmentation faults in a short window were an early sign of exploitation.
- **Template directory.** Look for zz*.tpl, challenge_render.tpl or /tmp/.up.tpl.
- **Processes and files.** Look for CPconfigdaemon or slot_CPconfigdaemon processes, /tmp/CPconfigdaemon, /tmp/.bd.log, /tmp/.p_sock and /lib/libcpfwcommon.so.
- **Network.** Check for listeners or connections on TCP 11072, and for traffic from 130.94.19[.]204 and 130.94.19[.]168.

### In the DynamicCLI log

Check Point says dynamic_server logs every command it receives to /var/log/dynamicCli.log. Legitimate requests use a fixed Clish wrapper, so lines that lack it, lines with the #return_value# form and commands such as whoami, curl, wget, base64 or edits to authorized_keys deserve a close look. On patched systems, "Rejected connection from unauthorized uid" with a non-zero uid means someone tried the bug and was blocked.

### Beyond the gateway

- **Firewall log gaps.** TSGA can tamper with binary firewall logs, so unexplained gaps are a signal, not noise.
- **Gateway to ESXi SSH.** BleepingComputer, relaying Check Point, calls unauthorised SSH from the gateway to ESXi a clear sign of breach. Alert on any SSH login to ESXi from a gateway address, and on any interactive use of the vpxuser account.
- **Files on ESXi.** DREAM_ANNEXATION.txt on any datastore means the wiper has already run.

Check Point publishes SHA-256 hashes for eight files in its report; use the original report for the full indicator list.

### MITRE ATT&CK mapping

Check Point does not publish an ATT&CK mapping. The behaviours it describes line up with these techniques, mapped by us: T1190 Exploit Public-Facing Application, T1505.003 Web Shell, T1068 Exploitation for Privilege Escalation, T1055 Process Injection, T1046 Network Service Discovery, T1021.004 Remote Services: SSH, T1070 Indicator Removal and T1485 Data Destruction.

## How do you mitigate it?

1. **Patch now.** Install the November Jumbo Hotfix on all Security Gateways and Management Servers, starting with gateways that expose Mobile Access to the internet, as Check Point recommends.
2. **Hunt before you trust the patch.** A hotfix does not remove TSGA, web shells or stolen configuration. Run the checks above on every gateway that was exposed since mid-October.
3. **If you cannot patch,** use the workaround in sk1000362 to stop the dynamic_server process. Check Point warns this breaks the Dynamic CLI commands described in sk144112.
4. **Upgrade end-of-support gateways.** R81 and R81.10 have no listed fix for CVE-2026-123039.
5. **Treat a compromised gateway as fully compromised.** Rebuild it, and rotate VPN, administrator and integration secrets stored in its configuration.
6. **Cut the path to the hypervisor.** Block SSH from gateways to ESXi management interfaces, keep ESXi SSH disabled unless needed and review how the vpxuser credential is protected.
7. **Protect backups.** Keep at least one copy offline or immutable, because destroy_v6 leaves nothing to decrypt.

## How does this compare with other gateway attacks?

The pattern of web bug, root bug, implant, then pivot is becoming routine on network edge devices.

| Campaign | Entry point | Root step | What followed | Source |
|---|---|---|---|---|
| TSGA, Check Point gateways, Oct-Nov 2026 | PHP2Shell on Mobile Access | CVE-2026-123039 DynamicCLI | TSGA backdoor, ESXi wiper | Check Point Research |
| Fragnesia, PAN-OS, Oct 2026 | PHP2Shell | Fragnesia Linux kernel bug | Root on 24 firewalls | Dream Research via our earlier report |
| GT13, Check Point management, 2026 | CVE-2026-16232 | Not reported | 24 management servers hijacked | GreyNoise via our earlier report |

Our coverage of [the GT13 campaign against Check Point management servers](/experimental/gt13-check-point-management-servers-campaign/) shows a separate route into the same product family. And the ESXi end of this chain echoes [the GhostFrame ESXi implant](/experimental/ghostframe-esxi-implant-settra-ransomware/), where attackers also treated the hypervisor as the target that hurts most.

## What is still unknown?

- **Victim count.** Check Point's advisory says the root bug was exploited against "a couple of dozen customers." The research report gives no total and names no victims.
- **The PHP2Shell fix for the portal.** BleepingComputer says the November Jumbo Hotfix addresses both PHP2Shell and the DynamicCLI flaw. Check Point's research report and advisory, as we read them, do not list which builds fix the portal's PHP.
- **TSGA internals.** The encryption scheme, the snapshot persistence and the log tampering are not described in detail.
- **Motive.** Espionage group, access broker or false flag: Check Point leaves all three open.
- **KEV status.** The Hacker News reported a CISA KEV listing for CVE-2026-123039 on 13 November. We could not confirm it in CISA's catalog search during this research.

## The bottom line

The TSGA backdoor shows how far a single exposed VPN portal can carry an attacker: from PHP bug to root on the firewall, to a hidden proxy, to a wiped hypervisor. Patch Check Point gateways with the November Jumbo Hotfix, then hunt, because the patch does not evict anyone already inside. And block the gateway from talking SSH to ESXi, since that one rule would have stopped the most destructive step.

## Sources

- [Check Point Research: PHP2Shell Exploitation on Check Point Gateway (12 November 2026)](https://research.checkpoint.com/2026/php2shell-exploitation-on-check-point-gateway/)
- [Check Point sk1000362: CVE-2026-123039, local privilege escalation in DynamicCLI](https://support.checkpoint.com/results/sk/sk1000362)
- [BleepingComputer: Check Point gateways hacked via PHP2Shell to deploy VMware ESXi wiper (13 November 2026)](https://www.bleepingcomputer.com/news/security/check-point-gateways-hacked-via-php2shell-to-deploy-vmware-esxi-wiper/)
- [The Hacker News: Hackers exploit PHP2Shell flaws in Check Point gateways to deploy TSGA backdoor and wipe ESXi files (13 November 2026)](https://thehackernews.com/2026/11/hackers-exploit-php2shell-flaws-in.html)
- [Security Affairs: Unpatched Check Point gateways are being wiped exploiting PHP2Shell (13 November 2026)](https://securityaffairs.com/202982/hacking/unpatched-check-point-gateways-are-being-wiped-exploiting-php2shell.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
