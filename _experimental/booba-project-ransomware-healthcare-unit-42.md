---
title: "Booba Project Ransomware: Healthcare Is 30% of Its Victims"
short_title: "Booba Project"
description: "Unit 42's new Booba Project ransomware profile: about 30% of its 95+ victims are in healthcare, it has no public decryptor, and its entry route is unproven."
date: 2026-12-17
order: 461
image: /assets/images/experimental/booba-project-ransomware-healthcare-unit-42.png
image_alt: "Booba Project ransomware profile from Unit 42 showing healthcare as the group's largest target sector"
tags: [Booba Project, Booba ransomware, CL-CRI-1316, healthcare ransomware, double extortion, Unit 42, threat intelligence]
tldr:
  - "Unit 42 published a profile of Booba Project ransomware on 14 December 2026. It tracks the group as CL-CRI-1316, also known as Booba Team or Booba, and says healthcare makes up roughly 30% of its claimed targets."
  - "Booba Project had 95 victims listed on its leak site on 9 December 2026, while SOCRadar counted 114 cumulative claims. Breachsense counted 96 on 16 December, 35 of them in the previous 30 days."
  - "Unit 42 says entry usually comes through stolen credentials, exposed RDP or VPN access, but Proven Data says no public investigation has yet documented a full Booba intrusion. Treat the playbook as reported, not proven."
  - "There is no free decryptor. Segmentation between clinical and administrative networks, phishing-resistant MFA on remote access and tested offline backups are the controls that limited damage in the known cases."
faq:
  - q: "What is Booba Project ransomware?"
    a: "Booba Project is a financially motivated double-extortion ransomware group first seen on a Tor leak site in late June 2026. It steals data, encrypts files with a .booba extension, leaves a booba.txt note and threatens to publish the data. Unit 42 tracks it as CL-CRI-1316."
  - q: "Is Booba Project the same as Booba ransomware?"
    a: "Yes. Booba Project, Booba Team and Booba are names the same group uses publicly, according to Unit 42. Booba ransomware is the encryptor it deploys, and CL-CRI-1316 is Unit 42's internal cluster name for the activity."
  - q: "Why does Booba Project target healthcare?"
    a: "No source has the group's own reasoning. Unit 42 says it exploits resource-constrained clinical IT, third-party billing portals and unsegmented networks, and that roughly 30% of its claimed targets are medical groups, hospitals and senior-care providers."
  - q: "How many victims has Booba Project claimed?"
    a: "Counts differ by tracker. Unit 42 reported 95 victims listed on the leak site on 9 December 2026, SOCRadar counted 114 cumulative claims by the same date, and Breachsense counted 96 on 16 December. These are the group's own claims, not confirmed incidents."
  - q: "Is there a Booba ransomware decryptor?"
    a: "No. Unit 42 and Proven Data both say no free public decryptor exists, and Proven Data notes the encryptor has not been publicly analysed. Recovery depends on offline or immutable backups."
  - q: "How does Booba Project get into networks?"
    a: "Unit 42 says incident responders have seen compromised credentials from infostealer logs, exposed RDP and compromised VPN access, followed by RDP and WMI for lateral movement. Proven Data says no victim disclosure has yet confirmed the entry route."
  - q: "Is Booba Project a rebrand of Frag ransomware?"
    a: "Possibly, but unproven. SentinelOne's Brett Williams told The Record it appears to be a Frag rebrand based on leak site style and negotiation flow. Proven Data rates the link as low confidence because no one has published an encryptor comparison."
  - q: "How do I detect Booba Project ransomware?"
    a: "The published indicators are the .booba file extension, the booba.txt ransom note and the group's Tor and Proton Mail contacts. Since those appear only after encryption, hunt earlier for unusual VPN or RDP logins, RDP and WMI lateral movement and large outbound transfers."
---

Booba Project went from a handful of leak-site posts in the summer to nearly 100 claimed victims by December 2026, and almost a third of them treat patients. That is the core finding of a profile Palo Alto Networks' Unit 42 published on 14 December 2026.

In short: Booba Project ransomware is a double-extortion group, tracked by Unit 42 as CL-CRI-1316 and also called Booba Team or Booba, that steals data, encrypts files with a `.booba` extension and threatens to leak what it took. Unit 42 says healthcare is its single largest target at roughly 30% of claims, ahead of local government, utilities and schools. The group itself has been public since late June 2026; what is new this week is the first major vendor profile of it.

This article walks through what the Unit 42 report says, where other trackers agree or disagree with it, what the two healthcare case studies show, how to detect the group and what to fix first.

* TOC
{:toc}

## What is Booba Project ransomware?

Booba Project is a criminal ransomware operation that runs double extortion: it copies data out of a network, then encrypts it, then threatens to publish the stolen files on a Tor leak site if the victim does not pay. Double extortion simply means the victim faces two threats at once, losing access to files and having them published.

Unit 42 first describes the cluster in its report "Booba Project: A New Extortion Group Targeting Healthcare", written by Kathi Whitbey and published on 14 December 2026. A cluster, in Unit 42's naming, is a set of activity it can group together but has not yet tied to a named actor; the CL-CRI prefix marks it as criminal rather than state-backed.

Key facts from the report:

- **Names:** Booba Project, Booba Team or Booba (all the same group).
- **First seen:** on a Tor data-leak site in late June 2026, with the earliest known intrusion beginning on 28 May 2026, according to a victim's regulatory breach notice.
- **Motive:** financial. Unit 42 found no indicators linking it to a nation-state.
- **Model:** not ransomware-as-a-service. Researchers found no affiliate recruitment posts, forum presence or Telegram channels, which Unit 42 reads as a private, invite-only operation.
- **Artefacts:** encrypted files get a `.booba` extension and a `booba.txt` ransom note. A Linux variant has been reported alongside the Windows one.

<figure>
  <img src="/assets/images/experimental/booba-project-ransomware-healthcare-unit-42-key-numbers.svg" alt="Four headline figures on Booba Project: 114 claimed victims, 30% healthcare, 70% US, no decryptor" width="1200" height="675" loading="lazy">
  <figcaption>Booba Project's footprint is mostly American, heavily medical and currently unrecoverable without backups. Data: Unit 42.</figcaption>
</figure>

### What does the Booba ransom note say?

The note is unusually polite. Unit 42 says it uses service-oriented language, signs off as "The Booba Team" and frames the group as a firm specialising in data decryption services. Proven Data, an incident response company that has published a full profile of the group, quotes the note in full: it promises a working decryptor and a test before payment, points to a leak blog of so-called "Silence Keepers" and gives a Tor chat link with a per-victim authorisation code.

What the note leaves out matters as much. Proven Data points out that it names no ransom amount, no deadline and no payment method, and it says nothing about deleting stolen data.

## How fast is Booba Project growing?

Fast, and the pace picked up in the autumn. Unit 42 says activity was quiet in August and September 2026 and ramped up significantly in October.

The victim count depends on who is counting, and the sources do not match:

| Source | Date of count | Claimed victims | Notes |
|---|---|---|---|
| The Record | 5 October 2026 | 49 | Said the group emerged at the end of July |
| Unit 42 | 9 December 2026 | 95 listed | Victims currently on the leak site |
| SOCRadar (via Unit 42) | 9 December 2026 | 114 cumulative | Includes posts later removed |
| Proven Data | 14 December 2026 | 95 | 31 in the previous 30 days |
| Breachsense | 16 December 2026 | 96 | 35 in the previous 30 days, latest post 15 December |

The gap between 95 and 114 is not necessarily an error. Proven Data documented that the leak site is not a fixed record: in early October a post about the University of Illinois Chicago disappeared and another victim's post took its place with the same timestamp and data volume. Cumulative trackers keep removed posts; current snapshots do not.

There is also a disagreement on the start date. The Record reported in October that the group emerged at the end of July, while Unit 42, Proven Data and Breachsense all place the first leak-site posts in late June 2026. Breachsense records its first victim on 26 June 2026.

<figure>
  <img src="/assets/images/experimental/booba-project-ransomware-healthcare-unit-42-timeline.svg" alt="Timeline of Booba Project ransomware from a May 2026 intrusion to the December Unit 42 profile" width="1200" height="675" loading="lazy">
  <figcaption>Booba Project spent its first three months on mixed businesses, then turned to clinics, councils and schools from late September. Data: Unit 42, Proven Data, The Record.</figcaption>
</figure>

## Why is Booba Project targeting healthcare?

No source has the group's own explanation, so the honest answer is what the targeting data shows. Unit 42 says roughly 30% of claimed targets are medical groups, hospitals and senior-care providers, and that the group exploits resource-constrained clinical IT environments, third-party billing portals and unsegmented networks.

Proven Data adds a turning point: through mid-September 2026 the listings were mostly professional services firms, manufacturers, technology companies and an insurer. From 22 September onward, the group posted mostly healthcare providers, county governments and schools.

### Which sectors does Booba Project hit?

Independent counts back the healthcare lead, though with lower numbers. Breachsense could classify 79 of 96 victims on 16 December 2026 and found 22 in healthcare, 19 in government and 14 in education. Proven Data's live summary puts healthcare at 31%, government and defence at 21% and education at 14%.

<figure>
  <img src="/assets/images/experimental/booba-project-ransomware-healthcare-unit-42-victims-by-sector.svg" alt="Bar chart of Booba ransomware leak-site victims by sector, led by healthcare and government" width="1200" height="675" loading="lazy">
  <figcaption>Healthcare and local government together account for more than half of the victims whose sector is known. Data: Breachsense, 16 December 2026.</figcaption>
</figure>

### Which countries are affected?

Unit 42 says the United States accounts for roughly 70% of geographically identified victims, followed in order by Canada, Switzerland, France, Germany, Mexico, the UK, Russia, Spain and the Netherlands. Breachsense counted 75 US victims out of 95 with a known country on 16 December.

Why does a healthcare focus matter more than raw numbers? Because the consequences reach patients and regulators. Unit 42 notes that double extortion can trigger mandatory HIPAA breach notifications even when a ransom is paid. Proven Data adds that under HIPAA, encryption of health data alone can make an incident reportable.

## How does a Booba Project attack work?

This is where the sources diverge most, and it is the part most coverage skips.

### What Unit 42 reports

Unit 42 says incident responders have identified these patterns:

1. **Initial access:** compromised credentials obtained from infostealer logs, exposed Remote Desktop Protocol (RDP) instances or compromised VPN access. An infostealer is malware that harvests saved passwords and session cookies from a victim's browser, which then get sold.
2. **Lateral movement:** RDP and Windows Management Instrumentation (WMI), the built-in Windows interface admins use to run commands on remote machines.
3. **Exfiltration before encryption,** in line with the double-extortion model.
4. **Encryption** with the `.booba` extension and `booba.txt` note, mainly on Windows, with a reported Linux variant.

### What Proven Data says is actually documented

Proven Data takes a stricter line. It says no public investigation has reconstructed a Booba Project intrusion from first access to encryption, and no victim disclosure has confirmed how the group got in. Its stage-by-stage table marks discovery, privilege escalation, lateral movement and defence evasion as "not documented".

It also tested the infostealer theory. According to its write-up, ransomware.live links nearly half of listed victims' domains to infostealer records, Hudson Rock's data shows employee credentials at only two of them, and Breachsense counts eight. Breachsense's own page, checked on 16 December, now says 16 of 96 victims had employee credentials leak in the 12 months before listing. None of these figures shows those credentials were used to get in.

The fair reading: RDP, VPN and stolen credentials are the most likely doors and the cheapest to close, but nobody has yet published the forensic proof.

## What happened in the healthcare case studies?

Unit 42 includes two anonymised profiles built from public regulatory filings and disclosures. They are more useful than the victim count because they show where damage stopped.

### The multi-specialty medical group

The intrusion reportedly ran between September and October 2026. The timeline Unit 42 gives:

- **Day 0:** suspicious network activity detected.
- **Day 18:** forensics confirm access to treatment codes, billing and insurance records.
- **Day 48:** regulatory breach notices and patient notifications begin.
- **Day 53:** Booba Project lists the practice on its leak site, claiming more than 100 GB.

<figure>
  <img src="/assets/images/experimental/booba-project-ransomware-healthcare-unit-42-medical-group-case.svg" alt="Four-stage timeline of a Booba Project attack on a medical group, from detection to leak post" width="1200" height="675" loading="lazy">
  <figcaption>The practice disclosed before the leak post went up, yet the publication threat remained. Data: Unit 42.</figcaption>
</figure>

The lesson Unit 42 draws is that containing the intrusion and filing notices early did not remove the threat of publication. Recovery does not end a double-extortion incident.

### The academic medical centre

The second case is a US medical school that Booba Project claimed in the autumn, saying it took hundreds of gigabytes. The University of Illinois Chicago told The Record on 5 October 2026 that a ransomware attack made some College of Medicine systems temporarily unavailable and that data was taken from the college's servers. The group claimed 344 GB. Unit 42's profile is anonymised, so we cannot confirm it describes the same incident, though the details match.

What limited the damage was segmentation. UIC said its main network was not affected and patient care at UI Health continued. Unit 42 makes the same point: isolating administrative, academic and practice-management networks from clinical care kept a breach from becoming a hospital-wide shutdown.

## How does Booba compare with other ransomware groups?

Booba Project is not the biggest group of 2026. Check Point Research counted a record 1,123 leak-site claims in November 2026 alone, led by n0n, which we covered in [November 2026's record ransomware month](/experimental/november-2026-ransomware-record-n0n/). What sets Booba apart is its mix of targets and its closed structure.

| | Booba Project (2026) | Frag (2024-2025) | Typical RaaS brand |
|---|---|---|---|
| Structure | Private, no recruitment seen | Not covered by sources used here | Open affiliate programme |
| Active period | Leak posts since late June 2026 | Stopped leak-site posts in June 2025, per Proven Data | Varies |
| Documented entry | Reported: credentials, RDP, VPN | Not covered by sources used here | Varies by affiliate |
| Extension | .booba | .frag | Brand-specific |
| Public decryptor | None | Not covered by sources used here | Occasionally, after law enforcement action |

Frag was a ransomware operation that, according to Proven Data, stopped posting to its leak site in June 2025. The Frag column matters because SentinelOne's Brett Williams told The Record in October that Booba appears to be a Frag rebrand, based on the leak site's style and negotiation flow. Proven Data rates that link as low confidence: archived copies show the two leak sites used the same web template, but templates are easy to reuse and nobody has published an encryptor comparison. Our earlier [Booba ransomware water plant breakdown](/experimental/booba-ransomware-water-plant/) covers the Frag side in more detail.

Unit 42's profile also cites that water plant case: in late November ThreatDown reported Booba ransomware spreading from a US water treatment plant into the connected local government network. It is the same IT and OT segmentation gap that the healthcare cases show, in a different sector. For a sense of how long hospital recovery can take once that gap is crossed, see [the Guadeloupe hospital cyberattack](/experimental/guadeloupe-hospital-cyberattack-ransomware-supplier/).

## How do you detect Booba Project ransomware?

The published indicators only fire late, so detection has to start earlier in the chain.

### Indicators the sources publish

- File extension `.booba` and ransom note `booba.txt`, signed "The Booba Team" (Unit 42, Proven Data).
- Tor infrastructure: a leak site, a negotiation chat called Booba Chat and two Booba Storage servers, plus two Proton Mail contact addresses. Proven Data lists them; use its page for the full, defanged values.
- No file hashes, C2 addresses or YARA rules for the encryptor had been published as of Proven Data's write-up.

### Behaviours and log sources to watch

| Stage | What to look for | Log source | ATT&CK (our mapping) |
|---|---|---|---|
| Entry | Logins from new countries, impossible travel, accounts listed in infostealer feeds | VPN, identity provider, RDP gateway | T1078 Valid Accounts, T1133 External Remote Services |
| Movement | RDP sessions between workstations, remote WMI process creation | Windows 4624 type 10, Sysmon, EDR | T1021.001 Remote Desktop Protocol, T1047 WMI |
| Theft | Unusually large outbound transfers, especially to new destinations | Firewall, proxy, NetFlow | Exfiltration (technique not specified by sources) |
| Impact | Mass renames to .booba, booba.txt files appearing across shares | File server auditing, EDR | T1486 Data Encrypted for Impact |
| Extortion | Leak-site listing, contact from Booba Team | Threat intelligence monitoring | T1657 Financial Theft |

The entry and movement rows reflect Unit 42's reported patterns; Proven Data notes that the ATT&CK lists in other profiles vary and are not based on a documented intrusion, so treat them as hunting hypotheses. Remember also that the Linux variant exists: if EDR and logging cover only Windows, a Linux file server can be encrypted unseen.

## What should healthcare and local government do now?

Prioritised, drawing on Unit 42's four actions and Proven Data's checklist:

1. **Separate clinical from everything else.** Confirm firewall rules isolate clinical systems and medical devices from administrative, academic and third-party billing networks. This is what kept patient care running in the UIC case.
2. **Close the reported doors.** Take RDP off the internet, require phishing-resistant MFA on every VPN and vendor portal, and check infostealer feeds for your domains. Reset exposed accounts and revoke their sessions, because stolen cookies can bypass MFA.
3. **Prove your backups work.** Keep offline or immutable copies covering both Windows and Linux, isolated from domain credentials, and run a test restore. With no decryptor, this is the only way back.
4. **Watch for exfiltration.** Alert on large outbound transfers. Data leaves before encryption, so this is the last chance to stop the worst outcome.
5. **Extend coverage to Linux and third parties.** Put EDR and central logging on Linux servers and on any segment run by an outside provider.
6. **Keep logs for a year.** Proven Data notes the first intrusion can predate encryption by weeks or months.
7. **Rehearse notification.** Align legal, compliance and communications on HIPAA and state deadlines now. The medical group case took 48 days to reach patients.

If you are already hit, Proven Data's advice is to isolate systems rather than power them off, keep the ransom note and encrypted files untouched, report to the FBI through IC3 and to CISA in the US, and involve counsel before any contact with the group.

## What is still unknown?

- **The entry route.** Unit 42 reports credentials, RDP and VPN; Proven Data says no victim has confirmed any of them.
- **The encryptor.** It has not been publicly analysed, so its encryption scheme and any weaknesses are unknown.
- **Who runs it.** Unit 42 found no nation-state link and no recruitment. The Frag rebrand theory remains unproven.
- **The real victim count.** 95, 96 and 114 are all leak-site claims, and the group removes and replaces posts.
- **Whether Booba is "new".** Some financial coverage of the Unit 42 report described Unit 42 as having just identified the group; in fact it has been tracked publicly since the summer, and the report is the first major vendor profile.

## The bottom line

Booba Project ransomware is a private double-extortion crew that has made clinics, hospitals and county governments its main business, with roughly 30% of claims in healthcare and no decryptor. The two healthcare cases show that segmentation and tested backups decide whether an attack becomes an outage. Close remote access gaps now, because the exact door Booba uses is still unproven and every reported one is cheap to shut.

## Sources

- [Unit 42: Booba Project, A New Extortion Group Targeting Healthcare (14 December 2026)](https://unit42.paloaltonetworks.com/booba-project-extortion/)
- [Proven Data: Booba Project Ransomware, Profile, IOCs and Incident Response](https://www.provendata.com/blog/booba-project-ransomware)
- [Breachsense: Booba Ransomware, Victims and Activity](https://www.breachsense.com/ransomware-groups/booba/)
- [The Record: University of Illinois Chicago affected by ransomware attack on medical school](https://therecord.media/ransomware-university-illinois-chicago)
- [Check Point Research: 14th December Threat Intelligence Report](https://research.checkpoint.com/2026/14th-december-threat-intelligence-report/)
- [Yahoo Finance: What Is Palo Alto Networks Seeing In The New Booba Project Threat?](https://finance.yahoo.com/technology/ai/articles/palo-alto-networks-panw-seeing-130905464.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
