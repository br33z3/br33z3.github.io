---
title: "God Mode at the Border: 6 Countries' Passport Data Exposed"
short_title: "God Mode at the Border"
description: "God Mode at the Border: Eaton Zveare found login flaws in visa and passport systems in 6 countries, exposing millions of records and Sam Altman's passport."
date: 2026-12-10
order: 369
image: /assets/images/experimental/god-mode-at-the-border-passport-visa-systems-exposed.png
image_alt: "God Mode at the Border research on exposed passport and visa systems in six countries"
tags: [God Mode at the Border, Eaton Zveare, Black Hat Europe 2026, passport data exposed, broken authentication, government security, web application security]
tldr:
  - "God Mode at the Border is a Black Hat Europe 2026 talk by security researcher Eaton Zveare, presented and published on 10 December 2026. He found login and authorisation flaws in immigration, passport and visa systems in Nigeria, Ethiopia, Fiji, Ghana, Sri Lanka and Zambia."
  - "Depending on the system, the flaws let an outsider view passport details, approve or deny visas, read a watchlist of 1,278 people and search border records, without a valid account."
  - "Exposed travellers included Sam Altman, Bill Gates, UK and Scandinavian royals and heads of state, according to Zveare's write-up. OpenAI told WIRED that Altman has since changed his passport."
  - "Zveare says every flaw is now fixed. Fixes took between 2 days (Sri Lanka) and about 8 months (Fiji), and in at least one system someone else had already been inside."
faq:
  - q: "What is God Mode at the Border?"
    a: "It is the title of a talk and blog post by security researcher Eaton Zveare, presented at Black Hat Europe 2026 in London on 10 December 2026. It describes how flawed login pages let him reach administrator views of passport, visa and immigration systems in six countries."
  - q: "Which countries' immigration systems were exposed?"
    a: "Nigeria, Ethiopia, Fiji, Ghana, Sri Lanka and Zambia. Some aggregator sites said seven countries, but TechCrunch and Zveare's own write-up both list six."
  - q: "Was Sam Altman's passport exposed?"
    a: "Yes, according to Zveare. Altman's passport details from a 2023 visit to Nigeria were visible in a Nigerian system. OpenAI told WIRED that Altman has since changed his passport."
  - q: "How many passport and visa records were exposed?"
    a: "There is no single verified total. Zveare's figures include 2.47 million Nigerian domestic passport applications, about 1.51 million Ghanaian visa records, about 1.3 million Ethiopian e-visa applications and up to 830,000 Nigerian international passport applications."
  - q: "Were the immigration systems actually hacked by criminals?"
    a: "There are signs of earlier intruders in two places. A Sri Lankan system had an account logo defaced by someone calling themselves UnM@SK, and Zveare says someone had used Nigeria's border system AI assistant to try to pull data, sometimes succeeding with e-visa records."
  - q: "Are the God Mode at the Border vulnerabilities fixed?"
    a: "Zveare says all of them are fixed and there is no active threat. Several systems were taken offline or replaced rather than patched, and none of the six governments commented publicly at the time of disclosure."
  - q: "What kind of vulnerability was it?"
    a: "Mostly broken authentication: login and role checks that ran in the user's browser instead of on the server, plus unauthenticated APIs, IDOR bugs, hardcoded credentials and, in Ghana, unsalted MD5 password hashes."
  - q: "Did AI play a role in the God Mode at the Border research?"
    a: "No. Zveare says the research was done by hand over months, before the recent wave of AI-assisted hacking. He warns that AI tools now make this kind of flaw far quicker to find and exploit."
---

Bill Gates, Sam Altman, Prince Harry and a sitting UK national security adviser all had something in common this year: their passport details sat behind government login pages that did not really check who was logging in. A researcher who found them started with a Bing search for "backoffice admin login".

God Mode at the Border is the name of that research. Security researcher Eaton Zveare presented it at Black Hat Europe 2026 in London on 10 December 2026 and published a detailed write-up the same day; TechCrunch first reported it that morning. In short: flaws in the login pages of immigration, passport and visa systems in six countries (Nigeria, Ethiopia, Fiji, Ghana, Sri Lanka and Zambia) let an outsider act as an administrator, view millions of passport and visa records and, in some systems, approve or deny visas. Zveare says every flaw is now fixed.

This article explains what was exposed in each country, how the login bypasses worked at a conceptual level, how long each government took to respond, and what any organisation running a web back office should check.

* TOC
{:toc}

## What is God Mode at the Border?

God Mode at the Border is a Black Hat Europe briefing titled "God Mode at the Border: Compromising Global Passport, Visa, and Immigration Systems", given by Eaton Zveare in the application security offense track. Zveare is an independent researcher who publishes his work at eaton-works.com. In 2026 alone his blog covered flaws in agentic AI debt collection platforms, a Tata nexarc OTP exposure, a Volvo/Eicher fleet platform and a Coal India CCTV platform.

The phrase "god mode" refers to what he ended up with: administrator or officer-level views of national border systems, reached without a legitimate account. TechCrunch's Zack Whittaker wrote that the flaws let him approve and deny visas, access vetting systems, read watchlists and view passport details.

<figure>
  <img src="/assets/images/experimental/god-mode-at-the-border-passport-visa-systems-exposed-headline-numbers.svg" alt="Four headline figures from the God Mode at the Border research on six national border systems" width="1200" height="675" loading="lazy">
  <figcaption>Six countries, and several systems that each held more than a million passport or visa records. Data: Eaton Zveare, TechCrunch.</figcaption>
</figure>

### Why it matters now

Many governments moved passport, visa and border workflows online in the last few years, often through contractors. Zveare's point is that the weakest part of these systems was not the server or the database but the login page in front of them. TechCrunch quotes his warning that it only takes "one new vibe-coded system to cause a new disaster."

## Which countries were affected and what was exposed?

All six countries ran at least one system that Zveare could enter. The table summarises what his write-up says was reachable in each.

| Country | System (builder, per Zveare) | What was reachable | Scale |
|---|---|---|---|
| Nigeria | Passport back offices, Newworks, BMIS border system | Passport and visa applications, approvals, watchlist, traveller movements | 2.47M domestic passport applications, up to 830k international |
| Ethiopia | E-visa admin portal (Ethiopian Airlines) | Approve or deny visas, change fees and validity, manage users | About 1.3M applications since October 2022 |
| Ghana | eCIMS (Eagle London) | Create a Super Administrator, change visa status | 1,510,023 visa records, 52k users |
| Zambia | ZIMS (dotGov Solutions) | Search passport records with photos | 87k results for one first name; total unknown |
| Sri Lanka | RCMS (built by IOM, run by immigration department) | Readmission cases, user accounts with plaintext passwords | About 40k applications |
| Fiji | ImmiHub (ITGalax) | All applications, including children's data | About 26k applications |

<figure>
  <img src="/assets/images/experimental/god-mode-at-the-border-passport-visa-systems-exposed-records-by-system.svg" alt="Bar chart comparing passport and visa records reachable in each exposed border system" width="1200" height="675" loading="lazy">
  <figcaption>Nigeria, Ghana and Ethiopia each exposed records in the millions; Zambia's total could not be counted. Data: Eaton Zveare blog.</figcaption>
</figure>

The figures do not all agree. Zveare's overview gives 830,000 Nigerian international passport applications across 54 embassies, while another passage of the same post gives 370,000. Fiji is 24,000 in his overview and 26,000 in the body. Gadget Review, citing WIRED, rounded the overall exposure to "over 4 million" records. Treat every total as approximate.

## Who was exposed?

The records covered ordinary applicants, but also people whose travel details are normally closely guarded. Zveare's write-up names:

- **Business and tech leaders:** Sam Altman (from a 2023 Nigeria visit), Bill Gates (in Nigeria, Ethiopia and Zambia), Visa CEO Ryan McInerney, Marriott CEO Anthony Capuano and Ethereum co-founder Vitalik Buterin.
- **Royals:** Prince Harry, Meghan Markle, an unsigned passport of Prince Edward, the Queen of Denmark and the Crown Princess of Sweden.
- **Politicians and officials:** heads of state, UK prime ministers, current and former UK national security advisers, and, in Zambia's system, Hillary Clinton, Jill Biden and Kamala Harris.
- **Diplomats and their families:** in Fiji, a US State Department third secretary and a UK defence adviser, with their children's passport and birth certificate data.

TechCrunch also reports that Zambia's system held about 1,200 North Korean travellers and that some Nigerian data came from embassies serving tens of thousands of applicants in the US and Canada. OpenAI did not answer TechCrunch, but told WIRED that Altman has since changed his passport.

## How did the login bypasses work?

The short answer: in most systems the decision "is this person allowed in, and with what role" was made by JavaScript running in the visitor's own browser, and the server did not check it again. Broken authentication is the general name for this class of flaw: the application fails to properly verify who a user is before granting access.

Below is a conceptual walk-through per country. It describes the design mistakes, not a recipe.

<figure>
  <img src="/assets/images/experimental/god-mode-at-the-border-passport-visa-systems-exposed-login-bypass-pattern.svg" alt="Five-step diagram of a client-side login check that a backend API trusts without verification" width="1200" height="675" loading="lazy">
  <figcaption>When the browser decides who is an administrator, anyone who can edit the page can become one. Conceptual, based on Eaton Zveare's write-up.</figcaption>
</figure>

### Nigeria: roles decided in the browser

Nigeria's international passport back office was a single-page application using Keycloak, an open-source identity product. Zveare altered the login script in his browser so that a failed token refresh was ignored and his roles and profile were filled in with fixed values. The application then showed the full back office, including the ability to approve applications.

The most sensitive system was BMIS, the Border Management Information System. An unauthenticated API returned encrypted traveller data that the page itself decrypted, and the login could be spoofed so any credentials worked. Behind it sat a live list of entries and exits, a watchlist of 1,278 people, about 5 million advance passenger records with risk scores, and deportation tools. Zveare notes that BMIS had MFA, IP restrictions and geofencing, and none of it helped, because the bypass happened before those controls were consulted.

### Ethiopia: a token check the client could satisfy

The Ethiopian e-visa admin portal, built by Ethiopian Airlines, validated a JWT claim in a way the client could control, and used a system token fetched with hardcoded credentials. A JWT (JSON Web Token) is a signed token that tells a server who a user is; it only protects anything if the server verifies it. One query returned a 530 MB response holding 334,000 applications from 2025.

### Fiji, Sri Lanka, Zambia and Ghana

- **Fiji's ImmiHub** returned verification codes, CAPTCHA answers and one-time passwords inside API responses, had an IDOR (insecure direct object reference, where changing an ID in a request returns someone else's data) and admin APIs that accepted ordinary user tokens.
- **Sri Lanka's RCMS** exposed an unauthenticated list of user accounts from border, intelligence and police agencies; a user-details API returned plaintext passwords.
- **Zambia's ZIMS** had a sound-looking login, but a hidden web service answered passport searches with records and photos.
- **Ghana's eCIMS** returned every user with unsalted MD5 password hashes and let a single request create a Super Administrator account. Zveare says every API there was unauthenticated.

## Was anyone else already inside?

Yes, in at least two systems. Zveare found that the Kuwait account in Sri Lanka's RCMS had its agency logo defaced by someone signing as "UnM@SK". TechCrunch reports the defacement without naming the country.

In Nigeria's BMIS, Zveare says someone had been using the system's built-in AI assistant to try to extract sensitive data, and in some cases obtained e-visa data. Neither source says who that was or how much was taken, and no government has confirmed a breach.

## How long did the fixes take?

Zveare began disclosing in December 2025. He reported Nigeria on 8 December 2025 through a contact at the US Cybersecurity and Infrastructure Security Agency (CISA), who passed it to Nigeria's national CERT. The other five followed in February. His write-up gives month and day for the February reports without a year; the timeline only fits early 2026.

<figure>
  <img src="/assets/images/experimental/god-mode-at-the-border-passport-visa-systems-exposed-disclosure-timeline.svg" alt="Timeline from discovery of the Nigerian back office to the Black Hat Europe 2026 talk" width="1200" height="675" loading="lazy">
  <figcaption>A year passed between the first report and the public talk. Data: Eaton Zveare, TechCrunch.</figcaption>
</figure>

Response speed varied enormously. Only Nigeria's and Fiji's CERTs replied; the CERTs of Ethiopia, Sri Lanka, Zambia and Ghana did not. In those four countries the fixes came from contacting the private contractors directly, sometimes through LinkedIn.

<figure>
  <img src="/assets/images/experimental/god-mode-at-the-border-passport-visa-systems-exposed-days-to-fix.svg" alt="Bar chart of days each government system took to fix the reported flaws" width="1200" height="675" loading="lazy">
  <figcaption>Contractors reached directly fixed in days; Fiji took about eight months through its CERT. Data: Eaton Zveare disclosure timeline.</figcaption>
</figure>

Ghana's system was taken down after several follow-ups in March and replaced by a new platform in May. Nigeria took its passport systems offline for what it called maintenance and kept fixing issues through 2026. Zveare notified all parties of his Black Hat briefing on 9 September 2026. Gadget Review reports that none of the six governments responded to press questions at the time of disclosure.

## How does it compare with earlier passport data leaks?

Passport data has leaked before, but usually through a single breach of a single organisation. God Mode at the Border is different in kind: the same simple design mistake repeated across six national systems built by different contractors.

| Case | What happened | Root cause | Write access? |
|---|---|---|---|
| God Mode at the Border (Dec 2026) | 6 countries' border and visa systems | Client-side auth, open APIs | Yes, visa approvals and user management |
| [Changi Airport data breach](/experimental/changi-airport-data-breach-1-7-million-passports/) | 1.7M passports taken | Cloud booking system breach | Not reported |
| [Keio ransomware attack](/experimental/keio-ransomware-data-breach/) | 1.6M passports at risk | Ransomware intrusion | No |
| [College Board breach](/experimental/college-board-breach-css-profile-signup-flaw/) | Applicant data via a signup flaw | Broken account logic | Limited |

The write access is what sets this case apart. Reading a passport is a privacy failure; approving a visa or removing an approval at the border is an integrity failure that affects who can enter a country.

## How can defenders detect this kind of flaw?

You will not find it with a network scanner. Detection has to look at whether the server enforces identity on every request.

### What to test

- Call each back-office API directly without a session, with an expired token and with an ordinary user's token. Any data in the response is a finding.
- Check whether role or permission data in API responses or local storage changes what the server returns, not only what the page shows.
- Look for verification codes, OTPs, password hashes or decryption keys in any response sent to the browser.
- Increment numeric IDs in requests to see whether the server checks ownership.
- Search for forgotten endpoints such as old ASMX or SOAP services, which Zambia's case shows can bypass a sound login.

### What to log and alert on

- API requests to admin endpoints from sessions that never completed server-side authentication.
- Unusually large responses, such as the 530 MB query in Ethiopia's case.
- Sequential ID access patterns from one client.
- New administrator accounts created outside the normal workflow, and changes to account branding or logos.
- Prompts to internal AI assistants that ask for bulk personal data.

This kind of testing also maps onto the MITRE ATT&CK technique T1190, Exploit Public-Facing Application, which covers attackers abusing internet-facing software for initial access.

## What should organisations running web back offices do?

1. **Enforce authentication and authorisation on the server, for every API call.** Treat anything the browser sends, including roles and claims, as untrusted.
2. **Inventory every endpoint,** including legacy web services, and remove or protect anything not behind the same check.
3. **Never return secrets to the client:** OTPs, CAPTCHA answers, password hashes and decryption keys stay on the server.
4. **Hash passwords with a modern algorithm** such as bcrypt or Argon2, never unsalted MD5.
5. **Require independent security testing in contractor agreements,** with a named contact who must answer vulnerability reports.
6. **Give your CERT a working inbox and a deadline.** Four of the six national CERTs never replied to Zveare.
7. **Review logs for past abuse** after any fix, as both the defacement and the AI-assistant queries show others may have got there first.

For teams that build quickly with AI coding tools, the same lesson appears in our look at [AI coding agent prompt injection](/experimental/ai-coding-agent-prompt-injection-git-push-531-sites/): automation speeds up shipping, but someone still has to check what the server trusts.

## Is AI involved, and is it getting worse?

Not in this research. Zveare says the work was done by hand over months, before the recent wave of AI-assisted hacking, and that his post is entirely human-written. His concern is forward-looking: he writes that AI now makes this kind of hacking possible in a single day with little human effort.

That claim is his opinion, not a measured result, but it matches what defenders have reported this year about automated tools finding exposed admin panels at scale, as covered in our article on [AI agent intrusions](/experimental/ai-agent-intrusions-infrawatch-128-attacks/).

## Open questions

- **Total records:** no source gives a verified total, and Zveare's own figures differ in places.
- **Who else got in:** the identity of "UnM@SK" and of whoever queried Nigeria's AI assistant is unknown, as is what they took.
- **Government confirmation:** none of the six governments has publicly confirmed the findings or notified affected travellers, as far as the sources show.
- **Seven or six countries:** some aggregator coverage says seven; TechCrunch and the original post list six.
- **Replacement systems:** Zveare says he knows of no other system with the same flaws, but he did not audit the platforms that replaced the old ones.

## The bottom line

God Mode at the Border shows that a border system can have MFA, geofencing and IP filters and still be wide open if the login decision is made in the browser. Six countries exposed passport and visa data, and in several cases visa approval itself, through basic authentication mistakes that a server-side check would have stopped. Any organisation running a web back office should test its APIs without the front end before someone else does.

## Sources

- [Eaton Zveare: God Mode at the Border (10 Dec 2026)](https://eaton-works.com/2026/12/10/god-mode-at-the-border/)
- [TechCrunch: Government immigration systems around the world exposed millions of people's passports and travel data (10 Dec 2026)](https://techcrunch.com/2026/12/10/government-immigration-systems-around-the-world-exposed-millions-of-peoples-passports-and-travel-data/)
- [Gadget Review: Government immigration systems worldwide exposed millions of people's passports and travel data (10 Dec 2026)](https://www.gadgetreview.com/government-immigration-systems-worldwide-exposed-millions-of-peoples-passports-and-travel-data)
- [Eaton Works blog index](https://eaton-works.com/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
