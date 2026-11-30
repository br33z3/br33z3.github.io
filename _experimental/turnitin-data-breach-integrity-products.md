---
title: "Turnitin Data Breach: 54 Days of Access, What Was Taken"
short_title: "Turnitin Breach"
description: "Turnitin data breach: attackers had access to its integrity products from 1 Oct to 23 Nov 2026. Names and emails may be exposed; Kroll notices due 14 Dec."
date: 2026-11-30
order: 155
image: /assets/images/experimental/turnitin-data-breach-integrity-products.png
image_alt: "Turnitin data breach: 54 days of unauthorised access to Similarity, iThenticate and Feedback Studio"
tags: [Turnitin data breach, Turnitin, education cybersecurity, edtech security, data breach, incident response, LMS security]
tldr:
  - "Turnitin says attackers had unauthorised access to systems behind Similarity, SimCheck, iThenticate and Turnitin Feedback Studio between 1 October and 23 November 2026, by exploiting flaws in certain application functions."
  - "The data that may be involved is Turnitin account information, including names and email addresses for a subset of users. Turnitin says it has no indication that student papers were accessed."
  - "ExamSoft, Gradescope, LiftUpp and ProctorExam were not affected, according to Turnitin. No criminal group had claimed the attack as of 30 November."
  - "Kroll will send each affected institution a formal notice by 14 December, and institutions must opt in by 8 January if they want Turnitin to notify affected people for them."
faq:
  - q: "Was Turnitin hacked?"
    a: "Yes. Turnitin told customers on 23 November 2026 that it had found unauthorised activity on some customer-facing systems. On 30 November it said the unauthorised access lasted from 1 October to 23 November 2026."
  - q: "What data was exposed in the Turnitin data breach?"
    a: "According to Turnitin, the information may include Turnitin account information for its integrity products, including names and email addresses for a subset of users. The company says those systems do not collect government ID or institutional financial information."
  - q: "Were student papers stolen in the Turnitin breach?"
    a: "Turnitin says it currently has no indication that student submissions, including papers, were accessed. The forensic investigation with Kroll is still running, so this is the company's current finding, not a final result."
  - q: "Which Turnitin products were affected by the breach?"
    a: "Turnitin names the systems supporting Similarity, SimCheck, iThenticate and Turnitin Feedback Studio. It says ExamSoft, Gradescope, LiftUpp and ProctorExam were not affected."
  - q: "How did attackers get into Turnitin?"
    a: "Turnitin's 30 November letter says the investigation found exploitation of vulnerabilities affecting certain application functionalities. It has not said which functions or which vulnerabilities, and no CVE has been published."
  - q: "Is Turnitin safe to use after the breach?"
    a: "Turnitin says its systems are fully operational and safe to use, that it has identified the attack vectors and that it has validated the containment measures. The University of Colorado Boulder told students they can keep submitting work as normal."
  - q: "Will I be notified if my data was in the Turnitin breach?"
    a: "Kroll will send each affected institution a formal notice by 14 December 2026. Institutions decide by 8 January whether Turnitin notifies affected individuals on their behalf, so your school is the place to ask."
  - q: "Who was behind the Turnitin cyberattack?"
    a: "Nobody has said. Turnitin has not attributed the attack, and as of 30 November no ransomware or extortion group had claimed it or listed Turnitin on a leak site, according to BleepingComputer and BreachNews."
---

For 54 days this autumn, someone had access to the systems behind the tool that millions of students use to hand in their essays. Turnitin, the plagiarism and originality checker used by more than 16,000 institutions, told customers on 30 November 2026 that the unauthorised access ran from 1 October to 23 November.

In short: the Turnitin data breach hit the systems behind Similarity, SimCheck, iThenticate and Turnitin Feedback Studio, and the data that may be exposed is account information such as names and email addresses for some users. Turnitin says it has no sign that student papers were accessed, and it will not share more until Kroll's notices go out by 14 December.

* TOC
{:toc}

## What happened in the Turnitin data breach?

Turnitin has published two letters from chief executive Chris Caren, both on its help centre. The first, on 23 November 2026, said only that the company had found unauthorised activity on certain customer-facing systems. The second, on 30 November, added the dates, the products and a first view of the data.

According to the 30 November letter, there was unauthorised access between 1 October and 23 November 2026 to Turnitin systems supporting its integrity products. Those are Similarity, SimCheck, iThenticate and Turnitin Feedback Studio. The investigation found exploitation of vulnerabilities in certain application functions, and Turnitin says it has identified the attack vectors and validated the containment.

The letter is addressed to institutions that were affected. It opens by telling the reader they are receiving it "because your institution was impacted", which means affected schools now know they are on the list even though the full detail will come later.

<figure>
  <img src="/assets/images/experimental/turnitin-data-breach-integrity-products-timeline.svg" alt="Timeline of the Turnitin breach from first access on 1 October to the January opt-in deadline" width="1200" height="675" loading="lazy">
  <figcaption>The access window closed on 23 November, but institution-level detail will not arrive before 14 December. Data: Turnitin letters, CU Boulder OIT.</figcaption>
</figure>

### What Turnitin said on 23 November

The first letter was short. Turnitin said it had activated its incident response plan, started an investigation with outside cybersecurity specialists, and notified law enforcement and cyber regulators. It said its systems were fully operational and safe to use, and that the affected customer-facing systems do not collect government identification or institutional financial information.

It did not say which systems were involved, when the activity started, how the intruder got in, or whether any data was taken. The 30 November update filled in the dates, the products and the rough type of data.

## What is Turnitin, and why does this breach matter?

Turnitin is a service that compares student work against a large database of papers and web content to flag possible plagiarism, and it also offers AI writing detection. SecurityWeek and Daily Security Review describe the company as a subsidiary of Advance Publications.

The scale is the reason this matters. BleepingComputer, citing Turnitin's media kit, gives more than 16,000 institutions in 185 countries and 71 million students. BreachNews, citing Turnitin's website, gives more than 74 million students and 2 million instructors. The two student figures differ, likely because they come from different Turnitin pages, but both put the user base in the tens of millions.

Most students never visit Turnitin directly. As the University of Colorado Boulder points out, Turnitin is mainly reached through the learning management system (LMS), the platform such as Canvas, Moodle or Brightspace where courses and assignments live. That makes Turnitin part of the school's supply chain: a third-party service plugged into a core system.

### Which Turnitin products are affected?

| Product | Affected? | What it is |
|---|---|---|
| Turnitin Similarity | Yes | Similarity checking for institutions |
| SimCheck | Yes | Similarity checking for publishers |
| iThenticate | Yes | Similarity checking for researchers and publishers |
| Turnitin Feedback Studio | Yes | Submission, grading and feedback inside the LMS |
| ExamSoft | No | Exam delivery |
| Gradescope | No | Grading tool |
| LiftUpp | No | Clinical skills assessment |
| ProctorExam | No | Online exam proctoring |

The affected and unaffected list comes from Turnitin's 30 November letter. The short product descriptions are ours.

## What data may have been exposed?

Turnitin says the information may include Turnitin account information for its integrity products, including names and email addresses for a subset of users. It says it has no current indication that student submissions, including papers, were accessed.

That is narrower than many feared when the first letter came out. Turnitin's database holds more than 1.9 billion student papers, according to Shattered, citing Turnitin's website, and the papers would have been the most sensitive part of the service.

Two caveats apply. First, "may include" and "currently have no indication" are the language of an investigation still running. Turnitin says it will not have more to share until 14 December. Second, some blogs have speculated about password hashes, course enrolment data or essay text. Turnitin has not said any of that, and we found no primary source supporting it.

<figure>
  <img src="/assets/images/experimental/turnitin-data-breach-integrity-products-what-happened.svg" alt="Five-step flow of what Turnitin says happened, from application flaws to Kroll forensics" width="1200" height="675" loading="lazy">
  <figcaption>Turnitin describes the entry point only as flaws in certain application functions; the specific bug has not been published. Data: Turnitin.</figcaption>
</figure>

## How did the attackers get in?

Turnitin's only statement on the entry point is that the investigation found exploitation of vulnerabilities affecting certain application functionalities. In plain terms, the attackers abused bugs in Turnitin's own web application rather than, as far as Turnitin has said, phishing an employee or using a stolen password.

The company has not named the functions, has not published a CVE, and has not said whether the bugs were known before the attack. A CVE is a public identifier for a specific vulnerability; without one, outside researchers cannot check the flaw or confirm the fix.

SecurityWeek listed the kinds of customer-facing systems Turnitin runs: the student submission portal, the instructor grading interface, integration APIs for institutions and reporting dashboards. Turnitin has not said which of these, if any, was the one exploited. Treat any article that names a specific component as guesswork until Kroll's findings are out.

### Who is behind the Turnitin attack?

Nobody knows publicly. Turnitin has not attributed the attack. BleepingComputer reported on 24 November that no ransomware group had claimed it, and BreachNews found no Turnitin listing on major leak-site trackers. Shattered reported the same on 30 November. We will not guess.

## Who is affected, and how do I check?

Institutions that use any of the four integrity products are the ones to watch. Turnitin's 30 November letter went to institutions it considers impacted. If your institution received it, you are on the list, but you will not know which users until Kroll's notice arrives.

For individual students and staff the answer is simpler: your school decides. Turnitin says each affected institution gets a formal notice from Kroll by 14 December with institution-specific details and the information needed to assess its legal duties. Each institution then has until 8 January to opt in to having Turnitin notify affected people for it.

<figure>
  <img src="/assets/images/experimental/turnitin-data-breach-integrity-products-by-the-numbers.svg" alt="Four headline numbers for the Turnitin data breach including 54 days of access" width="1200" height="675" loading="lazy">
  <figcaption>The access window is known; the number of affected users is not, and no group has claimed the attack. Data: Turnitin, BleepingComputer, BreachNews.</figcaption>
</figure>

### What one university told its students

The University of Colorado Boulder posted a notice on 24 November. Its Office of Information Technology said it had no indication that student or instructor information, assignments or other university data was exposed, and that students could keep submitting work as normal.

Because its students reach Turnitin through Canvas, the university also added monitoring to make sure Canvas itself was not affected. Its statement predates the 30 November update and is not a forensic finding.

## How should institutions detect misuse?

Turnitin has not published indicators of compromise, MITRE ATT&CK mappings or a list of malicious IP addresses. MITRE ATT&CK is a public catalogue of attacker techniques that defenders use to describe and hunt for behaviour. If we map the one thing Turnitin did say, exploitation of application flaws, the closest technique is T1190, Exploit Public-Facing Application. That mapping is ours, not Turnitin's.

For an institution, the realistic risks are not inside Turnitin's servers, which only Turnitin and Kroll can investigate. They are at the edges you control.

### Watch the LMS integration

Review your LMS logs for Turnitin's integration account or tool from 1 October onward. Look for calls at unusual hours, from unexpected IP ranges, or for actions the integration does not normally perform, such as reading courses or users it never touched before. Your LMS vendor's audit logs and API access logs are the sources to use.

### Watch for phishing that uses the breach

Names and email addresses are exactly what a phishing campaign needs, and a real breach notice gives attackers a believable story. Expect emails that claim to be from Turnitin, Kroll or the university and ask users to "verify" an account. CU Boulder already warned that neither it nor Turnitin will ask for a password by email, text or phone. Track reports to your phishing mailbox that mention Turnitin, and block lookalike domains. We have seen the same trick with [fake Microsoft 365 outage notices that reuse real incident IDs](/experimental/microsoft-365-outage-phishing-held-messages-lure/).

### Watch Turnitin administrator accounts

Check the Turnitin administrator accounts for your institution: who has them, when they last logged in and whether any settings or integration keys changed during the access window.

## What should institutions do now?

1. **Confirm whether you are impacted.** Check whether your Turnitin administrators or contract contacts received the 30 November letter. Make sure the right person will receive Kroll's notice by 14 December.
2. **Decide on notification before 8 January.** Talk to your privacy officer or legal counsel early. Decide whether Turnitin or your institution will notify affected people, and what your local law and any student records rules require.
3. **Rotate static integration keys.** Turnitin's help centre has a guide, updated around 26 November, for rotating integration keys. It covers LTI 1.1, Moodle Direct V2, the Moodle plagiarism plugin, Brightspace and the Canvas Plagiarism Framework. Turnitin does not tie the guide to the breach, but rotating shared keys after a supplier incident is cheap insurance. The guide warns that rotation interrupts the integration until the new key is entered in the LMS, so schedule it.
4. **Know which integration you use.** The same guide says LTI 1.3 needs no manual rotation because it uses keyset URLs with no static keys, and rotation is handled by Turnitin. LTI is the standard that lets an LMS launch external tools; version 1.3 replaces shared secrets with signed tokens.
5. **Warn users about phishing now.** Send a short message telling students and staff that the university and Turnitin will never ask for a password by email, and where to report suspicious messages.
6. **Add monitoring at the LMS.** Follow CU Boulder's lead and watch the LMS for activity from the Turnitin integration that does not fit normal use.
7. **Review the contract.** Check what your agreement with Turnitin says about breach notification times, data retention and audit rights. This incident is a good test of whether those terms are enough.

## How does this compare with other edtech breaches?

The Turnitin data breach lands in a year that has already been hard on education technology. Two earlier cases are useful for context.

| Incident | Disclosed | Way in | Data involved | Claimed by |
|---|---|---|---|---|
| Turnitin | 23 and 30 Nov 2026 | Flaws in application functions | Account info: names, emails for some users | No one so far |
| Instructure (Canvas) | 1 May 2026 | Not stated by Instructure; ShinyHunters claimed a platform flaw | Names, emails, student IDs, user messages | ShinyHunters |
| PowerSchool | 7 Jan 2025 | Stolen credential for the PowerSource support portal | Student and teacher records, SSNs and medical data for a subset | Extortion actor (unnamed) |

### Instructure and Canvas, May 2026

BleepingComputer reported that Instructure, which makes Canvas, disclosed an incident on 1 May 2026 and confirmed that names, email addresses, student ID numbers and messages between users were exposed. ShinyHunters claimed the attack. Its numbers changed between postings: Security Affairs reported claims of 275 million people at nearly 9,000 schools, while BleepingComputer reported claims of over 240 million records from almost 15,000 institutions. Instructure did not confirm either figure. It rotated application keys and made customers re-authorise API access.

### PowerSchool, January 2025

PowerSchool disclosed its attack on 7 January 2025. BleepingComputer reported that the attacker used stolen credentials to reach the PowerSource support portal and then a maintenance tool to pull data from school districts' databases. The attacker claimed records for 62.4 million students and 9.5 million teachers; PowerSchool did not confirm the numbers and paid a ransom.

### What the comparison shows

Turnitin looks smaller on what is confirmed so far: account data for some users, no papers, no claim. But it shares the pattern of the other two. A single supplier sits behind thousands of schools, so one bug or one stolen login becomes thousands of separate incidents. We saw the same shape outside education in the [KARTE breach, where one vendor hack leaked keys for 754 companies](/experimental/karte-breach-plaid-integration-keys-754-companies/), and closer to students in the [College Board breach that took CSS Profile offline](/experimental/college-board-breach-css-profile-signup-flaw/).

## What we still do not know

- **The vulnerability.** Turnitin names no function, component or CVE.
- **The numbers.** There is no count of affected users or institutions. "A subset of users" could be small or large.
- **The detection story.** The letters give the end of the access window, 23 November, but not when or how Turnitin noticed it.
- **The data, finally.** "May include" names and emails is a first view. Kroll's findings could narrow or widen it.
- **The actor.** No attribution and no claim. If an extortion group appears later, the story could change quickly.
- **The student counts.** Turnitin's own published figures differ between sources, 71 million in BleepingComputer's citation of the media kit and more than 74 million in BreachNews' citation of the website.

## The bottom line

Turnitin says attackers exploited bugs in its integrity products for 54 days and may have seen names and email addresses, but not student papers. The real detail arrives with Kroll's notices by 14 December, and institutions have until 8 January to decide who tells their students. Until then, the useful work is local: rotate static integration keys, watch the LMS connection, and warn users that phishing about this breach is coming.

## Sources

- [Turnitin: Letter from CEO Chris Caren to customers on 30 November 2026 (includes the 23 November letter)](https://helpcenter.turnitin.com/hc/en-us/articles/50603173309197-Letter-from-Turnitin-CEO-Chris-Caren-to-customers-on-30-November-2026)
- [Turnitin: How do I rotate the integration keys for my Turnitin Integrity account?](https://helpcenter.turnitin.com/hc/en-us/articles/50643645039373-How-do-I-rotate-the-integration-keys-for-my-Turnitin-Integrity-account)
- [University of Colorado Boulder OIT: Turnitin Security Incident](https://oit.colorado.edu/news/turnitin-security-incident)
- [BleepingComputer: Turnitin discloses cyberattack affecting customer-facing systems](https://www.bleepingcomputer.com/news/security/turnitin-discloses-cyberattack-affecting-customer-facing-systems/)
- [SecurityWeek: Plagiarism Checker Turnitin Investigating Cyberattack](https://www.securityweek.com/plagiarism-checker-turnitin-investigating-cyberattack/)
- [BreachNews: Turnitin Confirms Cyberattack on Customer-Facing Systems as Investigation Continues](https://breachnews.com/cyber-attacks/turnitin-cyberattack-customer-facing-systems/)
- [Shattered: Turnitin Cyberattack, 7 Days On, No Data Findings](https://shattered.io/turnitin-cyberattack-customer-facing-systems-seven-days-no-data-findings-nov-30/)
- [Daily Security Review: Turnitin Investigates Cyberattack on Customer-Facing Systems](https://dailysecurityreview.com/cyber-security/turnitin-investigates-cyberattack-on-customer-facing-systems/)
- [BleepingComputer: Instructure confirms data breach, ShinyHunters claims attack](https://www.bleepingcomputer.com/news/security/instructure-confirms-data-breach-shinyhunters-claims-attack/)
- [Security Affairs: Educational tech firm Instructure data breach may have impacted 9,000 schools](https://securityaffairs.com/191686/cyber-crime/educational-tech-firm-instructure-data-breach-may-have-impacted-9000-schools.html)
- [BleepingComputer: PowerSchool hacker claims they stole data of 62 million students](https://www.bleepingcomputer.com/news/security/powerschool-hacker-claims-they-stole-data-of-62-million-students/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
