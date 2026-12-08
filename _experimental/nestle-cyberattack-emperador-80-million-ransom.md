---
title: "Nestle Cyberattack: Emperador's $80 Million Ransom Claim"
short_title: "Nestle Cyberattack"
description: "Nestle cyberattack explained: the Emperador group demands $80 million in crypto and claims 51 GB of internal data. Nestle is investigating. What is known."
date: 2026-12-08
order: 335
image: /assets/images/experimental/nestle-cyberattack-emperador-80-million-ransom.png
image_alt: "Nestle cyberattack summary card about the Emperador group's 80 million dollar ransom demand"
tags: [Nestle cyberattack, Emperador ransomware, data extortion, Holcim, Microsoft Entra ID, incident response, ransomware]
tldr:
  - "On Sunday 6 December 2026 a group called Emperador listed Nestle on its leak site, demanded 80 million dollars in Bitcoin or Monero and started a 20-day countdown to about 26 December."
  - "Nestle says it is investigating a possible cybersecurity incident with outside specialists and has found no impact on operations. It has not confirmed that data was stolen."
  - "Emperador claims 51 GB across 360,000 files, but its own listing shows 17 GB, and its figure of 987,909 employee records is more than three times Nestle's 271,000 staff."
  - "The same group hit Holcim in early November. Samples analysed by cyberattaque.org point to a Microsoft Entra ID directory export and payment logs, not to encrypted systems."
faq:
  - q: "Was Nestle hacked?"
    a: "Not confirmed. Nestle told Bloomberg and AFP on 7 December 2026 that it is investigating a possible cybersecurity incident with outside specialists and has found no impact on its operations. It has not confirmed or denied that data was stolen."
  - q: "Who is behind the Nestle cyberattack?"
    a: "A data-theft extortion group called Emperador claimed it on its leak site on 6 December 2026. Swiss trade outlet Inside IT reports the group has been active since August 2026 and has carried out about 80 attacks, including one on Holcim."
  - q: "How much ransom is demanded from Nestle?"
    a: "Emperador demands 80 million US dollars, payable in Bitcoin or Monero, with a 20-day countdown that ends around 26 December 2026. Nestle has not said whether it will pay."
  - q: "What data does Emperador claim to have stolen from Nestle?"
    a: "The group claims 51 GB in 360,000 files, including an Entra ID directory, 987,909 so-called employee records, 138,421 ID photos, 24.4 million payment log messages, SAP data and NestPay secrets. None of this is independently verified."
  - q: "Is the Nestle cyberattack ransomware?"
    a: "There is no evidence of encryption. The group calls itself a ransomware group, but what is visible is data theft plus a threat to publish, and Nestle reports no operational disruption."
  - q: "Were Nestle customer card details stolen?"
    a: "Sample payment logs reviewed by cyberattaque.org referenced NestPay and Adyen and held partial card data, but no full card numbers or usable security codes were found in the sample."
  - q: "Is the Nestle hack connected to Holcim?"
    a: "Yes, by the attacker. Emperador also claimed Holcim, which confirmed in early November 2026 a limited, unauthorised access to data and its theft. Both are large Swiss companies."
  - q: "What should Nestle employees and partners do?"
    a: "Expect targeted phishing that quotes real names, job titles and phone numbers, verify any payment or password request through a known channel, and watch for messages that reference the leak."
---

Eighty million dollars in Bitcoin or Monero, a 20-day countdown, and a claim of 360,000 internal files: that is what a little-known group put next to the Nestle name on its leak site on Sunday 6 December 2026.

In short: the Nestle cyberattack is an alleged data theft and extortion attempt by a group called Emperador, which says it stole 51 GB of Nestle data and demands 80 million dollars by about 26 December. Nestle confirmed on 7 December that it is investigating a possible cybersecurity incident and has found no impact on operations. The claim was first reported on 7 December 2026 by the French site cyberattaque.org, and Bloomberg followed the same day with Nestle's statement.

This article covers what Nestle confirmed, what Emperador claims, what the leaked samples actually show, who the group is, how this compares with its Holcim attack, and what defenders should do now.

* TOC
{:toc}

## What happened in the Nestle cyberattack?

On Sunday 6 December 2026, Emperador added Nestle to its leak site. A leak site is a website, usually on the Tor network, where extortion groups list victims and publish stolen files when they do not pay. The Nestle entry carried a 20-day countdown and a demand for 80 million dollars, according to cyberattaque.org and Cyber Security News.

Cyberattaque.org published the first analysis at 00:35 on 7 December. Bloomberg then reported that Nestle was investigating a possible attack, and the story spread through Investing.com, Yahoo Finance, Decrypt, AFP and Swiss outlet blue News within hours.

### What did Nestle confirm?

Nestle confirmed an investigation, not a breach. A spokesperson told Bloomberg the company is operating normally, has identified no impact on operations, and is investigating a possible cybersecurity incident with outside cybersecurity specialists. The company added that it was "not in a position to comment at this time", as quoted by Investing.com.

When Swiss news agency AWP asked on Monday evening, Nestle neither confirmed nor denied the extortion, blue News reports. It has not said whether data was taken, whether it received a ransom demand directly, or whether it will pay.

## Nestle cyberattack timeline

The Nestle claim is the latest step in a short, fast campaign by the same group against large Swiss companies.

<figure>
  <img src="/assets/images/experimental/nestle-cyberattack-emperador-80-million-ransom-timeline.svg" alt="Timeline of Emperador activity from its August start through Holcim to the Nestle deadline" width="1200" height="675" loading="lazy">
  <figcaption>Emperador went from first activity to a claim against Nestle in about four months. Data: HookPhish, Inside IT via blue News, cyberattaque.org, Bloomberg.</figcaption>
</figure>

| Date (2026) | Event | Source |
|---|---|---|
| August | Emperador becomes active | Inside IT, via blue News |
| 8 October | Timestamp inside the leaked Nestle payment logs | cyberattaque.org |
| 31 October | Holcim appears on Emperador's leak site | HookPhish feed |
| 3-4 November | Holcim confirms limited unauthorised access and data theft | Inside IT, swisscybersecurity.net |
| 6 December | Nestle listed with 80 million dollar demand and 20-day timer | cyberattaque.org, Cyber Security News |
| 7 December | Nestle confirms it is investigating | Bloomberg, AFP |
| About 26 December | Threatened publication date | cyberattaque.org |

The 8 October date needs care. It is a timestamp inside the sample log files, which shows when the entries were written, not when anyone copied them.

## What does Emperador claim it stole from Nestle?

Emperador claims 51 GB spread over 360,000 files. According to the leak site description, as reported by cyberattaque.org and Cyber Security News, the set includes:

- a Microsoft Entra ID (formerly Azure AD) directory export, the cloud identity system that holds user accounts for Microsoft 365 and other apps;
- 987,909 records the group calls employee files;
- 138,421 ID-style photos;
- 24.4 million payment-related log messages;
- financial data labelled OSCAR, 354,000 social benefit records and customer personal data;
- SAP job data and secrets linked to NestPay, a Nestle payment system.

<figure>
  <img src="/assets/images/experimental/nestle-cyberattack-emperador-80-million-ransom-claimed-data.svg" alt="Four headline figures Emperador claims about its Nestle data theft and ransom demand" width="1200" height="675" loading="lazy">
  <figcaption>Every figure here is the attacker's claim; Nestle has confirmed none of them. Data: cyberattaque.org.</figcaption>
</figure>

### Why the numbers do not add up

The claims contradict themselves in two places. The leak site's own listing shows 17 GB while the description says 51 GB, and the group has not explained the gap. And 987,909 employee records is more than three times the 271,000 people Nestle reported employing in its 2025 annual reporting, as Cyber Security News points out.

A large directory can explain part of that. Entra ID tenants often hold contractors, partner guests, service accounts, test accounts and people who left years ago. So the record count says little about how many people could be affected.

## What do the leaked Nestle samples show?

Cyberattaque.org analysed four sample files Emperador published as proof. This is the most useful evidence so far, and it is narrower than the headline claim.

### The directory export

The samples held 500 distinct Microsoft accounts across two directory exports. Of those, 305, or 61 percent, carried the #EXT# marker that Entra ID adds to external guest accounts. Guest addresses belonged to companies including SAP, DHL, UPS, Compass Group and Sumitomo Pharma.

In the most detailed export of 200 accounts, 177 were enabled and 23 disabled, and 49 showed synchronisation with an on-premises directory. Some entries included names, job titles, email addresses and phone numbers.

<figure>
  <img src="/assets/images/experimental/nestle-cyberattack-emperador-80-million-ransom-sample-accounts.svg" alt="Bar chart of guest versus other accounts and enabled versus disabled accounts in the samples" width="1200" height="675" loading="lazy">
  <figcaption>Most accounts in the sample are outside partners, which is why a guest in the directory does not mean that partner was breached. Data: cyberattaque.org.</figcaption>
</figure>

### The payment logs

One partial log file held 1,206 complete entries covering about four seconds of activity on 8 October 2026, between 11:02:16 and 11:02:20 UTC. More than 700 entries referenced NestPay and more than 150 referenced the payment processor Adyen, with transaction details and partial card information.

Cyberattaque.org found no full card numbers and no usable security codes, and the expiry fields were empty. The sample also contained one ID-style photo, against a claim of 138,421.

### What the samples do not prove

The samples suggest real access to directory and logging data at some point. They do not show how the data was obtained, whether any system was encrypted, or that the full 51 GB exists. Cyberattaque.org itself describes authenticity as not independently confirmed.

## Who is the Emperador ransomware group?

Emperador is a data-theft extortion group that, according to Inside IT as relayed by blue News and swisscybersecurity.net, has been active since August 2026 and has carried out about 80 attacks. It calls itself a ransomware group, but in both Swiss cases the public evidence is data theft plus a threat to publish.

No source opened for this article names aliases, a known affiliate programme or tooling for Emperador, and none publishes indicators of compromise. A threat intelligence profile at SOCRadar exists but could not be read for this article. Cyber Security News also reports an unverified Emperador claim against brewer AB InBev.

### A second, separate Nestle listing

A second name has appeared. The HookPhish leak feed recorded a "Nestle - Partial" listing by a group called The Cabal on 7 December at 22:56 UTC, with 351.8 MB of data. The Cabal is the group that claimed the [DoorDash breach of 273 million email addresses](/experimental/doordash-breach-273-million-emails-the-cabal/). No source links the two Nestle listings, and nothing confirms either.

## How does the Nestle attack compare with Holcim?

Holcim is the closest comparison: same group, another Swiss multinational, five weeks earlier.

| | Holcim | Nestle |
|---|---|---|
| Leak site date | 31 October 2026 | 6 December 2026 |
| Data claimed | About 360 GB | 51 GB (17 GB on listing) |
| Ransom made public | Not known | 80 million dollars in crypto |
| Company response | Confirmed limited unauthorised access and data theft | Investigating a possible incident |
| Operations | Production, control systems and logistics unaffected | No operational impact found |
| Data types disclosed | None by Holcim | None by Nestle |

Holcim's answer to Inside IT was short: it detected limited, unauthorised access to data and its theft, contained the incident and opened an investigation. Like Nestle, it kept plants running, which points to IT data theft rather than an attack on operational technology.

The bigger difference is the public price tag. Publishing an 80 million dollar demand is a pressure tactic aimed at the media as much as the victim. Swiss companies have had a busy season: Decrypt and Investing.com report that Roche said earlier this month it was targeted in a separate possible attack exposing patient and employee data.

## How data-theft extortion works

The playbook behind claims like this one is well known, even when the entry point is not.

<figure>
  <img src="/assets/images/experimental/nestle-cyberattack-emperador-80-million-ransom-extortion-model.svg" alt="Five-step flow of a data-theft extortion attack from access to leak or resale" width="1200" height="675" loading="lazy">
  <figcaption>The general extortion model; nothing public says how Emperador got into Nestle.</figcaption>
</figure>

Groups gain access, copy data out, post the victim with a countdown and samples, demand payment, and publish or sell the data if the victim refuses. Skipping encryption makes the attack quieter and faster, which is why the trend has grown, as covered in our [November 2026 ransomware record analysis](/experimental/november-2026-ransomware-record-n0n/).

The pattern of emailing or exposing people directly is also spreading. Redwire took that route in the [Liberty Mutual data breach](/experimental/liberty-mutual-data-breach-redwire-home-photos/), contacting customers to pressure the insurer.

## Who is affected by the Nestle data breach claim?

If the claims hold, three groups are exposed:

1. **Nestle staff and former staff**, whose names, job titles, emails and phone numbers appeared in directory samples.
2. **Partner and supplier staff with guest accounts** in Nestle's tenant, who made up 61 percent of the sampled accounts.
3. **Customers of NestPay-linked services**, whose transaction records appeared in payment logs, though without full card data in the sample.

No regulator filing, breach notice or headcount of affected people exists yet.

## How to detect this kind of intrusion

The sources publish no MITRE ATT&CK mapping or indicators for Emperador. The techniques below are a defender's checklist for the data types claimed, not a confirmed description of this attack.

### Identity and directory signals

- **Bulk directory reads** (ATT&CK T1087.004, Cloud Account discovery): look in Entra ID audit and Microsoft Graph activity logs for a single identity listing all users or guests, especially through PowerShell, Graph Explorer or an unfamiliar app ID.
- **Abused valid accounts** (T1078.004): sign-ins from new countries, new devices or anonymising networks for admin, service and guest accounts.
- **New app consents or credentials** on enterprise applications, which give quiet, long-lived Graph access.

### Data movement signals

- **Data from cloud storage** (T1530) and **exfiltration over web services** (T1567): large downloads from SharePoint, OneDrive or storage accounts, and uploads to file-sharing or cloud storage services you do not use.
- **Log store access**: reads of payment or application logs by identities that normally never touch them.

## What should defenders do now?

1. **Treat the leak as real until proven otherwise.** Brief staff and partner contacts to expect phishing that quotes real names, roles and phone numbers.
2. **Clean up guest accounts.** Remove stale external guests, restrict who can read the full directory, and review guest access settings in Entra ID.
3. **Rotate exposed secrets.** If any application secret, API key or payment credential could sit in logs or exports, rotate it now.
4. **Stop logging sensitive payment fields.** Partial card data in application logs widens any breach; mask it at the source.
5. **Alert on bulk directory and file reads** using the signals above.
6. **Prepare the extortion decision before the deadline**, with legal, communications and law enforcement involved.

## Open questions

- **How did Emperador get in?** No source says.
- **Is the data current?** The only dated sample is from 8 October 2026.
- **Is it 17 GB or 51 GB?** The group's own listing disagrees with itself.
- **Are the two Nestle listings related?** Emperador and The Cabal claims have not been linked.
- **Did Nestle receive a direct demand?** The 80 million figure comes from the leak site, not from Nestle.

## The bottom line

The Nestle cyberattack is so far an extortion claim backed by thin but credible samples, not a confirmed breach. The samples point to stolen identity directory data and payment logs, and the group's own numbers contradict each other. The practical risk for staff and partners is convincing phishing, and the lesson for everyone else is that a directory full of stale guests and logs full of payment fields is exactly what extortion groups sell.

## Sources

- [Cyberattaque.org: Nestle, un groupe ransomware reclame 80 millions de dollars](https://www.cyberattaque.org/nestle-un-groupe-ransomware-reclame-80-millions-de-dollars-et-menace-de-diffuser-des-donnees-internes/)
- [Cyber Security News: Nestle investigates possible cyberattack after 80 million dollar ransom demand](https://cybersecuritynews.com/nestle-faces-80-million-ransom-demand/)
- [Investing.com via Yahoo Finance: Nestle probes possible cybersecurity incident amid ransom demand](https://finance.yahoo.com/technology/articles/nestle-probes-possible-cybersecurity-incident-181956271.html)
- [Decrypt: Nestle probes breach as hackers demand 80 million dollars](https://decrypt.co/384761/nestle-probes-breach-hackers-demand-80-million-bitcoin-monero)
- [blue News: Nestle is apparently being blackmailed by cybercriminals](https://www.bluewin.ch/en/news/nestle-is-apparently-being-blackmailed-by-cybercriminals-li.3702567)
- [blue News: Cyberattack on Holcim](https://www.bluewin.ch/en/news/cyberattack-on-holcim-hackers-steal-large-amount-of-data-li.3661507)
- [swisscybersecurity.net: Hacker erbeuten 360 Gigabyte Daten von Holcim](https://www.swisscybersecurity.net/news/2026-11-04/hacker-erbeuten-360-gigabyte-daten-von-holcim)
- [HookPhish: Emperador claims Holcim](https://www.hookphish.com/blog/ransomware-group-emperador-hits-holcim/)
- [HookPhish: The Cabal lists Nestle partial](https://www.hookphish.com/blog/ransomware-group-thecabal-hits-nestle-partial/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
