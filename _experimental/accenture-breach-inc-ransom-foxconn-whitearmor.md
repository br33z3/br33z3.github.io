---
title: "Accenture Breach: INC Ransom Claims 35 GB, Foxconn Hit Too"
short_title: "Accenture Breach"
description: "Accenture breach claim: INC Ransom says it took 35 GB, Accenture says one environment was hit. Foxconn also confirmed an attack after WhiteArmor's claim."
date: 2026-12-03
order: 240
image: /assets/images/experimental/accenture-breach-inc-ransom-foxconn-whitearmor.png
image_alt: "Accenture breach claimed by INC Ransom alongside the Foxconn WhiteArmor extortion claim"
tags: [Accenture breach, INC Ransom, Foxconn cyberattack, WhiteArmor, ransomware, data extortion, supply chain risk]
tldr:
  - "INC Ransom listed Accenture on its leak site on the night of 1 December 2026, claiming more than 35 GB of data, including files from organisations that hired Accenture as a contractor."
  - "Accenture told The Record on 2 December that the incident was limited to a single environment and that it had no evidence of widespread impact to Accenture or client systems."
  - "On the same day Hon Hai (Foxconn) told the Taiwan Stock Exchange that some group systems were attacked, after the WhiteArmor gang claimed 12 GB, later 55 GB, of HR, supplier and factory data."
  - "Neither company has confirmed what data was taken. Leak deadlines are 19 December (Foxconn) and about 23 December (Accenture)."
faq:
  - q: "Was Accenture hacked in December 2026?"
    a: "Accenture confirmed on 2 December 2026 that it is investigating a claim by the INC Ransom group. It said the incident was limited to a single environment and that it had no evidence of widespread impact to Accenture or client systems. It has not confirmed what data, if any, was taken."
  - q: "What did INC Ransom claim to steal from Accenture?"
    a: "INC Ransom claims more than 35 GB of data. According to Escudo Digital, the group says the files include documents from companies and agencies that hired Accenture as a contractor, and it also claims AWS credentials linked to an Accenture cloud storage environment. None of this has been verified."
  - q: "Are Accenture clients affected by the breach?"
    a: "Accenture says current evidence shows no widespread impact to client systems. Clients should not assume their own systems were breached, but they should review any credentials, access or data they share with Accenture and contact their existing Accenture account or security contacts."
  - q: "What is INC Ransom?"
    a: "INC Ransom is a ransomware-as-a-service operation active since at least July 2023, according to MITRE ATT&CK. It steals data before encrypting and threatens to publish it on a leak site. The Hacker News reported in June 2026 that it had claimed at least 830 victims."
  - q: "Did Foxconn confirm the WhiteArmor cyberattack?"
    a: "Hon Hai, Foxconn's parent, said in a 2 December 2026 stock exchange filing that certain group information systems were subjected to a cyberattack. It said it secured the compromised servers and patched the relevant vulnerabilities, but it did not confirm that any data was stolen."
  - q: "What is WhiteArmor ransomware?"
    a: "WhiteArmor is an extortion group that began posting victims in October 2026, according to BreachNews. It says it focuses on data theft rather than encryption and has named Maersk, Eversource Energy, J.B. Hunt and Ryder among its claimed victims."
  - q: "Is the Accenture breach connected to the Foxconn attack?"
    a: "No source links them. They were claimed by two different groups, INC Ransom and WhiteArmor, and only appear together because both companies confirmed incidents on the same day."
  - q: "When will INC Ransom leak the Accenture data?"
    a: "Escudo Digital reports a countdown of about 22 days on the INC Ransom listing, ending around 23 December 2026. WhiteArmor's countdown for Foxconn ends on 19 December 2026."
---

A ransomware gang says it walked out of Accenture with more than 35 GB of data, some of it belonging to the consultancy's clients. Accenture says the damage stops at one environment. On the same day, Foxconn's parent company told the Taiwan Stock Exchange that it too had been attacked, after a different gang put it on a leak site with a $15 million demand.

In short: the Accenture breach is an extortion claim by the INC Ransom group, first posted to its leak site on the night of 1 December 2026 and reported by Escudo Digital and The Record on 2 December. Accenture confirmed it is investigating and said the incident was limited to a single environment. The Foxconn cyberattack was first claimed by the WhiteArmor gang on 29 November 2026, as reported by BreachNews, and confirmed in a Hon Hai filing on 2 December.

This article covers what each company has confirmed, what the gangs claim, how INC Ransom usually operates, and what Accenture clients and Foxconn suppliers should do now.

* TOC
{:toc}

## What happened in the Accenture breach?

INC Ransom added Accenture to its dark web leak site on the night of 1 December 2026, according to Escudo Digital. The post carried 23 images as proof and a countdown of about 22 days, which ends around 23 December.

The group claims more than 35 GB of data. The Record reports that INC described the data as covering employees and network infrastructure. Escudo Digital adds that the gang says the files include documents from companies and agencies that hired Accenture as a contractor.

One of the published images, according to Escudo Digital, appears to show the cover page of a security and privacy assessment of a call centre run by the Massachusetts Health Connector. The gang also claims to hold AWS credentials tied to one of Accenture's cloud storage environments. Neither claim has been verified.

<figure>
  <img src="/assets/images/experimental/accenture-breach-inc-ransom-foxconn-whitearmor-timeline.svg" alt="Timeline of the WhiteArmor Foxconn claim, the INC Ransom Accenture claim and both leak deadlines" width="1200" height="675" loading="lazy">
  <figcaption>Both claims landed within four days, and both leak countdowns expire before Christmas. Data: BreachNews, The Record, Escudo Digital.</figcaption>
</figure>

### What did Accenture say?

An Accenture spokesperson told The Record on 2 December that the company is aware of the INC claims and is investigating. The company said the incident was "limited to a single environment" and that there was no evidence of widespread impact to Accenture or client systems.

That statement is narrow on purpose. As Brandefense points out, it does not name the environment, the way in, or how much data, if any, left the network. Accenture has not confirmed the 35 GB figure.

### Has Accenture been targeted before?

Yes, more than once. The Record notes that the LockBit gang attacked Accenture in 2021. Escudo Digital reports that in July 2026 a forum post offered about 35 GB said to belong to Accenture, including source code, private keys and cloud credentials, and that Accenture said at the time it had resolved the underlying issue. Escudo Digital says there is no evidence linking that sale to the INC claim.

## What is INC Ransom?

INC Ransom is a ransomware-as-a-service (RaaS) operation, meaning the core group builds the malware and leak site while affiliates break into victims and share the ransom. MITRE ATT&CK tracks it as group G1032 and says it has been active since at least July 2023. Trend Micro tracks the same cluster as Water Anito.

The group uses double extortion: it steals data first, then encrypts systems, and threatens to publish the data if the victim does not pay. Trend Micro describes two leak sites, one private site that victims log in to and one public site for leaked data.

### How big is INC Ransom?

The Hacker News reported in June 2026 that INC had claimed at least 830 victims since August 2023, citing ransomware.live, with more than 65% of them in the United States. Its most targeted sectors were legal services, manufacturing, construction, technology and health care.

The same report cites ZeroFox figures for the first quarter of 2026, which put INC fourth among ransomware groups with more than 120 incidents.

<figure>
  <img src="/assets/images/experimental/accenture-breach-inc-ransom-foxconn-whitearmor-q1-2026-groups.svg" alt="Bar chart of ransomware incidents in Q1 2026 for Qilin, Akira, The Gentlemen and INC Ransom" width="1200" height="675" loading="lazy">
  <figcaption>INC Ransom ranked fourth in Q1 2026, behind Qilin, Akira and The Gentlemen. Data: ZeroFox via The Hacker News.</figcaption>
</figure>

Past victims named by The Record include a Michigan healthcare system, the State Bar of Texas, Yamaha Motor and Xerox. For the wider picture of who is most active this year, see our breakdown of the [Q3 2026 ransomware reports on Qilin and The Gentlemen](/experimental/q3-2026-ransomware-reports-qilin-gentlemen/).

### Is INC Ransom linked to Lynx?

Probably. The Hacker News reports that INC's Windows and Linux encryptors were offered for sale in May 2024, and that the Lynx and Sinobi operations that followed show significant code overlap with INC. Trend Micro calls Lynx the alleged buyer of INC's source code and says that claim is unproven.

## How does INC Ransom usually break in?

Nobody has said how INC got into Accenture. What follows is the group's general playbook from MITRE ATT&CK, Trend Micro and The Hacker News, which is useful for hunting but is not a description of this incident.

### Initial access

MITRE lists three entry routes: exploiting public-facing applications (T1190), phishing (T1566) and valid accounts (T1078). Trend Micro adds that INC affiliates often buy working logins from initial access brokers, criminals who break into networks and sell the access.

The Hacker News lists the specific flaws INC has used: CVE-2023-3519 and CVE-2025-5777 in Citrix NetScaler, CVE-2023-48788 in Fortinet EMS, and CVE-2024-57727 in SimpleHelp. All of them sit on internet-facing systems.

### Inside the network

Once inside, affiliates map the domain with AdFind, Nltest and Advanced IP Scanner, according to MITRE. They move laterally over RDP and with PsExec, which MITRE says has been renamed to winupd to blend in, and keep access with remote tools such as AnyDesk.

Trend Micro reports that INC uses Mimikatz and a script that pulls stored credentials out of Veeam backup servers. The Hacker News says a newer Veeam credential dumper handles deployments that use salted DPAPI encryption, and that affiliates have used vulnerable drivers to switch off security tools (a technique called bring your own vulnerable driver, or BYOVD).

<figure>
  <img src="/assets/images/experimental/accenture-breach-inc-ransom-foxconn-whitearmor-inc-attack-chain.svg" alt="Six-stage INC Ransom intrusion chain from initial access to leak site extortion" width="1200" height="675" loading="lazy">
  <figcaption>INC's documented playbook relies on edge-device flaws, common admin tools and cloud sync for data theft. Data: MITRE ATT&amp;CK G1032, Trend Micro, The Hacker News.</figcaption>
</figure>

### Data theft and extortion

Data is packed with 7-Zip or WinRAR (T1560.001), staged (T1074), and sent out with Rclone or MegaSync to cloud storage (T1567.002, T1537). Only then, in many cases, does encryption follow (T1486).

That order matters for the Accenture claim. Neither The Record nor Escudo Digital reports any encryption at Accenture, and the gang's leverage is the stolen files, not locked systems.

## What happened in the Foxconn cyberattack?

The WhiteArmor gang listed Foxconn on its leak site on 29 November 2026, according to BreachNews. It claimed 30,120 files and 12 GB of data, called the haul Foxconn's HR and recruitment backbone, and demanded $15 million in Bitcoin with a release date of 19 December.

On 2 December, Hon Hai Precision Industry, Foxconn's legal name, filed a notice with the Taiwan Stock Exchange. BreachNews quotes the filing as saying "certain information systems of the Group were subjected to a cyberattack". The filing says the company secured the compromised servers and patched the relevant security vulnerabilities, and that the attack had no material impact on its finances or business.

Foxconn also told The Record that "no instances of malicious encryption of host systems have been detected". It did not confirm any data theft.

### What does WhiteArmor claim to have?

BreachNews lists the claimed contents: 205,512 job candidate records with Chinese national ID numbers, 1,546 full employee identities, 19,734 supplier records, 236,580 factory station-pass records, 751 bidding sessions and employee vehicle records with home addresses.

<figure>
  <img src="/assets/images/experimental/accenture-breach-inc-ransom-foxconn-whitearmor-whitearmor-claims.svg" alt="Headline figures from the WhiteArmor claim against Foxconn, including record counts and ransom demand" width="1200" height="675" loading="lazy">
  <figcaption>WhiteArmor's claimed Foxconn haul is mostly people data: applicants, staff, suppliers and site passes. All figures are the gang's own and unverified. Data: BreachNews.</figcaption>
</figure>

On 2 December the gang raised its stated size from 12 GB to 55 GB without changing the file or record counts, BreachNews reports. Hon Hai's own filing cites the 55 GB figure as WhiteArmor's claim. The Record and crypto.news still give 12 GB. The change in size without any change in counts is a reason to treat both numbers with care.

### Who is WhiteArmor?

WhiteArmor is a new extortion group. BreachNews says it began posting victims in October 2026 and says it focuses on data extortion rather than encryption. It has named Eversource Energy, J.B. Hunt, Ryder and Echo Global Logistics, and Maersk confirmed data theft from a legacy system after WhiteArmor demanded $5 million, according to BreachNews.

Foxconn was also hit in May 2026, when the Nitrogen ransomware group claimed 8 TB from North American factories. No source links that incident to WhiteArmor.

## Accenture vs Foxconn: how the two claims compare

The two incidents share a date and nothing else that has been shown. Different gangs, different data, different business models.

| | Accenture | Foxconn (Hon Hai) |
|---|---|---|
| Claimed by | INC Ransom | WhiteArmor |
| First claimed | Night of 1 Dec 2026 | 29 Nov 2026 |
| Claimed data | 35 GB+, client documents, AWS credentials | 12 GB, later 55 GB, HR, supplier, factory data |
| Ransom | Not reported | $15 million in Bitcoin |
| Leak deadline | About 23 Dec 2026 | 19 Dec 2026 |
| Company statement | Single environment, no widespread impact | Servers secured, vulnerabilities patched |
| Encryption | Not reported | None detected, per Foxconn |
| Data theft confirmed | No | No |
| Group profile | RaaS since 2023, 830+ claimed victims | Extortion-only, active since Oct 2026 |

For Accenture, the main concern is downstream: a consultancy holds documents and access for its clients. For Foxconn, the concern is people: applicants and staff whose national ID numbers may now be in criminal hands. Both patterns repeat earlier cases, such as the [vendor breach that n0n used to hit Visa and JPMorgan data](/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach/) and the [SAP Project Granite breach that started with a GitHub token](/experimental/sap-project-granite-github-token-breach/).

## Who is affected and how to check exposure

### Accenture clients

Accenture says it has no evidence of widespread impact to client systems. Being named in a supplier's extortion claim does not mean your own systems were breached.

Still, any organisation that shares credentials, cloud access or sensitive documents with Accenture teams should treat this as a third-party incident. Ask your Accenture contact through existing channels, using contact details already on file, whether your engagement used the affected environment.

### Foxconn applicants, staff and suppliers

If WhiteArmor's claim is accurate, the people most exposed are job applicants and employees in China whose national ID numbers were in recruitment systems, and suppliers whose records and bidding data were listed. Expect targeted phishing that quotes real job, supplier or site-access details.

## How to detect activity like this

No indicators of compromise have been published for either incident. Hunt for the behaviours that INC Ransom and other data extortion crews are documented to use:

- **Edge device logs.** Look for exploitation attempts and new admin sessions on Citrix NetScaler, Fortinet EMS and SimpleHelp, the products named by The Hacker News.
- **Remote access tools.** Flag new installs of AnyDesk, ScreenConnect, TeamViewer or TightVNC on servers, and PsExec service creation, including renamed copies.
- **Discovery bursts.** Alert on AdFind, Nltest domain trust queries and Advanced IP Scanner runs from accounts that do not normally use them.
- **Backup servers.** Watch Veeam hosts for credential access and for unexpected PowerShell; INC targets them for stored passwords.
- **Exfiltration.** Look for Rclone, MegaSync, large 7-Zip or WinRAR archives, and sustained uploads to cloud storage from servers.
- **Cloud keys.** If INC's AWS claim matters to you, review CloudTrail for unfamiliar access keys, new IAM users and bulk S3 reads.

Relevant ATT&CK techniques from MITRE's INC Ransom entry: T1190, T1566, T1078, T1219, T1560.001, T1074, T1567.002, T1537, T1486 and T1657.

## What defenders should do now

1. **Patch internet-facing devices first.** INC's known entry points are VPN, gateway and remote support products. Check NetScaler, Fortinet EMS and SimpleHelp versions against vendor advisories.
2. **Rotate anything shared with the named suppliers.** Accenture clients should review and rotate credentials, API keys and cloud access granted to Accenture staff or systems.
3. **Require phishing-resistant MFA** on VPN, remote access and cloud consoles, since bought credentials are a standard INC route.
4. **Lock down remote admin tools.** Allow-list approved remote access software and block the rest.
5. **Protect backups.** Isolate Veeam and other backup servers, and keep offline copies. Trend Micro lists backups and least privilege among its core INC mitigations.
6. **Monitor egress to cloud storage** from servers and alert on Rclone and MegaSync.
7. **Prepare for phishing.** Warn staff, applicants and suppliers about messages that reuse leaked details, especially near the 19 and 23 December deadlines.

## Open questions

- **How did the attackers get in?** Neither company has named an entry point. Hon Hai says it patched vulnerabilities but did not name the product or CVE.
- **What is the single environment?** Accenture has not said which environment was hit or whether client data was in it.
- **Is the data real?** Neither gang's claim has been independently verified, and WhiteArmor's size changed from 12 GB to 55 GB with no change in counts.
- **When was the INC claim posted?** Escudo Digital says the night of 1 December. The Record says INC made its claim on Wednesday, 2 December.
- **Is the July 2026 sale related?** Escudo Digital notes that a forum seller offered about 35 GB of alleged Accenture data in July 2026, the same size INC now claims, but says no evidence links the two.
- **Will either company pay?** Neither has said, and no source reports a ransom amount for Accenture.

## The bottom line

The Accenture breach and the Foxconn cyberattack are both data extortion claims that the companies have confirmed only in part: each admits an incident, and neither admits data loss. Until that changes, clients and suppliers should treat both as third-party exposure, rotate what they share, and watch for phishing that uses leaked details before the leak deadlines on 19 and 23 December.

## Sources

- [The Record: Accenture, Foxconn confirm breaches after ransomware groups claim attacks](https://therecord.media/accenture-foxconn-ransomware-cyber)
- [Escudo Digital: Accenture investigates INC Ransom's claim that it stole more than 35 GB of data](https://www.escudodigital.com/en/cybersecurity/accenture-investigates-inc-ransoms-claim-stole-more-35-gb-data.html)
- [Brandefense: Accenture security incident, scope and checks](https://brandefense.io/security-news/accenture-limited-security-incident-december-2026/)
- [BreachNews: Foxconn confirms cyberattack as WhiteArmor raises its claim to 55GB](https://breachnews.com/ransomware/foxconn-hon-hai-cyberattack-whitearmor/)
- [BreachNews: WhiteArmor claims Foxconn HR and recruitment data](https://breachnews.com/ransomware/foxconn-whitearmor-ransomware-leak-site-claim/)
- [crypto.news: WhiteArmor claims Foxconn data theft, demands $15M in Bitcoin](https://crypto.news/foxconn-whitearmor-bitcoin-demand)
- [MITRE ATT&CK: INC Ransom (G1032)](https://attack.mitre.org/groups/G1032/)
- [Trend Micro: Ransomware Spotlight, INC](https://www.trendmicro.com/vinfo/us/security/news/ransomware-spotlight/ransomware-spotlight-inc)
- [The Hacker News: INC ransomware claims 830 victims](https://thehackernews.com/2026/06/inc-ransomware-claims-830-victims-since.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
