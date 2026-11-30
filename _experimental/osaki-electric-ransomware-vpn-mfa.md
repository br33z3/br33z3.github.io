---
title: "Osaki Electric Ransomware: 57 Hours, One VPN Without MFA"
short_title: "Osaki Electric Ransomware"
description: "Osaki Electric ransomware stopped smart meter production at three sites. The company blames a VPN account without MFA. Timeline, Qilin claim and fixes."
date: 2026-12-01
order: 169
image: /assets/images/experimental/osaki-electric-ransomware-vpn-mfa.png
image_alt: "Osaki Electric ransomware attack entering through a VPN device and halting smart meter production"
tags: [Osaki Electric ransomware, ransomware, VPN security, multi-factor authentication, Qilin, manufacturing security, incident response]
tldr:
  - "Osaki Electric, a Japanese smart meter maker listed on the TSE Prime market, confirmed on 17 November 2026 that ransomware had encrypted some of its virtual servers. Production at three sites stopped."
  - "The company says the attacker entered at about 01:30 on 15 November through its VPN device, most likely by guessing the password of an account that still had no multi-factor authentication."
  - "Osaki confirmed data was sent to an external cloud storage service and that technical information was posted online. It says it will not comply with the attacker's demands. The Qilin group listed Osaki on its leak site, according to BreachNews; Osaki has not named any group."
  - "Osaki planned a phased restart: production from 27 November, shipments of existing orders from 1 December and new orders from 7 December. It says smart meters already in use are not affected."
faq:
  - q: "What happened in the Osaki Electric ransomware attack?"
    a: "An attacker entered Osaki Electric's network through its VPN device on 15 November 2026, sent data to an external cloud storage service and encrypted some virtual servers. Osaki found the encryption on 17 November, cut external connections and stopped production at three sites."
  - q: "How did hackers get into Osaki Electric?"
    a: "Osaki says the attacker bypassed authentication on the VPN device it uses for remote access. It believes it is highly likely the attacker made repeated password attempts against an account that did not yet have multi-factor authentication."
  - q: "Did the Osaki Electric attack affect smart meters in homes?"
    a: "Osaki says no. Its notices state the attack targeted internal systems, not its products or services, and that no impact on the operation of products in use had been confirmed as of 25 November 2026."
  - q: "Which ransomware group attacked Osaki Electric?"
    a: "Osaki has not named a group. BreachNews reported that the Qilin ransomware operation listed Osaki as a victim on its leak site on 18 November 2026 and posted about a dozen proof images, which BreachNews said it had not verified."
  - q: "Was data stolen from Osaki Electric?"
    a: "Yes, to some extent. Osaki confirmed that data was sent from its internal systems to an external cloud storage service and that technical information believed to be from its systems was posted online. The full content and scope were still under investigation on 25 November."
  - q: "Did Osaki Electric pay the ransom?"
    a: "Osaki's third report says its policy is not to comply with the attacker's demands. It has not disclosed any ransom amount."
  - q: "When does Osaki Electric resume production?"
    a: "Osaki planned a phased restart of production from 27 November 2026, shipments of already ordered products from 1 December and new orders that depend on customer system links from 7 December. These are planned dates the company called an outlook."
  - q: "How can companies prevent a VPN password-guessing attack like this?"
    a: "Enforce multi-factor authentication on every VPN account with no exceptions, audit for old or unused accounts, alert on repeated failed VPN logins, and keep production networks separated from business networks so one breach does not stop manufacturing."
---

One VPN account without multi-factor authentication. That, according to the company's own investigation, is how an attacker got into Osaki Electric and, 57 hours later, left it unable to build or ship a single smart meter.

In short: the Osaki Electric ransomware attack began at about 01:30 on 15 November 2026, when an attacker passed authentication on the company's VPN device, most likely by guessing the password of an account that lacked MFA. Osaki found encrypted servers on 17 November, shut production at three sites, confirmed data had been sent to external cloud storage, and planned a staged restart running to 7 December.

This article walks through what Osaki has disclosed in three reports, what the Qilin leak site claim adds, how the case compares with Asahi's 2025 ransomware shutdown, and what manufacturers should check this week.

* TOC
{:toc}

## Who is Osaki Electric?

Osaki Electric Co., Ltd. is a Japanese electrical equipment maker listed on the Prime market of the Tokyo Stock Exchange under code 6644. It is best known for smart meters, the digital electricity meters utilities use to read consumption remotely.

BreachNews, citing the Japanese news agency Jiji, reports that Osaki holds about 40% of Japan's domestic smart meter market. BreachNews also cites a company profile saying Osaki was founded in 1937, employs about 2,500 people and has affiliates in the UK, Asia and Oceania. Those figures come from secondary reporting and were not confirmed in Osaki's incident notices.

### Why does a meter maker matter?

Smart meters are not optional hardware for utilities. When a major supplier stops shipping, meter replacement and new connections can wait. Osaki has not named any affected customers, and no source used here says any utility ran short. The risk is in the supply chain, not in the grid itself.

## What happened in the Osaki Electric ransomware attack?

Osaki has published three reports, on 18, 20 and 25 November. Each added detail. Read together, they give an unusually clear picture of a ransomware intrusion from a company's own side.

<figure>
  <img src="/assets/images/experimental/osaki-electric-ransomware-vpn-mfa-timeline.svg" alt="Timeline of the Osaki Electric attack from the 15 November VPN entry to the December restart" width="1200" height="675" loading="lazy">
  <figcaption>Three weeks separate the estimated VPN entry from the planned return of new orders. Data: Osaki Electric notices of 18, 20 and 25 November 2026.</figcaption>
</figure>

### The first report: production stops

On 18 November, Osaki said it had confirmed at around 10:35 on Tuesday 17 November that data on its servers was encrypted. From noon that day it cut connections to external networks.

Production-related systems at its Saitama site and at two related production companies, Iwate Osaki Electric and Osaki Platec, were stopped. Smart meters and other products could not be produced or shipped. The company set up an emergency response headquarters, brought in outside specialists and reported the incident to the police.

### The second report: the way in

On 20 November, Osaki gave the timing and route. It estimates the unauthorised access began at about 01:30 on Sunday 15 November. A weekend night is a common choice for intruders because fewer people are watching.

The company says the attacker bypassed authentication on a VPN device used for remote access. A VPN (virtual private network) device lets staff outside the office connect to the internal network. Osaki believes it is "highly likely" the attacker made repeated password attempts against an account without multi-factor authentication, because some accounts without MFA were still in use.

Multi-factor authentication (MFA) requires a second proof of identity, such as a phone prompt or a hardware key, on top of the password. Without it, a guessed or leaked password is enough.

Osaki says the VPN device was the only point from which the internal network could be reached directly from outside. It found no evidence of access before 15 November. How the account was created, and whether its password had leaked before the attack, were still under investigation.

### The third report: data theft confirmed

On 25 November, Osaki confirmed that data had been sent from its internal systems to an external cloud-type storage service. It asked the storage provider to preserve, isolate and delete the data. It also stated a policy of not complying with the attacker's demands.

The same report said a group company, Osaki Electric Systems, was also accessed on 15 November through the same VPN device. Group companies outside that network, such as Enegate and EDMI, had no confirmed damage.

## How did the attack unfold, step by step?

The chain below is built only from what Osaki has disclosed. The company has not said in which order exfiltration and encryption happened, only that both did.

<figure>
  <img src="/assets/images/experimental/osaki-electric-ransomware-vpn-mfa-attack-chain.svg" alt="Six-stage flow from VPN password guessing to halted smart meter production at Osaki Electric" width="1200" height="675" loading="lazy">
  <figcaption>The whole chain hangs on stage two: one account the MFA rollout missed. Data: Osaki Electric second and third reports.</figcaption>
</figure>

1. **Initial access through the VPN.** The only external entry point was the remote access device.
2. **Password guessing.** Osaki's leading explanation is repeated attempts on an account without MFA.
3. **Spread inside.** The attacker reached the internal network and a group company on the same network.
4. **Exfiltration.** Data was copied to an external cloud storage service, a technique that blends into normal web traffic.
5. **Encryption.** Some virtual servers were encrypted, which is what staff discovered on 17 November.
6. **Shutdown.** Osaki cut external connections and production systems stopped.

### How long was the attacker inside?

About 57 hours passed between the estimated start of access (01:30 on 15 November) and the moment Osaki confirmed encryption (10:35 on 17 November). Dwell time is the period an intruder spends inside a network before being detected. Here it covered a full weekend and Monday.

<figure>
  <img src="/assets/images/experimental/osaki-electric-ransomware-vpn-mfa-key-numbers.svg" alt="Four headline figures from the Osaki Electric ransomware incident including 57 hours of dwell time" width="1200" height="675" loading="lazy">
  <figcaption>Fifty-seven hours was long enough to steal data and encrypt servers before anyone noticed. Data: Osaki Electric notices, November 2026.</figcaption>
</figure>

## Who is behind it? The Qilin claim

Osaki has not named any attacker. Its notices only refer to an unnamed attacker and to information posted on a website Osaki believes the attacker runs, which it found on 19 November.

BreachNews reports that the Qilin ransomware operation, also known as Agenda, listed Osaki with the osaki.co.jp domain on its leak site on 18 November. A leak site is a website where ransomware groups name victims and publish stolen files to pressure them. BreachNews says Qilin posted about a dozen proof images, including what appear to be technical diagrams and quality inspection records, and that it had not verified them.

Two things fit together: the leak site date and Osaki's own statement that technical information appeared online. But the link between Qilin and the intrusion rests on the group's claim, not on a statement by Osaki or an investigator. Treat it as reported, not confirmed. For context on how active Qilin has been this year, see our breakdown of the [Q3 2026 ransomware reports on Qilin and The Gentlemen](/experimental/q3-2026-ransomware-reports-qilin-gentlemen/).

Osaki has asked the public not to access, repost or share links to the posted information.

## Who is affected, and are smart meters safe?

Osaki says the attack targeted internal systems and did not target or affect its products and services, including smart meters. Its third report adds that it had confirmed no impact on production equipment and none on the operation of products in use.

The people and organisations with real exposure are:

- **Business partners.** If leaked files include information covered by confidentiality agreements, Osaki says it will contact those partners individually.
- **Individuals.** If personal data turns out to be included, Osaki says it will report to Japan's Personal Information Protection Commission and notify those affected.
- **Customers waiting on orders.** Utilities and other buyers face delays until shipments resume.
- **Anyone Osaki emails.** The company warned that fake emails or calls claiming to be from Osaki may follow, a common pattern after a breach.

## How long did recovery take?

Osaki said its backups were intact, which is the single biggest factor in how fast a ransomware victim recovers. Its third report set out a phased restart.

<figure>
  <img src="/assets/images/experimental/osaki-electric-ransomware-vpn-mfa-recovery-days.svg" alt="Bar chart of days from encryption discovery to Osaki's production, shipment and new order restarts" width="1200" height="675" loading="lazy">
  <figcaption>Production can come back in ten days, but links with customer systems take twice as long. Data: Osaki Electric third report, planned dates.</figcaption>
</figure>

| Step | Planned date | Days after encryption found |
|---|---|---|
| Phased production restart (Saitama, Iwate Osaki Electric, Osaki Platec) | 27 November 2026 | 10 |
| Shipments of products already ordered | 1 December 2026 | 14 |
| New orders that need links with customer systems | 7 December 2026 | 20 |

The company called these dates an outlook, not a guarantee. The financial impact was still undetermined on 25 November.

### What Osaki changed before restarting

The third report lists the measures taken first:

- The VPN device, and servers that may have relayed traffic, were shut down and not restarted. External access will return only after the connection method and authentication are reviewed.
- Passwords were reset and MFA coverage was being checked.
- Staff PCs were isolated and returned only after checks; mobile PCs had credentials reset.
- The production network was separated from the business network.

Osaki says these steps reduced the risk of re-entry through the same route and of re-encryption.

## How does it compare with Asahi's 2025 ransomware attack?

Osaki is not the first Japanese manufacturer this year or last to lose production to ransomware. The closest comparison is the Asahi Group attack of September 2025, which Qilin also claimed.

| | Osaki Electric (2026) | Asahi Group (2025) |
|---|---|---|
| Disclosed | 18 November 2026 | 29 September 2025, first as a "system failure" |
| Entry point | VPN device, likely password guessing on a non-MFA account (company) | Not stated in the sources used |
| What stopped | Production and shipments at three sites | Orders and shipments to business customers, phone support (INCIBE-CERT) |
| Data | Data sent to external cloud storage, technical information posted | Asahi said about 1.52 million customers, 114,000 external contacts and 275,000 current and former staff and family may be affected (Bitdefender) |
| Claimed by | Qilin, per BreachNews; not confirmed by Osaki | Qilin, which claimed 27 GB and more than 9,300 files (INCIBE-CERT) |
| Ransom | Will not comply with demands | Declined to pay, per Asahi (Bitdefender) |
| Restart | Production after 10 days, new orders after 20 (planned) | Beer production resumed within a week, distribution problems lasted longer (Bitdefender) |

Two lessons repeat. Production can come back quickly when backups survive, but order systems tied to partners recover more slowly. And the data theft keeps unfolding for weeks after the plants restart. Our article on the [Keio ransomware attack and its 1.6 million passport records](/experimental/keio-ransomware-data-breach/) shows how that second phase can grow.

## How to detect a VPN password-guessing intrusion

Osaki has not published indicators of compromise or MITRE ATT&CK mappings. The behaviours it describes map to well-known techniques; the mapping below is ours, not the company's.

| Behaviour Osaki describes | ATT&CK technique (our mapping) | Where to look |
|---|---|---|
| Entry through the remote access VPN | T1133 External Remote Services | VPN appliance authentication logs |
| Repeated password attempts | T1110 Brute Force | Failed login counts per account and per source IP |
| Data sent to cloud storage | T1567.002 Exfiltration to Cloud Storage | Proxy, firewall and DNS logs for large uploads |
| Virtual servers encrypted | T1486 Data Encrypted for Impact | Hypervisor and EDR alerts, mass file changes |

### Signals worth an alert

- **Failed VPN logins in bursts**, especially outside working hours. Osaki's attacker started at 01:30 on a Sunday.
- **A successful VPN login for an account with no MFA enrolment.** If your VPN allows that at all, every such login should be reviewed.
- **First-time VPN use by a dormant account.** Osaki is still investigating how its account was created, which suggests it may not have been well tracked.
- **Large outbound transfers to consumer or cloud storage services** from servers that normally never talk to them.
- **Logins from the VPN pool to many internal hosts in a short time**, a sign of someone mapping the network.

Remote access appliances are a favourite target because they sit on the internet by design. Our piece on [Pass-the-Device and VPN trust](/experimental/pass-the-device-sase-vpn-trust-code-blue-2026/) covers why a VPN connection should not be treated as proof of who is on the other end.

## What should manufacturers do now?

1. **Enforce MFA on every VPN account, with no exceptions.** Pull the list of accounts that can authenticate to the VPN and confirm each one has MFA. Osaki's problem was not the absence of MFA but the accounts the rollout missed.
2. **Find and disable stale accounts.** Service, test, vendor and former employee accounts are where MFA gaps hide. If an account has not logged in for 90 days, disable it.
3. **Lock out or throttle repeated failures.** Rate-limit and alert on password attempts at the VPN, and block sources that hit many accounts.
4. **Separate production from business IT.** Osaki did this after the attack. Doing it before means a breach of email and file servers does not stop the factory.
5. **Protect and test backups.** Osaki's intact backups made a ten-day production restart possible. Keep at least one copy offline or immutable and rehearse restores.
6. **Watch for exfiltration to cloud storage.** Block or alert on uploads to storage services that your business does not use.
7. **Prepare partner communications.** Have templates ready for customers and for anyone under NDA, and warn them about follow-up phishing in your name.

## What we still do not know

- **How the account was created** and whether its password had leaked earlier. Osaki says both are under investigation.
- **The VPN product.** Osaki has not named the vendor or said whether a software flaw played a part. Its stated cause is password guessing, not an exploit.
- **What was stolen.** The content and scope of the exfiltrated data were unknown on 25 November.
- **Who did it.** Only the Qilin listing, as reported by BreachNews, points to a group. Osaki has not confirmed it.
- **The cost.** Osaki's financial impact remained undetermined.
- **Whether the restart held.** No notice after 25 November was available when this article was written.

## The bottom line

Osaki Electric's ransomware attack did not need a zero-day. By the company's own account, one VPN account without MFA was enough to stop three production sites for ten days. If you cannot say today that every account on your VPN has MFA, that is the gap to close first.

## Sources

- [Osaki Electric: Notice Concerning Suspension of Production Due to Ransomware Cyberattack (Second Report), 20 November 2026 (PDF)](https://www.osaki.co.jp/en/ir/news/auto_20261120584426/pdfFile.pdf)
- [Osaki Electric: first report, 18 November 2026 (Japanese)](https://www.osaki.co.jp/ja/notice/20261118.html)
- [Osaki Electric: second report, 20 November 2026 (Japanese)](https://www.osaki.co.jp/ja/notice/20261120.html)
- [Osaki Electric: third report, 25 November 2026 (Japanese)](https://www.osaki.co.jp/ja/notice/20261125.html)
- [BreachNews: Osaki Electric halts smart meter production as Qilin claims responsibility](https://breachnews.com/ransomware/osaki-electric-ransomware-attack-smart-meter-production-qilin/)
- [SmartScope: Osaki Electric ransomware attack, third report summary](https://smartscope.blog/en/blog/osaki-electric-ransomware-cyberattack-halts-production-shipments-smart-2026/)
- [ZDNet Korea: Osaki Electric halts smart meter production due to ransomware](https://zdnet.co.kr/view?no=20261119103124)
- [Japan IR: Osaki Electric production suspension and outlook for resumption](https://japanir.jp/en/company/company-6644/ir/6644-20261125-01_wp_general_ir/)
- [INCIBE-CERT: Cyberattack disrupts Asahi beer production in Japan](https://www.incibe.es/en/incibe-cert/publications/cybersecurity-highlights/cyberattack-disrupts-asahi-beer-production-japan)
- [Bitdefender: Asahi cyber attack spirals into massive data breach](https://www.bitdefender.com/en-us/blog/hotforsecurity/asahi-cyber-attack-spirals-into-massive-data-breach-impacting-almost-2-million-people)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
