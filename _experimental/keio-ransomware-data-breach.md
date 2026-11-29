---
title: "Keio Ransomware Attack: 1.6M Passports, 10.63M at Risk"
short_title: "Keio Ransomware"
description: "The Keio ransomware attack may have exposed data on 10.63 million people across 47 group companies, including about 1.6 million passport copies of hotel guests."
date: 2026-11-29
order: 71
image: /assets/images/experimental/keio-ransomware-data-breach.png
image_alt: "Keio ransomware attack exposed data on 10.63 million customers and 1.6 million passport copies"
tags: [Keio ransomware attack, Keio data breach, Qilin ransomware, Japan, data breach, hotel security, incident response]
tldr:
  - "Keio Corporation, the Tokyo rail, retail and hotel group, detected a ransomware attack on 26 September 2026 and cut its network off the same day. Train services were not affected."
  - "On 24 November 2026 Keio said personal data on about 10.63 million customers and business partners across 47 group companies may have leaked, including about 1.6 million passport copies of overseas hotel guests."
  - "Only about 12,300 people have a confirmed leak so far: roughly 12,000 employees, retirees and dependants, 160 job applicants and 150 rental tenants. Keio reports no financial misuse yet."
  - "Keio has not named the attacker or said how it got in. The Qilin ransomware group listed Keio on its leak site on 15 October, which BreachNews says is unverified."
faq:
  - q: "What happened in the Keio ransomware attack?"
    a: "Keio Corporation detected ransomware on its group network on 26 September 2026, cut the network off and reported a possible data leak to Japan's Personal Information Protection Commission. On 24 November 2026 it published investigation results showing confirmed and possible leaks of personal data."
  - q: "How many people are affected by the Keio data breach?"
    a: "Keio confirmed leaks for about 12,300 people and says data on about 10.63 million customers and business partners, about 360,000 job applicants and about 77,000 employees, retirees and dependants may have leaked. Keio warns that one person can appear in several groups, so the numbers cannot simply be added."
  - q: "Were passports leaked in the Keio breach?"
    a: "Possibly. The exposed data may include about 1.6 million passport copies of overseas guests at Keio Presso Inn, Keio Plaza Hotel, Keio Plaza Hotel Sapporo and Takayama Green Hotel, plus 65 passport copies and 942 passport numbers from other group businesses."
  - q: "Who was behind the Keio ransomware attack?"
    a: "Keio has not named an attacker. The Qilin ransomware group added Keio Corporation to its leak site on 15 October 2026, according to BreachNews, which notes the posted material has not been independently verified."
  - q: "Were Keio train services affected by the ransomware?"
    a: "No. Keio's first notice on 26 September 2026 said railway operations were not affected. The lasting outage was the Keio Presso Inn booking system, which Keio expects to reopen in December 2026."
  - q: "Were credit card numbers exposed in the Keio breach?"
    a: "Possibly. Keio lists about 20,000 Keio department store credit card numbers, 382 numbers from Keio Plaza Hotel Executive Card applicants between March 2012 and January 2018, and 109 numbers from a Keio Transport storage service. Keio says no unauthorised card use has been confirmed."
  - q: "What should Keio customers do now?"
    a: "Keio asks customers to report unfamiliar card charges to their card issuer, to treat emails, SMS and calls claiming to be from Keio or its partners with suspicion, and not to open links or attachments in such messages. Affected people will be contacted individually."
  - q: "How does the Keio breach compare with the Asahi ransomware attack?"
    a: "Both are large Japanese ransomware cases claimed by Qilin. Asahi's 2025 attack exposed data on about 1.9 million people with no card data, while Keio's possible exposure is about 10.63 million customers and partners and includes passport copies, ID documents and card numbers."
---

A ransomware attack on a Tokyo commuter railway company may have exposed the passport copies of about 1.6 million foreign hotel guests. That is one line in a notice Keio Corporation published on 24 November 2026, two months after the attack.

The short answer: the Keio ransomware attack, detected on 26 September 2026, may have exposed personal data on about 10.63 million customers and business partners across 47 group companies, with confirmed leaks so far for about 12,300 people. Keio has not said who did it or how they got in, and it reports no financial misuse yet.

* TOC
{:toc}

## What is the Keio ransomware attack?

The Keio ransomware attack is an intrusion into the corporate network of Keio Corporation (Keio Dentetsu), a private railway group based in western Tokyo that also runs buses, department stores, supermarkets, real estate, travel agencies and hotels. Ransomware is malware that encrypts or locks an organisation's systems, and modern gangs usually steal data first so they can threaten to publish it.

Keio's own notice is short on technical detail. It confirms a ransomware attack, a network shutdown, a group-wide task force, outside experts, and a final report to Japan's Personal Information Protection Commission (PPC), the national privacy regulator. It does not name the malware, the attacker, the entry point or which systems were encrypted.

What makes the case stand out is not the intrusion itself but the data. A rail operator's customer base touches almost everyone in its area, and Keio's group stores passport copies, identity documents, card numbers and Japan's My Number identifiers across dozens of separate businesses.

## Timeline: how did the Keio breach unfold?

Keio has published at least four notices. Its first, on 26 September 2026, said ransomware had been found on group servers early that morning, police had been informed, and an outside firm was investigating. Railway operations were not affected.

| Date | Event | Source |
| --- | --- | --- |
| 26 Sep 2026 | Attack detected; network cut off; preliminary report to the PPC | Keio |
| 15 Oct 2026 | Qilin adds "Keio Corporation" to its leak site, with 27 images as proof | BreachNews |
| 16 Oct 2026 | Keio's second report: the attacker group claims to have published part of its data | BreachNews |
| 21 Oct 2026 | Keio's third report: outside experts say the claimed data has been published | BreachNews |
| 24 Nov 2026 | Investigation results published; final report filed with the PPC | Keio |
| Dec 2026 | Keio Presso Inn expects to reopen new bookings | Keio |

<figure>
  <img src="/assets/images/experimental/keio-ransomware-data-breach-timeline.svg" alt="Timeline of the Keio ransomware attack from detection in September to the November disclosure" width="1200" height="675" loading="lazy">
  <figcaption>Keio needed almost two months to size the exposure, and the hotel booking system is still down. Data: Keio Corporation, BreachNews, INTERNET Watch.</figcaption>
</figure>

The gap between detection and the final count is normal for a breach this wide. Investigators have to work out which file shares and databases the attacker could reach, then map each one to the people whose data it held.

## What data did the Keio attack expose?

Keio splits the data into two tiers: data it has confirmed leaked, and data that may have leaked. The difference matters, and much of the coverage has blurred it.

### Confirmed leaks

Keio says these leaks are confirmed:

- About 12,000 current and former employees and their dependants: names and personnel information.
- About 160 people who applied for jobs in the group: names, addresses, phone numbers and application documents.
- About 150 tenants of Keio-owned rental property: names and addresses.

### Possible leaks

The much larger possible exposure covers three groups. About 10.63 million customers and business partners may have had names, addresses, phone numbers and email addresses exposed, and for some people far more sensitive data. About 360,000 job applicants and about 77,000 employees, retirees and dependants are also in the possible tier.

<figure>
  <img src="/assets/images/experimental/keio-ransomware-data-breach-confirmed-vs-possible.svg" alt="Four figures comparing confirmed Keio leaks with the much larger possible exposure" width="1200" height="675" loading="lazy">
  <figcaption>The confirmed leak is about a thousandth of the possible exposure; most people are in the 'may have leaked' tier. Data: Keio Corporation.</figcaption>
</figure>

Keio warns that the same person can appear in several groups and that the listed data differs from person to person. One English-language report put the total at 11.08 million, apparently by adding the groups together; Keio's own notice says that sum is not valid.

### The sensitive records

The footnotes of Keio's notice are where the real risk sits. The possible exposure includes:

| Data type | Count | Where it came from |
| --- | --- | --- |
| Passport copies | About 1.6 million | Overseas guests at Keio Presso Inn, Keio Plaza Hotel, Keio Plaza Hotel Sapporo and Takayama Green Hotel |
| Passport copies | 65 | Domestic customers of travel agency Keio Kanko |
| Passport numbers only | 171 and 771 | Keio Prelia Hotel Kyoto overseas guests; Keio Kanko customers |
| Identity documents | About 46,000 | Property sale and rental contracts at Keio Real Estate and Rebita |
| Credit card numbers | About 20,000 | Keio department store credit card |
| Credit card numbers | 382 | Keio Plaza Hotel Executive Card applicants, March 2012 to January 2018 |
| Credit card numbers | 109 | Keio Closet Seiseki-Sakuragaoka storage customers |
| My Number documents | 6 + 2 + 116 | Customer cards, employee cards, and Rebita staff residence certificates showing My Number |

My Number is Japan's 12-digit personal identification number, used for tax, social security and disaster response, and its handling is tightly regulated.

<figure>
  <img src="/assets/images/experimental/keio-ransomware-data-breach-sensitive-records.svg" alt="Bar chart of passport copies, ID documents, card numbers and My Number documents in the Keio breach" width="1200" height="675" loading="lazy">
  <figcaption>Hotel passport copies dwarf every other sensitive category in Keio's possible exposure. Data: Keio Corporation notice, 24 November 2026.</figcaption>
</figure>

Two details stand out. The 382 card numbers date from applications made between 2012 and 2018, which suggests old records were still reachable eight or more years later. And BreachNews notes that the notice does not say whether card expiry dates or security codes were involved.

## Who is behind the Keio ransomware attack?

Keio has not named an attacker in any of its notices. The only attribution comes from the criminals themselves: according to BreachNews, the Qilin ransomware group added "Keio Corporation" to its data leak site on 15 October 2026 with 27 images as proof, and by 26 November the listing showed as published. BreachNews says the material has not been independently verified.

Qilin is a ransomware-as-a-service operation, meaning a core team supplies the malware and leak site while affiliates carry out the intrusions for a share of the ransom. Cisco Talos counted 134 ransomware incidents in Japan in 2025, and Qilin accounted for 22 of them, or 16.4 percent, the largest share and about four times the next group.

A leak-site claim is not proof. Gangs sometimes exaggerate or recycle data. In this case, though, Keio's own October reports said the attacker group claimed to have published its data and that outside experts confirmed publication, which fits the Qilin listing.

## How did the attackers get in?

Nobody has said. Keio's first notice said the attack route was under investigation, and the November notice is silent on it. Readers should treat any specific claim about Keio's entry point as speculation.

What is public is how Qilin affiliates have broken in elsewhere. In an October 2025 analysis of several Qilin cases, Talos could not confirm one single entry route, but assessed with moderate confidence that leaked administrator credentials were used for VPN access. In one case a credential leak was followed about two weeks later by a burst of NTLM logins against a VPN that had no multi-factor authentication.

<figure>
  <img src="/assets/images/experimental/keio-ransomware-data-breach-qilin-playbook.svg" alt="Six-stage flow of a typical Qilin ransomware intrusion from stolen VPN logins to encryption" width="1200" height="675" loading="lazy">
  <figcaption>This is the pattern Talos saw across Qilin cases, not a reconstruction of the Keio intrusion. Data: Cisco Talos.</figcaption>
</figure>

### The typical Qilin chain, as Talos describes it

After entry, Talos saw affiliates run standard discovery commands, collect credentials with Mimikatz and password-recovery utilities, and enable WDigest so passwords are kept in memory. They moved laterally over RDP and PsExec and installed several remote management tools, including AnyDesk, ScreenConnect and Quick Assist.

Before encryption they tried to uninstall or kill endpoint security, sometimes with a kernel driver. Data was packed with WinRAR and sent out with the Cyberduck file transfer client to cloud storage. Talos found ransomware ran about six days after initial compromise on average, which is the window defenders have.

## Who is affected and how do you check exposure?

### Customers and partners

Keio says it will contact everyone with a confirmed or possible leak individually once facts are confirmed, and has opened a group inquiry desk. Anyone who stayed at the listed hotels as an overseas guest, holds a Keio department store card, signed a property contract with Keio Real Estate or Rebita, or used Keio Kanko should assume they may be in the data until told otherwise.

### Organisations

The 47 companies in scope span transport, real estate, hotels, building services and retail. Businesses that share data or network links with Keio group companies should review those connections, rotate shared credentials, and watch for invoice fraud or phishing that uses details only a real partner would know.

## How do you detect a Qilin-style intrusion?

Talos's April 2026 overview of Japanese cases argues that early detection comes from correlating weak signals rather than single alerts. Its examples include an account suddenly doing things outside its normal role, activity at odd hours, and repeated account creation commands in a short window. Talos published 12 Sigma rules for this, which are detection rules written in a vendor-neutral format.

### Log sources to watch

- VPN and remote access logs: logins from new locations, many failed NTLM attempts, and logins to accounts without MFA.
- Windows security and Sysmon logs: process creation for `nltest`, `net user /domain`, `whoami /priv`, PsExec and new services.
- Registry changes: `UseLogonCredential` set to 1 under WDigest, `fDenyTSConnections` set to 0, new Run keys.
- EDR health: agents stopped, uninstalled or going silent on several hosts at once.
- Network egress: large uploads by Cyberduck, WinRAR archives created on servers, and new RMM tools talking out.
- Backup and storage: shadow copy deletion and event log clearing.

### ATT&CK techniques Talos lists for Qilin

| Tactic | Technique |
| --- | --- |
| Initial access | T1078 Valid Accounts, T1133 External Remote Services |
| Credential access | T1003 OS Credential Dumping |
| Lateral movement | T1021.001 RDP, T1021.002 SMB/Admin Shares, T1219 Remote Access Software |
| Defense evasion | T1562.001 Impair Defenses, T1070.001 Clear Windows Event Logs |
| Persistence | T1053 Scheduled Task, T1547.001 Registry Run Keys |
| Exfiltration | T1048 Exfiltration Over Alternative Protocol, T1537 Transfer to Cloud Account |
| Impact | T1490 Inhibit System Recovery, T1486 Data Encrypted for Impact |

The full indicator lists and Sigma rules are in the Talos posts linked below. For a closer look at the driver-based EDR killers ransomware crews now use, see our article on the [GodDamn EDR killer and its 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/).

## What should defenders do now?

1. **Put phishing-resistant MFA on every VPN and remote access path.** Talos's most consistent Qilin entry signal is valid credentials on an external service without MFA.
2. **Check for leaked credentials.** Monitor breach data and infostealer logs for your domains, and reset any exposed account before it is used.
3. **Inventory remote management tools.** Block RMM software that is not approved, and alert on new installs. Our piece on the [SCKit worm that spread through ScreenConnect](/experimental/sckit-worm-screenconnect-msp-attack/) shows how fast a trusted remote tool can be turned.
4. **Protect the endpoint agents.** Turn on tamper protection, block known vulnerable drivers, and alert when several agents go offline together.
5. **Delete what you do not need.** Keio's exposure included card numbers from applications made up to 14 years earlier. Set and enforce retention periods for passport copies, ID documents and card data.
6. **Segment by business unit.** One network reaching data from 47 companies turns one intrusion into a group-wide breach.
7. **Keep offline, tested backups** and rehearse isolating the network, which is the step that kept Keio's trains running.

## How does Keio compare with other ransomware cases?

The closest comparison is Asahi Group Holdings, the Japanese brewer hit in autumn 2025 in an attack Qilin also claimed.

| | Keio (2026) | Asahi (2025) |
| --- | --- | --- |
| Detected or disclosed | 26 Sep 2026 | 29 Sep 2025 |
| Claimed by | Qilin (leak site, unverified) | Qilin, about 27 GB claimed |
| Entry point | Not disclosed | Network equipment at a group site, per Asahi |
| People possibly affected | About 10.63M customers and partners, plus applicants and staff | About 1.9M in total |
| Card data | Yes, about 20,500 numbers possible | None, per Asahi |
| Passports and IDs | About 1.6M passport copies, 46,000 ID documents | Not reported |
| Operational impact | Hotel bookings halted; trains unaffected | Ordering, shipping and call centres down |

Data: Keio Corporation, The Register.

The contrast is instructive. Asahi's attack hit operations hard but exposed mostly contact details. Keio's operations held up but its data exposure is far more sensitive, because a group that runs hotels, travel agencies and property sales collects identity documents by design.

For a recent case where fast isolation limited the damage, see our breakdown of the [Booba ransomware attack on a water plant](/experimental/booba-ransomware-water-plant/).

## Open questions

- **Entry point.** Keio has not disclosed how the attacker got in, and no source reviewed for this article knows.
- **Attribution.** Keio has not confirmed Qilin. The link rests on the leak-site listing and Keio's own reports of a group publishing its data.
- **Ransom.** No source says whether a ransom was demanded or paid.
- **Card details.** It is not stated whether expiry dates or security codes were stored with the card numbers.
- **Why old data was reachable.** The notice does not explain why card numbers from 2012 to 2018 applications and 1.6 million passport copies sat where the attacker could reach them.
- **The final number.** 10.63 million is a possible-exposure figure. It may shrink as Keio confirms which files were actually taken.

## The bottom line

The Keio ransomware attack did not stop a single train, yet it may have exposed data on 10.63 million people, including about 1.6 million passport copies. The lesson for defenders is that containment protects operations, but only data minimisation and segmentation limit what a successful intrusion can take.

## Sources

- [Keio Corporation: Notice and apology regarding personal data leak from ransomware attack (24 Nov 2026, Japanese PDF)](https://www.keio.co.jp/news/update/news_release/news_release2026/pdf/nr20261124_newsrelease.pdf)
- [Keio Corporation: Notice of system failure caused by ransomware attack (26 Sep 2026, Japanese)](https://www.keio.co.jp/news/update/announce/nr260926v13404/)
- [INTERNET Watch: Keio publishes ransomware investigation results (Japanese)](https://internet.watch.impress.co.jp/docs/news/2159048.html)
- [@IT: Keio Group publishes ransomware investigation results (Japanese)](https://atmarkit.itmedia.co.jp/ait/articles/2611/26/news035.html)
- [BreachNews: Keio ransomware attack may have exposed data on 10.6 million customers](https://breachnews.com/ransomware/keio-ransomware-attack-10-million-customers-qilin/)
- [GSM Global News: Keio Group publishes ransomware probe findings](https://gsmglobalnews.com/article/d20261124-keioleak1.html)
- [World Today News: Keio Corp. says data of 11.08 million people may have leaked](https://www.world-today-news.com/keio-corp-says-data-of-11-08-million-people-may-have-leaked-in-september-ransomware-attack/)
- [Cisco Talos: Ransomware threats in Japan in 2025 and early detection insights from Qilin cases](https://blog.talosintelligence.com/an-overview-of-ransomware-threats-in-japan-in-2025-and-early-detection-insights-from-qilin-cases)
- [Cisco Talos: Uncovering Qilin attack methods exposed through multiple cases](https://blog.talosintelligence.com/uncovering-qilin-attack-methods-exposed-through-multiple-cases/)
- [The Register: Asahi admits ransomware gang may have spilled almost 2M people's data](https://www.theregister.com/2025/11/27/asahi_ransomware_numbers/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
