---
title: "Pick n Pay asap! Cyberattack: 34 Customers, 6 Days Offline"
short_title: "Pick n Pay asap! Attack"
description: "The Pick n Pay asap cyberattack exposed ID numbers and addresses of 34 customers and kept the app and pnp.co.za offline for six days. What to do now."
date: 2026-12-19
order: 513
image: /assets/images/experimental/pick-n-pay-asap-cyberattack.png
image_alt: "Pick n Pay asap cyberattack that took the app and pnp.co.za offline for six days"
tags: [Pick n Pay data breach, Pick n Pay asap cyberattack, South Africa cyberattack, retail data breach, POPIA, automated attacks]
tldr:
  - "On Friday 11 December 2026 Pick n Pay detected and blocked attempts to access the systems behind its asap! online grocery service. It took the asap! app and pnp.co.za offline the next day."
  - "Pick n Pay says personal information of 34 customers was accessed: names, contact details, ID numbers, Smart Shopper numbers, delivery addresses and order history. Full card details were not exposed because it does not store them."
  - "The app and website came back on 18 December after six days, with tighter access controls, new credentials and a forced re-login. The Hypermarkets and Clothing websites were still offline that day."
  - "Pick n Pay calls it a sophisticated, automated attack but has not said how the 34 accounts were reached. Physical stores and Mr D grocery delivery were never affected."
faq:
  - q: "Was Pick n Pay hacked?"
    a: "Yes. Pick n Pay says attempts to access the systems behind its asap! online shopping service were detected on 11 December 2026 and that personal information of 34 customers was accessed. It notified the Information Regulator."
  - q: "Is the Pick n Pay asap! app back online?"
    a: "Yes. The asap! app and pnp.co.za came back online on Friday 18 December 2026 after six days offline. Customers must log in again once, using their existing password or a one-time PIN sent by SMS."
  - q: "What data was stolen in the Pick n Pay asap! breach?"
    a: "Pick n Pay says the data varied by customer and could include names, contact details, ID numbers, Smart Shopper numbers, delivery addresses and order history. Full credit card details were not exposed."
  - q: "How many Pick n Pay customers were affected?"
    a: "Pick n Pay says 34 customers had personal information accessed. It says it contacted them directly and that customers who were not contacted were not affected."
  - q: "Do I need to change my Pick n Pay password?"
    a: "Pick n Pay has not asked all customers to change passwords; it forces one fresh login. If you reused your Pick n Pay password on any other site, change it there, and use a unique password for asap! going forward."
  - q: "Were Pick n Pay stores affected by the cyberattack?"
    a: "No. Pick n Pay says its physical stores and grocery delivery through Mr D kept trading as normal. Only the asap! app, pnp.co.za and later the Hypermarkets and Clothing websites were taken offline."
  - q: "Is this the same as the Pick n Pay Bottles data leak?"
    a: "No. The May 2026 incident involved 2022 customer data from the older Bottles platform allegedly offered for sale on the dark web. The December 2026 attack hit the current asap! platform, which Pick n Pay says is a separate system."
  - q: "Will Smart Shopper Pro members get a refund?"
    a: "Pick n Pay said on 15 December that it would email active Smart Shopper Pro members a promo code equal to their monthly subscription fee once services were restored. Till slips can be submitted to claim missed Smart Shopper points."
---

Thirty-four customers. That is how many people Pick n Pay says had their personal data accessed, and it was enough for Pick n Pay to switch off its whole online shopping business for six days in the week before Christmas.

The Pick n Pay asap cyberattack, in one sentence: on Friday 11 December 2026 the retailer detected and blocked automated attempts to get into the systems behind its asap! on-demand grocery app, took the app and pnp.co.za offline on 12 December, confirmed on 13 December that ID numbers, addresses and order histories of 34 customers had been accessed, and restored service on 18 December. Pick n Pay first called the outage a technical issue in a post on 12 December; the breach itself was first reported on 13 December 2026 by Cape Town ETC, based on the company's Sunday statement.

* TOC
{:toc}

## What happened in the Pick n Pay asap cyberattack?

Pick n Pay says its existing security measures spotted and blocked several attempts to access the systems that support asap! on Friday 11 December. The next day it put the asap! app and the pnp.co.za website into maintenance mode for a full security review. A statement issued late on Sunday 13 December said the personal information of 34 customers had been accessed.

The company's executive head of online, Enrico Ferigolli, later described the activity as part of a "sophisticated, automated attack", according to TechCentral. He also told NovaNews that Pick n Pay found "no evidence of customer information being accessed at scale."

That second line matters. The company is saying the attackers tried at volume but got data out of a small number of accounts, not out of a customer database.

### What is asap!?

asap! is Pick n Pay's on-demand grocery delivery service, run through its app and pnp.co.za. TechCentral reports that Smart Shopper Pro, a R99 a month tier with free asap! deliveries on orders over R350, launched only at the end of October 2026, and that Pick n Pay's online sales grew 35.4% in the six months to 30 August. In other words, the platform that went dark is the one the retailer is pushing hardest.

<figure>
  <img src="/assets/images/experimental/pick-n-pay-asap-cyberattack-timeline.svg" alt="Timeline of the Pick n Pay asap incident from detection on 11 December to restoration on 18 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Six days passed between the first blocked attempts and the app coming back. Data: Pick n Pay statements via ITWeb, TechCentral and Cape Town ETC.</figcaption>
</figure>

## Pick n Pay breach timeline

The dates below come from the company's statements as reported by ITWeb, TechCentral, BusinessDay, Cape Town ETC and NovaNews. They agree on every date.

| Date (2026) | What happened |
|---|---|
| Fri 11 Dec | Attempts to access systems supporting asap! detected and blocked |
| Sat 12 Dec | asap! app and pnp.co.za placed in maintenance mode; first public message calls it a technical issue |
| Sun 13 Dec | Statement: personal information of 34 customers accessed; Information Regulator being notified |
| Mon 14 Dec | TechCentral finds the maintenance page still up at about 9:15 am, the third day offline |
| Mon 15 Dec | Pick n Pay promises Smart Shopper Pro members a promo code worth one month's fee |
| Fri 18 Dec | asap! and pnp.co.za back online; Hypermarkets and Clothing sites still down |

One detail from Cape Town ETC is worth noting for anyone who writes incident communications: the first public message on 12 December described a technical issue, and the security explanation followed a day later. That is common, and it is usually because the facts are not yet known, but customers notice the change in wording.

## What data was exposed?

Pick n Pay says the information varied by customer profile and could include:

- names
- contact details
- South African ID numbers
- Smart Shopper loyalty numbers
- delivery addresses
- order history

Full credit card details were not exposed, the company says, because Pick n Pay does not store them; its payment provider does. One outlet, Matrix News, leaves Smart Shopper numbers out of its list; ITWeb, TechCentral, BusinessDay and Cape Town ETC all include them.

### Why ID numbers are the worst item on the list

A South African ID number is the national identity number people use to open accounts and prove who they are. Unlike a password, it cannot be changed after a leak. Paired with a name, phone number and home address, it is enough to make a convincing call pretending to be a bank, a mobile network or Pick n Pay itself.

Order history adds a second risk. A message that mentions what you actually bought last week is far more believable than a generic phishing email.

<figure>
  <img src="/assets/images/experimental/pick-n-pay-asap-cyberattack-key-numbers.svg" alt="Key figures: 34 customers affected, six days offline, six data types, two sites still down" width="1200" height="675" loading="lazy">
  <figcaption>Small in victims, large in disruption: 34 accounts kept the whole online business offline for six days. Data: Pick n Pay via TechCentral and ITWeb.</figcaption>
</figure>

## Who is affected and how do you check?

Pick n Pay says it contacted the 34 affected customers directly, and ITWeb reports the company's position that customers who were not contacted were not affected.

Everyone else who uses asap! felt the outage, not the breach. Customers who bought in store during the shutdown and could not use the virtual Smart Shopper card in the app can submit till slips through a Smart Shopper help-desk form to claim points and eligible rewards, according to TechCentral and NovaNews. Smart Shopper points and existing vouchers were not affected.

### What changed when the app came back?

When the app returned on 18 December, every customer had to log in again the first time, using either the existing password or a one-time PIN sent to their cellphone. No app update was needed. Some features, including Penny, the AI shopping companion added to asap! in July, were set to return later so the team could prioritise the core grocery service.

## Was this credential stuffing?

Pick n Pay has not said. TechCentral asked how the 34 accounts were accessed and did not get an answer, and none of the sources reviewed for this article name a method, an entry point or an attacker. No group has claimed the attack and no ransom has been reported.

What the company has said is that the attack was automated and that it hit the systems supporting asap!. For readers searching the term, here is what the common automated attacks against shopping apps are, so you can judge the possibilities. This is general background, not a finding about Pick n Pay.

- **Credential stuffing** is the automated replay of usernames and passwords leaked from other websites, betting that some customers reuse them. It typically produces a small number of successful logins out of a very large number of attempts.
- **Account takeover** is the result: an attacker logged in as a real customer, able to see whatever the profile page shows.
- **API scraping or enumeration** is automated querying of the app's back-end interfaces to pull data the interface should not return, for example by changing an account number in a request.

The facts that are public, a small number of affected accounts, data that matches what a customer profile holds, and a fix that forced every user to log in again with an SMS PIN option, are consistent with more than one of these. Pick n Pay's own remediation list, tighter access controls and changed security credentials, does not settle it either. Until the company publishes more, treat the method as unknown.

## How Pick n Pay responded

The response is the strongest part of this story. Pick n Pay chose to take revenue-generating platforms offline as a precaution on day two, before it knew the full scope, and kept them off until independent specialists had finished testing.

<figure>
  <img src="/assets/images/experimental/pick-n-pay-asap-cyberattack-response.svg" alt="Six-step flow of Pick n Pay's response: detect, block, go offline, notify, harden, restore" width="1200" height="675" loading="lazy">
  <figcaption>Pick n Pay switched the platforms off a day after detection and only brought them back after hardening and testing. Data: Pick n Pay statements via TechCentral and NovaNews.</figcaption>
</figure>

According to TechCentral, the company's teams worked with independent cybersecurity specialists, who were not named, to tighten access controls, change security credentials and run extensive testing before restoring service. The company also began notifying the Information Regulator, the body that enforces South Africa's Protection of Personal Information Act (POPIA), the country's main data protection law.

### What it cost

The shutdown cost more than the breach. asap! and pnp.co.za were down from 12 to 18 December, during peak holiday shopping, while stores and Mr D, the Takealot Group-owned delivery app that also carries Pick n Pay groceries, kept trading. Pick n Pay also promised Smart Shopper Pro members a promo code worth a month's subscription. On 18 December, the Pick n Pay Hypermarkets and Pick n Pay Clothing websites were still offline and expected back in the coming days.

## How this compares with Pick n Pay's Bottles data leak

This is not Pick n Pay's first data incident of 2026. On 28 May 2026 the company said customer data from 2022 linked to Bottles, the older on-demand platform that later became asap!, was allegedly being offered for sale on the dark web. Pick n Pay said that platform had been replaced and that the current asap! and Smart Shopper platform, launched in 2025, was separate.

| | Bottles leak (disclosed May 2026) | asap! attack (December 2026) |
|---|---|---|
| Platform | Decommissioned Bottles platform, 2022 data | Current asap! app and pnp.co.za |
| How it surfaced | Data allegedly offered for sale on the dark web | Automated access attempts detected and blocked |
| People affected | Not known; all end-2022 Bottles users notified | 34 customers |
| Data | Names, usernames, emails, mobile numbers, dates of birth, addresses, Smart Shopper numbers, encrypted passwords, card type, last four digits, expiry | Names, contact details, ID numbers, Smart Shopper numbers, addresses, order history |
| ID numbers | No, not stored on Bottles | Yes |
| Full card numbers | No | No |
| Service impact | None reported | Six days offline |

The two incidents point in different directions. The Bottles leak was wide but shallow on identity data; the asap! attack was tiny in numbers but reached ID numbers. One practical lesson links them: both involve data that customers handed to an online channel, and in the newer case the profile held more sensitive identifiers than the old one did.

It also fits a wider December pattern of grocery and retail platforms going offline. We covered the [second Woolworths cyber attack that shut its online shopping](/experimental/woolworths-cyber-attack-second-incident-online-shutdown/) in Australia and New Zealand, and the [Sainsbury's breach and four other UK retail brands hit in five days](/experimental/sainsburys-data-breach-the-range-new-look-uk-retail/). TechCentral also notes that PSG Financial Services restored its own sites a day before Pick n Pay after a data access incident, and that the Information Regulator had warned of a spike in breaches a week earlier.

## How to detect automated attacks on a shopping app

For security teams running e-commerce or loyalty apps, the public facts suggest where to look first. None of the sources publish indicators of compromise or MITRE ATT&CK mappings for this incident, so the list below maps the generic behaviours to the techniques defenders usually track.

### Log sources to watch

- **Authentication logs** for the app and web login endpoints: failed-to-successful login ratios per source IP, per device fingerprint and per account. A spike in failures followed by a handful of successes is the classic stuffing pattern (ATT&CK T1110.004, Credential Stuffing).
- **API gateway logs** for profile, address book and order-history endpoints: one session or token reading many different customer IDs, or sequential IDs, suggests enumeration.
- **WAF and bot-management telemetry**: request rates, headless browser signatures and residential proxy use against login and account APIs.
- **Account change events**: new devices, new phone numbers or delivery addresses added shortly after a fresh login (ATT&CK T1078, Valid Accounts).

### Behaviours worth an alert

- Logins to many accounts from a small pool of IPs or the same device fingerprint.
- Successful logins immediately followed by profile reads and no shopping activity.
- Traffic to mobile app APIs that does not come from the real mobile app.

## What defenders and customers should do

<figure>
  <img src="/assets/images/experimental/pick-n-pay-asap-cyberattack-defender-steps.svg" alt="Five defensive steps for an online grocery app facing automated login and API attacks" width="1200" height="675" loading="lazy">
  <figcaption>Most of the defence against automated attacks happens at the login and API layer, before any data is read. Based on the facts Pick n Pay disclosed.</figcaption>
</figure>

### For security teams running consumer apps

1. **Rate-limit and bot-check authentication and account APIs**, not just the login page. Mobile app back ends are often the weaker door.
2. **Add step-up verification** such as a one-time PIN when a login comes from a new device. Pick n Pay offered exactly this option when it came back.
3. **Stop returning full identifiers.** Mask ID numbers in profile views and API responses; most screens only need the last few digits.
4. **Watch for profile reads without purchases** after new-device logins, and alert on them.
5. **Rehearse the planned shutdown.** Decide in advance who can take a revenue platform offline, what customers are told on day one, and how loyalty compensation works. Pick n Pay's six-day outage shows the decision is survivable if made early.

### For Pick n Pay customers

1. If you were contacted, treat any call, SMS or email about your account, refunds or the breach with suspicion; verify by calling Pick n Pay on a number you look up yourself.
2. Use a unique password for asap! and change it anywhere else you reused it.
3. If your ID number was exposed, watch your credit record and ask your bank to flag your accounts for extra verification.
4. Submit till slips through the Smart Shopper help desk if you missed points during the shutdown.

## Open questions

The sources leave several things unanswered:

- **The method.** Pick n Pay has not said how the 34 accounts were reached, and did not answer TechCentral's direct question.
- **The attacker.** No group has claimed the attack, and nobody has attributed it.
- **The Information Regulator's view.** Sources disagree slightly on whether notification had begun or was complete by 13 December, and the regulator has not commented publicly on this case in the sources reviewed.
- **Why the Hypermarkets and Clothing sites stayed down** after the main platform returned. The company has not explained whether they were affected or simply restored later.
- **The specialists.** The independent firm that helped with testing has not been named.

## The bottom line

The Pick n Pay asap cyberattack reached only 34 customers, but it reached their ID numbers, and the retailer judged that worth six days of lost online sales in the run-up to Christmas. Early shutdown, direct notification and a forced re-login are a sound response; the missing piece is an explanation of how the attackers got in. Until Pick n Pay gives one, every customer should treat unexpected messages about their account as suspect, and every retailer running a loyalty app should check how its login and profile APIs behave under automated load.

## Sources

- [Cape Town ETC: Pick n Pay pauses asap! after customer data breach (13 December 2026)](https://www.capetownetc.com/news/pick-n-pay-pauses-asap-after-customer-data-breach/)
- [ITWeb: Pick n Pay suspends online shopping amid security incident probe](https://www.itweb.co.za/article/pick-n-pay-suspends-online-shopping-amid-security-incident-probe/KBpdgvpmV867LEew)
- [TechCentral: Pick n Pay asap! offline for a third day after security breach](https://techcentral.co.za/pick-n-pay-asap-offline-security-breach/289532/)
- [TechCentral: Pick n Pay asap! back online after six-day security shutdown](https://techcentral.co.za/pick-n-pay-asap-back-online/289753/)
- [BusinessDay: Pick n Pay halts online shopping after data breach](https://businessday.co.za/companies/2026-12-14-pick-n-pay-halts-online-shopping-after-data-breach)
- [eNCA: Pick n Pay app hit with cyber attack](https://www.enca.com/business-news/pick-n-pay-app-hit-cyber-attack)
- [NovaNews: Pick n Pay's asap! app and pnp.co.za back online after cyberattack](https://novanews.co.za/kougaexpress/pick-n-pays-asap-app-and-pnp-co-za-back-online-after-cyberattack/)
- [Matrix News: Pick n Pay restores online shopping after six-day security shutdown](https://web.matrixnews.in/news/m5r2pwflkdz46/pick-n-pay-restores-online-shopping-after-six-day-security-shutdown)
- [Pick n Pay: investigates breach involving older customer data from 2022 (28 May 2026)](https://picknpayinvestor.co.za/media/pick-n-pay-investigates-breach-involving-older-customer-data-from-2022)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
