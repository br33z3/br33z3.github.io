---
title: "DWP Cyber Attack: 8.4M Locked Out, Payments Still Flowing"
short_title: "DWP Cyber Attack"
description: "DWP cyber attack: Universal Credit, PIP and state pension portals went offline on 27 November 2026 while 2.5M daily payments kept running. What we know."
date: 2026-11-30
order: 123
image: /assets/images/experimental/dwp-cyber-attack-universal-credit-pip-offline.png
image_alt: "DWP cyber attack taking Universal Credit, PIP and state pension portals offline"
tags: [DWP cyber attack, Department for Work and Pensions, Universal Credit, UK government security, NCSC, incident response, public sector cybersecurity]
tldr:
  - "The UK Department for Work and Pensions took its Universal Credit, PIP and state pension portals offline on Friday 27 November 2026 after what it called an attempt to gain unauthorised access to its systems."
  - "The government confirmed on Saturday 28 November that it was a deliberate cyber attack. No attacker has been named and no ransomware has been mentioned in any official statement."
  - "Benefit and pension payments kept running. DWP makes about 2.5 million payments a day, and No 10 says there is no evidence of customer data loss so far."
  - "By Sunday internal systems were restored but external access stayed suspended with no timeline. DWP put 600 extra staff on its phone lines from Monday 30 November and says nobody will be sanctioned for missed online tasks."
faq:
  - q: "What happened in the DWP cyber attack?"
    a: "On Friday 27 November 2026 the Department for Work and Pensions took several online services offline as a precaution after detecting an attempt to gain unauthorised access to its systems. The government confirmed the next day that it was a deliberate cyber attack."
  - q: "Is Universal Credit still being paid after the DWP cyber attack?"
    a: "Yes. DWP and ministers say regular benefit and pension payments, including Universal Credit, PIP and state pension, continue to be paid as normal. Only the online portals were taken down."
  - q: "Why can I not log in to my Universal Credit journal?"
    a: "DWP switched off external access to its claimant portals, including the Universal Credit online journal, as a containment step. The Independent reports that 8.4 million Universal Credit claimants cannot reach their journals while the portals are down."
  - q: "Was my personal data stolen in the DWP cyber attack?"
    a: "Downing Street said there was no evidence of customer data loss, and the government says there is no evidence personal data was accessed. The investigation is still running, and the Information Commissioner's Office is in contact with DWP."
  - q: "Will I be sanctioned if I miss a DWP appointment or deadline during the outage?"
    a: "No. DWP has said claimants who cannot attend appointments or cannot update their circumstances online because of the outage will not face sanctions."
  - q: "Who was behind the DWP cyber attack?"
    a: "Nobody knows publicly. Work and Pensions Secretary Pat McFadden said he could not say more about the cause, and no official statement has named an attacker, a ransomware group or a supplier."
  - q: "When will DWP online services be back?"
    a: "DWP has given no date. On Sunday 29 November it said internal systems were restored but external access remained suspended while it works to bring services back as safely as possible."
  - q: "How do I avoid scams after the DWP cyber attack?"
    a: "DWP says it will never message you asking for bank details or asking you to click a link. Treat any text or email about the outage that asks for either as a scam, and contact DWP only through the numbers on GOV.UK."
---

The UK government department that pays benefits to millions of people switched off its own front door on Friday 27 November 2026, and three days later it was still shut. Universal Credit, PIP and state pension portals went dark, yet DWP's roughly 2.5 million daily payments kept going out.

In short: the DWP cyber attack was a deliberate attempt to gain unauthorised access to Department for Work and Pensions systems, which DWP answered by taking its public online services offline as a precaution. No attacker has been named, there is no evidence so far that personal data was taken, and there is no restoration date.

This article sets out what is confirmed, what each source says, how the response compares with the British Library, Capita and Legal Aid Agency incidents, and what both claimants and security teams should do now.

* TOC
{:toc}

## What is the DWP and why does this outage matter?

The Department for Work and Pensions (DWP) is the UK ministry that runs welfare and pensions: Universal Credit, Personal Independence Payment (PIP), the state pension and job search support. The National reports that it serves about 20 million claimants and customers.

Universal Credit is the main means-tested benefit for working-age people, and it is managed almost entirely online. Claimants use an online journal to report changes, book and confirm appointments and talk to their work coach. When that journal disappears, so does the main channel between claimant and department.

That is why this incident hit harder than an outage at most organisations. A shopper locked out of a retailer can wait. A claimant who must report a change in circumstances, or who is waiting on a first payment, often cannot.

### Why government services are a frequent target

The week before this incident was already busy. Reporting in the same days covered a breach of an unclassified CIA system and a cybersecurity incident at the US Treasury's FinCEN, which we covered in [our look at the CIA breach and the ARTEX question](/experimental/cia-breach-artex-ai-tool-us-intelligence/). Our breakdown of the [Air Force Cloud One breach](/experimental/air-force-cloud-one-breach-control-plane/) describes another government platform hit in the same period.

No source links the DWP incident to any of these. Downing Street said there was no evidence that a malicious actor was targeting other departments.

## What happened in the DWP cyber attack?

Here is the timeline as the sources report it. Dates are 2026.

<figure>
  <img src="/assets/images/experimental/dwp-cyber-attack-universal-credit-pip-offline-timeline.svg" alt="Timeline of the DWP cyber attack from detection on 26 November to extra phone staff on 30 November" width="1200" height="675" loading="lazy">
  <figcaption>DWP went from detection to a full public-portal shutdown within a day, and internal systems came back before external ones. Data: The Independent, BBC, Sky News.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| Thu 26 Nov, night | Incident detected | The Independent |
| Fri 27 Nov, morning | Online services taken offline as a precaution | Sky News, The Independent |
| Fri 27 Nov | Downing Street: no evidence of other departments being targeted; NCSC has "nothing to add" | The Independent |
| Sat 28 Nov | Government confirms a deliberate attack involving an attempt at unauthorised access | The Independent, Sky News |
| Sun 29 Nov | Internal systems restored, external access still suspended, no timeline | BBC |
| Mon 30 Nov | 600 extra staff on phone lines; no sanctions for missed online tasks | BBC |

### The sources do not fully agree on timing

The Independent says the incident was detected on Thursday night and services went down the next day. BBC and Sky News describe the attack and the shutdown as happening on Friday. The National's first report said the services were taken offline on Saturday, which conflicts with every other outlet. This article follows the majority: detection on Thursday night or Friday, shutdown on Friday morning.

### What DWP said, in its own words

DWP's first notice on its website said it had taken "some DWP online services offline as a precaution". A spokesperson described the cause as "an attempt to gain unauthorised access to our systems" and said the department had put well-rehearsed plans into action.

Work and Pensions Secretary Pat McFadden called it a serious cyber incident and defended taking systems down early to protect the public and their data. He also said he could not say more about what caused it.

## Which DWP services are offline and which still work?

The outage hit the public-facing portals, not the payment engine. That split is the most important fact for claimants.

| Service | Status (as of 30 Nov) | Source |
|---|---|---|
| Universal Credit online account and journal | Offline | The Independent, BBC |
| Universal Credit new applications | Reported offline | The Independent |
| PIP online portal | Offline | The Independent, Sky News |
| State pension portal | Offline | The Independent, Sky News |
| Tell Us Once (reporting a death) | Reportedly offline | The Independent |
| Benefit and pension payments | Running as normal | DWP via BBC and Sky News |
| DWP internal systems | Restored by Sunday | DWP via BBC |
| Telephone helplines | Open, with 600 extra staff from Monday | BBC |

<figure>
  <img src="/assets/images/experimental/dwp-cyber-attack-universal-credit-pip-offline-key-numbers.svg" alt="Key figures from the DWP outage: 8.4M claimants cut off, 2.5M daily payments, 600 extra staff" width="1200" height="675" loading="lazy">
  <figcaption>Millions lost online access, but the payment run, the part that matters most to claimants, never stopped. Data: The Independent, BBC.</figcaption>
</figure>

### What this means for claimants right now

- Payments: keep arriving as normal, according to DWP, ministers and Education Secretary Lucy Powell.
- Appointments and online tasks: DWP says nobody will be sanctioned for missing an appointment or failing to update circumstances online because of the outage.
- Phone lines: DWP asks people to call only if urgent, such as a missing payment or financial hardship, and warns of longer waits.

## Who was behind the attack?

Nobody has said. No official statement names a threat actor, a ransomware group, a malware family or a supplier. None of the sources reviewed mentions ransom demands, leak site claims or encrypted systems.

This matters because it is tempting to fill the gap. Do not assume ransomware just because the response looks like one. Taking public portals offline is also what an organisation does when it sees suspicious logins and wants to stop an attacker reaching data while it investigates.

### What we know about the investigation

- DWP is working with the National Cyber Security Centre (NCSC) and the Government Cyber Co-ordination Centre (GCCC). The NCSC is the UK's technical authority for cyber incidents; the GCCC coordinates incident response across government departments.
- The Information Commissioner's Office (ICO), the UK data protection regulator, is in contact with DWP.
- The NCSC has not issued its own statement. The Independent reported that it had nothing to add to DWP's.

## How did DWP contain it?

From the public statements, DWP followed a containment-first pattern: cut off the external attack surface, keep the critical back end running, then restore from the inside out.

<figure>
  <img src="/assets/images/experimental/dwp-cyber-attack-universal-credit-pip-offline-containment.svg" alt="Five containment steps DWP took, from detecting access to reopening external portals" width="1200" height="675" loading="lazy">
  <figcaption>DWP restored internal systems before reopening anything to the public, a sequence that buys investigators time. Data: DWP statements via BBC and Sky News.</figcaption>
</figure>

### Why switch off the portals rather than block the attacker?

When defenders see unauthorised access but do not yet know its scope, they cannot be sure which accounts, sessions or systems are compromised. Pulling the external interfaces removes the attacker's most likely path back in and stops any data leaving through those portals.

The cost is borne by legitimate users. Our article on the [EasyEquities cyberattack](/experimental/easyequities-cyberattack-purple-group-recovery/) shows the same trade-off at a smaller scale: a tiny share of accounts was targeted, yet everyone was locked out while the platform was secured.

### The decision drew cross-party support

Debbie Abrahams, who chairs the Work and Pensions Committee, called the shutdown the right thing to do. Commons Science and Technology Committee chair Dame Chi Onwurah called the incident a wake-up call. Lucy Powell said the government is putting more resources into cyber security because such attacks could happen more frequently.

## How does it compare with earlier UK public sector incidents?

The DWP response so far looks very different from three well-documented UK incidents. The comparison also shows why "no evidence of data loss" on day three is not the same as "no data loss".

| Incident | Start | What went offline | Data impact | Attacker |
|---|---|---|---|---|
| DWP (2026) | 26-27 Nov 2026 | UC, PIP and pension portals | No evidence of loss so far | Not named |
| British Library (2023) | Oct 2023 | Website, catalogue and many services; main catalogue back read-only on 15 Jan 2024 | About 600 GB leaked after the library refused to pay | Rhysida ransomware |
| Capita (2023) | 22 Mar 2023 | Internal Office 365 apps, weeks of disruption | Data of about 6.6 million people exfiltrated; ICO fines of £14 million in 2025 | Press reports say Russia-linked |
| Legal Aid Agency (2025) | Detected 23 Apr 2025 | Online digital services, taken offline 16 May 2025 | Applicant data back to 2007 accessed | Not named by government |

### Lessons from those cases

- **Scope grows over time.** The Legal Aid Agency first became aware of an attack on 23 April 2025, then found on 16 May that it was more extensive, and only then took systems offline. DWP moved within a day of detection.
- **Recovery takes longer than expected.** The British Library's main catalogue took about 11 weeks to return in read-only form, and some services were still being restored years later.
- **Suppliers are often the way in.** The British Library's own review pointed to compromised third-party credentials and no multi-factor authentication for contractors. Capita was itself the supplier to around 90 organisations that reported breaches.

## How should security teams detect this kind of intrusion?

DWP has published no indicators of compromise, ATT&CK techniques or technical detail. The guidance below is general, based on what DWP described: an attempt at unauthorised access against large citizen-facing services.

### Signals worth watching on citizen-facing portals

- **Identity provider logs:** spikes in failed logins, logins from new countries or hosting providers, and successful logins after many failures. These are classic signs of credential stuffing, the reuse of passwords leaked from other sites.
- **Privileged and staff access:** admin or caseworker sessions from unusual devices, outside normal hours, or through third-party remote access tools.
- **Data access volume:** a single account or service principal reading far more claimant records than normal, or bulk exports from case management systems.
- **Supplier connections:** new or unusual traffic from contractor networks, a pattern seen in the British Library and Capita incidents.
- **Web application logs:** unusual API call sequences against account recovery, password reset and identity verification endpoints.

### What claimants and staff should watch for

Breaches of public services are quickly followed by phishing that borrows the news. DWP says it will never message people asking for bank details or asking them to click a link. Expect texts promising "compensation" or "account verification" for the outage, and report them.

## What should organisations do now?

If you run large public-facing services, use this incident as a prompt to test your own plan. In order of priority:

1. **Pre-agree what you will switch off.** Decide in advance which external portals can be pulled without stopping core processing, as DWP did with payments. Test it.
2. **Separate payment and processing back ends from customer portals.** The split is what let DWP keep 2.5 million daily payments flowing.
3. **Enforce multi-factor authentication for every supplier and admin account.** The British Library review found contractors without it.
4. **Monitor bulk data access, not just logins.** Detection of exfiltration is what turns "no evidence of loss" into a confident statement.
5. **Prepare a phone and offline fallback.** DWP needed 600 extra staff within three days. Know where yours would come from.
6. **Pre-write scam warnings.** Publish them the day you go offline, before criminals send their own messages.
7. **Plan regulator and public communication.** Line up the ICO notification and a regular public update cadence before you need it.

## What is still unknown?

The sources leave major gaps, and some of them disagree.

- **Cause and entry point:** no official statement says how the attacker tried to get in, whether through stolen credentials, a software flaw or a supplier.
- **Whether the attempt succeeded:** DWP describes an attempt at unauthorised access. It has not said what, if anything, the attacker reached.
- **Detection date:** The Independent says Thursday night; other outlets say Friday. One news aggregator reported that the attack took place earlier in the week, which none of the primary reports reviewed here confirms.
- **Data:** "no evidence" of data loss is a statement about what investigators have found so far, not a final finding.
- **Restoration:** there is no timeline for reopening the portals.
- **Scale:** The Independent's 8.4 million figure refers to Universal Credit claimants who cannot reach their journals; The National cites about 20 million claimants and customers in total.

## The bottom line

The DWP cyber attack is, so far, a story about containment rather than compromise. DWP cut off its public portals within a day, kept payments running and restored internal systems first, at the cost of locking millions of claimants out of their accounts. Until DWP says how the attacker got in and what they reached, treat "no evidence of data loss" as a progress report, not a verdict.

## Sources

- [The Independent via Yahoo News UK: DWP confirms cyber attack forced pension and benefits systems offline](https://uk.news.yahoo.com/dwp-takes-systems-offline-cyber-083644328.html)
- [The Independent via Yahoo News: What DWP cyber incident means for Universal Credit, PIP and state pension](https://www.yahoo.com/news/world/articles/dwp-cyber-incident-means-universal-113312428.html)
- [BBC via Yahoo News: DWP deploys extra staff with services still offline after cyber attack](https://www.yahoo.com/news/world/articles/dwp-deploys-extra-staff-services-192041637.html)
- [Sky News via Manx Radio: DWP still working to bring services back online after cyber attack](https://www.manxradio.com/news/uk-news/dwp-still-working-to-bring-services-back-online-after-cyber-attack-locked-out-millions/)
- [The National: Cyber attack forces UK pensions department to take services offline](https://thenationalnews.com/news/uk/2026/11/28/uk-pensions-department-targeted-in-cyber-attack)
- [Wikipedia: British Library cyberattack](https://en.wikipedia.org/wiki/British_Library_cyberattack)
- [Wikipedia: 2023 Capita data breach](https://en.wikipedia.org/wiki/2023_Capita_data_breach)
- [GOV.UK: Legal Aid Agency data breach](https://www.gov.uk/government/news/legal-aid-agency-data-breach)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
