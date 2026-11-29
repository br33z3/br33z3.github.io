---
title: "AuditTeam Ransomware: Extortion Billed as an Audit Fee"
short_title: "AuditTeam Ransomware"
description: "AuditTeam ransomware encrypts files, then bills victims an 'Audit & Consulting fee'. Kaspersky found its OpsAgent toolkit in 7 countries. How to detect it."
date: 2026-11-30
order: 113
image: /assets/images/experimental/auditteam-ransomware-opsagent-audit-fee.png
image_alt: "AuditTeam ransomware and its OpsAgent framework, which disguises extortion as a security audit fee"
tags: [AuditTeam ransomware, OpsAgent, Kaspersky GReAT, ransomware, EDR killer, threat intelligence, threat detection]
tldr:
  - "AuditTeam is a ransomware group that frames its ransom as an 'Audit & Consulting fee'. Its note looks like an audit log and offers a vulnerability report in exchange for payment. Kaspersky published the research on 18 November 2026."
  - "Kaspersky confirmed victims in seven countries and territories (China, Finland, Hong Kong, Italy, the Philippines, Russia and Senegal) between January and October 2026. Leak-site trackers list far more: ransomware.live counted 70 claimed victims in 20 countries."
  - "The group's custom OpsAgent implant, which Kaspersky says rivals Cobalt Strike in functionality, was rewritten from C++ to Rust during the campaign. A signed antivirus driver kills about 220 security, backup and database processes before encryption."
  - "Defenders should hunt for kvcore.sys driver installs, syscache.dat files in Windows cache folders, msiexec.exe processes with network activity, and service-stop bursts against databases and backups."
faq:
  - q: "What is AuditTeam ransomware?"
    a: "AuditTeam is a ransomware group active since at least January 2026. It encrypts victims' files and steals data, then presents its ransom as an 'Audit & Consulting fee' for a vulnerability report. Kaspersky attributes the OpsAgent campaign to it with high confidence."
  - q: "What is OpsAgent?"
    a: "OpsAgent is AuditTeam's custom post-exploitation framework, designed to look like a penetration testing utility. It handles files, processes, process injection, token theft, keylogging, screenshots, lateral movement and tunnelling, and has modules for killing security software and encrypting files."
  - q: "Which countries has AuditTeam targeted?"
    a: "Kaspersky confirmed victims in China, Finland, Hong Kong, Italy, the Philippines, Russia and Senegal. The group's leak site claims victims in more countries, and ransomware.live counted 70 claimed victims across 20 countries by 29 November 2026, with Russia the largest at 19."
  - q: "Is the AuditTeam 'audit fee' a real security service?"
    a: "No. The ransom note is formatted like an audit log, but it arrives after files are already encrypted and data has been stolen. Treat it as a standard double-extortion ransom demand and follow your ransomware incident response plan."
  - q: "How does OpsAgent disable EDR?"
    a: "It installs a legitimately signed kernel driver disguised as a Beijing Jiangmin Antivirus component, kvcore.sys, and asks it to terminate processes from a list of about 220 names. The list covers antivirus, EDR, Sysmon, Splunk and Wazuh agents, backup tools and databases."
  - q: "Was OpsAgent written with AI?"
    a: "Kaspersky says several code patterns suggest LLM-assisted development, such as uniform injection code and API names left in memory before hashing. It presents this as a likely assessment, not proof, and there is no sign of an autonomous AI attack."
  - q: "How do I detect AuditTeam OpsAgent?"
    a: "Look for kvcore.sys being installed as a driver, syscache.dat files in Windows cache and CLR folders, C:\\Users\\Public\\kv_dbg.log, msiexec.exe or notepad.exe making outbound WebSocket connections to CloudFront, and mass termination of security and database processes."
  - q: "What is Kaspersky's detection name for OpsAgent?"
    a: "Kaspersky's press release gives HEUR:Backdoor.Win64.OpsAgent.gen as the detection name for the framework."
---

The ransom note reads like an audit report. AuditTeam, a ransomware group Kaspersky exposed on 18 November 2026, encrypts a company's files and then asks for an "Audit & Consulting fee" in exchange for a list of the weaknesses it used to get in.

In short: AuditTeam ransomware is double extortion dressed up as a security service. Behind the polite invoice is OpsAgent, a custom implant that Kaspersky says rivals Cobalt Strike, plus a signed driver that kills about 220 security, backup and database processes before encryption starts.

* TOC
{:toc}

## What is AuditTeam ransomware?

AuditTeam is a financially motivated ransomware group that has been active since at least January 2026. Kaspersky's Global Research and Analysis Team (GReAT) says it compromised dozens of organisations in at least seven countries and territories between January and October 2026, and attributes the OpsAgent campaign to the group "with high confidence".

Kaspersky bases that attribution on three things: the ransom note format and its "Audit & Consulting fee" wording, which it describes as unique to the group; a Tor-based leak site listing targeted organisations; and the group's habit of framing its work as remediation reports.

### What is double extortion?

Double extortion means the attacker both encrypts files and steals a copy of the data, then threatens to publish the stolen data if the victim does not pay. AuditTeam follows this model. Its note offers two paths: pay and receive a vulnerability report, or face publication of the data and notification of clients, partners and regulators, according to Kaspersky's press release.

### Where did the group first appear?

Open sources first mentioned AuditTeam in March 2026, according to Kaspersky, which cites dbdigest.com. Kaspersky itself first saw OpsAgent activity on 10 March 2026, in an attack on an organisation in Hong Kong. On 25 June 2026, the threat intelligence site DeXpose reported that the group had listed a Russian organisation on its leak site.

## How does the 'audit fee' ransom note work?

The note is written to look like an audit log and is addressed to executives and legal and compliance staff, according to Kaspersky. It does not mention encryption at all. That is a deliberate framing: by the time anyone reads it, the cryptor module has already run.

Victims contact the group through a Tor site using an "Audit ID". Kaspersky did not publish ransom amounts. The group says its mission is to educate organisations through exploitation and remediation reports, which Kaspersky calls distinctive among ransomware operators.

### Why the framing matters

The pitch targets the people who sign off on payments. A message that reads like a consultant's invoice, sent to legal and compliance teams, may feel less like paying criminals. It is still a ransom, and paying it funds the next intrusion. Gridinsoft, which summarised Kaspersky's findings, puts it plainly: do not treat the sender as a legitimate auditor.

## What is OpsAgent?

OpsAgent is AuditTeam's own post-exploitation framework, the tool that controls a compromised machine after the first foothold. Kaspersky describes it as built to resemble a penetration testing utility and says it "rivals Cobalt Strike in functionality".

An implant is the piece of malware that runs on the victim's machine and takes orders from the attacker's command-and-control (C2) server. The C++ implant Kaspersky analysed is version 5.2.8. During the campaign the group rewrote it in Rust, producing what Kaspersky calls OpsAgent-rs.

<figure>
  <img src="/assets/images/experimental/auditteam-ransomware-opsagent-audit-fee-attack-chain.svg" alt="Eight-stage OpsAgent attack chain from loader to the audit-fee ransom note" width="1200" height="675" loading="lazy">
  <figcaption>OpsAgent covers the whole intrusion, from the first loader to the audit-style ransom note. Data: Kaspersky GReAT.</figcaption>
</figure>

### Three loaders, one payload

A loader, or stager, is a small program whose only job is to unpack and start the main implant. Kaspersky found three:

| Loader | First found | How it runs OpsAgent |
|---|---|---|
| C loader | April 2026 | Injects into a new msiexec.exe process |
| .NET loader | June 2026 | Injects into msiexec.exe via an APC call |
| Rust loader | September 2026 | Runs the payload inside its own process |

The C and .NET loaders are obfuscated with OLLVM control-flow flattening, a technique that scrambles program logic to slow down analysts.

### What the implant can do

Kaspersky's command table lists 46 text commands by our count, grouped into file and process handling, process injection, token theft and privilege escalation, screenshots and keylogging, lateral movement, and network pivoting. Heavy tasks such as running mimikatz or a pass-the-hash session are started as background jobs in separate processes, with the tooling streamed from the C2 server rather than stored in the implant.

Pass-the-hash is a technique where an attacker logs in with a stolen password hash instead of the password itself. Mimikatz is a well-known credential dumping tool.

One injection mode stands out. Kaspersky describes a "DbgInjector" method that starts a process in a debugging state and uses a hardware breakpoint to redirect it into the attacker's code without creating a new thread, which avoids a common EDR signal.

### How the Rust version changed

OpsAgent-rs keeps most commands but switches command names to numbers, adds interactive shells, and drops the pivoting commands. It starts by polling its server over HTTP and can upgrade to a persistent, encrypted WebSocket connection. It also moved from AES-CBC to AES-GCM for its configuration.

## How does OpsAgent find its C2 server?

OpsAgent can read its C2 address from a public GitHub repository, where it is stored encrypted inside a README file. This is a dead drop resolver: the attacker posts the real server address on a trusted public site, and the implant looks it up there, so the operator can change servers without rebuilding the malware.

The servers themselves sit behind Amazon CloudFront. Kaspersky notes that CloudFront IP addresses are shared with legitimate sites, so they cannot serve as reliable indicators on their own, and blocking them is impractical.

The repository saw commits until 29 September 2026 and was removed in November. Kaspersky warns that the newest Rust implants ship with the GitHub lookup turned off, so removing the repository does not mean the campaign has ended. A similar trust-the-platform idea appears in [GitDoor and GraphDoor, which hid C2 in GitHub and SharePoint](/experimental/gitdoor-graphdoor-backdoors-github-sharepoint-c2/).

## How does the EDR killer work?

Before encryption, OpsAgent installs a kernel driver disguised as a component of Beijing Jiangmin Antivirus, a Chinese security product. It is named kvcore.sys and carries a valid digital signature, which Kaspersky says helps it load. The implant then sends the driver a process name, and the driver terminates it.

This is a form of bring your own vulnerable driver (BYOVD): attackers load a signed driver that Windows trusts and abuse its kernel access to switch off defences. The kill list has about 220 entries covering:

- antivirus and EDR products, including Microsoft Defender
- logging and monitoring, including Sysmon, Splunk and Wazuh agents
- remote access tools such as TeamViewer
- backup software, including Veeam and Acronis
- databases such as SQL Server, MySQL, MongoDB and Redis

### The cryptor

The encryption module uses AES-CBC or ChaCha20, chosen by a command-line flag, with a unique key for every file. Those keys are protected with X25519 key exchange against a public key embedded in the binary, so victims cannot recover files without the attacker's private key.

Before encrypting, it stops databases and Veeam, deletes Windows shadow copies, empties the recycle bin and wipes temp folders. Any file it deletes is first overwritten with random data, which defeats file recovery tools.

<figure>
  <img src="/assets/images/experimental/auditteam-ransomware-opsagent-audit-fee-key-numbers.svg" alt="Key numbers: 46 implant commands, about 220 killed processes, 7 confirmed and 70 claimed victims" width="1200" height="675" loading="lazy">
  <figcaption>Kaspersky confirmed seven countries, while the group's own leak site claims ten times as many victims. Data: Kaspersky GReAT, ransomware.live.</figcaption>
</figure>

## Was OpsAgent built with AI?

Probably in part, according to Kaspersky, but that is an assessment rather than proof. The researchers point to code patterns that suggest LLM-assisted development: every injection command shares near-identical structure, and Windows API names are resolved by hash but sometimes left in memory in plain text first.

Kaspersky researcher Leonid Bezvershenko argues in the press release that frameworks like this used to need a dedicated engineering team and were mostly seen with state-backed APT groups. In his words, OpsAgent shows "an LLM can now cover part of that work".

There is no claim that an AI agent ran the attacks. For a case where autonomous agents did run intrusions, see [Kubernetes AI agent attacks on 7 EKS clusters](/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks/).

## Who is affected?

Kaspersky confirmed victims in seven countries and territories: China, Finland, Hong Kong, Italy, the Philippines, Russia and Senegal. It says the victims all come from different industries and does not name sectors. The leak site adds claims in Turkey, Thailand, Ukraine, Argentina, South Korea, Japan and Spain.

Independent leak-site tracking shows a larger footprint. On 29 November 2026, ransomware.live listed 70 AuditTeam victims across 20 countries, with Russia the largest at 19, followed by Italy at 9 and South Korea at 5. Technology was the most common listed sector at 14 victims. The most recent listings were dated 9 November.

<figure>
  <img src="/assets/images/experimental/auditteam-ransomware-opsagent-audit-fee-leak-site-countries.svg" alt="Bar chart of AuditTeam leak-site victims by country, led by Russia with 19" width="1200" height="675" loading="lazy">
  <figcaption>Russia accounts for more than a quarter of AuditTeam's leak-site claims. Data: ransomware.live, group claims, not verified intrusions.</figcaption>
</figure>

Leak-site numbers are what the group says, not confirmed incidents, and ransomware.live's own profile text still describes the group as having about five victims, which contradicts its 70 listings.

### How to check your exposure

Initial access is not described in Kaspersky's report, so there is no single patch to apply. Check instead whether any of the indicators below appear in your environment, and review whether your EDR blocks loading of known abused drivers.

<figure>
  <img src="/assets/images/experimental/auditteam-ransomware-opsagent-audit-fee-timeline.svg" alt="Timeline of the AuditTeam OpsAgent campaign from January to November 2026" width="1200" height="675" loading="lazy">
  <figcaption>The group kept developing OpsAgent throughout 2026, ending with a Rust rewrite. Data: Kaspersky GReAT.</figcaption>
</figure>

## How do you detect AuditTeam OpsAgent?

Kaspersky publishes six file hashes, eight file paths, two CloudFront domains, one IP address and one GitHub URL in the [Securelist report](https://securelist.com/auditteam-opsagent-forced-audit/122031/). Use that list for matching. Beyond it, these behaviours are worth hunting.

### Files and drivers

- **Driver installs:** kvcore.sys in `C:\Windows\System32\drivers\`. Watch Sysmon event 6 (driver loaded) and Windows System log event 7045 (new service installed).
- **Staging files:** syscache.dat in `C:\ProgramData\Microsoft\Windows\Caches\`, in a user's `AppData\Local\Microsoft\Windows\Caches\` or `AppData\Local\Microsoft\CLR_v4.0\`, or in temp folders.
- **Debug log:** `C:\Users\Public\kv_dbg.log`.

Gridinsoft rightly cautions that these names should be judged by path, hash and execution history, not by name alone.

### Processes and network

- msiexec.exe started with no installer package, or making outbound connections. notepad.exe making network connections is another strong signal, since OpsAgent uses it to host keylogging.
- Long-lived WebSocket over TLS sessions from workstations to cloudfront.net subdomains that are not used by your business applications.
- Endpoint traffic to raw.githubusercontent.com or GitHub README pages from processes that are not browsers or developer tools.
- Named pipe creation followed by shellcode in a newly spawned process.

### Impact signals

- Many security, backup and database processes stopping within seconds.
- vssadmin or WMI shadow copy deletion, recycle bin emptying and temp folder wipes.
- A ransom note formatted as an audit log.

### ATT&CK mapping

Kaspersky does not publish MITRE ATT&CK IDs. The mapping below is ours, based on the behaviours it describes.

| Behaviour | ATT&CK technique |
|---|---|
| Injection into msiexec.exe | T1055 Process Injection |
| Token theft and impersonation | T1134 Access Token Manipulation |
| Pass-the-hash | T1550.002 Pass the Hash |
| Keylogging and screenshots | T1056.001, T1113 |
| C2 address in a GitHub README | T1102.001 Dead Drop Resolver |
| SOCKS tunnelling and pivots | T1090 Proxy |
| Signed driver kills EDR | T1562.001 Disable or Modify Tools |
| Shadow copy deletion | T1490 Inhibit System Recovery |
| File encryption | T1486 Data Encrypted for Impact |

## How do you mitigate AuditTeam attacks?

1. **Block vulnerable and abused drivers.** Turn on Microsoft's vulnerable driver blocklist and enforce driver allowlisting with WDAC where possible. Add the kvcore.sys hash from Kaspersky's report.
2. **Turn on tamper protection** in your EDR, and alert when an agent stops reporting rather than waiting for an alert from it.
3. **Keep immutable, offline backups** and test restores. The cryptor targets Veeam and Acronis and deletes shadow copies.
4. **Forward logs off the host.** Sysmon, Splunk and Wazuh agents are on the kill list, so central collection preserves the evidence of the attack.
5. **Restrict egress** from servers to known destinations, so an implant cannot reach CloudFront or GitHub freely.
6. **Assume data theft** if you find the note, and follow the CISA #StopRansomware guide for containment and reporting.

## How does AuditTeam compare with other recent threats?

AuditTeam is not the only group this month to pair a custom toolkit with suspected LLM help or to kill EDR with drivers. The table compares it with cases from Kaspersky's own Citrus report and earlier articles on this site.

| | AuditTeam (OpsAgent) | Citrus | GodDamn EDR killer | AdaptixC2 users |
|---|---|---|---|---|
| Tooling | Custom C++ then Rust implant | Public tools, Sn00py encryptor | Packaged driver kit | Open-source red team C2 |
| EDR evasion | One signed driver, about 220 targets | Disables AV via GPO and consoles | 61 drivers, 406 targets | Depends on operator |
| AI role | Likely LLM-assisted code | LLM-style script comments | Not reported | Not reported |
| Extortion pitch | Audit fee and report | 72-hour deadline, data leak | Ransomware | Ransomware and espionage |

The GodDamn kit, covered in [GodDamn EDR killer: 61 drivers, one way into the kernel](/experimental/goddamn-edr-killer-61-vulnerable-drivers/), relies on volume. OpsAgent relies on one trusted driver. Most crews reuse free frameworks, as in [AdaptixC2 running real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/). AuditTeam built its own, which Kaspersky says was until recently an APT-scale effort. For the wider picture, see [Q3 2026 ransomware: Qilin or The Gentlemen?](/experimental/q3-2026-ransomware-reports-qilin-gentlemen/).

## What is still unknown?

- **Initial access.** Kaspersky does not say how AuditTeam gets in, which is the most useful fact for prevention.
- **Victim count.** Kaspersky says dozens of organisations. ransomware.live lists 70 claims. Neither figure is a verified incident count.
- **Who the group is.** Kaspersky does not link AuditTeam to any other named group or country.
- **Ransom amounts and payments.** Not published.
- **Whether the campaign continues.** Kaspersky saw activity through October, and ransomware.live shows listings into November, but the leak site was offline on 29 November.
- **Independent analysis.** Every technical detail comes from Kaspersky. Other coverage so far restates its findings.

## The bottom line

AuditTeam's audit-fee note is marketing for an ordinary double-extortion attack, built on a custom implant that a ransomware crew would once have struggled to write. Treat the note as a ransom demand, block abused drivers, and hunt for kvcore.sys, stray syscache.dat files and msiexec.exe talking to the internet.

## Sources

- [Kaspersky Securelist: The forced audit, how AuditTeam's OpsAgent framework masks ransomware as consulting](https://securelist.com/auditteam-opsagent-forced-audit/122031/)
- [Kaspersky press release: AuditTeam ransomware campaign spanning Europe, Asia and Africa](https://www.kaspersky.com/about/press-releases/kaspersky-uncovers-auditteam-ransomware-campaign-spanning-europe-asia-and-africa)
- [Gridinsoft: AuditTeam ransomware calls its ransom an audit fee](https://blog.gridinsoft.com/auditteam-opsagent-ransomware-audit-fee/)
- [ransomware.live: AuditTeam group profile](https://www.ransomware.live/group/auditteam)
- [DeXpose: AuditTeam leak-site listing, 18 August 2026](https://www.dexpose.io/?p=41666)
- [Kaspersky Securelist: Citrus ransomware](https://securelist.com/citrus-ransomware/121879/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
