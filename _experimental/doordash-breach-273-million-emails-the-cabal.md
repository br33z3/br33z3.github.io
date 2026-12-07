---
title: "DoorDash Breach: 273.9M Emails, and Who Is The Cabal?"
short_title: "DoorDash 273.9M Emails"
description: "The DoorDash data breach dataset holds 273.9 million unique emails, Have I Been Pwned says, and a new group, The Cabal, claims it. What is verified so far."
date: 2026-12-07
order: 324
image: /assets/images/experimental/doordash-breach-273-million-emails-the-cabal.png
image_alt: "DoorDash data breach: 273.9 million email addresses loaded into Have I Been Pwned after The Cabal claim"
tags: [DoorDash data breach, Have I Been Pwned, The Cabal, data breach, ransomware, phishing]
tldr:
  - "Have I Been Pwned added a DoorDash (2026) breach on 7 December 2026 with 273.9 million unique email addresses, plus names, phone numbers and physical addresses. About 56% were already in its database, leaving roughly 120.5 million newly exposed addresses."
  - "A new extortion group calling itself The Cabal claimed the DoorDash attack on 4 December and posted a 6.9 million row sample, saying the full set is a corpus of more than 300 million rows."
  - "DoorDash disclosed on 3 December that attackers used automated AI tools to exploit a vulnerability. It still has not said how many people were affected, and did not answer when asked whether it disputes the HIBP figure."
  - "Troy Hunt says his wife and son are in the data and were never notified. If your email is in HIBP's DoorDash entry, expect phishing that uses your real name, phone and address."
faq:
  - q: "How many people were affected by the DoorDash data breach?"
    a: "DoorDash has not said. Have I Been Pwned counts 273.9 million unique email addresses in the dataset it received, but that is a count of addresses, not confirmed people, and DoorDash has not confirmed or disputed it."
  - q: "Is the DoorDash breach in Have I Been Pwned?"
    a: "Yes. HIBP added it as 'DoorDash (2026)' on 7 December 2026 with 273.9 million email addresses. The listed data classes are email addresses, names, phone numbers and physical addresses."
  - q: "Who is The Cabal hacking group?"
    a: "The Cabal is a new extortion group that claimed the DoorDash attack on 4 December 2026. BleepingComputer calls it a new ransomware group; leak-site trackers list only three posts so far, for DoorDash, Bell Canada and Komatsu, and none of those claims is independently verified."
  - q: "Did The Cabal really hack DoorDash?"
    a: "That is not confirmed. The Cabal posted a 6.9 million row sample and HIBP later received 274 million addresses allegedly from the breach, but DoorDash says it does not know who the attackers were, and no source has linked the group to the intrusion with evidence."
  - q: "Were DoorDash passwords or credit cards leaked?"
    a: "DoorDash says no passwords, payment card data or full bank account details were accessed. HIBP's entry lists only emails, names, phone numbers and physical addresses."
  - q: "Why did I not get a DoorDash breach email?"
    a: "DoorDash says it notified affected users as required, but Troy Hunt says relatives of his in the data were never notified, and BleepingComputer reports that notices appear to have gone only to partners. Check HIBP directly rather than waiting for an email."
  - q: "What should I do if my email is in the DoorDash breach?"
    a: "No password change is needed for this breach, but treat any unexpected DoorDash text, call or email as suspicious, never share a sign-in code, and contact DoorDash only through the app. Use a unique password and two-factor authentication on your account."
  - q: "Is the 2026 DoorDash breach the biggest DoorDash breach?"
    a: "By email count, yes. The 2019 DoorDash breach exposed 4.9 million records, according to TechCrunch. The 2026 dataset in HIBP holds 273.9 million unique email addresses, although that number is not a confirmed count of affected customers."
---

Four days after DoorDash said it could not give a number, Have I Been Pwned gave one: 273.9 million unique email addresses. That is roughly five times the 56 million customers one estimate puts DoorDash's user base at, and it arrived alongside a claim of responsibility from a group nobody had heard of a week ago, The Cabal.

In short: on 7 December 2026, Have I Been Pwned (HIBP), the breach notification service run by Troy Hunt, added a "DoorDash (2026)" entry with 273.9 million email addresses, names, phone numbers and physical addresses. The underlying DoorDash data breach was first disclosed by DoorDash itself on 3 December 2026 and first reported that evening by BleepingComputer; the HIBP load and The Cabal claim are new developments from 4 and 7 December. DoorDash has still not confirmed how many people were affected.

We covered the original disclosure in [our first DoorDash data breach article](/experimental/doordash-data-breach-ai-tools/). This one is about what changed since: the dataset, the group claiming it and the notification gap.

* TOC
{:toc}

## What is new in the DoorDash data breach?

Two things. First, a dataset said to come from the breach reached HIBP and was loaded on 7 December. Second, an extortion group called The Cabal claimed the attack on 4 December and published a sample.

When TechRadar wrote up the incident on 4 December, no group had claimed it and the stolen data had not appeared on the dark web. Within three days both had changed.

<figure>
  <img src="/assets/images/experimental/doordash-breach-273-million-emails-the-cabal-key-numbers.svg" alt="Four headline figures from the DoorDash dataset loaded into Have I Been Pwned in December 2026." width="1200" height="675" loading="lazy">
  <figcaption>The 273.9 million figure counts email addresses, not confirmed people, and more than half were already known to HIBP. Data: Have I Been Pwned, BleepingComputer.</figcaption>
</figure>

## What does the Have I Been Pwned DoorDash entry show?

HIBP's breach page lists 273.9 million affected addresses, a breach date of October 2026 and four data classes: email addresses, names, phone numbers and physical addresses. Its description says a collection of 274 million unique email addresses allegedly obtained in the breach was provided to the service. It does not say who provided it.

BleepingComputer reports that HIBP's analysis confirmed 273.9 million unique addresses and that, according to an HIBP post on X, 56% were already in its database from earlier breaches. That leaves about 120.5 million addresses HIBP had never seen before.

| Field | Value | Source |
|---|---|---|
| Breach name | DoorDash (2026) | HIBP |
| Added to HIBP | 7 December 2026 | HIBP |
| Breach occurred | October 2026 | HIBP |
| Unique email addresses | 273.9 million | HIBP |
| Already in HIBP | 56% | HIBP on X, via BleepingComputer |
| Newly exposed | About 120.5 million | BleepingComputer |
| Data classes | Emails, names, phone numbers, physical addresses | HIBP |

### Does 273.9 million mean 273.9 million victims?

No. HIBP counts unique email addresses, and The Register points out that this is not necessarily the number of individual victims. One person can have several addresses, and a delivery platform also stores addresses for gift recipients, business accounts and people who only ever signed up. TechCrunch's headline describes the figure as more than 273 million users, but HIBP itself does not make that claim.

<figure>
  <img src="/assets/images/experimental/doordash-breach-273-million-emails-the-cabal-hibp-overlap.svg" alt="Bar chart splitting DoorDash breach emails into previously seen and newly exposed addresses." width="1200" height="675" loading="lazy">
  <figcaption>About 120.5 million of the addresses were new to HIBP; the rest had appeared in earlier breaches. Data: HIBP via BleepingComputer, split computed from the 56% figure.</figcaption>
</figure>

### Why is that more than DoorDash's customer count?

BleepingComputer cites a third-party estimate that DoorDash has a customer base of 56 million, mostly in the United States. The dataset holds almost five times that many addresses. None of the sources explains the gap, and DoorDash did not answer TechCrunch when asked whether it disputes HIBP's number. Until it does, both figures stand as estimates of different things.

## Who is The Cabal?

The Cabal is an extortion group that claimed the DoorDash attack on 4 December 2026, according to BleepingComputer, which describes it as a new ransomware group. It posted a sample of 6.9 million rows on its extortion site and said the full set is a corpus of more than 300 million consumer records containing names, addresses, emails, MD5 hashes of emails and phone numbers.

BleepingComputer adds that the group's manifesto presents its leaks as retribution, describes the group as a secret organisation with a long history, and says it does not negotiate or respond to messages. That last point matters: a group that says it will not negotiate is telling victims that paying is not on the table.

### What else has The Cabal claimed?

BleepingComputer says the group has claimed three major organisations in the US, Japan and Canada. Two leak-site trackers name them:

| Claimed victim | Post date on leak site | Claimed size | Tracker |
|---|---|---|---|
| Bell Canada | 22 November 2026 | 31.9 GB | ZeroHour |
| Komatsu | 23 November 2026 | 1,114.9 GB | ZeroHour |
| DoorDash (sample) | 4 December 2026 | 455.3 MB | ZeroHour, ransomware.live |

Ransomware.live labels The Cabal an emerging group and says its claims should be treated with caution until independently verified. ZeroHour reports no public vendor research or law enforcement statement about the group. The trackers also disagree on when the DoorDash post appeared: ZeroHour logged it on 4 December, ransomware.live on 7 December.

<figure>
  <img src="/assets/images/experimental/doordash-breach-273-million-emails-the-cabal-cabal-leak-site.svg" alt="Bar chart of claimed data sizes for The Cabal leak site posts on Komatsu, Bell Canada and DoorDash." width="1200" height="675" loading="lazy">
  <figcaption>The DoorDash post is a sample, far smaller than the group's other listings; none of these claims is verified. Data: ZeroHour leak-site tracker.</figcaption>
</figure>

### Is The Cabal linked to the Bell Canada breach?

No source says so. Bell Canada disclosed in November that what it called an agentic threat actor reached a pre-production Maximo system on 17 November 2026, as covered in [our Bell Canada breach article](/experimental/bell-canada-breach-agentic-hacker-maximo/). The Cabal's Bell Canada post is dated five days later. The timing fits, and DoorDash also blamed automated AI tools, but no company, vendor or agency has tied the two incidents or the group to either intrusion. Treat it as an open question.

## How did the attack happen?

DoorDash's account has not changed since 3 December. It says unauthorised actors used automated AI tools to exploit a vulnerability, that it found the activity in November, shut down the access and patched the affected systems. The Register quotes DoorDash saying its investigation indicates the actors "used automated AI tools to gain access."

BleepingComputer reports the attackers probed DoorDash systems for vulnerabilities between 22 October and 25 November 2026. DoorDash has not named the vulnerability, the system or the tools, and says it does not know who the attackers are or what they wanted. HIBP's October breach date fits the start of that probing window.

<figure>
  <img src="/assets/images/experimental/doordash-breach-273-million-emails-the-cabal-timeline.svg" alt="Timeline of the DoorDash breach from October probing to the Have I Been Pwned load on 7 December." width="1200" height="675" loading="lazy">
  <figcaption>The data surfaced publicly within four days of DoorDash's disclosure. Data: BleepingComputer, DoorDash, HIBP.</figcaption>
</figure>

### What is an 'AI-powered' attack in this case?

An AI-powered intrusion here means software in which large language model agents scan for weaknesses, try exploits and report back with little human input. CISA calls this class of tool an agentic offensive framework and says it changes the speed and scale of attacks, not the techniques. Our breakdown of [CISA's agentic offensive frameworks alert](/experimental/agentic-offensive-frameworks-cisa-alert/) covers the named tools. Nothing published so far shows which tool, if any, hit DoorDash.

## Who is affected, and were they notified?

HIBP's data covers customers' contact details: names, emails, phones and delivery or drop-off addresses. DoorDash's original notice also said a relatively small subset of Dashers, its delivery drivers, may have had delivery counts, first delivery dates and some referral bonus amounts accessed. DoorDash says no passwords, payment card data or full bank account details were accessed.

The notification picture is where the new reporting bites. DoorDash told The Register it had directly notified affected users as required. Troy Hunt says his wife and son are both in the dataset and neither received a notice, and The Register reports other customers who first learned of their exposure from HIBP. BleepingComputer, citing Hunt, says DoorDash's notification appears to have reached only partners. DoorDash did not respond to either outlet's questions.

Public interest is high. An "Ask HN" thread on Hacker News on 7 December asking whether readers had been notified had 365 points and 108 comments by that evening.

### How do I check if I am in the DoorDash breach?

Search your email address on haveibeenpwned.com and look for the "DoorDash (2026)" entry. Organisations can use HIBP's domain search, after verifying domain ownership, to see which staff addresses appear. Do not use lookup sites that ask for more than an email address.

## How does this compare with earlier DoorDash breaches?

This is DoorDash's largest known exposure by a wide margin, measured by addresses.

| Incident | Disclosed | Way in | Size reported |
|---|---|---|---|
| 2019 breach | September 2019 | Not described in sources used here | 4.9 million records |
| 2026 AI-tool attack | 3 December 2026 | Automated AI tools exploited a vulnerability | 273.9 million unique emails in HIBP |

TechCrunch notes that in 2019 DoorDash disclosed its breach almost a year after the data was taken. In 2026 the gap between discovery and disclosure was short, but the gap between disclosure and a count has now been filled by a third party rather than DoorDash.

## How should defenders detect follow-on attacks?

DoorDash has published no indicators of compromise, and none of the sources maps the incident to MITRE ATT&CK techniques. For most organisations the risk is not the DoorDash intrusion itself but what the data enables: targeted phishing that uses a real name, phone number and home address.

### What to watch

- **Mail gateway logs:** DoorDash-branded messages from domains other than DoorDash's own, especially refund, payout or account verification lures.
- **SMS and voice reports:** smishing (phishing by text message) and vishing (phishing by phone) aimed at staff whose work addresses appear in the HIBP entry.
- **Help desk tickets:** callers who know an employee's home address and use it to sound legitimate during password or MFA reset requests.
- **Identity provider logs:** MFA push fatigue or sign-in code requests for users whose personal or work addresses are in the dataset.
- **Credential stuffing:** sign-in bursts against your own services from email addresses in the new data, even though no DoorDash passwords leaked. The 56% overlap means many of these addresses already sit in combo lists from older breaches.

For signals that separate automated agent traffic from human operators on your own perimeter, see [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## What should users and organisations do now?

1. **Check HIBP.** Individuals should search their address; security teams should run a domain search for corporate domains.
2. **Warn staff by name.** A short note to people whose work addresses appear, explaining that scammers may know their home address, is cheap and effective.
3. **Never share sign-in codes.** DoorDash says it will never ask for a password or login code. Neither will your IT team.
4. **Contact DoorDash only through the app.** Ignore links and phone numbers in unexpected messages about refunds, orders or account checks.
5. **Use a unique password and two-factor authentication.** DoorDash says no password change is required for this incident, and HIBP's standard advice is two-factor authentication wherever it is supported.
6. **Tighten help desk verification.** Knowing an address or phone number must not be enough to reset a password or enrol a new MFA device.
7. **Dashers: distrust bonus and payout messages.** Referral bonus amounts were among the data that may have been accessed for some drivers.

## What we still do not know

- **The real number of people affected.** DoorDash has given no figure, and HIBP's count is addresses, not people.
- **Where HIBP's dataset came from.** HIBP says it was provided, but not by whom.
- **Whether The Cabal did the hacking.** A leak-site post and a sample are claims, not proof. DoorDash says it does not know the attackers' identity.
- **Why the dataset is so large.** 273.9 million addresses against a customer base estimated at 56 million is unexplained.
- **Which vulnerability was exploited.** DoorDash says only that it was patched.
- **Who was notified.** DoorDash says affected users were told; Hunt and other customers say they were not.
- **Whether the Bell Canada and Komatsu claims are real.** Neither has been confirmed by those companies in the sources used here.

## The bottom line

The DoorDash data breach is no longer a story without a number: HIBP holds 273.9 million unique email addresses from it, about 120.5 million of them new, with names, phones and home addresses attached. The group claiming it, The Cabal, is days old and unverified, and DoorDash has neither confirmed the count nor explained why some people in the data never heard from it. If you are in the dataset, assume the next DoorDash message that knows your address is a scam.

## Sources

- [Have I Been Pwned: DoorDash (2026) data breach (added 7 December 2026)](https://haveibeenpwned.com/Breach/DoorDash2026)
- [BleepingComputer: DoorDash hack allegedly exposed 274 million email addresses (7 December 2026)](https://www.bleepingcomputer.com/news/security/doordash-hack-allegedly-exposed-274-million-email-addresses/)
- [TechCrunch: DoorDash data breach leaks over 273M users' addresses (7 December 2026)](https://techcrunch.com/2026/12/07/doordash-data-breach-leaks-over-273m-users-addresses/)
- [The Register: DoorDash data haul tops 273M email addresses (7 December 2026)](https://theregister.com/security/2026/12/07/doordash-data-haul-tops-273m-email-addresses/5314992)
- [CyberInsider: DoorDash data breach exposed 274 million email addresses (7 December 2026)](https://cyberinsider.com/doordash-data-breach-274-million-email-addresses/)
- [BleepingComputer: DoorDash discloses data breach caused by AI-powered cyberattack (3 December 2026)](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/)
- [TechRadar: DoorDash confirms data breach following AI-powered cyberattack (4 December 2026)](https://www.techradar.com/pro/security/doordash-confirms-data-breach-following-ai-powered-cyberattack-customers-and-contractor-information-reportedly-hit)
- [ransomware.live: Doordash claimed by The Cabal](https://www.ransomware.live/id/RG9vcmRhc2hAVGhlQ2FiYWw)
- [ZeroHour: The Cabal group profile](https://zerohour.day/group/the%20cabal)
- [Hacker News: Ask HN: Were you notified by DoorDash about its 274M-account data breach?](https://news.ycombinator.com/item?id=50795410)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
