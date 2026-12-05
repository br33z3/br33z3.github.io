---
title: "BreachForums Leak: Dumped in August, Not Hacked in November"
short_title: "BreachForums Leak"
description: "BreachForums leak: the bf.st dump released on 1 December was copied on 11 August, the day an admin handed control to 'dien'. 342,808 accounts are inside."
date: 2026-12-05
order: 309
image: /assets/images/experimental/breachforums-leak-august-handover-dump.png
image_alt: "BreachForums leak of the bf.st database, dated by forensic timestamps to 11 August 2026"
tags: [BreachForums leak, bf.st, Breached forum, diencracked, cybercrime forums, threat intelligence, Have I Been Pwned]
tldr:
  - "On 1 December 2026 the rival forum Breached published the full BreachForums (bf.st) source code and database, claiming it had hacked the site on 29 November in retaliation."
  - "Ransomnews, in an analysis by Dancho Danchev published on 4 December, found every timestamp in the dump stops on 11 August 2026, the day the admin account Hollow promoted a new account called dien to administrator."
  - "The dump holds 342,808 user accounts and 1,308,777 posts; Have I Been Pwned loaded 711,462 email addresses from it on 2 December, a count that includes addresses quoted in posts and messages."
  - "Ransomnews says the data cannot prove who dien is, and only 33 accounts were active in August, so the leak exposes BreachForums' past more than its present."
faq:
  - q: "What is the BreachForums leak of December 2026?"
    a: "It is the public release, on 1 December 2026, of the source code and full database of the bf.st version of BreachForums. The rival forum Breached, run by a user called diencracked, posted it and claimed to have hacked BreachForums on 29 November."
  - q: "When was the BreachForums database actually stolen?"
    a: "According to Ransomnews, the database was copied on 11 August 2026, not in November. The SQL file's footer records the dump finishing at 20:59:17 server time that day, and every session, admin action and registration in the data stops on the same date."
  - q: "Who leaked the BreachForums database?"
    a: "It was published by diencracked, the administrator of the rival forum Breached, which TechRadar and The Cyber Express link to the TeamPCP crew. Ransomnews notes that the account promoted to admin on 11 August used a diencracked mailbox, but says the data alone cannot prove who was behind it."
  - q: "How many users are in the BreachForums leak?"
    a: "The users table holds 342,808 accounts registered between 30 May 2023 and 11 August 2026, per Ransomnews. Have I Been Pwned lists 711,462 email addresses because it also counts addresses that appear in posts and private messages."
  - q: "Is my email in the BreachForums leak?"
    a: "Check it on Have I Been Pwned, which added the data on 2 December 2026. Organisations can use HIBP's domain search to see whether any corporate addresses appear, either as registered users or as addresses quoted in posts."
  - q: "Were BreachForums passwords exposed?"
    a: "TechRadar reports that the leaked passwords are Argon2 hashes, a slow hashing scheme that makes cracking expensive but not impossible for weak passwords. Ransomnews does not discuss the hash format, so treat the detail as reported rather than independently confirmed."
  - q: "Is this the same as the January 2026 BreachForums leak?"
    a: "No. The January 2026 leak, listed on HIBP as BreachForums (2025), covered a breach from August 2025 with 324,000 accounts in its users table. The December 2026 dump comes from the later bf.st forum and was copied in August 2026."
  - q: "Is BreachForums still online?"
    a: "The sources disagree on its current state. Ransomnews reports that the operators said in June 2026 there was no official BreachForums and put it up for sale, and that most of the family's domains are now on hold, while its own FAQ mentions a relaunch under new operators without giving a source."
---

The BreachForums database that a rival gang published on 1 December 2026 as proof of a fresh hack was not stolen in November at all. A forensic read of the dump by Ransomnews shows it was copied on 11 August 2026, on the same day the forum's own administrator handed admin rights to a newly registered account called dien.

In short: the BreachForums leak is a 319 MB archive containing the bf.st forum's MyBB source code and a 1.48 GB database with 342,808 user accounts. It was posted on 1 December by diencracked, admin of the rival forum Breached, who said it was a 29 November breach. Ransomnews, in an analysis by Dancho Danchev first published on 4 December 2026, dates every artefact in it to 11 August and calls the event a handover rather than a break-in.

This article walks through what is in the dump, the 11 August timeline, why the date matters for anyone who uses leaked forum data, and what defenders should do with it.

* TOC
{:toc}

## What is the BreachForums leak?

The BreachForums leak is the release of the complete backend of bf.st, the most recent incarnation of the English-language cybercrime marketplace BreachForums. The package, named sourceanddb.zip, holds the forum's PHP code and a SQL database dump, according to Ransomnews.

It appeared on Breached, a competing forum, on 1 December 2026. Breached's administrator, who posts as diencracked, wrote that the group had breached BreachForums on 29 November "in retaliation against the clone forum", as TechRadar quoted the post on 3 December.

Have I Been Pwned (HIBP), the breach notification service, added the data on 2 December with 711,462 email addresses, according to Ransomnews. TechRadar and The Cyber Express rounded the figure to 711,000.

### Who is diencracked and what is Breached?

Breached is a rival forum that runs on the XenForo software, according to Ransomnews, and its user table lists diencracked as user number one, created on 22 March 2026. TechRadar describes Breached as run by TeamPCP, and The Cyber Express ties Breached to diencracked and TeamPCP citing the threat intelligence firm KELA.

The two forums had been feuding for months. On 21 April 2026, a user on bf.st offered Breached's own user database and source code for 2,000 dollars, describing a 3.3 GB package as four days old, Ransomnews found.

<figure>
  <img src="/assets/images/experimental/breachforums-leak-august-handover-dump-timeline.svg" alt="Timeline of the BreachForums leak from April 2026 sale offers to the December 2026 public dump" width="1200" height="675" loading="lazy">
  <figcaption>The bf.st data was dumped in August and offered for sale in September, months before the rival forum's December release (data: Ransomnews, TechRadar, The Cyber Express).</figcaption>
</figure>

## What is inside the bf.st dump?

The archive is 319 MB and unpacks to the MyBB 1.8.40 forum software with 37 plugins across 2,519 files, plus a 1.48 GB SQL file called mybb_full_db.sql. MyBB is a free PHP forum engine that many underground forums use. The dump was written by MariaDB 10.11 and uses the table prefix bf7x2k_, per Ransomnews.

Ransomnews counted the rows itself and says its user, post and thread totals match a SOCRadar analysis published on 2 December.

| Table or item | Count (Ransomnews) |
|---|---|
| Tables in the database | 128 |
| User accounts | 342,808 |
| Posts | 1,308,777 |
| Threads | 121,391 |
| Alerts | 1,090,514 |
| Bans | 29,211 (6,327 in April 2026) |
| Accounts awaiting activation | 10,495 |
| Private messages | 5,522 |
| Sessions | 7,421, all on 11 August |
| Two-factor enrolments | 58 |
| Crypto invoices | 919 (264 paid) |
| CDN files | 4,549 |

<figure>
  <img src="/assets/images/experimental/breachforums-leak-august-handover-dump-numbers.svg" alt="Headline counts from the bf.st dump: accounts, posts and email addresses loaded into HIBP" width="1200" height="675" loading="lazy">
  <figcaption>The bf.st dump is a full forum backup, not a partial user list (data: Ransomnews).</figcaption>
</figure>

### What personal data is exposed?

The exposed data includes usernames, email addresses, private-message content and post details. TechRadar reports that passwords are stored as Argon2 hashes. Argon2 is a deliberately slow password hashing algorithm, so strong passwords are hard to recover, but weak or reused ones can still be guessed.

Ransomnews does not describe the hash format, so the Argon2 detail rests on TechRadar's and The Cyber Express's reporting.

The forum also ran a casino plugin. The dump records 343 roulette games, 29 coin flips and 55 rock-paper-scissors games, all played for forum credits, according to Security Affairs' summary of the research.

### Why does HIBP show 711,462 emails but only 342,808 users?

HIBP counts every unique email address in the data, not only the registered ones. Addresses quoted inside posts and private messages are included, which roughly doubles the total, per Ransomnews and TechRadar.

That matters for organisations. An employee address can appear in the BreachForums leak because someone posted it in a sale thread, not because that employee ever joined the forum.

## How do we know the dump is from 11 August?

The database dates itself. The SQL file's footer reads "Dump completed on 2026-08-11 20:59:17", and the last session, last admin action, last PHP error and last registration in the data all fall on the same day, Ransomnews reports.

A dump made on 29 November would contain activity from September, October and November. This one contains none.

### The 11 August timeline

Ransomnews rebuilt the day from the forum's own admin log, session table and zip metadata. All times are UTC except the dump footer, which uses server time.

| Time | Event |
|---|---|
| 01:08 | First session of the day |
| 01:17 | Admin account Hollow renames itself ley |
| Morning | ley edits settings and removes moderator rights from three users |
| 04:42 | A new account called dien registers |
| 04:48 | Hollow's account places dien in the Administrators group |
| 05:13 to 05:15 | The admin directory is copied, per zip metadata |
| 05:54 | Threads are permanently deleted |
| 19:58 | Last session recorded |
| About 20:00 | A mysqldump runs as the database root user, finishing 20:59:17 server time |

Security Affairs, summarising the same research, adds that ten temporary accounts registered later that morning and the only post of the day appeared at 13:17.

<figure>
  <img src="/assets/images/experimental/breachforums-leak-august-handover-dump-handover-day.svg" alt="Six steps on 11 August 2026 when the BreachForums admin promoted dien and the database was dumped" width="1200" height="675" loading="lazy">
  <figcaption>Nothing in the logs shows a stolen session: the forum's own admin account promoted dien, then the data left (data: Ransomnews).</figcaption>
</figure>

### Handover, not break-in

Ransomnews' conclusion is that the logs show a handover rather than an intrusion. There is no sign of a hijacked session, and the account that made dien an administrator was the forum's existing admin, acting from inside the admin panel.

A **warrant canary** is a signed statement an operator publishes to show they are not under legal compulsion. BreachForums' PGP-signed canary said the forum was under Hollow's control, but Ransomnews found the signature, made on 24 April, now fails verification because the text was edited after signing.

## Who is behind the dien account?

The data points at diencracked but does not prove it. The dien account's activation email was addressed to a diencracked mailbox and bounced, Ransomnews found. A separate diencracked account (ID 203811) existed on BreachForums in 2024 and was banned, and another diencracked address registered on 14 May 2026.

Ransomnews says the data "cannot settle" whether the person holding dien is the same person who published the leak on 1 December. Treat any attribution beyond that as unproven.

## Was the BreachForums data sold before December?

Yes, at least one offer predates the public release. On 16 September 2026 a seller called mrwho offered the bf.st source and database on PwnForums for Monero, claiming a breach in May or June, per Ransomnews citing OnionWiki. That dump also had 128 tables, and its archive's top folder was stamped 17 September.

In June, the forum's operators said there was no official BreachForums any more and listed it for sale, Ransomnews reports. A farewell note on 24 June said Hollow was stepping down.

So the 1 December release is best read as the public end of a data trail that started in August, not the start of a new incident.

## How active was BreachForums before the dump?

Barely. Monthly registrations in the dump fell from 9,046 in April 2026 to 7,416 in May, 2,349 in June and 12 in August, per Ransomnews. Only 33 of the 342,808 accounts were active in August.

<figure>
  <img src="/assets/images/experimental/breachforums-leak-august-handover-dump-registrations.svg" alt="Bar chart of BreachForums monthly registrations falling from 9,046 in April to 12 in August 2026" width="1200" height="675" loading="lazy">
  <figcaption>The forum was already close to dead when its database was copied (data: Ransomnews; no July figure was published).</figcaption>
</figure>

Bans also spiked in April, with 6,327 of the 29,211 total, which fits a forum fighting spam or infiltration during its final busy months. That decline matches the wider fragmentation of the underground we described in our piece on [how darknet forums like XSS, RAMP and BreachForums are splintering](/experimental/darknet-forums-fragmenting-xss-ramp-breachforums/).

### The domain trail

Ransomnews mapped nine BreachForums-family domains registered from December 2023 onward through seven registrars in six jurisdictions, mostly behind Cloudflare and mostly now on hold. Two links stand out: bf.st and breachforums.ai share a Cloudflare nameserver pair, and bf.st and breached.st, the rival's domain, share a Sao Tome registrar and privacy service, registered three months apart.

Ransomnews also notes that one registrar in the set, NICENIC, appears in the Inception gang's phishing domains, a group covered in our article on the [Inception leak site and its vishing operation](/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing/).

## How does this compare with earlier BreachForums leaks?

This is at least the third BreachForums database to reach HIBP, and each one has argued about its own date.

| Leak | Breach date | Added to HIBP | Emails in HIBP | Users table |
|---|---|---|---|---|
| BreachForums (original) | November 2022 | 26 July 2023 | 212.2k | Not stated |
| BreachForums (2025) | August 2025 | 10 January 2026 | 672.2k | 324k |
| bf.st (this leak) | 11 August 2026, per Ransomnews | 2 December 2026 | 711,462 | 342,808 |

The 2022 entry also exposed IP addresses, per HIBP. The two later leaks both came from summer turnovers in the forum's ownership, which shows that admin changes on criminal forums are a recurring source of data loss.

The member counts also differ between outlets. TechRadar, citing The Register, puts the forum at around 380,000 members, while Ransomnews counts 342,808 accounts in the users table itself.

## Who is affected?

Three groups have a stake in this leak.

1. **Forum users.** Anyone who registered on bf.st between 30 May 2023 and 11 August 2026 is in the users table. Their emails, usernames and private messages are now public to researchers, law enforcement and rival criminals.
2. **People named in posts.** HIBP's count includes addresses quoted in sale threads and messages, so data breach victims and their employers can appear without ever touching the forum.
3. **Threat intelligence teams.** Analysts who match leaked forum accounts to real actors now have a large new dataset, and a lesson in checking when it was created.

### How to check exposure

Search HIBP for individual addresses, and use its domain search to list every corporate address in the dump. For any hit, establish whether the address belongs to a registered account or simply appears in a post, because the response is different.

## What should defenders do?

The bf.st data is mainly an intelligence source, but it can also reveal insider risk and past exposure. Prioritise in this order.

1. **Run an HIBP domain search** for every domain you own, then sort hits into registered accounts versus addresses mentioned in posts.
2. **Treat registered corporate accounts as an insider-risk lead,** not proof of wrongdoing. Researchers and threat intelligence staff legitimately register on such forums; confirm with your own team before escalating.
3. **Search the posts for your brand, domains and product names** if your threat intelligence provider holds the dump. Sale threads naming your data show what was offered, even if the forum later died.
4. **Rotate credentials that were quoted in posts.** If a thread contained a working password or API key for your systems, assume it has been tried.
5. **Date every artefact before you use it.** Use footers, last-session times and last-registration times, as Ransomnews did, rather than the leaker's claim.
6. **Do not rely on vanity numbers.** The HIBP total includes non-users, and the forum was nearly empty for months before the dump.

### Detection notes

None of the sources publishes MITRE ATT&CK mappings or technical indicators for this event, because it is a data release rather than an intrusion campaign. The useful detection signal is external: monitoring breach notification services and underground sources for your domains. For the infrastructure side, Ransomnews' domain table is the closest thing to indicators and is best read at the source.

## What we still do not know

Several questions remain open in the sources.

- **Who controls dien.** The mailbox evidence points at diencracked, but Ransomnews explicitly declines to call it proven.
- **Whether 29 November happened at all.** The dump does not support a November breach, but it does not rule out a second, separate intrusion that produced no new data.
- **The hash format.** Argon2 is reported by TechRadar and The Cyber Express, not verified in the Ransomnews analysis.
- **The forum's current status.** Ransomnews' body describes a forum put up for sale and domains on hold, while its own FAQ mentions a relaunch under new operators without a source.
- **SOCRadar's findings.** Its 2 December analysis is cited as matching Ransomnews' counts, but it could not be read for this article.

## Why the date matters

Leaked criminal databases are used to unmask actors, link aliases and support prosecutions. A wrong date leads to wrong conclusions: an account that registered in October cannot be in an August dump, and a user active only after August will be missing from it.

It also shows how criminal groups use leaks as propaganda. Claiming a 29 November hack made a months-old copy look like a fresh win against a rival, a pattern similar to the inflated claims we examined in our analysis of the [November 2026 ransomware record and n0n's numbers](/experimental/november-2026-ransomware-record-n0n/).

## The bottom line

The BreachForums leak is real, large and useful, but it is not what its publisher said it was. The data was copied on 11 August 2026 during an inside handover to a new admin, and it describes a forum that was already almost empty. Check your domains in HIBP, and date any leaked dataset yourself before you trust it.

## Sources

- [Ransomnews: BreachForums leak, dumped on 11 August by a new admin (Dancho Danchev, 4 December 2026)](https://ransomnews.com/breachforums-bf-st-leak-admin-dump-2026/)
- [Security Affairs: BreachForums leak was copied on handover day in August, not stolen in November (5 December 2026)](https://securityaffairs.com/204734/security/breachforums-leak-was-copied-on-handover-day-in-august-not-stolen-in-november.html)
- [TechRadar: BreachForums cybercrime site hacked, attackers leak 711,000 email addresses (3 December 2026)](https://techradar.com/pro/security/breachforums-cybercrime-site-hacked-attackers-leak-711-000-email-addresses-and-even-details-of-posts)
- [The Cyber Express: BreachForums hacked again as rival cybercrime forum leaks 711,000 email addresses (4 December 2026)](https://thecyberexpress.com/breachforums-hacked/)
- [Have I Been Pwned: BreachForums (2025) data breach](https://haveibeenpwned.com/Breach/BreachForums2025)
- [Have I Been Pwned: BreachForums data breach (2022)](https://haveibeenpwned.com/breach/BreachForums)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
