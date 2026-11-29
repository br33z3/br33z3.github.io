---
title: "KARTE Breach: One Vendor Hack, 754 Companies' Keys Leaked"
short_title: "KARTE Breach"
description: "KARTE breach: an intrusion at Japan's PLAID leaked integration keys of 754 companies and put tens of millions of customer records at risk. What to do now."
date: 2026-11-29
order: 107
image: /assets/images/experimental/karte-breach-plaid-integration-keys-754-companies.png
image_alt: "KARTE breach at PLAID exposing integration keys and customer data of 754 Japanese companies"
tags: [KARTE breach, PLAID, supply chain attack, third-party risk, API key rotation, data breach, Japan]
tldr:
  - "Attackers broke into PLAID, the Tokyo company behind the KARTE customer experience platform, early on 13 November 2026. KARTE has been fully shut down since that day, with a staged restart targeted for mid-January 2027."
  - "PLAID says integration credentials (secret keys and access tokens) of 754 customer companies leaked, plus imported customer data of 570 companies, analytics data of 487 and cache data of up to 409."
  - "Client companies have disclosed huge record counts, including DHC at about 19.11 million, JINS at up to about 18.29 million and SMBC at up to about 14 million. Most are upper bounds and exclude card numbers and passwords."
  - "Shutting KARTE down does not disable keys that already leaked. Every affected company must revoke each key at the service that issued it and review that service's logs."
faq:
  - q: "What is the KARTE breach?"
    a: "It is an intrusion into PLAID, Inc., the Japanese company that runs the KARTE customer experience platform. Starting early on 13 November 2026, an attacker used a server vulnerability to steal credentials, read PLAID's databases and access its admin console, exposing data that hundreds of client companies had loaded into KARTE."
  - q: "How many companies were affected by the KARTE breach?"
    a: "PLAID's 20 November results list 754 companies whose integration credentials leaked, 570 whose imported data leaked, 487 whose analytics data leaked and up to 409 whose cache data may have leaked. The categories overlap, so they cannot be added together."
  - q: "Which companies were affected by the KARTE data breach?"
    a: "Disclosures include DHC, JINS, ZOZO, Sumitomo Mitsui Banking Corporation, MUFG Bank, Marui Group, World, Francfranc, RIZAP, Shimamura, Golf Digest Online, CAMPFIRE, New Balance Japan, Nikkei and JCB. Roundups by Japanese security sites list more than 100 companies and are still growing."
  - q: "Were credit card numbers or passwords leaked in the KARTE breach?"
    a: "Most affected companies say card numbers, passwords and bank account details were not involved. The leaked fields vary by company and include names, email addresses, dates of birth, gender, member IDs, postal codes and purchase data."
  - q: "When will KARTE come back online?"
    a: "PLAID said on 20 November 2026 that it is targeting a staged restart in mid-January 2027, after structural changes and third-party verification. It will not bill customers for November or for the suspension period."
  - q: "Who hacked PLAID KARTE?"
    a: "PLAID has not named the attacker, and no group has been credibly linked to the intrusion in the sources reviewed for this article. PLAID describes the entry point only as a vulnerability in internal processing on a public route."
  - q: "What should a company that used KARTE do now?"
    a: "Revoke every secret key and access token that was registered in KARTE at the service that issued it, issue least-privilege replacements, review those services' logs from 12 November 2026 onward, and warn customers about phishing that impersonates the company or PLAID."
  - q: "Did former KARTE customers lose data too?"
    a: "Yes. PLAID admitted that data from companies whose contracts had ended was still stored because of manual-operations and management failures, and that this data is in scope. Peach Aviation, for example, reported data left over from a contract that ended in August 2025."
---

A single intrusion at one Tokyo marketing vendor has led more than 100 Japanese companies, including two of the country's three megabanks, to warn customers about leaked data. The record counts are startling: about 19.11 million at DHC alone. But the bigger risk may be the 754 sets of secret keys that let KARTE talk to its clients' other systems.

In short: the KARTE breach is an attack on PLAID, Inc., operator of the KARTE customer experience platform, detected on 13 November 2026. The attacker stole credentials, read PLAID's databases and leaked integration keys for 754 client companies plus customer data held for hundreds more. KARTE has been offline ever since.

This article covers what happened, which companies are affected, why the leaked keys matter more than the headlines suggest, and what defenders should do first.

* TOC
{:toc}

## What is KARTE and who is PLAID?

KARTE is a customer experience (CX) platform made by PLAID, Inc., a Tokyo company listed on the TSE Growth market. A CX platform is a service that a company embeds in its website and apps to measure visitors in real time and send them targeted messages, pop-ups and notifications.

To do that, client companies load their own member data into KARTE and connect it to other services. Japan Cyber Watch lists the usual connections as messaging channels, advertising platforms, data warehouses and notification tools. Each connection needs a credential: a secret key or access token that lets KARTE read from or write to that service.

That design makes KARTE a classic concentration point. One vendor holds customer data and working keys for hundreds of brands at once. When it falls, every brand falls with it.

## What happened in the KARTE breach?

According to PLAID's own notice of 16 November 2026, a third party exploited a vulnerability in a PLAID server in the early hours of 13 November (Japan time). The attacker stole credentials used to connect to systems and databases, read data out of those databases, and then used the stolen credentials to take over a PLAID account and reach the KARTE admin console.

PLAID's 20 November update narrows the entry point slightly. It describes a vulnerability in some internal processing on a public route, attacked intermittently across multiple routes. PLAID has not named the product, the vulnerability or the attacker.

<figure>
  <img src="/assets/images/experimental/karte-breach-plaid-integration-keys-754-companies-attack-path.svg" alt="Five-stage flow from a public route flaw to exposed KARTE integration keys" width="1200" height="675" loading="lazy">
  <figcaption>PLAID describes a five-step path from a public-facing flaw to its admin console and the keys stored there. Data: PLAID.</figcaption>
</figure>

### How fast did PLAID respond?

PLAID detected the access at 08:59 JST on 13 November and invalidated the stolen credentials. From about 14:27 it began stopping servers and switched KARTE to maintenance mode; Rescana, relaying PLAID's status page, puts the emergency shutdown of all KARTE projects at 14:44. Containment, including blocking the attack source, was complete at about 15:23.

PLAID says there has been no new intrusion since containment. Network isolation was finished on 15 November, the same day PLAID asked customers to invalidate their integration keys.

<figure>
  <img src="/assets/images/experimental/karte-breach-plaid-integration-keys-754-companies-timeline.svg" alt="Timeline of the KARTE breach from detection on 13 November to a planned January 2027 restart" width="1200" height="675" loading="lazy">
  <figcaption>Detection to containment took about six and a half hours; the restart is still roughly two months away. Data: PLAID, Rescana.</figcaption>
</figure>

## What data leaked from KARTE?

PLAID's 16 November notice confirmed three kinds of leaked data. The 20 November results, finalised on 19 November, added counts of affected client companies and two more categories.

| Data type | What it is | Companies affected | Contains personal data? |
|---|---|---|---|
| Integration credentials | Secret keys and access tokens linking KARTE to other services | 754 | No, but grants access to services that do |
| Imported data | Member data clients loaded into KARTE's linking tables | 570 | Yes |
| Analytics data | Page views, clicks, derived fields such as member rank | 487 | Partly |
| Cache data | Temporary identifiers, possibly personal data | Up to 409 | Possibly |
| KARTE account emails | Login addresses of KARTE users | 79,249 addresses | Yes |
| PLAID contact records | Names and emails from sales and support work | 45,816 records | Yes |

The categories overlap, so the company counts cannot be added together. PLAID treats all cached data from the attack window as potentially leaked because it cannot tell which cache entries the attacker read.

<figure>
  <img src="/assets/images/experimental/karte-breach-plaid-integration-keys-754-companies-affected-companies.svg" alt="Four figures showing how many KARTE client companies were hit per data type" width="1200" height="675" loading="lazy">
  <figcaption>More companies lost integration keys than lost customer data. Data: PLAID, 20 November 2026.</figcaption>
</figure>

### Why do the integration keys matter most?

The keys contain no personal data, which is why they rarely make headlines. But a valid key is a login. Japan Cyber Watch notes that PLAID itself warned of unintended writes or leaks in connected services if keys are not invalidated.

Rescana puts the core problem plainly in its advisory: shutting down KARTE does not disable keys that have already leaked. A token for an email platform or data warehouse keeps working until the company that owns it revokes it at the source. As of 29 November, Japan Cyber Watch lists misuse of the leaked keys as still unknown.

## Which companies were affected by the KARTE breach?

Disclosures started on 17 November and have not stopped. Cybersecurity-info had confirmed 30 companies from official announcements by 27 November, while Security Measures Lab (Rocket Boys) maintains a roundup with well over 100 entries.

<figure>
  <img src="/assets/images/experimental/karte-breach-plaid-integration-keys-754-companies-largest-disclosures.svg" alt="Bar chart of the seven largest company-reported record counts linked to the KARTE breach" width="1200" height="675" loading="lazy">
  <figcaption>Record counts are each company's own upper bound and do not equal people affected. Data: Cybersecurity-info, Japan Cyber Watch.</figcaption>
</figure>

Some notable disclosures, in each company's own units:

- **DHC:** about 19.11 million records, including names, email addresses and dates of birth. DHC says no card data was included.
- **JINS:** up to about 18.29 million member records, as INTERNET Watch reported on 18 November, with email, surname, birth date and postal code.
- **ZOZO:** about 15.18 million ZOZOTOWN and about 13.93 million WEAR users, mostly member IDs, age, gender and postal code.
- **SMBC:** up to about 14 million records of date of birth, age band and gender, not linked to names.
- **MUFG Bank:** about 6.5 million records of gender, age and region. The bank says its own systems were not breached.
- **Marui Group:** about 8.83 million Marui records plus about 8.5 million Epos Card records. About 60,000 may include name, age, income and cash-advance limit.
- **Francfranc:** up to about 5.98 million member records and about 4 million purchase records.
- **New Balance Japan:** up to about 3.74 million records announced on 26 November, with about 120,000 hashed email addresses.

Japan Cyber Watch also reports Nikkei at 5,399,986 confirmed Nikkei ID records and Peach Aviation at up to about 9.44 million records left over from a contract that ended in August 2025. The Peach figure comes from that one source only.

### Can the numbers be added up?

No. Some companies count records, some count accounts, some count people, and many give a maximum. MUFG's group entities, for example, are reported differently by different trackers. Anyone quoting a single "total victims" number for the KARTE breach is guessing.

## How does the KARTE breach compare with earlier vendor attacks?

The pattern is familiar: compromise one vendor, inherit its customers. What changes is what the vendor held.

| Incident | Vendor role | What the attacker gained | Main customer action |
|---|---|---|---|
| KARTE breach (Nov 2026) | CX and marketing platform | Customer data plus keys to connected services | Revoke keys at each issuing service |
| [OPTIMJACK, Optimizely](/experimental/optimjack-optimizely-supply-chain-attack/) | Script delivered into client websites | Code running in shoppers' browsers | Lock down third-party scripts with CSP |
| [Key Eater](/experimental/key-eater-entra-id-app-credentials-msp-attack/) | MSP application credentials | Sign-in as trusted apps in client tenants | Rotate app secrets, review service principals |
| [wfx-loot](/experimental/wfx-loot-github-actions-secret-stealer/) | CI pipelines | Secrets from build environments | Rotate every CI secret |

KARTE sits closest to Key Eater: the long-term damage depends less on what was read and more on which stored credentials stay valid. Our analysis of the [n0n extortion group's vendor breaches](/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach/) shows the same shape, where brands such as Visa and Chase pointed at a third party they had trusted with data.

## Who is affected and how to check exposure

There are three groups to think about.

1. **Current KARTE clients.** PLAID has contacted affected companies individually and began handing over detailed data on 24 November.
2. **Former KARTE clients.** PLAID admitted that data of companies whose contracts had ended was still stored because of manual-operations and management failures. If your company ever used KARTE, assume you may be in scope and ask PLAID directly.
3. **End customers of those brands.** PLAID acts as a processor and says it cannot tell individuals whether they are included. They must ask the brand they shop with.

For a company, the fastest exposure check is an inventory: list every key, token and webhook ever registered in KARTE, including ones created by agencies or former staff.

## How to detect misuse of leaked KARTE keys

PLAID has published no indicators of compromise and no MITRE ATT&CK mapping. In our own mapping, the main risk to clients is Valid Accounts (T1078): an attacker using a legitimate, stolen token against a connected service. Look for:

- **API activity from new sources:** calls with a KARTE-registered key from IP addresses, ASNs or user agents that are not PLAID's, starting 12 November 2026 00:00 UTC, as Rescana advises.
- **Activity while KARTE is down:** KARTE has been offline since 13 November, so any use of a KARTE-only key after that date deserves investigation.
- **Unexpected writes:** new segments, campaigns, message sends, webhook changes or exports in email, LINE, advertising and data warehouse services.
- **Bulk reads:** large exports or query spikes in warehouses that KARTE could reach.
- **Phishing:** PLAID has warned of emails impersonating PLAID. Expect lures that reuse leaked customer fields such as names and birthdays.

## What should affected companies do now?

1. **Revoke every KARTE-linked key at its source.** Do it in the issuing service's admin console, not in KARTE.
2. **Issue least-privilege replacements** and hold them back until PLAID confirms it is safe to reconnect, as Rescana recommends.
3. **Review connected service logs** from 12 November 2026 onward for the behaviours listed above.
4. **Map what you loaded into KARTE** and compare it with the detailed data PLAID is now handing over.
5. **Notify customers and regulators.** Several companies are reporting to Japan's Personal Information Protection Commission and setting up hotlines.
6. **Warn customers about phishing** and state clearly that you will never ask for passwords.
7. **Fix your vendor offboarding.** Require written proof of data deletion when a contract ends; PLAID's retained data shows why.

## Is the KARTE breach as bad as the numbers suggest?

Not in every case. Many disclosures are upper bounds of records, not confirmed victims. Several large ones, such as SMBC and MUFG Bank, cover attributes like age band and gender without names. Most companies say card numbers and passwords were not exposed.

The financial hit to PLAID is real. Japan Cyber Watch reports that PLAID cut its revenue forecast from 20.8 billion yen to 18.5 billion yen and now expects an operating loss of 0.9 billion yen instead of a 1.6 billion yen profit.

## What is still unknown?

- **The vulnerability.** PLAID has not named the software or flaw.
- **The attacker.** No one has been named, and no extortion claim appears in the sources reviewed here.
- **Key misuse.** Whether any of the 754 companies' keys were used is not public.
- **The true scale.** Company totals mix records, accounts and people, and new disclosures keep arriving.
- **Police status.** PLAID's 16 November notice says reports to the PPC and police consultation are in progress; its 20 November release does not update this.

## The bottom line

The KARTE breach is Japan's clearest example yet of how one marketing vendor can become a single point of failure for hundreds of brands. The headline record counts matter, but the 754 sets of leaked integration keys are the part defenders can still act on. Revoke them at the source, check the logs, and treat every former vendor as a place your data may still live.

## Sources

- [PLAID: Notice and apology on unauthorized access and possible information leakage (16 November 2026, updated 20 November)](https://plaid.co.jp/news/20261116/)
- [PLAID: Investigation results and service restart outlook (20 November 2026)](https://plaid.co.jp/news/20261120/)
- [PLAID: Guidance for customers of companies that formerly used KARTE](https://plaid.co.jp/notice/202611-faq-exusers/)
- [INTERNET Watch: Unauthorized access to PLAID's KARTE affects many companies (18 November 2026)](https://internet.watch.impress.co.jp/docs/news/2157316.html)
- [Rescana: PLAID KARTE unauthorized access, rotate keys (17 November 2026)](https://www.rescana.com/post/plaid-karte-unauthorized-access-shutdown-rotate-keys-prepare-now)
- [Japan Cyber Watch: KARTE breach and the keys Japanese companies gave a marketing platform (updated 29 November 2026)](https://japancyberwatch.com/articles/karte-plaid-breach-integration-keys-2026)
- [Cybersecurity-info: KARTE client disclosures (updated 27 November 2026)](https://cybersecurity-info.com/news/plaid-karte-unauthorized-access-clients/)
- [Security Measures Lab: KARTE affected companies roundup (updated 26 November 2026)](https://rocket-boys.co.jp/security-measures-lab/karte_unauthorized_access_affected_companies_roundup_2026/)
- [SmartScope: Francfranc potential leak of up to 5.98 million records (17 November 2026)](https://smartscope.blog/en/blog/francfranc-potential-leak-up-approximately-5-98-million-2026/)
- [BigGo Finance: DHC reports 19.11 million records (18 November 2026)](https://finance.biggo.com/news/8f17def2-df4c-4ca8-9bb3-030ac79c2bf7)
- [BigGo Finance: MUFG Bank reports 6.5 million records (18 November 2026)](https://finance.biggo.com/news/cbde3578-4c02-49d1-9fb7-0c5bcc6307b0)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
