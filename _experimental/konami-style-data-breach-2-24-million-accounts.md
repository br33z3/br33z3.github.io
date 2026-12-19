---
title: "Konami Style Data Breach: 2.24M Accounts, 23 Years Exposed"
short_title: "Konami Style Breach"
description: "The Konami Style data breach may have exposed 2.24 million customer accounts and 23 years of order history. What leaked, what did not, and what to do now."
date: 2026-12-20
order: 518
image: /assets/images/experimental/konami-style-data-breach-2-24-million-accounts.png
image_alt: "Konami Style data breach summary card showing 2.24 million accounts and 23 years of customer data"
tags: [Konami Style data breach, Konami, data breach, Japan, e-commerce security, phishing, gaming security]
tldr:
  - "Konami Digital Entertainment says its Japanese online shop Konami Style was accessed by a third party on 16 December 2026. It published its notice at 19:30 JST on 17 December."
  - "Up to about 2.24 million customer registrations and up to about 6 million delivery transactions, covering 24 July 2003 to 16 December 2026, may have leaked. Names, birth dates, phone numbers, addresses, emails, login IDs and purchase history are included."
  - "Konami says passwords and credit card data were not exposed, but some PC game and DLC digital codes, including codes already sold, may have been copied."
  - "The store is offline, the cause has not been disclosed, and no attacker has been named. The main short-term risk is convincing phishing that quotes real orders."
faq:
  - q: "Was Konami hacked in December 2026?"
    a: "Yes. Konami Digital Entertainment said a third party gained unauthorised access to its Japanese online shop Konami Style on 16 December 2026, and that customer information may have leaked. It announced this on 17 December 2026."
  - q: "How many people are affected by the Konami Style data breach?"
    a: "Konami says up to about 2.24 million customer registrations and up to about 6 million delivery transactions. The two groups overlap, so the numbers cannot be added together to get a number of people."
  - q: "What data was leaked in the Konami Style breach?"
    a: "Name, date of birth, phone number, address, email address, login ID and purchase history (product ID, amount and date) from customer registrations, plus name, phone number and address from delivery records. Some PC and DLC game codes may also have been copied."
  - q: "Were Konami passwords or credit cards stolen?"
    a: "Konami says no. Its notice states that passwords were not included in the exposed data and that no credit card information leaked."
  - q: "Is Konami Style down?"
    a: "Yes. Konami blocked outside access and stopped the service on 16 December 2026 for emergency maintenance and investigation. It has not given a date for the shop to return."
  - q: "Does the Konami breach affect players outside Japan?"
    a: "Konami's notice covers only the Japanese Konami Style shop. Anyone who bought from or registered with that shop since July 2003 may be affected, wherever they live now."
  - q: "What should I do if I used Konami Style?"
    a: "Treat any email, SMS or call about the breach, refunds or codes as suspicious, check that your Konami Style login ID and email password are not reused elsewhere, enable two-factor authentication on your email, and check that purchased game codes still work."
  - q: "Who hacked Konami Style?"
    a: "Konami has not named an attacker, and none of the sources reviewed for this article report a group claiming the attack. How the attacker got in has also not been disclosed."
---

Konami's Japanese web shop held customer records going back to July 2003. On 16 December 2026 someone reached them, and the company now says data on up to 2.24 million registered customers may be gone.

In short: the Konami Style data breach is an unauthorised access to Konami Digital Entertainment's official Japanese online store, Konami Style, that may have exposed names, birth dates, addresses, phone numbers, email addresses, login IDs and purchase histories, plus some game codes. Konami first disclosed it in an official notice on 17 December 2026 at 19:30 Japan time, and says passwords and credit card data were not affected.

This article covers what Konami confirmed, why 23 years of stored data is the real story, how this compares with other Japanese shop breaches, and what customers and defenders should do now.

* TOC
{:toc}

## What happened in the Konami Style data breach?

Konami Digital Entertainment, the Konami group company behind Metal Gear and Silent Hill, published an apology and notice titled, in translation, "apology and notice regarding the leak of customer personal information due to unauthorised access to our online shopping service". It says a third party accessed Konami Style on Wednesday 16 December 2026, and that an investigation found some customer information may have been taken.

Konami says it blocked outside access as soon as it found the intrusion, stopped the service and put the shop into emergency maintenance. It then started investigating the cause and the scope. The same day the notice went out, the company reported the incident to Japan's Personal Information Protection Commission, the national privacy regulator.

NHK reported the breach on the evening of 18 December, and Japanese security news site Security Taisaku Lab (run by Rocket Boys) published a detailed breakdown the same day. English-language gaming site Beebom also covered it on 18 December.

<figure>
  <img src="/assets/images/experimental/konami-style-data-breach-2-24-million-accounts-timeline.svg" alt="Timeline of the Konami Style data breach from the oldest 2003 records to the December 2026 shutdown" width="1200" height="675" loading="lazy">
  <figcaption>The intrusion took one day to become public, but the data it reached goes back more than 23 years. Data: Konami, NHK, Security Taisaku Lab.</figcaption>
</figure>

### What is Konami Style?

Konami Style is Konami's official online shop in Japan. It sells Konami goods and digital game codes and ships physical orders to customers' homes. That last point matters: a shop that delivers things has to store names, addresses and phone numbers, and this one kept them for a very long time.

### When was the breach first reported?

The first public source is Konami's own notice, timestamped 17 December 2026 at 19:30 JST. Beebom reports that Konami disclosed the breach on 18 December after detecting the access a day earlier. That date differs from the notice itself, most likely because of the time difference between Japan and other regions. This article uses the date on Konami's notice.

## What data was exposed, and what was not?

Konami splits the possibly exposed data into two sets and one set of non-personal data. The table below follows the notice.

| Data set | Period | Fields | Maximum size |
|---|---|---|---|
| Customer registrations | 24 Jul 2003 to 16 Dec 2026 | Name, date of birth, phone, address, email, purchase history (product ID, amount, date), login ID | About 2.24 million registrations |
| Delivery records | 24 Jul 2003 to 16 Dec 2026 | Name, phone, address | About 6 million transactions |
| Game digital codes | Not stated | Some PC game and downloadable content (DLC) codes, including codes already sold | Not stated |

Konami says passwords were not part of the registration data that may have leaked, and that no credit card information leaked.

<figure>
  <img src="/assets/images/experimental/konami-style-data-breach-2-24-million-accounts-key-numbers.svg" alt="Four key figures from the Konami Style breach notice, from 2.24 million accounts to zero passwords" width="1200" height="675" loading="lazy">
  <figcaption>Large numbers, but no passwords or card data according to Konami. Data: Konami Digital Entertainment notice, 17 December 2026.</figcaption>
</figure>

### Why you cannot add 2.24 million and 6 million together

The 6 million figure is a count of processed transactions, such as delivery slips, not a count of people. Konami notes that one customer who ordered many times appears many times, and that the people in the delivery records and the registration records may overlap. Security Taisaku Lab makes the same point: the two numbers cannot be summed into a victim count.

Delivery records can also include people who never had an account. If you sent a gift from Konami Style to a friend, the friend's name, address and phone number sit in the delivery data.

### What are the leaked game codes?

A digital code is a string that unlocks a game or add-on on a platform. Konami says part of its stock of PC game and DLC codes may have been copied, including codes that had already been sold to customers. Security Taisaku Lab points out that an unused code could be redeemed by whoever holds a copy, leaving the real buyer with a code that no longer works. Konami has not said how many codes are involved or whether it will revoke or reissue them.

## Why do 23 years of stored data matter?

The most unusual detail in this breach is not the number of records but their age. The exposed registrations start on 24 July 2003. Anyone who signed up to Konami Style in the last two decades, even once, even with an email they no longer use, may be in the data.

Security Taisaku Lab stresses that the 23-year range describes the stored data, not the length of the intrusion. Nothing suggests the attacker was inside for years; the shop simply kept everything.

This is a pattern, not a one-off. In its coverage, Security Taisaku Lab notes that sportswear maker Goldwin said on 16 December, in the third update on its own e-commerce breach, that up to 7,443,198 records about past buyers and delivery addresses on the Goldwin Online Store may have leaked, including customers who had already closed their accounts. Long retention turns a breach of today's shop into a breach of every customer it ever had.

### Data that does not expire

Passwords can be changed and cards can be cancelled. Names, dates of birth and home addresses cannot. Purchase history is also long-lived: it tells a fraudster exactly what you bought, when and for how much, which is the material that makes a fake message believable.

## How did the attacker get in?

Konami has not said. Its notice describes the access as unauthorised access by a third party and gives no entry point, vulnerability, malware or indicator. Security Taisaku Lab confirms that the 17 December notice does not mention the intrusion route, the vulnerability used or a date for the service to return.

No ransomware or extortion group has claimed the attack in any of the sources reviewed for this article, and Konami has not described any ransom demand. Until Konami publishes more, any claim about how the shop was breached is speculation. This article does not guess.

## Who is affected, and how can you check?

You may be affected if any of these apply:

- You registered a Konami Style account at any point between 24 July 2003 and 16 December 2026.
- You placed an order that Konami Style shipped in that period.
- Someone else sent a Konami Style order to your address.
- You bought a PC game or DLC code from Konami Style.

Konami says it will email affected customers individually at their registered address once it knows the full scope. There is no lookup tool yet. Its notice covers only the Japanese Konami Style shop; no other Konami store or service is named as affected.

## What should Konami Style customers do now?

The biggest near-term risk is not the leaked data itself but what criminals do with it. Konami warns customers not to open links in, reply to, or give personal information to suspicious calls, emails or SMS messages that claim to come from Konami or Konami Style.

<figure>
  <img src="/assets/images/experimental/konami-style-data-breach-2-24-million-accounts-phishing-chain.svg" alt="Four-step chain showing how leaked shop data can lead to fake breach notices and account fraud" width="1200" height="675" loading="lazy">
  <figcaption>The leak itself takes no money; the follow-up phishing is where customers lose it. Risks as described by Konami and Security Taisaku Lab, none confirmed yet.</figcaption>
</figure>

1. **Distrust every breach-related message.** A caller who knows your name, address and last order is not proof of anything. Go to konami.com directly instead of clicking a link.
2. **Never enter a card number or password to "receive a refund" or "verify your account".** Konami has said no card data leaked; there is nothing to verify.
3. **Check for password reuse.** Your Konami Style login ID and email are in the data. If you reused the same password on other sites, change it there.
4. **Turn on two-factor authentication** for your email account and any gaming accounts linked to the same address.
5. **Check your digital codes.** If a code you bought fails, keep the order email and error message and contact Konami's official support form.
6. **Watch for delivery-scam SMS.** With your phone number and address, fake courier messages become more convincing.

The pattern is the same one we saw after the [EVE Online data breach, where character names were tied to real players](/experimental/eve-online-data-breach-fenris-creations/), and after the [RuneScape breach that forced Jagex to reset authenticators](/experimental/runescape-data-breach-jagex-authenticator-reset/): the leaked fields are mild, the targeted phishing that follows is not.

## How does it compare with other breaches?

Konami has been here before. In July 2013, CSO Online reported that Konami's Konami ID portal saw nearly 4 million login attempts, of which 35,252 succeeded. Konami said then that the credentials probably came from another company's leaked service, and the attackers saw names, addresses, phone numbers and emails. A week earlier Nintendo had reported nearly 24,000 accounts accessed the same way.

| Incident | Date | Records at risk | Passwords | Card data | Cause disclosed |
|---|---|---|---|---|---|
| Konami Style | Dec 2026 | Up to 2.24M registrations, 6M deliveries | Not exposed | Not exposed | No |
| Goldwin Online Store | Dec 2026 | Up to 7,443,198 records | Not in our source | Not in our source | Not in our source |
| Konami ID portal | Jul 2013 | 35,252 accounts accessed | Reused from other leaks | None held | Credential stuffing |

<figure>
  <img src="/assets/images/experimental/konami-style-data-breach-2-24-million-accounts-comparison.svg" alt="Bar chart comparing records at risk in the Goldwin, Konami Style and 2013 Konami ID incidents" width="1200" height="675" loading="lazy">
  <figcaption>Konami's 2026 incident is roughly 60 times larger than its 2013 one, and smaller than Goldwin's breach the same week. Data: Konami, Goldwin via Security Taisaku Lab, CSO Online.</figcaption>
</figure>

The difference between 2013 and 2026 is telling. In 2013 attackers logged in one account at a time with stolen passwords. In 2026 the attacker appears to have reached the store's stored data in bulk, which is why the numbers are 60 times larger even though no passwords were taken. Japanese companies have had a steady run of such disclosures this month, including the much smaller [JERA breach of 428 records](/experimental/jera-data-breach-428-records-japan-power/).

## How do defenders detect this kind of breach?

Konami has published no indicators, and no MITRE ATT&CK techniques are attributed to this incident. The guidance below is general advice for teams that run e-commerce platforms, not a description of what happened at Konami.

### Log sources to watch

- **Database audit logs:** large or unusual `SELECT` queries against customer, order and shipping tables, especially from application accounts at odd hours.
- **Web and WAF logs:** requests to admin panels, export functions or APIs that return customer lists, and bursts of requests from a single source.
- **Egress and network flow data:** unusual outbound volume from database or application servers.
- **Identity logs:** new admin accounts, sign-ins from new locations, and use of service credentials outside their normal hosts.
- **Code and voucher systems:** bulk reads of unredeemed digital codes, which are as valuable as cash.

### Techniques worth hunting for

For public web shops, the ATT&CK techniques most worth reviewing are Exploit Public-Facing Application (T1190), Valid Accounts (T1078), Data from Information Repositories (T1213) and Exfiltration Over Web Service (T1567). Again, Konami has not said any of these applied here; they are where e-commerce breach investigations usually start.

## How do online shops reduce the damage?

1. **Delete what you no longer need.** Data from closed accounts and orders shipped decades ago should be purged or archived offline once legal retention periods end. Security Taisaku Lab makes the same recommendation.
2. **Separate long-term archives from the live shop.** Records kept only for accounting should not be reachable from the web application.
3. **Treat digital codes like money.** Store unredeemed codes encrypted, restrict who and what can read them in bulk, and be ready to revoke and reissue.
4. **Alert on bulk reads.** A query returning millions of customer rows should page someone.
5. **Prepare the customer message before you need it.** Konami's notice told customers what was and was not taken within about a day, which is the part that limits phishing.

The same lesson applied in the [Rakuten Securities breach traced to a test environment](/experimental/rakuten-securities-data-breach-test-environment/): data copied into places that are not the main production system still counts.

## What is still unknown?

- **How the attacker got in.** No entry point, vulnerability or malware has been disclosed.
- **Who did it.** No group has claimed the attack in the sources reviewed, and Konami names no actor.
- **How many people were actually affected.** Both figures are maximums, and the overlap between them is unknown.
- **How many game codes were copied,** and whether Konami will revoke or replace them.
- **When the shop returns.** Konami has given no date.
- **Whether data was published or sold.** No source reports the data appearing on a leak site.

Konami says it will announce any new facts that need to be disclosed. Check its notice directly rather than relying on forwarded messages.

## The bottom line

The Konami Style data breach took no passwords and no card numbers, but it may have taken 23 years of names, birth dates, addresses and orders from up to 2.24 million customers. That is exactly the material that makes a fake Konami refund email believable. Customers should distrust every breach-related message, and every company running an online shop should ask why it still keeps data from 2003.

## Sources

- [Konami Digital Entertainment: notice of unauthorised access to its online shopping service, 17 December 2026 (Japanese)](https://www.konami.com/games/corporate/ja/news/notice/20261217/)
- [NHK: Konami online shop hit by unauthorised access, 18 December 2026 (Japanese)](https://news.web.nhk/newsweb/na/nd-20261218de93976)
- [Security Taisaku Lab: Konami Style cyberattack breakdown, 18 December 2026 (Japanese)](https://rocket-boys.co.jp/security-measures-lab/konamistyle-cyberattack-data-breach-2240000-6000000-20261217/)
- [Beebom: Konami suffers major data breach affecting over 2 million accounts](https://beebom.com/konami-online-japan-store-breach-hits-over-2-million-accounts/)
- [CSO Online: Konami follows Nintendo as victim of illicit login attacks in Japan (2013)](https://www.csoonline.com/article/539234/privacy-konami-follows-nintendo-as-victim-of-illicit-login-attacks-in-japan.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
