---
title: "Korea Post Data Breach: 113,855 Became 730,000 in 2 Days"
short_title: "Korea Post Breach"
description: "Korea Post data breach: a delivery-change service leaked names, addresses and phone numbers of about 730,000 registered mail users over 8 days."
date: 2026-12-01
order: 203
image: /assets/images/experimental/korea-post-data-breach-730000-registered-mail.png
image_alt: "Korea Post data breach exposing about 730,000 registered mail senders and recipients"
tags: [Korea Post data breach, South Korea, data breach, smishing, PIPC, web application security, incident response]
tldr:
  - "Attackers using overseas IP addresses pulled names, addresses and phone numbers through the mobile Internet Post Office's recipient delivery-location change service, covering registered mail in transit from 17 to 24 November 2026."
  - "Korea Post first disclosed 113,855 affected people on 28 November, a figure based on one day of data. After checking all eight days it put the total at about 730,000 on 30 November, roughly 6.4 times higher."
  - "Korea Post says no account or card numbers were exposed. It suspended the delivery-change and non-member login services, blocked attack IP addresses, and reported to the PIPC and police on 25 November."
  - "The main risk now is targeted smishing: texts about address changes, extra delivery fees or leak compensation. Korea Post tells customers to check registered mail only by typing the tracking number into its own site or app."
faq:
  - q: "What happened in the Korea Post data breach?"
    a: "Attackers reached the recipient delivery-location change service on Korea Post's mobile Internet Post Office and looked up personal data tied to registered mail in delivery between 17 and 24 November 2026. Korea Post detected it on 25 November."
  - q: "How many people were affected by the Korea Post data breach?"
    a: "About 730,000 people, according to Korea Post's count announced on 30 November 2026. The first figure of 113,855, released on 28 November, covered only one of the eight affected days and included corporate customers."
  - q: "What data was leaked from Korea Post?"
    a: "Names, addresses and phone numbers of registered mail senders and recipients. Korea Post says financial data such as bank account and card numbers was not included."
  - q: "How did hackers get into the Internet Post Office?"
    a: "Korea Post has only said that attackers using overseas IP addresses accessed the delivery-location change service and looked up customer details. It has not published a vulnerability, a technique or the number of IP addresses involved."
  - q: "Who is behind the Korea Post hack?"
    a: "Nobody has been named. Korea Post called it an unlawful external hacking attack and asked police to investigate. No group has been attributed in the reporting so far."
  - q: "Is the Korea Post breach linked to the KEPCO breach?"
    a: "No link has been reported. Korean media covered them together because both are public-sector leaks disclosed within days of each other, but neither Korea Post nor investigators have connected them."
  - q: "How can I check if my data was exposed in the Korea Post breach?"
    a: "Korea Post says it is notifying affected customers individually with the leaked items and contact points, and it opened a dedicated damage desk at its postal customer centre on 1 December 2026."
  - q: "What should I do if I sent or received registered mail in South Korea in late November 2026?"
    a: "Treat any text or call about address changes, extra delivery fees or leak compensation as suspicious, do not open links or QR codes in them, and check mail status only by entering the tracking number in the official Internet Post Office site or Korea Post app."
---

South Korea's postal service first said 113,855 people were hit. Two days later the number was about 730,000, because the first count covered only one of the eight days the attackers were pulling data.

In short: the Korea Post data breach is an abuse of the mobile Internet Post Office's recipient delivery-location change service that exposed the names, addresses and phone numbers of registered mail senders and recipients between 17 and 24 November 2026. Korea Post says no financial data leaked, but the exposed details are exactly what a convincing delivery scam needs.

This article covers what Korea Post and Korean media have confirmed, where the reports disagree, who is at risk, and what operators of similar lookup services should change now.

* TOC
{:toc}

## What is the Korea Post data breach?

The Korea Post data breach is an incident in which attackers using overseas IP addresses accessed a customer-facing feature of the mobile Internet Post Office and looked up personal data tied to registered mail in delivery. Korea Post, formally the Korea Post Service Agency (우정사업본부), operates under the Ministry of Science and ICT.

Registered mail (등기우편) is tracked mail that needs a signature or a confirmed hand-over. In Korea it carries court papers, tax notices, bank cards and official letters, so the sender and recipient records it produces are linked to real addresses and active phone numbers.

<figure>
  <img src="/assets/images/experimental/korea-post-data-breach-730000-registered-mail-key-numbers.svg" alt="Four headline figures from the Korea Post data breach, from 8 days to 730,000 people" width="1200" height="675" loading="lazy">
  <figcaption>The first count covered one day; the full eight days were about 6.4 times larger. Data: Korea Post statements as reported by Korean media.</figcaption>
</figure>

### Why does it matter beyond the headline number?

The data set is small in fields but sharp in timing. It describes people who were expecting a specific piece of registered mail that same week. A scam text that says "your registered mail could not be delivered" lands very differently when the sender already knows your name, address and that a delivery was in progress.

## How did the attack work?

Korea Post has said only that attackers using overseas IP addresses accessed the recipient delivery-location change service (수취인 배달장소 변경 서비스) and looked up the name, address and phone number of customers whose registered mail was in delivery. Herald Business, citing Yonhap, describes the service as one that sends a delivery notice by SMS so the recipient can choose a place to receive the item.

### What is a delivery-location change service?

It is a self-service feature that lets a recipient redirect a parcel or letter, for example to a security office or a neighbour, without calling the post office. To work, it has to show enough of the delivery record for the user to recognise their item. That makes it a lookup function: give it the right input and it returns personal data.

Lookup functions like this are a known weak spot in web applications. If the check that ties a request to the rightful recipient is weak, or if a non-member path skips it, an attacker can query records at scale. Korea Post has not said which of these, if any, applied here, so treat this as context rather than a finding.

<figure>
  <img src="/assets/images/experimental/korea-post-data-breach-730000-registered-mail-attack-flow.svg" alt="Five-step flow showing how the delivery-change service exposed registered mail customer data" width="1200" height="675" loading="lazy">
  <figcaption>The entry point was an ordinary customer feature, not a back-office system; Korea Post has not disclosed the exact technique. Data: Korea Post via Yonhap and Herald Business.</figcaption>
</figure>

### Was the non-member login involved?

Korea Post suspended both the delivery-location change service and the non-member (guest) login service after detection, according to Herald Business, Digital Today and UPI. No source says the guest login was the entry point. Suspending it suggests Korea Post considered it part of the exposed path, but that is an inference, not a statement.

### Was it automated?

None of the reports describe the query volume, the number of IP addresses or any automation. About 730,000 records in eight days averages roughly 91,000 people a day, which is far beyond manual lookups, but Korea Post has not published how the requests were made.

## Korea Post data breach timeline

The dates below come from Korea Post statements as reported by Yonhap, Herald Business, Digital Today, The Public, Korea NGO News and CWN.

<figure>
  <img src="/assets/images/experimental/korea-post-data-breach-730000-registered-mail-timeline.svg" alt="Timeline of the Korea Post breach from 17 November queries to the 1 December damage desk" width="1200" height="675" loading="lazy">
  <figcaption>Detection came the day after the last exposed records, and the full count arrived five days later. Data: Korea Post via Yonhap, Herald Business, Digital Today.</figcaption>
</figure>

| Date (2026) | Event |
|---|---|
| 17-24 November | Records of registered mail in delivery are looked up through the delivery-change service |
| 23 November | Korea NGO News reports that unusual traffic was noticed internally and checks began; no other outlet mentions this |
| 25 November, about 10:30 | Korea Post recognises signs of the breach, reports to the PIPC and asks police to investigate |
| 28 November | First disclosure: 113,855 people, including corporate customers, from one day of data |
| 30 November | Total revised to about 730,000 after all eight days are analysed |
| 1 December | Dedicated damage desk opens at the postal customer centre; CWN reports no confirmed damage cases yet |

Digital Today dates the 730,000 announcement to 1 December, while The Public, Korea NGO News and Leaders Fact say 30 November. Digital Today also gives the detection time as about 10:00 rather than 10:30.

## How many people were affected?

About 730,000, according to Korea Post. No outlet has published an exact final number. Korean sources describe the jump as more than six times the first count; 730,000 divided by 113,855 is about 6.4.

### Why did the number jump?

The 113,855 figure came from analysing one day out of eight. Korea Post published it before finishing the rest, and Herald Business noted at the time that the remaining days were still being examined. Releasing a partial number early is defensible for warning people quickly, but it should be labelled as partial everywhere it appears, and the early English coverage often treated it as a total.

### People or records?

Most sources say 730,000 people (명). CWN uses both people and records (건) in the same article. The first figure included corporate customers, so the count of private individuals may be lower.

## What data was exposed?

Names, addresses and phone numbers. Digital Today, The Public, Korea NGO News, Leaders Fact and CWN say both senders and recipients of registered mail were affected; Herald Business describes them only as registered mail customers.

Korea Post says no financial information, such as bank account or card numbers, was included. That claim comes from Korea Post itself and has not been independently checked in any report.

## Who is affected and how do you check exposure?

Anyone who sent or received registered mail through Korea Post that was in delivery between 17 and 24 November 2026 may be affected. Corporate senders are in the data set too, which matters for firms that send large volumes of registered notices.

1. Korea Post says it is notifying affected customers individually, listing the leaked items, precautions and contact points.
2. A dedicated damage desk opened at the postal customer centre on 1 December, according to CWN. Herald Business reports weekday and weekend hours of 9:00 to 18:00, with weekend calls limited to leak questions.
3. Victims can also report to the Personal Information Infringement Report Center, the police or the Financial Supervisory Service, and take disputes to the Personal Information Dispute Mediation Committee, according to CWN.

## What do the smishing warnings say?

Korea Post warns customers not to open links or scan QR codes in messages about address changes, extra delivery fees or leak compensation. It tells people to check a registered item only by entering the tracking number (등기번호) on the Internet Post Office site or the Korea Post app.

It also warns about calls or texts that impersonate courts, the police, the National Tax Service, banks or Korea Post and ask for resident registration numbers or account and card numbers, according to The Public and Digital Today. Herald Business notes Korea Post had already warned in September 2026 about forged mail-arrival notices whose courier number or QR code pointed to phishing.

Smishing is phishing by SMS: a text that pushes the reader to a fake site or a call-back number. Leaked name, address and delivery data is what turns a generic smishing text into one that looks like a real notice.

## How to detect abuse of lookup services like this

Korea Post has not published indicators or MITRE ATT&CK mappings. For teams running similar self-service lookups (delivery changes, order tracking, appointment or claim status), the incident points to a few concrete checks.

### Log sources to watch

- Web application and API gateway logs for the lookup endpoint: requests per client IP, per session and per input value.
- WAF and bot-management logs: request rates from hosting and VPN ranges, and from countries where you have few genuine users.
- Authentication logs for guest or non-member sessions: how many lookups each guest session performs.
- Outbound SMS logs: a spike in delivery notices or verification messages that nobody requested.

### Behaviours that should alert

- One client or session querying many different tracking numbers, especially in sequence.
- Lookups that return data but are never followed by an actual delivery change.
- A steady lookup rate around the clock, which genuine customers do not produce.
- Sudden growth in traffic from overseas IP addresses to a domestic-only service.

### ATT&CK techniques to consider

As an analyst mapping, not one published by Korea Post: T1190 (Exploit Public-Facing Application) if a flaw was used, T1078 (Valid Accounts) if guest or member sessions were abused, and T1119 (Automated Collection) if the lookups were scripted. Downstream, T1566 (Phishing) covers the expected smishing.

## What should organisations do now?

1. **Inventory every lookup that returns personal data without a full login.** Tracking, delivery-change and status pages are often built for convenience and reviewed last.
2. **Return less.** Korea Post itself says it will minimise the personal data each service displays. Mask names and addresses unless the user has proved they are the recipient.
3. **Bind lookups to proof of ownership.** Require a one-time code sent to the recipient's own phone before showing anything, rather than accepting a tracking number alone.
4. **Rate-limit per session, per IP and per target.** Cap how many distinct tracking numbers one client can query in a day.
5. **Alert in real time.** Korea Post detected this the day after the last exposed records; a per-hour lookup threshold would have fired on day one.
6. **Publish partial counts as partial.** If you disclose early, say clearly how much of the window the figure covers.

## How does it compare with other recent Korean breaches?

Korea Post's disclosure came days after Korea Electric Power Corporation (KEPCO) reported a much larger leak, and Korean outlets reported the two side by side. Leaders Fact also mentions a recent incident at the Financial Security Institute.

<figure>
  <img src="/assets/images/experimental/korea-post-data-breach-730000-registered-mail-compared.svg" alt="Bar chart comparing Korea Post first count, Korea Post final count and KEPCO records" width="1200" height="675" loading="lazy">
  <figcaption>Korea Post's revised total is about half of KEPCO's record count. Data: Korea Post, KEPCO via Leaders Fact.</figcaption>
</figure>

| | Korea Post (Nov 2026) | KEPCO (Nov 2026) | Coupang (2025) |
|---|---|---|---|
| Scale | About 730,000 people | About 1.52 million records | About 33.7 million accounts |
| Entry point | Delivery-location change service | Customer platform and e-procurement system | Access via overseas servers, per Coupang |
| Data | Name, address, phone | Employee, customer and vendor data | Name, email, phone, shipping address, some order history |
| Financial data | None, per Korea Post | See our KEPCO article | None, per Coupang |
| First count vs final | 113,855 to about 730,000 | Not applicable here | 4,500 accounts to 33.7 million |

The Coupang pattern is the closest match: a small first figure that grew by orders of magnitude once the full window was examined. Our [breakdown of the KEPCO data breach](/experimental/kepco-data-breach/) covers that incident's timeline and the Telegram sale that followed. For another case of personal data leaking through a booking or service layer rather than a core database, see the [Flight Centre data breach](/experimental/flight-centre-data-breach-booking-system/), and for test systems holding real customer data, the [Rakuten Securities data breach](/experimental/rakuten-securities-data-breach-test-environment/).

### Is Korea Post a frequent target?

Yes. Herald Business cites figures from the office of lawmaker Kim Jang-gyeom, based on ministry data: of 56,076 hacking attempts against the Ministry of Science and ICT and 64 affiliated bodies from 2020 to August 2025, 52,656, or 93.9%, targeted Korea Post and its affiliates.

## What is still unknown?

- **The technique.** No report names a vulnerability, a bypassed check, or whether guest login was the entry point.
- **The exact count.** Only "about 730,000" has been published, and it mixes individuals with corporate customers.
- **When the intrusion began.** The 17-24 November dates describe the mail records exposed, not necessarily the first access.
- **IP blocking scope.** Herald Business and Leaders Fact say all overseas IPs were blocked from the mobile site; Digital Today and Korea NGO News say only the IPs used in the attack.
- **Who did it.** No actor has been named, and no claim has been reported.
- **Misuse.** CWN reported no confirmed damage cases as of 1 December. Korea Post has not said whether the data has appeared for sale.

## The bottom line

The Korea Post data breach did not need a database dump: a customer convenience feature returned names, addresses and phone numbers for about 730,000 people over eight days. The first public number covered one day and understated the scale by more than six times. Any service that shows personal data in exchange for a tracking number should be treated as an authentication endpoint, with rate limits, ownership checks and real-time alerts to match.

## Sources

- [Korea Times (Yonhap): Internet Post Office hacked, data of at least 113,000 customers leaked](https://www.koreatimes.co.kr/southkorea/law-crime/20261128/internet-post-office-hacked-personal-data-of-at-least-113000-customers-leaked)
- [UPI: South Korea confirms data breach affecting 113,855 postal customers](https://www.upi.com/Top_News/World-News/2026/11/29/korea-post-cybersecurity-data-breach/1701795994367/)
- [News.az: South Korea postal service hacked](https://news.az/news/south-korea-postal-service-hacked-data-of-over-113-000-customers-leaked)
- [CyberCenter: Korea Post registered-mail customer data breach brief](https://cybercenter.space/insights/korea-post-registered-mail-data-breach-november-2026/)
- [Herald Business: delivery-location change service breached (Korean)](https://biz.heraldcorp.com/article/10952385)
- [Digital Today: Internet Post Office leak reaches 730,000 (Korean)](https://www.digitaltoday.co.kr/news/articleView.html?idxno=719425)
- [The Public: Internet Post Office confirms 730,000 leaked (Korean)](https://www.thepublic.kr/news/articleView.html?idxno=329267)
- [Korea NGO News: hacking damage expands to 730,000 (Korean)](https://www.ngonews.kr/news/articleView.html?idxno=244690)
- [Leaders Fact: after KEPCO, Korea Post breached too (Korean)](http://www.leadersfact.co.kr/news/articleView.html?idxno=23863)
- [CWN: 730,000 Korea Post leak, delivery text and QR code warning (Korean)](https://www.cwn.kr/news/articleView.html?idxno=63063)
- [TechCrunch via Yahoo: Coupang says data breach exposed nearly 34M customers](https://www.yahoo.com/news/articles/korea-coupang-says-data-breach-122615155.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
