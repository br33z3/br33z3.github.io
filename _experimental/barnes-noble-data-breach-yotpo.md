---
title: "Barnes & Noble Data Breach: Yotpo Hack Hits 9 Brands"
short_title: "Barnes & Noble Breach"
description: "The Barnes & Noble data breach came through review vendor Yotpo: names, contacts and order details were taken. 9 brands are named so far. What to do now."
date: 2026-12-15
order: 418
image: /assets/images/experimental/barnes-noble-data-breach-yotpo.png
image_alt: "Barnes & Noble data breach through review and loyalty vendor Yotpo, December 2026"
tags: [Barnes & Noble data breach, Yotpo breach, Paper Source, Lumene, third-party risk, phishing, ecommerce security]
tldr:
  - "Barnes & Noble told customers on 14 December 2026 that Yotpo, the vendor behind reviews and ratings on bn.com and papersource.com, suffered a data breach exposing names, email addresses, some phone numbers and order details. Payment data was not involved."
  - "Yotpo first warned its merchants on 10 December that a third party claimed access to Yotpo data. Its investigation, with incident response firm Code Blue, confirmed the access, and Yotpo said on 14 December that the access is contained."
  - "At least nine brands have been named in notices or reporting: Barnes & Noble, Paper Source, Filter by Molly-Mae, Lumene, Suomalainen Kirjakauppa, Ruohonjuuri, Novita, Naturo and TeamM8."
  - "No attacker has been named and the entry point is not public. The main risk to shoppers is phishing that quotes real orders; merchants should rotate their Yotpo API keys."
faq:
  - q: "What happened in the Barnes & Noble data breach?"
    a: "Yotpo, the third-party provider that runs reviews and ratings on bn.com and papersource.com, told Barnes & Noble it had suffered a data breach. Barnes & Noble notified customers on 14 December 2026 that names, email addresses, phone numbers and order details may have been exposed."
  - q: "Was my credit card stolen in the Barnes & Noble breach?"
    a: "Barnes & Noble says payment information was not compromised. Yotpo describes the data as shopper names, email addresses, phone numbers and order and product details, depending on the merchant."
  - q: "What is Yotpo?"
    a: "Yotpo is an Israeli ecommerce marketing company that provides product reviews, user-generated content, and loyalty and referral programs to online stores. To do that it receives order data from the merchants that use it."
  - q: "Which companies are affected by the Yotpo breach?"
    a: "Named so far are Barnes & Noble, Paper Source, Filter by Molly-Mae, Lumene, Suomalainen Kirjakauppa, Ruohonjuuri, Novita, Naturo and TeamM8. Yotpo says it notified every affected merchant directly on 12 December, so more brands may disclose."
  - q: "Who hacked Yotpo?"
    a: "Nobody has said. Yotpo describes only an unauthorized third party, and as of 15 December 2026 no extortion group had publicly claimed the attack. Any name circulating online is speculation."
  - q: "Is the Barnes & Noble email about the Yotpo breach real?"
    a: "Barnes & Noble did send breach notices on 14 December, but scammers may copy them. The company says it never asks for passwords or payment details by email or text. Go to bn.com directly or call customer service instead of using links in a message."
  - q: "What should Yotpo merchants do after the breach?"
    a: "Yotpo recommends that all customers rotate their Yotpo API secret and Loyalty API key, check for the 12 December report if they were affected, and forward any message from the attacker to security@yotpo.com without replying or clicking links."
  - q: "Why was the Yotpo reviews app removed from the Shopify App Store?"
    a: "Shopify agency Netalico found the Yotpo Product Reviews listing unavailable on 11 December 2026, while the Loyalty Rewards listing was still live. Neither Yotpo nor Shopify has explained why. Existing installs kept working."
---

Barnes & Noble's own systems were not the ones breached. The names, phone numbers and order details of its online shoppers were taken from Yotpo, the company that runs the star ratings and reviews on bn.com, and Barnes & Noble is only one of at least nine brands now sending the same warning.

In short: the Barnes & Noble data breach is a breach at Yotpo, an Israeli ecommerce reviews and loyalty provider, in which an unauthorized third party downloaded data from a Yotpo internal system. Yotpo first warned merchants on 10 December 2026, and Barnes & Noble notified customers on 14 December, as first reported that day by NBC Chicago. Payment data was not involved, no attacker has been named, and Yotpo has not said how the intruder got in.

* TOC
{:toc}

## What is the Barnes & Noble data breach?

The Barnes & Noble data breach is the exposure of customer data held by Yotpo, a third-party service provider. Barnes & Noble told customers that the provider responsible for reviews and ratings on bn.com and papersource.com had informed it of a data breach.

According to the Barnes & Noble notice quoted by NBC Chicago and Calcalist, the affected data includes first and last names, email addresses, phone numbers in some cases, and order details. The company says payment information was not compromised.

That combination matters more than it looks. A list of real names with real purchases is exactly what a scammer needs to write a believable message, which is why Barnes & Noble's notice spends most of its length on phishing.

### What is Yotpo?

Yotpo is an Israeli ecommerce marketing platform, as Calcalist describes it. It sells product reviews and user-generated content, loyalty and referral programs, and related tools to online stores. Its notice is signed by Tomer Tagrin, CEO and co-founder.

To ask a shopper for a review after a purchase, or to credit loyalty points, Yotpo needs the order: who bought what, and how to reach them. Merchants send that data to Yotpo through integrations and API keys. That is the data that was taken.

<figure>
  <img src="/assets/images/experimental/barnes-noble-data-breach-yotpo-key-figures.svg" alt="Four figures from the Yotpo breach: 9 brands, 4 days, 15 percent of TeamM8 customers, no attacker" width="1200" height="675" loading="lazy">
  <figcaption>Nine brands have been named and nobody has claimed the attack, four days after Yotpo's first warning. Data: Yotpo, Calcalist, Gay Sydney Daily.</figcaption>
</figure>

## When did the Yotpo breach happen?

Yotpo has not said when the intrusion started. What is public is when the company learned about it and what it told merchants afterwards.

In its first message to clients, quoted by Calcalist, Yotpo said it had become aware "earlier today" that a third party claimed to have accessed Yotpo data from an internal system. Yotpo's notice dates that message to 10 December 2026. In other words, Yotpo learned about the breach from the attacker's own claim, not from its own detection.

| Date | Event | Source |
|---|---|---|
| 10 Dec 2026 | Yotpo tells merchants a third party claims access to its data | Yotpo notice, Calcalist |
| 11 Dec 2026 | Yotpo Product Reviews listing unavailable on the Shopify App Store | Netalico |
| 12 Dec 2026 | Yotpo sends affected merchants a report and shopper list | Yotpo notice |
| 13 Dec 2026 | Yotpo confirms data was accessed and downloaded | Lumene notice |
| 14 Dec 2026 | Yotpo says access is contained; Barnes & Noble, Lumene, Naturo and TeamM8 notify customers | Yotpo, NBC Chicago, Lumene, Naturo, Gay Sydney Daily |
| 15 Dec 2026 | Calcalist reports Finnish and UK brands also affected | Calcalist |

The dates do not line up perfectly. Naturo, a UK pet food brand, says Yotpo first contacted it on 12 December, while Yotpo says it informed customers on 10 December. The likely explanation is that the first message went to all merchants and the specific reports followed later, but no source states that directly.

<figure>
  <img src="/assets/images/experimental/barnes-noble-data-breach-yotpo-timeline.svg" alt="Timeline of the Yotpo breach from the 10 December claim to customer notices on 14 December" width="1200" height="675" loading="lazy">
  <figcaption>Four days passed between Yotpo's first warning and the first shopper notices from Barnes & Noble and others. Data: Yotpo notice, Netalico, Lumene, Naturo, NBC Chicago.</figcaption>
</figure>

## How did the Yotpo breach work?

The technical entry point has not been disclosed. Yotpo's notice says only that a third party obtained unauthorized access to Yotpo data and that it "disabled the affected access", which suggests a specific credential, key or account was used, but Yotpo does not say which.

What the sources do describe is the shape of the attack, which is a classic third-party breach: one vendor holds data from many merchants, so one intrusion reaches all of them.

### Step by step, at a conceptual level

1. A shopper places an order on bn.com, lumene.com or another store that uses Yotpo.
2. The store passes order data to Yotpo so it can request reviews or credit loyalty points.
3. Yotpo stores that data in an internal system.
4. An unauthorized third party gains access to that system and downloads data. Lumene says Yotpo confirmed this on 13 December.
5. The attacker contacts merchants directly. Yotpo says some merchants received messages from the third party.
6. The stolen order data can now be used for targeted phishing against shoppers.

<figure>
  <img src="/assets/images/experimental/barnes-noble-data-breach-yotpo-data-path.svg" alt="Flow diagram showing shopper order data moving from store to Yotpo and then to an attacker" width="1200" height="675" loading="lazy">
  <figcaption>The shopper never dealt with Yotpo directly, yet their order data sat in Yotpo's system. Data: Yotpo, Barnes &amp; Noble via NBC Chicago, Lumene.</figcaption>
</figure>

### Was this an extortion attempt?

The pattern looks like one, but nobody has said so. The attacker announced the access to Yotpo and then messaged merchants, which is how data extortion groups usually apply pressure. As of 15 December, ATLABYTE reported that no extortion group had publicly claimed the attack, and Yotpo has not described any demand.

### What data was taken?

Yotpo says the data relates to orders placed with merchants that use it and may include, depending on the merchant, shopper names, email addresses, phone numbers, and order and product details.

The brand notices narrow this down differently:

| Brand | Data named in its notice | Payment data | Source |
|---|---|---|---|
| Barnes & Noble, Paper Source | Names, emails, some phone numbers, order details | Not compromised | NBC Chicago, Calcalist |
| Lumene | Names, emails, some phone numbers | Not included, per Yotpo | Lumene notice |
| Naturo | Names, emails, phone numbers | Not identified so far | Naturo notice |
| TeamM8 | Names, emails, some phone numbers | Not included | Gay Sydney Daily |

Lumene's notice adds that, according to Yotpo, purchase history was not in its customers' data, while Barnes & Noble says order details were. The difference probably reflects what each store shared with Yotpo, which Yotpo's own wording ("depending on the merchant") supports.

## Who is affected by the Yotpo breach?

At least nine brands have been named in notices or press reports so far:

- **United States:** Barnes & Noble and Paper Source, whose reviews both run on Yotpo.
- **United Kingdom and Ireland:** fashion brand Filter by Molly-Mae (named by Calcalist) and pet food maker Naturo.
- **Finland:** cosmetics maker Lumene, bookstore chain Suomalainen Kirjakauppa, natural products retailer Ruohonjuuri and knitting supplies maker Novita, all named by Calcalist.
- **Australia:** TeamM8, which told customers that only 15% of them were affected, as reported by Gay Sydney Daily.

No total count of shoppers or merchants has been published. Barnes & Noble has not said how many of its customers were affected. Yotpo says it notified every affected merchant directly, so the list will likely grow as more stores send notices.

### How do I check if I am affected?

Yotpo's advice to shoppers is to ask the store they bought from, since the store received the shopper list. If you bought from one of the brands above and received a notice, assume your name, email address and possibly your phone number and recent orders are in the attacker's hands.

## Why was the Yotpo app pulled from the Shopify App Store?

Shopify agency Netalico checked on 11 December and found the Yotpo Product Reviews listing showing as not currently available on the Shopify App Store, while the Loyalty Rewards listing was still live. Netalico says neither Yotpo nor Shopify has explained why, and that existing installs keep working.

Treat any explanation you read for this as a guess. Netalico itself labels its own theory as speculation, and it is worth knowing that Netalico is a Shopify agency with an interest in recommending alternative apps.

## How does this compare with other vendor breaches?

December 2026 has produced a cluster of breaches where the company in the headline was not the one hacked. Three earlier cases on this site make useful comparisons.

| Incident | Vendor breached | Vendor type | Exposed | Attacker named |
|---|---|---|---|---|
| Barnes & Noble (Dec 2026) | Yotpo | Reviews and loyalty | Names, contacts, order details | No |
| [Ryanair and Jet2](/experimental/ryanair-data-breach-apexx-575000-passengers/) (Dec 2026) | Apexx | Payment orchestration | Names, contacts, booking references; 23 Jet2 cards | No |
| [Avant](/experimental/avant-data-breach-11-million-vendor-credentials/) (Dec 2026) | A vendor's login | Credentials into Avant data | SSNs, bank details for some of 10,986,148 people | n0n claimed it |
| [Deployteq](/experimental/deployteq-cyberattack-transavia-schiphol/) (Dec 2026) | Deployteq | Marketing automation | Unknown; platform taken offline | No |

The Yotpo case sits at the low-sensitivity end: no Social Security numbers, no bank details, no passwords. Its reach is the problem. A reviews widget is the kind of vendor that rarely appears in a risk register, yet it held order data from stores in at least four countries.

It also mirrors the Ryanair case closely. In both, a vendor most customers have never heard of held contact data plus a reference to a real transaction, and in both the practical danger is a scam that quotes that transaction back to the victim.

## How do you detect phishing from the Yotpo breach?

The sources publish no indicators of compromise and no MITRE ATT&CK mapping for the intrusion itself. What defenders can watch for is the follow-on activity the brands themselves warn about.

### For shoppers and help desks

- Messages that mention a real recent order and push you to click a link, "confirm" payment or update card details. Barnes & Noble says it never asks for passwords or payment details by email or text.
- Texts claiming to be from a store you bought from, since phone numbers were in the data.
- Messages with attachments claiming to come from Yotpo. Yotpo says its own emails to customers carry no attachments.

### For merchants and security teams

- **Email gateway logs:** inbound mail to staff that references Yotpo, the breach or a "security report", especially from look-alike domains. Yotpo says some merchants received messages from the attacker.
- **API audit logs:** calls made with your Yotpo API secret or Loyalty API key from unfamiliar IP addresses, before and after you rotate them.
- **Customer service tickets:** a spike in customers reporting suspicious order-related messages is often the first visible sign that stolen data is being used.

In ATT&CK terms, the follow-on risk is phishing (T1566), and specifically spearphishing links (T1566.002), using the stolen contacts. That mapping is ours, not the vendors'.

## What should merchants and shoppers do now?

### Merchants that use Yotpo

1. **Rotate your Yotpo API secret and Loyalty API key now.** Yotpo recommends this for all customers as a precaution, and since 14 December customers can generate a new API secret themselves.
2. **Update every integration that uses the old keys**, so nothing silently breaks or keeps a stale key alive.
3. **Find the 12 December report.** Yotpo says affected merchants received a report and a full shopper list through a secure link. If you cannot find it, an account owner or admin should contact Yotpo support.
4. **Do not engage with the attacker.** Forward any message from the third party to security@yotpo.com without replying, opening attachments or clicking links.
5. **Check your notification duties.** Lumene reported the incident to the Finnish Data Protection Ombudsman; Naturo says it is reviewing its obligations under data protection law.
6. **Review what you share with marketing vendors.** Naturo says it is removing unnecessary or outdated third-party access. A reviews tool needs much less data than most integrations send it.

### Shoppers

1. Treat any message about a recent order with suspicion, even if the details are correct.
2. Do not click links in those messages; type the store's address into your browser instead.
3. Never give passwords, card numbers or security codes in response to a message you did not expect.
4. If you think you gave payment details to a fake message, contact your bank straight away, as Lumene advises.

For a broader view of how stolen contact data turns into scams, see our breakdown of the [DoorDash breach](/experimental/doordash-breach-273-million-emails-the-cabal/), where 273 million email addresses were exposed.

## What is still unknown?

- **Entry point.** Yotpo has not said how the third party gained access or which credential it disabled.
- **Start date.** Naturo stresses that the date it was contacted is not necessarily the date the access took place. No source gives an intrusion date.
- **Scale.** No total number of affected shoppers or merchants has been published.
- **Attacker and motive.** No group has claimed the attack, and Yotpo has not described any ransom demand.
- **Shopify listing.** Why the Product Reviews app was unavailable on the Shopify App Store is unexplained.
- **Date discrepancy.** Yotpo says it informed customers on 10 December; Naturo says its first contact came on 12 December.

## The bottom line

The Barnes & Noble data breach is really a Yotpo breach: one reviews and loyalty vendor held order data for stores in at least four countries, and one intrusion exposed shoppers at nine named brands. No card data was taken, but real names tied to real orders are exactly what makes a phishing message believable. Shoppers should distrust any message about a recent order, and merchants should rotate their Yotpo keys today and ask how much customer data their marketing tools actually need.

## Sources

- [Yotpo: Notice of Security Incident](https://www.yotpo.com/blog/notice-of-security-incident/)
- [NBC Chicago: Barnes & Noble alerts customers of data breach involving third-party provider](https://www.nbcchicago.com/news/local/barnes-noble-alerts-customers-of-data-breach-involving-third-party-provider/4029365/)
- [Calcalist Ctech: Yotpo breach exposes customer data at Barnes & Noble and retailers across Europe](https://www.calcalistech.com/ctechnews/article/esivr5cyu)
- [Lumene: Security incident at our service provider Yotpo](https://de.lumene.com/pages/security-incident-at-our-service-provider-yotpo)
- [Naturo Pet Foods: Customer Data Security Update and FAQs](https://www.naturopetfoods.com/pages/customer-data-security-update)
- [Netalico: What happened with Yotpo? The December 2026 security incident and App Store removal](https://netalico.com/blogs/netalico-digest/yotpo-security-incident-december-2026)
- [Ecom Wire: Yotpo security update](https://www.ecomwire.co.uk/story/yotpo-security-update-suspicious-messages)
- [Gay Sydney Daily: TeamM8 customers hit in Yotpo hack](https://gaysydneydaily.com.au/2026/12/14/teamm8-customers-yotpo-data-breach/)
- [ATLABYTE: Barnes & Noble discloses customer data breach after Yotpo hack](https://atlabyte.com/en/news/us-bookstore-chain-barnes-noble-discloses-customer-data-breach-after-yotpo-hack)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
