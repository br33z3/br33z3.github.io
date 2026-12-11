---
title: "FLASHHILL: The NetScaler Bootkit That Survives Upgrades"
short_title: "FLASHHILL Bootkit"
description: "FLASHHILL is a NetScaler bootkit used by China-nexus PLUME CASTLE that survives reboots and firmware upgrades. What GTIG found and how to check your gateways."
date: 2026-12-11
order: 386
image: /assets/images/experimental/flashhill-netscaler-bootkit-plume-castle.png
image_alt: "FLASHHILL NetScaler bootkit used by the PLUME CASTLE espionage cluster"
tags: [FLASHHILL, PLUME CASTLE, Citrix NetScaler, COLDSTART, SharePoint, Google Threat Intelligence, cyber espionage]
tldr:
  - "On 10 December 2026 Google Threat Intelligence Group (GTIG) and Mandiant named PLUME CASTLE, a suspected China-nexus espionage cluster formerly tracked as UNC6851, which overlaps with Microsoft's Storm-2562."
  - "Its FLASHHILL bootkit replaces the NetScaler bootloader and re-plants backdoors on every boot. A trojanized tar binary, SMOKEHILL, puts it back after firmware upgrades."
  - "Inside the network the group ran COLDSTART, a memory-only .NET framework with 30 modules, in IIS and WinRM processes, and used a SharePoint zero-day, CVE-2026-56164, in May 2026."
  - "GTIG says patching, rebooting or resetting the configuration will not evict the actor. Affected NetScaler appliances need evidence capture and a rebuild from trusted media."
faq:
  - q: "What is FLASHHILL?"
    a: "FLASHHILL is a bootkit for Citrix NetScaler appliances described by Google Threat Intelligence Group on 10 December 2026. It replaces the appliance's bootloader and patches the in-memory root filesystem on every boot to restore a webshell, a SUID root shell and other backdoors."
  - q: "Who is PLUME CASTLE?"
    a: "PLUME CASTLE is GTIG's name for a suspected China-nexus cyber espionage cluster, formerly tracked as UNC6851. Microsoft tracks overlapping activity as Storm-2562. GTIG attributes the intrusions in its report to PLUME CASTLE with high confidence."
  - q: "Does a NetScaler firmware upgrade remove FLASHHILL?"
    a: "No. According to GTIG, a trojanized tar binary called SMOKEHILL backs up the malicious bootloader during an upgrade and restores it afterwards. GTIG also says a full configuration clear does not remove it."
  - q: "What is COLDSTART malware?"
    a: "COLDSTART is a memory-only .NET framework of nine core assemblies and 30 modules that PLUME CASTLE ran inside IIS worker processes (w3wp.exe) and WinRM host processes (wsmprovhost.exe). It writes no persistent files of its own."
  - q: "Which SharePoint vulnerability did PLUME CASTLE use?"
    a: "GTIG says the group exploited CVE-2026-56164 as a zero-day in May 2026, an authentication bypass reached through a SharePoint gallery page. Microsoft fixed it in its July 2026 security update."
  - q: "Which NetScaler vulnerability was used for initial access?"
    a: "GTIG does not name one. Its report refers only to a suspected NetScaler vulnerability, and it does not tie the activity to the NetScaler zero-days disclosed in September 2026."
  - q: "How do I check a NetScaler for FLASHHILL?"
    a: "Check the integrity of /flash/boot/loader, look for /flash/nsconfig/.sigchk.disabled, unexpected changes to nsstart.sh and httpd.conf, an unknown mod_auth_main.so module, and hidden policies in ns.conf keyed on the headers Sec-Fetch-VpnAuth or Sec-Fetch-Vpnmfa. GTIG also published YARA rules."
  - q: "Who did PLUME CASTLE target?"
    a: "Telecommunications, aerospace and other organisations in North America and Europe, in intrusions GTIG investigated between July 2025 and July 2026. GTIG does not give a victim count."
---

Rebooting a compromised Citrix NetScaler usually wipes an intruder's changes, because the appliance rebuilds its root filesystem in memory on every start. FLASHHILL was built to defeat exactly that: it lives in the bootloader, re-plants its backdoors each time the box starts, and even survives a firmware upgrade.

FLASHHILL is a NetScaler bootkit that Google Threat Intelligence Group (GTIG) and Mandiant disclosed in a report first published on 10 December 2026. They attribute it, with high confidence, to PLUME CASTLE, a suspected China-nexus espionage cluster formerly tracked as UNC6851, which overlaps with activity Microsoft tracks as Storm-2562. The same report describes COLDSTART, a memory-only toolkit the group ran on Windows servers, and its use of a SharePoint zero-day, CVE-2026-56164, in May 2026. Cyber Press and HOL covered the report on 10 and 11 December; we found no earlier public mention of these names.

This article explains what the FLASHHILL NetScaler bootkit does, how PLUME CASTLE moved from the network edge into Windows domains, and what defenders running NetScaler, SharePoint or StoreFront should check now.

* TOC
{:toc}

## What is the FLASHHILL NetScaler bootkit?

FLASHHILL is malicious code that replaces the bootloader on Citrix NetScaler ADC and Gateway appliances. A bootkit is malware that runs during the boot process, before the operating system is fully up, so it can change the system each time it starts.

GTIG describes FLASHHILL as a 32-bit FreeBSD boot program written in C that takes the place of `/flash/boot/loader`. It hooks the routine that loads files during boot. It does not modify the compressed kernel on disk; instead it edits the root filesystem after that image is loaded into memory.

### Why NetScaler persistence is normally hard

On a NetScaler, only the `/flash` and `/var` partitions keep their contents across reboots. The root filesystem is an in-memory image rebuilt on each boot, so an attacker's edits to system files simply disappear after a restart. That property has long been part of the advice to reboot an appliance after a suspected compromise.

FLASHHILL sidesteps this by sitting on `/flash` and re-applying its edits every time the appliance starts.

<figure>
  <img src="/assets/images/experimental/flashhill-netscaler-bootkit-plume-castle-persistence.svg" alt="Four-step diagram of how FLASHHILL survives NetScaler reboots and firmware upgrades." width="1200" height="675" loading="lazy">
  <figcaption>The bootkit restores its backdoors on every boot, and SMOKEHILL reinstalls it during upgrades. Data: GTIG and Mandiant.</figcaption>
</figure>

### What FLASHHILL changes on every boot

According to GTIG, each boot brings these in-memory changes:

- The NetScaler startup scripts `nsstart.sh` and `nsstartpe.sh` are overwritten.
- PHP is re-enabled in the Apache configuration, and a file-access deny rule is bypassed.
- `/usr/bin/tar` is swapped in memory for SMOKEHILL, a trojanized archiving tool.
- A file named `/flash/nsconfig/.sigchk.disabled` is created, which disables signature checks.
- A SUID root copy of the shell is placed under `/var/python/bin`. A SUID binary runs with its owner's privileges, here root, whatever user starts it.
- An encrypted PHP webshell is dropped under `/var/netscaler`. GTIG says it answers with an HTTP 401 status to look like a failed login.

GTIG found two builds. The earlier one is dated May 2025. A July 2025 build spoofs a different boot banner and adds timestomping, which means faking file timestamps so changes blend in.

## How does FLASHHILL survive firmware upgrades?

It uses a second tool, SMOKEHILL. GTIG describes SMOKEHILL as a trojanized 64-bit FreeBSD build of `bsdtar`, the archiving tool the upgrade process uses to unpack new firmware.

During an upgrade, SMOKEHILL saves a backup of the malicious bootloader, lets the clean bootloader from the new firmware unpack normally, and then moves the backup back over it. The administrator sees a successful upgrade, and the bootkit is still there on the next boot. GTIG adds that the full configuration clear command does not remove FLASHHILL either.

### WINDHILL: the Apache backdoor

GTIG also documents WINDHILL, an Apache 2.4 module installed as `mod_auth_main.so` with the internal name `authnx_module`. It provides command execution, file operations and a TCP proxy with up to 20 channels, and it suppresses its own access-log entries.

One weakness helps defenders: GTIG says the WINDHILL handshake uses a fixed RC4 key, so captured traffic or memory can be decrypted after the fact.

## Who is PLUME CASTLE?

PLUME CASTLE is a suspected People's Republic of China-nexus cyber espionage cluster. GTIG formerly tracked it as UNC6851, and Microsoft tracks overlapping activity as Storm-2562. Microsoft has not published a separate report on Storm-2562 that we could find.

The name follows GTIG's newer naming scheme, introduced in July 2026 according to CyberScoop: a distinctive first word plus a category word, where CASTLE marks China-linked groups. Uncategorised clusters keep the older UNC numbers.

### Attribution and confidence

GTIG assesses with high confidence that one actor ran these intrusions. It bases that on the same COLDSTART deployments across IIS and WinRM hosts, the same ASP.NET key-theft webshells, and identical fileless PowerShell stagers. It also assesses with moderate confidence that the group has strong exploit development resources or a steady external exploit supply. GTIG judges the motive to be intelligence collection, given the targets, the long dwell times and the theft of intellectual property.

### Who was targeted?

GTIG investigated the intrusions between July 2025 and July 2026. Victims were in telecommunications, aerospace and other sectors in North America and Europe. GTIG does not give a victim count or name any organisation.

<figure>
  <img src="/assets/images/experimental/flashhill-netscaler-bootkit-plume-castle-key-numbers.svg" alt="Four headline figures from the GTIG report on PLUME CASTLE and its tooling." width="1200" height="675" loading="lazy">
  <figcaption>A year of investigations, a 30-module memory-only toolkit and a small proxy network behind it. Data: GTIG and Mandiant.</figcaption>
</figure>

## How did PLUME CASTLE get in?

GTIG describes two entry routes:

1. **Through NetScaler.** The group compromised NetScaler gateways through what GTIG calls a suspected NetScaler vulnerability, then reached the Citrix StoreFront IIS servers behind them and moved into internal Windows domains. GTIG does not name a NetScaler CVE.
2. **Through SharePoint.** The group exploited internet-facing SharePoint servers directly.

### The SharePoint zero-day, CVE-2026-56164

GTIG says PLUME CASTLE used CVE-2026-56164, an authentication bypass in SharePoint Server, as a zero-day in May 2026. The group switched to it after Microsoft's May 2026 update closed an earlier route, and after antivirus flagged one of its webshells during patching. The actor then paused for three weeks before returning with the new exploit.

Mandiant reported the flaw to Microsoft, and the fix shipped in Microsoft's July 2026 security update. GTIG lists these fixed builds:

| Product | Fixed build or later |
|---|---|
| SharePoint Server Subscription Edition | 16.0.19725.20434 |
| SharePoint Server 2019 | 16.0.10417.20175 |
| SharePoint Server 2016 | 16.0.5561.1001 |

HOL's write-up adds CVSS scores and a CISA KEV date for this CVE. Those details are not in the GTIG report and we could not confirm them, so check Microsoft's advisory.

### Hidden doors in the gateway configuration

GTIG found two policies the group quietly added to the NetScaler configuration file, `ns.conf`. A request carrying the header `Sec-Fetch-VpnAuth` or `Sec-Fetch-Vpnmfa` skipped login and multi-factor authentication and went straight to internal StoreFront servers. Everyone else still saw the normal login page.

Because these are ordinary configuration entries rather than malware, they copied themselves to high-availability partner appliances and survived configuration backups and restores.

<figure>
  <img src="/assets/images/experimental/flashhill-netscaler-bootkit-plume-castle-attack-chain.svg" alt="Seven-stage PLUME CASTLE intrusion chain from NetScaler or SharePoint to data exfiltration." width="1200" height="675" loading="lazy">
  <figcaption>The edge device was only the start; most of the operation ran in memory on Windows servers. Data: GTIG and Mandiant.</figcaption>
</figure>

## What is COLDSTART?

COLDSTART is a .NET post-exploitation framework that lives only in memory. GTIG counts nine core assemblies and 30 modules. It runs inside `w3wp.exe`, the IIS worker process, and `wsmprovhost.exe`, the process that hosts WinRM remote sessions.

COLDSTART has no persistence of its own. Its first stage hooks the ASP.NET request pipeline and waits for encrypted cookies carrying instructions. Modules handle reconnaissance, tunnelling, file operations and anti-forensics. GTIG names, for example, a module that patches AMSI and ETW (the Windows scanning and event-tracing interfaces security tools rely on) and modules that wipe executable headers or zero and timestomp files.

### Stealing ASP.NET machine keys

COLDSTART does not need to persist because the group stole the keys that let it come back. ASP.NET machine keys sign and encrypt VIEWSTATE, a blob of page state that the server trusts. With the keys, an attacker can forge a VIEWSTATE payload that the server deserializes and runs.

GTIG names three small webshells used for this:

- **PEATWIRE** on SharePoint returned the validation and decryption keys in response headers when a fixed identifier was sent.
- **FLOATWIRE** on StoreFront returned auto-generated keys in response to a specific header value.
- **PHASEWIRE**, compiled from a malicious `global.asax`, ran payloads through deserialization.

With the keys in hand, the group could re-inject COLDSTART after any reboot or application pool recycle without exploiting anything. Machine key theft has been a theme this month: our explainer on [IIS2Bleed and machineKey leaks](/experimental/iis2bleed-cve-2026-145705-http-sys-machinekey-leak/) covers why a leaked key outlives the patch.

### Lateral movement and data theft

From IIS, the group moved over WinRM without writing files, chaining sessions through jump hosts, SCCM servers, Exchange servers and domain controllers. It also used SMB, WMI and COM.

For credentials, GTIG says it read LSASS memory directly from inside the IIS and WinRM processes, leaving no dump file, and escalated through compromised SCCM service accounts and certificate abuse against Active Directory Certificate Services. Collected data was compressed into archives named like `.log` files in `C:\ProgramData` and sent out through the WinRM proxy chain.

To hide its traffic, the group relayed through compromised VoIP and PBX systems, NAS devices and home routers. GTIG lists 18 IP addresses from this network. This kind of relay network is the same problem we covered in the [CJDoor backdoor and the LapDogs router network](/experimental/cjdoor-backdoor-lapdogs-orb-network/).

## Timeline

<figure>
  <img src="/assets/images/experimental/flashhill-netscaler-bootkit-plume-castle-timeline.svg" alt="Timeline from the first FLASHHILL build in May 2025 to the GTIG report in December 2026." width="1200" height="675" loading="lazy">
  <figcaption>The bootkit existed more than 18 months before it was publicly named. Data: GTIG and Mandiant.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| May 2025 | Earliest FLASHHILL build | GTIG |
| July 2025 | Later FLASHHILL build; investigations begin | GTIG |
| Early 2026 | COLDSTART placed in SharePoint memory through a suspected vulnerability | GTIG |
| May 2026 | CVE-2026-56164 exploited as a zero-day | GTIG |
| July 2026 | Microsoft fixes CVE-2026-56164; investigation window ends | GTIG |
| 10 December 2026 | GTIG publishes the PLUME CASTLE report | GTIG |
| 11 December 2026 | Cyber Press coverage | Cyber Press |

## How FLASHHILL compares with the rest of the toolset

Each tool covers a different layer. Removing one leaves the others in place, which is why GTIG's remediation advice is so broad.

| Tool | Where it runs | What survives a reboot | What removes it |
|---|---|---|---|
| FLASHHILL | NetScaler bootloader | Yes, re-applied every boot | Rebuild or reimage from trusted media |
| SMOKEHILL | NetScaler tar binary | Yes, and firmware upgrades | Rebuild from trusted media |
| WINDHILL | NetScaler Apache module | Restored by the bootkit | Rebuild, then rotate secrets |
| Hidden ns.conf policies | NetScaler configuration | Yes, and HA sync and backups | Manual audit of every appliance and backup |
| COLDSTART | IIS and WinRM processes | No, but re-injected with stolen keys | Patch, evict webshells, rotate machine keys |
| PEATWIRE, FLOATWIRE, PHASEWIRE | SharePoint and StoreFront | Yes, as files | Remove files and compiled assemblies |

### A separate NetScaler case from September

CyberScoop reported in late September 2026 on NetScaler zero-days, CVE-2026-88772 and CVE-2026-88771, exploited for about three weeks before detection. GTIG does not connect PLUME CASTLE to those flaws, and neither should defenders without evidence. The overlap that matters is practical: NetScaler gateways keep being a first foothold, and a clean patch status says nothing about what was installed before it.

## How to detect PLUME CASTLE and FLASHHILL

GTIG published YARA rules for FLASHHILL, SMOKEHILL, WINDHILL, the three webshells and about 40 rules for COLDSTART, which are meant for memory dumps. The full indicator set is in the GTIG report and its VirusTotal collection.

### On NetScaler appliances

Compare these against a known-good image:

- `/flash/boot/loader` and the presence of `/flash/nsconfig/.sigchk.disabled`
- `/netscaler/nsstart.sh`, `/netscaler/nsstartpe.sh` and `/etc/httpd.conf`
- `/var/python/bin/sh` or `/var/python/bin/pyrs`
- Unexpected files under the LogonPoint and VPN web directories, and any `mod_auth_main.so` or `authnx_module`
- `ns.conf`, archived backups and HA sync logs for content-switching or authentication policies keyed on `Sec-Fetch-VpnAuth` or `Sec-Fetch-Vpnmfa`

GTIG quotes NetScaler's warning that a "No Compromise Detected" result from its console check does not prove an appliance is clean.

### On SharePoint, StoreFront and IIS

- Windows Application log Event ID 1316 (event code 4009) for ViewState verification failures.
- Custom request headers such as `request-id`, which default IIS W3C logs do not record. Enable IIS Enhanced Logging or log headers at a WAF or reverse proxy.
- New `App_global.asax.*.dll` or `App_Web_*.dll` files in Temporary ASP.NET Files, and unauthorised `global.asax` edits.
- Validation or decryption keys appearing in outbound response headers.

### On Windows hosts

- `w3wp.exe` or `wsmprovhost.exe` opening LSASS, starting unusual child processes or loading dynamic assemblies.
- IIS worker processes connecting out over SMB 445, WinRM 5985 or 5986, or RPC 135.
- Unexpected certificate enrollments in ADCS and archives named `.log` in `C:\ProgramData`.
- Gaps in IIS W3SVC logs. GTIG says the group deleted log lines, but editing closed logs days later changed NTFS timestamps and exposed it.

GTIG's report contains no MITRE ATT&CK mapping, so we have not added one.

## What should defenders do?

In GTIG's words, "standard patching, rebooting, or configuration resets alone will not evict" this actor. Its guidance, in priority order:

1. **Capture evidence before touching anything.** Follow Citrix's CTX694799 steps for NetScaler (snapshots, logs, support bundle, core dumps) and take full memory dumps of `w3wp.exe` and `wsmprovhost.exe` before recycling them.
2. **Rebuild suspect NetScalers.** Redeploy VPX from trusted media, factory reset SDX, and engage NetScaler Support for MPX. Restore only backups verified as pre-compromise, and audit HA peers separately after pausing sync.
3. **Rotate NetScaler secrets.** That includes nsroot, key encryption keys, SSL certificates and private keys, and LDAP, RADIUS and Active Directory service credentials.
4. **Patch SharePoint on every farm node** to the builds above, then remove rogue assemblies and audit `global.asax`.
5. **Rotate ASP.NET machine keys twice** across all nodes, after patching and eviction, so stolen keys stop working.
6. **Reduce exposure.** Disable anonymous SharePoint access, restrict `/_layouts/15/`, rate-limit or filter POSTs to the gallery and tool pane pages, and turn on full AMSI request body scanning.
7. **Block lateral egress from IIS** on SMB, WinRM and RPC unless a server needs it.

GTIG notes that geo-blocking does not help, because the traffic arrives through compromised home and small-office devices.

## Open questions

- **The NetScaler entry point.** GTIG names no CVE for the initial NetScaler compromise. Defenders cannot tell from the report whether a patched, current appliance was ever exposed to this route.
- **Scale.** There is no victim count, and no named organisations.
- **The early-2026 SharePoint route.** GTIG mentions a suspected vulnerability used before CVE-2026-56164 but does not identify it.
- **Microsoft's view.** Microsoft tracks overlapping activity as Storm-2562 but has not, as far as we found, published its own analysis.
- **CVE details.** Secondary sources give severity scores and catalogue dates that the GTIG report does not contain.

## The bottom line

FLASHHILL breaks the old rule that a reboot cleans a NetScaler: it lives in the bootloader and uses a trojanized tar to survive upgrades. PLUME CASTLE paired it with stolen ASP.NET keys and a memory-only toolkit, so every layer had its own way back in. If a NetScaler or SharePoint server in your estate was exposed between 2025 and mid-2026, check it against GTIG's file paths and YARA rules, and treat a confirmed hit as a rebuild, not a patch.

## Sources

- [Google Threat Intelligence Group: PLUME CASTLE deploys FLASHHILL bootkit and COLDSTART memory-only framework](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework)
- [Cyber Press: Google warns China-linked hackers use FLASHHILL and COLDSTART malware](https://cyberpress.org/google-exposes-china-linked-malware/)
- [HOL: FLASHHILL NetScaler bootkit and SharePoint CVE-2026-56164 key theft](https://hol.org/blog/plume-castle-flashhill-netscaler-bootkit)
- [CyberScoop: Google's new threat actor naming system](https://cyberscoop.com/google-threat-actor-naming-system/)
- [CyberScoop: Citrix NetScaler zero-day attacks went three weeks undetected](https://cyberscoop.com/citrix-netscaler-zero-day-attacks-three-weeks-undetected/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
