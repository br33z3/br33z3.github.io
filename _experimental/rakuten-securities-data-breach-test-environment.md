---
title: "Rakuten Securities Data Breach: Real Data in a Test System"
short_title: "Rakuten Securities Breach"
description: "The Rakuten Securities data breach came from a test environment holding real customer data: login IDs for 11.98M accounts and 4.41M full records exposed."
date: 2026-12-01
order: 185
image: /assets/images/experimental/rakuten-securities-data-breach-test-environment.png
image_alt: "Rakuten Securities data breach summary card showing customer data exposed from a test environment"
tags: [Rakuten Securities data breach, test data management, data masking, Japan, financial services, data breach, phishing]
tldr:
  - "Rakuten Securities says customer information held in a test environment may have leaked on 11 November 2026. It detected unauthorized access on 16 November and announced the incident on 17 November."
  - "Its second report on 24 November counts about 11.98 million accounts with login IDs and branch and customer codes exposed, and about 4.41 million records with names, addresses, bank withdrawal accounts and more."
  - "Passwords and trading PINs were not exposed, and the company had confirmed no unauthorized trades linked to the leak as of 24 November. Japan's FSA ordered a formal report on 19 November."
  - "The root problem is old and preventable: real, reportedly unmasked production data copied into a system built for testing. The entry vector is still not public."
faq:
  - q: "What happened in the Rakuten Securities data breach?"
    a: "An outside party gained unauthorized access to part of Rakuten Securities' internal systems. Customer information stored in a test environment may have leaked on 11 November 2026. The company detected the access on 16 November, blocked it and announced the incident on 17 November."
  - q: "How many Rakuten Securities accounts were affected?"
    a: "The 24 November second report lists about 11.98 million accounts whose login ID and branch and customer codes were exposed, and about 4.41 million records with fuller personal data. Of those 4.41 million, about 1.19 million belong to people who applied but never opened an account, and some people may be counted twice."
  - q: "Were Rakuten Securities passwords leaked?"
    a: "No. Both company notices say no leak of login passwords, trading PINs or other information needed to trade has been confirmed. Login IDs were exposed, so phishing that asks for the matching password is the main risk."
  - q: "What is a test environment and why did it hold real data?"
    a: "A test environment is a copy of a system used to try out changes before they go live. Teleport, citing ITmedia, reported that Rakuten copied real customer data into it for a system upgrade check and that the data had not been masked. Rakuten's own notices do not discuss masking."
  - q: "Has there been fraud from the Rakuten Securities leak?"
    a: "As of the 24 November second report, Rakuten Securities said it had confirmed no unauthorized access or trades caused by this incident. It warned customers about targeted phishing emails, SMS and phone calls."
  - q: "Is Rakuten Securities data being sold on the dark web?"
    a: "No sale has been confirmed. Teleport checked several claims circulating on social media, including a dark web listing and a BreachForums post, and found none that credibly matched this incident."
  - q: "What did the Japanese regulator do about the Rakuten Securities breach?"
    a: "The Financial Services Agency ordered Rakuten Securities on 19 November 2026 to submit a report under the Financial Instruments and Exchange Act and the Act on the Protection of Personal Information. Teleport, citing Asahi, reported that a business improvement order could follow."
  - q: "What should Rakuten Securities customers do?"
    a: "Do not click links in emails or SMS that claim to be from Rakuten Securities, since the company says its emails contain no URLs. Turn on passkey login, consider the temporary trading suspension setting, and contact the support line through a number you already know."
---

Rakuten Securities, one of Japan's largest online brokers, did not lose its customers' data from the production systems that run trades. The data leaked from a test environment, and the company has since raised its count to about 11.98 million accounts with exposed login IDs.

In short: the Rakuten Securities data breach is an intrusion in which an outside party reached a test system that held real customer records, including names, addresses, bank withdrawal accounts and asset balances for about 4.41 million records. Passwords and trading PINs were not exposed, and no fraudulent trades had been confirmed as of 24 November 2026.

* TOC
{:toc}

## What happened in the Rakuten Securities data breach?

Rakuten Securities published its first notice on 17 November 2026. It said it had detected possible unauthorized access by a third party to part of its internal systems on 16 November, blocked the access and fixed the affected part.

The investigation found that customer information managed inside a test environment system may have leaked outside on 11 November. That gives a gap of about five days between the possible leak and detection.

A second report on 24 November revised the figures and added seven new categories of exposed data. The company says it is still investigating the cause together with its parent, Rakuten Group.

<figure>
  <img src="/assets/images/experimental/rakuten-securities-data-breach-test-environment-key-numbers.svg" alt="Three headline figures from the Rakuten Securities data breach: login IDs, personal records and detection gap." width="1200" height="675" loading="lazy">
  <figcaption>The login ID count rose from about 11.25 million in the first notice to about 11.98 million in the second. Data: Rakuten Securities.</figcaption>
</figure>

### What is a test environment?

A test environment is a separate copy of a system where developers try out changes before they reach the live service. It is meant to behave like production but is usually filled with fake or masked data, because it rarely gets the same monitoring and access controls.

### What is data masking?

Data masking replaces real values, such as names or account numbers, with realistic fakes so that a copy of a database is useful for testing but worthless to a thief. Unmasked test data is simply production data in a less protected place.

## How many Rakuten Securities accounts were affected?

The answer depends on which notice you read. The first notice gave maximum figures; the second gave counted ones and split them by category.

| Category | First notice (17 Nov) | Second report (24 Nov) |
|---|---|---|
| Login ID and branch and customer codes only | up to about 11.25M accounts | about 11.98M accounts |
| Fuller personal records | up to about 4.47M accounts | about 4.41M records |
| of which, existing account holders | not split | about 3.22M |
| of which, applicants who never opened an account | not split | about 1.19M |
| Asset balances by product | included above | about 1.68M accounts |
| Self-reported financial asset range | included above | about 2.71M |
| Self-reported income range | included above | about 14,000 |

Rakuten Securities says the same person may appear more than once, and neither notice gives a single total. Some outlets added the categories together and reported 15.72 million or 15.2 million affected accounts; Teleport notes these are its own sums, not company figures.

<figure>
  <img src="/assets/images/experimental/rakuten-securities-data-breach-test-environment-record-counts.svg" alt="Bar chart of Rakuten Securities exposed record counts by data category from the second report." width="1200" height="675" loading="lazy">
  <figcaption>Most exposed accounts lost only identifiers, but 4.41 million records carry the details fraudsters want. Data: Rakuten Securities second report, 24 November 2026.</figcaption>
</figure>

### Why do the numbers keep changing?

First notices in large breaches are usually upper bounds written under time pressure. Here the fuller personal data count fell slightly while the identifier count rose, and the second report also clarified that income and asset fields leaked only as the range a customer picked, not as amounts.

## What data was exposed?

According to the first notice, the fuller records include the branch and customer code, login ID, name in kanji and kana, date of birth, address, phone number, email address, employer, the bank account registered for withdrawals, self-reported income and assets, holdings by product and last login date.

The second report added gender, nationality, fax number, the customer's own deposit account details at Rakuten Securities, account status, registration survey answers and registration progress.

The login ID is the brokerage login, which Rakuten says is different from a Rakuten ID used across the group's other services.

### What was not exposed?

Both notices say no leak of login passwords, trading PINs or other information needed to trade has been confirmed. As of 24 November the company had found no unauthorized access or trades it could attribute to this incident.

Rakuten also says over 90% of daily logins already use passkeys, which cannot be phished the way a password can.

## How did the attackers get in?

Nobody outside the company knows yet. Both official notices say the cause and detailed sequence are still under investigation.

Secondary reporting fills in only part of the picture, and it conflicts:

- Teleport, citing ITmedia on 18 November, reported that Rakuten told reporters the data copied into the test environment had not been masked, that the copy was made through formal internal procedures, and that a vulnerability was exploited.
- Teleport, citing Tokyo Shimbun on 21 November, reported that whether masking was applied was still under investigation, and flagged this as conflicting with the earlier comment.
- Japan Cyber Watch lists both the masking question and the entry route as unknown.
- Teleport reported that the real data had been placed in the test environment to check an internal system upgrade.

None of these points appear in Rakuten Securities' own notices. No group has claimed the attack and no ransom demand has been reported.

<figure>
  <img src="/assets/images/experimental/rakuten-securities-data-breach-test-environment-exposure-path.svg" alt="Six-step flow showing how unmasked production data copied into a test system can be stolen." width="1200" height="675" loading="lazy">
  <figcaption>This is the general pattern behind test-data leaks; Rakuten's specific entry point has not been disclosed.</figcaption>
</figure>

### Is the data on the dark web?

No sale has been confirmed. Teleport looked at several claims shared on X: a dark web listing for 50,000 customers that did not name Rakuten Securities, an aggregator headline saying the data was scattered on the dark web, and a BreachForums claim of 4.5 million records. It found no evidence that any of them matched this incident. It also treats an October claim of 100 million Rakuten member records as unrelated.

## Timeline of the Rakuten Securities breach

<figure>
  <img src="/assets/images/experimental/rakuten-securities-data-breach-test-environment-timeline.svg" alt="Timeline from the October regulator warning to Rakuten Securities' second breach report in November." width="1200" height="675" loading="lazy">
  <figcaption>The regulator's general warning came about five weeks before the leak. Data: PPC via Techno-edge, Rakuten Securities, Teleport.</figcaption>
</figure>

| Date (JST) | Event |
|---|---|
| 7 Oct 2026 | Personal Information Protection Commission (PPC) issues a general warning after repeated large leaks, as reported by Techno-edge |
| 11 Nov | Test environment data may have leaked outside |
| 16 Nov | Unauthorized access detected and blocked |
| 17 Nov | First public notice |
| 18 Nov | Rakuten Bank shares fall 19% intraday, per The Star citing Bloomberg |
| 19 Nov | FSA orders a report; customer emails begin, per Teleport |
| 20 Nov | Finance Minister Katayama calls it extremely regrettable, per Teleport citing Kyodo |
| 24 Nov | Second report with revised counts and seven new data categories |

### What did the regulators do?

The Financial Services Agency (FSA) ordered Rakuten Securities on 19 November to submit a report under the Financial Instruments and Exchange Act and the Act on the Protection of Personal Information, according to Teleport and Japan Cyber Watch. Teleport describes the order as a first step rather than a penalty and, citing Asahi, says a business improvement order could follow.

The PPC warning of 7 October did not name any company. Techno-edge reported that it restated that personal data no longer needed should be deleted, and pointed to a standing PPC Q&A that lists options such as not using personal data as test data, or replacing parts of it with other data.

### What did the markets do?

The Star, citing Bloomberg, reported that Rakuten Bank shares sank 19% on 18 November, their biggest intraday fall since the 2023 listing, and that parent Rakuten Group slid as much as 7.5%. The same article said several Japanese financial firms, including SMBC Nikko Securities and Daiwa Securities Group, had reported data leaks in recent weeks.

## Who is affected and how can I check?

Rakuten Securities says it has identified the affected customers and is contacting them individually by email. Its notices stress that its emails contain no URLs and that it does not ask for personal or login information by phone.

If you hold or applied for a Rakuten Securities account, assume your login ID, name and contact details may be known to fraudsters, whether or not you get an email. People who started an application but never finished it are included in the 1.19 million figure.

## How does it compare with other breaches?

This leak sits between two familiar patterns: the identity-registry breach and the brokerage account-takeover wave.

| | Rakuten Securities (Nov 2026) | Denmark CPR registry (Oct 2026) | Rakuten Securities phishing losses (2025) |
|---|---|---|---|
| Where data sat | Test environment with real customer data | National population register | Customer accounts |
| How access happened | Under investigation | A private company's legitimate access was misused, with CPR numbers brute-forced | Phishing and similar attacks on customers |
| Scale | About 11.98M login IDs, 4.41M fuller records | About 8.8M people, roughly 80% of the register | Not stated in the source reviewed |
| Money moved | None confirmed as of 24 Nov | Not reported | Unauthorized trades with customer assets |
| Main follow-on risk | Targeted phishing using real account details | Fraud calls quoting name, address and ID number | Further takeovers |

The Danish case, as reported by BleepingComputer, shows what happens when a trusted access path is abused: the data owner's own defenses never see an outsider. The 2025 case, per ScanNetSecurity, led Rakuten Securities to announce case-by-case compensation on 2 May 2025 and a formal compensation policy on 25 July 2025 for losses from phishing-driven unauthorized access. That history matters now, because a leaked login ID plus a convincing phish is exactly the starting point those 2025 attacks needed.

For other recent cases where the weak point was a system outside the main production stack, see our breakdowns of the [SAP Project Granite source code breach](/experimental/sap-project-granite-github-token-breach/) and the [KARTE vendor breach that leaked 754 companies' keys](/experimental/karte-breach-plaid-integration-keys-754-companies/).

## How can defenders detect test-environment data exposure?

The sources publish no indicators of compromise and no MITRE ATT&CK mapping for this incident, so detection advice here is general. It applies to any organisation that keeps copies of production data outside production.

### Find the data first

You cannot alert on theft from a system you do not know holds sensitive data. Run data discovery scans across test, staging, QA and analytics stores for real identifiers: national ID formats, bank account numbers, real customer email domains and production customer IDs.

### Watch the copy jobs

Log every export from production databases and every restore into a non-production environment, with who approved it. A copy of millions of customer rows into a test database should be a reviewed, rare event, not routine.

### Log sources and behaviours to monitor

- Database audit logs in non-production for large `SELECT` volumes or full-table reads by unusual accounts.
- Network flow logs for outbound transfers from test subnets, which often have little legitimate reason to send large volumes to the internet.
- Identity provider logs for logins to test systems from new locations or by accounts outside the project team.
- Cloud storage access logs for snapshots or backups of test databases being shared or downloaded.

If you map hunts to ATT&CK, data theft from a repository like this generally falls under Data from Information Repositories (T1213) and Exfiltration Over Web Service (T1567). These are hunting suggestions, not techniques the sources attribute to this attacker.

## How to prevent a test environment data leak

1. **Stop copying real data into test.** Use synthetic data where possible; it removes the risk rather than reducing it.
2. **Mask or tokenize when real data is unavoidable.** Apply masking before the data leaves production, not after it lands in test, and verify the result.
3. **Make test copies temporary.** Delete production-derived data when the test ends; the PPC's own guidance is to delete personal data no longer needed.
4. **Apply production controls to any system holding real data.** Same monitoring, same access reviews, same patching, whatever the system is called.
5. **Require approval and logging for every production export.** Include record counts and the destination system in the approval.
6. **Limit network egress from non-production.** Test systems rarely need open outbound internet access.
7. **Prepare customer-facing phishing defences.** Passkeys, account lock features and URL-free email policies, all of which Rakuten already had, limit the damage when identifiers leak.

### What should customers do?

- Do not click links in emails or SMS that claim to come from Rakuten Securities; the company says its emails contain no URLs.
- Turn on passkey login if you have not already.
- Consider the temporary trading and service suspension setting, available after login.
- Treat calls that quote your account details as suspect, and call back on the official support number you find yourself.

For a wider look at how attackers turn leaked details into convincing lures, see our analysis of [Microsoft 365 outage phishing](/experimental/microsoft-365-outage-phishing-held-messages-lure/).

## What is still unknown?

- **The entry vector.** Rakuten's notices say only that the cause is under investigation. A reported comment about an exploited vulnerability has not been confirmed in an official notice.
- **Masking.** One report says the data was not masked; a later one says that is under investigation.
- **How much left.** The notices say data may have leaked, not that a specific volume was confirmed stolen.
- **Who did it.** No actor has been named or has claimed it.
- **Compensation.** Teleport reports that Rakuten declined to answer questions on compensation for this leak; widely shared screenshots of a 50% policy relate to 2025 account takeovers, not this incident.
- **Regulatory outcome.** The FSA report and any follow-up action are still pending.

## The bottom line

The Rakuten Securities data breach is not a story about an exotic exploit; it is a story about real customer data sitting in a place built for experiments. Whatever the entry point turns out to be, unmasked production data in a test environment turned a test-system intrusion into exposure of more than 11 million accounts. If your organisation copies production data into non-production systems, find those copies this week and treat each one as production.

## Sources

- [Rakuten Securities: notice of unauthorized access, 17 November 2026 (Japanese)](https://www.rakuten-sec.co.jp/web/info/info20261117-02.html)
- [Rakuten Securities: second report, 24 November 2026 (Japanese)](https://www.rakuten-sec.co.jp/web/info/info20261124-04.html)
- [Teleport Data is CITY: Rakuten Securities leak coverage](https://teleport.jp/dataiscity/en/news-rakuten-sec-leak/)
- [Japan Cyber Watch: Rakuten Securities test environment data leak](https://japancyberwatch.com/articles/rakuten-securities-test-environment-data-leak-2026)
- [Techno-edge: the PPC warning before the Rakuten Securities leak (Japanese)](https://www.techno-edge.net/article/2026/11/19/5772.html)
- [ScanNetSecurity: Rakuten Securities unauthorized access, up to 11.25 million accounts (Japanese)](https://scan.netsecurity.ne.jp/article/2026/11/20/56863.html)
- [The Star: Rakuten Bank shares tank as securities arm faces data breach](https://www.thestar.com.my/business/business-news/2026/11/18/rakuten-bank-shares-tank-as-securities-arm-faces-data-breach)
- [BigGo Finance: revised Rakuten Securities breach figures](https://finance.biggo.com/news/d001b981-bed7-46bd-95e4-3a083a1cd213)
- [BleepingComputer: Denmark population registry data breach affects 8.8 million people](https://www.bleepingcomputer.com/news/security/denmark-population-registry-data-breach-affects-88-million-people/)
- [ScanNetSecurity: Rakuten Securities compensation policy for 2025 phishing losses (Japanese)](https://scan.netsecurity.ne.jp/article/2025/07/31/53335.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
