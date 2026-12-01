---
title: "Bazaarvoice Data Breach: 8 Days Inside, 5 Weeks to Tell dm"
short_title: "Bazaarvoice Breach"
description: "The Bazaarvoice data breach exposed dm and Noel Leeming shoppers' names, emails and order values. Attackers were in for 8 days; retailers heard 5 weeks later."
date: 2026-12-01
order: 190
image: /assets/images/experimental/bazaarvoice-data-breach-dm-noel-leeming.png
image_alt: "Bazaarvoice data breach summary card showing a review vendor compromise affecting dm and Noel Leeming shoppers"
tags: [Bazaarvoice data breach, dm, Noel Leeming, third-party risk, supply chain attack, phishing, retail security]
tldr:
  - "Attackers accessed systems at Bazaarvoice, the Texas-based product review platform, between 15 and 22 October 2026, according to German drugstore chain dm."
  - "dm says it learned of the incident around the night of 28 November. Exposed data includes names, email addresses, order numbers and order values; passwords and payment data were not affected."
  - "New Zealand retailer Noel Leeming says its affected customers also lost a partial IP address, and that shoppers who never wrote a review were affected too."
  - "Bazaarvoice had published no statement as of 1 December, no victim count exists, and no group has claimed the attack. The practical risk now is phishing that quotes real orders."
faq:
  - q: "What happened in the Bazaarvoice data breach?"
    a: "Unauthorised parties accessed data stored at Bazaarvoice, a product review and ratings platform, between 15 and 22 October 2026. Retailers that send order data to Bazaarvoice, including dm and Noel Leeming, began notifying customers on 29 and 30 November."
  - q: "Which companies are affected by the Bazaarvoice breach?"
    a: "As of 1 December 2026 only dm (Germany, Austria, the Czech Republic and other dm subsidiaries) and Noel Leeming (New Zealand) had publicly confirmed impact. dm says Bazaarvoice told it that numerous retailers and brands worldwide were hit, but none had been named."
  - q: "What data was stolen from dm customers?"
    a: "dm says the data includes first names, email addresses, order numbers and order values. Customers in Austria and the Czech Republic also had last names exposed. dm says passwords, payment data and the products ordered were not affected."
  - q: "Was my credit card stolen in the Bazaarvoice breach?"
    a: "Both dm and Noel Leeming say payment details and passwords were not taken. Noel Leeming adds that phone numbers and delivery addresses were not taken either."
  - q: "I never wrote a review. Can I still be affected?"
    a: "Yes. Noel Leeming says customers did not need to have written a review to be affected, because retailers pass order details to Bazaarvoice so it can email shoppers and ask for reviews."
  - q: "Who hacked Bazaarvoice?"
    a: "No one knows publicly. No ransomware or extortion group had claimed the attack in the sources reviewed, and neither Bazaarvoice nor the retailers have described how the attackers got in."
  - q: "How many people are affected by the Bazaarvoice breach?"
    a: "There is no published figure. dm and Noel Leeming have not given counts, and Bazaarvoice has not commented publicly. BleepingComputer notes Bazaarvoice serves more than 13,000 brands and retailers, but that is its client base, not a victim count."
  - q: "What should affected customers do?"
    a: "Treat emails about orders, refunds or reviews with extra caution, go to the retailer's site directly instead of clicking links, and never send passwords or card details by email. Both dm and Noel Leeming say they never ask for those by email."
---

The attackers were inside Bazaarvoice for eight days in October. The retailers whose shoppers they exposed found out at the end of November, more than five weeks later, and the review platform itself still had not said a word in public on 1 December.

In short: the Bazaarvoice data breach is a third-party incident in which unknown attackers accessed customer order data held by Bazaarvoice, a US product review platform, between 15 and 22 October 2026. German drugstore chain dm and New Zealand electronics retailer Noel Leeming have confirmed their shoppers' names, email addresses, order numbers and order values were exposed. Payment data and passwords were not.

This article covers what is known, who is affected, why shoppers who never wrote a review are in scope, how it compares with other recent vendor breaches, and what retailers and customers should do now.

* TOC
{:toc}

## What happened in the Bazaarvoice data breach?

Bazaarvoice, an Austin, Texas company that collects and displays product reviews for retailers and brands, suffered unauthorised access to its systems between 15 and 22 October 2026. That window comes from dm's own notice, as reported by BleepingComputer, Help Net Security and teiss.

dm says it learned of the incident on the night of 28 November. BreachNews places the notification in the night of 27 to 28 November. dm published a press release on 29 November and began emailing affected customers in each country.

Noel Leeming followed on Monday 30 November with a notice and direct emails to customers, according to BreachNews and Cyber Daily. Its notice described a security breach at a global retail service provider affecting customer information from retailers around the world.

### What Bazaarvoice has said so far

Nothing directly. BleepingComputer says Bazaarvoice had published no announcement and did not answer a request for comment before publication. Cyber Daily wrote on 1 December that the company had not released a public statement, and that its Australian office could not confirm whether any local retailers were affected.

Everything attributed to Bazaarvoice comes second hand through dm and Noel Leeming. According to dm, Bazaarvoice blocked the attackers' access immediately, is investigating with outside cybersecurity specialists, and reported that numerous retailers and brands worldwide were also hit.

<figure>
  <img src="/assets/images/experimental/bazaarvoice-data-breach-dm-noel-leeming-timeline.svg" alt="Timeline of the Bazaarvoice breach from first access on 15 October to retailer notices in late November." width="1200" height="675" loading="lazy">
  <figcaption>The access window closed on 22 October; retailers were told more than five weeks later. Data: dm via BleepingComputer, BreachNews, Help Net Security.</figcaption>
</figure>

## What is Bazaarvoice and why did it hold order data?

Bazaarvoice runs ratings and reviews, user-generated content and related analytics for retailer and brand websites. BleepingComputer describes its client base as more than 13,000 brands and retailers, including Walmart, ASDA and L'Oreal. Those names are clients, not confirmed victims.

The reason a review platform holds order data is simple. BreachNews explains that retailers pass order details to the platform so it can email shoppers after a purchase and ask them to review what they bought. That is why Noel Leeming stresses that customers did not need to have written a review to be affected.

### What is a third-party breach?

A third-party breach is one where attackers compromise a supplier rather than the company the customer dealt with. The shopper bought from dm, but a copy of their order data sat with a vendor they may never have heard of.

### Why a review vendor is an attractive target

A single vendor that receives order feeds from thousands of shops concentrates data from all of them. It also holds exactly the fields a fraudster needs to write a believable email: a real name, a real order number and the real amount paid.

<figure>
  <img src="/assets/images/experimental/bazaarvoice-data-breach-dm-noel-leeming-data-flow.svg" alt="Diagram of how online order data flows from a retailer to a review vendor and becomes a phishing risk." width="1200" height="675" loading="lazy">
  <figcaption>Order data is shared with the review vendor for post-purchase emails, so every online shopper can be in scope, reviewer or not. Data: BreachNews, Help Net Security, Noel Leeming notice.</figcaption>
</figure>

## Which retailers and customers are affected?

As of 1 December 2026, two retailers had publicly confirmed impact: dm and Noel Leeming. BreachNews says they are the only companies to have done so. dm says the incident also reaches customers of its subsidiaries outside Germany, and press reports name Austria and the Czech Republic. BreachNews notes dm runs more than 4,000 stores in 14 countries.

Cyber Daily reported that BuiltWith counts more than 700 Australian websites using Bazaarvoice in some way, and named clients such as Myer, Officeworks, Country Road, Suncorp and Cotton On. No Australian retailer had confirmed being affected.

### What data was exposed for each retailer?

| Retailer | Region | Exposed | Not exposed |
|---|---|---|---|
| dm | Germany | First names, email addresses, order numbers, order values | Passwords, payment data, products ordered |
| dm | Austria, Czech Republic | As Germany, plus last names | Passwords, payment data |
| Noel Leeming | New Zealand | Names, email addresses, order numbers, amounts paid, partial IP address | Payment details, passwords, phone numbers, delivery addresses |

Sources disagree slightly on the German data. BleepingComputer and teiss say only first names were exposed in Germany, while ComputerBase lists first names alongside email addresses, order numbers and order values. All agree that last names were added for Austria and the Czech Republic.

Noel Leeming says the partial IP address can indicate the city or region a customer ordered from, but not their exact address.

### How many people are affected?

Nobody has said. Neither dm nor Noel Leeming published a count, and BleepingComputer notes it is unclear how many Bazaarvoice clients the incident touches.

<figure>
  <img src="/assets/images/experimental/bazaarvoice-data-breach-dm-noel-leeming-key-numbers.svg" alt="Four headline numbers from the Bazaarvoice data breach, including access days and notification delay." width="1200" height="675" loading="lazy">
  <figcaption>The client base is large, but there is still no public count of affected shoppers. Data: dm, BleepingComputer, BreachNews, Cyber Daily.</figcaption>
</figure>

## How did the attackers get in?

That is unknown. None of the sources describe an entry point, a vulnerability or stolen credentials. BreachNews lists the entry method as unknown, along with the number of affected retailers, the total number of shoppers and the reason notice took more than five weeks.

No ransomware or extortion group had claimed the attack when BreachNews published on 30 November. One aggregator, TechNewsReel, dated the incident to February 2024 and named an actor, but that conflicts with every other source and with dm's own notice, so this article does not rely on it.

## How did dm and Noel Leeming respond?

The two retailers took different first steps, which is useful for any company that shares data with a vendor.

### dm

- Said its own systems were not attacked.
- Asked Bazaarvoice for a full account of the incident.
- Notified the responsible data protection authority, according to ComputerBase and BreachNews.
- Emailed affected customers directly in each country.
- Said it has no concrete evidence of misuse so far.
- Said it is considering a criminal complaint.

### Noel Leeming

- Stopped sharing customer information with Bazaarvoice.
- Is investigating with Bazaarvoice.
- Contacted affected customers directly.
- Is notifying New Zealand's Office of the Privacy Commissioner.

Cutting the data feed is the notable move. It is the only step in either response that reduces future exposure rather than reporting on past exposure.

## How does it compare with other recent vendor breaches?

November 2026 brought a run of incidents where the victim's own network was untouched and the damage came through a supplier. The Bazaarvoice case is the lightest of these on data, but the slowest to reach customers.

| Incident | Vendor role | What leaked or happened | Status of vendor disclosure |
|---|---|---|---|
| Bazaarvoice (Oct 2026, disclosed late Nov) | Product reviews | Names, emails, order numbers and values | No public statement as of 1 Dec |
| [KARTE breach at PLAID](/experimental/karte-breach-plaid-integration-keys-754-companies/) (13 Nov) | Customer experience platform | Integration keys of 754 companies, plus customer data | Vendor published detailed results |
| [Flight Centre breach](/experimental/flight-centre-data-breach-booking-system/) (disclosed 26 Nov) | Hotel booking system | About 500,000 names per the CEO, some passport data | Vendor not named |
| [Optimizely supply chain attack](/experimental/optimjack-optimizely-supply-chain-attack/) (16 Nov) | A/B testing scripts | Malicious JavaScript on 178 organisations' sites | Vendor confirmed and explained cause |

### What sets this one apart

The data is limited, with no passwords, cards, addresses or phone numbers. But it is high-quality phishing material, because it links a real person to a real purchase and a real amount. And the gap between the end of access and the first customer notice is longer than in any of the cases above.

## Is this a serious breach?

It is moderate, and the honest answer is that the stolen fields alone cannot empty a bank account. BreachNews rates it medium severity.

The catch is what the data enables. An email that says "your order 4417-xx for 63.90 euros needs a payment update" and uses your real first name is far more convincing than a generic lure. dm and Noel Leeming both warn about exactly this, and both say they never ask for passwords or payment data by email. We saw the same pattern with fake service notices in the [Microsoft 365 outage phishing lure](/experimental/microsoft-365-outage-phishing-held-messages-lure/): real context is what makes a phish work.

## How do you detect follow-on phishing from this breach?

There are no published indicators of compromise or MITRE ATT&CK mappings for this incident, because nobody has described the intrusion. Detection for defenders therefore focuses on the downstream abuse.

### For retailers and brands that use Bazaarvoice

- Mail gateway logs: inbound messages that reference your brand plus order numbers or order values, sent from domains other than yours or your known vendors.
- Customer service tickets: a rise in customers reporting order, refund or review emails they did not expect. Tag and count them from 29 November onwards.
- Lookalike domains: new registrations that combine your brand with words such as order, review, refund or rating.
- DMARC aggregate reports: spoofing attempts against your own sending domains.
- Vendor access logs: any API keys, SFTP accounts or feed credentials you issued to Bazaarvoice, and what they accessed from 15 October onwards.

### For shoppers

- Check that the sender domain is the retailer's real domain, not just the display name.
- Be wary of any message that asks you to "confirm" payment for an order you already paid.
- Log in by typing the retailer's address, not by clicking a link in the email.

## What should defenders do now?

These steps are ordered by how quickly they cut risk.

1. **Find out if you are a Bazaarvoice client and what you send.** Check contracts and integrations for order feeds, post-purchase email programmes and data exports. Do not wait for the vendor to contact you.
2. **Ask Bazaarvoice directly, in writing, whether your data was in scope** and for which date range. dm and Noel Leeming both had to request details.
3. **Rotate any credential you issued to the vendor.** API keys, feed tokens and SFTP accounts should be replaced even if the vendor has not said they were exposed. The [KARTE breach](/experimental/karte-breach-plaid-integration-keys-754-companies/) showed how leaked integration keys can outlast the incident.
4. **Warn customers before the phishing arrives.** A short notice that you never ask for passwords or card details by email is cheap and effective.
5. **Minimise the feed.** A review request needs an email address and a product ID. Ask whether the vendor needs order values, full names or IP data at all, and cut what it does not need.
6. **Write notification deadlines into vendor contracts.** A 37-day gap between the end of access and the client's first notice is a contract problem as much as a security one.
7. **Check your regulator duties.** dm notified its data protection authority and Noel Leeming notified the Privacy Commissioner; your own obligations may apply even though your systems were not breached.

## What is still unknown?

- **How the attackers got in.** No vulnerability, credential theft or other method has been reported.
- **Who did it.** No group has claimed the attack in the sources reviewed.
- **How many retailers and shoppers are affected.** Only two retailers have confirmed, and no counts exist.
- **Why notice took so long.** BreachNews raises this question; nobody has answered it.
- **Whether the data has been sold or published.** dm says it has no concrete evidence of misuse.
- **The exact notification date.** dm sources say the night of 28 November; BreachNews says the night of 27 to 28 November.

Expect more retailers to come forward. dm's account says Bazaarvoice told it numerous retailers and brands worldwide were hit, and Bazaarvoice serves thousands of sites in the US, UK, Europe and Australia.

## The bottom line

The Bazaarvoice data breach did not take passwords or cards, but it took the details that make a phishing email look real, and it took retailers more than five weeks to find out. If you send order data to a review vendor, assume you are in scope until told otherwise, rotate the credentials you gave it, and trim the feed to what a review request actually needs.

## Sources

- [BleepingComputer: German drugstore dm discloses Bazaarvoice customer data breach](https://www.bleepingcomputer.com/news/security/german-drugstore-dm-discloses-bazaarvoice-customer-data-breach/)
- [Help Net Security: Hackers grab dm shoppers' personal data through Bazaarvoice breach](https://www.helpnetsecurity.com/2026/12/01/bazaarvoice-data-breach-dm/)
- [teiss: Bazaarvoice breach exposes dm customer data in Germany, Austria and Czech Republic](https://www.teiss.co.uk/news/bazaarvoice-breach-exposes-dm-customer-data-in-germany-austria-and-czech-republic-18555)
- [Cyber Daily: Bazaarvoice hack, review platform used by hundreds of Australian retailers](https://www.cyberdaily.au/security/14513-bazaarvoice-hack-review-platform-used-by-hundreds-of-australian-retailers-discloses-global-data-breach)
- [ComputerBase: Drogeriekette DM warnt nach Zugriff auf Bestelldaten (German)](https://www.computerbase.de/news/apps/hackerangriff-drogeriekette-dm-warnt-vor-phishing-nach-zugriff-auf-bestelldaten.100595/)
- [BreachNews: Bazaarvoice breach exposes dm and Noel Leeming customer order data](https://breachnews.com/breaches/bazaarvoice-data-breach-dm-noel-leeming-customers/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
