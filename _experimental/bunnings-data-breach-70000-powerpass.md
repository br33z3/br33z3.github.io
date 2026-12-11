---
title: "Bunnings Data Breach: 70,000 Records via an Account Flaw"
short_title: "Bunnings Data Breach"
description: "Bunnings data breach: a flaw tied to website, trade and PowerPass app accounts exposed about 70,000 names, emails and phone numbers. What happened, what to do."
date: 2026-12-11
order: 376
image: /assets/images/experimental/bunnings-data-breach-70000-powerpass.png
image_alt: "Bunnings data breach exposing about 70,000 customer and supplier records in Australia and New Zealand"
tags: [Bunnings data breach, Wesfarmers, Australia, New Zealand, retail security, PowerPass, data breach]
tldr:
  - "On 10 December 2026 Wesfarmers told the ASX that a third party had accessed a Bunnings database holding about 70,000 customer and supplier records. Bunnings says it became aware of the access on 9 December."
  - "The exposed fields are names, email addresses and, in some cases, phone numbers. Wesfarmers says credit card details, dates of birth, transaction history and passwords were not accessed, based on current investigations."
  - "Bunnings blames a system vulnerability linked to accounts on its Australian and New Zealand retail and trade websites, its Retail and PowerPass apps and some supplier systems. It says the flaw is fixed but has not described it."
  - "Nobody has claimed the attack. Bunnings is the latest name in a December wave that has hit Woolworths, Australia Post, NAB and others; officials say there is no evidence a single actor is behind them."
faq:
  - q: "What happened in the Bunnings data breach?"
    a: "A third party gained unauthorised access to a Bunnings database through a vulnerability linked to customer accounts. Wesfarmers disclosed it to the ASX on 10 December 2026 and said about 70,000 customer and supplier records were accessed."
  - q: "What data was stolen in the Bunnings breach?"
    a: "Names, email addresses and, in some instances, phone numbers. Wesfarmers says current investigations indicate credit card information, dates of birth, transaction history and passwords were not accessed."
  - q: "Was my Bunnings PowerPass account affected?"
    a: "Bunnings says the vulnerability was related to accounts on its retail and trade websites in Australia and New Zealand, its Retail app and its PowerPass app. It is emailing affected customers and suppliers directly, and has also contacted some people who were not affected."
  - q: "Do I need to change my Bunnings password?"
    a: "Bunnings says passwords were not accessed. Changing it costs little, though, and you should change it anywhere else you reused the same password and turn on multi-factor authentication where offered."
  - q: "Who hacked Bunnings?"
    a: "No one has claimed responsibility, and Bunnings and Wesfarmers have not named an attacker. Bunnings describes the intruder only as a third party or cyber criminal."
  - q: "Is the Bunnings breach linked to the Woolworths cyber attack?"
    a: "There is no public evidence of a link. Treasurer Jim Chalmers said the recent attacks came from a range of different actors, and Bunnings has not tied its incident to any other company's breach."
  - q: "Are Bunnings stores and the website still working?"
    a: "Yes. Wesfarmers said there had been no disruption to services and its businesses remain fully operational, and Bunnings said customers can keep shopping in stores and online."
  - q: "How do I report a scam pretending to be Bunnings?"
    a: "Do not click links or call numbers in the message. Contact Bunnings through its official website or app, report the message through your country's official scam reporting service, and contact IDCARE if you think your identity is at risk."
---

Bunnings found out on 9 December 2026 that someone had been inside one of its databases. The next day its parent company, Wesfarmers, told the ASX that about 70,000 customer and supplier records had been accessed, making the hardware chain the latest big Australian brand caught in a month of breaches.

In short: the Bunnings data breach is an unauthorised access to a Bunnings database, first disclosed on 10 December 2026 in a Wesfarmers ASX announcement, that exposed names, email addresses and some phone numbers of about 70,000 customers and suppliers in Australia and New Zealand. Bunnings says it was caused by a vulnerability tied to accounts on its websites and its Retail and PowerPass apps, and that the flaw is now fixed. No group has claimed it. This article covers what was taken, what was not, how it fits the wider wave and what customers and security teams should do now.

* TOC
{:toc}

## What is the Bunnings data breach?

It is a cyber incident at Bunnings Group, the Wesfarmers-owned hardware retailer, in which an outside party read records from a Bunnings database. Wesfarmers' ASX announcement of 10 December 2026 says Bunnings "identified unauthorised access by a third party" and took immediate steps to contain it.

According to the announcement, initial investigations indicate about 70,000 Bunnings customer and supplier records were accessed. Bunnings managing director Mike Schneider said in a statement quoted by 1News that the company became aware of the issue on 9 December.

The number is a count of records, not a confirmed count of people. Neither Bunnings nor Wesfarmers has split it between customers and suppliers, or between Australia and New Zealand.

<figure>
  <img src="/assets/images/experimental/bunnings-data-breach-70000-powerpass-key-numbers.svg" alt="Three figures: 70,000 records, three data fields exposed, one day from discovery to disclosure" width="1200" height="675" loading="lazy">
  <figcaption>The breach is small by the standards of this month in Australia, and disclosure was fast. Data: Wesfarmers ASX announcement, RNZ.</figcaption>
</figure>

### Who disclosed it and when?

The first public disclosure was the Wesfarmers ASX announcement titled "Wesfarmers cyber security update", dated 10 December 2026. Bunnings published its own notice on its website the same day, the ABC reported, and began emailing customers. New Zealand outlets RNZ and 1News carried the story on the morning of 11 December.

## What data was exposed, and what was not?

Wesfarmers lists the accessed fields as names, email addresses and, in some instances, phone numbers. That is the whole list published so far.

The company is equally specific about what it says was not touched. Current investigations indicate that credit card information, dates of birth, transaction history and passwords were not accessed.

| Data type | Accessed? | Source |
|---|---|---|
| Names | Yes | Wesfarmers ASX announcement |
| Email addresses | Yes | Wesfarmers ASX announcement |
| Phone numbers | Some records | Wesfarmers ASX announcement |
| Credit card information | No, per current investigations | Wesfarmers ASX announcement |
| Dates of birth | No, per current investigations | Wesfarmers ASX announcement |
| Transaction history | No, per current investigations | Wesfarmers ASX announcement |
| Passwords | No, per current investigations | Wesfarmers ASX announcement |

Note the qualifier. Wesfarmers says investigations are continuing across the group, and early scope statements in breaches often change. The "not accessed" list is the company's current view, not a final finding.

### Why names and emails still matter

A name plus an email address plus a phone number is exactly what a convincing phishing message needs. A text that greets you by name, arrives on your real number and claims to be from Bunnings about your account is far more believable than a random spam. Wesfarmers itself told customers to stay alert to unexpected emails, texts or calls claiming to be from a group business.

## How did the attacker get in?

Bunnings has said only that a "system vulnerability" was involved. A vulnerability is a weakness in software or configuration that lets someone do something the system should not allow, such as read data they are not entitled to.

Bunnings' notice, as quoted by BreachNews, links the flaw to accounts on Bunnings.com.au, Bunnings.co.nz, Trade.Bunnings.com.au and Trade.Bunnings.co.nz, to the Retail and PowerPass apps, and to limited supplier systems. RNZ and 1News name the New Zealand retail and trade sites and both apps. The ABC quotes Bunnings saying it has "remediated the vulnerability".

What Bunnings has not said is just as important:

- what kind of flaw it was, or in which component;
- how long the attacker had access before 9 December;
- whether records were copied out, or only viewed;
- whether the data has been offered for sale or published.

BreachNews noted those gaps too. Until Bunnings says more, any claim about the specific technique is a guess, and this article does not make one.

<figure>
  <img src="/assets/images/experimental/bunnings-data-breach-70000-powerpass-response-steps.svg" alt="Six steps of the Bunnings breach response from discovery on 9 December to regulator notification" width="1200" height="675" loading="lazy">
  <figcaption>Bunnings went from discovery to a public market notice in about a day. Data: Wesfarmers ASX announcement; Bunnings via ABC, RNZ and 1News.</figcaption>
</figure>

## Who is behind the Bunnings breach?

Nobody has said. No group has claimed the attack, no leak-site listing has been reported, and Bunnings and Wesfarmers have not named or described an attacker beyond "a third party". BreachNews, checking on 10 December, found no claim or ransom demand.

That matters because the same fortnight has produced several criminal sale listings for Australian data. Our coverage of the [second Woolworths cyber attack](/experimental/woolworths-cyber-attack-second-incident-online-shutdown/) describes a forum seller advertising data it said came from Woolworths. Nothing similar has been reported for Bunnings so far.

## Who is affected and how to check your exposure

People most likely to be affected are those with an online account on a Bunnings retail or trade website in Australia or New Zealand, users of the Bunnings Retail or PowerPass apps, and businesses that supply Bunnings.

### How to know if you are in the 70,000

Bunnings says it is contacting affected customers and suppliers directly. Inside Retail quotes the company saying it is also contacting customers and suppliers whose information was not affected. RNZ published part of an email from Schneider sent to New Zealand customers.

That means an email from Bunnings about the breach does not by itself mean your record was taken. Read it carefully for which group you are in, and check it through the official Bunnings website or app rather than through any link in the message.

### What customers should do now

1. Treat any call, text or email about your Bunnings account, a refund or a "security check" as suspect. Go to the Bunnings site or app yourself instead of clicking.
2. Change your Bunnings password if you like, and change it anywhere else you used the same one. Bunnings says passwords were not accessed, but reuse is the bigger risk.
3. Turn on multi-factor authentication on your email account. If your inbox is safe, a phishing message that steals one password does much less damage.
4. Expect messages that use your real name and number. IDCARE's interim CEO Charlotte Davidson told the ABC that people should verify messages through contact details they already know.
5. Report scam messages through your country's official scam reporting service, and contact IDCARE if you think your identity is being misused.

## How does it fit Australia's December breach wave?

Bunnings is one of more than a dozen Australian organisations to report an incident in the first ten days of December. Inside Retail called it the latest in an unprecedented run of attacks on major businesses.

| Date (2026) | Organisation | What was reported | Source |
|---|---|---|---|
| 4 Dec | Woolworths | About 14 million customer records accessed | ABC, Al Jazeera |
| 4 to 8 Dec | Australia Post | More than 5 million Australians, plus staff data | ABC |
| 8 Dec | Woolworths | Second incident; online shopping shut | ABC |
| 9 Dec | NAB | DDoS outage of internet banking, no data breached | ABC, Wikipedia |
| 10 Dec | Boost Juice (Retail Zoo) | About 15,000 loyalty members | ABC, Wikipedia |
| 10 Dec | Bunnings | About 70,000 customer and supplier records | Wesfarmers |
| 11 Dec | Attorney-General's Department | Family dispute resolution practitioner data | ABC |

<figure>
  <img src="/assets/images/experimental/bunnings-data-breach-70000-powerpass-australia-wave-timeline.svg" alt="Timeline of Australian breaches from Woolworths on 4 December to Bunnings on 10 December" width="1200" height="675" loading="lazy">
  <figcaption>Bunnings arrived six days into a run of disclosures that started with Woolworths. Data: ABC News, Al Jazeera, Wesfarmers.</figcaption>
</figure>

We covered the two biggest incidents separately: the [Woolworths data breach of 14 million records](/experimental/woolworths-data-breach-everyday-rewards-14-million/) and the [Australia Post data breach affecting 5 million customers](/experimental/australia-post-data-breach-5-million-customers/). The [Monash IVF data breach](/experimental/monash-ivf-data-breach-december-2026/) is part of the same period.

### Are the attacks connected?

Officials say there is no evidence of a single attacker. Treasurer Jim Chalmers told the ABC that the attacks came from a range of different actors. Prime Minister Anthony Albanese called it a global issue that every government is dealing with.

The common thread officials point to is AI. After an emergency meeting with the big supermarkets on 9 December, Home Affairs Minister Tony Burke said the attacks were part of a global rise in AI-enabled hacking, with AI tools finding vulnerabilities fast, Al Jazeera reported. The ABC wrote that experts see the wave as enabled by readily available AI technology. No source has said AI was used against Bunnings specifically.

### How Bunnings compares in scale

Bunnings is small next to Woolworths and Australia Post, but larger than most of the other December incidents.

<figure>
  <img src="/assets/images/experimental/bunnings-data-breach-70000-powerpass-smaller-breaches-compared.svg" alt="Bar chart comparing Bunnings with Monash IVF, Boost Juice, Crown Rewards and the AG register breaches" width="1200" height="675" loading="lazy">
  <figcaption>Leaving out the two giants, Bunnings is the largest of the December retail and services breaches. The Monash IVF figure is an extortion group's claim. Data: Wesfarmers, ABC, Wikipedia.</figcaption>
</figure>

### Has Bunnings been breached before?

Yes, in a different way. In January 2022 Bunnings confirmed that customers of its Drive and Collect service were caught up in a breach at FlexBooker, the US booking platform behind those time slots, which The New Daily and Inside Retail said exposed data on about 3.7 million users overall. Bunnings said only names and email addresses had been shared with that provider. That was a supplier's system. The 2026 incident is in Bunnings' own account systems, by the company's description.

## What is Wesfarmers saying about the rest of the group?

Wesfarmers, which also owns Kmart Group and Officeworks among other businesses, says it is "monitoring heightened cyber activity across the Group". It says there has been no disruption to services and its businesses remain fully operational.

The company does not expect a material impact on its operations or financial performance, based on what it knows now, and says it has engaged with the Australian Government and relevant agencies and regulators. BreachNews, citing Bunnings' notice, reports that the Office of the Australian Information Commissioner, the Australian Signals Directorate and New Zealand's Office of the Privacy Commissioner were notified. RNZ and 1News confirm the New Zealand notification.

Wesfarmers' investor page lists two "Wesfarmers cyber security update" filings on 10 December. This article relies on the one we could read in full.

## How security teams should detect account-system abuse

Bunnings has not published indicators, ATT&CK techniques or technical detail, so there is nothing specific to hunt for. What the case does show is a pattern any retailer with customer and trade accounts should test for: a flaw in the account layer that lets an outsider read other people's records.

### Log sources worth reviewing now

- **API gateway and web server logs** for account and profile endpoints. Look for one client or token requesting many different account IDs, or sequential IDs.
- **Mobile app back-end logs.** App APIs are often less watched than the website, and Bunnings named two apps.
- **WAF and bot-management logs** for bursts of requests to account endpoints from cloud hosting ranges or rotating IPs.
- **Database audit logs** for queries returning unusually large result sets from customer tables.
- **Supplier portal logs.** Bunnings said limited supplier systems were involved; partner portals are frequently overlooked.

### Behaviours that should alert

- A single session reading more customer records in an hour than a normal user reads in a year.
- Successful responses to requests for account IDs that do not belong to the authenticated user.
- New or unusual API clients, user agents or app versions calling account endpoints.
- Export or bulk-read activity outside business hours from service accounts.

## What retailers should do: prioritised steps

1. **Test object-level authorisation on every account endpoint.** For each API that returns customer data, confirm the server checks that the record belongs to the caller, on web and mobile alike.
2. **Rate-limit and monitor account reads per user and per token,** and alert on volume that no human customer would generate.
3. **Inventory every system that holds customer contact data,** including trade, loyalty and supplier portals, and remove fields you do not need. Albanese said the next tranche of privacy law, due next year, targets data minimisation and deletion.
4. **Segregate networks and cut unnecessary internet exposure.** ASD head Abigail Bradshaw urged businesses to segregate networks and disconnect ICT that does not need to be online, according to the ABC.
5. **Prepare customer comms before you need them.** Bunnings disclosed within about a day and emailed unaffected customers as well; that template is worth copying.
6. **Brief your call centre and social teams** on the scam wave. Customers of every Australian retailer are now primed to receive fake breach notices.

## Open questions

- **What was the vulnerability?** Bunnings has said only that it related to accounts and is fixed.
- **How long was the attacker inside?** No dwell time has been published.
- **Was data copied, and is it for sale?** No sale listing or claim has been reported as of 11 December.
- **What is in the second 10 December filing?** Wesfarmers posted two cyber security updates that day; their relationship is not explained in the coverage we read.
- **How many people, not records?** The 70,000 figure has not been broken down by country or by customer and supplier.
- **Is Bunnings connected to the other December incidents?** Officials say no single actor is evident, and no source links Bunnings to any of them.

## The bottom line

The Bunnings data breach is modest by this month's standards: about 70,000 records with names, emails and some phone numbers, disclosed within a day, and no payment data or passwords taken according to current investigations. The real risk for customers is the phishing that follows, made more convincing by a country-wide wave of breach headlines. For other retailers, the lesson is to test who can read which account through every website, app and supplier portal before someone else does.

## Sources

- [Wesfarmers: Wesfarmers cyber security update, ASX announcement, 10 December 2026](https://announcements.asx.com.au/asxpdf/20261210/pdf/077q5yw6jc2746.pdf)
- [Wesfarmers: ASX announcements index](https://www.wesfarmers.com.au/investor-centre/company-performance-news/asx-announcements)
- [ABC News: What you need to know today about the hacks on Australian businesses](https://www.abc.net.au/news/2026-12-11/cyberhacks-data-breach-briefing-bunnings-woolworths/107488198)
- [RNZ: Bunnings hit by cyber attack, 70,000 customers affected](https://www.rnz.co.nz/news/business/3158461/bunnings-hit-by-cyber-attack-70-000-customers-affected)
- [1News: Bunnings Warehouse the latest retailer to be hit by cyber attack](https://www.1news.co.nz/2026/12/11/bunnings-warehouse-the-latest-retailer-to-be-hit-by-cyber-attack/)
- [Inside Retail: Bunnings latest retailer to be hacked, with 70,000 affected](https://insideretail.com.au/sectors/bunnings-latest-retailer-to-be-hacked-with-70000-affected-202612)
- [BreachNews: Bunnings confirms data breach exposing records of about 70,000 customers and suppliers](https://breachnews.com/breaches/bunnings-data-breach-70000-customers-suppliers/)
- [Intelligent CISO: Bunnings discloses data breach affecting approximately 70,000 customer and supplier records](https://www.intelligentciso.com/2026/12/10/bunnings-discloses-data-breach-affecting-approximately-70000-customer-and-supplier-records/)
- [Ticker News: Bunnings data breach exposes customer and supplier details](https://tickernews.co/bunnings-data-breach-exposes-customer-and-supplier-details/)
- [Al Jazeera: Cyberattacks hit Australia's top grocer as AI-enabled hacks mount](https://www.aljazeera.com/news/2026/12/9/cyberattacks-hit-australias-top-grocer-as-ai-enabled-hacks-mount)
- [Wikipedia: 2026 Australian cyberattacks](https://en.wikipedia.org/wiki/2026_Australian_cyberattacks)
- [The New Daily: Bunnings customers caught up in data breach (2022)](https://thenewdaily.com.au/finance/consumer/2022/01/13/bunnings-customers-data-breach/)
- [Inside Retail: Bunnings customers caught up in international data breach (2022)](https://insideretail.com.au/digital/security/bunnings-customers-caught-up-in-international-data-breach-202201)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
