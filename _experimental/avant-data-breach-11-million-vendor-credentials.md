---
title: "Avant Data Breach: 11 Million Exposed by One Vendor Login"
short_title: "Avant Breach"
description: "Avant data breach: a vendor's login gave an intruder 201 days of access to data on 10,986,148 people. What was exposed, the n0n claim and what to do."
date: 2026-12-11
order: 387
image: /assets/images/experimental/avant-data-breach-11-million-vendor-credentials.png
image_alt: "Avant data breach summary card showing 11 million people exposed through a vendor login"
tags: [Avant data breach, n0n extortion group, third-party risk, Social Security numbers, fintech security, data breach]
tldr:
  - "Online lender Avant told regulators on 7 December 2026 that an unauthorised party used a third-party vendor's credentials to reach data it stores. Its Oregon filing lists 10,986,148 affected people."
  - "Access began on 8 April 2026 and ran until 26 October. Avant spotted an alert on 27 October and confirmed personal data was involved on 7 November."
  - "Exposed data varies by person and can include names, Social Security numbers, dates of birth, government ID details and bank account and routing numbers. A limited subset also had Avant-branded card data exposed."
  - "The n0n extortion group named Avant on its leak site on 2 December. Avant's notice names no attacker and does not say whether data was copied out."
faq:
  - q: "What happened in the Avant data breach?"
    a: "An unauthorised party used a third-party vendor's login credentials to access data stored by Avant, starting on 8 April 2026. Avant detected suspicious activity on 27 October, revoked the credentials, and began notifying people on 7 December 2026."
  - q: "How many people were affected by the Avant data breach?"
    a: "Avant's filing with the Oregon Department of Justice lists 10,986,148 affected people. About 1.2 million of them are Texas residents, according to a Texas Attorney General filing reported by SecurityWeek. Oregon notes its database shows initial reports, so the count could change."
  - q: "What information was exposed in the Avant breach?"
    a: "Per Avant's notice, it varies by person and can include names with Social Security numbers, dates of birth, phone numbers, email and postal addresses, internal customer IDs, government ID information and bank account or routing numbers. For a limited subset, Avant-branded credit card information was involved."
  - q: "Who hacked Avant?"
    a: "Avant has not named an attacker. The n0n extortion group named Avant on its leak site on 2 December 2026 and claims to hold applicant credit reports and payment data, but Avant has not confirmed any link to n0n."
  - q: "Is the Avant data breach the same as the TransUnion breach claim?"
    a: "No. n0n named TransUnion and Avant on the same day, but they are separate claims. TransUnion said the data n0n posted is not its data and its systems were not compromised. TransUnion appears in the Avant story only as the provider of the free credit monitoring."
  - q: "How do I sign up for Avant's free credit monitoring?"
    a: "Avant is offering 24 months of TransUnion credit monitoring. Use the website and unique activation code in your notification email or letter within 90 days of the notice date. The call centre number reported in the notice is 1-844-601-9587, 8 a.m. to 8 p.m. ET, seven days a week."
  - q: "Is there an Avant data breach class action or settlement?"
    a: "As of 9 December 2026, OpenClassActions found no settlement, claim process or confirmed class action in federal court records. Check official court records before trusting any settlement claim."
  - q: "What should I do if I got an Avant breach notice?"
    a: "Enrol in the free monitoring, place a free credit freeze with Equifax, Experian and TransUnion, and watch your bank account for unknown debits because routing numbers were exposed. Treat any call or email that quotes your loan or bank details as a likely scam."
---

An intruder used one vendor's login to sit inside data held by online lender Avant for 201 days, and nobody noticed until 27 October. On 7 December 2026 Avant told regulators the result: 10,986,148 people, with Social Security numbers and bank routing numbers among the exposed data.

In short: the Avant data breach is a confirmed incident in which an unauthorised party used a third-party vendor's credentials to access data stored by Avant, the Chicago lender, between 8 April and 26 October 2026. The story first surfaced on 2 December 2026, when the n0n extortion group named Avant on its leak site, as reported that day by BreachNews. The new development this article covers is Avant's own confirmation: notices and state filings dated 7 December 2026, with the 10,986,148 count first reported by CyberInsider on 9 December. Avant has not named the vendor, the attacker, or whether data left its systems.

* TOC
{:toc}

## What is the Avant data breach?

The Avant data breach is unauthorised access to customer and applicant data that Avant stores, carried out with a third-party vendor's valid login, according to Avant's consumer notice as reported by SecurityWeek, CyberInsider and OpenClassActions. It is one of the largest US financial-sector breach notifications of 2026.

Avant, formerly AvantCredit, is a Chicago-based online lending platform founded in 2012. It is not a bank: it offers personal loans and credit cards through partner banks, including WebBank, according to TEISS. Avant says it has served more than four million customers.

That last number matters. The Oregon filing lists almost 11 million affected people, nearly three times the customer count. CyberInsider points out that Avant has not said how many affected people were customers and how many were applicants who never took a loan. A lender keeps credit data on people it turned down, so being rejected by Avant years ago does not mean you are outside this breach.

<figure>
  <img src="/assets/images/experimental/avant-data-breach-11-million-vendor-credentials-key-figures.svg" alt="Four key figures: 11 million people, 201 days of access, 1.2 million Texans, 24 months of monitoring" width="1200" height="675" loading="lazy">
  <figcaption>The intruder had more than six months of access before Avant's alert fired. Data: Oregon DOJ and Texas AG filings via SecurityWeek and CyberInsider.</figcaption>
</figure>

## How did the Avant breach happen?

Avant says an unauthorised third party used the login credentials of one of its vendors to access data stored by Avant. That is the only mechanism the company has described.

### What is a vendor credential attack?

A vendor credential attack is the use of a supplier's legitimate username and password, token or key to reach a customer's systems. Because the login is real and the vendor is expected to connect, the activity looks like normal work. MITRE ATT&CK calls the two halves of this Valid Accounts (T1078) and Trusted Relationship (T1199). The sources do not publish an ATT&CK mapping; that mapping is ours, based on Avant's description.

### Timeline of the Avant breach

Avant's notice and the Oregon filing give a clear sequence, and leak-site trackers add the extortion side.

| Date (2026) | Event | Source |
|---|---|---|
| 8 April | Earliest unauthorised access with the vendor login | Avant notice |
| 26 October | Last day of the breach window in the Oregon filing | Oregon DOJ via CyberInsider |
| 27 October | Avant identifies a security alert | Avant notice |
| 7 November | Investigation confirms personal information was involved | Avant notice |
| 18 November | n0n lists an anonymous "Company #238", a US consumer lender | BreachNews |
| 2 December | n0n names Avant on its leak site | BreachNews, DeXpose |
| 7 December | Notices sent; filings with Oregon, California, Vermont and other states | OpenClassActions, ClaimDepot |

<figure>
  <img src="/assets/images/experimental/avant-data-breach-11-million-vendor-credentials-timeline.svg" alt="Timeline of the Avant data breach from the first vendor login in April to notices in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Eight months passed between the first vendor login and the first notice letter. Data: Avant notice, Oregon DOJ, BreachNews, CyberInsider.</figcaption>
</figure>

### What Avant did after detection

Per its notice, Avant removed and revoked the vendor's credentials, brought in outside cybersecurity specialists, and notified law enforcement. Notification went out by email, with emails sent from a Cyberscout address, according to OpenClassActions.

The detail that stands out is the gap. The intruder had about 201 days of access before the alert. Avant then took 11 days to confirm personal data was involved and another month to notify. That pace is not unusual for a breach of this size, but the six-month dwell time before detection is the part defenders should study.

<figure>
  <img src="/assets/images/experimental/avant-data-breach-11-million-vendor-credentials-attack-path.svg" alt="Five-step path from a stolen vendor credential to the n0n extortion claim against Avant" width="1200" height="675" loading="lazy">
  <figcaption>The only step Avant has explained is the first: a real vendor login, used by someone else. Based on Avant's notice and BreachNews.</figcaption>
</figure>

## What data was exposed in the Avant breach?

The exposed data varies by person. Avant's notice, as reported by CyberInsider, PlayCISO and OpenClassActions, lists names together with one or more of:

- Social Security number;
- date of birth;
- phone number, email address and postal address;
- internal Avant customer identifier;
- government-issued ID information;
- bank account and/or routing number.

For "a limited subset" of people, Avant-branded credit card information was also involved. Avant has not said how large that subset is.

### Sources disagree on whether data was stolen

CyberInsider and OpenClassActions both say Avant's notice does not state whether the data was copied out of its systems. TEISS, by contrast, writes that the investigation determined data was stolen, without citing where that comes from. Until Avant says more, the safe reading is that the data was accessible to the intruder for six months and should be treated as compromised.

### Why this combination is dangerous

A Social Security number plus date of birth is enough to open credit in someone's name. A bank routing number plus account number is enough to attempt unauthorised ACH debits. Loan applicants are also a ready-made list for fake "loan offer" and debt-relief scams, because the attacker knows they were recently looking for credit.

## Who is n0n, the group claiming the Avant attack?

n0n is a data-theft extortion group that surfaced in September 2026 and has named hundreds of alleged victims on its Tor leak site, according to SecurityWeek. We covered its earlier campaign in [n0n extortion group: why Visa and Chase blame vendors](/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach/), and its rise to the top of the November tables in [November 2026 ransomware record: how n0n took first place](/experimental/november-2026-ransomware-record-n0n/).

### What n0n claims about Avant

BreachNews, which watched the listing on 2 December, reports that Avant first appeared on 18 November as an anonymous "Company #238", described as a US consumer lender. On 2 December, around 6:50 a.m. ET, Avant appeared by name marked as not paid and exposed, with a countdown of roughly 200 hours. About two hours later the entry reverted to an anonymous placeholder.

n0n claims to hold:

- applicant credit reports with full names, addresses, dates of birth, full tradeline histories and full nine-digit SSNs;
- payment exports with bank account and routing numbers;
- a customer communication database dump;
- loan database logs and collections tables.

These are the group's claims, not verified facts. No record counts were given.

### Is the n0n link confirmed?

No. Avant's notice does not mention n0n or any extortion demand, and Avant has not confirmed the group's involvement, per CyberInsider and SecurityWeek. PlayCISO notes that the data types n0n lists overlap with what Avant disclosed, which is suggestive but not proof. There is also a credibility question: BreachNews reports that Bitdefender found far fewer real victims in n0n's own exposed file server than its leak site claimed.

### The TransUnion confusion

n0n named TransUnion on the same day, which has led to mixed-up headlines. They are separate claims. TransUnion said the data n0n posted is not TransUnion data and its systems were not compromised, attributing it to an unnamed third party that sends it marketing information. TransUnion's only confirmed role in the Avant story is as the provider of Avant's free credit monitoring.

## Who is affected and how to check exposure

Anyone who applied for or held an Avant loan or Avant-branded credit card could be affected. The counts reported so far:

| Filing | Affected people | Source |
|---|---|---|
| Oregon DOJ (total) | 10,986,148 | CyberInsider, SecurityWeek |
| Texas Attorney General | about 1.2 million | SecurityWeek |
| Rhode Island | 36,302 | ClaimDepot |
| Vermont | 11,166 | ClaimDepot |

The simplest check is your inbox: notices went out by email from 7 December. If you were an Avant customer or applicant and did not receive one, contact the call centre at 1-844-601-9587 (8 a.m. to 8 p.m. ET, every day), the number ClaimDepot and PlayCISO report from the notice. Go to that number from the notice or Avant's own website, not from an unsolicited message.

## How does the Avant breach compare with other 2026 breaches?

Avant sits near the top of 2026's financial-sector notifications by size, behind DentaQuest and ahead of Aesto Health, according to SecurityWeek's comparison.

<figure>
  <img src="/assets/images/experimental/avant-data-breach-11-million-vendor-credentials-size-comparison.svg" alt="Bar chart comparing the Avant data breach with DentaQuest, Aesto Health, Osaic and Best Egg by people affected" width="1200" height="675" loading="lazy">
  <figcaption>Only DentaQuest's notification is larger among the breaches the coverage compares Avant with. Data: SecurityWeek, OpenClassActions.</figcaption>
</figure>

| Breach | People notified | Compared by |
|---|---|---|
| DentaQuest | up to 29 million | SecurityWeek |
| Avant | 10,986,148 | Avant filing, 7 December |
| Aesto Health | 9.5 million | SecurityWeek |
| Osaic | 3.3 million | OpenClassActions |
| Best Egg | about 792,000 | OpenClassActions |

The closer comparison is how the access happened. Like the n0n listings of Visa, Mastercard and JPMorgan Chase, which those companies attributed to third-party providers, Avant's breach ran through a supplier. The [Osaic data breach](/experimental/osaic-data-breach-3-3-million-ssns/) is another recent financial case where millions of SSNs were exposed and the company said little about how.

## How to detect vendor credential abuse

The sources do not publish indicators of compromise for this incident. What follows are detection points that would have shortened a six-month dwell time in an incident shaped like this one.

### Log sources to watch

- **Identity provider and VPN logs:** vendor sign-ins by source IP, ASN, country and device. A vendor account that suddenly connects from a new hosting provider deserves a ticket.
- **Database and data-warehouse audit logs:** query volume and row counts per account. Bulk reads of SSN, routing number or credit report tables by a vendor account are the core signal.
- **Cloud storage access logs:** object reads and exports by third-party roles, especially large or repeated downloads.
- **Egress and DLP logs:** outbound transfer volume from systems that hold regulated data.

### Behaviours that should alert

- a vendor account active outside its contracted hours or support windows;
- a vendor account touching tables or buckets outside its stated scope;
- a sudden rise in records read per session, even if each query is small;
- the same vendor credential used from two places at once.

The ATT&CK techniques most relevant here, on our mapping, are T1078 (Valid Accounts) and T1199 (Trusted Relationship). Both are hard to catch with signatures; they are caught with baselines.

## What should defenders and affected people do?

### For security teams at lenders and fintechs

1. **Inventory every vendor credential** that can read customer data, with an owner and an expiry date for each. Revoke anything without both.
2. **Require phishing-resistant MFA and device checks** for third-party access, and route it through a broker you log, not direct database or storage credentials.
3. **Scope vendor access to the minimum tables and fields.** A vendor that needs loan status does not need full SSNs or routing numbers.
4. **Baseline and alert on vendor data volume** in database, warehouse and storage audit logs.
5. **Rotate long-lived vendor keys and passwords** on a schedule, and immediately after any vendor reports its own incident.
6. **Watch leak sites for anonymous teasers.** Avant sat as "Company #238" for two weeks before being named; a lender matching that description should have triggered an internal check.

### For people who received a notice

1. **Enrol in the free 24-month TransUnion monitoring** using the code in your notice, within 90 days.
2. **Freeze your credit** with Equifax, Experian and TransUnion. It is free and blocks new accounts in your name.
3. **Check your bank account for unknown ACH debits,** since routing and account numbers were exposed. Ask your bank about a new account number if you see anything odd.
4. **Treat loan offers, debt relief pitches and "Avant support" calls as suspect,** especially if they quote real loan details.
5. **File an IRS Identity Protection PIN request** to block tax refund fraud with your SSN.

## What is still unknown about the Avant breach?

Several basic questions have no public answer yet:

- **Which vendor.** Avant has not named the third party, so other companies using the same supplier cannot assess their own exposure.
- **How the vendor login was obtained.** Phishing, infostealer malware, a reused password or a compromise at the vendor itself are all possible; no source says which.
- **Whether data was copied out.** CyberInsider and OpenClassActions say the notice does not say; TEISS says it was stolen. n0n claims it was.
- **Whether n0n is the attacker.** The group's claim overlaps with Avant's data types, but Avant has not confirmed it.
- **Customers versus applicants.** The 10.99 million figure is almost three times Avant's reported customer base.
- **Lawsuits.** OpenClassActions found no confirmed class action in federal records as of 9 December.

It is also worth knowing that Avant settled with the US Federal Trade Commission in 2019 over payment and billing practices, as PlayCISO notes. That case was not about security, and nothing links it to this breach.

## The bottom line

A single vendor login gave an intruder six months of access to data on almost 11 million Avant customers and applicants, including SSNs and bank routing numbers. Avant has confirmed the breach but not the vendor, the attacker, or whether data left its systems, while n0n claims it has the credit reports. For lenders, the lesson is to treat every third-party credential as a privileged account with its own baseline; for affected people, freeze your credit now.

## Sources

- [SecurityWeek: Avant data breach impacts close to 11 million people](https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/)
- [CyberInsider: Avant data breach exposed financial information of 11 million people](https://cyberinsider.com/avant-data-breach-11-million-people-personal-financial-information/)
- [TEISS: Fintech giant Avant data breach affected nearly 11 million people](https://teiss.co.uk/news/fintech-giant-avant-data-breach-affected-nearly-11-million-people-18615)
- [OpenClassActions: Avant data breach notice 2026](https://openclassactions.com/news/data-breaches/avant-data-breach-notice-2026.php)
- [BreachNews: n0n extortion group names TransUnion and online lender Avant on leak site](https://breachnews.com/breaches/transunion-avant-n0n-leak-site-claim/)
- [ClaimDepot: Avant data breach](https://www.claimdepot.com/data-breach/avant-2026-12)
- [PlayCISO: Avant data breach, vendor login, SSNs and bank data](https://playciso.com/blog/avant-data-breach-vendor-credentials-ssn)
- [DeXpose: n0n ransomware group strikes Avant Inc](https://www.dexpose.io/n0n-ransomware-group-strikes-avant-inc/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
