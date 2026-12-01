---
title: "Citrus Ransomware: The Fake Kaspersky GPO That Encrypts"
short_title: "Citrus Ransomware"
description: "Citrus ransomware gets in with stolen contractor logins, uses LLM-written scripts and pushes a Sn00py encryptor named KasperskyAgent.exe by Group Policy."
date: 2026-12-01
order: 209
image: /assets/images/experimental/citrus-ransomware-toy-ghouls-sn00py-vless.png
image_alt: "Citrus ransomware attack chain from a stolen contractor login to a Sn00py encryptor pushed by Group Policy"
tags: [Citrus ransomware, Toy Ghouls, Sn00py, Kaspersky, Active Directory, threat intelligence, threat detection]
tldr:
  - "Citrus is a previously undocumented ransomware group described by Kaspersky on 11 November 2026. It breaks in with credentials stolen from contractors' employees, over corporate VPNs or internet-facing RDP terminal servers."
  - "After entry it escalates with public exploits for the AD CS flaw CVE-2026-54121 ('Certighost') and CVE-2020-1337, tunnels traffic through Xray VLESS on port 443, and uses comment-heavy scripts that Kaspersky says very likely came from an LLM."
  - "The encryptor is a Go build of the Sn00py ransomware-as-a-service family, packed as KasperskyAgent.exe and pushed to every host through a malicious Group Policy Object. It appends .citrus and gives victims 72 hours to make contact."
  - "Kaspersky sees several similarities to the Toy Ghouls group, including shared tools and victims hit by both at the same time, but the infrastructure does not directly overlap."
faq:
  - q: "What is Citrus ransomware?"
    a: "Citrus is a ransomware group that Kaspersky documented for the first time on 11 November 2026. It enters through compromised contractors, steals credentials, tunnels traffic over VLESS, and encrypts Windows user files with a Sn00py-family encryptor that adds the .citrus extension."
  - q: "Who is behind Citrus ransomware?"
    a: "Kaspersky has not named a person or country behind Citrus. It notes several similarities to the Russian-speaking Toy Ghouls group, including shared tools, the same tool directories and victims compromised by both groups at the same time, but says their infrastructure does not directly overlap."
  - q: "What is Sn00py ransomware?"
    a: "Sn00py is the encryptor family Citrus uses. The Citrus build is written in Go, uses RSA-2048 and ChaCha20, and prints a banner crediting the 'RaaS platform Sn00py', which Kaspersky reads as a sign it is sold or shared as ransomware-as-a-service."
  - q: "How does Citrus ransomware get in?"
    a: "It uses credentials stolen from contractors' employees to log in to the victim's corporate VPN or directly to internet-facing RDP terminal servers. In every case Kaspersky knows of, the contractor account had very limited privileges, so the attackers then exploited known flaws to escalate."
  - q: "Did Citrus use AI in its attacks?"
    a: "Kaspersky says several PowerShell commands and scripts carried explanatory comments typical of LLM output, which attackers rarely write themselves. It calls LLM use very likely for those auxiliary tools. There is no claim of an autonomous AI attack."
  - q: "Can files encrypted by Citrus be decrypted?"
    a: "Kaspersky says decryption is currently impossible without the attackers' private key. Restoring from offline backups that the attackers could not reach is the realistic recovery path."
  - q: "Why are the Citrus files named after Kaspersky?"
    a: "The attackers named their installers and encryptor KasperskyGPO_Deploy_64.exe, KasperskyAgent.exe and similar so they look like a legitimate security agent rollout. Kaspersky says the name does not help them evade detection and its products detect and block the files."
  - q: "How do I detect Citrus ransomware?"
    a: "Watch for new GPOs that disable Defender and Volume Shadow Copy, unexpected files in SYSVOL, scheduled tasks named KasperskyAgentInstallTask or Sysvc, Xray processes, silent AnyDesk installs, wevtutil log clearing and contractor accounts logging in from new locations."
---

The encryptor arrived dressed as a Kaspersky agent, and Kaspersky is the company that wrote it up. Citrus, a ransomware group first documented on 11 November 2026, pushes its payload to every Windows machine in a domain through a Group Policy Object called "Kaspersky GPO", carrying a file named KasperskyAgent.exe.

In short: Citrus ransomware is a contractor-access intrusion set that uses public exploits, Xray VLESS tunnels and likely LLM-written helper scripts, then encrypts files with a Go build of the Sn00py ransomware-as-a-service family. Kaspersky links it loosely to the Toy Ghouls group. Nothing in it is novel, which is exactly why the gaps it uses are worth closing.

* TOC
{:toc}

## What is Citrus ransomware?

Citrus is a ransomware group that Kaspersky describes as "previously undocumented". The report, published on Securelist on 11 November 2026 by Stanislav Larinsky, Vladislav Vlasov and Boris Trefilov, reconstructs its intrusions from initial access through to encryption.

Its toolkit has three distinctive parts, according to Kaspersky: VLESS tunnels that make command-and-control traffic look like HTTPS, an encryptor from the Sn00py family, and the use of large language models (LLMs) to help write scripts during the intrusion.

<figure>
  <img src="/assets/images/experimental/citrus-ransomware-toy-ghouls-sn00py-attack-chain.svg" alt="Six-stage Citrus ransomware attack chain from contractor login to Group Policy encryption" width="1200" height="675" loading="lazy">
  <figcaption>Every stage of a Citrus intrusion relies on public tools or built-in Windows features. Data: Kaspersky Securelist.</figcaption>
</figure>

### What is ransomware-as-a-service?

Ransomware-as-a-service (RaaS) is a model in which one group builds and maintains an encryptor and other groups rent or buy it to run their own attacks. The Citrus encryptor prints a banner ending "Made with RaaS platform Sn00py", which Kaspersky reads as a sign that Sn00py is distributed this way.

### Who does Citrus target?

Kaspersky's report does not give a victim count, names or sectors. It says that Citrus and Toy Ghouls are both Russian-speaking and attack Russian companies only. SecurityOnline, citing Brandefense, reported 77 dark-chat posts mentioning Citrus between 13 August and 11 November 2026, a signal of activity rather than a count of victims.

## How does Citrus get in?

Citrus gets in through contractors. The attackers use credentials stolen from contractors' employees to connect to the victim's corporate VPN or, in some cases, straight to internet-facing terminal servers over RDP, according to Kaspersky.

A trusted-relationship attack is one where the intruder abuses access a victim has granted to a partner, supplier or service provider instead of attacking the victim directly. In every case Kaspersky knows of, the contractor domain account had very limited privileges, so the next step was always privilege escalation.

This is the same weakness behind other incidents on this site, such as the [Osaki Electric ransomware attack through a VPN without MFA](/experimental/osaki-electric-ransomware-vpn-mfa/). A contractor login that works from anywhere with only a password is an open door.

## How does Citrus escalate privileges?

Citrus escalates with public exploits for patched flaws. Kaspersky saw a public GitHub exploit for CVE-2026-54121, nicknamed "Certighost", and a Metasploit-linked PowerShell exploit for CVE-2020-1337, a Windows Print Spooler privilege escalation.

### What is Certighost (CVE-2026-54121)?

CVE-2026-54121 is an improper-authorization flaw in Active Directory Certificate Services (AD CS) that lets an authenticated attacker raise their privileges over the network. NVD lists it with a CVSS 3.1 score of 8.8, published on 14 July 2026, with Microsoft's advisory as the patch reference. The NVD record showed no CISA KEV listing when checked for this article.

AD CS is the Windows role that issues certificates for users and machines, and a certificate can be used to log in as whoever it names. That is why AD CS weaknesses so often lead to domain compromise; our article on [BloodHound's new AD CS attack paths](/experimental/bloodhound-9-10-adcs-esc11-esc16-attack-paths/) covers how defenders can map that exposure. SecurityOnline reports that Citrus scripts created rogue machine accounts named GHOST followed by eight random letters, a useful hunting lead.

## What tools does Citrus use after it gets in?

Citrus relies almost entirely on known tools, according to Kaspersky. The table groups what the report names by purpose.

| Stage | Tools and techniques named by Kaspersky |
|---|---|
| Execution | cmd, PowerShell, batch files, Impacket atexec, 1C-Shell on 1C:Enterprise servers |
| Discovery | whoami, tasklist, quser, ipconfig, fscan, ADRecon, SharpHound, LDAP queries |
| Credential access | Modified peeping-tom keylogger, mimikatz, Snaffler, KeePass data |
| Command and control | Xray reverse VLESS tunnel on port 443, AnyDesk installed silently |
| Lateral movement | SSH, WinRM, RDP |
| Collection | steal_tgs.ps1 for Telegram data, 7-Zip, upload through Chrome |
| Defence evasion | wevtutil log clearing, AV exclusions, disabling security consoles |
| Impact | Malicious GPO, Sn00py encryptor |

### What is 1C-Shell?

1C:Enterprise is a business software platform widely used in Russia for accounting and operations. Kaspersky says Citrus used 1C-Shell to run commands on 1C:Enterprise servers through the platform's external data processors, a feature for loading custom code.

### What is a VLESS tunnel?

VLESS is a lightweight proxy protocol from the Xray and V2Ray projects, and REALITY is an Xray feature that makes the TLS handshake impersonate a real website. Citrus ran reverse VLESS tunnels to its server on port 443 and disguised them as traffic to mirror.yandex.ru and yastatic.net, according to Kaspersky. To a firewall that only reads server names, this looks like ordinary Yandex traffic.

### How does Citrus steal credentials?

A modified copy of the open-source peeping-tom keylogger, run by a scheduled task, records keystrokes. Alongside it, mimikatz pulls credentials from memory, Snaffler hunts file shares for passwords and keys, and the attackers went after KeePass data. Kaspersky also saw a script, steal_tgs.ps1, that archived Telegram Desktop session data and uploaded it through Google Chrome.

## Did Citrus use AI to write its scripts?

Kaspersky says yes, very likely, for helper scripts. Two commands that disabled an administrator's account carried tidy comments such as "# Disable account" and "# Verify result". The researchers note that attackers rarely bother with comments, so the comments "very likely point to LLM use".

A session-enumeration script carried comments Kaspersky calls typical of LLM output, and one version of the GPO deployment script looked LLM-edited. The judgement rests on comment style alone, and Kaspersky hedges it accordingly.

This matters less than the headline suggests. The LLM wrote auxiliary glue code; the intrusion itself used public exploits and well-known tools. Compare that with the [AuditTeam ransomware group](/experimental/auditteam-ransomware-opsagent-audit-fee/), where Kaspersky also found likely LLM help, but in a custom implant.

## How does the fake Kaspersky GPO spread the encryptor?

The final stage uses Active Directory's own software distribution. A Group Policy Object (GPO) is a set of settings that domain controllers push to every machine it is linked to, which makes it an efficient way to reach thousands of hosts at once.

<figure>
  <img src="/assets/images/experimental/citrus-ransomware-toy-ghouls-sn00py-gpo-deployment.svg" alt="Five steps showing how the fake Kaspersky Group Policy Object spreads the Citrus encryptor" width="1200" height="675" loading="lazy">
  <figcaption>Once Citrus holds domain admin rights, Group Policy does the spreading for it. Data: Kaspersky Securelist.</figcaption>
</figure>

According to Kaspersky, the attackers built self-extracting archives named KasperskyGPO_Deploy_64.exe and KasperskyGPO_Deploy_64_FIXED.exe. Each holds a PowerShell script (Deploy-KasperskyGPO.ps1), a GPO folder and the encryptor, named KasperskyAgent.exe or agent.exe.

The script copies the archive to the SYSVOL share on a domain controller, imports the policy with Import-GPO and links it with New-GPLink. On each target, the GPO drops the archive, creates a scheduled task that runs it with "/quiet /norestart", enables WinRM, disables Volume Shadow Copy and Windows Defender, and sets a wallpaper showing the ransom note.

Kaspersky stresses that borrowing its name does not help the attackers avoid detection, and that its products detect and block these files. For defenders, the name is still a trap: a GPO called "Kaspersky GPO" is easy to wave through in a busy change log.

## What does the Sn00py encryptor do?

The Citrus build of Sn00py is written in Go and uses RSA-2048 and ChaCha20, according to Kaspersky. It encrypts user files, not system files, and appends the .citrus extension. Kaspersky says decryption is impossible for now without the attackers' private key.

<figure>
  <img src="/assets/images/experimental/citrus-ransomware-toy-ghouls-sn00py-key-numbers.svg" alt="Key Citrus ransomware figures: 72-hour deadline, four skipped DCs, port 443 and 77 posts" width="1200" height="675" loading="lazy">
  <figcaption>The encryptor deliberately spares domain controllers so the malicious GPO keeps spreading. Data: Kaspersky Securelist; SecurityOnline citing Brandefense.</figcaption>
</figure>

Its configuration holds the group's public key and a host blacklist of DC01, DC02, DC03 and DC04. Sparing the domain controllers keeps Group Policy running so the payload keeps propagating. The encryptor also tries to change boot settings by calling "bcedit", a non-existent command that Kaspersky reads as a typo for bcdedit, so that step fails.

### What does the Citrus ransom note say?

The note, CITRUS_README.txt, tells victims to register a Proton Mail address and write to the attackers, or to use Telegram, and sets a 72-hour deadline. It threatens to publish service dumps, employee personal data, accounting files, contracts and source code, and warns against recovery attempts or making the attack public.

## How is Citrus linked to Toy Ghouls?

Kaspersky writes that it "noticed several similarities to Toy Ghouls" while analysing Citrus. It does not claim they are the same group.

The overlaps it lists: similar encryption behaviour, the same tools (1C-Shell, mimikatz, PsExec and ADRecon), the same tool directories, the same language and target country, and several incidents where Toy Ghouls and Citrus had compromised the same infrastructure at the same time. Against that, their infrastructures do not directly overlap.

<figure>
  <img src="/assets/images/experimental/citrus-ransomware-toy-ghouls-sn00py-timeline.svg" alt="Timeline of Toy Ghouls GenieLocker, the Certighost CVE and the Citrus ransomware report in 2026" width="1200" height="675" loading="lazy">
  <figcaption>Citrus surfaced months after Kaspersky documented Toy Ghouls' own encryptor. Data: Kaspersky Securelist, NVD, SecurityOnline.</figcaption>
</figure>

## How does Citrus compare with Toy Ghouls and AuditTeam?

Toy Ghouls, also known as Bearlyfy, Labubu and Laboo.boo, was the subject of an earlier Kaspersky report on 30 July 2026 about its GenieLocker encryptor. The contrasts with Citrus are sharper than the similarities.

| | Citrus | Toy Ghouls (GenieLocker) | AuditTeam |
|---|---|---|---|
| Kaspersky report | 11 Nov 2026 | 30 Jul 2026 | 18 Nov 2026 |
| Initial access | Contractor creds over VPN or RDP | OpenVPN from a partner's network | Not covered here |
| Encryptor | Sn00py RaaS build in Go | Custom GenieLocker, Windows plus Linux and ESXi | OpsAgent cryptor module |
| Ransom note | CITRUS_README.txt, 72 hours | None on disk, demand delivered manually | Styled as an audit fee |
| Data leak threat | Yes, in the note | No double extortion, no leak site | Yes |
| Likely LLM help | Helper scripts | Not reported | Custom implant code |

The partner-network entry is the common thread. Both Kaspersky reports start with a supplier's valid login.

## How do you detect Citrus ransomware?

Most Citrus activity uses well-known tools, which Kaspersky says makes early detection "somewhat easier". The full indicator list (MD5 hashes, file paths, task names and two IP addresses in the 91.210.108.0/23 range) is in the [Securelist report](https://securelist.com/citrus-ransomware/121879/).

### Log sources to check

- **Group Policy and SYSVOL:** Windows event 5136 (directory object modified) and 5137 (object created) on GPO containers, plus new executables or archives in SYSVOL.
- **Scheduled tasks:** event 4698, especially tasks named KasperskyAgentInstallTask or Sysvc, a task named Java rpchost agent, and random eight-letter names created through atexec.
- **Log clearing:** event 1102 and wevtutil command lines.
- **Accounts:** new computer accounts starting with GHOST (event 4741), and administrator accounts suddenly disabled (event 4725).
- **VPN and RDP:** contractor accounts logging in from new IPs, at odd hours or to servers they never use.
- **Network:** long-lived TLS sessions on port 443 that claim to be mirror.yandex.ru or yastatic.net but go to unrelated IPs.

### MITRE ATT&CK mapping

Kaspersky's report does not include an ATT&CK table. The mapping below is this article's own, based on the behaviour Kaspersky describes.

| Technique | ID |
|---|---|
| Trusted Relationship | T1199 |
| Valid Accounts | T1078 |
| External Remote Services | T1133 |
| Exploitation for Privilege Escalation | T1068 |
| Scheduled Task | T1053.005 |
| Keylogging | T1056.001 |
| Protocol Tunneling | T1572 |
| Remote Access Software | T1219 |
| Clear Windows Event Logs | T1070.001 |
| Disable or Modify Tools | T1562.001 |
| Group Policy Modification | T1484.001 |
| Inhibit System Recovery | T1490 |
| Data Encrypted for Impact | T1486 |

## How do you defend against Citrus ransomware?

Kaspersky's main recommendation is that contractor access "must be tightly controlled and restricted". In priority order:

1. **Lock down contractor access.** Require phishing-resistant MFA on every VPN and RDP entry point, restrict contractor accounts to the hosts they need, and disable them outside agreed windows.
2. **Take RDP terminal servers off the internet.** Put them behind the VPN or a gateway with MFA.
3. **Patch CVE-2026-54121 and old Spooler flaws.** Apply Microsoft's July 2026 AD CS fix and confirm CVE-2020-1337 is long closed; disable the Print Spooler on servers that do not print.
4. **Alert on GPO changes.** Any new or linked GPO that touches Defender, Volume Shadow Copy or scheduled tasks should page someone, whatever its name.
5. **Protect the security console.** Citrus attacked central management consoles to switch protection off in bulk; put them behind MFA and separate admin accounts, and enable tamper protection.
6. **Keep offline backups.** Kaspersky says there is no decryptor, so tested offline or immutable backups decide recovery.
7. **Harden 1C:Enterprise servers** if you run them, since external data processors were used for command execution.

## What is still unknown about Citrus?

Kaspersky does not say how many organisations Citrus has hit, which sectors, or whether any paid. It does not say how the contractor credentials were stolen in the first place.

The Toy Ghouls link is a set of similarities, not an attribution, and Kaspersky gives no confidence level. The relationship between Citrus and the Sn00py operators is also unclear: the banner suggests a RaaS customer, but the report does not identify the platform's developers. Finally, the LLM finding rests on comment style, which cannot prove who or what wrote a script.

## The bottom line

Citrus shows that a ransomware crew needs nothing new to take down a domain: a contractor's password, two public exploits, a disguised tunnel and Group Policy. Its most clever move is naming its encryptor after a security agent, so treat every new GPO that disables defences as hostile until proven otherwise. Locking down contractor logins removes the first step of every intrusion Kaspersky describes.

## Sources

- [Kaspersky Securelist: Citrus Ransomware: VLESS for traffic, Sn00py for encryption, and LLMs lending a hand](https://securelist.com/citrus-ransomware/121879/)
- [Kaspersky Securelist: Toy Ghouls' new toy: the GenieLocker ransomware](https://securelist.com/genielocker-ransomware-for-windows-linux-and-esxi/120843/)
- [SecurityOnline: Citrus Ransomware Uses VLESS Tunnels, LLM Scripts, and Sn00py Encryptor](https://securityonline.info/citrus-ransomware-sn00py-vless-llm/)
- [NVD: CVE-2026-54121](https://nvd.nist.gov/vuln/detail/CVE-2026-54121)
- [Microsoft Security Response Center: CVE-2026-54121](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-54121)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
