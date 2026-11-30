---
title: "KEPCO Data Breach: 1.52M Records, Then a Telegram Sale"
short_title: "KEPCO Data Breach"
description: "KEPCO data breach: 1,520,248 records with resident ID, bank and card numbers leaked from two systems. Days later a seller offered them on Telegram."
date: 2026-11-30
order: 160
image: /assets/images/experimental/kepco-data-breach.png
image_alt: "KEPCO data breach exposing 1.52 million customer and procurement records in South Korea"
tags: [KEPCO data breach, South Korea, data breach, PIPC, critical infrastructure, identity theft, incident response]
tldr:
  - "Korea Electric Power Corporation (KEPCO) disclosed on 22 November 2026 that 1,520,248 records leaked from two systems: the KEPCO ON customer platform (650,487 people) and the SRM e-procurement system (869,761 people)."
  - "KEPCO ON records include 12 fields, among them resident registration numbers, bank account numbers and card numbers. KEPCO has not said how the attacker got in, beyond saying some open digital service functions were targeted."
  - "A forum user called Noiem advertised KEPCO data on 19 November and an extortion email arrived the same day. On 23 November a seller on Telegram offered customer records at a claimed 500 won each, according to SBS."
  - "South Korea's PIPC opened an investigation on 23 November. Affected people should expect targeted phishing and voice phishing, and companies on the SRM list should verify any request to change payment accounts."
faq:
  - q: "What happened in the KEPCO data breach?"
    a: "An external attacker accessed two KEPCO systems, the KEPCO ON customer platform and the SRM electronic procurement system. KEPCO confirmed the leak on 20 November 2026 and announced on 22 November that 1,520,248 records were exposed."
  - q: "How many people were affected by the KEPCO data breach?"
    a: "KEPCO counts 1,520,248 records: 650,487 KEPCO ON customers, 426,827 company representatives and 442,934 KEPCO and partner staff in SRM. KEPCO warns some people may appear more than once, so the number of unique individuals may be lower."
  - q: "What data was leaked in the KEPCO breach?"
    a: "For KEPCO ON customers: customer number, name, resident or foreign registration number, phone, address, bank name, account number, account holder, card issuer, card number, cardholder and billing details. Not every field leaked for every person, according to KEPCO."
  - q: "How did hackers get into KEPCO?"
    a: "KEPCO has not published an entry point. It said some functions of open digital services it expanded for customer convenience became attack targets, and cited the growing sophistication of AI-driven attacks without confirming AI was used."
  - q: "Is KEPCO customer data being sold?"
    a: "SBS reported on 27 November that a Telegram seller offered about 1.04 million KEPCO customer records at 500 won each and sent a sample a victim confirmed. KEPCO acknowledged the sample came from this breach. No completed sale has been confirmed."
  - q: "How can I check if I was affected by the KEPCO data breach?"
    a: "KEPCO says it is notifying affected people individually and has added a lookup menu on the KEPCO ON website. KEPCO's 24-hour customer centre also answers questions about the incident."
  - q: "Is the KEPCO data breach the same as the October 2026 KEPCO leak?"
    a: "No. In October KEPCO confirmed a separate leak of 35,528 people, mostly employees, retirees and partner staff. The November breach is about 43 times larger and includes customer financial data."
  - q: "Who is behind the KEPCO hack?"
    a: "Nobody has been confirmed. A forum user called Noiem claimed KEPCO data on 19 November, but PIPC and KEPCO have not attributed the breach to that account, and SBS reports at least two separate groups may be involved."
---

A seller on Telegram priced the personal data of South Korean electricity customers at a claimed 500 won per record, four days after Korea Electric Power Corporation admitted the leak. The records include resident registration numbers, bank account numbers and card numbers.

In short: the KEPCO data breach is an intrusion into two systems at South Korea's state-owned power company that exposed 1,520,248 records, including 650,487 customers of its KEPCO ON platform and 869,761 users of its SRM procurement system. KEPCO has not said how the attacker got in, nobody has been attributed, and the data is already being offered for sale.

This article walks through what KEPCO, the regulator and Korean media have confirmed, where their numbers disagree, who is at risk and what defenders and affected organisations should do now.

* TOC
{:toc}

## What is KEPCO, and why does this breach matter?

Korea Electric Power Corporation (KEPCO) is South Korea's state-owned electric utility, listed in Seoul and on the New York Stock Exchange. Almost every household and business in the country is a KEPCO customer, which makes its customer database one of the most complete identity datasets in the country.

Two systems were hit:

- **KEPCO ON**, the integrated customer platform for electricity billing and service requests. The Public reports it has 9.2 million users.
- **SRM** (supplier relationship management), KEPCO's electronic procurement system. Companies use it to bid for purchasing, construction and service contracts, so it holds data on corporate representatives and on KEPCO and partner staff.

A **resident registration number** is the unique national ID number every South Korean citizen receives. It is used for banking, telecoms and government services. A leaked one cannot be changed easily, so it is the field that turns a data breach into long-term identity theft risk.

The breach also comes one month after a smaller KEPCO leak, and after the company's chief executive promised parliament a fundamental security overhaul. That history is why Korean coverage treats this as a governance story, not only a technical one.

## What happened in the KEPCO data breach?

The public timeline runs over five days. It is assembled from the notice by the Personal Information Protection Commission (PIPC), KEPCO's own statement and Korean reporting.

<figure>
  <img src="/assets/images/experimental/kepco-data-breach-timeline.svg" alt="Timeline of the KEPCO data breach from the October pledge to the November lawsuit drive" width="1200" height="675" loading="lazy">
  <figcaption>The leak was public on a dark web forum a day before KEPCO confirmed it. Data: PIPC, KEPCO, DailySecu, SBS.</figcaption>
</figure>

### 19 November: a forum post and an extortion email

On 19 November a user called Noiem posted on DarkForums, a dark web forum, claiming KEPCO user data, supplier records and bidding and contract documents. Korean security outlet DailySecu reported the post that day. According to PIPC, KEPCO received an extortion email from a hacker on the same date.

### 20 November: KEPCO confirms the leak

PIPC says KEPCO confirmed the dark web post on 20 November and checked sample data the hacker had sent. BleepingComputer reports KEPCO confirmed unauthorised access that day, while SecurityWeek says it confirmed data had been exfiltrated. Boannews reports KEPCO blocked the attacking IP addresses, patched the affected functions, opened an emergency response room and suspended some external services.

### 22 November: disclosure and apology

KEPCO published its disclosure on 22 November. Chief executive Kim Dong-cheol and staff posted a public apology on the company website. KEPCO reported the incident to PIPC at about 18:00 that day. Boannews says KEPCO also referred the case to police and opened a joint investigation with the National Intelligence Service, the Ministry of Climate, Energy and Environment and outside experts.

### 23 November onward: regulator, Telegram and lawyers

PIPC announced its investigation on 23 November. The same day, according to SBS, a hacker posted KEPCO customer data for sale on a Telegram channel. On 25 November KEPCO offered affected customers a free protection service, and a Korean law firm began recruiting plaintiffs for a damages suit, The Public reports.

## How many people were affected?

KEPCO counts 1,520,248 records across the two systems. KEPCO said it counted every SRM user because it could not pinpoint which individuals were taken, according to The Public. DailySecu notes some people may appear in both systems, so the number of unique people could be lower.

<figure>
  <img src="/assets/images/experimental/kepco-data-breach-records-by-system.svg" alt="Bar chart of KEPCO breach records by system compared with the October 2026 leak" width="1200" height="675" loading="lazy">
  <figcaption>Procurement users outnumber customers in KEPCO's count, and the total dwarfs October's leak. Data: KEPCO via Boannews and BleepingComputer.</figcaption>
</figure>

| Group | Records | Fields exposed |
|---|---|---|
| KEPCO ON customers | 650,487 | 12 fields: customer number, name, resident or foreign registration number, phone, address, bank name, account number, account holder, card issuer, card number, cardholder, billing details |
| SRM company representatives | 426,827 | 4 fields: name, resident or foreign registration number, email, company address |
| SRM KEPCO and partner staff | 442,934 | 6 fields: name, affiliation, employee number, mobile number, email, company phone |
| **Total** | **1,520,248** | |

KEPCO ON's 650,487 affected users are about 7.1% of its 9.2 million users, according to The Public. KEPCO says not every field leaked for every person.

### Were full card numbers exposed?

No source says. Every report lists card number as a KEPCO ON field, but none states whether the numbers were complete or masked. Nothing in the sources mentions expiry dates or security codes either. Until KEPCO clarifies, cardholders should treat the number as exposed.

## How did the attacker get in?

KEPCO has not published an entry point, an exploited vulnerability or an attack chain. The only hint is from Boannews: KEPCO said some open digital service functions, which it had expanded for customer convenience, became attack targets.

### Did AI play a role?

KEPCO's statement mentions AI, but it has not shown that AI was used. BleepingComputer quotes KEPCO describing the attack as using advanced technologies such as AI. SecurityWeek, reading the same statement, says KEPCO did not confirm AI was used. Treat any "AI hack" headline about KEPCO as unproven until KEPCO or investigators publish evidence. Our [analysis of 128 AI agent intrusions](/experimental/ai-agent-intrusions-infrawatch-128-attacks/) shows how often that label is claimed and how rarely it is shown.

### One attacker or two?

Possibly two. According to SBS, the KEPCO ON leak was spotted when the platform suddenly slowed down, while in SRM's case the hacker contacted KEPCO first. The Telegram seller told SBS reporters that a different team had breached the procurement system. SBS estimates at least two groups were involved. That claim comes from the seller and has not been confirmed by KEPCO or investigators.

## Is the KEPCO data being sold?

Yes, someone is offering it, though no completed sale has been confirmed. SBS reporters posed as buyers on Telegram, and the seller claimed about 1.04 million customer records. About 200,000 of those were said to be complete, with name, account number, resident registration number, phone and address.

The seller quoted 500 won per record and sent a sample. A person in the sample confirmed to SBS that the data was theirs, and KEPCO acknowledged the sample came from this breach.

<figure>
  <img src="/assets/images/experimental/kepco-data-breach-claims-vs-confirmed.svg" alt="Bar chart comparing attacker claims about KEPCO records with KEPCO's confirmed customer count" width="1200" height="675" loading="lazy">
  <figcaption>The attackers' numbers do not match KEPCO's, and none of the claims has been verified. Data: SBS, DailySecu, KEPCO.</figcaption>
</figure>

### Why the numbers do not match

Three sets of figures are circulating, and they disagree:

| Source | Customer or user records | Other data claimed |
|---|---|---|
| KEPCO, official | 650,487 KEPCO ON customers; 869,761 SRM users | None disclosed |
| Noiem on DarkForums, 19 Nov (per DailySecu) | 592,585 external users; 48,697 internal users | 950,054 supplier records, 401,951 bid price records, 26,859 direct contracts, military and government procurement items |
| Telegram seller, 23 Nov (per SBS) | About 1.04 million customers, about 200,000 complete | Not reported |

DailySecu stresses that Noiem's list was unverified and that the post did not name the system the data came from. The bid price and contract data in that claim do not appear in KEPCO's disclosure. If those claims are real, the commercial exposure for KEPCO's suppliers goes beyond personal data.

The trade has also moved off the forums. Our report on [darknet forums after the XSS takedown](/experimental/darknet-forums-fragmenting-xss-ramp-breachforums/) covers how sales are spreading across smaller forums and private channels like this one.

## Who is affected and how do you check exposure?

Three groups are at risk, each in a different way:

- **KEPCO ON customers.** Their identity and financial details together are exactly what voice phishing and loan fraud need. A caller who already knows your national ID, address and bank is very convincing.
- **Company representatives in SRM.** Their resident registration numbers leaked alongside company addresses and email.
- **Suppliers and partner staff.** DailySecu warns that leaked bidding data could support impersonation of contract staff and fake requests to change payment accounts. That is a business email compromise risk, not only a privacy one.

KEPCO says it is notifying affected people individually and has added a lookup menu on the KEPCO ON website where customers can check what leaked about them. KEPCO's 24-hour customer centre also handles questions.

From 25 November, KEPCO offers a free personal information protection service for one year from registration, according to The Public. It includes identity theft prevention, blocks on credit inquiries and insurance for up to 10 million won of financial fraud losses.

<figure>
  <img src="/assets/images/experimental/kepco-data-breach-key-numbers.svg" alt="Four headline figures from the KEPCO data breach including records and fields exposed" width="1200" height="675" loading="lazy">
  <figcaption>Twelve fields per customer are enough for convincing identity fraud. Data: KEPCO, The Public, SBS.</figcaption>
</figure>

## How to detect misuse after the KEPCO data breach

KEPCO has published no indicators of compromise and no ATT&CK mapping. Detection right now is mostly downstream: catching the leaked data being used.

### For banks, card issuers and telecoms

- Flag account openings, loans and SIM swaps that use identity details matching the leaked KEPCO population, especially when contact numbers or addresses change at the same time.
- Watch for card-not-present transactions on cards whose numbers may sit in the KEPCO ON dataset.
- Feed the incident into voice phishing monitoring. PIPC and KEPCO both warn of impersonation that uses leaked details to look real.

### For KEPCO suppliers and partners

- Treat any email or call asking to change bank details for KEPCO contracts as suspicious, and confirm it on a known phone number.
- Check mail gateway logs for lookalike KEPCO domains and for messages that quote real bid or contract numbers.
- Alert staff named in SRM that targeted phishing using their employee number and affiliation is likely.

### For operators of similar customer portals

The KEPCO case has a pattern worth hunting for on your own platforms. The signs KEPCO reported were a sudden slowdown on a customer portal and attacks on newly opened convenience functions. Useful checks:

- Unusual volumes of authenticated or unauthenticated API calls to account lookup, billing or payment-method functions.
- Spikes in response size or database read volume on customer-facing services.
- Performance degradation with no matching traffic campaign, which can be bulk extraction.

### ATT&CK techniques to consider

The sources publish no technique mapping. Based only on what KEPCO has said, these are reasonable hypotheses, not confirmed findings: T1190 (Exploit Public-Facing Application) for the open digital service functions, T1213 (Data from Information Repositories) for bulk collection from the portal and procurement databases, and T1657 (Financial Theft) for the extortion email. Update them when KEPCO or PIPC publishes a root cause.

## What should organisations do now?

1. **Notify and protect people first.** If you are an affected customer, use KEPCO's lookup, register for the protection service and freeze credit inquiries where you can.
2. **Verify payment changes out of band.** Suppliers and KEPCO partners should require a call-back on a known number before changing any bank details.
3. **Warn staff named in SRM.** Brief them on phishing that uses their employee number and affiliation.
4. **Watch card and bank accounts.** Report suspicious transactions to the card issuer, and phishing attempts to the police or the Korea Internet and Security Agency (KISA), as BleepingComputer advises.
5. **Audit your own convenience features.** Any organisation that has opened customer data to new self-service or API functions should review their authorisation checks and rate limits. KEPCO named exactly those functions as the target.
6. **Do not collect what you cannot protect.** Storing national ID, bank and card numbers together in one customer platform is what made this breach so damaging.

## How does it compare with KEPCO's October leak?

This is KEPCO's second confirmed leak in about a month, and it is far larger.

| | October 2026 leak | November 2026 breach |
|---|---|---|
| People affected | 35,528 | 1,520,248 |
| Who | Employees, about 10,000 retirees, 68 partner staff | Customers, company representatives, KEPCO and partner staff |
| What leaked | Names, affiliations, employee numbers, contact details; 408 employees' facial authentication data; IP, ID and password data for 14,957 CCTV units | Resident registration numbers, bank and card details, billing data, procurement user data |
| How it surfaced | Data exposed on an overseas server, per Boannews | Dark web post, extortion email and a portal slowdown |
| Size | Baseline | About 43 times larger |

Boannews reports KEPCO first put the October figure at 24,769 employees and said customer data was safe. Further exposures came out during the National Assembly audit. On 19 October, at that audit, Kim Dong-cheol promised fundamental innovation in information security, according to The Public.

The November breach is also part of a wider pattern of vendor and platform breaches. Our [KARTE breach analysis](/experimental/karte-breach-plaid-integration-keys-754-companies/) and our coverage of the [Keio ransomware attack](/experimental/keio-ransomware-data-breach/) show how one compromised platform can expose very large populations in East Asia.

## What is the government doing?

PIPC opened its investigation on 23 November with on-site checks and data requests. It will examine how the leak happened, its scale, whether KEPCO met its legal safeguard duties and whether it notified and reported correctly. PIPC says it will impose penalties if it finds violations.

PIPC's notice also points to tougher rules for public agencies. The fine cap for serious repeated violations was raised from 2 billion won to 5 billion won, with public disclosure of violations and more accountability for agency heads. PIPC is working with KISA to stop the leaked data being distributed online.

According to The Public, the Office for Government Policy Coordination said on 26 November it is considering a civil service inspection of KEPCO. A National Assembly committee is also pursuing hearings.

## What is still unknown?

- **The entry point.** KEPCO named open digital service functions but no vulnerability, product or method.
- **The intrusion dates.** No source gives when the attackers first got in or how long they had access.
- **Whether AI was involved.** KEPCO mentioned AI; nobody has shown evidence of it.
- **Who did it.** Noiem made a claim and a Telegram seller is active, but PIPC and KEPCO have attributed nothing. This article does not speculate.
- **Whether card numbers were complete.** Not stated anywhere.
- **The real scope.** The Telegram seller's 1.04 million figure and Noiem's bid and contract data both go beyond KEPCO's disclosure. Neither has been verified.
- **When services return.** Sources say some external services were suspended but give no restoration dates.

## The bottom line

The KEPCO data breach exposed national ID, bank and card data for hundreds of thousands of customers. Within days it was on sale, while KEPCO had still not said how the attacker got in. For people in the dataset the risk is identity fraud and convincing phishing. For every organisation running a customer portal, the lesson is that new convenience features are new attack surface, and a database holding ID and payment data in one place will be extracted together.

## Sources

- [KEPCO press release, 22 November 2026 (Korean)](https://www.kepco.co.kr/home/media/newsroom/pr/boardView.do?boardMngNo=15&boardNo=3197)
- [PIPC: investigation into KEPCO personal information leak (Korean)](https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS074&mCode=&nttId=12664)
- [BleepingComputer: South Korea's power giant KEPCO confirms data breach impacting 1.5 million](https://www.bleepingcomputer.com/news/security/south-koreas-power-giant-kepco-confirms-data-breach-impacting-15-million/)
- [SecurityWeek: 1.5 Million Impacted by Data Breach at South Korean Electric Company KEPCO](https://www.securityweek.com/1-5-million-impacted-by-data-breach-at-south-korean-electric-company-kepco/)
- [DailySecu: dark web claim of KEPCO personal and bidding data (Korean)](https://www.dailysecu.com/news/articleView.html?idxno=209634)
- [DailySecu: KEPCO hack confirmed as 1.52 million leak (Korean)](https://www.dailysecu.com/news/articleView.html?idxno=209657)
- [Boannews: KEPCO ON and procurement network breached (Korean)](https://www.boannews.com/news/articleView.html?idxno=147429)
- [SBS: KEPCO leaked data traded on Telegram (Korean)](https://news.sbs.co.kr/news/endPage.do?news_id=N1008865831)
- [The Public: KEPCO leak one month after CEO apology (Korean)](https://www.thepublic.kr/news/articleView.html?idxno=328848)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
