---
title: "Everest Ransomware: Kenya Airways, Markel Named in 2 Days"
short_title: "Everest Ransomware"
description: "Everest ransomware listed Kenya Airways (244 GB) and Markel (784 GB) on 10 and 11 December 2026. Both confirmed access. What was claimed and how to defend."
date: 2026-12-15
order: 414
image: /assets/images/experimental/everest-ransomware-kenya-airways-markel.png
image_alt: "Everest ransomware summary card for the Kenya Airways and Markel data theft claims"
tags: [Everest ransomware, Kenya Airways, Markel, data extortion, ransomware, initial access broker, incident response]
tldr:
  - "The Everest ransomware group put Kenya Airways on its leak site on 10 December 2026, claiming 244.33 GB in 116,116 files, and listed US insurer Markel hours later, claiming 784.16 GB in about 1.54 million files."
  - "Both companies confirmed unauthorised access but not Everest's claims. Kenya Airways says it contained activity on one internal platform and has found no impact on customer information; Markel says a third party obtained certain company data."
  - "Everest's countdown on Kenya Airways ran out on 13 December. As of 14 December no outlet had confirmed that any files were published, and no data samples had been verified for either company."
  - "Everest has operated since at least December 2020 and now often acts as an initial access broker. HHS HC3 documents its use of exposed remote services, Cobalt Strike, ProcDump and remote access tools such as AnyDesk, Splashtop and Atera."
faq:
  - q: "What is Everest ransomware?"
    a: "Everest is a criminal extortion group active since at least December 2020. It started with data theft, added its own ransomware that renames files with an .EVEREST extension, and since 2021 has also sold network access to other criminals, according to a US HHS HC3 threat profile."
  - q: "Did Everest hack Kenya Airways?"
    a: "Everest claims it did and listed the airline on its leak site on 10 December 2026. Kenya Airways confirmed it detected and contained unauthorised activity on one internal platform, but it has not named Everest or confirmed what, if anything, was copied."
  - q: "What data does Everest say it stole from Kenya Airways?"
    a: "Everest claims 244.33 GB in 116,116 files, including air safety reports, engine and structural damage findings for Embraer E190 aircraft, Boeing 787-8 engineering orders, cargo and ground handling records, and a 2013-2014 medical reconciliation set covering 8,084 people. None of it has been independently verified."
  - q: "Was Kenya Airways customer data leaked?"
    a: "Kenya Airways says that, based on current information, it has not identified any impact on customer information. As of 14 December 2026 no outlet had confirmed that Everest published the files after its deadline."
  - q: "What did Everest take from Markel?"
    a: "Everest claims 1,544,403 files totalling 784.16 GB, mostly insurance policies, claims records and emails, with an automated scan suggesting about 19,000 PDFs may contain full or partial Social Security numbers. Markel confirmed that an unauthorised third party obtained certain data but did not say what."
  - q: "Is Everest linked to Russia?"
    a: "HHS HC3 says researchers have linked Everest's ransomware to the Russia-based BlackByte group, and several trackers describe Everest as Russia-linked. Its country of origin has not been officially confirmed."
  - q: "How do Everest ransomware attacks start?"
    a: "Documented Everest intrusions start through exposed remote services such as RDP and VPN, stolen or purchased credentials, and access bought from other criminals. The group has also advertised for corporate insiders willing to sell remote access."
  - q: "How can companies defend against Everest ransomware?"
    a: "Put MFA on every remote access path, remove internet-facing RDP, allowlist the remote management tools you actually use, alert on LSASS dumping and NTDS.dit copies, and watch for large archive files and unusual outbound transfers through AnyDesk, Splashtop or Atera."
---

In the space of two days, the Everest ransomware group named an African flag carrier and a Fortune 500 insurer as victims. It claims 244 GB of safety and engineering files from Kenya Airways and 784 GB of policy and claims data from Markel, and both companies have now confirmed that someone got in.

In short: Everest ransomware is a long-running extortion group that steals data and threatens to publish it; on 10 and 11 December 2026 it listed Kenya Airways and Markel on its leak site, and both firms confirmed unauthorised access while disputing or not addressing the scale of what was taken. The Kenya Airways listing was first reported on 10 December 2026 by the ransomware.live tracker, as cited by Techweez, and the Markel listing was first seen on 11 December 2026 at 02:03 UTC, according to ransomware.live. 

* TOC
{:toc}

## What is Everest ransomware?

Everest ransomware is a criminal group that has been active since at least December 2020, according to a threat actor profile published by the US Department of Health and Human Services' Health Sector Cybersecurity Coordination Center (HHS HC3) in August 2024. It began as a data theft and extortion crew, added its own file-encrypting ransomware, and later specialised as an initial access broker.

An initial access broker is a criminal who breaks into networks and sells that foothold to other attackers rather than finishing the job themselves. HC3 says Everest was first seen acting as one in November 2021 and leaned into that role in 2023.

Double extortion means stealing data before (or instead of) encrypting it, then threatening to publish it on a leak site unless the victim pays. Everest is not new to this site: we covered its earlier [leak of data it said came from Liberty Mutual](/experimental/liberty-mutual-data-breach-redwire-home-photos/) and its claim against Koh Young in our [LG Energy Solution cyberattack](/experimental/lg-energy-solution-cyberattack-global-it-shutdown/) article.

### Is Everest the same as BlackByte?

No, but HC3 says researchers have linked Everest's ransomware to the Russia-based BlackByte group, and to the older EverBe 2.0 ransomware family. Threadlinqs cites an NCC Group assessment from 2021 that gave the BlackByte link medium confidence. Several trackers describe Everest as Russia-linked, but none of the sources we read gives an official attribution of its country of origin.

### How big is Everest?

HC3 counted 120 victims on Everest's leak site as of July 2024, with about 11% in healthcare. Threadlinqs, citing ransomware.live, says the tracker now holds 454 Everest victims, the first dated 9 September 2021, with 11 so far in December 2026.

## What happened in the Kenya Airways attack?

Everest added Kenya Airways to its leak site on Thursday 10 December 2026, according to ransomware.live as cited by Techweez. Business Daily and TechTrendsKE put the listing at 7:45pm that day, with a countdown showing three days left, pointing to Sunday 13 December.

The group claims 244.33 GB in 116,116 files across 21,273 folders. It showed no samples and gave no entry method or price, according to tech-ish.

<figure>
  <img src="/assets/images/experimental/everest-ransomware-kenya-airways-markel-timeline.svg" alt="Timeline of Everest leak-site listings for Kenya Airways and Markel from 10 to 14 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Two major victims in two days, then a claimed 11-company batch on 13 December. Data: Business Daily, Techweez, BreachNews, ransomware.live, Threadlinqs.</figcaption>
</figure>

### What does Everest say it took from Kenya Airways?

The claimed contents, as described by Business Daily, Techweez, TechTrendsKE and tech-ish from the leak-site listing, cover almost every operational corner of an airline:

- **Safety:** air safety report archives, Kenya Civil Aviation Authority oversight files, IOSA audits and SAFA ramp inspections.
- **Engineering:** Embraer E190 engine findings and structural repair plans, and Boeing 787-8 flight deck engineering orders.
- **Operations and commercial:** rejected take-off records, cargo files, a 47-station ground handling contract register and over 330,000 flight coupon records (tech-ish).
- **Technology:** IT project files and claimed cargo website source code.
- **Personal data:** a 2013-2014 medical reconciliation set covering 8,084 people (Techweez, CyberDelegate).

Techweez reads documents dated as recently as March 2026 as a sign of a fresh intrusion. That is the outlet's inference, not a verified fact.

<figure>
  <img src="/assets/images/experimental/everest-ransomware-kenya-airways-markel-claims.svg" alt="Three headline figures from Everest's unverified claims against Kenya Airways and Markel" width="1200" height="675" loading="lazy">
  <figcaption>These numbers come from the attackers and have not been checked by anyone outside the group. Data: Everest claims via Techweez, Business Daily, BreachNews.</figcaption>
</figure>

### What has Kenya Airways said?

Kenya Airways said in a statement to Kenyans.co.ke on Friday 11 December that it is aware of claims made online by a third party. It said it detected and contained unauthorised activity on one of its internal platforms, activated its incident response and regulatory protocols, and brought in specialist advisers.

"Based on current information, we have not identified any impact on customer information," the airline said, as quoted by Kenyans.co.ke and tech-ish. It added that flights and services were running normally. Business Daily reported that the online booking system was working on Friday.

The airline did not name Everest or say what was copied or how. Note the gap: Kenya Airways talks about customer information, while most of what Everest claims is internal safety, engineering and staff data.

### Did Everest publish the Kenya Airways files?

Not as far as anyone has confirmed. The countdown ended around Sunday 13 December. On 14 December, tech-ish said it could not confirm whether anything had been published, and no outlet we read had verified any file. Extortion groups often extend deadlines while talks continue, so a silent deadline does not mean the matter is over.

### Has Kenya Airways been hit before?

Yes. A different group, RansomEXX, listed the airline on 30 December 2023, claiming passenger and staff contact and passport details, per Techweez. The airline did not pay and reported it to Kenya's Office of the Data Protection Commissioner (ODPC), which must be told of a qualifying breach within 72 hours.

## What happened at Markel?

Markel Group, the Richmond, Virginia-based specialty insurer listed on the NYSE as MKL, appeared on Everest's leak site on the evening of 10 December 2026 US Eastern time, according to BreachNews. Ransomware.live records the same listing as first seen at 02:03 UTC on 11 December.

Everest claims 1,544,403 files totalling 784.16 GB uncompressed. BreachNews lists more than 965,000 PDFs, about 308,000 Outlook email messages and about 128,000 other email files, covering policies, coverage schedules, claims registers, payment correspondence and litigation documents. The group says an automated scan flagged about 19,000 PDFs that may contain full or partial Social Security numbers. That scan is the attackers' own and has not been checked.

Markel told Cybernews it is "aware that an unauthorized third party has obtained certain data," as reported by BreachNews. The company said it opened an investigation with outside cybersecurity experts and that operations are not disrupted. It did not say what data was taken, how many people are affected, or whether it has been in contact with Everest.

### Do the Markel screenshots prove the claim?

Only partly. BreachNews says Cybernews reviewed 10 screenshots, mostly insurance policy declarations and a few claim emails. Those support the idea that Everest holds some Markel-related documents, but they do not establish the file count, the Social Security number claim, or where the documents came from. An insurer's files can also sit with brokers, agents and other third parties.

Threadlinqs also records an anonymised Everest post from 4 December about 1.5 million files from a large US insurance company. The count resembles Markel's, but no source links the two.

## Who else has Everest claimed this month?

A leak-site post titled "Everest Leak: 11 Companies, 5.6+ TB" was first seen on 13 December 2026 at 03:41 UTC, according to Threadlinqs, which rates it unverified and says the post itself names no companies. A cybersecurity digest published the same day lists Markel, Kenya Airways, Infor, DentalRay, Luminous FZCO and Dorak Holding among the names tied to the batch, also unverified. Threadlinqs separately records Infor and Toyota listings from 4 December.

The table below compares the recent Everest claims we could source. All volumes are what the group says, not what the victims confirm.

| Victim | Listed | Claimed volume | Victim response | Source |
|---|---|---|---|---|
| Kenya Airways | 10 Dec 2026 | 244.33 GB, 116,116 files | Contained activity on one internal platform; no customer impact found | Business Daily, Kenyans.co.ke |
| Markel | 10-11 Dec 2026 | 784.16 GB, 1.54M files | Confirms a third party obtained certain data | BreachNews |
| flydubai | Oct 2026 | 4.36 GB, incl. claimed Boeing source code | No public response reported | Insurance Business |
| Toyota | 2026 | 1.8 TB | Indonesian subsidiary confirmed unauthorised access | Business Daily, TechTrendsKE |
| PwC | 2026 | About 590 GB | Linked to a third-party vendor | Business Daily, TechTrendsKE |

<figure>
  <img src="/assets/images/experimental/everest-ransomware-kenya-airways-markel-volumes.svg" alt="Bar chart comparing data volumes the Everest group claims from five victims" width="1200" height="675" loading="lazy">
  <figcaption>Kenya Airways is mid-sized by Everest's own standards; Markel is one of its largest claims this year. Claims only. Data: Business Daily, BreachNews, Insurance Business.</figcaption>
</figure>

### Why does Everest keep hitting aviation?

The sources do not say why, but the pattern is clear. SC Media reported in October 2025 that Everest claimed the Collins Aerospace attack that disrupted European airport check-in. In October 2026 it claimed flydubai data including what it called Boeing source code, per Insurance Business. Techweez adds Atlas Air and Emirates Flight Catering.

## How do Everest attacks work?

Neither Kenya Airways nor Markel has said how the attackers got in, so the best guide is how earlier Everest intrusions worked. The HHS HC3 profile, a US government document, gives the most detailed public picture.

<figure>
  <img src="/assets/images/experimental/everest-ransomware-kenya-airways-markel-attack-chain.svg" alt="Eight-stage Everest ransomware attack chain from remote access to leak-site extortion" width="1200" height="675" loading="lazy">
  <figcaption>Every stage relies on common admin tools, which is why detection has to focus on behaviour. Data: HHS HC3 Everest profile, August 2024.</figcaption>
</figure>

### Getting in

HC3 lists external remote services as the documented initial access route, meaning internet-facing RDP, VPN or remote support tools. Everest's leak site has advertised for access to US, Canadian and European corporate networks via shell, VNC, hidden VNC, RDP with VPN, or remote access software. HC3 also notes October 2023 reports that Everest-linked actors offered corporate insiders cash for remote access, while cautioning that such access is often bought from other criminals instead.

### Moving and stealing

Once inside, HC3 says the group moves with compromised accounts and RDP, runs Cobalt Strike through PowerShell, and installs AnyDesk, Splashtop and Atera as backup channels. It dumps LSASS (the Windows process that holds logged-in credentials) with ProcDump and copies NTDS.dit, the Active Directory database. It scans with SoftPerfect netscan, archives data with WinRAR, exfiltrates via Splashtop and deletes its tools.

### Encrypting, or not

Everest's ransomware encrypts files with AES and DES and renames them with an .EVEREST extension, per HC3; there is no public decryptor. Threadlinqs cites an AttackIQ analysis of a .NET sample that also deletes shadow copies and backups. But encryption is optional. In neither the Kenya Airways nor the Markel case has anyone reported encrypted systems, and both companies say operations continue, which fits a theft-only extortion attempt.

## Who is affected and how to check exposure

If the claims are accurate, the most exposed groups are:

- **Kenya Airways staff**, especially anyone in the claimed 2013-2014 medical set.
- **Kenya Airways partners**: ground handlers in the claimed 47-station register and maintenance suppliers.
- **Markel policyholders and claimants**, whose personal details and possibly Social Security numbers may sit in policy and claims files.
- **Brokers and agents** whose emails with Markel may be among the claimed 436,000 email files.

Kenya Airways says it has found no impact on customer information, and neither company has published a notification list. Partners of either firm should ask directly whether their data is in scope and rotate any shared credentials, API keys or VPN accounts.

## How to detect Everest ransomware activity

The HC3 profile maps Everest's behaviour to MITRE ATT&CK, the public catalogue of attacker techniques. These are the ones worth turning into alerts:

| Technique | ATT&CK ID | What to watch |
|---|---|---|
| External remote services | T1133 | VPN and RDP logins from new countries, hosting providers or at odd hours |
| PowerShell | T1059.001 | Encoded or download-cradle PowerShell launching beacons |
| LSASS dumping | T1003.001 | procdump.exe or any process opening lsass.exe with read access |
| NTDS dumping | T1003.003 | ntdsutil, shadow copy access or copies of NTDS.dit on a domain controller |
| Network service discovery | T1046 | netscan.exe, svcdsl.exe or subnet sweeps from a workstation |
| Remote access software | T1219 | AnyDesk, Splashtop or Atera installed as a service where not approved |
| Archive via utility | T1560.001 | WinRAR creating large password-protected archives on servers |
| Exfiltration over C2 | T1041 | Large outbound transfers through remote access tools |
| File deletion | T1070.004 | Tools and output files such as subnets.txt deleted after use |

Useful log sources are VPN and firewall authentication logs, Windows logon events, Sysmon process access events against lsass.exe, EDR telemetry for new services, and proxy or NetFlow data for unusual upload volume. HC3 also lists filenames and C2 URLs from earlier cases; they date from 2024, so see the profile for the full list rather than relying on them.

For other recent intrusions that turned on remote access tools and stolen credentials, see our breakdown of the [INC ransomware attack that went from CrushFTP to encryption in 94 hours](/experimental/inc-ransomware-crushftp-attack-94-hours/) and our analysis of [device code phishing against Entra ID](/experimental/device-code-phishing-rogue-entra-devices-305-tenants/).

## How to defend against Everest: a prioritised list

1. **Close the front door.** Remove internet-facing RDP, require phishing-resistant MFA on every VPN and remote access portal, and review who can log in from outside.
2. **Allowlist remote management tools.** Decide which RMM and remote support products you use, block the rest by hash, publisher or network rules, and alert when AnyDesk, Splashtop or Atera appear as new services.
3. **Protect credentials.** Enable LSASS protection (RunAsPPL) and Credential Guard where possible, and alert on any access to NTDS.dit outside backup processes.
4. **Watch for staging and exfiltration.** Alert on large WinRAR or 7-Zip archives on file servers and on outbound transfers far above a host's baseline.
5. **Prepare for theft-only extortion.** Know where medical and identity records live and have notification steps ready; Kenya's ODPC deadline is 72 hours.
6. **Plan for insider approaches.** Tell staff that criminals solicit remote access for cash, and give them a way to report offers.
7. **Keep offline backups.** HC3 and the FBI recommend air-gapped, password-protected backups in case encryption follows theft.

## What we still do not know

Key questions remain open in the sources:

- **How the attackers got in** at either company. Neither firm has said, and Everest has not explained.
- **Whether the data is real and current.** No outside party has verified a single file for Kenya Airways, and the Markel screenshots only show that some Markel-related documents exist.
- **Whether the two attacks share a cause**, such as a common supplier. Nothing links them beyond timing and the attacker.
- **How many people are affected.** Neither company has given a number.
- **Whether a ransom was demanded or paid.** No source reports an amount.
- **Which companies are in the claimed 11-company, 5.6 TB batch.** The post names none, and the list in circulation comes from a secondary digest.

One date is muddled: Kenyans.co.ke puts detection on 'Thursday 11 December', but that Thursday was 10 December, the day of the listing. Whether the airline spotted the intrusion before or after the listing is unclear.

## The bottom line

Everest ransomware has spent five years refining a simple model: get remote access, steal quietly with ordinary admin tools, and use a countdown to force a deal. Kenya Airways and Markel both confirm an intrusion but not the scale Everest claims, so treat the numbers as the attacker's sales pitch until a victim or regulator says otherwise. The defensive lesson is the same as for most extortion crews: lock down remote access, control your RMM tools and watch for data leaving.

## Sources

- [Business Daily: Ransomware group threatens to leak stolen KQ data](https://www.businessdailyafrica.com/bd/corporate/technology/ransomware-group-threatens-to-leak-stolen-kq-data-11246962)
- [Techweez: Kenya Airways hit by Everest ransomware attack](https://techweez.com/2026/12/11/kenya-airways-everest-ransomware-data-claim/)
- [TechTrendsKE: Kenya Airways data breach claims](https://techtrendske.co.ke/2026/12/11/kenya-airways-data-breach/)
- [Kenyans.co.ke: Kenya Airways says no customer data impacted](https://kenyans.co.ke/news/130213-kenya-airways-says-no-customer-data-affected-after-cyberattack-claims)
- [tech-ish: Hackers say they took 244GB of Kenya Airways files](https://tech-ish.com/2026/12/14/kenya-airways-everest-ransomware-244gb-claim/)
- [CyberDelegate: Everest claims Kenya Airways breach](https://www.cyberdelegate.com/everest-claims-kenya-airways-breach-allegedly-exposing-aviation-safety-and-medical-records/)
- [BreachNews: Markel Group confirms data theft as Everest claims 784 GB](https://breachnews.com/ransomware/markel-group-everest-ransomware-claim/)
- [Ransomware.live: Victim Markel](https://www.ransomware.live/id/TWFya2VsQGV2ZXJlc3Q)
- [Threadlinqs: Everest leak claim, 11 companies, 5.6+ TB](https://intel.threadlinqs.com/threat/TL-2026-8227)
- [Cybersecurity Digest, 13 December 2026](https://augustcool.substack.com/p/cybersecurity-digest-13-december)
- [HHS HC3: Threat Actor Profile, Everest Ransomware Group (August 2024)](https://www.hipaajournal.com/wp-content/uploads/2024/08/hhs-hc3-everest-ransomware-group-threat-profile-aug-2024.pdf)
- [SC Media: Collins Aerospace breach claimed by Everest ransomware](https://www.scworld.com/brief/collins-aerospace-breach-claimed-by-everest-ransomware)
- [Insurance Business: Ransomware gang targets flydubai and says it has Boeing's code](https://www.insurancebusinessmag.com/us/news/cyber/ransomware-gang-targets-flydubai--and-says-it-has-boeings-code-592696.aspx)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
