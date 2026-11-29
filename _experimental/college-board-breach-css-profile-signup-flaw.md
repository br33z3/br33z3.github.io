---
title: "College Board Breach: A Signup Flaw Took CSS Profile Down"
short_title: "College Board Breach"
description: "The College Board breach hit account signup and CSS Profile days before Dec 1 aid deadlines. What was accessed, what is unconfirmed, and what to do now."
date: 2026-11-29
order: 60
image: /assets/images/experimental/college-board-breach-css-profile-signup-flaw.png
image_alt: "College Board breach takes CSS Profile and new account signup offline in November 2026"
tags: [College Board breach, CSS Profile, data breach, password reset abuse, education security, incident response]
tldr:
  - "On Thanksgiving, 26 November 2026, students reported unexpected password changes on College Board accounts. On 27 November College Board confirmed unauthorized access to its account creation and CSS Profile systems."
  - "College Board says attackers saw basic account information for a subset of users and triggered some password resets. It told BleepingComputer the entry point was a flaw in the signup page for professional accounts, found with AI-powered tools."
  - "A third-party vendor that stores submitted financial aid information was breached at the same time, and College Board believes the two are linked. The vendor is unnamed and the number of affected accounts has not been published."
  - "New account creation and CSS Profile were taken offline, with some aid deadlines falling on 1 December and an SAT on 5 December. College Board says it has no evidence that test scores or exam content were accessed."
faq:
  - q: "What happened in the College Board breach?"
    a: "In late November 2026 attackers gained access to the College Board systems used to create new accounts and submit CSS Profile financial aid applications. College Board says they accessed basic account information for a subset of users and started password resets in some cases."
  - q: "Was my College Board password changed by hackers?"
    a: "Some users received emails saying their password was changed from an unfamiliar device, and some could not log in or reset manually. College Board says it will issue password resets to affected students, proctors and other professionals, so expect a reset notice and change your password through the official site, not a link you did not request."
  - q: "Is CSS Profile down because of the breach?"
    a: "Yes. College Board temporarily disabled CSS Profile and new account creation on 27 November 2026 in response to the unauthorized activity. As of 29 November it had not given a date for restoring either service."
  - q: "Were SAT scores or Social Security numbers exposed in the College Board breach?"
    a: "College Board says it has no evidence of improper access to its repository of test scores and content. It has not said whether financial details or Social Security numbers were exposed, and a separately breached vendor that stores financial aid information is still under investigation."
  - q: "What about financial aid deadlines on December 1?"
    a: "BleepingComputer reports that some aid deadlines fall as early as 1 December and that College Board is working on ways to help families finish applications or extend deadlines. Families should contact each college's financial aid office directly and keep a record of the outage."
  - q: "Did AI tools hack the College Board?"
    a: "College Board's preliminary assessment is that the activity involved sophisticated AI tools used against other major institutions. It has not published technical evidence, and outlets disagree on whether a specific tool was named."
  - q: "Has anyone claimed the College Board attack?"
    a: "No. According to BleepingComputer, no threat group had claimed responsibility and College Board said it had not been contacted by any threat actors as of 28 November 2026."
  - q: "What should I do if I have a College Board account?"
    a: "Reset your password on the official site once resets are offered, change it anywhere else you reused it, turn on multi-factor authentication for the email account tied to College Board, and treat unexpected emails about aid or test registration as possible phishing."
---

Students sitting down to Thanksgiving dinner on 26 November 2026 started getting emails saying their College Board password had just been changed, one of them from a device in North Bergen, New Jersey. A day later College Board switched off CSS Profile, the financial aid form thousands of families need, five days before some aid deadlines.

In short: the College Board breach is a confirmed intrusion into the systems used to create accounts and submit CSS Profile aid applications. Attackers read basic account information for a subset of users and reset some passwords, reportedly through a flaw in the signup page for professional accounts. A linked third-party vendor that holds financial aid data was breached at the same time. Test scores were not accessed, according to College Board.

* TOC
{:toc}

## What happened in the College Board breach?

College Board confirmed on Friday 27 November 2026 that it had found unauthorized activity affecting certain user accounts and products. Its security update says the actors reached the systems that students and professionals use to create new accounts and to submit CSS Profile applications.

That access, the update says, let them view basic account information for a subset of users and start password resets in some cases. College Board told BleepingComputer the exposed details were information submitted during registration, such as names and email addresses.

The company has not published the number of affected accounts. It told BleepingComputer only that the incident affects a small portion of its total user base, and that it is working with outside cybersecurity experts.

### What is a password reset attack?

A password reset attack is when an intruder uses an account recovery or administration function to set a new password on someone else's account. It locks the real owner out and hands the attacker a working login, which is why it shows up first as a user complaint rather than a security alert.

## Timeline: from Thanksgiving emails to a CSS Profile shutdown

The incident surfaced through users, not through a public detection. BleepingComputer reports that students posted on Reddit and that a parent contacted the outlet after their son was locked out.

<figure>
  <img src="/assets/images/experimental/college-board-breach-css-profile-signup-flaw-timeline.svg" alt="Timeline of the College Board breach from 26 November reports to the 5 December SAT" width="1200" height="675" loading="lazy">
  <figcaption>The breach landed in the busiest week of the aid calendar, with deadlines and an SAT inside ten days. Data: College Board, BleepingComputer.</figcaption>
</figure>

| Date (2026) | Event | Source |
|---|---|---|
| Thu 26 Nov | Students report password changes; one email cites a device in North Bergen, New Jersey | BleepingComputer |
| Fri 27 Nov | College Board posts a security update; new accounts and CSS Profile disabled | College Board |
| Sat 28 Nov | College Board tells BleepingComputer about the signup flaw and a linked vendor breach | BleepingComputer |
| Tue 1 Dec | Earliest financial aid deadlines for some colleges | BleepingComputer, Startup Fortune |
| Sat 5 Dec | Next SAT administration | BleepingComputer |

As of 29 November, the official security page still carried its 27 November 8:30 PM EST update, with no restoration date for either service.

## How did the attackers get in?

College Board told BleepingComputer that the threat actors used AI-powered tools to discover a vulnerability in the signup page for professional accounts, then exploited it. Professional accounts are the ones used by counsellors, test proctors and other staff, as opposed to students.

That is the only description of the entry point so far. College Board has not named the flaw, said whether it allowed account takeover directly or only gave a foothold, or said when it was introduced or fixed.

<figure>
  <img src="/assets/images/experimental/college-board-breach-css-profile-signup-flaw-attack-flow.svg" alt="Four reported stages of the College Board intrusion from signup flaw to password resets" width="1200" height="675" loading="lazy">
  <figcaption>The reported chain runs from a signup page flaw to locked-out students; each step comes from College Board's account and is not independently confirmed. Data: College Board via BleepingComputer.</figcaption>
</figure>

### Why is a signup page a target?

A signup page is one of the few parts of a web application that accepts input from anyone on the internet without a login. If the code that creates accounts also assigns roles, links organisations or touches existing records, a logic flaw there can reach far more than the new account being created. A professional signup flow is especially sensitive because professional roles usually carry more permissions than student ones.

### What did the attackers do with the access?

According to College Board, two things: they read basic account details and started password resets on some accounts. The student cases BleepingComputer describes fit that pattern. Users got a password change notice, then could not log in with their old password or complete a manual reset.

## What was exposed, and what was not?

The picture is incomplete, and the sources describe it with different levels of detail.

| Data or system | Status | Who says so |
|---|---|---|
| Account creation system | Accessed | College Board |
| CSS Profile submission system | Accessed | College Board |
| Names and email addresses | Accessed for a subset of users | College Board via BleepingComputer |
| Account passwords | Some reset by attackers | College Board |
| Test scores and exam content | No evidence of access | College Board |
| Financial aid documents held by a vendor | Vendor breached; scope under investigation | College Board via BleepingComputer |
| Number of affected accounts | Not disclosed | BleepingComputer |

### What is CSS Profile and why does it matter here?

CSS Profile is College Board's online application that colleges and scholarship programs use to award non-federal institutional aid. Its site says it unlocks more than $14 billion in such aid each year. It sits alongside IDOC, College Board's Institutional Documentation Service, where families upload tax returns, W-2 forms and other financial documents that College Board then passes to colleges.

That is why the vendor breach is the part to watch. BleepingComputer notes that these services collect highly sensitive financial information. College Board has not said that any of it was exposed, and the parent who spoke to BleepingComputer said they had no way of knowing whether their son's uploaded tax returns were accessed during the time someone else controlled his account.

<figure>
  <img src="/assets/images/experimental/college-board-breach-css-profile-signup-flaw-stakes.svg" alt="Three headline figures on the College Board breach: aid volume, accounts disclosed, vendor breach" width="1200" height="675" loading="lazy">
  <figcaption>Billions in aid flow through the affected system, yet the account count and the vendor's name are still unknown. Data: CSS Profile site, College Board, BleepingComputer.</figcaption>
</figure>

## Who is affected, and how can you check?

College Board has not published a list or a lookup tool. Based on what it has said, these groups are most likely to be affected:

- **Students who created accounts or filed CSS Profile recently.** The two systems named as accessed are account creation and CSS Profile submission.
- **Professionals.** The reported flaw was in the professional account signup page, and College Board says proctors and other professionals will also get password resets.
- **Families who uploaded documents to IDOC or the aid vendor.** Their exposure depends on the vendor investigation.

The clearest sign of direct impact is a College Board email about a password change you did not make, or a login that suddenly fails. College Board says users should be prepared for password reset notifications, which means families will also see legitimate reset emails in the coming days.

### Will the breach affect the 5 December SAT?

College Board has not said the SAT is affected. BleepingComputer reports it plans to brief the professionals who run the upcoming tests. Existing accounts still work, with reduced functionality according to the official update, so registered students can still sign in.

## Did AI tools really carry out the attack?

College Board's own statement says its preliminary assessment is that the activity involved sophisticated AI tools that have recently been used against other major institutions worldwide. It is careful wording: preliminary, and without technical detail.

The sources disagree on whether a tool was named. Inquisitr reported that a College Board spokesperson said preliminary findings pointed to ARTEX, an open-source AI tool. Startup Fortune, writing the same day, said neither the notice nor BleepingComputer's report named the tools. College Board's public page names no tool. Until College Board confirms it, treat any specific tool as unverified.

If the claim holds up, the College Board breach would join a run of 2026 incidents where victims or investigators pointed to AI agents, including the [CIA breach linked to ARTEX](/experimental/cia-breach-artex-ai-tool-us-intelligence/) and the [Bell Canada intrusion by an 'agentic' hacker](/experimental/bell-canada-breach-agentic-hacker-maximo/). Our explainer on [why ARTEX is so popular with attackers](/experimental/artex-framework-why-so-popular/) covers what those tools can and cannot do.

### Why the AI angle changes little for defenders

Whether a person or an agent found the bug, the fix is the same: the signup and password reset flows have to enforce authorization on the server, and abnormal reset activity has to raise an alert. An AI claim also makes a breach sound inevitable, which can distract from the plain question of how a public signup page reached existing accounts.

## How does this compare with earlier education breaches?

College Board has faced data incidents before, though none of the type seen this week. PowerSchool is the closest recent comparison in the education sector.

| Incident | When | Entry point | Scale | Data |
|---|---|---|---|---|
| College Board, CSS Profile | Nov 2026 | Reported flaw in professional signup page | Not disclosed | Names, emails; vendor scope pending |
| PowerSchool | Disclosed 7 Jan 2025 | Stolen credentials for a customer support portal | 62.5 million students, 9.5 million teachers (per PowerSchool, as reported) | Included SSNs, medical data and grades for a subset |
| SAT test items leak | Aug 2016 | Insider-held materials passed to Reuters | Hundreds of test questions | Exam content, not personal data |
| College Board NY settlement | Feb 2024 | Not a breach: licensing of student data | Over 237,000 NY students in 2019 | Names, contacts, GPAs, scores |

Two contrasts stand out. PowerSchool started with a stolen credential, while College Board describes an application flaw, which points at its own code rather than a customer's password hygiene. And in PowerSchool the stolen data went straight to an extortion demand; here no group has made contact or claimed the attack, according to BleepingComputer.

## How do you detect signup and password reset abuse?

Neither College Board nor BleepingComputer has published indicators of compromise or MITRE ATT&CK mappings. Based on the reported behaviour, the closest ATT&CK techniques are T1190 (Exploit Public-Facing Application) for the signup flaw and T1098 (Account Manipulation) for the password resets. That mapping is ours, not the sources'.

For any organisation running public signup and recovery flows, these are the signals that would have caught this pattern early:

### Application and identity logs

- **Password resets without a matching user request.** A reset that was not preceded by a "forgot password" request from the account owner's usual device or email click is a strong anomaly.
- **Resets initiated by non-admin or new accounts.** Any reset, role change or email change performed by an account created minutes earlier should page someone.
- **Bursts of resets from one source.** Many resets from one IP, ASN or device fingerprint in a short window, especially across unrelated accounts.
- **Signup requests with unexpected parameters.** Fields such as role, organisation ID or user ID that the form never sends, appearing in requests to the signup endpoint.

### User reports

The first signal here was students posting about password changes. Route "I didn't change my password" support tickets to the security team automatically, and count them per hour. A spike on a holiday is exactly the moment attackers choose.

Our guide on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers request timing and volume tells that apply if automated tooling is involved.

## What should families and defenders do now?

For students, parents and professionals with College Board accounts:

1. **Reset your College Board password when the official reset arrives**, by going to the site directly rather than clicking a link in an unexpected email.
2. **Change the password anywhere you reused it**, starting with the email account tied to College Board.
3. **Turn on multi-factor authentication on that email account.** Control of the inbox is control of every reset link.
4. **Contact each college's aid office about deadlines.** Ask whether they will accept late CSS Profile submissions and keep a note of the outage dates.
5. **Watch for phishing.** Expect fake "College Board security" and "verify your aid application" emails that exploit the news.
6. **If you uploaded tax documents, watch for tax and identity fraud** and consider a credit freeze until the vendor investigation reports.

For teams that run public signup and account recovery:

1. **Re-test signup and reset flows for authorization flaws**, including parameters the client never sends.
2. **Separate professional and consumer signup paths** and require verification before any elevated role is granted.
3. **Alert on resets not initiated by the owner** and on any account modification by newly created accounts.
4. **Rate-limit and fingerprint resets** per source and per target.
5. **Inventory vendors that hold sensitive data** and confirm they will notify you within hours, not weeks. The [1Password breach via a stolen GitHub token](/experimental/1password-breach-stolen-github-token/) shows how often the weak link sits with a supplier.

## Open questions

- **How many accounts were affected?** College Board has said only "a subset" and "a small portion".
- **Who is the vendor, and what did it lose?** The vendor that stores financial aid information is unnamed, and its scope is under investigation.
- **Was financial data exposed?** No source confirms or rules out access to uploaded tax documents or Social Security numbers.
- **What exactly was the signup flaw, and is it fixed?** College Board has given one sentence on it.
- **Was a specific AI tool involved?** Outlets disagree, and the official page names none.
- **When will CSS Profile return, and will deadlines move?** BleepingComputer reports College Board is working on solutions; no extension has been announced.

## The bottom line

The College Board breach is a reminder that the least glamorous pages of a web app, signup and password reset, are often the most exposed. Attackers reportedly turned a professional signup flaw into locked-out students and a disabled aid system during the most deadline-heavy week of the year. The AI angle is unproven; the vendor breach and the missing account count are the details that will decide how serious this becomes.

## Sources

- [College Board: Security Incident Updates](https://newsroom.collegeboard.org/securityupdate)
- [BleepingComputer: College Board confirms data breach after unauthorized password changes](https://www.bleepingcomputer.com/news/security/college-board-confirms-data-breach-after-unauthorized-password-changes/)
- [CSS Profile home page](https://cssprofile.collegeboard.org/)
- [About CSS Profile](https://cssprofile.collegeboard.org/about)
- [CSS Profile: Institutional Documentation Service (IDOC)](https://cssprofile.collegeboard.org/idoc)
- [Inquisitr: College Board suspends CSS Profile and new sign-ups after hack it ties to AI tools](https://www.inquisitr.com/college-board-hack-css-profile-suspended/)
- [Startup Fortune: College Board takes CSS Profile offline after hack it ties to AI tools](https://startupfortune.com/college-board-takes-css-profile-offline-after-hack-it-ties-to-ai-tools/)
- [BleepingComputer: PowerSchool hacker claims they stole data of 62 million students](https://www.bleepingcomputer.com/news/security/powerschool-hacker-claims-they-stole-data-of-62-million-students/)
- [THE Journal: Massive breach exposes hundreds of questions for future SAT exams](https://thejournal.com/articles/2016/08/05/massive-breach-exposes-hundreds-of-questions-for-future-sat-exams.aspx)
- [New York Attorney General: $750,000 settlement with College Board](https://ag.ny.gov/index%2Ephp/press-release/2024/attorney-general-james-and-nysed-commissioner-rosa-secure-750000-college-board)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
