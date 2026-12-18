---
title: "Booking.com Data Breach: Passport Scans, Selfies at Risk"
short_title: "Booking.com Data Breach"
description: "Booking.com data breach: an ID verification vendor was hacked, exposing passport data, selfies and check results. What we know, the AU10TIX link and what to do."
date: 2026-12-18
order: 482
image: /assets/images/experimental/booking-com-data-breach-id-verification-vendor.png
image_alt: "Booking.com data breach at an identity verification vendor exposing passport scans and selfies"
tags: [Booking.com data breach, AU10TIX, identity verification, KYC, third-party risk, FXCM, Saxo Bank]
tldr:
  - "Booking.com began notifying users on 16 and 17 December 2026 that an outside identity verification provider had a security incident. Its own systems were not affected, the company says."
  - "Data that may have been accessed: personal details from passports or national ID cards, the photos taken during verification, and the result of the check. Booking.com has not said how many people are affected."
  - "Booking.com has not named the vendor. French outlet Cyberattaque.org points to AU10TIX, which disclosed its own breach on 5 December 2026, but neither company has confirmed the link."
  - "If you ever verified your identity on Booking.com, treat that document as exposed: ignore any message asking for a new ID photo, a selfie, a code or a payment, and go to the app directly."
faq:
  - q: "Was Booking.com hacked?"
    a: "Not directly, according to Booking.com. The company says an independent identity verification provider it uses had a data security incident, and that Booking.com's own systems and platforms were not affected."
  - q: "What data was exposed in the Booking.com data breach?"
    a: "Booking.com's notice says the incident may have exposed personal data from identity documents, the images submitted during verification, and the verification result. Passwords, payment cards and booking details are not listed in the notice."
  - q: "Who is affected by the Booking.com breach?"
    a: "Only people who completed an identity check through Booking.com, not every account holder. Reports say notices reached users in Germany, and Booking.com has not disclosed a full country list or the number of people affected."
  - q: "Is AU10TIX the vendor behind the Booking.com breach?"
    a: "It has not been confirmed. Cyberattaque.org found AU10TIX software components in Booking.com's Android app, and AU10TIX disclosed a breach on 5 December 2026, but neither Booking.com nor AU10TIX has said the incidents are linked."
  - q: "What happened in the AU10TIX breach?"
    a: "AU10TIX says it found unauthorised access to identity verification data on 25 November 2026. The attack began with legitimate verification links from one customer account, then used a platform flaw to reach data of a limited number of other customers. It says the flaw was fixed within hours."
  - q: "Which other companies were affected by the AU10TIX breach?"
    a: "Saxo Bank named AU10TIX in its customer notice, according to Tweakers and De Telegraaf as cited by Sulat. FXCM warned clients about a breach at an unnamed verification provider with an exposure window of 19 October to 25 November 2026."
  - q: "What should I do if I got the Booking.com email?"
    a: "Assume the ID document you uploaded is exposed. Do not send documents, selfies, codes or payments in reply to any message, use the Booking.com app or site directly, watch your bank statements, and consider fraud protection services where you live."
  - q: "Can a stolen ID scan and selfie be used for fraud?"
    a: "Yes. An ID copy paired with a matching face photo is exactly what many online identity checks ask for, so it can help a criminal try to open accounts or impersonate you. Unlike a password, you cannot quickly change your passport."
---

Booking.com asked some customers to prove who they are with a passport photo and a selfie. Now it is telling them that those images may have been seen by someone else. The leak did not happen at Booking.com itself but at the outside firm that ran the identity check, and Booking.com has not said which firm that is.

In short: the Booking.com data breach is an incident at an independent identity verification provider that may have exposed users' ID document data, verification selfies and check results. Notices first surfaced publicly on 16 December 2026, when a user shared one on Reddit, and Booking.com confirmed the incident to French outlet Cyberattaque.org on 17 December. Reporters have linked it to AU10TIX, an Israeli verification company that disclosed its own breach on 5 December, but that link is unconfirmed.

* TOC
{:toc}

## What happened in the Booking.com data breach?

Booking.com is notifying users that a "recent data security incident" hit an independent identity verification provider it works with, according to the notice text reported by BreachNews. The company says its own systems were not affected.

The notice says the provider investigated the incident, contained it and added safeguards. Booking.com says it is notifying the people involved and monitoring the situation, according to Bernama's report carried by Free Malaysia Today.

### When did Booking.com disclose the breach?

FrenchBreaches traces the first public copy of the notice to a Reddit post on 16 December 2026. BreachNews also dates the first notices to 16 December. Sulat writes that Booking.com began emailing users on 17 December, the same day Cyberattaque.org and 01net reported it, so the exact start date differs slightly between sources.

A Booking.com spokesperson told Dutch news agency ANP, as cited by BreachNews via NL Times, that an unauthorised third party may have accessed personal details in ID cards and passports.

### Is this the same as the April 2026 Booking.com breach?

No. In April 2026 Booking.com told customers about unauthorised access to reservation data on its own platform, which Information Age reported at the time. The December incident is about identity verification data held by an outside vendor. We covered the April incident's scam fallout in our piece on the [Hostelworld data breach and WhatsApp booking scams](/experimental/hostelworld-data-breach-whatsapp-booking-scam/).

## What data was exposed?

The notice lists three kinds of data that may have been accessed, according to BreachNews, FrenchBreaches and Bernama:

| Data type | What it means in practice |
|---|---|
| Personal data from identity documents | Details printed on a passport or national ID card, which BreachNews reads as copies of the documents |
| Images submitted during verification | The photos taken during the check, including the selfie used to match a face to the document |
| Verification result | Whether the check passed or failed |

Passwords, payment card details and booking information are not listed in the notice, BreachNews notes. Booking.com's wording speaks of possible access, not confirmed theft, and it has not said whether any data was copied.

Booking.com's privacy notice says ID copies are not kept longer than needed for verification, Sulat reports. That rule covers Booking.com's own storage. The question for users is how long the vendor kept the images.

<figure>
  <img src="/assets/images/experimental/booking-com-data-breach-id-verification-vendor-unknowns.svg" alt="Four figures showing no named vendor, no user count, three data types and a 37-day window." width="1200" height="675" loading="lazy">
  <figcaption>The Booking.com notice lists what may be exposed but names neither the vendor nor how many users are affected (data: BreachNews, Sulat, FXBrokerTrust).</figcaption>
</figure>

## Who is affected by the Booking.com breach?

Only people who completed an identity check through Booking.com, not every account holder. Booking.com uses identity verification in some countries, for example to give an account a verified badge, BreachNews explains.

Sulat, citing 01net, says Booking.com warned customers in Germany and that it was not yet known whether French customers were affected. BreachNews says users in Germany and France were among those reported to have received the notice. Booking.com has not published a country list or a number.

### How do I check whether I am affected?

Look for a notice from Booking.com in the email address linked to your account, dated 16 December 2026 or later. If you ever uploaded a passport or ID card and a selfie to Booking.com, assume you may be in scope even before a notice arrives. Do not click links in messages that claim to be the notice; open the Booking.com app or website directly.

## Which vendor was breached: is it AU10TIX?

Booking.com has not named the provider. Cyberattaque.org, which first published the notice, points to AU10TIX and says it found references to AU10TIX document recognition and facial verification modules in a technical inventory of Booking.com's Android app, according to BreachNews and CyberSec Guru.

BreachNews also cites a May 2026 AU10TIX press release, reported by Tech-ish, that named Booking.com among its customers and partners. Sulat notes that AU10TIX's own about page lists customers such as Coinbase, eToro, X, Fiverr, PayU, Payoneer and Saxo Bank, but not Booking.com.

The evidence is circumstantial. Neither Booking.com nor AU10TIX has confirmed that the two incidents are the same, and every source we read says so. Until one of them does, "AU10TIX breach" and "Booking.com breach" should be treated as possibly related events, not one confirmed incident.

## What is AU10TIX and what happened there?

AU10TIX is an Israeli identity verification company. Identity verification, often called KYC (know your customer), is the process where a service checks a government ID and usually a live selfie to confirm a person is who they claim to be.

On 5 December 2026 AU10TIX published a security incident update on its blog. It says it identified unauthorised access to identity verification data on 25 November 2026.

### How did the AU10TIX attacker get in?

AU10TIX says its forensic investigation found the attack started with "legitimate verification links issued through one of our customer accounts." The attacker then exploited a vulnerability in the AU10TIX platform to reach information belonging to a limited number of other customer organisations.

In plain terms, this is a tenant isolation failure. A multi-tenant platform serves many client companies from shared infrastructure, and isolation is what keeps one client's data out of another's reach. Here, access that began inside one client's legitimate workflow crossed into other clients' data.

<figure>
  <img src="/assets/images/experimental/booking-com-data-breach-id-verification-vendor-attack-path.svg" alt="Four-step flow from legitimate verification links to exposed ID data across AU10TIX customers." width="1200" height="675" loading="lazy">
  <figcaption>AU10TIX says the attacker started with real verification links from one customer and used a platform flaw to reach others (data: AU10TIX).</figcaption>
</figure>

AU10TIX has not published the vulnerability class, a CVE or technical indicators. That is why this article describes the path only at the level the company itself does.

### What did AU10TIX say about the fix?

AU10TIX says it fixed the vulnerability within hours of identifying it, that an independent cybersecurity firm completed a forensic investigation, and that its mitigation findings were independently validated. It says there is no ongoing exposure for new verification requests and that it reported the incident to the authorities it is required to notify.

The update does not say how many people or customer organisations were affected, when the access began, or which data fields were taken. It says the affected information "varies by verification" and directs people to the organisation that asked them to verify. It names no customer.

## Timeline: from the vendor flaw to the Booking.com notice

<figure>
  <img src="/assets/images/experimental/booking-com-data-breach-id-verification-vendor-timeline.svg" alt="Timeline from the FXCM exposure window in October to Booking.com notices in December 2026." width="1200" height="675" loading="lazy">
  <figcaption>Three customer notices followed AU10TIX's 5 December update; only Saxo Bank named the vendor (data: AU10TIX, FXBrokerTrust, Sulat, BreachNews).</figcaption>
</figure>

| Date (2026) | Event | Source |
|---|---|---|
| 19 Oct | Start of the exposure window in FXCM's client notice | FXBrokerTrust |
| 25 Nov | AU10TIX identifies unauthorised access and fixes the flaw | AU10TIX |
| 5 Dec | AU10TIX publishes its security incident update | AU10TIX |
| 9 Dec | FXCM warns clients about a breach at an unnamed provider | FXBrokerTrust, Sulat |
| 11 Dec | Saxo Bank tells customers AU10TIX was breached | Sulat, citing Tweakers and De Telegraaf |
| 16 Dec | Booking.com notice appears on Reddit | FrenchBreaches, BreachNews |
| 17 Dec | Booking.com confirms the incident to Cyberattaque.org and 01net | BreachNews, Bernama |

## Who else was hit: FXCM and Saxo Bank

The Booking.com notice is the third public customer notice that fits the AU10TIX pattern. The two earlier ones came from financial firms, and both give more detail than Booking.com has.

### FXCM

Forex broker FXCM told clients that ID document images collected at account opening were exposed at a third-party verification provider between 19 October and 25 November 2026, FXBrokerTrust reported on 9 December. The images showed names, dates of birth, nationalities, document numbers and the machine-readable zone, the coded lines at the bottom of a passport. Verification results and request summaries were also exposed.

FXCM says logins, passwords and trading records were not affected. It reported the matter to the UK Information Commissioner's Office, ended its relationship with the provider and suggested UK clients consider Cifas Protective Registration. FXCM did not name the provider, although FXBrokerTrust notes FXCM and AU10TIX announced a partnership in April 2024.

### Saxo Bank

Saxo Bank told customers on 11 December that AU10TIX was breached on 25 November, Sulat reports, citing Tweakers and De Telegraaf. Data that may have been taken includes ID document copies and photos, names, birth dates and signatures, plus the citizen service number (BSN) for Dutch customers. Saxo informed the Dutch regulators DNB and AFM.

## How does this compare with other vendor breaches?

Booking.com's case fits a pattern this site has tracked through 2026: a large brand discloses that a supplier, not its own systems, lost customer data.

| Incident | Vendor | Data | Vendor named? |
|---|---|---|---|
| Booking.com, Dec 2026 | Unnamed ID verification provider | ID data, selfies, check results | No |
| Saxo Bank, Dec 2026 | AU10TIX | ID copies, photos, signatures, BSN | Yes, per Dutch press |
| FXCM, Dec 2026 | Unnamed provider | ID images, MRZ data, check results | No |
| [Ryanair, Dec 2026](/experimental/ryanair-data-breach-apexx-575000-passengers/) | Apexx, a payment firm | Data on about 575,000 Ryanair and Jet2 passengers | Named in reporting |
| [Flight Centre, Dec 2026](/experimental/flight-centre-data-breach-booking-system/) | Unnamed hotel booking system | About 500,000 names, per the CEO | No |

The difference is the data. Our [Barnes and Noble and Yotpo breakdown](/experimental/barnes-noble-data-breach-yotpo/) showed how one vendor can expose many brands' customers, but most such leaks involve contact details. A passport scan matched to a face photo is far harder to replace.

AU10TIX has been here before in a different way. In June 2024, 404 Media reported that AU10TIX had left administrative credentials exposed for over a year, with links to ID documents, Sulat notes. That was a separate incident.

## Why stolen ID scans and selfies matter

A password can be changed in a minute. A passport number, date of birth and face cannot. FrenchBreaches and BreachNews both make this point: ID copies plus matching photos can be used to try to pass identity checks at banks and crypto exchanges, open accounts, or build fake documents.

That makes the most likely follow-on harm targeted fraud and phishing rather than anything visible on Booking.com itself. A message that quotes your real passport details is far more convincing than a generic scam. No source we read reports misuse of the data so far, CyberSec Guru notes.

## What should Booking.com users do now?

1. Treat the ID document you uploaded as exposed, even if Booking.com only says data "may" have been accessed.
2. Ignore any email, SMS or WhatsApp message asking for a new ID photo, a selfie, a code or a payment, even if it quotes your real details. Open the Booking.com app or site directly instead of using links.
3. Watch bank and card statements for accounts or charges you do not recognise.
4. Use the identity fraud protection available where you live. FXCM pointed UK clients to Cifas Protective Registration, and a credit freeze serves a similar purpose in some countries.
5. If you are in the EU, you can use your GDPR right of access to ask Booking.com what data was involved in your case, as FrenchBreaches suggests.
6. Report a lost or stolen document to the issuing authority only if you have evidence of misuse; replacing a passport does not remove the old scan from circulation.

## What should companies that use KYC vendors do?

The Booking.com data breach is a third-party risk story. Any company that outsources identity verification hands its users' most sensitive documents to someone else.

### Detection

- Ask your verification vendor directly whether you are one of the affected tenants. AU10TIX tells individuals to contact the organisation that requested their check, which means the customer, not the vendor, carries the notification burden.
- Review the vendor's audit logs, if available, for verification sessions or API calls that did not originate from your own integration, and for record access outside your normal traffic patterns.
- Watch for downstream signals: a rise in account takeover attempts, support calls asking to reset verified accounts, or phishing that quotes document details.

### Mitigation

1. Minimise retention: agree contractually that the vendor deletes document images and selfies once the check is complete, and verify it.
2. Require proof of tenant isolation testing in vendor security assessments, since the AU10TIX path crossed from one customer to others.
3. Keep a current inventory of which vendors hold identity data and in which countries, so you can answer "were we affected" in hours, not days.
4. Prepare user notification text in advance that names what was exposed and what users should ignore, so a vendor incident does not leave customers guessing.
5. Where possible, store only the verification result rather than the underlying images.

## Open questions

- Which vendor was breached? Booking.com has not said, and the AU10TIX link rests on app analysis and an older press release.
- How many Booking.com users are affected, and in which countries? No number has been published.
- When did the intrusion begin? AU10TIX gives only the discovery date. FXCM's window starts on 19 October, but it is not confirmed that FXCM's provider is AU10TIX.
- What was the platform vulnerability? AU10TIX has not described it, and there is no CVE.
- Was data copied or only viewed? Booking.com speaks of possible access; Saxo's notice, as reported, says data may have been taken.
- Has any group claimed it? BreachNews reported no public claim at the time of writing.

## The bottom line

The Booking.com data breach is a vendor breach that exposed the hardest kind of data to replace: passport details matched with a face photo. Booking.com has not named the vendor, but the timing and evidence point to AU10TIX's 25 November incident, which also hit Saxo Bank and likely FXCM. If you verified your identity on Booking.com, assume the document is out there and be suspicious of any message that asks you to prove who you are again.

## Sources

- AU10TIX, [Security incident update](https://www.au10tix.com/blog/security-incident-update/), 5 December 2026
- BreachNews, [Booking.com warns passport, ID and selfie data may have been accessed at outside verification provider](https://breachnews.com/breaches/booking-com-identity-verification-provider-data-breach/), 17 December 2026
- Free Malaysia Today (Bernama), [Booking.com warns users of potential identity data exposure following cyberattack](https://www.freemalaysiatoday.com/category/business/2026/12/17/booking-com-warns-users-of-potential-identity-data-exposure-following-cyberattack), 17 December 2026
- FrenchBreaches, [Booking: ID documents exposed after a hack](https://frenchbreaches.com/en/alertes/booking-cyberattack-data-leak-id-documents-mxr7eptktwc49a9h3s), 17 December 2026
- Sulat, [Booking.com warns passport scans and selfies may be exposed](https://news.sulat.com/2026/12/18/booking-id-verification-breach/), 18 December 2026
- CyberSec Guru, [Booking.com data breach: was your passport exposed?](https://thecybersecguru.com/news/booking-com-au10tix-data-breach/), 17 December 2026
- FXBrokerTrust, [FXCM warns of identity theft risk after vendor data breach](https://www.fxbrokertrust.com/insights/fxcm-warns-of-identity-theft-risk-after-vendor-data-breach), 9 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
