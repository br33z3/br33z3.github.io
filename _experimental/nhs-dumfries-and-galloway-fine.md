---
title: "NHS Dumfries and Galloway Fine: 5-Character Passwords"
short_title: "NHS D&G Fine"
description: "The NHS Dumfries and Galloway fine is £102,900 for a 2024 hack that took 4.7TB on 474,741 people. Five-character passwords and no MFA were to blame."
date: 2026-12-17
order: 466
image: /assets/images/experimental/nhs-dumfries-and-galloway-fine.png
image_alt: "NHS Dumfries and Galloway fine of 102,900 pounds after the 2024 INC Ransom cyber attack"
tags: [NHS Dumfries and Galloway fine, NHS Dumfries and Galloway cyber attack, INC Ransom, ICO fine, UK GDPR, healthcare ransomware, MFA]
tldr:
  - "On 16 December 2026 the UK data protection regulator announced a £102,900 fine against NHS Dumfries and Galloway over the 2024 cyber attack that took about 4.7TB of data on at least 474,741 people."
  - "The attacker logged in over VPN with a valid password on an account that should never have had remote access. Passwords could be five characters long and there was no MFA on remote or admin access."
  - "Auditors flagged the weaknesses in September and December 2023, before the February 2024 intrusion. The National Crime Agency, not the board's own monitoring, raised the alarm."
  - "The fine started at £490,000 and was cut three times: for good conduct after the attack, under the regulator's public sector approach, and for an early settlement."
faq:
  - q: "Why was NHS Dumfries and Galloway fined?"
    a: "The regulator found the board broke UK GDPR Articles 5(1)(f) and 32(1)(b) by failing to keep data secure. It allowed five-character passwords, had no MFA on remote or privileged access, gave too many accounts admin rights and lacked monitoring that could spot mass data theft."
  - q: "How much was the NHS Dumfries and Galloway fine?"
    a: "£102,900, announced on 16 December 2026. The penalty notice is dated 11 December 2026, and the board has paid it in full and agreed not to appeal."
  - q: "Who hacked NHS Dumfries and Galloway?"
    a: "The INC Ransom group claimed the attack, contacting staff by email, according to The Record. The regulator found no evidence that the same hackers carried out the second intrusion in March 2024."
  - q: "How many people were affected by the NHS Dumfries and Galloway data breach?"
    a: "At least 474,741 people, according to the regulator's findings as reported. The Record notes that is more than triple the region's population, because the data covered patients recorded since about 2004, staff and records held for National Records of Scotland."
  - q: "What data was stolen in the NHS Dumfries and Galloway cyber attack?"
    a: "Names, addresses, dates of birth, contact details, National Insurance information, copies of ID documents and medical information including mental health, sexual health and genetic testing records, plus National Records of Scotland data on births, deaths and marriages."
  - q: "Why was the fine reduced from £490,000?"
    a: "The starting figure was cut by 30% for the board's conduct after the attack, then halved under the regulator's public sector approach to protect service funding, then cut by 40% for settling early, giving £102,900."
  - q: "Was the NHS Dumfries and Galloway data published on the dark web?"
    a: "Yes. The board refused the ransom demand and confirmed in May 2024 that a large volume of data had been published. The Record reports 7.1 million of more than 8.7 million stolen files were released."
  - q: "Does the ICO usually fine NHS bodies?"
    a: "Rarely. Under its public sector approach the regulator normally uses reprimands for public bodies and keeps fines for the most serious cases, which is why legal press described this fine as a rare step."
---

A health board that serves about 150,000 people let staff use passwords as short as five characters, had no second login factor on its VPN, and was warned twice by its own auditors. In February 2024 an attacker walked in with a valid password and left with 4.7TB of data on at least 474,741 people.

In short: the NHS Dumfries and Galloway fine is a £102,900 penalty announced on 16 December 2026 by the UK data protection regulator, the Information Commission (formerly the Information Commissioner's Office, ICO), for security failings behind the 2024 cyber attack claimed by the INC Ransom group. The fine was first reported on 16 December 2026 by The Record and Local Government Lawyer; the attack itself was disclosed in March 2024. This article covers the new findings in the penalty notice, not the 2024 news.

* TOC
{:toc}

## What is the NHS Dumfries and Galloway fine?

It is a monetary penalty of £102,900 issued to NHS Dumfries and Galloway, the health board for south-west Scotland. The regulator found that the board broke UK GDPR Article 5(1)(f) and Article 32(1)(b), the rules that require personal data to be protected with appropriate technical and organisational security.

The penalty notice is dated 11 December 2026 and was published on 16 December, according to TechBag's reading of the notice. The board settled on 7 December, made admissions, agreed not to appeal and has paid in full.

The regulator's interim head of investigations, David Doodson, put the lesson plainly: "This attack shows why basic cyber security measures cannot be treated as optional." Local Government Lawyer reported that he called the case a lesson for other public bodies.

<figure>
  <img src="/assets/images/experimental/nhs-dumfries-and-galloway-fine-key-numbers.svg" alt="Two headline figures: 474,741 people affected and 4.7TB of data copied out" width="1200" height="675" loading="lazy">
  <figcaption>The data taken covered more than three times the region's population. Data: The Record, Local Government Lawyer.</figcaption>
</figure>

### Why a fine is unusual here

Since 2022 the regulator has followed a public sector approach: public bodies usually get a reprimand, a formal written finding with no money attached, and fines are kept for the most serious cases. Local Government Lawyer called this fine a rare step. The Record reports the watchdog only fines public bodies in the most serious cases, so the decision itself signals how the regulator rated these failings.

## Background: the 2024 NHS Dumfries and Galloway cyber attack

The board disclosed the attack in March 2024. INC Ransom, a ransomware and data extortion group, claimed responsibility by emailing staff, according to The Record. Data extortion means the attacker steals files and threatens to publish them unless paid, whether or not systems are also encrypted.

The board refused to pay. It confirmed in May 2024 that a large volume of data had been published on the dark web. The Record reports that INC Ransom released 7.1 million of the more than 8.7 million files it stole, including children's mental health records. TechBag and TechTimes put the published amount at about 3TB; files and terabytes are different measures, so these figures do not conflict directly.

### What data was taken

Per the regulator's findings as reported by Local Government Lawyer and TechTimes, the stolen data included:

- names, addresses, dates of birth and contact details
- National Insurance information and copies of identity documents
- medical records covering mental health, sexual health, genetic testing and clinical letters
- National Records of Scotland data on births, deaths, marriages, civil partnerships, divorces and stillbirths

The Record adds the breakdown: a backup with up to 459,254 patients recorded since 2004 or 2005, including 78,913 who had died; about 12,487 current and former staff and applicants; and about 3,000 employees of 24 outside organisations that used the board's occupational health service.

## How did the attackers get in?

They logged in. The attacker opened a VPN session with the real password of an account that should not have had remote access at all, according to the regulator's findings as reported by all four sources we read. A VPN (virtual private network) is the encrypted tunnel staff use to reach internal systems from outside.

TechBag's reading of the penalty notice explains why that account had VPN rights: permissions were inherited through nested groups. A nested group is a group placed inside another group, so its members silently gain every right of the parent. Nobody had to grant the account remote access on purpose; it arrived through the group structure.

<figure>
  <img src="/assets/images/experimental/nhs-dumfries-and-galloway-fine-attack-chain.svg" alt="Six-step attack chain from a VPN login to domain admin, AnyDesk, 7-Zip, MEGASync upload and leak" width="1200" height="675" loading="lazy">
  <figcaption>Every step used ordinary admin tools, which is why weak monitoring mattered so much. Data: The Record, TechBag, TechTimes.</figcaption>
</figure>

### From one login to 4.7TB

Once inside, the attacker reached domain admin accounts. Domain admin is the highest level of control in a Windows Active Directory network, and TechBag reports that several accounts held it. With that access the intruder:

1. browsed drives and file shares using AnyDesk, a legitimate remote desktop tool
2. packed files into archives with 7-Zip
3. uploaded about 4.7TB to a cloud storage account under its control using MEGASync, the desktop client for the MEGA service

The Record reports more than seven days of activity went undetected. The board learned of the compromise when the National Crime Agency (NCA) told it on 19 February 2024, which The Record describes as two days after the initial breach.

### The second intrusion on 14 March 2024

A second incident was detected on 14 March 2024. The Record says it involved copying the Active Directory database, the file that holds every account and password hash in the domain. Other sources describe it as malicious activity and attempts to obtain credentials. The regulator found no evidence the same hackers did both, though The Record reports that stolen credentials likely enabled the second.

The detail that stands out: monitoring software bought through a national contract in February 2024 was due to be installed days after the first intrusion. Once installed, it caught the second attack.

<figure>
  <img src="/assets/images/experimental/nhs-dumfries-and-galloway-fine-ico-timeline.svg" alt="Timeline from the September 2023 security warning to the December 2026 NHS Dumfries and Galloway fine" width="1200" height="675" loading="lazy">
  <figcaption>The weaknesses were on record five months before the attacker used them. Data: The Record, TechBag, Local Government Lawyer.</figcaption>
</figure>

## What security failings did the regulator find?

Four failings run through every account of the penalty notice, and the board has since fixed each one, per TechBag.

| Control | Before the attack | After, per the board |
|---|---|---|
| Minimum password length | 5 characters | 14 characters |
| Weak or common passwords | Not blocked | Blocked |
| Lockout after 5 failed tries | 1 minute | 30 minutes |
| MFA | None for VPN or admin accounts | All users since 4 April 2024 |
| VPN access | Inherited via nested groups | Limited to accounts that need it |
| Monitoring | Few or no automatic alerts | All servers covered by April 2026 |

MFA (multi-factor authentication) means a second proof of identity, such as an app prompt, on top of the password. Without it, a single stolen or guessed password is enough to open the VPN.

The one-minute lockout matters more than it looks. Five guesses a minute is more than 7,000 guesses a day per account, and with five-character passwords and no block on common choices, guessing is a realistic route in. The sources do not say how the attacker obtained the password, so treat that as one possibility, not the finding.

### Warned twice before the attack

The Record reports two warnings from auditors in the months before the intrusion. TechBag names them: a security assessment in September 2023 and an audit in December 2023, both pointing at the same failings. The Record also reports the violations ran for nearly six years, from the day GDPR took effect in 2018.

## How the fine was calculated

The Record and TechBag both report a £490,000 starting point. TechBag, working from paragraphs 8.14 to 9.1 of the penalty notice, shows the arithmetic: the legal maximum of £17.5 million, a seriousness rating of 70%, and 4% for size. Because health boards have no turnover, the regulator used the board's £23.5 million administrative spending to judge size.

<figure>
  <img src="/assets/images/experimental/nhs-dumfries-and-galloway-fine-calculation.svg" alt="Bar chart of the fine falling from 490,000 to 343,000, 171,500 and finally 102,900 pounds" width="1200" height="675" loading="lazy">
  <figcaption>Three reductions took about 79% off the starting figure. Data: The Record; TechBag's reading of the penalty notice.</figcaption>
</figure>

| Step | Reduction | Running total |
|---|---|---|
| Starting figure | none | £490,000 |
| Conduct after the attack (NCA cooperation, helpline, leaflets) | 30% | £343,000 |
| Public sector approach, to protect service funding | 50% | £171,500 |
| Early settlement | 40% | £102,900 |

TechBag calculates that without the public sector halving the fine would have been £205,800, and that the final figure works out at about 22p per affected person. Those are TechBag's own sums from the notice, not the regulator's statements.

The money also moves inside the public purse. The Record notes the board relies on £58.5 million of Scottish government support over three years, repayable once it balances its budget.

## Who is affected and how to check your exposure

Anyone treated by NHS Dumfries and Galloway since about 2004, current and former staff and job applicants, people who used its occupational health service through one of 24 outside employers, and people whose civil records sat in the National Records of Scotland data held by the board.

If you are in any of those groups:

1. Assume your details may be in the published files; the leak happened in 2024 and the data stays online.
2. Watch for phishing that quotes real medical or personal details. Leaked health records make scams far more convincing.
3. Treat calls or texts claiming to be the board, the NHS or police with care, and call back on numbers from official sites.
4. Check your credit file and set up fraud alerts if ID documents may have been exposed.

## How do you detect an attack like this?

The regulator did not publish MITRE ATT&CK technique IDs. The mapping below is ours, built only from the behaviours the sources describe, to help defenders write detections.

| Behaviour in the sources | ATT&CK technique (our mapping) | Where to look |
|---|---|---|
| VPN login with valid password | T1133 External Remote Services, T1078 Valid Accounts | VPN logs: accounts with no business need for remote access, first-time VPN users, odd hours |
| Domain admin accounts used | T1078.002 Domain Accounts | Windows event 4672 and 4624 for privileged logons from VPN address ranges |
| AnyDesk on servers | T1219 Remote Access Software | EDR process and install telemetry, new services |
| 7-Zip archiving of shares | T1560.001 Archive via Utility | Command lines creating large or split archives; sudden disk growth |
| Upload with MEGASync | T1567.002 Exfiltration to Cloud Storage | Proxy and DNS logs for MEGA domains; outbound volume by host |
| Copying the AD database | T1003.003 NTDS | Shadow copy creation and ntdsutil use on domain controllers |

### The cheapest signal of all

Outbound data volume. Moving 4.7TB over days is loud. A simple alert on any internal host sending far more than its normal daily upload to a consumer cloud service would likely have fired here. The board's own fix, monitoring on every server, points the same way.

## What defenders should do now

In order of impact for a typical hospital or public body network:

1. **Turn on MFA for every remote access path and every admin account.** This alone would have stopped a password-only VPN login.
2. **Audit who can use the VPN, including through nested groups.** Export effective membership, not direct membership, and remove anyone without a need.
3. **Raise password rules.** Use a long minimum (the board now uses 14), block known weak passwords, and lengthen lockouts.
4. **Cut domain admin rights to the minimum.** Separate daily accounts from admin accounts and alert on every domain admin logon.
5. **Alert on bulk egress to cloud storage** and on remote access tools such as AnyDesk appearing on servers.
6. **Close audit findings on a deadline.** Both 2023 warnings named the weaknesses the attacker used; track each finding to a date and owner.

## How it compares with other cases

The same regulator has dealt with ransomware at UK organisations before. The Record notes that a 2021 ransomware attack on a supplier to the Labour Party left party data inaccessible and ended in a reprimand, not a fine. NHS Dumfries and Galloway got a fine, despite the public sector approach.

| | Labour Party supplier, 2021 | NHS Dumfries and Galloway, 2024 |
|---|---|---|
| Attack type | Ransomware at a third-party supplier | Data theft and extortion by INC Ransom |
| Entry | Not detailed in the sources we read | VPN login with a valid password |
| Outcome | Reprimand | £102,900 fine |
| Data | Party data made inaccessible | 474,741 people, health and civil records |

INC ransomware intrusions elsewhere have taken other routes in, such as the file transfer exploit described in [our breakdown of an INC ransomware attack that went from CrushFTP to encryption in 94 hours](/experimental/inc-ransomware-crushftp-attack-94-hours/). Healthcare remains a favoured target for extortion crews; [Unit 42's profile of the Booba Project ransomware](/experimental/booba-project-ransomware-healthcare-unit-42/) found about 30% of that group's victims were in healthcare. The common thread is not a clever exploit but missing basics.

## Open questions

- **How was the password obtained?** None of the sources we read say whether it was guessed, phished or bought.
- **Exactly when did the intrusion start?** No source gives the entry date; the NCA alert on 19 February and The Record's two-day figure point to about 17 February 2024, but that is an inference.
- **Was the second intrusion the same actor?** The regulator found no evidence either way.
- **How much was published?** Reports give 7.1 million files or about 3TB, in different units.
- **Is the regulator's own text consistent with the press?** We could not open the regulator's announcement or the penalty notice directly in this run, so the figures here rely on The Record, TechBag, TechTimes and Local Government Lawyer, which agree on the core facts.

## The bottom line

The NHS Dumfries and Galloway fine is not about a sophisticated attack. A valid password opened a VPN that had no MFA, on an account that should not have had remote access, in a network where auditors had already flagged the gaps. If your remote access still works with a password alone, this case is your warning.

## Sources

- [The Record: Scottish health board warned twice before hackers stole two decades of patient data](https://therecord.media/nhs-cyberattack-scotland-ransomware)
- [Local Government Lawyer: ICO takes rare step of fining public body](https://www.localgovernmentlawyer.co.uk/information-law/398-information-law-news/102587-ico-takes-rare-step-of-fining-public-body-with-scottish-nhs-health-board-handed-100k-penalty-following-cyber-attack)
- [TechBag: NHS board's fine fell from £490,000 to £102,900](https://www.thetechbag.com/blog/nhs-dumfries-galloway-fine-490000-to-102900)
- [TechTimes: An NHS health board allowed five-character passwords](https://www.techtimes.co.uk/nhs-dumfries-galloway-fined-cyberattack-data-breach-1811193)
- [The Record: UK's governing Labour Party hit by cyber incident](https://therecord.media/uk-labour-party-cyberattack)
- [Information Commission announcement (not reachable in this run)](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/102-900-fine-issued-to-nhs-dumfries-and-galloway-following-major-cyber-attack/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
