---
title: "Banks Sharing SSNs With Reddit and X: 8 Caught, 1 Fixed"
short_title: "Banks Sharing SSNs"
description: "Banks sharing SSNs: researchers found 8 US bank forms sending hashed Social Security numbers to Reddit or X before Submit. Only one bank removed the code."
date: 2026-12-05
order: 295
image: /assets/images/experimental/banks-sharing-ssns-reddit-x.png
image_alt: "Banks sharing SSNs with Reddit and X through ad tracking code on unsubmitted account application forms"
tags: [banks sharing SSNs, Social Security numbers, tracking pixels, Reddit, X, Northwest Bank, CIT Bank]
tldr:
  - "Melurna researchers Sam Jadali and Subham Chatterjee found 8 US banks or credit unions whose online account forms sent hashed personal data to X or Reddit while the form was still being filled in, first reported on 3 December 2026 by Melurna and TechCrunch."
  - "The hashed data included Social Security numbers, emails, phone numbers and, on some forms, driver's licence, passport and military ID numbers, plus the account and routing numbers of the account used to fund the new one."
  - "TechCrunch named Northwest Bank, which paused an eight-week Reddit campaign after being told, and CIT Bank, where it confirmed with a dummy SSN that the matching hash went to X. Only one of the eight banks removed the code."
  - "Hashing does not make this data anonymous: there are only about one billion possible SSNs, and the FTC has said since 2012 that a hashed SSN can be reversed by simply hashing every one."
faq:
  - q: "Are banks sharing Social Security numbers with Reddit and X?"
    a: "According to Melurna researchers and TechCrunch, yes. On 3 December 2026 they reported that online account applications at 8 US banks or credit unions sent hashed Social Security numbers and other identifiers to X or Reddit while the applicant was still typing, before the form was submitted."
  - q: "Which banks shared Social Security numbers with advertisers?"
    a: "TechCrunch named two: Northwest Bank, which sent data to Reddit and paused the campaign after the researchers contacted it, and CIT Bank, owned by First Citizens, which sent data to X and the analytics firm Acoustic. The other six institutions have not been named."
  - q: "Can a website see what I type before I press Submit?"
    a: "Yes. Scripts on a page can read form fields as you type and send their values elsewhere. Melurna's tests showed hashes of typed values leaving the browser while the bank applications were still unfinished."
  - q: "Is a hashed Social Security number safe?"
    a: "No. There are only about one billion possible SSNs, so anyone can hash every one of them and look up a match. FTC staff made this point in 2012 and again in July 2024, saying hashes are not anonymous and can still identify people."
  - q: "What data did the bank forms send?"
    a: "Melurna lists first and last names, email addresses, phone numbers, Social Security numbers, driver's licence numbers, passport numbers and military ID numbers, depending on the form. Some forms also sent the account and routing numbers of the account used for the opening deposit."
  - q: "Did Reddit or X use the bank data?"
    a: "That is not known. Melurna says it could verify what left its browser but not whether X or Reddit linked those visits to an account. Reddit told TechCrunch it prohibits advertisers from sending sensitive data and stores what it collects in hashed form. X did not respond."
  - q: "What should I do if I applied for a bank account online?"
    a: "The banks have not published affected-customer counts or notices, so there is no list to check. Watch for a notice from your bank, consider a credit freeze if you are worried about your SSN, and use a browser with tracker blocking when filling in sensitive forms."
  - q: "How can a company check if its forms leak data to trackers?"
    a: "Fill in a test form with dummy values and record the browser's network traffic before submitting. Then search the captured requests for the dummy values and for their SHA-256 hashes, and remove or restrict any third-party tag that receives them."
---

Start an online application at some US banks, type your Social Security number, close the tab without submitting, and a hash of that number may already be on its way to Reddit or X. Security researchers found exactly that on the account-opening forms of eight US banks and credit unions, and after being told, only one removed the code.

In short: banks sharing SSNs with advertisers is the finding of researchers Sam Jadali and Subham Chatterjee of the startup Melurna, first reported on 3 December 2026 in Melurna's own write-up and in a TechCrunch exclusive by Zack Whittaker. Third-party ad and analytics code on the banks' application pages sent SHA-256 hashes of what applicants typed, including Social Security numbers, to `alb.reddit.com` or `analytics.twitter.com` before the form was submitted. TechCrunch named Northwest Bank and CIT Bank. The other six have not been named.

* TOC
{:toc}

## What did the researchers find?

Over roughly two months, Melurna tested online account applications at US banks and credit unions by typing in data, never submitting, and recording what the browser sent out. At 8 institutions, hashed copies of the typed values left the browser and went to an advertising platform.

The split was uneven. One bank's form sent hashes of first name, last name, email address and Social Security number to X's analytics host. The other seven sent hashes to a Reddit host, and across those forms the hashed fields included:

- email addresses and phone numbers
- Social Security numbers
- driver's licence numbers
- passport numbers and military ID numbers
- on some forms, the account number and routing number of the existing account the applicant planned to use for the opening deposit

The story drew wide attention fast. Melurna's post reached 685 points and 276 comments on Hacker News within a day, and the TechCrunch article was listed as the site's most popular story when we read it on 5 December.

| Item | Detail |
|---|---|
| First published | 3 December 2026, Melurna research post and TechCrunch exclusive |
| Researchers | Sam Jadali and Subham Chatterjee, Melurna |
| Institutions found | 8 US banks or credit unions |
| Recipients | `analytics.twitter.com` (1 bank), `alb.reddit.com` (7 institutions); Acoustic named for CIT Bank |
| Data sent | SHA-256 hashes of names, email, phone, SSN, licence, passport, military ID, funding account and routing numbers |
| When it left the browser | While the form was being filled in, before Submit |
| Fixed | 1 of 8, according to the researchers |

## Which banks are sharing Social Security numbers?

Only two are public. TechCrunch named them; Melurna's post does not name any institution.

### Northwest Bank

Northwest Bank is a publicly listed lender based in Pennsylvania with more than 150 branches. Jadali told TechCrunch it was sending email addresses, phone numbers, Social Security numbers and driver's licence numbers to Reddit, along with the account and routing numbers used to fund new accounts.

A Northwest spokesperson said sharing this data "is not standard bank practice" and that the bank paused the marketing campaign once it was told. The bank said the campaign ran for eight weeks and focused on new customer acquisition. It would not say how many applicants were affected, or whether it is able to find out.

### CIT Bank

CIT Bank is owned by First Citizens, which TechCrunch describes as having more than $100 billion in total assets. The researchers say they told CIT in late October that its application was sending applicant data to X and to a web analytics company called Acoustic, and that the bank never replied.

TechCrunch checked this itself. It started a draft application on CIT's site with a dummy Social Security number, captured the network traffic, hashed the dummy number with the CyberChef tool, and found the same hash in the request sent to X. First Citizens, its CISO, Acoustic and X did not answer TechCrunch's questions.

<figure>
  <img src="/assets/images/experimental/banks-sharing-ssns-reddit-x-key-numbers.svg" alt="Four figures: 8 institutions found, 1 removed the code, an 8-week campaign, one billion possible SSNs" width="1200" height="675" loading="lazy">
  <figcaption>Eight institutions were caught and one fixed it; the small SSN space is why hashing does not help. Data: Melurna, TechCrunch, FTC.</figcaption>
</figure>

## How does a form leak data before you hit Submit?

A web form is not a sealed envelope. Any script loaded on the page can read the value of a field the moment it changes, and marketing tags are scripts that the bank chose to load.

### What is a tracking pixel?

A tracking pixel is a small piece of advertiser code on a website that reports visitor actions, such as a page view or a completed sign-up, back to an ad platform. Ad teams use it to measure whether a campaign on Reddit or X produced new customers.

### What is advanced matching?

Advanced matching is a feature of ad pixels that sends identifiers such as an email or phone number with each event so the platform can tie the event to a known user. Meta's developer documentation shows its pixel hashing an email with SHA-256 automatically before sending it, and integration guides for the Reddit Pixel describe the same option for email and phone. Neither Melurna nor TechCrunch says which exact feature or configuration produced the bank leaks, so treat this as the category of mechanism, not a confirmed cause.

<figure>
  <img src="/assets/images/experimental/banks-sharing-ssns-reddit-x-how-the-leak-works.svg" alt="Five-step flow showing typed bank form data hashed in the browser and sent to Reddit or X" width="1200" height="675" loading="lazy">
  <figcaption>The data never needs to be submitted: page scripts read, hash and send it while the applicant is still typing. Data: Melurna, TechCrunch.</figcaption>
</figure>

The key detail is timing. Melurna stresses that none of its applications were submitted, which means an applicant who abandons the form halfway still has their identifiers sent out. Nothing on the page tells them that has happened.

## Why hashing does not protect a Social Security number

A hash is the output of a one-way function: the same input always gives the same 64-character SHA-256 string, but you cannot run the function backwards. That sounds private. It is not, for two reasons.

### Matching, not reversing

Reddit told TechCrunch it stores the data it receives in hashed form so it is not readable. Melurna's answer is that the platform does not need to read it. If your Reddit or X account uses the same email you typed into the bank form, the platform can hash the email it already holds, get the identical string, and link the bank visit to your account. Matching hashes is the whole purpose of advanced matching.

### Small input spaces

Numbers are worse than emails. A Social Security number has nine digits, so there are only about one billion possible values. In 2012, then FTC Chief Technologist Ed Felten wrote that a laptop could hash every possible SSN in less time than it takes to get a coffee, and keep a lookup table that reverses any SSN hash almost instantly. In a July 2024 post, FTC Office of Technology staff updated that to seconds and said plainly that hashes "aren't 'anonymous'". The same logic applies to phone numbers, routing numbers and most ID numbers.

## How this compares with earlier tracking pixel cases

This is not a new failure mode. It is the banking version of a problem regulators have been chasing in healthcare for years.

<figure>
  <img src="/assets/images/experimental/banks-sharing-ssns-reddit-x-tracking-pixel-timeline.svg" alt="Timeline of warnings about hashed data and tracking pixels from 2012 to December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Regulators warned about hashed identifiers and tracking pixels repeatedly before the bank findings. Data: FTC, HHS, TechCrunch, Melurna.</figcaption>
</figure>

| Case | Year | Who received data | What was sent | Scale |
|---|---|---|---|---|
| FTC v. BetterHelp | 2023 order | Facebook | Health data including hashed emails | FTC alleged BetterHelp knew Facebook would undo the hashing |
| FTC and HHS letter | July 2023 | Meta Pixel, Google Analytics named as examples | Health information via trackers | About 130 hospital systems and telehealth providers warned |
| Kaiser Permanente | April 2024 | Google, Microsoft, X | Names, IP addresses, sign-in status, site navigation and health encyclopedia searches | 13.4 million people |
| US bank forms | December 2026 | Reddit, X, Acoustic | Hashed SSN, email, phone, ID numbers, funding account numbers | 8 institutions; applicant count unknown |

Two differences stand out. The bank case involves government identifiers and account numbers rather than browsing behaviour, and it happens before submission, so even people who never became customers are exposed. We have covered the vendor-side version of this risk before, in the [KARTE breach that leaked integration keys for 754 companies](/experimental/karte-breach-plaid-integration-keys-754-companies/) and the [Bazaarvoice breach that exposed dm customer data](/experimental/bazaarvoice-data-breach-dm-noel-leeming/).

## Who is affected and how to check exposure

Anyone who started an online account application at an affected institution while the tags were live may be affected, whether or not they finished it. Northwest Bank says its campaign lasted eight weeks. No bank has published a count, a date range or a notice.

For individuals there is no reliable self-check today, because the other six institutions are unnamed. What you can do:

1. Watch for a notice from your bank if you applied online at Northwest Bank or CIT Bank recently.
2. If your SSN worries you, a credit freeze at the three bureaus limits what anyone can do with it, whoever holds it.
3. Fill sensitive forms in a browser that blocks third-party trackers. This reduces, but does not guarantee against, this kind of leak.

## How to detect form data leaking to trackers

This section is for the people who run financial, healthcare or any other sensitive web forms. None of the sources publish indicators of compromise or MITRE ATT&CK mappings, because this was a misconfiguration, not an intrusion. The detection is a data-flow test.

### Run a dummy-value test

1. Open each sensitive form in a clean browser profile with developer tools recording network traffic, or through an intercepting proxy.
2. Type distinctive dummy values: a test email, a fake SSN, a fake licence number. Do not submit.
3. Export the traffic as a HAR file and search it for the raw values, their lowercase forms and their SHA-256 hashes. TechCrunch used CyberChef for the hashing step; any SHA-256 tool works.
4. Any match in a request to a third-party host is a leak. Note the host, the tag that made the request and the field it read.

### What to look for in logs and tooling

- Requests from form pages to ad and analytics hosts, such as `alb.reddit.com` and `analytics.twitter.com`, the two named by Melurna.
- Tag manager containers that fire on application pages, and any tag with an advanced matching or automatic matching setting enabled.
- Content Security Policy violation reports, if you set a strict `connect-src` on form pages, will show new third-party destinations as they appear.
- Ad platform event dashboards that show "matched" conversion events from pages that should have no ad tags at all.

## How to fix it: a prioritised list

1. **Remove third-party tags from pages that collect regulated data.** Account applications, login, password reset and payment pages do not need ad pixels. Measure conversions on a confirmation page that holds no personal data.
2. **Turn off automatic or advanced matching** on any pixel that still runs on your site, and review manual matching code for which fields it passes.
3. **Lock down form pages with Content Security Policy.** A tight `connect-src` and `script-src` allowlist stops a newly added tag from sending data anywhere unexpected.
4. **Put tag managers under change control.** The Northwest case was a marketing campaign. Marketing teams should not be able to add a script to an application page without a security and privacy review.
5. **Add the dummy-value test to release checks**, so a new tag or vendor update that starts reading fields is caught before customers use it.
6. **Do not treat hashing as anonymisation** in privacy notices or vendor contracts. The FTC has said it will act when privacy claims are deceptive.

The same hygiene applies to secrets as well as personal data: our pieces on [Cleverbridge storing card CVV codes](/experimental/cleverbridge-data-breach-cvv-codes/) and the [Osaic breach of 3.3 million SSNs](/experimental/osaic-data-breach-3-3-million-ssns/) show how often sensitive fields end up somewhere they were never meant to be.

## What it is not

It is not a hack. No attacker broke into these banks; the banks' own pages sent the data to companies they chose to work with. That makes it harder to spot, since no security alert fires.

It is also not proof of harm. Melurna says it cannot tell whether X or Reddit actually linked any visit to an account, and Reddit says its rules prohibit advertisers from sending sensitive information. The risk is that the data left the bank's control, in a form that is easy to match and, for SSNs, easy to reverse.

## Open questions

- **Which other six institutions?** Melurna and TechCrunch have not named them, and only one of the eight has removed the code.
- **How many applicants?** Northwest would not say, and no bank has given a number or a date range.
- **Which tag setting caused it?** The sources show what left the browser, not which configuration made the pixels read the fields.
- **What did the platforms keep?** Reddit says it stores hashed data. X and Acoustic did not respond. Whether any data has been deleted is unknown.
- **Will regulators act?** TechCrunch cites the FTC's earlier warnings. The sources do not report any regulator inquiry into these banks.

## The bottom line

Eight US banks and credit unions let ad tags send hashed Social Security numbers and other identifiers to Reddit or X before applicants pressed Submit, and only one has fixed it. A hashed SSN is not protected data: there are only a billion of them. Any organisation with a sensitive web form should run a dummy-value network test on it this week.

## Sources

- [Melurna: PSA: Online Forms Can Collect Your Data Even If You Never Hit Submit (3 December 2026)](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/)
- [TechCrunch: US banks are sharing Social Security numbers with advertising giants Reddit and X (3 December 2026)](https://techcrunch.com/2026/12/03/us-banks-are-sharing-social-security-numbers-with-advertising-giants-reddit-and-x/)
- [Hacker News discussion of the Melurna research](https://news.ycombinator.com/item?id=50759957)
- [FTC Office of Technology: No, hashing still doesn't make your data anonymous (July 2024)](https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2024/07/no-hashing-still-doesnt-make-your-data-anonymous)
- [FTC: Does Hashing Make Data Anonymous? (April 2012)](https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2012/04/does-hashing-make-data-anonymous)
- [FTC: FTC and HHS warn hospital systems and telehealth providers about online tracking (July 2023)](https://www.ftc.gov/news-events/news/press-releases/2023/07/ftc-hhs-warn-hospital-systems-telehealth-providers-about-privacy-security-risks-online-tracking)
- [TechCrunch: Kaiser Permanente health plan data breach (April 2024)](https://techcrunch.com/2024/04/25/kaiser-permanente-health-plan-millions-data-breach/)
- [Meta for Developers: Advanced Matching](https://developers.facebook.com/docs/meta-pixel/advanced/advanced-matching)
- [Tealium: Reddit Pixel tag documentation](https://docs.tealium.com/client-side-tags/reddit-pixel-tag/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
