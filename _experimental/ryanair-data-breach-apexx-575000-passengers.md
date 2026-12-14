---
title: "Ryanair Data Breach: One Payment Firm, 575,000 Passengers"
short_title: "Ryanair Breach"
description: "Ryanair data breach: an intruder reached payment firm Apexx's database around 3 December, exposing 500,000 Ryanair and 75,000 Jet2 passengers. What to do."
date: 2026-12-14
order: 390
image: /assets/images/experimental/ryanair-data-breach-apexx-575000-passengers.png
image_alt: "Ryanair data breach summary card showing 575,000 passengers exposed through payment firm Apexx"
tags: [Ryanair data breach, Apexx, Jet2, Wizz Air, third-party risk, airline security, phishing]
tldr:
  - "Ryanair said on 11 December 2026 that a breach at its payment provider Apexx exposed the names, contact details and booking references of about 500,000 passengers. Ryanair says no payment information was taken."
  - "Customer notices say an unauthorised party reached the Apexx database on or around 3 December. Ryanair says its own IT systems were not affected."
  - "Jet2 says about 75,000 customers were caught up, and 23 of them had payment details accessed. Virgin Atlantic puts its count at about 100. Combined, at least 575,000 passengers are affected."
  - "Wizz Air, Premier Inn and Gumtree disclosed incidents the same week. Wizz Air's is described as separate, and sources disagree on whether Premier Inn and Gumtree are linked to Apexx."
faq:
  - q: "What happened in the Ryanair data breach?"
    a: "An unauthorised third party accessed the database of Apexx, a London-based payment provider Ryanair uses, on or around 3 December 2026. Ryanair disclosed on 11 December that names, contact details and booking reference numbers of about 500,000 passengers were exposed."
  - q: "Was my card data stolen in the Ryanair breach?"
    a: "Ryanair says no payment information was compromised for its passengers. Jet2, which was hit through the same provider, says payment details of 23 of its customers were accessed and that it has contacted all 23."
  - q: "What is Apexx?"
    a: "Apexx (written APEXX by the company) is a London-based payments firm that routes card and other payments for airlines and retailers. TEISS names Virgin Atlantic, Jet2, ASOS and TUI among its clients."
  - q: "Are Jet2 and Virgin Atlantic affected by the Apexx breach?"
    a: "Yes. Jet2 says limited personal data of about 75,000 customers was affected, including payment details for 23. Virgin Atlantic says about 100 customers were affected and no payment information was compromised."
  - q: "Is the Wizz Air data breach the same as the Ryanair breach?"
    a: "It is reported as a separate incident. On 10 December 2026 Wizz Air found that an unauthorised party had accessed email addresses and password hashes for wizzair.com accounts. No card details were accessed, and Wizz Air has asked customers to change their passwords."
  - q: "Why can't I change my Ryanair booking online?"
    a: "Ryanair has blocked online changes to names, dates, times and routes on affected bookings, so changes must be made through customer service. TEISS reports that adding bags or reserving seats online still works."
  - q: "Who hacked Apexx?"
    a: "No source has named an attacker, and no group has claimed the attack as of 14 December 2026. Apexx has not said how the intruder got in."
  - q: "What should I do if I got a Ryanair breach email?"
    a: "Expect scam messages that quote your real booking reference. Ryanair says it will never ask for your full card number or security code by email, text or phone. Contact the airline through its app or official website rather than links in a message."
---

Half a million Ryanair passengers had their booking details stolen without anyone touching Ryanair's own systems. The intruder went one step down the supply chain, into the payment firm that sits between airlines and card networks, and came out with data from at least three carriers.

In short: the Ryanair data breach is an intrusion into the database of Apexx, a London-based payment provider, on or around 3 December 2026, which exposed the names, contact details and booking references of about 500,000 Ryanair passengers and about 75,000 Jet2 customers. Ryanair first disclosed it on Friday 11 December 2026, reported that evening by the Irish Examiner and Security Affairs. No attacker has been named, and Apexx has not said how the intruder got in.

* TOC
{:toc}

## What is the Ryanair data breach?

The Ryanair data breach is unauthorised access to customer data held by Apexx (the company writes it APEXX), a third-party payment service provider used by Ryanair and several other airlines. Ryanair says the incident happened within Apexx's systems and did not affect its own IT.

Ryanair's statement lists names, contact details and booking reference numbers for approximately 500,000 passengers. Security Affairs describes the same fields more specifically as names, email addresses, phone numbers and booking references. Ryanair says payment information was not involved.

### What is Apexx?

Apexx is a payments company. The Next Web describes it as a platform that routes card and other payments for airlines and retailers. In practice that makes it a payment orchestration layer: a service that sits between a merchant's checkout and the banks and card processors behind it, deciding where each payment goes.

TEISS names Virgin Atlantic, Jet2, ASOS and TUI among Apexx's clients. Only the airlines have disclosed impact so far.

<figure>
  <img src="/assets/images/experimental/ryanair-data-breach-apexx-575000-passengers-key-figures.svg" alt="Four figures from the Apexx breach: 575,000 passengers, 8 days, 23 cards, no attacker named" width="1200" height="675" loading="lazy">
  <figcaption>More than half a million passengers were exposed, and eight days passed between the intrusion and Ryanair's disclosure. Data: Ryanair and Jet2 statements via TEISS, TTG and Security Affairs.</figcaption>
</figure>

## When did the Apexx breach happen?

Customer notices quoted by TEISS and The Next Web say an unauthorised third party accessed the Apexx database on or around 3 December 2026. Ryanair confirmed the breach publicly eight days later, on Friday 11 December.

Apexx itself has not given a detection date. It said it had recently identified a security incident affecting part of its systems, acted immediately to start its incident response, and that independent security specialists confirmed the incident was contained.

| Date | Event | Source |
|---|---|---|
| ~3 Dec 2026 | Unauthorised access to the Apexx database | Ryanair notices via TEISS |
| 10 Dec 2026 | Wizz Air identifies a separate unauthorised access | The Next Web, Security Affairs |
| 11 Dec 2026 | Ryanair discloses about 500,000 affected passengers | Irish Examiner, Security Affairs |
| 11-12 Dec 2026 | Jet2 (about 75,000) and Virgin Atlantic (about 100) confirm impact | PinkNews, TTG |
| 12 Dec 2026 | Premier Inn and Gumtree report incidents | The Next Web, PinkNews |
| 14 Dec 2026 | Combined total put at 575,000 or more | TTG Media |

<figure>
  <img src="/assets/images/experimental/ryanair-data-breach-apexx-575000-passengers-timeline.svg" alt="Timeline of the Apexx breach from database access on 3 December to disclosures by 14 December" width="1200" height="675" loading="lazy">
  <figcaption>The intrusion came first; the airline disclosures arrived in a cluster a week later. Data: Ryanair notices via TEISS, Irish Examiner and The Next Web.</figcaption>
</figure>

## Which airlines are affected?

Three airlines have tied their disclosures to Apexx: Ryanair, Jet2 and Virgin Atlantic. TTG Media puts the combined total at at least 575,000 passengers, which is Ryanair's 500,000 plus Jet2's 75,000.

### Ryanair

About 500,000 passengers, with names, contact details and booking references exposed. Ryanair says no payment data was taken. It has reported the breach to Ireland's Data Protection Commission, according to TEISS and The Next Web.

### Jet2

Jet2 told the BBC that limited personal data of about 75,000 customers was affected, as relayed by TTG Media. It is the only airline to report card exposure so far: payment details of 23 customers were accessed, and Jet2 says it has contacted all 23. PinkNews reports that Jet2 has informed the UK Information Commissioner's Office. Security Affairs notes it is unclear how those 23 customers' financial details were reached.

### Virgin Atlantic

A Virgin Atlantic spokesperson told the BBC that about 100 customers were affected and no payment information was compromised, according to TTG Media. PinkNews reports that Apexx handles less than one per cent of Virgin Atlantic's transactions, which fits the small count.

<figure>
  <img src="/assets/images/experimental/ryanair-data-breach-apexx-575000-passengers-by-airline.svg" alt="Bar chart comparing customers affected through Apexx at Ryanair, Jet2 and Virgin Atlantic" width="1200" height="675" loading="lazy">
  <figcaption>Ryanair accounts for almost nine in ten of the exposed passengers; Jet2 is the only airline reporting card data. Data: airline statements via TTG Media and PinkNews.</figcaption>
</figure>

## Is the Wizz Air data breach connected?

Wizz Air disclosed its own breach late on the same Friday, and many headlines grouped it with Ryanair's. The details point to a different incident.

On 10 December 2026, Wizz Air found that an unauthorised third party had accessed the email addresses linked to wizzair.com customer accounts and the matching password hashes. A password hash is a one-way scrambled version of a password that a site stores instead of the password itself. No payment card details were accessed, Wizz Air says. The Next Web reports Wizz Air is informing authorities including Hungary's data protection authority, NAIH.

Two things are missing. Wizz Air has not said how many accounts were reached, and, as Security Affairs points out, it has not said which hashing algorithm it used or whether the hashes were salted. That decides how quickly stolen hashes can be cracked. Wizz Air has asked customers to change their passwords.

### What about Premier Inn and Gumtree?

Premier Inn is investigating unauthorised access to customer booking information, with no payment details accessed. Gumtree says some data was copied, including names, contact details and passwords stored in hashed form, according to PinkNews.

Sources disagree on the link. Security Affairs, citing the BBC, says both incidents were linked to the Apexx breach. The Next Web and PinkNews report that Premier Inn said its incident is not linked to Apexx. Until the companies clarify, treat them as unconfirmed.

## How did attackers get into Apexx?

Nobody has said. Apexx declined to share details while its investigation continues, and no source names an entry point, a vulnerability or a stolen credential.

What is known is the response. TEISS reports Ryanair said Apexx has put containment measures and additional firewall protections in place. Apexx says its services continue to operate as normal. Ryanair has stopped routing payments through Apexx until the incident is fully resolved.

That gap matters for defenders reading this. A breach at a payment orchestrator is a textbook third-party incident: the brand customers recognise did nothing wrong in its own network, yet its customers carry the risk. The same shape appears in the [Avant breach through a single vendor login](/experimental/avant-data-breach-11-million-vendor-credentials/) and the [KARTE breach that leaked 754 companies' keys](/experimental/karte-breach-plaid-integration-keys-754-companies/).

## Who is behind the Ryanair breach?

No attacker has been named, and no group has claimed the Apexx breach on a leak site in any source reviewed for this article. Ryanair's statement does not say whether the data has appeared online. Any post linking a specific group to this incident should be treated as speculation until a company or a credible researcher confirms it.

## Why does a booking reference matter?

On its own, a booking reference cannot move money. Combined with a name, email address and phone number, it lets a scammer write a message that looks exactly like one from the airline.

Ryanair's notices warn that stolen details could be used in phishing. Security Affairs advises being suspicious of any message that quotes a booking reference and then asks for payment details. Ryanair says it will never ask for a full card number or security code by email, text or phone.

<figure>
  <img src="/assets/images/experimental/ryanair-data-breach-apexx-575000-passengers-phishing-risk.svg" alt="Four-step flow showing how stolen booking data can be turned into a convincing airline scam" width="1200" height="675" loading="lazy">
  <figcaption>The real risk is a scam that quotes a genuine booking, then asks for card details the airline never requests. Based on warnings from Ryanair, Which? and the NCSC.</figcaption>
</figure>

Ryanair's own restriction is a clue to what it fears. Blocking online changes to names, dates, times and routes stops anyone holding a name and booking reference from altering or hijacking a trip through the website. Passengers can still add bags or reserve seats online, TEISS reports.

## How does it compare with British Airways and easyJet?

UK and Irish travellers have seen airline breaches before. The Apexx case is smaller than easyJet's and less severe than British Airways', but it is the only one of the three where the airline's own systems were not the target.

| | British Airways (2018) | easyJet (2020) | Apexx (2026) |
|---|---|---|---|
| Where the attack happened | BA's network and website | easyJet's systems | Third-party payment provider |
| How | Supplier staff login without MFA, then Magecart card skimming | Not detailed in sources used | Not disclosed |
| People affected | 429,612 (ICO figure) | About 9 million | At least 575,000 |
| Card data | Yes, including CVV for about 244,000 | 2,208 customers | 23 Jet2 customers |
| Time to disclosure | Code found 5 Sep, customers told 6 Sep 2018 | Learned late January, public May 2020 | About 8 days |
| Outcome | Â£20 million ICO fine (October 2020) | ICO probe de-prioritised (2023) | Investigations open |

Magecart is a name for groups that inject card-skimming JavaScript into checkout pages. In BA's case, 22 lines of code sent card data to a look-alike domain for about 11 days in August 2018, and the initial access came through a Swissport employee's credentials, which had no multi-factor authentication.

The lesson that carries over is the supplier angle. BA's attackers started with a supplier's login; Apexx is the supplier. Airlines depend on a web of payment, booking and ground-handling partners, and each one holds a copy of passenger data.

## Who is affected and how do you check?

If you booked with Ryanair, Jet2 or Virgin Atlantic and paid through a route that used Apexx, you may be affected. The airlines are emailing affected customers directly. Ryanair's notice is the reliable signal; a news article is not.

Signs you are in scope:

- You received a breach notice from Ryanair, Jet2 or Virgin Atlantic in December 2026.
- You cannot change the name, date or route on a Ryanair booking online and are told to contact customer service.
- For Jet2, you were contacted individually about payment details, which applies to 23 people.

Wizz Air and Gumtree users should change their passwords regardless, because both confirmed password hashes were taken.

## What should passengers do now?

1. **Treat booking-related messages as suspect.** Do not click links in unexpected emails, texts or social media messages about refunds, changes or fees. Open the airline app or type the website address yourself.
2. **Never give card details to an inbound contact.** Ryanair says it never asks for a full card number or security code by email, text or phone.
3. **Change reused passwords.** Wizz Air and Gumtree customers should change their passwords there and anywhere else the same password is used.
4. **Watch your bank and card statements.** Which? Travel editor Rory Boland advised keeping a close eye on bank accounts and credit reports, as the Irish Examiner reported.
5. **Report scams.** The NCSC advises forwarding suspicious texts to 7726, reporting suspicious emails to its Suspicious Email Reporting Service, and telling your bank and Report Fraud if you lose money, as PinkNews relays.

## What should businesses using payment providers do?

The defensive lesson is for every merchant that hands customer data to a payment or booking partner. The sources publish no indicators of compromise or MITRE ATT&CK techniques for this intrusion, so detection here means watching your supplier and your customers, not hunting in your own logs.

### Detection

- **Supplier alerts:** confirm your payment providers are contractually required to notify you of incidents quickly, and test that the contact path works.
- **Customer-facing signals:** a spike in support calls about suspicious messages that quote real booking references is often the first visible sign of a third-party leak.
- **Booking change patterns:** watch for bursts of name, date or route changes from new devices or IP ranges, the abuse Ryanair's restriction is designed to block.
- **Brand look-alike domains:** monitor new domains and sender addresses that imitate your brand, since phishing follows exposure.

### Mitigation, in priority order

1. Minimise what the provider stores. A payment router needs payment data; ask whether it also needs full contact details and booking references.
2. Be ready to cut over. Ryanair could stop routing payments through Apexx; make sure you can do the same without taking checkout offline.
3. Add step-up checks on high-risk booking changes, such as a code sent to the original email address.
4. Pre-write a customer warning that tells people exactly what you will and will not ask for.
5. Review supplier access controls, including multi-factor authentication on all admin accounts, the gap behind the BA breach.

For more on how supplier compromises spread, see the [Optimizely supply chain attack that reached 178 brands](/experimental/optimjack-optimizely-supply-chain-attack/).

## What is still unknown?

- **Entry point.** Apexx has not said how the intruder got in.
- **Full client list.** ASOS and TUI are named as Apexx clients by TEISS, but neither has disclosed impact. It is not known whether other merchants were affected.
- **Jet2 card exposure.** Why 23 Jet2 customers had payment details accessed while Ryanair says none of its passengers did has not been explained.
- **Premier Inn and Gumtree.** Sources disagree on whether these incidents are linked to Apexx.
- **Wizz Air scale.** No account count and no hashing details.
- **Data leaks.** No source says the stolen data has been published or offered for sale.

## The bottom line

The Ryanair data breach did not happen at Ryanair: an intruder reached payment firm Apexx around 3 December and walked out with booking data on at least 575,000 passengers across three airlines. The direct damage is limited, with card data confirmed for only 23 Jet2 customers, but every exposed booking reference is raw material for a convincing scam. Passengers should distrust any message that quotes their booking, and businesses should ask how much of their customers' data their payment partners really need to keep.

## Sources

- [Irish Examiner: Personal details of 500,000 Ryanair passengers exposed in breach](https://www.irishexaminer.com/news/arid-41949574.html)
- [Security Affairs: Ryanair confirms 500,000 passengers exposed in breach at payment firm Apexx](https://securityaffairs.com/205313/data-breach/ryanair-confirms-500000-passengers-exposed-in-breach-at-payment-firm-apexx.html)
- [Security Affairs: Ryanair wasn't alone, Wizz Air and Jet2 confirm data breaches](https://securityaffairs.com/205338/data-breach/ryanair-wasnt-alone-wizz-air-and-jet2-confirm-data-breaches.html)
- [The Next Web: Apexx breach exposes 575,000 Ryanair and Jet2 passengers; Wizz Air also hit](https://thenextweb.com/news/apexx-breach-exposes-575000-ryanair-and-jet2-passengers-wizz-air-also-hit)
- [TEISS: Ryanair suspends APEXX payments after data breach hits 500,000 passengers](https://www.teiss.co.uk/news/ryanair-suspends-apexx-payments-after-data-breach-hits-500000-passengers-18621)
- [TTG Media: Jet2, Ryanair, Wizz Air and Virgin Atlantic customers hit by data breach](https://ttgmedia.com/travel-industry-news/jet2-ryanair-wizz-air-virgin-atlantic-customers-hit-data-breach)
- [PinkNews: Ryanair data breach, what customers need to know](https://www.thepinknews.com/2026/12/12/ryanair-data-breach-2026/)
- [Wikipedia: British Airways data breach](https://en.wikipedia.org/wiki/British_Airways_data_breach)
- [Wikipedia: EasyJet data breach](https://en.wikipedia.org/wiki/EasyJet_data_breach)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
