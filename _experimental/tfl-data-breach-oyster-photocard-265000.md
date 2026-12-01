---
title: "TfL Data Breach: 265,000 Oyster Photocard Users Exposed"
short_title: "TfL Photocard Breach"
description: "TfL data breach: about 265,000 Oyster photocard holders may have lost names, addresses, birth dates and security answers. What happened and what to do."
date: 2026-12-01
order: 211
image: /assets/images/experimental/tfl-data-breach-oyster-photocard-265000.png
image_alt: "TfL data breach social card showing 265,000 Oyster photocard users exposed"
tags: [TfL data breach, Oyster photocard, Transport for London, data breach, security questions, incident response]
tldr:
  - "Transport for London says around 265,000 Oyster photocard customers may have had account details compromised, up from an earlier estimate of about 250,000. The count may still rise."
  - "Exposed data: full names, phone numbers, email and home addresses, dates of birth, and security questions with answers. TfL says passwords, bank details, journey history and Zip Oyster children's names and birth dates were not compromised."
  - "The breach surfaced on 16 November 2026, when existing account holders got emails from TfL asking them to create an account. TfL took the photocard website offline the same day and notified the ICO."
  - "It is TfL's second major breach in 26 months. The September 2024 attack, linked to Scattered Spider, cost about 29 million pounds and its dataset covered more than 7 million people."
faq:
  - q: "What happened in the TfL data breach of November 2026?"
    a: "Someone gained unauthorised access to Transport for London's Oyster photocard website and the personal details of about 265,000 photocard customers may have been exposed. TfL noticed on 16 November 2026 after customers reported unexpected account-creation emails, and took the site offline."
  - q: "What data was exposed in the TfL Oyster photocard breach?"
    a: "Full names, phone numbers, email addresses, home addresses, dates of birth, and security questions and answers. TfL says passwords, bank and card details, journey histories and the names and birth dates of children with Zip Oyster cards were not compromised."
  - q: "Which Oyster cards are affected by the TfL breach?"
    a: "Accounts on the photocard website, which serves Zip Oyster, 18+ Student, 18-25 Care Leaver, 60+ London, Apprentice and Veterans Oyster photocards, according to ianVisits. Regular Oyster and contactless users are not reported as affected."
  - q: "Can I still use my Oyster photocard after the TfL breach?"
    a: "Yes. TfL says photocards remain valid for travel and can be topped up at ticket machines. Only the online photocard account is unavailable while the website is offline."
  - q: "Do I need to change my TfL password?"
    a: "TfL says all photocard customers will be asked to set a new password and a new security question and answer. If you reused the same password or security answers on other sites, change them there now."
  - q: "Who hacked TfL in November 2026?"
    a: "No one has been named. TfL has not said how the intruders got in, and no group has claimed or been linked to the attack in the reporting so far."
  - q: "Is the 2026 TfL breach connected to the 2024 TfL cyber attack?"
    a: "No source reports a link. The 2024 attack was linked to Scattered Spider and two people were sentenced in 2026, but TfL has not connected the photocard incident to it."
  - q: "Why are leaked security questions a problem?"
    a: "Security answers such as a mother's maiden name or first school rarely change and are often reused across banks, utilities and other accounts. Once leaked, they can help a criminal pass phone or web account recovery checks elsewhere."
---

The first sign of the breach was not an alert in a security console. It was Londoners receiving emails from Transport for London asking them to create an account they already had.

In short: the TfL data breach is an unauthorised access to Transport for London's Oyster photocard website that may have exposed the names, contact details, home addresses, dates of birth and security questions and answers of about 265,000 photocard customers. TfL says passwords, payment details and journey histories were not taken, and it took the site offline on 16 November 2026.

This is TfL's second major breach in just over two years. This article covers what TfL and three independent outlets have reported, what is still unknown, why the leaked security answers matter more than they look, and what operators of similar customer portals should check now.

* TOC
{:toc}

## What is the TfL data breach?

The TfL data breach of November 2026 is a compromise of the online account system behind Oyster photocards, the personalised cards that give children, students, care leavers, apprentices, veterans and older Londoners free or discounted travel. An Oyster photocard is a named Oyster card linked to an online account holding the holder's personal details.

TfL said around 265,000 photocard customers may have had their account details compromised. BleepingComputer reported the figure was up from an earlier estimate of about 250,000 and that it may rise again because the investigation is not finished.

<figure>
  <img src="/assets/images/experimental/tfl-data-breach-oyster-photocard-265000-key-numbers.svg" alt="Four headline figures from the TfL Oyster photocard breach, from 265,000 users to zero passwords taken" width="1200" height="675" loading="lazy">
  <figcaption>About 265,000 accounts may be affected, but TfL says no passwords or bank details were taken. Data: TfL via BleepingComputer, ianVisits, Silicon UK.</figcaption>
</figure>

TfL technology director Shashi Verma apologised to affected customers. Silicon UK quoted him saying TfL is continuing to investigate what happened.

## How was the TfL photocard breach discovered?

Customers found it. On Monday 16 November 2026, people who already had a photocard account began receiving emails asking them to create one, according to ianVisits, Silicon UK and BleepingComputer.

BleepingComputer reported that these emails came directly from TfL's own mail systems as a result of a compromise. That detail matters: the messages were genuine TfL emails, so spam filters and sender checks would have passed them.

<figure>
  <img src="/assets/images/experimental/tfl-data-breach-oyster-photocard-265000-how-it-surfaced.svg" alt="Six-step flow showing how the TfL photocard breach surfaced through unexpected account emails" width="1200" height="675" loading="lazy">
  <figcaption>The breach was spotted through its side effects, not through a security alert. Data: BleepingComputer, ianVisits, Silicon UK.</figcaption>
</figure>

### What TfL did next

- **16 November:** TfL took the photocard website offline while it investigated what Silicon UK described as suspicious activity. Verma said the site was taken down immediately.
- **Midweek:** TfL began contacting affected customers, according to ianVisits.
- **Regulator:** BleepingComputer reported that TfL notified the Information Commissioner's Office (ICO), the UK data protection regulator.
- **19 November:** BleepingComputer, Silicon UK and ianVisits all published the 265,000 figure.

Verma also said, via ianVisits, that the fast response significantly reduced the number of people affected. TfL has not published the number it believes it prevented.

### Why the emails are a useful clue

A spurious "create your account" email means something touched the account-registration or notification workflow at scale. That could be an attacker driving the registration flow, abuse of an internal function, or a compromised component that sends mail. TfL has not said which, so treat any single explanation as unconfirmed.

## What data was exposed in the TfL breach?

All three outlets list the same six data types as possibly exposed:

| Possibly exposed | Not compromised, per TfL |
|---|---|
| Full names | Passwords |
| Phone numbers | Bank and payment card details |
| Email addresses | Journey histories |
| Home addresses | Names and birth dates of Zip Oyster children |
| Dates of birth | Copies of holders' photos (ianVisits only) |
| Security questions and answers | |

The outlets differ on certainty. BleepingComputer and ianVisits say the data "may" have been exposed. Silicon UK reports TfL as saying the details had been accessed.

### Why the security answers are the real problem

A security question is a fallback check, such as a first pet's name, that a service uses to confirm identity when the password is lost or a customer phones in. Unlike a password, the true answer cannot be changed.

People reuse these answers across banks, mobile providers and utilities. A leak that pairs a name, date of birth, home address and phone number with a known security answer gives a criminal most of what a call-centre identity check asks for. That is why BleepingComputer's advice includes rotating security questions on other sites where the same ones were used.

### Why children's data was spared

TfL says the names and birth dates of children holding Zip Oyster cards were not compromised. Zip accounts are often managed by a parent, so the exposed contact details may belong to the parent rather than the child. TfL has not explained why child records were outside the exposed set.

## Who is affected and how do you check?

Affected accounts belong to the photocard website, which ianVisits says covers these cards:

- Zip Oyster photocards for under-18s
- 18+ Student Oyster photocard
- 18-25 Care Leaver Oyster photocard
- 60+ London Oyster photocard
- Apprentice Oyster photocard
- Veterans Oyster photocard

Regular Oyster card and contactless customers have not been reported as affected. Freedom Pass applications run through London Councils and still work, according to ianVisits.

TfL is notifying affected customers directly. If you hold one of the cards above and received the unexpected account-creation email in mid-November, assume your details are in scope.

### What photocard holders should do now

1. Ignore the earlier email that asked you to create an account.
2. When the portal returns, set a new password and a new security question and answer, which TfL says it will require from all photocard customers.
3. Change any reused password and any reused security answer on other services, starting with banks and mobile accounts.
4. Expect phishing that quotes your real name, address and date of birth. TfL's own guidance on its earlier incident points people to Report Fraud on 0300 123 2040.

Cards stay valid for travel and can be topped up at Underground and National Rail ticket machines. Renewals and journey history are available by phone on 0343 222 1234, according to ianVisits.

## How does it compare with the 2024 TfL cyber attack?

The September 2024 attack was much larger and is the reason this incident drew attention so fast. TfL detected suspicious activity on Sunday 1 September 2024. By 13 September it confirmed that Oyster refund data, including bank account numbers and sort codes for about 5,000 customers, may have been accessed, Malwarebytes reported at the time.

<figure>
  <img src="/assets/images/experimental/tfl-data-breach-oyster-photocard-265000-timeline.svg" alt="Timeline of the 2024 TfL cyber attack and the November 2026 photocard breach" width="1200" height="675" loading="lazy">
  <figcaption>The photocard breach landed five months after the 2024 attackers were sentenced. Data: TfL, The Register, Malwarebytes, BleepingComputer.</figcaption>
</figure>

That first count did not hold. In March 2026 The Register reported that TfL had emailed more than 7 million people about the 2024 incident, describing that as the size of the dataset in the systems accessed rather than a confirmed count of stolen records. The BBC put the potential figure at up to 10 million.

| | September 2024 attack | November 2026 photocard breach |
|---|---|---|
| Detected | 1 Sep 2024, by TfL | 16 Nov 2026, via customer reports |
| First count | About 5,000 with bank details | About 250,000, then 265,000 |
| Later count | 7M+ emailed, up to 10M (BBC) | Investigation ongoing |
| Data | Names, contact details, some bank details | Names, contacts, addresses, birth dates, security answers |
| Attribution | Linked to Scattered Spider | None |
| Outcome | Two guilty pleas, 5.5 years each | Not known |
| Cost | About 29M pounds (BleepingComputer) | Not known |

BleepingComputer and The Register both tie the 2024 TfL attack to members of the cybercrime group Scattered Spider. TfL's own incident page says two people charged over it pleaded guilty in June 2026 and each received five years and six months.

The ICO decided in February 2025 to take no regulatory action over the 2024 breach, according to TfL and The Register. Silicon UK adds that new photocard applications were suspended for more than two months after the 2024 attack.

<figure>
  <img src="/assets/images/experimental/tfl-data-breach-oyster-photocard-265000-breach-counts.svg" alt="Bar chart comparing affected counts in the 2024 and 2026 TfL breaches" width="1200" height="675" loading="lazy">
  <figcaption>The 2024 count grew from about 5,000 to over 7 million; early 2026 figures should be read the same way. Data: Malwarebytes, The Register, BleepingComputer.</figcaption>
</figure>

No source links the two incidents, and none suggests the same people are involved. The useful comparison is about counting: early numbers in both TfL cases moved, and the 2026 figure has already risen once. The same pattern appeared in the [Korea Post data breach](/experimental/korea-post-data-breach-730000-registered-mail/), where 113,855 became 730,000 in two days.

## How do you detect this kind of portal breach?

TfL has not published indicators of compromise or MITRE ATT&CK techniques for this incident, so there is nothing specific to hunt for. What the public facts do show is that the visible symptom was abnormal behaviour in a customer workflow. Operators of similar self-service portals can watch for the same class of signal.

### Log sources worth watching

- **Transactional email logs.** Track volume per template. A spike in "welcome" or "create your account" messages to addresses that already have accounts is exactly what TfL's customers saw.
- **Application audit logs.** Look for one session, token or service account reading many customer profiles, especially fields like security answers that normal journeys never display.
- **Authentication logs.** High failure rates, many accounts tried from few sources, or logins from new hosting providers suggest credential stuffing, the automated reuse of passwords leaked elsewhere.
- **Database query logs.** Bulk selects against profile tables outside batch windows deserve an alert.
- **Customer contact data.** Help desk tickets about odd emails are a detection source. Route them to security, not only to customer service.

### Behaviours that should trigger an alert

- Registration or password-reset flows triggered for existing accounts in bulk.
- Exports or API responses that include security question answers.
- New admin or integration credentials used from unfamiliar locations.

For a case where an intruder reached production through a single stolen credential, see our [Todoist breach timeline](/experimental/todoist-breach-stolen-credential-production-access/).

## What should portal operators do now?

1. **Stop storing security answers in recoverable form.** Hash them like passwords, or better, retire knowledge-based questions in favour of app-based or hardware second factors.
2. **Never return secrets to the client.** Security answers, full dates of birth and similar fields should be write-only from the user's side.
3. **Alert on template-level email anomalies.** Set baselines per transactional template and page someone when volume jumps.
4. **Rate-limit and monitor profile reads.** Cap how many customer records any one session or service account can view per minute.
5. **Treat customer reports as telemetry.** Give support teams a fast path to the security team for "I got a strange email from you" tickets.
6. **Plan a forced reset.** Have a tested way to require new passwords and security answers for a whole user base, as TfL is now doing.
7. **Publish counts as provisional.** Say what the window covers when you release an early number.

Test environments holding real customer data are another common gap; the [Rakuten Securities data breach](/experimental/rakuten-securities-data-breach-test-environment/) is a recent example.

## What is still unknown?

- **Entry point.** No source says whether this was a software flaw, stolen credentials, credential stuffing or a third-party supplier. An outsourcing claim appears only in an unverified reader comment on ianVisits.
- **When access began.** Reports date the discovery, not the start of the intrusion.
- **Final count.** TfL says the estimate may rise.
- **Certainty of exposure.** Silicon UK says data was accessed; BleepingComputer and ianVisits say it may have been.
- **Reset timing.** BleepingComputer says customers will be prompted to reset when the portal returns; ianVisits reports TfL asking all customers to reset now.
- **Restoration date.** No date has been given for the photocard website.
- **Attribution.** No group has been named or has claimed the attack.

## The bottom line

The TfL data breach exposed the kind of data that outlives a password reset: dates of birth, home addresses and security answers for about 265,000 photocard holders. It was caught because customers noticed odd emails, not because a control fired. Anyone running a self-service portal should check today whether they could see the same signal, and whether they still store answers a criminal can reuse.

## Sources

- [BleepingComputer: TfL breach report on 265,000 Oyster photocard users](https://bleepingcomputer.com/news/security/transport-for-london-breach-exposes-265-000-oyster-card-users-data)
- [ianVisits: TfL photocard cyber attack report](https://ianvisits.co.uk/articles/tfl-cyber-attack-may-have-exposed-data-of-265000-oyster-photocard-users-94247)
- [Silicon UK: TfL Oyster photocard hack report](https://www.silicon.co.uk/cybersecurity/tfl-hack-oyster-632425)
- [TfL: Cyber security incident in September 2024](https://tfl.gov.uk/campaign/cyber-security-incident)
- [The Register: revised figures for TfL's 2024 breach](https://www.theregister.com/2026/03/06/tfl_2024_breach_numbers/)
- [Malwarebytes: 2024 TfL cybersecurity incident coverage](https://www.malwarebytes.com/blog/news/2024/09/londons-city-transport-hit-by-cybersecurity-incident)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
