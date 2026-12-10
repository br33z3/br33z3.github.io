---
title: "Emperador Ransomware SystemKiller: 1,210 EDR Targets"
short_title: "Emperador SystemKiller"
description: "Emperador ransomware uses SystemKiller, an EDR killer with a Microsoft-signed driver and 1,210 hashed targets, to blind 30+ security vendors. How to detect it."
date: 2026-12-10
order: 360
image: /assets/images/experimental/emperador-ransomware-systemkiller-edr-killer.png
image_alt: "Emperador ransomware SystemKiller EDR killer summary card with 1,210 targets and a signed driver"
tags: [Emperador ransomware, SystemKiller, EDR killers, BYOVD, Symantec, threat intelligence, ransomware detection]
tldr:
  - "Symantec's Threat Hunter Team reported on 9 December 2026 that the Emperador ransomware group, which it tracks as Imperialis, uses a previously undocumented EDR killer called SystemKiller."
  - "SystemKiller is an extended version of the public DefenderKiller project. It loads a genuine Microsoft-signed driver, KSLDriver.sys, and kills any process whose name hash matches one of 1,210 entries, covering at least 30 security vendors."
  - "In the attack Symantec analysed, the group breached a financial services firm in Asia and used it to reach a high-tech manufacturer in the same corporate group, then ran a Rust encryptor that uses ChaCha20."
  - "Symantec blocked SystemKiller everywhere it appeared at the financial firm and blocked the encryptor on all but two computers. Driver blocklists and alerts on new kernel services are the key defences."
faq:
  - q: "What is SystemKiller?"
    a: "SystemKiller is an EDR killer used by the Emperador ransomware group. Symantec says it is a modified, extended version of the open-source DefenderKiller project that loads a Microsoft-signed kernel driver and terminates security software from at least 30 vendors."
  - q: "Is SystemKiller signed by Microsoft?"
    a: "The tool itself is not described as signed. The driver it carries, KSLDriver.sys, has a genuine Microsoft signature and a 2011 compile timestamp, which is why Windows will load it. That is a bring-your-own-vulnerable-driver technique."
  - q: "Which security products does SystemKiller target?"
    a: "Symantec resolved 138 of its 1,210 hashed process names. They include Microsoft Defender, Symantec, CrowdStrike Falcon, SentinelOne, Sophos, ESET, Kaspersky, McAfee, Trellix, Trend Micro, Bitdefender, Qihoo 360, Tencent and Huorong."
  - q: "Who is the Emperador ransomware group?"
    a: "Emperador is an extortion and ransomware operation active since at least August 2026. Symantec tracks it as Imperialis and counts at least 60 victims on its leak site; BleepingComputer counts 63. It recently claimed an attack on Nestle."
  - q: "Is Emperador a Russian ransomware group?"
    a: "Its encryptor skips 12 CIS countries and its manifesto says many members come from there, but Symantec rates a Russian or CIS origin only as a low-confidence assessment. No source names individuals."
  - q: "How does the Emperador encryptor work?"
    a: "Symantec says it is written in Rust and uses ChaCha20 with a hardcoded 32-byte key per build and a random nonce per file. It has header, partial and full modes, deletes shadow copies and backups, and can encrypt network shares."
  - q: "How do I detect SystemKiller?"
    a: "Alert on a new kernel driver service named SystemKiller, on KSLDriver.sys written to a temp folder, on mass termination of security processes and on security services set to disabled. Symantec publishes 28 file hashes for matching."
  - q: "Did Emperador use AI to build its tools?"
    a: "Symantec says some scripts show versioned, iterative development consistent with AI-assisted authoring, but found no prompts, comments or autonomous agent, and no conclusive evidence that AI was used in the attacks."
---

The Emperador ransomware group carries a kill list of 1,210 security processes, and the key that lets it reach them is a kernel driver Microsoft signed in 2011. That is the finding at the centre of a Symantec report published on 9 December 2026, two days after the same group put Nestle on its leak site.

In short: SystemKiller is Emperador's EDR killer, a tool that loads a genuine Microsoft-signed driver and uses it to shut down antivirus and endpoint detection and response (EDR) products from at least 30 vendors before the ransomware runs. Symantec's Threat Hunter Team first reported it on 9 December 2026 in a post titled "One Breach, Two Victims", and BleepingComputer covered it the same day. Symantec tracks the group as Imperialis; Emperador is the name the group uses itself.

This article explains what SystemKiller is and how it works, what happened in the attack Symantec investigated, how the Emperador encryptor behaves, how SystemKiller compares with other EDR killers, and what defenders should hunt for now.

* TOC
{:toc}

## What is the Emperador ransomware SystemKiller tool?

SystemKiller is a custom EDR killer that Symantec says it had not seen before in its telemetry or in public reporting. An EDR killer is a tool that attackers run with administrator rights to switch off security software, so that their ransomware or other payload can run without being stopped.

Symantec describes SystemKiller as a modified and extended version of DefenderKiller, an open-source project on GitHub published as `redteamfortress/DefenderKiller`. The GitHub API shows the repository was created in June 2026 and had 68 stars and 20 forks at the time of writing, with no licence file. Its own description says it terminates processes from the kernel with a Microsoft-signed driver.

SystemKiller keeps the base project's driver, driver-loading routine and registry setup. Emperador's developers added an embedded encrypted copy of the driver, a hash-based target table, four run modes (auto, once, loop and list), retries and a `--kill-svc` option that also disables security services.

<figure>
  <img src="/assets/images/experimental/emperador-ransomware-systemkiller-edr-killer-key-figures.svg" alt="Four headline figures about SystemKiller including its 1,210-entry kill list and 30 vendors" width="1200" height="675" loading="lazy">
  <figcaption>SystemKiller's kill list is about three times longer than the part researchers could decode. Data: Symantec Threat Hunter Team.</figcaption>
</figure>

### Who is Emperador?

Emperador is a ransomware and data extortion operation that has been active since at least August 2026. Symantec says it had claimed over sixty victims by the end of November, and BleepingComputer counted 63 on the leak site. The attacks Symantec investigated were centred in Asia.

The group describes itself as an apolitical ransomware-as-a-service (RaaS) operation, meaning it rents its encryptor to affiliates who carry out the break-ins, according to its manifesto as reported by BleepingComputer. The same group claimed Nestle on 6 December, which we covered in [the Nestle cyberattack and Emperador's 80 million dollar ransom claim](/experimental/nestle-cyberattack-emperador-80-million-ransom/). Symantec's report does not mention Nestle, and nothing public links SystemKiller to that case.

## How does SystemKiller work?

SystemKiller uses a technique called BYOVD, short for bring your own vulnerable driver. The attacker brings a legitimately signed kernel driver that has a dangerous capability, loads it, and then asks the driver to do things a normal program cannot, such as killing a protected security process.

Symantec's analysis describes the sequence below.

<figure>
  <img src="/assets/images/experimental/emperador-ransomware-systemkiller-edr-killer-how-it-works.svg" alt="Six-step flow showing how SystemKiller loads a signed driver and kills matched processes" width="1200" height="675" loading="lazy">
  <figcaption>Every step after the driver loads happens on a five-second loop, so restarted agents are killed again. Data: Symantec Threat Hunter Team.</figcaption>
</figure>

### The signed driver

The tool carries an XOR-encrypted copy of KSLDriver.sys. Symantec says the driver has a genuine Microsoft signature and a compile timestamp from September 2011. SystemKiller decrypts it with a 16-byte key, writes it to a temporary folder and registers it as a kernel driver service named SystemKiller.

It also sets a registry value that allows its own process to talk to the driver. Because the driver is signed, Windows loads it unless a driver blocklist or application control policy says otherwise.

### The hashed kill list

SystemKiller does not store product names in plain text. It lowercases each running process name, hashes it with 64-bit FNV-1a, and checks the result against a table of 1,210 hashes. FNV-1a is a fast, non-cryptographic hash function; using it hides the target list from anyone running a simple string search on the file.

When a hash matches, the tool sends a control code to the driver, which ends the process from kernel mode. It retries up to three times. With `--kill-svc` it also sets the matching security services to disabled and stops them.

### Run modes

Symantec lists four modes: auto, once, loop and list. The default loop repeats the sweep every five seconds. In the attack it investigated, the operators ran the tool in "once" mode with `--kill-svc` just before scheduling the encryptor.

## Which security vendors does SystemKiller target?

Symantec cracked 138 of the 1,210 hashes. Those 138 names belong to at least 30 vendors, including Microsoft Defender, Symantec, CrowdStrike Falcon, SentinelOne, Sophos, ESET, Kaspersky, McAfee, Trellix, Trend Micro and Bitdefender, plus the Chinese vendors Qihoo 360, Tencent and Huorong. One entry matched the OllyDbg debugger, an analysis tool rather than a security product.

The other 1,072 entries are unresolved. Symantec expects them to cover more security, backup and analysis tools. If your product is not in the published names, do not assume it is safe; the list is mostly unread.

| SystemKiller kill list | Count |
|---|---|
| Hashed process names in the table | 1,210 |
| Names resolved by Symantec | 138 |
| Names still unresolved | 1,072 |
| Vendors identified in resolved names | at least 30 |
| Retries per process | up to 3 |
| Default loop interval | 5 seconds |

Symantec also reports a limit: SystemKiller's attempt to stop Symantec's own products failed, and the vendor's antivirus blocked the tool on every computer at the financial firm where it appeared.

## What happened in the Emperador attack Symantec investigated?

Symantec's report is titled "One Breach, Two Victims" because the attackers used a foothold at a financial services organisation in Asia to reach a high-tech manufacturer owned by the same corporate group. Both companies sit in the UTC+8 time zone. Symantec does not say how the attackers first got in.

<figure>
  <img src="/assets/images/experimental/emperador-ransomware-systemkiller-edr-killer-timeline.svg" alt="Timeline of the Emperador intrusion from 25 October to encryption on 13 November 2026" width="1200" height="675" loading="lazy">
  <figcaption>About 19 days passed between the first visible preparation and encryption at the sister company. Data: Symantec Threat Hunter Team.</figcaption>
</figure>

### Preparing the first network

On 25 October 2026, a registry value called LocalAccountTokenFilterPolicy was set to 1 on about 98 machines at the financial firm, mostly within four hours. This setting lets local administrator accounts authenticate remotely with full rights, which makes pass-the-hash attacks (logging in with a stolen password hash instead of the password) far easier.

On 8 November, PowerShell scripts ran as scheduled tasks on two computers, with 11 variants during the day. The operators tested NetBird, a WireGuard-based mesh VPN, and Cloudflare tunnels as ways out of the network. That evening they ran remote commands in a pattern matching Impacket's wmiexec and profiled domain controllers, forests, sites and trusts.

### Crossing to the sister company

The same day, a script on one computer tried six usernames with one password against the manufacturer's GlobalProtect VPN portal, and five username and password pairs against a PAN-OS firewall management login. Symantec says the attackers appear to have carried credentials over from the first network. A credential harvester then ran.

Symantec saw nothing for three days, from 9 to 11 November.

### Encryption

On 12 November, RemCom (an open-source PsExec alternative) and the Chisel tunnelling tool were written to a computer and blocked. Chisel then appeared on a machine at the manufacturer with relay scripts. Late that day the operators ran SystemKiller in "once" mode and created a scheduled task named WUCache to launch the encryptor as SYSTEM after a 1,468-second delay, landing early on 13 November local time.

Within about a minute, SystemKiller and the encryptor were written to two more computers at the manufacturer. On 13 November, back at the financial firm, the SAM, SYSTEM and SECURITY registry hives were saved on one machine, and a script searched SYSVOL for iDRAC server management credentials.

## How does the Emperador encryptor work?

Symantec says the encryptor is written in Rust and uses the ChaCha20 cipher with one hardcoded 32-byte key per build and a random nonce per file, stored in a footer. It found two builds with different keys. BleepingComputer also reports Linux builds; Symantec's report does not mention Linux.

### Encryption modes

| Mode | What is encrypted |
|---|---|
| Header (default) | First 4,096 bytes of each file |
| Partial | First half of each file |
| Full | Whole file, used in at least one attack |

The operators claim on their leak site that the encryptor handles 100,000 files in 103.47 seconds, according to BleepingComputer. That is the group's own claim and has not been independently tested.

### What it does before encrypting

Before it encrypts, the payload deletes shadow copies, the backup catalogue, restore points and event logs. It adds Microsoft Defender exclusions, turns off the Windows firewall, and disables Task Manager, Registry Editor and Safe Mode. It stops database, backup, Exchange and Volume Shadow Copy services plus 32 named processes, persists through a Run key named WindowsUpdate, and can encrypt network shares.

The ransom note asks for Bitcoin or Monero and threatens to leak data and warns of customer lawsuits under privacy law. The configuration contains no command and control server and no wallet address. Code for virtual machine detection and junk-code injection exists but is switched off in the analysed build.

### The CIS exclusion

The encryptor skips 12 countries: Armenia, Azerbaijan, Belarus, Georgia, Kazakhstan, Kyrgyzstan, Moldova, Russia, Tajikistan, Turkmenistan, Ukraine and Uzbekistan. The group's manifesto says this is because many developers and affiliates come from there. Symantec assesses a Russian or CIS origin with low confidence only.

## How does SystemKiller compare with other EDR killers?

SystemKiller is one of several EDR killers documented in recent weeks. The table compares it with two we covered: [the GodDamn EDR killer that packs 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/) and [the Lindnor backdoor case where Anubis operators dropped 13 EDR killers](/experimental/lindnor-backdoor-anubis-ransomware-byovd/).

<figure>
  <img src="/assets/images/experimental/emperador-ransomware-systemkiller-edr-killer-kill-lists.svg" alt="Bar chart comparing SystemKiller's 1,210-entry kill list with GodDamn edr.exe's 406 entries" width="1200" height="675" loading="lazy">
  <figcaption>SystemKiller's target table is about three times the size of GodDamn's, though most of it is still unresolved. Data: Symantec, Atos TRC.</figcaption>
</figure>

| | SystemKiller (Emperador) | GodDamn edr.exe | Anubis case (Lindnor) |
|---|---|---|---|
| Reported by | Symantec, 9 Dec 2026 | Atos TRC | Symantec |
| Drivers carried | 1, Microsoft-signed KSLDriver.sys | 61 | 5 vulnerable drivers |
| Target list | 1,210 hashed names | 406 entries | 13 separate killer tools |
| Repeat interval | 5 seconds | 60 to 209 ms | Not stated |
| Based on public code | Yes, DefenderKiller | Not stated in our coverage | Mostly new tools |

The pattern across all three is the same: attackers with admin rights load a signed kernel driver and use it to kill protected processes. SystemKiller bets on one driver that carries Microsoft's own signature, while GodDamn brings dozens and tries until one loads. Hashing the target names is SystemKiller's main concealment trick. For a driverless route to the same goal, see [PPLhost, Unit 42's admin-to-PPL proof of concept](/experimental/pplhost-edr-tampering-ppl-bypass/).

## Did Emperador use AI to build its tools?

Possibly, but it is not proven. Symantec says the operators' scripts were developed in versions with consistent, machine-readable output, and task numbers such as i246, i279 and i491 increased across both victims. It calls this consistent with AI-assisted authoring.

Symantec also says it found no prompts, comments or autonomous agent, and BleepingComputer notes there is no conclusive evidence that AI was used in the attacks. Treat this as a hypothesis, not a finding.

## How do you detect SystemKiller and Emperador activity?

Symantec does not publish a MITRE ATT&CK mapping. The behaviours below come from its report; the technique IDs are our mapping for defenders.

### Driver and EDR tampering

- A new kernel driver service named `SystemKiller`, or `KSLDriver.sys` written to a temporary folder and then loaded (T1543.003, T1068).
- Many security processes ending within seconds, then again after restart (T1562.001).
- Security services switched to disabled, Defender exclusions added and the Windows firewall turned off (T1562.001, T1562.004).

### Lateral movement and staging

- LocalAccountTokenFilterPolicy set to 1 on many machines in a short window (T1112, enabling T1550.002).
- Scheduled tasks and output files that match Impacket smbexec, wmiexec or atexec naming (T1053.005, T1047).
- Payloads rebuilt from `.tt` chunk files with `copy /b`, or fetched from an internal server with BITSAdmin or Certutil (T1105, T1197).
- RemCom, Chisel, NetBird or Cloudflare tunnel binaries on servers that should not run them (T1572).
- Password spraying against GlobalProtect VPN portals or PAN-OS management logins from inside the network (T1110.003).

### Impact

- A scheduled task named `WUCache` running as SYSTEM, or a Run key named `WindowsUpdate` pointing at an unknown binary (T1053.005, T1547.001).
- Shadow copy, backup catalogue and event log deletion (T1490, T1070.001).
- SAM, SYSTEM and SECURITY hives saved to disk (T1003.002).

Symantec publishes 28 SHA-256 file hashes covering encryptor builds, SystemKiller samples (file names include systemkiller.exe, k1.exe, sk.exe and ekd.exe), KSLDriver.sys, Chisel, PowerShell scripts and NetBird or Cloudflare tunnel tasks, plus one Tor leak site address. Use the [Symantec report](https://www.security.com/threat-intelligence/emperador-ransomware-pivots-affiliate) for the full list.

## How to protect against Emperador ransomware

1. **Block KSLDriver.sys now.** Add its hash from Symantec's list to your driver blocklist or Windows Defender Application Control policy, and turn on the Microsoft vulnerable driver blocklist.
2. **Alert on new kernel services.** Any new driver service created outside a change window, especially from a temp path, deserves immediate triage.
3. **Turn on tamper protection** in your EDR and alert when an agent stops reporting, not only when it raises an alert.
4. **Separate credentials across companies in a group.** Symantec's closing advice warns against sharing administrator credentials or remote-access infrastructure between related organisations, which is exactly how this attack spread.
5. **Lock down VPN and firewall logins.** Require MFA on GlobalProtect and restrict PAN-OS management interfaces to a dedicated admin network.
6. **Keep LocalAccountTokenFilterPolicy at 0** and use LAPS so local admin passwords differ on every machine.
7. **Protect backups offline.** The encryptor deletes shadow copies and backup catalogues first, so only offline or immutable copies survive.

## Open questions

- **How did Emperador get in?** Symantec describes a foothold at the financial firm but not how it was obtained.
- **What is in the other 1,072 hashes?** Most of the kill list is unresolved.
- **Is there a Linux build?** BleepingComputer says yes; Symantec's report does not mention it.
- **How many victims?** Symantec says at least 60, BleepingComputer counts 63.
- **Is the Nestle case linked?** No source ties SystemKiller or this intrusion to the Nestle claim.
- **Was data stolen here?** Symantec names no exfiltration tool in this case.

## The bottom line

SystemKiller shows that Emperador is more than a leak site: it is a working ransomware operation with a custom EDR killer built on public code and a genuine Microsoft-signed driver. The defence is not new but is still often missing: block known vulnerable drivers, alert on new kernel services and keep credentials separate across sister companies. In this case, an EDR that held its ground stopped most of the damage.

## Sources

- [Symantec Threat Hunter Team: One Breach, Two Victims: Emperador Ransomware Group Pivots to Sister Company](https://www.security.com/threat-intelligence/emperador-ransomware-pivots-affiliate)
- [BleepingComputer: Emperador ransomware uses new SystemKiller tool to disable security](https://bleepingcomputer.com/news/security/emperador-ransomware-uses-new-systemkiller-tool-to-disable-security)
- [GitHub: redteamfortress/DefenderKiller](https://github.com/redteamfortress/DefenderKiller)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
