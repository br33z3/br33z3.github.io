---
title: "Changi Airport Data Breach: 1.7M Passports Taken"
short_title: "Changi Data Breach"
description: "Changi Airport data breach: hackers took booking data with passport details on about 1.7 million passengers from a cloud system. What is known and what to do."
date: 2026-12-10
order: 361
image: /assets/images/experimental/changi-airport-data-breach-1-7-million-passports.png
image_alt: "Changi Airport data breach summary card showing passport data of 1.7 million passengers taken"
tags: [Changi Airport, data breach, Singapore, aviation security, passport data, cloud security, phishing]
tldr:
  - "Changi Airport Group (CAG), which runs Singapore's Changi Airport, said on 10 December 2026 that someone gained unauthorised access to one of its cloud-based computing environments. It detected the access on 6 December."
  - "Initial checks show personal data tied to flight bookings, including passport information, of about 1.7 million passengers was taken. CAG says no credit card or banking details were compromised."
  - "The affected environment hosts support systems. CAG says no critical airport systems were affected and flights ran normally. It has isolated the affected systems, informed the authorities and brought in external specialists."
  - "No threat actor, entry point or ransom demand has been made public. The main risk for travellers now is targeted phishing that quotes real trip and passport details."
faq:
  - q: "What happened in the Changi Airport data breach?"
    a: "Changi Airport Group said an unauthorised party accessed one of its cloud-based computing environments, which hosts support systems. The access was detected on 6 December 2026 and disclosed on 10 December 2026. Initial checks show booking-related personal data, including passport information, of about 1.7 million passengers was taken."
  - q: "What data was stolen from Changi Airport?"
    a: "CAG says the data is personal data tied to flight bookings, including passport information. It has not listed the exact fields, such as whether passport numbers, expiry dates or scans were included. It says no credit card or banking details were compromised."
  - q: "Was my data affected in the Changi Airport breach?"
    a: "CAG has not said which travel dates, airlines or booking channels are involved, and the sources reviewed do not describe a lookup tool or individual notifications yet. Anyone who flew through Changi should assume they might be affected and watch for phishing."
  - q: "Were Changi Airport flights disrupted by the cyberattack?"
    a: "No. CAG says no critical airport systems were affected and that there was no impact on flight safety or passenger travel. Flight operations continued normally."
  - q: "Who hacked Changi Airport?"
    a: "Nobody has been publicly named. CAG has not attributed the attack, and the sources reviewed for this article report no claim by a ransomware or extortion group and no leak-site posting."
  - q: "Is the Changi breach linked to the Amadeus breach or the Japan Airlines outage?"
    a: "No source has linked them. AsiaOne mentioned the Singapore Airlines booking breach at Amadeus in November and a Japan Airlines outage on an Amadeus system on 8 December as context, but CAG's statement does not connect its incident to either."
  - q: "What should passengers do after the Changi Airport data breach?"
    a: "Treat unexpected emails, calls and messages that claim to be from airlines, airport operators or government agencies with suspicion, even if they quote your real flight or passport details. Do not pay fees, click links or send identity documents on request, and contact the organisation through its official website instead."
  - q: "How does the Changi breach compare with the SingHealth breach?"
    a: "The 2018 SingHealth breach exposed personal particulars of 1.5 million patients and was made public 16 days after detection. The Changi breach affects about 1.7 million passengers and was disclosed four days after detection. Attribution, cause and regulator action for Changi are not yet known."
---

Someone walked out of Changi Airport's cloud with passport details on about 1.7 million passengers, and the airport noticed only on 6 December. Four days later, on 10 December 2026, Changi Airport Group (CAG) went public. Flights never stopped, but the data that makes the most convincing travel scams is now in unknown hands.

In short: the Changi Airport data breach is a confirmed theft of personal data tied to flight bookings, including passport information, of about 1.7 million passengers, taken from a cloud environment that hosts CAG's support systems. CAG says no card or banking data was taken and no critical airport systems were affected. The story was first reported on 10 December 2026 through CAG's own statement, carried that day by The Straits Times (via The Star/ANN) and AsiaOne. This article covers what CAG has confirmed, what it has not, how this compares with SingHealth, SITA and the recent Amadeus breach, and what travellers and security teams should do now.

* TOC
{:toc}

## What is the Changi Airport data breach?

The Changi Airport data breach is unauthorised access to "one of Changi Airport Group's cloud-based computing environments", in CAG's words as quoted by The Straits Times. CAG is the company that operates Changi Airport, Singapore's main international airport.

According to the statement carried by The Straits Times/ANN and AsiaOne, CAG says:

- the unauthorised access was detected on 6 December 2026;
- the environment "hosts support systems", and no critical airport systems were affected;
- initial checks show that personal data tied to flight bookings, including passport information, of about 1.7 million passengers was taken;
- no credit card or banking details were compromised;
- it took immediate steps to contain the incident, including isolating affected systems;
- it has informed the authorities;
- its internal cybersecurity team is being supported by external specialists;
- there was no impact on flight safety or passenger travel.

CAG apologised and urged passengers to stay alert to identity fraud and phishing.

<figure>
  <img src="/assets/images/experimental/changi-airport-data-breach-1-7-million-passports-key-facts.svg" alt="Four key figures from the Changi Airport breach: 1.7 million passengers, detected 6 December, four days to disclosure, no card data" width="1200" height="675" loading="lazy">
  <figcaption>CAG went public four days after detecting the access, with an initial count of about 1.7 million passengers. Data: Changi Airport Group via The Straits Times/ANN, AsiaOne.</figcaption>
</figure>

### Extracted or leaked?

The two outlets describe the same statement in slightly different words. The Straits Times says the data was "extracted"; AsiaOne says it "has been leaked, based on initial checks". Neither says the data has been published anywhere. In security terms, exfiltration means copying data out of a system without permission, and that is what both descriptions point to. Publication on a leak site would be a separate, later event, and none has been reported.

## When did it happen, and how fast did Changi disclose it?

CAG detected the access on 6 December 2026 and disclosed it on Thursday 10 December 2026. The Star's copy of The Straits Times story is timestamped 5:45 pm Malaysia time that day, and AsiaOne's report by Laili Abdeen was published at 5:49 pm and updated at 7:25 pm.

CAG has not said when the intruder first got in. Detection date and intrusion date are often weeks or months apart, so "detected on 6 December" should not be read as "breached on 6 December".

<figure>
  <img src="/assets/images/experimental/changi-airport-data-breach-1-7-million-passports-timeline.svg" alt="Timeline of Singapore aviation data incidents from the Amadeus booking breach in November to the Changi disclosure" width="1200" height="675" loading="lazy">
  <figcaption>The Changi disclosure lands five weeks after Singapore Airlines confirmed booking records were hit in the Amadeus breach. No source links the two. Data: TechRadar, AsiaOne, The Straits Times/ANN.</figcaption>
</figure>

## What data was taken?

CAG describes the data as personal data tied to flight bookings, including passport information. That is the full description in the sources reviewed. CAG has not said:

- which passport fields were involved (number, nationality, expiry date, date of birth, or scans);
- which airlines, booking channels or travel dates are covered;
- whether the 1.7 million figure counts unique people or booking records;
- why booking data with passport details sat in an environment that hosts support systems.

That last point matters, because it decides who else might hold the same data. The statement does not explain which process this environment supported, and anything more specific would be guesswork.

### Why passport data is worse than an email address

A password can be changed in a minute. A passport cannot: its number stays valid until the document is replaced, and replacing it costs time and money. Booking data adds the context a fraudster needs: where you flew, when, and with whom. Together they make it easy to write a message that sounds like it came from your airline or an immigration authority.

## Who is affected?

About 1.7 million passengers, based on CAG's initial checks. CAG has not said how that group was identified, or when those passengers travelled.

The sources reviewed do not describe a lookup tool, a hotline or individual notifications. Until CAG publishes more, anyone who has booked travel through Changi should act as if they might be affected.

### What CAG says passengers should do

CAG, as quoted by AsiaOne, told passengers to be careful with unsolicited emails, calls or messages claiming to be from airlines, airport operators or government agencies. That is the right instinct, and the flow below shows why.

<figure>
  <img src="/assets/images/experimental/changi-airport-data-breach-1-7-million-passports-fraud-chain.svg" alt="Five-step flow showing how stolen booking and passport data can be turned into phishing and identity fraud" width="1200" height="675" loading="lazy">
  <figcaption>This is the risk CAG is warning about, not confirmed misuse: real trip details make fake airline and government messages believable. Risk model based on CAG's warning.</figcaption>
</figure>

## Who is behind the Changi Airport cyberattack?

Nobody knows publicly. CAG has not attributed the attack. The sources reviewed report no claim from a ransomware or extortion group, no ransom demand and no leak-site listing. CAG has not described the entry point, the malware used, or whether credentials were stolen.

This article will not guess. Attribution in breaches like this often takes weeks, and early claims by criminal groups are sometimes false. For an example of a claim that outran the facts, see our breakdown of the [Delta data breach claim by Inception](/experimental/delta-data-breach-claim-inception-leak-site/).

## Is it linked to Amadeus or the Japan Airlines outage?

No source links them. AsiaOne added two other Asian aviation incidents as context:

- Singapore Airlines (SIA) said in November that about 46,000 booking records were accessed without authorisation in a breach at Amadeus, a travel technology provider that supports some SIA reservation and booking processes.
- On 8 December a Japan Airlines system problem cancelled more than 110 flights and affected nearly 15,000 customers. AsiaOne says the problem was with a system operated by Amadeus.

CAG's statement does not mention Amadeus or any other vendor. The JAL event was described as a system outage, not a breach. Treat any link as unproven until CAG or a regulator says otherwise.

### What happened in the Amadeus breach?

TechRadar reported on 4 November 2026 that Amadeus found "a vulnerability affecting a travel booking display environment" and said there was no evidence payment data was accessed. For SIA, the exposed fields were names, booking references, itineraries and booking classes, with contact and travel document details in about 620 records. Cathay Pacific said about 53,000 bookings were affected with exposure from August 2023 to September 2026, and that the attacker used login credentials for a system account. JAL put its count at about 92,000 customers and ANA at 37,800.

## How does the Changi breach compare with earlier cases?

Changi joins a short list of large passenger and citizen data breaches with a Singapore connection or an aviation angle.

<figure>
  <img src="/assets/images/experimental/changi-airport-data-breach-1-7-million-passports-comparison.svg" alt="Bar chart comparing people affected in the Changi, SITA, SingHealth, British Airways and Amadeus breaches" width="1200" height="675" loading="lazy">
  <figcaption>By headcount, Changi sits between SingHealth and the 2021 SITA breach. Counts measure different things: patients, members, customers or bookings. Data: BleepingComputer, Wikipedia, TechRadar, CAG.</figcaption>
</figure>

| Incident | When public | People affected | Data | Cause as reported |
|---|---|---|---|---|
| Changi Airport Group | 10 Dec 2026 | About 1.7 million passengers | Booking data incl. passport information | Unauthorised access to a cloud environment; entry point not disclosed |
| Amadeus (SIA share) | Nov 2026 | About 46,000 SIA booking records | Names, itineraries; travel documents in about 620 records | Vulnerability in a booking display environment, per Amadeus |
| SITA PSS | Feb to Mar 2021 | Over 2.1 million frequent flyers | Frequent flyer numbers, names, tier status | Breach of SITA's passenger service system |
| SingHealth | 20 Jul 2018 | 1.5 million patients | Names, NRIC numbers, addresses, birth dates | State-linked APT, per Committee of Inquiry |
| British Airways | Sep 2018 | About 429,612 people, per the ICO | Names, addresses, payment card data | JavaScript skimmer after a stolen supplier login |

### What the comparison shows

SingHealth is the closest local reference. Its breach was detected on 4 July 2018 and made public on 20 July, a 16-day gap. Changi disclosed in four. SingHealth also shows where this can end: a Committee of Inquiry, 16 recommendations, and PDPC fines of S$750,000 for IHiS and S$250,000 for SingHealth.

British Airways shows the other lesson. Its attacker got in through a supplier's login that had no multi-factor authentication, according to the Wikipedia summary of the ICO findings. That ended in a 20 million pound ICO fine. Third-party access is a recurring theme in travel breaches, and our piece on the [Flight Centre data breach at an unnamed booking vendor](/experimental/flight-centre-data-breach-booking-system/) shows the same pattern.

## How can security teams detect a breach like this?

CAG has published no indicators of compromise or MITRE ATT&CK techniques for this incident. The guidance below is general practice for any organisation holding passenger or identity data in the cloud, not a description of what happened at Changi.

### Log sources to check

- **Cloud control-plane logs** (AWS CloudTrail, Azure Activity Log, Google Cloud Audit Logs): new access keys, role changes, and logins from unusual locations or at unusual hours.
- **Storage and database access logs**: bulk reads, exports or snapshot copies of tables or buckets that hold booking or passport data.
- **Egress and billing data**: a sudden rise in outbound transfer is often the first visible sign of large-scale exfiltration.
- **Identity provider logs**: service accounts or system accounts used interactively. The Cathay Pacific case shows why: the attacker there used a system account's credentials.

### ATT&CK techniques worth monitoring

These are generic techniques for cloud data theft, listed as a watchlist only:

| Technique | ID | What to watch |
|---|---|---|
| Valid Accounts: Cloud Accounts | T1078.004 | Logins by service or admin accounts from new IPs |
| Data from Cloud Storage | T1530 | Large reads from buckets or blobs holding PII |
| Transfer Data to Cloud Account | T1537 | Snapshots or copies shared to unknown accounts |
| Exfiltration Over Web Service | T1567 | Large uploads to file-sharing or storage services |
| Phishing | T1566 | Follow-on lures to customers quoting stolen data |

## What should organisations and travellers do now?

### For security teams at airports, airlines and travel firms

1. **Map where passport data lives.** List every system, including support and analytics environments, that stores passport or travel document fields, and who can reach them.
2. **Cut standing access to that data.** Remove unused service accounts, rotate keys, and require multi-factor authentication for every human and supplier login.
3. **Alert on bulk reads.** Set thresholds for exports and query volumes on tables holding identity data, and send them to someone who will act at night.
4. **Minimise and expire.** Keep passport details only as long as the process needs them, and delete or tokenise them afterwards.
5. **Prepare the customer warning.** Have phishing guidance and a contact channel ready, because the scams start as soon as news breaks.

### For travellers who used Changi

1. **Distrust unexpected contact.** A message that quotes your real flight or passport number is not proof it is genuine.
2. **Never pay or send documents on request.** Airlines and immigration agencies do not ask for passport scans or fees through links in unsolicited messages.
3. **Go to the source.** Use the airline's or CAG's official website or app, typed in yourself.
4. **Watch your identity.** Be alert to accounts or loans opened in your name, and report a compromised passport to the issuing authority if you see misuse.

Singapore has seen a run of data incidents this month. Our article on the [UOB-Kay Hian data breach](/experimental/uob-kay-hian-data-breach-85000-clients-singapore/) covers how scams follow those disclosures.

## What is still unknown?

- **Entry point.** CAG has not said how the attacker got in, whether through a vulnerability, stolen credentials or a supplier.
- **Dwell time.** Only the detection date is public, not when the intrusion started.
- **Exact data fields.** "Passport information" could mean anything from a number to a full scan.
- **Scope.** Which passengers, airlines and dates are covered, and whether 1.7 million is final. Both outlets stress it comes from initial checks.
- **Notification.** Whether CAG will contact passengers individually, and how.
- **Regulators.** CAG says it informed the authorities but, in the sources reviewed, does not name them.
- **Actor.** No group has claimed the attack and no data has been reported for sale.

## The bottom line

Changi lost passport-linked booking data on about 1.7 million passengers from a cloud system that sat outside its critical operations, and it disclosed the breach four days after detection. Flights were never at risk, but passengers are: the realistic threat now is phishing that quotes real trips. For defenders, the lesson is that support environments holding identity data need the same monitoring as the systems that keep planes moving.

## Sources

- [Changi Airport Group: Cybersecurity incident at Changi Airport (newsroom)](https://www.changiairport.com/en/corporate/our-media-hub/newsroom/2026/cybersecurity-incident.html)
- [The Star / The Straits Times (ANN): Changi Airport Group probing cyberattack; passport information of 1.7 million passengers exposed](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/10/changi-airport-group-probing-cyberattack-passport-information-of-17-million-passengers-exposed)
- [AsiaOne: About 1.7 million passengers' passport data exposed in Changi Airport cybersecurity incident](https://www.asiaone.com/singapore/changi-airport-cybersecurity-incident-passenger-data)
- [TechRadar: Singapore Airlines says 46,000 booking records hit following Amadeus breach](https://techradar.com/pro/security/singapore-airlines-says-46-000-booking-records-hit-following-amadeus-breach)
- [BleepingComputer: SITA data breach affects millions of travelers from major airlines](https://www.bleepingcomputer.com/news/security/sita-data-breach-affects-millions-of-travelers-from-major-airlines/)
- [Wikipedia: 2018 SingHealth data breach](https://en.wikipedia.org/wiki/2018_SingHealth_data_breach)
- [Wikipedia: British Airways data breach](https://en.wikipedia.org/wiki/British_Airways_data_breach)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
