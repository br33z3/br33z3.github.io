---
title: "DEUTZ Supply Chain Attack: 7 Builds in 103 Minutes"
short_title: "DEUTZ SerDia Attack"
description: "The DEUTZ supply chain attack turned the SerDia updater into a credential stealer on 1,000+ devices. Microsoft now links it to an AI attack framework."
date: 2026-12-15
order: 402
image: /assets/images/experimental/deutz-supply-chain-attack-serdia-zzstealer.png
image_alt: "DEUTZ supply chain attack: the SerDia diagnostic updater delivering the ZZStealer credential stealer"
tags: [DEUTZ, SerDia, ZZStealer, supply chain attack, Microsoft Threat Intelligence, credential theft, threat intelligence]
tldr:
  - "From 2 December 2026 the official updater of DEUTZ SerDia, an engine-diagnostic tool, installed credential-stealing scripts on customer PCs. Field Effect first reported it on 4 December."
  - "Microsoft's 14 December report counts over a thousand devices across hundreds of enterprises, and seven collector script versions (v8 to v14) delivered within 103 minutes on 3 December."
  - "Microsoft assesses the operator used an agentic offensive framework, potentially derived from ARTEX, but says it has lower confidence in naming a specific framework."
  - "Blackpoint Cyber calls the malware ZZStealer. It takes browser logins, DPAPI keys, SSH keys, cloud and Git credentials, VPN and remote-access settings, and SerDia licence files."
faq:
  - q: "What happened in the DEUTZ supply chain attack?"
    a: "Attackers abused the update channel of DEUTZ SerDia, a diagnostic program for DEUTZ engines, so that the official DeutzUpdateTool.exe dropped credential-stealing scripts on customer computers. Delivery began on 2 December 2026 and was widespread on 3 December."
  - q: "What is ZZStealer?"
    a: "ZZStealer is the name Blackpoint Cyber gave to the malware, after its recurring zz9911 file names. It is a set of VBScript, PowerShell and DLL components that collect saved credentials and configuration files and upload them over HTTPS."
  - q: "Was AI used in the DEUTZ SerDia attack?"
    a: "Microsoft assesses that the operator used an agentic offensive framework, potentially derived from ARTEX, based on naming patterns and rapid script revisions. It says it has lower confidence in naming the framework and that these clues alone do not prove an AI agent directed the attack."
  - q: "How many devices were affected by the DEUTZ updater compromise?"
    a: "Microsoft says over a thousand devices across hundreds of enterprises received payloads. It gives no exact count and names no countries or sectors."
  - q: "Is SerDia safe to use now?"
    a: "According to Blackpoint, DEUTZ said on 3 December that the malware source was disabled, but updates were unavailable. Microsoft advises blocking or disabling the updater until DEUTZ publishes verified recovery guidance."
  - q: "How do I check if a PC was infected through SerDia?"
    a: "Look for the folder C:\\ProgramData\\zz9911probe, files named zz9911 in the all-users Startup folder or the machine Group Policy startup script folder, and HTTPS POSTs to the path /zz9911b/c.php on deutz-diagnose.de."
  - q: "What should I rotate after a ZZStealer infection?"
    a: "Treat every credential stored on the device as stolen: browser passwords and sessions, Windows Credential Manager entries, SSH keys, AWS and Git credentials, VPN and remote-access tool passwords, and Wi-Fi keys. Rotate them from a clean admin device and revoke sessions."
---

For 103 minutes on 3 December 2026, a trusted engine-diagnostic updater shipped a new build of a credential stealer roughly every quarter of an hour. Microsoft now thinks the person behind it had an AI attack framework doing much of the rewriting.

The DEUTZ supply chain attack is a compromise of the update channel for SerDia, the diagnostic software DEUTZ AG provides for its industrial engines. Starting on 2 December, the official updater, DeutzUpdateTool.exe, installed scripts that harvest saved passwords, keys and cloud credentials. Field Effect first reported the malware on 4 December 2026, Blackpoint Cyber named it ZZStealer on 7 December, and on 14 December Microsoft Threat Intelligence published new findings: over a thousand devices hit, and an assessment that an agentic offensive framework, possibly derived from ARTEX, ran the operation.

This article covers what is new in Microsoft's report, how the attack worked, where the three research teams disagree, and what to check and rotate.

* TOC
{:toc}

## What is the DEUTZ supply chain attack?

A software supply chain attack is one where the attacker compromises something a vendor controls, so that the vendor's own delivery channel carries the malware. Here the channel was the SerDia update tool, which service technicians and fleet operators use to keep the diagnostic software current.

Microsoft says the updater periodically pulls content from an update service on the domain deutz-diagnose.de. It names one endpoint on that host as "the likely compromised update path", because the attacker placed PHP control scripts on the same site. Microsoft is careful to add that it could not confirm that specific update script was altered.

<figure>
  <img src="/assets/images/experimental/deutz-supply-chain-attack-serdia-zzstealer-key-numbers.svg" alt="Four figures: over 1,000 devices, 7 collector versions, 103 minutes, 14 ATT&amp;CK techniques" width="1200" height="675" loading="lazy">
  <figcaption>Microsoft counts over a thousand devices and seven stealer versions in under two hours. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

### Who is DEUTZ and what is SerDia?

DEUTZ AG is a German engine manufacturer. SerDia is its service diagnosis software, and according to Field Effect it uses components developed by Sontheim Industrie Elektronik GmbH. That detail matters because the malicious scripts reference both DEUTZ and Sontheim by name and specifically collect SerDia configuration and licence files.

### Is the DEUTZ website compromised?

No, according to Microsoft. It says the official deutz.com site shows no sign of impact. Blackpoint cites a DEUTZ statement of 3 December saying the SerDia update tool is operated by an external service provider, and The Hacker News reports that DEUTZ attributed the incident to one of its service providers. We could not read DEUTZ's own statement, because its news page blocked automated access.

## What is new in Microsoft's 14 December report?

The story first became public on 4 December, so the new development is Microsoft's report of 14 December by Suriyaraj Natarajan, Geoff McDonald and Caroline Royster. It adds three things the earlier write-ups did not have.

1. **Scale.** Microsoft says payloads reached "over a thousand devices across hundreds of enterprises". Field Effect and Blackpoint had described multiple client environments, without a total.
2. **A precise delivery timeline.** Microsoft dates the first beacon installs to 2 December at 19:00 UTC and widespread distribution to 01:00 UTC on 3 December, with first-delivery times for every collector version.
3. **An AI framework assessment.** Microsoft assesses the attack was conducted with an agentic offensive framework (AOF), "potentially ARTEX-derived", while stating lower confidence in naming any specific framework.

An agentic offensive framework is software in which large language model agents plan and run attack steps, such as writing and revising scripts, with limited human input. ARTEX is one such framework; Microsoft notes it was formerly open source, was removed from GitHub in October 2026, and has been used by several unrelated actors. We covered [Microsoft's earlier ARTEX detection guidance](/experimental/artex-detection-microsoft-hunting-guide/) and [CISA's alert on agentic offensive frameworks](/experimental/agentic-offensive-frameworks-cisa-alert/) in previous articles.

## Timeline of the SerDia updater compromise

<figure>
  <img src="/assets/images/experimental/deutz-supply-chain-attack-serdia-zzstealer-timeline.svg" alt="Timeline from the collector domain certificate on 29 October to Microsoft's report on 14 December" width="1200" height="675" loading="lazy">
  <figcaption>Three research teams published within ten days of the first beacons. Data: Field Effect, Blackpoint Cyber, Microsoft.</figcaption>
</figure>

| Date (2026) | Event | Source |
|---|---|---|
| 29 October | First TLS certificate issued for deutz-diagnose.de | Field Effect |
| 2 December, 19:00 UTC | DeutzUpdateTool.exe begins installing the first beacons | Microsoft |
| 3 December, 01:00 UTC | Widespread distribution begins | Microsoft |
| 3 December | Field Effect and Blackpoint detect the scripts in client environments; DEUTZ issues its first statement | Field Effect, Blackpoint |
| 4 December | Field Effect publishes the first public report | Field Effect |
| 7 December | Blackpoint publishes its ZZStealer analysis; DEUTZ shares more indicators | Blackpoint |
| 10 December | The Hacker News covers ZZStealer in its weekly roundup | The Hacker News |
| 14 December | Microsoft publishes scale, timeline and the AOF assessment | Microsoft |

## How did the DEUTZ updater attack work?

The chain is short and uses no exploit. The trusted updater did the delivery, and Windows did the rest at the next sign-in.

<figure>
  <img src="/assets/images/experimental/deutz-supply-chain-attack-serdia-zzstealer-attack-chain.svg" alt="Six-step attack chain from breached update host to HTTPS upload of stolen credentials" width="1200" height="675" loading="lazy">
  <figcaption>The updater wrote the files, Startup ran them, and scripts uploaded what they found. Data: Microsoft, Blackpoint Cyber, Field Effect.</figcaption>
</figure>

### Step 1: the updater drops the files

Microsoft says the updater wrote malicious scripts, a launcher, a shortcut and two DLLs to customer devices. Everything uses a zz9911 naming scheme: zz9911.exe, zz9911.lnk, zz9911.ps1, zz9911_beacon.vbs, zz9911gpo.vbs and numbered collectors from zz9911v8.vbs to zz9911v14.vbs, plus zzd32.dll and zzd64.dll. Field Effect noticed that the updater re-delivered files after antivirus quarantined them, which is the clearest sign the update channel itself was the source.

### Step 2: persistence through Startup

The files were placed in the all-users Startup folder and in the machine Group Policy startup script folder under SysWOW64. At sign-in, Explorer launches them, wscript runs the VBScript, and that starts hidden PowerShell with execution policy bypassed. Scripts v10 and v11 also run the DLLs through rundll32 from C:\ProgramData\zz9911probe.

### Step 3: harvesting credentials

DPAPI, the Windows Data Protection API, encrypts browser keys and stored secrets per user; the scripts call it to decrypt them. Blackpoint found that zz9911.ps1 and zzd32.dll use DPAPI to recover browser keys. It also found a check for Chromium App-Bound Encryption, but no capability to bypass it.

Across the versions, the collectors target:

- Browser saved logins, cookies and key material
- Windows Credential Manager, DPAPI master keys and registry hives
- SSH keys, AWS and Git credentials, vault tokens, Kubernetes, Docker and npm configuration
- PuTTY, WinSCP, FileZilla, mRemoteNG, VNC, RDP, AnyDesk and TeamViewer settings, plus VPN profiles
- SerDia and Sontheim configuration and licence files

Field Effect and Blackpoint also list wireless profiles and Wi-Fi keys. Blackpoint adds that browser collection searched for the keywords serdia, znv and telematics.

### Step 4: upload to the collector

Collected data is staged under C:\ProgramData\zz9911probe and sent by HTTPS POST to /zz9911b/c.php on deutz-diagnose.de, in chunks of up to 100,000 characters. Microsoft draws this upload as unconfirmed in its diagram, and notes the scripts never check the server's reply.

## Why does Microsoft suspect an AI attack framework?

Microsoft bases its assessment on four observations. None of them is proof on its own, and Microsoft says so.

1. **An intent number.** The value 9911 appears in the staging folder, script names and collector path. Microsoft reads it as an "Intent" identifier of the kind agentic frameworks assign to tasks.
2. **A rising counter.** Passive DNS shows a second collector path, /zz9977b/c.php, with the same pattern and a higher number. Microsoft has not confirmed this path in its own data.
3. **Task words in file names.** Names such as probe and beacon read like task labels rather than a human's naming habits.
4. **Rapid, versioned revisions.** Seven collector versions arrived between 01:34 and 03:17 UTC on 3 December.

<figure>
  <img src="/assets/images/experimental/deutz-supply-chain-attack-serdia-zzstealer-revision-gaps.svg" alt="Bar chart of minutes between ZZStealer collector versions, from 8 to 34 minutes" width="1200" height="675" loading="lazy">
  <figcaption>New collector builds arrived every 8 to 34 minutes. Data: Microsoft, first observed delivery times on 3 December 2026.</figcaption>
</figure>

Microsoft adds that the zz-plus-number naming matches other ARTEX-linked attacks, but says it is unclear whether the operator or the modified code adds the zz prefix.

### What this does not prove

The honest reading is narrower than some headlines. Microsoft states that iterative scripts and naming alone do not prove an agentic framework directed the operation, and only Microsoft makes the AI claim; Field Effect and Blackpoint name no framework. A skilled human can also ship seven script edits in under two hours.

There is a small inconsistency in Microsoft's own text too. It says the last three versions arrived within about 9 minutes, but its table shows about 17 minutes from v12 to v14; only v13 to v14 fits 9 minutes. The tradecraft itself is ordinary: VBScript, Startup folder persistence and DPAPI credential theft. What stands out is the delivery channel and the pace.

## Who is affected and how do you check exposure?

Any organisation that ran the SerDia update tool from 2 December onward should treat those machines as suspect. Microsoft names no countries or sectors. Because the collectors target VPN profiles and remote-access tools, a single infected diagnostic laptop can expose access to other networks it connects to.

### Quick exposure checks

- Does C:\ProgramData\zz9911probe exist?
- Are there zz9911 files in the all-users Startup folder or in C:\Windows\SysWOW64\GroupPolicy\Machine\Scripts\Startup?
- Did DeutzUpdateTool.exe write to Startup locations or spawn script hosts?
- Do proxy or DNS logs show POSTs to /zz9911b/c.php on deutz-diagnose.de?

Microsoft warns that a domain match alone proves little, because deutz-diagnose.de also hosts the legitimate update service. It also says marker files such as done10.txt do not prove data left the machine. Review devices that received payloads even if no execution was recorded.

## How do you detect ZZStealer?

Detection rests on endpoint telemetry first, network second.

### Endpoint behaviours

- DeutzUpdateTool.exe creating files in Startup or the Group Policy startup folder
- wscript or cscript launching zz9911 scripts from Startup
- Hidden PowerShell started by a script host
- rundll32 loading zzd32.dll or zzd64.dll
- reg.exe queries for PuTTY or WinSCP keys, cmdkey /list, and findstr against browser Login Data or Cookies files, with a script host as parent

Microsoft publishes five hunting queries built on these patterns: attack payloads, startup script execution, credential discovery from script hosts, connections to the collector, and read-only local triage.

### Detection names and indicators

Microsoft Defender detects the files as variants of Trojan:Script/Wacatac and Trojan:VBS/CredStealer, among others. Microsoft lists 19 SHA-256 hashes; Blackpoint adds two probe marker files. Use the original reports for the full indicator lists rather than copying them from secondary coverage.

### MITRE ATT&CK techniques

| Tactic | Technique |
|---|---|
| Initial access | T1195.002 Compromise Software Supply Chain |
| Execution | T1059.005 Visual Basic, T1059.001 PowerShell, T1059.003 Windows Command Shell |
| Persistence | T1547.001 Registry Run Keys / Startup Folder |
| Defense evasion | T1218.011 Rundll32 |
| Credential access | T1555.003, T1555.004, T1552.001, T1552.004 |
| Discovery and collection | T1082, T1016, T1005 |
| Exfiltration | T1048.002 (Microsoft); Field Effect maps T1041 |

## How do you respond and mitigate?

Microsoft's guidance, in priority order:

1. **Contain** affected devices and isolate them from the network.
2. **Block or disable the SerDia updater** until DEUTZ publishes verified recovery guidance, and suspend it in deployment shares and mirrors.
3. **Remove persistence** from all three launch locations: the all-users Startup folder, the Group Policy startup script folder and C:\ProgramData\zz9911probe. Do not delete legitimate Startup content just because it shares a folder.
4. **Rotate every credential** that was stored on the device, from a clean admin workstation: browser passwords, SSH keys, cloud and Git credentials, VPN and remote-access passwords.
5. **Revoke sessions and refresh tokens**, since stolen cookies can bypass a password change.
6. **Rebuild or restore** compromised endpoints rather than cleaning them in place.
7. **Harden**: enable tamper protection, EDR in block mode, network protection, and attack surface reduction rules against obfuscated scripts and script-launched executables. Restrict execution from ProgramData and Startup with App Control or AppLocker, and avoid browser-stored passwords.

## How does this compare with other supply chain attacks?

| | DEUTZ SerDia | AOMEI Backupper | Q-Dir and DesktopOK |
|---|---|---|---|
| Channel | Diagnostic tool updater | Update configuration files | Official download installers |
| Delivery pattern | Seven rapid script revisions | 5 to 10 minute tampering windows | Replaced installers |
| Payload | Credential stealer | Dropper, then backdoor | Python RAT |
| Remote control | None found by Blackpoint | Yes | Yes |
| AI framework claim | Microsoft, lower confidence | No | No |

The [AOMEI Backupper attack](/experimental/aomei-backupper-supply-chain-attack/) hid by serving malicious files for only minutes at a time. The [Q-Dir and DesktopOK compromise](/experimental/q-dir-desktopok-supply-chain-attack-python-rat/) swapped installers on the official site. SerDia differs in two ways: the payload steals and leaves rather than staying for remote control, and the operator kept changing the payload while delivery was live. Blackpoint says it is the second trusted-updater incident it handled in a month, after IkonRAT in November 2026, and it expects attackers to keep abusing update channels over the next 12 months.

## Where do the sources disagree?

- **Beacon behaviour.** Blackpoint says zz9911_beacon.vbs does not talk to remote infrastructure. Microsoft says early beacon variants sent host identifiers to /zz9911b/b.php.
- **Wi-Fi keys.** Field Effect and Blackpoint list them; Microsoft's capability list does not.
- **The collector domain.** Blackpoint cites DEUTZ saying the receiving server was taken offline. Microsoft says the same domain also hosts the legitimate update service.
- **Exfiltration mapping.** Field Effect uses T1041; Microsoft uses T1048.002.
- **The AI framework.** Only Microsoft makes this assessment, at lower confidence.

## What is still unknown?

- How the attacker got into the service provider's update host.
- Who the attacker is. No source names an actor or country.
- How much data actually reached the collector. Microsoft treats the upload as unconfirmed.
- Whether the second collector path, /zz9977b, belongs to another campaign.
- When SerDia updates will be safe to resume, and in what form.

## The bottom line

The DEUTZ supply chain attack shows that a niche industrial updater can reach over a thousand business devices in a day. Whether or not an AI framework wrote the seven stealer builds, the defence is the same: watch what trusted updaters write to Startup, assume every stored credential on an affected machine is gone, and rotate it from a clean device.

## Sources

- [Microsoft Threat Intelligence: Agentic offensive framework used in software supply chain attack affecting hundreds (14 December 2026)](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)
- [Field Effect: Credential-stealing VBS malware references DEUTZ (4 December 2026)](https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz)
- [Blackpoint Cyber: ZZStealer, abusing the software supply chain for credential theft (7 December 2026)](https://blackpointcyber.com/blog/zzstealer-abusing-the-software-supply-chain-for-credential-theft/)
- [ThreatHunt.in: DEUTZ-referencing VBScript credential stealer (7 December 2026)](https://threathunt.in/threats/deutz-referencing-vbscript-credential-stealer/)
- [The Hacker News: ThreatsDay roundup, ZZStealer item (10 December 2026)](https://thehackernews.com/2026/12/threatsday-nvidia-zero-click-rce-linux.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
