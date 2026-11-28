---
title: "GodDamn EDR Killer: 61 Drivers, One Way Into the Kernel"
short_title: "GodDamn EDR Killer"
description: "The GodDamn EDR killer packs 61 kernel drivers, tries them in random order until one loads, then kills 406 security processes on a loop. How to detect it."
date: 2026-11-29
order: 57
image: /assets/images/experimental/goddamn-edr-killer-61-vulnerable-drivers.png
image_alt: "GodDamn EDR killer that carries 61 vulnerable kernel drivers to disable endpoint security"
tags: [GodDamn EDR killer, BYOVD, vulnerable drivers, ransomware, PoisonX, VMware ESXi, threat detection]
tldr:
  - "Atos Threat Research Center analysed edr.exe, an EDR killer tied to the GodDamn ransomware operation that Symantec tracks as Hyadina. It embeds 61 kernel drivers and tries 59 driver configurations in random order until one loads."
  - "Once a driver works, the tool kills processes from a built-in list of 406 entries covering EDR, antivirus, monitoring and backup software, then repeats the sweep every 60 to 209 milliseconds so restarted agents die again."
  - "58 of the 60 unique driver hashes were already listed as vulnerable in the LOLDrivers catalogue, so driver blocklists and App Control policies are the main defence, backed by behaviour detections."
  - "The EDR killer was one stage of a larger operation that harvested credentials, built redundant access and finally encrypted virtual disks directly on VMware ESXi hosts."
faq:
  - q: "What is the GodDamn EDR killer?"
    a: "It is a Go program called edr.exe, analysed by Atos Threat Research Center in November 2026, that ships 61 kernel drivers and uses whichever one loads to terminate security software. Atos linked it to the GodDamn ransomware operation, also known as Hyadina."
  - q: "What is an EDR killer?"
    a: "An EDR killer is a tool that stops or blinds endpoint detection and response (EDR) and antivirus software before ransomware runs. Most use a vulnerable or malicious kernel driver because protected security processes cannot be stopped from normal user mode."
  - q: "What is BYOVD?"
    a: "Bring Your Own Vulnerable Driver (BYOVD) is a technique where an attacker with admin rights installs a legitimately signed driver that has a known flaw, then abuses that driver's kernel access to switch off security controls."
  - q: "Why does the GodDamn EDR killer carry 61 drivers?"
    a: "Atos describes the portfolio as compatibility engineering. Different Windows builds, blocklist versions and HVCI settings reject different drivers, so carrying dozens raises the chance that at least one loads on the victim machine."
  - q: "Who is behind GodDamn ransomware?"
    a: "Symantec tracks the developer as Hyadina and says GodDamn is a rebrand of Beast, which was itself a rebrand of Monster from 2022. Atos says its evidence is consistent with a GodDamn operation but does not identify the operators or separate affiliates from developers."
  - q: "Does the Microsoft vulnerable driver blocklist stop this EDR killer?"
    a: "It helps but is not guaranteed. Microsoft says the blocklist does not cover every vulnerable driver, and the LOLDrivers catalogue records most of the matched edr.exe drivers as either blocked by HVCI or untested. Test your own builds and add App Control policies."
  - q: "How do you detect the GodDamn EDR killer?"
    a: "Watch for a process that writes a .sys file to a temporary folder, registers a demand-start kernel service with a random name, then repeatedly terminates security processes. Several security agents stopping at once and restarted services dying again within seconds are strong signs."
  - q: "What is PoisonX?"
    a: "PoisonX is a kernel driver that Symantec saw GodDamn operators use in mid-2026 to kill security products and remove user-mode hooks. Symantec says it carried a Microsoft hardware compatibility signature. The new edr.exe embeds 18 PoisonX samples."
---

Most ransomware crews bring one vulnerable driver to switch off security software. The GodDamn operation brought 61, and its tool keeps trying them until Windows lets one into the kernel.

In short: the GodDamn EDR killer is a program called edr.exe that embeds 61 kernel drivers, loads the first one that works and uses it to kill security processes every fraction of a second, so defenders need driver blocking and behaviour detection rather than a single hash.

Atos Threat Research Center published the analysis on 25 November 2026. This article explains how the tool works, where it fits in the wider attack, and what to do about it.

* TOC
{:toc}

## What is the GodDamn EDR killer?

The GodDamn EDR killer is a Windows tool named edr.exe that Atos recovered from attacker workspaces associated with the GodDamn ransomware operation. Atos describes it as an unsigned 64-bit console program written in Go.

An EDR killer is a tool built to stop endpoint detection and response (EDR) and antivirus products before the ransomware runs. EDR is the security agent on each machine that watches process, file and network behaviour and raises alerts.

Atos found no network functions in edr.exe: no beaconing, no command polling, no file transfer. It does one job. It starts a process-killing driver, lists running processes and terminates the ones the operator chose, over and over.

<figure>
  <img src="/assets/images/experimental/goddamn-edr-killer-61-vulnerable-drivers-by-the-numbers.svg" alt="Four headline figures for edr.exe: 61 drivers, 59 configurations, 406 targets, 58 known hashes." width="1200" height="675" loading="lazy">
  <figcaption>The tool carries far more drivers than it needs, because it only has to find one that loads (data: Atos Threat Research Center).</figcaption>
</figure>

### Who is behind GodDamn?

Symantec tracks the developer of GodDamn as Hyadina. In a July 2026 report, Symantec described GodDamn as the latest rebrand of Beast ransomware, which was itself a rebrand of Monster, first seen in March 2022.

Symantec says Monster was written in Delphi, ran as ransomware-as-a-service with affiliates and avoided machines in Commonwealth of Independent States (CIS) countries. Beast arrived in June 2024 and added Linux and VMware ESXi support. GodDamn was first documented on 21 May 2026, and Symantec found significant code overlap with Beast.

Atos is careful about attribution. It says the recovered files and workflow are consistent with a GodDamn operation, but the evidence does not identify the operators or prove that all the material came from one intrusion set.

<figure>
  <img src="/assets/images/experimental/goddamn-edr-killer-61-vulnerable-drivers-timeline.svg" alt="Timeline of the Hyadina ransomware family from Monster in 2022 to the Atos analysis in November 2026." width="1200" height="675" loading="lazy">
  <figcaption>Each generation of this ransomware family has put more effort into disabling defences (data: Symantec, Atos).</figcaption>
</figure>

## Why do ransomware gangs need vulnerable drivers?

Security products protect their own processes. Even an attacker with local administrator rights usually cannot terminate a protected EDR agent from user mode. Kernel drivers run with higher privileges and can.

Bring Your Own Vulnerable Driver (BYOVD) is the technique that exploits this gap. The attacker installs a driver that is legitimately signed but has a flaw, such as an interface that kills any process ID it is given, and then calls that interface.

A valid signature only means Windows will allow the driver to load. It says nothing about whether the driver is safe. Atos puts it plainly: threat actors work in the space between signed and secure.

### What Microsoft already does about it

Microsoft maintains a vulnerable driver blocklist. Its documentation says the list has been on by default for all devices since the Windows 11 2022 update, is enforced when memory integrity (HVCI), Smart App Control or S mode is active, and is updated quarterly.

Microsoft also says the list is not guaranteed to block every vulnerable driver and that some blocks are held back for compatibility. An Attack Surface Reduction (ASR) rule blocks writing known vulnerable signed drivers, but Microsoft notes it does not stop a driver already on disk from loading.

That uncertainty is exactly what edr.exe is built to exploit.

## How does edr.exe work?

Atos analysed the sample statically and offline, without running it. The design has four parts.

### A shuffled driver portfolio

The Go program's embedded file system holds 61 drivers. The active configuration defines 59 driver attempts that reference 58 files. Three drivers, ASTRA64.sys, ktapi.sys and xhunter1.sys, are embedded but unused in this build.

At start-up, the tool shuffles all 59 configurations with a random generator seeded from the clock. For each candidate, it writes the driver to a temporary path under a generated name, registers it as a demand-start kernel service, starts the service and tries to open the driver's device.

If that fails, it deletes the candidate, waits between 80 and 329 milliseconds and tries the next one. The first driver that works stays active for the life of the process. If none work, the tool carries on without a driver.

<figure>
  <img src="/assets/images/experimental/goddamn-edr-killer-61-vulnerable-drivers-driver-loop.svg" alt="Four-step loop showing how edr.exe shuffles, drops and tests drivers before killing processes." width="1200" height="675" loading="lazy">
  <figcaption>Different runs pick different drivers first, so a sandbox may see a different driver than a real victim (data: Atos Threat Research Center).</figcaption>
</figure>

This has a practical consequence for incident responders. Only one driver is likely to appear on a compromised host, and it may not be the one seen in a sandbox run of the same sample.

### Driver-specific kill requests

Each driver configuration pairs a driver file with its device path, an IOCTL code and the format used to pass a process ID. An IOCTL is a control request a program sends to a driver to ask it to do something.

The active set contains 18 PoisonX samples, 17 ardrv samples and 24 configurations from other driver families. When the driver call fails against a process, the tool falls back to the ordinary Windows TerminateProcess call.

<figure>
  <img src="/assets/images/experimental/goddamn-edr-killer-61-vulnerable-drivers-driver-families.svg" alt="Bar chart of active edr.exe driver configurations: 24 other families, 18 PoisonX and 17 ardrv." width="1200" height="675" loading="lazy">
  <figcaption>PoisonX and ardrv variants make up 35 of the 59 active driver configurations (data: Atos Threat Research Center).</figcaption>
</figure>

### A target list operators can replace

The built-in list has 406 entries, or 393 unique process names after ignoring case. It covers EDR, antivirus, monitoring, backup and administrative software.

Operators do not have to use it. A command-line option targets a single process, another loads names from a text file. Atos notes this weakens any detection built only on the embedded list.

### Continuous suppression

After each sweep, the tool sleeps for 60 to 209 milliseconds and starts again. Atos estimates this allows hundreds of sweeps per minute.

Failed targets stay on the list, and a security service that restarts under a new process ID is caught on a later sweep. In other words, edr.exe keeps the security agents down for as long as the operators are working, not just once.

## Which drivers does it carry?

Atos hashed all 61 drivers and compared them with a snapshot of LOLDrivers, a public catalogue of vulnerable and malicious Windows drivers maintained by MagicSword.

| Measurement | Result |
| --- | --- |
| Embedded files | 61 |
| Unique hashes | 60 |
| Unique hashes matching LOLDrivers | 58 |
| LOLDrivers parent records represented | 24 |
| Not in LOLDrivers | 2 (HNOs2Ec.sys, MonProcess.sys) |

The two unmatched drivers had appeared only in less prominent vulnerable-driver databases since September 2026. Atos reports that VirusTotal flagged them with 6 of 71 and 1 of 70 engines, mostly as potentially unwanted programs.

### The HVCI catch

The LOLDrivers records show how hard it is to predict which drivers will load. Of the 58 matched hashes, only 3 were recorded as loading despite HVCI, 23 as not loading and 32 had no recorded result.

Atos stresses these are catalogue entries, not tests it ran. They cannot predict behaviour on every Windows build, blocklist version and local policy, which is the whole reason the attackers carry so many options.

### What PoisonX adds

Symantec's July report described GodDamn operators using a single driver, PoisonX, dropped as g11.sys by a fake tool named symantec.exe. Symantec says the driver carried a Microsoft hardware compatibility signature and could terminate security processes and remove user-mode hooks.

Symantec notes this differs from classic BYOVD, because PoisonX was a malicious driver that got signed rather than a legitimate driver with a bug. Atos found 18 PoisonX samples inside edr.exe, all matching LOLDrivers entries.

## How did the EDR killer fit into the attack?

Atos says the EDR killer is one stage, not the goal. The material came from two attacker workspaces: one used for staging payloads, the other a larger workbench holding reconnaissance results, credentials, VMware and storage tools, network device configurations and victim data.

<figure>
  <img src="/assets/images/experimental/goddamn-edr-killer-61-vulnerable-drivers-attack-chain.svg" alt="Six-stage GodDamn operation from testing internet-facing access to encrypting ESXi virtual disks." width="1200" height="675" loading="lazy">
  <figcaption>The EDR killer comes late, after the operators already hold credentials and several ways back in (data: Atos Threat Research Center).</figcaption>
</figure>

### Credentials and persistence

The operators harvested credentials from memory, Active Directory databases, configuration files, shares and virtual disks. Atos lists NTDS and LSASS data, Kerberos material, private keys and tools for pulling Linux and Windows credentials out of guest VMDK files.

The strongest persistence evidence included FortiGate IPsec configurations, a strongSwan watchdog and the Chisel tunnelling tool.

### Impact on ESXi

The final stage was a locker for VMware ESXi. Shell scripts pushed launchers to hosts over SSH, found virtual machine folders containing flat VMDK files, started one locker process per VM and retried unfinished targets.

Encrypting the virtual disk files from the hypervisor sits below any security agent inside the virtual machines. Killing EDR on Windows hosts mostly helped the operators move freely while they gathered access to the management layer.

The same pattern of disabling defences before impact appeared in our analysis of [LostTrust ransomware and its Defender evasion tests](/experimental/losttrust-ransomware-streamer-defender-evasion/).

## How does it compare with other EDR killers?

EDR killers are a crowded market. ESET's March 2026 research counted almost 90 EDR killers in active use, including 54 based on BYOVD that abused a total of 35 vulnerable drivers.

| Tool | Approach | Drivers | Source |
| --- | --- | --- | --- |
| GodDamn edr.exe | Shuffled BYOVD portfolio, continuous kill loop | 61 embedded, 59 active configs | Atos, Nov 2026 |
| GodDamn symantec.exe | Single signed malicious driver | 1 (PoisonX) | Symantec, Jul 2026 |
| EDRKillShifter | BYOVD loader by RansomHub operators | Varies by build | ESET, 2025 |
| Warlock tooling | BYOVD | At least 9 over time | ESET, Mar 2026 |
| EDRSilencer, EDR-Freeze | Driverless | 0 | ESET, Mar 2026 |

The difference with edr.exe is scale in a single binary. Instead of swapping drivers between campaigns, it ships them all at once and lets chance pick one on each machine.

## How do you detect the GodDamn EDR killer?

Atos says hash and filename detection is not enough, because the tool varies its driver, service names and timing on every run. Detect the behaviour instead.

### Endpoint behaviour

Atos lists these signals:

- A new unsigned program enables SeDebugPrivilege, enumerates processes at sub-second intervals and repeatedly asks for terminate rights.
- A process writes a .sys file to a temporary or user-writable folder, creates a short-lived demand-start service with a random name, starts it and opens a new device.
- The dropped file disappears while the service or driver object remains.
- Several unrelated security agents stop, fail or restart within a short window.
- A restarted service gets a new process ID and is terminated again seconds later.
- Command lines using the single-process or target-file options. Preserve any referenced target file.

### Log sources

Collect process creation with full command lines, service and driver installation events, Windows Code Integrity events, file creation in temporary paths, privilege changes, security service state changes and failed terminations. Sysmon driver-load events help here, and LOLDrivers publishes Sigma, Sysmon and App Control rule sets.

### ESXi and management plane

Atos also recommends hunting for unexpected SSH enablement or root logins on ESXi, files copied into /tmp with sshpass or SCP, unknown binaries opening many flat VMDK files, VM shutdowns followed by heavy datastore writes, and broad reads of virtual disks for password and Active Directory database files.

### ATT&CK mapping

Neither report publishes ATT&CK IDs. Based on the behaviour they describe, the closest techniques are Impair Defenses: Disable or Modify Tools (T1562.001), Create or Modify System Process: Windows Service (T1543.003), OS Credential Dumping (T1003) and Data Encrypted for Impact (T1486). This mapping is ours, not the vendors'.

For a wider view of hunting automated intrusions by timing, see [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## How do you stop BYOVD EDR killers?

1. **Turn on memory integrity (HVCI)** wherever hardware allows, so the vulnerable driver blocklist is enforced.
2. **Deploy the latest blocklist as an App Control policy.** Microsoft publishes the blocklist binaries and recommends testing in audit mode first. Event ID 3099 in the CodeIntegrity log confirms the policy loaded.
3. **Add LOLDrivers hashes** to your own App Control or EDR block rules, since the Microsoft list is not exhaustive.
4. **Enable the ASR rule** that blocks abuse of exploited vulnerable signed drivers, knowing it does not cover drivers already on disk.
5. **Alert on any new kernel service** created outside change windows, and treat several security agents going offline together as an incident.
6. **Harden ESXi:** keep SSH off by default, restrict management networks and watch for root logins and new accounts.
7. **Protect privileged credentials** with tiered admin accounts, because the operators needed domain and hypervisor credentials before the EDR killer mattered.

Ransomware crews also lean on legitimate red team frameworks for access; our piece on [AdaptixC2 in real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/) covers that side.

## What is still unknown?

Atos ran nothing, so it cannot say which driver loaded on any victim or which security products were actually killed. A process on the target list does not prove the product was present.

The victim, the initial access method and the number of affected organisations are not public. Symantec's earlier incident also had an unknown entry point.

Sources also differ on spelling. Atos uses both Hyadana and Hyadina, while Symantec uses Hyadina.

## The bottom line

The GodDamn EDR killer does not rely on a clever new exploit. It relies on the fact that some known-vulnerable driver will probably still load somewhere, and it carries 61 of them to find out. Enforce driver blocking, test it on your real builds, and alert on the behaviour of a tool that keeps killing your security agents every few hundred milliseconds.

## Sources

- Atos Threat Research Center (Piotr Mazurkiewicz), [Hyadana's new EDR Killer: the 61-driver arsenal built for ransomware operations](https://www.atos.ai/en/news-insights/blog/trc-hyadanas-new-edr-killer-61-driver-arsenal-built-ransomware-operations), 25 November 2026, with the linked full research PDF
- Symantec Threat Hunter Team, [GodDamn Ransomware: Latest Beast Rebrand Uses Malicious Driver to Disable Defenses](https://www.security.com/threat-intelligence/goddamn-ransomware-beast-rebrand), 9 July 2026
- ESET (Jakub Souček), [EDR killers explained: Beyond the drivers](https://www.eset.com/blog/en/research/edr-killers-explained-beyond-the-drivers), 19 March 2026
- Microsoft Learn, [Microsoft recommended driver block rules](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/microsoft-recommended-driver-block-rules)
- MagicSword, [LOLDrivers](https://www.loldrivers.io/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
