---
title: "Buda Data Breach: One Guessed Password, 190,000 Users"
short_title: "Buda Breach"
description: "The Buda data breach exposed names and ID numbers of about 190,000 crypto users after an attacker guessed a partner's password on its Odoo accounting system."
date: 2026-12-02
order: 216
image: /assets/images/experimental/buda-data-breach-odoo-guessed-password.png
image_alt: "Buda data breach summary card showing a guessed Odoo password exposing 190,000 crypto exchange users"
tags: [Buda data breach, crypto exchange, Odoo, third-party risk, password guessing, phishing, Latin America]
tldr:
  - "Buda, a crypto exchange serving Chile, Colombia and Peru, says an attacker guessed the password of an external collaborator's account on its Odoo accounting system and copied billing data."
  - "About 190,000 people are affected. All lost their name, national ID number and billed commissions; some Colombian users also lost email, phone and address, and some Peruvian users lost their address."
  - "Buda detected and blocked the access on 19 November 2026 and published its notice on 26 November. It says the exchange platform, wallets, funds, passwords and balances were not touched."
  - "No attacker, ransom demand or leak has been reported. The practical risk now is phishing and impersonation that quotes a victim's real ID number."
faq:
  - q: "What happened in the Buda data breach?"
    a: "An attacker guessed the password of an external collaborator's account on Odoo, the accounting system Buda uses, and copied billing records. Buda detected and blocked the access on 19 November 2026 and disclosed the incident on 26 November."
  - q: "How many Buda users were affected?"
    a: "Buda says about 190,000 people in Chile, Colombia and Peru were affected. It has not published a breakdown by country."
  - q: "Were crypto funds stolen from Buda?"
    a: "No, according to Buda. The company says it found no evidence of access to the exchange platform, wallets, funds or client accounts, and that the accounting system does not store passwords or balances."
  - q: "What data was exposed in the Buda breach?"
    a: "All affected people had their name, national ID number and billed commissions exposed. Some Colombian users also lost email, phone number and usually address, some Peruvian users lost their address, and a small number of Buda collaborators and suppliers lost contact details. Copies of identity documents were not affected."
  - q: "What is Odoo and why was it involved?"
    a: "Odoo is a business software suite that includes accounting. Buda used it as its accounting system, so it held customer billing records, and that is the system the attacker logged in to."
  - q: "What should Buda users do now?"
    a: "Buda advises turning on its dynamic key (clave dinamica), changing the password if it is reused on other sites, and treating unexpected emails with suspicion. Expect phishing that quotes your real ID number or commission history."
  - q: "Who hacked Buda?"
    a: "No one has been named. No group has claimed the attack, and no ransom demand or leaked data had been reported in the sources reviewed as of 1 December 2026."
  - q: "Could two-factor authentication have stopped the Buda breach?"
    a: "Buda has not said whether the collaborator account had two-factor authentication. A guessed password alone does not pass a second factor, and Odoo lets administrators enforce two-factor authentication for all users."
---

An attacker did not need malware, an exploit or a stolen laptop to reach the personal data of about 190,000 crypto exchange customers. According to the company's own notice, they guessed one password belonging to an outside collaborator and logged in to the accounting system.

In short: the Buda data breach is a November 2026 incident in which an attacker guessed the password of an external collaborator's account on Odoo, the accounting software used by Latin American crypto exchange Buda.com, and copied billing data on about 190,000 people in Chile, Colombia and Peru. Names, national ID numbers and billed commissions were exposed. Buda says wallets, funds, passwords and balances were not.

This article covers what happened, who is affected, why an accounting system holds this data, how the breach compares with other recent third-party incidents, and what security teams should change.

* TOC
{:toc}

## What happened in the Buda data breach?

Buda says an unauthorised person accessed its Odoo accounting system during November 2026 by using the password of an external collaborator. Cointelegraph, The Paypers and crypto.news all report that the password was guessed rather than stolen by malware or phishing.

Buda detected and blocked the access on 19 November. Its security notice, signed by co-founder Juan Ignacio Donoso, was published on the company blog on 26 November under the title "Incidente de seguridad en el sistema de contabilidad externo" (security incident in the external accounting system). English-language coverage followed on 30 November and 1 December.

### What Buda has said

The notice is short and structured as what happened, what data could have been copied, what was not affected, what Buda did, and what users can do. Cointelegraph quotes Donoso: "We have not found any evidence of access to the platform, wallets, funds" or client accounts.

Buda has not named the collaborator, the attacker or the date the attacker first logged in. Cointelegraph says it asked Buda for comment; no reply had been reported.

<figure>
  <img src="/assets/images/experimental/buda-data-breach-odoo-guessed-password-attack-chain.svg" alt="Five-stage diagram of the Buda breach from a guessed collaborator password to phishing risk." width="1200" height="675" loading="lazy">
  <figcaption>No exploit was involved: a guessed login on the accounting system was enough to copy billing data. Data: Buda security notice.</figcaption>
</figure>

## Who is Buda?

Buda.com is a cryptocurrency exchange founded in 2015 and based in Santiago de Chile. Its website says it runs crypto markets in Chile, Colombia and Peru and lists more than 800,000 accounts created and more than 3 billion US dollars in volume transacted.

Its own footer says Buda.com SpA and its affiliates are not entities regulated by the local financial regulator. In Chile, the company says it is in the process of joining the CMF, the financial market commission, under the country's Fintech Law.

### Is 190,000 a quarter of Buda's users?

Cointelegraph calculates that the breach may have touched nearly a quarter of the customer base, based on the 800,000 figure. That is Cointelegraph's inference. Buda's website counts accounts ever created, which is not the same as active customers, so the real share could be higher or lower.

## What data was exposed, and what was not?

Exposure differs by country. Buda's notice gives the following breakdown, and crypto.news and Cointelegraph report the same fields.

| Group | Data exposed |
|---|---|
| All ~190,000 affected people | Name, national ID number (cedula or DNI), billed commissions |
| Some users in Colombia | Email, phone number and, in most cases, address |
| Some users in Peru | Address |
| A small number of Buda collaborators and suppliers | Contact information |

Buda lists these as not affected: the Buda.com platform, wallets, funds, passwords, dynamic keys, balances and identity documents. The difference matters. Cointelegraph and The Paypers say ID document numbers were exposed; Buda's notice says copies of the documents themselves were not. Both statements are true.

### What are billed commissions?

Billed commissions are the trading fees Buda invoiced to a customer. An accounting system needs them to issue invoices. For an attacker, they reveal that a person trades crypto and roughly how actively, which helps pick targets for scams.

<figure>
  <img src="/assets/images/experimental/buda-data-breach-odoo-guessed-password-numbers.svg" alt="Key figures from the Buda data breach: 190,000 people, three countries, zero wallets accessed." width="1200" height="675" loading="lazy">
  <figcaption>The scale is large, but Buda says the attacker never reached the exchange platform. Data: Buda notice and website.</figcaption>
</figure>

## Why did an accounting system hold customer data?

Odoo is a business software suite whose modules include accounting and invoicing. An exchange that charges trading fees has to invoice them, and Buda's notice shows its accounting records held each customer's name and national ID number next to the commissions billed. So the accounting system ended up with a second copy of identity data that also lives in the exchange's main platform.

This is the core lesson of the incident. Buda's platform, where funds and wallets live, appears to have held up. The second copy of customer identity, kept for bookkeeping in a separate tool and reachable by outside collaborators, did not.

### What is an external collaborator account?

An external collaborator account is a login given to someone outside the company, such as an outsourced accountant or a consultant, so they can work inside a company system. These accounts often sit outside the controls applied to employees, such as single sign-on, device checks and joiner-and-leaver processes.

## How did the attacker get in?

By guessing a password, according to every source reviewed. MITRE ATT&CK, the public catalogue of attacker techniques, calls this T1110.001 Password Guessing: an attacker with no prior knowledge of a valid credential tries likely passwords, sometimes from lists of common ones, against an account.

What is not known is just as important. Shattered notes it is unknown whether multi-factor authentication was required on partner accounts, and Buda has not said whether the password had been reused elsewhere. No source describes an exploit, malware or a vulnerability in Odoo. Nothing in the reporting suggests a flaw in Odoo itself.

### Which ATT&CK techniques fit?

Based only on what Buda has disclosed, the techniques below describe the chain. They are a defender's mapping, not a published vendor analysis.

| Technique | ID | How it applies |
|---|---|---|
| Password Guessing | T1110.001 | The collaborator's password was guessed |
| Valid Accounts | T1078 | The attacker logged in as a legitimate user |
| Trusted Relationship | T1199 | Access came through a third-party collaborator |
| Data from Information Repositories | T1213 | Billing records were read from the accounting system |

## Timeline of the Buda breach

The timeline is short on detail at the start, because Buda has not said when the attacker first logged in.

<figure>
  <img src="/assets/images/experimental/buda-data-breach-odoo-guessed-password-timeline.svg" alt="Timeline of the Buda breach from Odoo access in November to press coverage on 30 November." width="1200" height="675" loading="lazy">
  <figcaption>Buda disclosed seven days after it blocked the access; the start date of the intrusion is still unknown. Data: Buda notice, Cointelegraph, crypto.news.</figcaption>
</figure>

- **November 2026 (exact date unknown):** the attacker logs in to Odoo with the guessed collaborator password.
- **19 November:** Buda detects and blocks the access and changes the credentials.
- **26 November:** Buda publishes its security notice in Spanish.
- **30 November:** Cointelegraph, crypto.news and Shattered report the breach in English.
- **1 December:** The Paypers reports it. No regulator has been named publicly.

Cointelegraph and The Paypers write that the access occurred and was stopped on 19 November. Buda's notice only says it happened during November and was blocked on 19 November, so the dwell time, meaning how long the attacker had access, is not public.

## Who is affected and how can users check?

Buda says it is contacting affected people, and the notice covers customers in Chile, Colombia and Peru plus a small group of its own collaborators and suppliers. There is no public lookup tool and no per-country count.

If you have ever traded on Buda and were billed commissions, assume your name and ID number may be in the copied data until Buda tells you otherwise. Colombian users should also assume email, phone and address exposure.

### What Buda tells users to do

Buda's notice gives three pieces of advice:

1. Turn on the dynamic key (clave dinamica). crypto.news describes it as two-factor authentication.
2. Change your Buda password if you use the same one on other sites.
3. Be careful with emails that try to trick you.

## Is this a serious breach?

For funds, Buda says no harm was done. For identity, it is serious. A national ID number plus a name is the starting point for account-opening fraud and convincing impersonation in all three countries, and it cannot be rotated like a password.

The other risk is targeted phishing. A message that quotes a victim's real ID number and real trading fees will look official, which is why Buda's own notice warns users about deceptive emails. Crypto users are attractive targets for this kind of scam because they hold assets that can be moved quickly.

## How does it compare with other recent third-party breaches?

The Buda incident fits a pattern seen repeatedly in late 2026: the main platform holds, and a supplier or side system leaks the data. The details below come from our earlier coverage of each case.

| Incident | Entry point | People affected | Most sensitive data | Funds or cards taken |
|---|---|---|---|---|
| Buda (Nov 2026) | Guessed password on Odoo collaborator account | ~190,000 | National ID numbers | No, per Buda |
| [Flight Centre](/experimental/flight-centre-data-breach-booking-system/) | Unnamed hotel booking supplier | ~500,000 names, per CEO | Some passport details | No card data found |
| [Bazaarvoice](/experimental/bazaarvoice-data-breach-dm-noel-leeming/) | Not disclosed | No figure | Order numbers and values | No |
| [Todoist](/experimental/todoist-breach-stolen-credential-production-access/) | Stolen version control credential | About 6% of users | Legacy password hashes | Not applicable |

### What sets Buda apart

Two things. First, the entry point is unusually plain: a guessable password, not a supply-chain implant or a zero-day. Second, the data type is worse than most vendor leaks. Email addresses and order values age quickly; a national ID number does not.

It is also a contrast with the [Binance hack](/experimental/binance-hack-6-3-billion-fake-job-interview/), where attackers went straight for wallet infrastructure. At Buda the wallets were not reached, but the attacker left with something that can be monetised more slowly through fraud.

## How do you detect password guessing on a business app like Odoo?

MITRE's detection guidance for T1110.001 looks for runs of failed sign-ins against the same or similar accounts, and for many failures from external sources followed by a success from the same IP address. Apply that to every business application exposed to the internet, not only your identity provider.

### Log sources to collect

- **Application login logs** from Odoo and similar tools: failed and successful logins, source IP, user agent and account type.
- **Reverse proxy or web application firewall logs** in front of the app, which record login requests even when the app logs little.
- **Export and report activity**: large exports, bulk report generation or unusual record counts pulled by one user.

### Behaviours that should raise an alert

- Many failed logins on one external account, then a success.
- A collaborator account logging in from a new country, network or device.
- A collaborator account reading or exporting customer records far beyond its normal volume.
- Logins outside the collaborator's usual working hours.

MITRE's guidance for T1199 Trusted Relationship adds a useful chain to watch: a third-party login followed by access to sensitive resources.

## What should defenders do now?

These steps follow from the Buda incident and from the mitigations MITRE lists for password guessing and trusted relationships. They are in priority order.

1. **Enforce two-factor authentication on every account in every business application.** Odoo's own documentation describes a "2FA by mail" module and an "Enforce two-factor authentication" setting that can be applied to employees only or to all users. Choose all users so outside collaborators are covered.
2. **Inventory external collaborator accounts.** List every non-employee login on accounting, ERP, CRM and support tools, confirm each one is still needed, and remove the rest.
3. **Apply account lockout or throttling.** MITRE's M1036 mitigation recommends locking accounts after a set number of failed logins, with care not to create a denial of service.
4. **Restrict where business apps can be reached.** Put accounting systems behind single sign-on, a VPN or an IP allowlist instead of a public login page.
5. **Minimise the data copied into side systems.** Ask whether the accounting tool needs full addresses and phone numbers, or only what an invoice legally requires.
6. **Alert on bulk reads and exports** by any account, and especially by external ones.
7. **Prepare customer phishing guidance in advance**, so you can tell users exactly what you will and will not ask for on the day you disclose.

## What is still unknown?

- **When the attacker first got in.** Buda gives only the 19 November block date.
- **Whether MFA was enabled** on the collaborator account. Shattered flags this as unknown.
- **Who the collaborator is**, and whether the password was reused elsewhere.
- **Which authorities were notified.** Buda says it informed the relevant authorities in each country as the law requires, but no source names a regulator.
- **Who the attacker is.** No group has claimed it, and no ransom demand or leak has been reported.
- **Per-country numbers.** Buda has not said how many of the 190,000 are in each country.

The sources also differ on small points. Cointelegraph calls the account base "more than 800,000 accounts", while Buda's site counts accounts created; and coverage describes the dynamic key as two-factor authentication, a term Buda's notice does not use.

## The bottom line

The Buda data breach did not touch a single wallet, but it exposed the one identifier customers cannot change, through the least protected door the company had: a guessable password on a partner's accounting login. If your business apps hold copies of customer identity, give every external account the same two-factor, lockout and monitoring rules as your core platform.

## Sources

- [Buda: Incidente de seguridad en el sistema de contabilidad externo (Spanish)](https://blog.buda.com/incidente-de-seguridad-nov-2026/)
- [Buda: Nosotros (company background, Spanish)](https://www.buda.com/informaciones/nosotros)
- [Cointelegraph: Buda says hacker accessed 190K customers' data by guessing password](https://cointelegraph.com/news/buda-says-hacker-accessed-190k-customers-data-by-guessing-password)
- [The Paypers: Buda says attacker accessed data of 190,000 crypto exchange customers](https://thepaypers.com/fraud-and-fincrime/news/buda-says-attacker-accessed-data-of-190000-crypto-exchange-customers)
- [crypto.news: Buda crypto exchange discloses data breach affecting nearly 190,000 people](https://crypto.news/buda-crypto-exchange-discloses-data-breach-affecting-nearly-190000-people)
- [Shattered: Buda exchange breach exposes 190,000 users via Odoo](https://shattered.io/buda-exchange-breach-190000-users-odoo-chile-colombia-peru-nov-30/)
- [Odoo 18.0 documentation: Two-factor authentication](https://www.odoo.com/documentation/18.0/applications/general/users/2fa.html)
- [MITRE ATT&CK: T1110.001 Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- [MITRE ATT&CK: T1199 Trusted Relationship](https://attack.mitre.org/techniques/T1199/)
- [MITRE ATT&CK: T1078 Valid Accounts](https://attack.mitre.org/techniques/T1078/)
- [MITRE ATT&CK: T1213 Data from Information Repositories](https://attack.mitre.org/techniques/T1213/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
