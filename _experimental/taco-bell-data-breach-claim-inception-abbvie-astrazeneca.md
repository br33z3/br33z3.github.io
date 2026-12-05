---
title: "Taco Bell Data Breach Claim: 1.4M SSNs, KFC, AbbVie Too"
short_title: "Taco Bell Breach Claim"
description: "Taco Bell data breach claim: Inception lists 3.22 TB from Yum! Brands with 1.4 million SSNs, plus KFC, AbbVie and AstraZeneca. None is confirmed yet."
date: 2026-12-05
order: 304
image: /assets/images/experimental/taco-bell-data-breach-claim-inception-abbvie-astrazeneca.png
image_alt: "Taco Bell data breach claim on the Inception leak site alongside KFC, AbbVie and AstraZeneca"
tags: [Taco Bell data breach, Yum! Brands, Inception leak site, AstraZeneca data breach, AbbVie, data extortion, vishing]
tldr:
  - "On the evening of 3 December 2026 (US Eastern) the Inception extortion group listed Yum! Brands and Taco Bell, KFC, AbbVie and AstraZeneca on its leak site, each with a 5 December deadline."
  - "For Yum! Brands and Taco Bell it claims 3.22 TB, including 1,419,788 full Social Security numbers, 77,671 of which it says belong to minors. No company has confirmed a breach and no data sample is public."
  - "The pharma claims are smaller in size but more sensitive: 751,784 AstraZeneca patients in a consent registry and 193,992 AbbVie patient records with diagnoses and prescribed brands, according to the group."
  - "Okta links the crew behind Inception to O-UNC-053, which phones staff as IT support and steals SSO logins and one-time codes. Phishing-resistant MFA and help desk verification are the main defences."
faq:
  - q: "Was Taco Bell hacked in December 2026?"
    a: "Not confirmed. On 3 December 2026 the Inception extortion group listed Yum! Brands and Taco Bell on its leak site and claimed 3.22 TB of data. Yum! Brands had not made a public statement when this was written, and no sample of the data had been published."
  - q: "What does Inception claim it stole from Taco Bell?"
    a: "The group claims 1,419,788 full Social Security numbers with names, birth dates, addresses and pay data, 670,516 payroll rows, 16.2 million scheduling rows, 47,899 payment card records and internal ServiceNow, Snowflake, Confluence and Jira data. These are the group's own figures."
  - q: "Is the KFC data breach the same incident as Taco Bell?"
    a: "Possibly. KFC and Taco Bell are both owned by Yum! Brands, and BreachNews noticed that two figures in the KFC listing, 857,182 ServiceNow users and 995,716 restaurant locations, match the Yum! Brands listing exactly. That points to shared parent company systems, but nothing is confirmed."
  - q: "Was AstraZeneca hacked by Inception?"
    a: "AstraZeneca has not confirmed it. Inception claims 35 GB, including a consent registry of 751,784 US and EU patients, a physician registry and about 20,692 internal documents. Cybernews and ISMG both report the company had not responded to questions."
  - q: "What is the Inception ransomware group?"
    a: "Inception is a data extortion leak site that appeared in mid-November 2026. Okta assesses that a vishing cluster it calls O-UNC-053, formerly affiliated with ShinyHunters, very likely moved its extortion postings there. Inception steals data rather than encrypting systems, and it denies any link to ShinyHunters."
  - q: "How does Inception break in?"
    a: "Researchers have not tied a method to these four listings. Okta says the linked crew calls employees while posing as IT support, sends them to lookalike single sign-on pages, collects passwords and one-time codes, then pulls data from cloud applications."
  - q: "What should Taco Bell or KFC employees do now?"
    a: "Current and former staff can place a free credit freeze with Equifax, Experian and TransUnion, including for minors, and watch for unexpected tax forms, IRS letters and messages about payroll or refunds. Treat any message that quotes the breach as a possible scam."
  - q: "Did Inception leak the data on 5 December?"
    a: "As of 15:20 UTC on 5 December 2026, Ransomware.live still showed the Yum! Brands listing with a 'warning' status and no download. The group has published other victims after deadlines passed, including Mattel, Walmart and Costco."
---

An extortion group says it holds the Social Security numbers of more than 1.4 million people tied to Taco Bell, and it says tens of thousands of them are children. The claim landed on the evening of 3 December 2026, together with KFC and two of the world's largest drugmakers, AbbVie and AstraZeneca.

The short answer: the Taco Bell data breach is a claim, not a confirmed incident. The Inception leak site listed Yum! Brands and Taco Bell with 3.22 TB of data and a 5 December deadline; Yum! Brands, KFC, AbbVie and AstraZeneca had not confirmed anything, and no data sample was public. The listings were first reported on 4 December 2026 by BreachNews, which viewed the leak site at about 8:52 PM Eastern on 3 December, and by the tracker Ransomware.live, which first saw the Yum! Brands entry at 01:51 UTC on 4 December.

This is a new development in a story this site has followed since Inception appeared. For the group's origins, see [what the INCEPTION leak site is and who is behind it](/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing/), and for its previous batch, [the Delta data breach claim](/experimental/delta-data-breach-claim-inception-leak-site/).

* TOC
{:toc}

## Was Taco Bell really breached?

Nobody outside the group knows yet. A leak-site listing is the attacker's own advertisement, written to pressure the victim into paying, and its numbers are unaudited.

What is established is narrower. Four new entries appeared at the top of Inception's site on 3 December, each marked "warning" rather than "leaked", each with a demand to make contact over Tox within 48 hours. BreachNews says none offered a download archive when it checked. Ransomware.live adds its standard caution that Inception is an emerging group, so claims should be treated carefully until independently verified.

None of the four companies had made a public statement in the reporting available on 5 December. Cybernews and ISMG both said they had asked AstraZeneca for comment; ISMG said AbbVie had not immediately responded either.

### What is the Inception leak site?

A leak site is a website, usually on Tor, where an extortion group names victims and threatens to publish stolen data. Inception's site appeared around 16 to 17 November 2026 (Okta and BleepingComputer give dates one day apart). Its first victim on Ransomware.live is dated 17 November, and by 5 December the tracker counted 24 listed victims, 10 of them in December alone.

Inception does not claim to encrypt anything. Every listing describes data theft only, which is why it is better described as a data extortion group than a ransomware gang, although trackers and news outlets use both labels.

## What does Inception claim it stole from Taco Bell?

The listing is titled "Yum! Brands, Inc. / Taco Bell Corporation" and describes 1,679,691 files totalling 3.22 TB, the largest set Inception has listed by size, according to BreachNews. Yum! Brands is the parent company of both Taco Bell and KFC.

<figure>
  <img src="/assets/images/experimental/taco-bell-data-breach-claim-inception-abbvie-astrazeneca-claimed-figures.svg" alt="Headline figures Inception claims for Yum! Brands: 1.42 million SSNs, 77,671 minors, 3.2 TB, none confirmed" width="1200" height="675" loading="lazy">
  <figcaption>The scale of the Taco Bell claim rests entirely on the group's own word: nothing has been confirmed. Data: Inception leak site via Ransomware.live and BreachNews.</figcaption>
</figure>

The group's claimed contents, as recorded by Ransomware.live and BreachNews:

| Data type | Claimed volume |
|---|---|
| Full Social Security numbers with names, birth dates, addresses, pay rates and tax status | 1,419,788 (77,671 said to be minors) |
| Payroll rows from Oracle's HR cloud | 670,516, covering 114,840 employees |
| Labour schedule and timekeeping rows, said to include SSNs and pay rates | 16.2 million |
| Customer order files | 99,992, with 47,899 payment card records and 24,780 customer emails over 18 years |
| ServiceNow user records | 857,182 |
| Restaurant location records | 995,716 |
| Snowflake login history rows | 2,755,360 |
| Confluence and Jira content | 23.5 GB, plus what the group calls a GitLab mirror of a Taco Bell restaurant intranet |

### Why the Social Security numbers matter most

If real, the SSN set is the dangerous part. A Social Security number with a name, date of birth and address is enough to open credit in someone's name. BreachNews points out that restaurant chains employ many teenagers, which could explain the minors figure, but the listing does not say whether the records cover current staff, former staff or job applicants.

The card data is vaguer. The listing does not say whether the 47,899 payment card records hold full card numbers or only partial data.

### Some numbers do not add up

BreachNews flagged one figure as suspicious: 995,716 restaurant locations is far more than the 60,000-plus restaurants Yum! Brands runs worldwide. It may include historical, duplicate or non-restaurant records. Inflated or loosely labelled totals are common on leak sites, because a bigger number creates more pressure.

## Is the KFC data breach the same incident?

Possibly. The KFC Corporation listing describes 10,435 files totalling 239 GB, about 238 GB of it from KFC's OneDrive: packaging artwork, strategy decks, brand guidelines and, the group says, the company's 2026 cybersecurity awareness training.

The group also claims 20 franchisee identity files with dates of birth and what it calls secret keys, Oracle Fusion ERP data including 19,877 bank branch records with routing numbers, and 3,635 server records with IP addresses and serial numbers.

Two figures in the KFC listing match the Yum! Brands listing exactly: 857,182 ServiceNow users and 995,716 restaurant locations. BreachNews reads that as a sign both listings draw at least partly on the same parent company systems rather than on two separate break-ins.

<figure>
  <img src="/assets/images/experimental/taco-bell-data-breach-claim-inception-abbvie-astrazeneca-data-size.svg" alt="Bar chart of claimed data sizes: Yum! Brands 3,220 GB, KFC 239 GB, AbbVie 38 GB, AstraZeneca 35 GB" width="1200" height="675" loading="lazy">
  <figcaption>The Yum! Brands listing dwarfs the others by size, but the smaller pharma sets carry the most sensitive records. Data: Inception leak site via BreachNews and Ransomware.live.</figcaption>
</figure>

### Has Yum! Brands been hacked before?

Yes, in a separate case. In January 2023 Yum! Brands disclosed a ransomware attack in an SEC filing that closed fewer than 300 of its UK restaurants for one day, and in April 2023 it began notifying people that personal data had been taken, according to BreachNews. There is no public link between that incident and the new claim.

## Was AstraZeneca hacked? The pharma claims

The AbbVie and AstraZeneca listings are smaller but involve health data, the most sensitive category of personal information.

| | AstraZeneca (claimed) | AbbVie (claimed) |
|---|---|---|
| Size | 35 GB, 49,176 files | 38 GB, 794,706 files |
| Patients | 751,784 US and EU patients in a "complete patient-consent registry"; 123,404 at what the group calls full depth | 193,992 patient records with dates of birth, diagnoses, prescribed brands and addresses; 100,333 with last four SSN digits |
| Physicians | 226,311 entries keyed on NPI numbers | 380,081 entries with NPI and DEA numbers |
| Internal files | 20,692 documents, including unreleased clinical data and Veeva Vault dossiers | 3.2 GB, including 14 unreleased 2026 congress presentations |
| Other | None listed | 1,168 signed consent forms, 3,838 copay cards the group calls live |

Sources disagree on some figures. ISMG reported AstraZeneca's physician registry as more than 300,000 and AbbVie's physician count as 300,000, while BreachNews, which read the listings directly, gives 226,311 and 380,081. Cybernews puts the AstraZeneca internal documents at nearly 21,000, which matches BreachNews.

An NPI (National Provider Identifier) is a public US identifier for healthcare providers, so a physician list alone is not secret. Cybernews notes that it can still feed phishing and extortion aimed at doctors who work with the company.

### Roche backed away from the list

Roche, listed in the 2 December batch, is the only pharma company that has responded. ISMG quotes Roche saying it is "aware of reports concerning a potential cybersecurity incident" and that it activated its incident response process. ISMG also reported that by Friday afternoon, 4 December, Roche no longer appeared on Inception's leak site. A delisting often means talks have started, but it can mean other things, and no source says why it happened.

## Timeline: from new leak site to Taco Bell

<figure>
  <img src="/assets/images/experimental/taco-bell-data-breach-claim-inception-abbvie-astrazeneca-timeline.svg" alt="Timeline from the Inception leak site launch to the Taco Bell listing and deadline" width="1200" height="675" loading="lazy">
  <figcaption>Inception went from a new site to listing household names in under three weeks. Data: Okta, BreachNews, Ransomware.live, ISMG.</figcaption>
</figure>

- **16-17 November 2026:** the Inception leak site appears, first naming companies such as AMD, PepsiCo and Cigna.
- **23 November:** Okta Threat Intelligence says a former ShinyHunters-affiliated vishing cluster, O-UNC-053, has very likely moved its postings to Inception.
- **29 November to 1 December:** GoDaddy, Walmart and Costco are listed; BreachNews says all three are now marked leaked.
- **2 December:** Delta Air Lines, Hilton, Vail Resorts, Texas Roadhouse and Roche are listed with 4 December deadlines.
- **3 December, evening ET:** Yum! Brands and Taco Bell, KFC, AbbVie and AstraZeneca are listed with 5 December deadlines.
- **4 December:** Roche confirms it is investigating; it no longer appears on the site by the afternoon.
- **5 December, 15:20 UTC:** the Yum! Brands entry is still marked "warning" on Ransomware.live.

Mattel shows what happens when a deadline passes without a deal: after more than a week marked "warning", it is now listed as leaked with a claimed 313 GB across 41,000 files.

## How does Inception get in?

No source has tied a method to these four listings, and BreachNews stresses that only the companies can confirm how any data was accessed. What researchers have published concerns the crew linked to the site.

Okta says O-UNC-053, active since March 2026, runs a multi-stage social engineering operation. Vishing, short for voice phishing, means tricking someone over the phone. Single sign-on (SSO) is the one login that unlocks many company apps, which is why it is the target.

<figure>
  <img src="/assets/images/experimental/taco-bell-data-breach-claim-inception-abbvie-astrazeneca-vishing-chain.svg" alt="Five-step chain: fake IT call, lookalike SSO page, stolen password and MFA code, SaaS data theft, leak-site listing" width="1200" height="675" loading="lazy">
  <figcaption>The reported chain needs no malware: a phone call and a fake login page do the work. Data: Okta Threat Intelligence, ReversingLabs.</figcaption>
</figure>

At a conceptual level, the steps Okta and ReversingLabs describe are:

1. A caller poses as IT support and urges the employee to reset a password.
2. The employee is sent to a lookalike SSO page. Since late October 2026 the domains have followed a legal theme, such as patterns built on "legal-" plus the company name, and they are often registered on the day of the campaign or a day before.
3. The phishing kit captures the username and password, then asks for MFA. The caller talks the victim into reading out a one-time code or approving a push prompt.
4. With a live session, the operators reach cloud applications and copy data out.
5. The company appears on the leak site with a deadline.

That pattern fits the new listings, which BreachNews notes mention OneDrive, ServiceNow, Snowflake, Confluence and Jira data. It is consistent with the method, not proof of it.

### What Okta can and cannot say

Okta assesses that O-UNC-053 "very likely changed their brand affiliation" to Inception, but says it cannot make a high confidence call on whether the cluster runs the site itself or partners with another extortion actor. Inception publicly denies any link to ShinyHunters and says shared infrastructure does not prove affiliation. Our article on [Com vishing attacks and fake IT help desk calls](/experimental/com-vishing-attacks-bling-libra-unit-42/) covers the wider family of crews using the same playbook.

## How this batch compares with earlier Inception claims

| Batch | Date listed | Notable claimed data | Status on 5 December |
|---|---|---|---|
| AMD, PepsiCo, Cigna and others | 17-24 Nov | Corporate and customer data | Various |
| GoDaddy, Walmart, Costco | 29 Nov - 1 Dec | Customer and internal data | Marked leaked |
| Delta, Hilton, Vail, Texas Roadhouse, Roche | 2 Dec | 138,594 Delta passport numbers; Roche patient data | Roche delisted; Delta unconfirmed |
| Yum! Brands/Taco Bell, KFC, AbbVie, AstraZeneca | 3 Dec | 1.42M SSNs; 751,784 AstraZeneca patients | Warning, deadline 5 Dec |

The trend is towards bigger names and more sensitive data, at a pace of several listings every few days. Inception is one of many groups pushing claim volumes up; [November 2026 set a ransomware record](/experimental/november-2026-ransomware-record-n0n/) with more than 1,100 claimed attacks on one tracker, most never confirmed.

## Who is affected and how do you check exposure?

If the claims are true, the people at risk are:

- **Current and former Taco Bell, KFC and Yum! Brands workers**, possibly including job applicants and teenagers, through SSNs and payroll data.
- **Taco Bell customers** who placed orders over the past 18 years, through order records and card data.
- **AbbVie and AstraZeneca patients**, through diagnoses, prescriptions and consent records.
- **Physicians** in both pharma registries, as targets for follow-on phishing.
- **Employees of all four companies**, whose internal systems and login histories may be exposed.

There is no public lookup for this data, and you should not search leak sites yourself. Wait for formal notification letters, which in the US are required by state breach laws once a company confirms personal data was taken.

## How do defenders detect this kind of intrusion?

Okta publishes three MITRE ATT&CK techniques for the crew: T1566 (Phishing), T1078 (Valid Accounts) and T1665 (Hide Infrastructure). Its full indicator list sits in its Trust Center for Okta customers; follow the link in the sources rather than copying lists from news reports.

Log sources and behaviours worth watching:

- **Identity provider logs:** password resets and new MFA enrolments shortly after a call to or from the help desk; logins from rarely used networks or the hosting ASNs Okta names (AS19318, AS210558, AS399486).
- **DNS and proxy logs:** visits to newly registered domains that combine your company name with words like "legal". ReversingLabs suggests reviewing these logs back to 21 October 2026.
- **SaaS audit logs:** bulk exports or unusual API pulls from ServiceNow, Snowflake, OneDrive, Confluence and Jira, especially from a session that started minutes earlier.
- **Help desk records:** reset requests that cannot be matched to a ticket raised by the employee.

## How do you stop it?

In priority order, drawn from Okta's and ReversingLabs' recommendations:

1. **Move to phishing-resistant MFA.** FIDO2 security keys, passkeys and device-bound authenticators are not bypassed by this kit, according to Okta. One-time codes and push prompts are.
2. **Harden help desk identity checks.** Never reset a password or MFA factor on the strength of a phone call alone; use call-backs to a known number or manager approval.
3. **Tell staff the simple rule.** Real IT support will never ask for a one-time code. Make reporting a suspicious call easy.
4. **Restrict sensitive apps to managed devices** and deny or step up logins from anonymising networks and rarely used locations.
5. **Watch SaaS exports.** Alert on bulk downloads from data platforms and limit who can run them.
6. **Hunt for lookalike domains** and request takedowns when you find them.

## What is still unknown?

- Whether any of the four companies was actually breached, and whether the data comes from them, a supplier or older leaks.
- Whether the 1.4 million SSNs are authentic, and whose they are.
- How access was gained. Vishing fits the data types, but nobody has confirmed it here.
- Who runs the leak site. Okta will not say with high confidence, and Inception denies the ShinyHunters link.
- Why Roche left the list, and whether any company is negotiating.
- Whether the data will be published after the 5 December deadline.

## The bottom line

The Taco Bell data breach is, for now, a claim on a criminal website, with no confirmation and no sample. It still deserves attention: Inception has listed more than 20 large companies in under three weeks and has already published data from several that did not pay. The defence that matters most is the same for every company on the list: phishing-resistant MFA and a help desk that cannot be talked into a reset.

## Sources

- BreachNews, [Inception Claims 1.4 Million SSNs in Taco Bell Data Theft, Also Lists KFC, AbbVie and AstraZeneca](https://breachnews.com/breaches/taco-bell-kfc-astrazeneca-abbvie-inception-leak-site-claim/), 4 December 2026
- Ransomware.live, [Victim: Yum! Brands, Inc. / Taco Bell Corporation](https://www.ransomware.live/id/WXVtISBCcmFuZHMsIEluYy4gLyBUYWNvIEJlbGwgQ29ycG9yYXRpb25ASW5jZXB0aW9u) and [Group: Inception](https://www.ransomware.live/group/inception), accessed 5 December 2026
- Cybernews, [Hackers claim AstraZeneca attack, say patient and trial data stolen](https://cybernews.com/security/astrazeneca-hack-claim-751000-patients/), 4 December 2026
- Cybernews, [Hackers claim 433K Delta Air Lines customers](https://cybernews.com/security/delta-data-theft-claim-433k-customers/), 4 December 2026
- ISMG BankInfoSecurity, [Ransomware Newcomer Claims Hacks on 3 Pharma Giants](https://www.bankinfosecurity.com/ransomware-newcomer-claims-hacks-on-3-pharma-giants-a-33615), 4 December 2026
- Okta Threat Intelligence, [Former ShinyHunters-affiliated cluster O-UNC-053 moves to new INCEPTION leak site](https://www.okta.com/blog/threat-intelligence/former_shinyhunters_cluster_moves_to_new_inception_site/), 23 November 2026
- BleepingComputer, [New Inception extortion gang launches large-scale vishing campaign](https://www.bleepingcomputer.com/news/security/new-inception-extortion-gang-launches-large-scale-vishing-campaign/), 24 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
