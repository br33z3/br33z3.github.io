---
title: "Nvidia Hack Claim: INC Ransom Says It Took 650GB"
short_title: "Nvidia INC Claim"
description: "Nvidia hack claim number two: INC Ransom says it stole 650GB of chip files, including Vera Rubin prototypes, two weeks after The Gentlemen. What is verified."
date: 2026-12-04
order: 279
image: /assets/images/experimental/nvidia-hack-inc-ransom-650gb-claim.png
image_alt: "Nvidia hack claim by INC Ransom, with 650GB of alleged chip and firmware files"
tags: [Nvidia hack, INC Ransom, ransomware leak sites, data extortion, supply chain security, Vera Rubin, incident response]
tldr:
  - "INC Ransom added Nvidia to its leak site on 3 December 2026, claiming about 650GB of files from projects dated 2019 to 2026, including Vera Rubin prototype material and firmware."
  - "It is the second ransomware claim against Nvidia in 16 days: The Gentlemen listed the company on 18 November, and INC says its attack is a separate, new event."
  - "Nvidia had not commented on the INC claim when The Register, BreachNews and IBTimes published. No outlet has verified the data, and nothing shows customer data was taken."
  - "INC Ransom has listed more than 1,000 victims since 2023 and usually gets in through internet-facing appliances, phishing or bought logins, then steals data with Rclone or MegaSync."
faq:
  - q: "Was Nvidia hacked by INC Ransom?"
    a: "It is not confirmed. INC Ransom listed Nvidia on its leak site on 3 December 2026 and posted screenshots, but no outlet has verified the data and Nvidia had not commented on this claim as of 4 December 2026."
  - q: "What data does INC Ransom claim to have stolen from Nvidia?"
    a: "About 650GB covering projects from 2019 to 2026. The listing names design kits, bills of materials, CAD files, validation material, BIOS, BMC and CPLD firmware, drivers, a technology roadmap, Vera Rubin prototype projects and joint projects with Oracle, Meta and other customers."
  - q: "Is the INC Ransom Nvidia claim the same as The Gentlemen claim?"
    a: "INC says it is not. Its listing calls the attack a new event unrelated to the news of past weeks. The Register and IBTimes say it is unclear whether the 650GB overlaps with the files The Gentlemen claimed in November."
  - q: "When is the INC Ransom deadline for Nvidia?"
    a: "BreachNews saw a countdown of 20 days and 17 hours on 3 December, which points to about 24 December 2026. The Register reports a 20-day threat and IBTimes reports 21 days, so the exact deadline varies by source."
  - q: "What is INC Ransom?"
    a: "INC Ransom is a ransomware-as-a-service operation that MITRE ATT&CK tracks as G1032, active since at least July 2023. Secureworks calls it GOLD IONIC and Trend Micro calls it Water Anito. It steals data before encrypting and has listed more than 1,000 victims."
  - q: "Did Nvidia say anything about the hack?"
    a: "Not about the INC claim. On 19 November 2026, about The Gentlemen claim, Nvidia said it was investigating an incident that may have affected a third-party partner and had found no indication its own systems or networks were affected."
  - q: "Should Nvidia customers change passwords or worry about card data?"
    a: "Nothing in either claim mentions consumer accounts, passwords or payment cards. The alleged files are engineering, supplier and business documents. Partners named in the listing should check their own exposure and watch for phishing that uses the Nvidia name."
  - q: "How does INC Ransom usually break into companies?"
    a: "MITRE and The Hacker News describe exploits against internet-facing systems such as Citrix NetScaler, Fortinet EMS and SimpleHelp, plus phishing and logins bought from access brokers. Affiliates then use RDP, PsExec and Mimikatz, and exfiltrate data with Rclone or MegaSync."
---

Two different ransomware gangs have now claimed Nvidia in just over two weeks. On 3 December 2026, INC Ransom put Nvidia on its leak site and said it holds about 650GB of chip designs, firmware and Vera Rubin prototype files.

Was Nvidia hacked? Not that anyone has proven. The Nvidia hack claim by INC Ransom comes with 25 screenshots and a countdown, but no outlet has verified the data, and Nvidia had not commented when The Register, BreachNews and IBTimes covered it on 3 and 4 December. The claim was first reported on 3 December 2026 by BreachNews, which viewed the listing that morning, and by The Register the same evening.

This article sets out what INC says it took, how this claim differs from The Gentlemen's, what is known about INC Ransom, and what Nvidia partners and other defenders should check now.

* TOC
{:toc}

## What happened in the Nvidia hack claim?

INC Ransom, a ransomware group active since 2023, added nvidia.com to its data leak site on 3 December 2026. The post says the group holds roughly 650GB of data from Nvidia projects running from 2019 to 2026.

The listing frames the incident as a new event with nothing to do with recent news, a pointed reference to The Gentlemen's claim against Nvidia in November. INC also says it called Nvidia staff and that most showed little interest in dealing with it, which gave The Register its headline: the crew claims the executives did not care.

<figure>
  <img src="/assets/images/experimental/nvidia-hack-inc-ransom-650gb-claim-timeline.svg" alt="Timeline of the two Nvidia hack claims from 18 November to the INC countdown in late December" width="1200" height="675" loading="lazy">
  <figcaption>INC's listing came 15 days after The Gentlemen's, with a fresh countdown to about 24 December. Data: BreachNews, The Register.</figcaption>
</figure>

### Who reported it first?

BreachNews says it viewed the listing at about 6:53 AM Eastern on 3 December, when the page header showed 232 views. The Register published at 20:07 UTC the same day. IBTimes Singapore followed on 4 December, citing an observation by the threat tracker Hackmanac dated 3 December.

No source we found reports the listing before 3 December.

## What does INC Ransom claim it stole from Nvidia?

According to the listing as described by BreachNews and IBTimes, the 650GB covers a wide spread of engineering and business material:

| Category | Examples named in the listing |
|---|---|
| Hardware design | Design kits, bills of materials (BOMs), CAD files |
| Testing | Validation materials |
| Firmware and software | BIOS, BMC and CPLD firmware and debugging material, drivers, NDA-protected and proprietary chip software |
| Strategy | A technology roadmap, data center expansion plans |
| Products | Vera Rubin prototype projects |
| Commercial | RFQ and RFP documents, proposals, agreements, correspondence, joint projects with Oracle, Meta and other customers |

A few terms are worth defining. A BOM is the full parts list for a piece of hardware. BMC, the baseboard management controller, is the small computer on a server board that lets administrators manage it remotely. A CPLD is a programmable logic chip that handles low-level board functions such as power sequencing. Vera Rubin is the name of Nvidia's next data center platform.

<figure>
  <img src="/assets/images/experimental/nvidia-hack-inc-ransom-650gb-claim-claim-stats.svg" alt="Four figures from the INC Ransom Nvidia listing: 650GB, eight years, 25 screenshots, no Nvidia statement" width="1200" height="675" loading="lazy">
  <figcaption>Every figure here comes from the group's own listing, and none has been independently verified. Data: INC leak site via BreachNews.</figcaption>
</figure>

### What evidence did the group post?

BreachNews and IBTimes count a gallery of 25 screenshots. BreachNews says some carry "NVIDIA Confidential" markings, but it did not open the gallery and has not seen any data.

Cybernews researcher Rasa Jurgutytė, quoted by IBTimes, said the screenshots show BOM documents, data center physical infrastructure configurations, manufacturing operations information and hardware component comparisons. She also noted references to Ingrasys, an Nvidia supplier that BreachNews describes as a Foxconn subsidiary.

The listing also includes phone numbers. BreachNews counted more than 20, some with names, and redacted them. IBTimes says more than a dozen. The Register reports the group says some belong to members of CEO Jensen Huang's family.

### How long is the countdown?

Sources disagree slightly. BreachNews read a timer of 20 days and 17 hours, which puts the deadline at about 24 December. The Register reports a 20-day threat and IBTimes says 21 days.

BreachNews adds one detail the others leave out. The countdown is labelled as a credentials leak, tied to what the group calls S3 credentials scoped to an nvidia.com workspace bucket. S3 is Amazon's cloud storage service, and a bucket is one storage container in it. If real, leaked cloud keys would be a more urgent problem than leaked documents, because anyone could use them until they are revoked.

## Is this the same as The Gentlemen's Nvidia claim?

INC says no, and the two claims do look different on paper. Nobody outside the groups can yet say whether the data overlaps. The Register and IBTimes both call that question open.

Here is how the two claims compare, using what BreachNews, The Register and our earlier coverage of [The Gentlemen's Nvidia breach claim](/experimental/nvidia-breach-claim-gentlemen-ransomware/) report:

| | The Gentlemen | INC Ransom |
|---|---|---|
| Listed | 18 November 2026 | 3 December 2026 |
| Claimed size | Not stated on listing | About 650GB |
| Claimed route | A supplier breach that reached Nvidia's internal network | Not stated |
| Evidence | Document images and a domain controller screenshot, then auction posts on 29 November | 25 screenshots, phone numbers |
| Named content | Vera Rubin NVL144 drawings, connector and SerDes data, pricing, domain controller screenshot | Design kits, BOMs, firmware, roadmap, Vera Rubin prototypes |
| Nvidia response | Investigating an incident that may have affected a third-party partner | No comment as of 4 December |

Both claims point at Vera Rubin and at the supply chain. The Gentlemen said their data came through a supplier. INC's screenshots, according to the Cybernews researcher, reference Ingrasys. That pattern fits a common reality of hardware companies: their most sensitive engineering files are shared with contract manufacturers, board makers and cooling suppliers, and each of those is a separate place to steal them from.

### What did Nvidia say last time?

On 19 November, about The Gentlemen claim, Nvidia said it was investigating an incident that may have affected a third-party partner and had found no indication that its own systems or networks were affected. The Gentlemen later claimed Nvidia learned of the incident on 2 November and joined talks on 4 November. Those dates come only from the group.

Nvidia did not respond to The Register's request for comment on the INC claim.

## What is INC Ransom?

INC Ransom is a ransomware-as-a-service (RaaS) operation. In RaaS, a core team runs the malware and leak site, and affiliates break into victims and split the ransom. MITRE ATT&CK tracks it as group G1032 and says it has been active since at least July 2023. Secureworks calls the same group GOLD IONIC, and Trend Micro tracks it as Water Anito.

The group uses double extortion: it steals data first, then encrypts systems, then threatens to publish. Trend Micro describes two leak sites, a private one where victims log in to negotiate and a public one for leaked data. The Register and IBTimes say the group is believed to be based in Russia or the wider CIS region.

### How big is INC Ransom?

BreachNews puts INC's leak-site count at more than 1,000 victims, and IBTimes cites 1,084 on ransomware.live. In June 2026, The Hacker News reported 830 claimed victims since August 2023, with more than 65% in the United States, and named legal services, manufacturing, construction, technology and health care as the most targeted sectors.

The same Hacker News report cites ZeroFox figures for the first quarter of 2026 that rank INC fourth by incident count.

<figure>
  <img src="/assets/images/experimental/nvidia-hack-inc-ransom-650gb-claim-q1-2026-groups.svg" alt="Bar chart of Q1 2026 ransomware incidents for Qilin, Akira, The Gentlemen and INC Ransom" width="1200" height="675" loading="lazy">
  <figcaption>Both groups that claimed Nvidia rank in the top four by volume. Data: ZeroFox via The Hacker News.</figcaption>
</figure>

### Who else has INC claimed recently?

INC has been busy. Our article on the [Accenture breach claimed by INC Ransom](/experimental/accenture-breach-inc-ransom-foxconn-whitearmor/) covers its 35GB listing from 1 December, which Accenture confirmed it was investigating and said was limited to a single environment. BreachNews also lists a claim against Lloyd's insurer Brit Insurance on 27 November, and reports that an alleged INC affiliate was extradited from Italy in November to face US charges over hospital extortion.

### Is INC Ransom linked to Lynx?

The Hacker News reports that INC's Windows and Linux encryptors were offered for sale in May 2024 and that the Lynx and Sinobi operations show significant code overlap with INC. Trend Micro says Lynx allegedly bought INC's source code and calls that claim unproven.

## How does INC Ransom usually break in?

Nobody has said how INC got the Nvidia data, or from whom. What follows is the group's documented playbook. It is useful for hunting, but it is not a description of this incident.

<figure>
  <img src="/assets/images/experimental/nvidia-hack-inc-ransom-650gb-claim-inc-playbook.svg" alt="Seven-stage INC Ransom intrusion chain from initial access through exfiltration to leak site extortion" width="1200" height="675" loading="lazy">
  <figcaption>INC relies on edge-device flaws, common admin tools and cloud sync software, which leaves detectable traces at every stage. Data: MITRE ATT&amp;CK G1032, The Hacker News.</figcaption>
</figure>

### Initial access

MITRE lists exploiting public-facing applications (T1190), phishing (T1566) and valid accounts (T1078). The Hacker News names the flaws: CVE-2023-3519 and CVE-2025-5777 in Citrix NetScaler, CVE-2023-48788 in Fortinet EMS and CVE-2024-57727 in SimpleHelp. Trend Micro adds that affiliates buy working logins from initial access brokers, criminals who break into networks and sell the access.

### Inside the network

MITRE records domain discovery with AdFind, Nltest and Net, network scanning with NETSCAN.EXE and Advanced IP Scanner, and lateral movement over RDP (T1021.001). Affiliates have renamed PsExec to winupd (T1036.005) and run the encryptor as a service with that name (T1569.002). Remote tools include AnyDesk and PuTTY (T1219).

For credentials, Trend Micro reports Mimikatz and a script that pulls stored passwords from Veeam backup servers. The Hacker News says a newer Veeam dumper handles salted DPAPI encryption, and that affiliates have used vulnerable drivers to switch off security tools, a technique called bring your own vulnerable driver (BYOVD).

### Data theft and extortion

Data is packed with 7-Zip or WinRAR (T1560.001), staged (T1074), then sent to cloud storage with Rclone or MegaSync (T1537). Encryption (T1486) often follows. For a claim like Nvidia's, the stolen files are the entire point, so the exfiltration stage is where defenders have the best chance to notice.

## Who is affected and how do you check exposure?

Based on what is public, the people with something to check are not consumers. Neither claim mentions customer accounts, passwords or payment cards.

The groups that should act are:

- **Nvidia suppliers and manufacturing partners.** Both claims hint at the supply chain. If you hold Nvidia design files, BOMs or firmware, assume you could be the source and check your own logs.
- **Companies named as joint project partners.** The INC listing names Oracle and Meta. Partner teams should review what was shared with Nvidia and through which channels.
- **Nvidia staff and partner staff.** Phone numbers in the listing mean targeted vishing (voice phishing) and SMS scams are likely. Warn staff that callers may quote real project names.
- **Anyone using AWS credentials tied to shared buckets.** If your organisation exchanges files with Nvidia through cloud storage, rotate those keys now rather than wait for the countdown.

## How do you detect INC Ransom activity?

You cannot detect this specific incident from outside Nvidia. You can hunt for the behaviours INC affiliates repeat.

### Log sources that matter

- **Edge appliance logs** for Citrix NetScaler, Fortinet EMS and SimpleHelp, checked against the CVEs above.
- **Windows Security and System logs**, especially event ID 7045 (new service installed), where a service called winupd is a strong signal.
- **EDR process telemetry** for AdFind, Nltest, NETSCAN.EXE, Advanced IP Scanner, Mimikatz and renamed PsExec binaries.
- **Proxy, DNS and firewall logs** for Rclone and MegaSync traffic, and for large uploads to cloud storage that your organisation does not use.
- **Backup server logs**, since Veeam credential theft is a documented step.
- **Cloud audit logs** such as AWS CloudTrail for S3 access from unfamiliar IP addresses or access keys.

### Behaviours to alert on

1. Archive tools creating large password-protected files on file servers.
2. Remote access tools such as AnyDesk appearing on servers where they were never installed.
3. Domain-wide discovery commands run from a single workstation in a short window.
4. Attempts to load known vulnerable drivers, or to stop EDR and Defender services.

MITRE's G1032 page lists the full technique set and is the best reference for building detections.

## What should defenders do now?

Prioritised for Nvidia partners first, then everyone else:

1. **Rotate shared cloud credentials.** Revoke and reissue any AWS access keys used to exchange files with Nvidia or its suppliers, and review CloudTrail for unusual S3 reads.
2. **Patch internet-facing appliances.** Confirm Citrix NetScaler, Fortinet EMS and SimpleHelp are fixed for the CVEs INC is known to use.
3. **Require multi-factor authentication on every remote access path**, including VPNs and vendor portals, since bought logins are a documented entry route.
4. **Protect backup servers.** Isolate Veeam and other backup consoles, and change any credentials they store.
5. **Block unapproved sync tools.** Prevent Rclone and MegaSync from running or reaching the internet unless there is a business need.
6. **Brief staff on vishing.** Expect calls and texts that cite real projects and real colleagues.
7. **Map where your crown-jewel files live.** List which suppliers hold your designs and firmware, and include them in incident response planning.

## Open questions

- **Is the data real?** No outlet has seen the files. Screenshots can be old, recycled or taken from a partner.
- **Whose network was it?** The Ingrasys references and The Gentlemen's supplier story both point outward, but neither Nvidia nor any supplier has confirmed an intrusion linked to INC.
- **Does it overlap with The Gentlemen's data?** INC says no. The Register and IBTimes say it is unclear.
- **Are the S3 credentials live?** Only BreachNews mentions them, and only as a label on the countdown.
- **Is there a Foxconn connection?** BreachNews notes Foxconn confirmed a separate attack after a WhiteArmor listing on 2 December, but says there is no public evidence linking it to this claim.

## The bottom line

The Nvidia hack claim from INC Ransom is a second, louder version of a story that is still unproven: a ransomware group says it holds Nvidia's most sensitive engineering files, and Nvidia has not confirmed anything. Treat the listing as a lead, not a fact, and spend the waiting time on what you control: shared credentials, supplier access and the INC techniques MITRE already documents.

## Sources

- The Register (Jessica Lyons), [Nvidia ransomed again, crew claims execs didn't care](https://www.theregister.com/cyber-crime/2026/12/03/nvidia-ransomed-again-crew-claims-execs-didnt-care/5314398), 3 December 2026
- BreachNews, [INC Ransom claims 650GB Nvidia data theft, says attack is unrelated to earlier leak claim](https://breachnews.com/ransomware/nvidia-inc-ransom-leak-site-claim/), 3 December 2026
- IBTimes Singapore (Bhaswati Guha Majumder), [Hackers claim they stole 650GB of Nvidia's secrets](https://www.ibtimes.sg/hackers-claim-they-stole-650gb-nvidias-secrets-give-ai-giant-21-days-respond-97036), 4 December 2026
- BreachNews, [The Gentlemen claims NVIDIA chip designs, auctions alleged Rubin and Vera documents](https://breachnews.com/ransomware/nvidia-the-gentlemen-ransomware-leak-claim/), 29 November 2026, updated 3 December 2026
- The Record (Jonathan Greig), [Accenture, Foxconn confirm breaches after ransomware groups claim attacks](https://therecord.media/accenture-foxconn-ransomware-cyber), 2 December 2026
- MITRE ATT&CK, [INC Ransom (G1032)](https://attack.mitre.org/groups/G1032/)
- The Hacker News (Ravie Lakshmanan), [INC ransomware claims 830 victims since 2023](https://thehackernews.com/2026/06/inc-ransomware-claims-830-victims-since.html), 18 June 2026
- Trend Micro, [Ransomware Spotlight: INC](https://www.trendmicro.com/vinfo/us/security/news/ransomware-spotlight/ransomware-spotlight-inc), 29 October 2024

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
