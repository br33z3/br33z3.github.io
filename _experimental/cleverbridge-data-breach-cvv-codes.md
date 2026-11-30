---
title: "Cleverbridge Data Breach: Why Were CVV Codes Stored?"
short_title: "Cleverbridge Breach"
description: "The Cleverbridge data breach exposed card numbers and CVV codes, data PCI DSS says must never be kept after approval. What happened and what to do now."
date: 2026-11-30
order: 130
image: /assets/images/experimental/cleverbridge-data-breach-cvv-codes.png
image_alt: "Cleverbridge data breach: stolen card numbers, expiry dates and CVV codes from a software reseller"
tags: [Cleverbridge data breach, payment card security, PCI DSS, CVV, third-party risk, incident response, e-commerce security]
tldr:
  - "Cleverbridge, a merchant of record that sells software and subscriptions for companies such as Red Hat and Veeam, detected unauthorised activity on 4 November 2026 and found that a third party had copied payment card data."
  - "Notification letters seen by BleepingComputer list card numbers, expiry dates and CVV/CVC codes. PCI DSS says CVV codes must not be stored after a payment is authorised, even encrypted."
  - "Cleverbridge says it was not ransomware, that CVV data was involved only in a minority of cases, and has not said how many cards, which merchants or how the attacker got in."
  - "Anyone who got a notice should ask their bank for a new card, because a number, expiry and CVV together are enough for most online fraud. Credit monitoring does not stop that."
faq:
  - q: "What is the Cleverbridge data breach?"
    a: "It is a security incident at Cleverbridge, an e-commerce and subscription platform for software companies. Cleverbridge detected unauthorised activity on 4 November 2026 and later found that a third party had copied payment card data stored on its platform."
  - q: "What data was stolen in the Cleverbridge breach?"
    a: "Notification letters reviewed by BleepingComputer list card numbers, expiry dates and CVV/CVC security codes. The Register reported that a customer email also mentioned contact details, so the sources disagree on whether email, billing address and phone number were included."
  - q: "Why did I get a letter from Cleverbridge when I never shopped there?"
    a: "Cleverbridge acts as a reseller and payment processor for software and SaaS companies, so a purchase from one of those companies may have been processed by Cleverbridge. Its incident page says this is why it holds your data."
  - q: "Is the Cleverbridge notification letter a scam?"
    a: "Cleverbridge says it hired TransUnion's Cyberscout to send notices and that those notices are legitimate. It also says it will never ask for card details, passwords or security codes by email, phone or text, so any message that does is a phishing attempt."
  - q: "Was Cleverbridge hit by ransomware?"
    a: "Cleverbridge says no and that none of its systems were encrypted. It took affected systems offline on 4 November 2026 and says they were back online the same day."
  - q: "Which companies were affected by the Cleverbridge breach?"
    a: "Cleverbridge has not said. News outlets listed clients named on its website, such as Red Hat, SUSE, Tenable, Veeam, Jamf, Sony and Parallels, but none of them has been confirmed as having affected customers."
  - q: "Is it legal to store CVV codes?"
    a: "Not for merchants or processors under PCI DSS. The PCI Security Standards Council says card verification codes may not be kept after a purchase is authorised, even encrypted and even with customer consent. Only card issuers have a narrow exception."
  - q: "What should I do if my card was in the Cleverbridge breach?"
    a: "Call your card issuer and ask for a replacement card, then check recent statements for charges you do not recognise. Enrol in the offered monitoring if you want, but it watches for identity misuse and does not block card fraud."
---

Attackers copied card numbers, expiry dates and the three-digit security codes of people who bought software through Cleverbridge. That last item should not exist anywhere after a payment goes through: card industry rules forbid storing it.

In short: the Cleverbridge data breach is an intrusion, detected on 4 November 2026, at the German-founded reseller that runs online stores for software companies, in which a third party copied stored payment card data, including CVV codes in some cases. Cleverbridge says it was not ransomware, but it has not said how the attacker got in, how many cards were taken, or why CVV codes were reachable at all.

This article covers what Cleverbridge is, what happened and when, why stolen CVV codes are a bigger problem than a normal card leak, how it compares with the 2018 British Airways breach, and what cardholders and merchants should do now.

* TOC
{:toc}

## What is Cleverbridge?

Cleverbridge is an e-commerce and subscription billing platform for software and SaaS companies. It works as a merchant of record, which means it is the legal seller in each transaction: it takes the payment, handles tax and compliance, and passes the revenue to the software vendor.

Its own about page says it has helped software businesses for 20 years, started as a small team in Cologne, now has offices in Chicago, Austin, London, Cologne and Singapore, serves more than 240 countries and territories, and has processed more than $10 billion in revenue.

### Why a merchant of record is a high-value target

A merchant of record sits in the payment path for many brands at once. Its own website lists clients including Red Hat, SUSE, Tenable, Veeam, Jamf, Sony and Parallels, according to BleepingComputer, with The Register adding Plesk and TechRadar naming Dassault Systemes, Dell, Malwarebytes and Corel.

That is why many recipients were confused. They bought a licence from a software brand, not from Cleverbridge, but the card was processed by Cleverbridge. Its incident page answers this directly: a purchase from one of its supported businesses is the reason it holds your data.

Important: no source confirms that customers of any named brand were affected. Cleverbridge has not said which merchants' buyers were hit.

## What happened in the Cleverbridge data breach?

The public record comes from Cleverbridge's incident update page, plus notification letters and emails that BleepingComputer and The Register reviewed.

<figure>
  <img src="/assets/images/experimental/cleverbridge-data-breach-cvv-codes-timeline.svg" alt="Timeline of Cleverbridge incidents from a September 2025 API abuse to the November 2026 card data breach" width="1200" height="675" loading="lazy">
  <figcaption>Sixteen days passed between detection and the first notices, and this was not Cleverbridge's first incident in 14 months. Data: Cleverbridge, BleepingComputer, CyberArts summary of the KVKK notice.</figcaption>
</figure>

### Timeline

| Date | Event | Source |
|---|---|---|
| 4 Nov 2026 | Cleverbridge detects unauthorised activity on its platform and takes affected systems offline | Cleverbridge incident page |
| 4 Nov 2026 | All systems back online the same day | Cleverbridge incident page |
| After 4 Nov | Investigation finds a third party copied data, including payment card data | Cleverbridge incident page |
| 20 Nov 2026 | Notifications begin, sent by TransUnion's Cyberscout | Cleverbridge, BleepingComputer |
| 22-23 Nov 2026 | BleepingComputer, The Register, Help Net Security and Security Affairs report CVV theft | News coverage |

### What did Cleverbridge say?

The incident page describes the copied material as a limited amount of personal data that included a small amount of payment card data. It adds that only in a minority of cases did this include CVV data.

On ransomware, the answer is short: Cleverbridge says none of its systems were encrypted. Asked why people were told on 20 November rather than earlier, it says it notified without undue delay.

It also says it informed data protection authorities, law enforcement, payment card networks and payment partners, according to BleepingComputer. The Register reports it is working with a specialist police cybercrime unit.

### What data was exposed?

The notification letter seen by BleepingComputer lists three fields:

- Full payment card number
- Expiry date
- CVV/CVC security code

That letter says no other personal data, such as name, contact or billing details, was copied. The Register, however, quoted a customer email that listed contact details alongside the card data and reported that email addresses, billing addresses and phone numbers were potentially exposed. It also says Cleverbridge believes account passwords were not taken.

The two reports may describe different letters sent to different people, but neither source says so. Treat the scope of non-card data as unresolved.

<figure>
  <img src="/assets/images/experimental/cleverbridge-data-breach-cvv-codes-numbers.svg" alt="Key Cleverbridge figures: 16 days to notification, over $10 billion processed, 240 markets, zero systems encrypted" width="1200" height="675" loading="lazy">
  <figcaption>A large payment footprint, a quick restore and a slow notice: the figures Cleverbridge has shared. Data: Cleverbridge, Security Affairs.</figcaption>
</figure>

## Why are stolen CVV codes such a big deal?

A CVV (card verification value, also called CVC or CVV2) is the three- or four-digit code printed on a card. Online shops ask for it to prove the buyer holds the physical card. A card number plus expiry plus CVV is, for most online stores, everything a fraudster needs.

### What PCI DSS says about storing CVV

PCI DSS (Payment Card Industry Data Security Standard) is the security rulebook that card brands impose on anyone who stores, processes or transmits card data. It classes the CVV as sensitive authentication data.

The PCI Security Standards Council's FAQ 1280 is blunt. Card verification codes may not be kept after the specific purchase is authorised. That applies to card-on-file and recurring billing too, because those transactions do not need the code. Encryption does not change the answer, and a customer's permission to store it has no validity under the standard. Only card issuers and companies supporting issuing services have an exception.

<figure>
  <img src="/assets/images/experimental/cleverbridge-data-breach-cvv-codes-pci-rule.svg" alt="Card payment flow showing the CVV may exist only until authorisation under PCI DSS rules" width="1200" height="675" loading="lazy">
  <figcaption>Under PCI DSS the CVV lives only until the issuer approves the payment; a subscription platform should keep the number and expiry only. Data: PCI SSC FAQ 1280.</figcaption>
</figure>

### Three ways CVV codes could end up stolen

Cleverbridge has not explained it. BleepingComputer asked whether the data was encrypted and why CVV codes were accessible, and got no response. The Register raised the same three possibilities that any investigator would consider:

1. **Retention after authorisation.** The codes were kept somewhere after payments cleared, for example in a database, a log or a backup. This would be a PCI DSS violation.
2. **Capture during checkout.** The attacker intercepted card data as shoppers typed it in, the technique known as web skimming or Magecart, where injected JavaScript sends form fields to an attacker's server.
3. **Interception during processing.** The data was copied in transit between Cleverbridge's checkout and its payment processors.

The incident page's wording, that a third party copied data stored on the platform, points towards stored data. But "stored" can include temporary files and logs that nobody meant to keep. That is exactly how British Airways leaked card numbers before its 2018 breach, as the comparison below shows.

No source has confirmed any of the three. The vendor Aviatrix published an analysis mapping a skimming scenario to MITRE ATT&CK techniques such as T1190 (exploit public-facing application) and T1056.003 (web portal capture), but it labels this as its own inference, not as evidence from Cleverbridge.

## Who is affected and how do you check?

Anyone who bought software or a subscription from a company that uses Cleverbridge as its checkout could be in scope. The number of affected cards is not public.

### For cardholders

- **Check your inbox and post** for a notice from Cleverbridge or Cyberscout. Cleverbridge's incident page tells affected people to rely on the details in that personal notice.
- **Look at past software receipts.** Because Cleverbridge is the merchant of record, it may appear as the seller on receipts or card statements for software you bought.
- **Ask your bank.** Cleverbridge says it informed the payment card networks, and your issuer can tell you whether your card should be replaced.

### For software vendors that sell through Cleverbridge

Your customers will ask you first, because your brand is what they remember. Ask Cleverbridge for the list of your affected transactions, the date range and whether CVV codes were included for your buyers. Prepare a short support answer before the tickets arrive.

## How does this compare with the British Airways breach?

The closest well-documented case is the 2018 British Airways breach, which also exposed CVV codes and ended in a regulatory fine.

| | Cleverbridge 2026 | British Airways 2018 |
|---|---|---|
| Business | Software merchant of record | Airline booking site |
| Detected by | Cleverbridge itself, 4 Nov 2026 | A third party alerted BA, 5 Sep 2018 |
| Data | Card number, expiry, CVV in some cases | Name, address, card number, CVV |
| How | Not disclosed | Stolen supplier login, then 22 lines of injected JavaScript |
| Scale | Not disclosed | 429,612 people, per the ICO |
| Plaintext card logs | Unknown | Yes, from December 2015, a test feature left on |
| Outcome | Investigation ongoing | GBP 20 million ICO fine, cut from a proposed GBP 183.39 million |

<figure>
  <img src="/assets/images/experimental/cleverbridge-data-breach-cvv-codes-ba-comparison.svg" alt="Bar chart of British Airways 2018 breach card groups by data exposed, including 244,000 with CVV" width="1200" height="675" loading="lazy">
  <figcaption>In the BA case, the ICO split victims by what was lost, and the CVV groups were the largest; Cleverbridge has published no such breakdown yet. Data: ICO figures via Wikipedia.</figcaption>
</figure>

### Lessons from BA that apply here

The BA case shows two separate failures that look alike from outside. One was live skimming on the payment page. The other was card data written in plaintext to logs by a debug feature, about 108,000 cards' worth over a 95-day retention window, according to the ICO. If Cleverbridge's CVV data came from a forgotten log or debug store, it would match the second pattern, not the first.

For other recent cases where one vendor's breach spread to many brands, see our coverage of the [KARTE breach that leaked keys for 754 companies](/experimental/karte-breach-plaid-integration-keys-754-companies/) and the [Nvidia breach claim tied to a third party](/experimental/nvidia-breach-claim-gentlemen-ransomware/).

### Not Cleverbridge's first incident

A summary of a notice published by Turkey's data protection authority (KVKK) describes an earlier Cleverbridge GmbH incident. Per that summary, unauthorised access to the customer database through unusual use of the API happened on 10 September 2025 and was detected on 15 September 2025. It affected 1,235 people and exposed names, email, payment method, the last four card digits and expiry dates, but not full card numbers or CVV codes. Nothing links it to the 2026 breach.

## How do you detect this kind of attack?

Cleverbridge has published no indicators of compromise and no ATT&CK mapping. The checks below are for payment platforms and merchants that want to avoid the same outcome. They come from the general failure modes discussed above, not from Cleverbridge's investigation.

### Find CVV data you should not have

- **Scan data stores for sensitive authentication data.** Run card-data discovery tools across databases, object storage, log pipelines, data warehouses and backups. Look for three- or four-digit fields stored next to card numbers.
- **Check application and debug logs.** Search for request bodies from checkout and payment APIs being logged in full. This is how BA's plaintext card logs happened.
- **Check analytics and session-replay tools** connected to checkout pages, which can record form fields if not masked.

### Watch the checkout page

- **Monitor payment page scripts.** Aviatrix's analysis points to PCI DSS 4.0 requirements 6.4.3 and 11.6.1, which deal with scripts on payment pages and detecting changes to them. Alert on any new or changed script.
- **Use Content Security Policy reports** to catch scripts sending data to unknown domains.
- **Watch outbound traffic** from checkout servers for connections to newly registered or look-alike domains, like the "BAways" domain in the BA case.

### Watch privileged and API access

- **Alert on bulk reads** of payment tables or vault APIs by accounts that normally read single records.
- **Review API keys and service accounts** that can query customer or payment data, given that Cleverbridge's 2025 incident started with unusual API use.

## What should you do now?

### If you are a cardholder

1. **Ask your card issuer for a replacement card.** A number, expiry and CVV together allow online fraud, and monitoring will not stop it, as The Register points out.
2. **Review statements** going back to at least early November 2026 and report anything you do not recognise.
3. **Update the new card** on legitimate subscriptions so renewals do not fail.
4. **Treat follow-up messages with suspicion.** Cleverbridge says it will never ask for card details, passwords or security codes by email, phone or text.
5. **Take the monitoring offer if you want it.** The Register reports 24 months of free credit monitoring; Cleverbridge's page says monitoring is offered where available.

### If you run a payment or subscription platform

1. **Prove you do not store CVV codes** after authorisation, anywhere, including logs, queues and backups. Delete any you find and document it.
2. **Tokenise card data** with your processor so your own systems hold tokens, not card numbers.
3. **Turn on payment page script monitoring** and integrity controls.
4. **Shorten your notification path.** Have letters, call centre scripts and a vendor like Cyberscout ready before an incident, so notice does not take 16 days.
5. **Tell your merchants first.** In a merchant-of-record model, their support teams carry the customer questions.

## What is still unknown?

- **How the attacker got in.** Cleverbridge has given no access route or dwell time.
- **How many cards were taken.** No count has been published, and no US state attorney general filing with a count was found in the sources reviewed.
- **Why CVV codes were accessible.** Cleverbridge did not answer BleepingComputer's or The Register's questions on this.
- **Which merchants' customers were hit.** Lists of client brands in news coverage come from Cleverbridge's marketing pages, not from the incident.
- **Whether contact details were exposed.** BleepingComputer's letter says no; The Register's email says yes.
- **Who did it.** TechRadar reported on 23 November that no group had claimed the attack and that the data had not appeared on the dark web. Some later aggregator posts mention a claim by an extortion group, but this could not be confirmed in a primary source during research for this article.

For context on how unverified leak-site claims often play out, see our analysis of [how many Gentlemen ransomware listings could be verified](/experimental/nvidia-breach-claim-gentlemen-ransomware/).

## The bottom line

The Cleverbridge data breach is a card theft with an awkward detail: CVV codes, which PCI DSS says must be gone the moment a payment is approved. Until Cleverbridge explains how they were reachable, the useful response is simple: if you got a notice, replace the card; if you run payments, go and prove your own systems hold no CVV codes, logs and backups included.

## Sources

- [Cleverbridge: Incident update](https://grow.cleverbridge.com/incident-update)
- [Cleverbridge: About](https://grow.cleverbridge.com/about/)
- [BleepingComputer: Cleverbridge warns hackers stole credit card numbers, CVVs in data breach (22 November 2026)](https://www.bleepingcomputer.com/news/security/cleverbridge-warns-hackers-stole-credit-card-numbers-cvvs-in-data-breach/)
- [The Register: Cleverbridge admits attackers stole customers' credit card and CVV numbers (23 November 2026)](https://www.theregister.com/cyber-crime/2026/11/23/cleverbridge-admits-attackers-stole-customers-credit-card-and-cvv-numbers-yep-you-read-that-right/5311573)
- [Help Net Security: Cleverbridge data breach (23 November 2026)](https://www.helpnetsecurity.com/2026/11/23/cleverbridge-data-breach-card-numbers-cvv/)
- [Security Affairs: Cleverbridge confirms attackers copied payment card data (23 November 2026)](https://securityaffairs.com/203851/data-breach/cleverbridge-confirms-attackers-copied-payment-card-data-from-its-platform.html)
- [TechRadar Pro: Attackers steal credit card numbers, CVVs from Cleverbridge (23 November 2026)](https://www.techradar.com/pro/security/major-hack-sees-attackers-steal-credit-card-numbers-cvvs-from-ecommerce-firm-cleverbridge)
- [Aviatrix: Cleverbridge threat research analysis](https://aviatrix.ai/threat-research-center/cleverbridge-warns-hackers-stole-credit-card-numbers-cvvs-in-data-breach/)
- [PCI Security Standards Council: FAQ 1280 on storing card verification codes](https://www.pcisecuritystandards.org/faq/articles/Frequently_Asked_Question/Can-card-verification-codes-values-be-stored-for-card-on-file-or-recurring-transactions/)
- [CyberArts: Cleverbridge GmbH data breach notification (KVKK, October 2025)](https://www.cyberartspro.com/en/cleverbridge-gmbh-data-breach-notification/)
- [Wikipedia: British Airways data breach](https://en.wikipedia.org/wiki/British_Airways_data_breach)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
