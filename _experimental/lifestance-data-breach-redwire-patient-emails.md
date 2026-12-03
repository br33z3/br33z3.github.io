---
title: "LifeStance Data Breach: Hackers Emailed Patients First"
short_title: "LifeStance Breach"
description: "LifeStance data breach: the Redwire group emailed therapy patients directly and claims 2.1M people. HIBP counts 1.7M emails. What was taken and what to do."
date: 2026-12-03
order: 249
image: /assets/images/experimental/lifestance-data-breach-redwire-patient-emails.png
image_alt: "LifeStance data breach summary card showing the Redwire claim and direct emails to therapy patients"
tags: [LifeStance data breach, Redwire, healthcare breach, data extortion, third-party risk, phishing, Have I Been Pwned]
tldr:
  - "LifeStance Health, a US outpatient mental health provider, confirmed on 2 December 2026 that a third party accessed patient data through one of its marketing vendors."
  - "A new group called Redwire claims data on about 2.1 million people. Before most patients heard from LifeStance, Redwire emailed them from hacked accounts with a link to its leak site."
  - "Have I Been Pwned loaded 1.7 million unique email addresses on 2 December. LifeStance says names, phone numbers and email addresses were affected, but not health records, Social Security numbers, insurance policy numbers or financial data."
  - "The main risk now is targeted phishing that names a patient's therapist, insurer or appointment. Do not click links in any message about the breach."
faq:
  - q: "What happened in the LifeStance data breach?"
    a: "An unauthorised third party accessed LifeStance patient data through one of the company's third-party marketing vendors. A group called Redwire claimed the theft, published the data on a leak site and emailed patients directly in the night of 1 to 2 December 2026. LifeStance confirmed the incident on 2 December."
  - q: "How many people are affected by the LifeStance breach?"
    a: "Redwire claims about 2.1 million people. Have I Been Pwned counted 1.7 million unique email addresses in the leaked data, covering patients and staff. LifeStance had not published a figure as of 3 December 2026."
  - q: "Were my therapy notes or medical records stolen from LifeStance?"
    a: "LifeStance says it has no indication that electronic health records were accessed, and that the vendor involved has no access to them. The leaked data reportedly does include, for some records, the name of the patient's mental health provider and appointment dates."
  - q: "Who is Redwire?"
    a: "Redwire is a newly seen data extortion group. Researcher Aras Nazarovas, as quoted by IBTimes Singapore, called it a newly emerged group not yet indexed by ransomware trackers. Its leak site lists organisations that did not pay."
  - q: "Is the email from Redwire about my LifeStance data real?"
    a: "Patients report receiving emails sent from hacked accounts that claim to hold their data and link to a leak site. LifeStance tells patients not to click any links or download anything from such messages."
  - q: "How do I check if I was in the LifeStance breach?"
    a: "Have I Been Pwned lists the breach but marks it sensitive, so it does not show in a public search. Subscribe your address to its notification service to check it. LifeStance says it will post updates on its patient update page."
  - q: "Which LifeStance vendor was breached?"
    a: "LifeStance has not named it. Its patient notice describes one of its third-party marketing vendors that does not have access to electronic health records."
  - q: "What should LifeStance patients do now?"
    a: "Ignore links in unsolicited emails or texts about the breach, verify any call through LifeStance's official phone number, be wary of messages that mention your provider or insurer, change any reused passwords and turn on two-factor authentication."
---

Many LifeStance patients did not hear about the breach from their therapy provider. They heard from the attackers, who emailed them overnight from hacked accounts, said the company had refused to pay, and linked to the stolen data.

In short: the LifeStance data breach is a third-party incident in which a new extortion group called Redwire obtained patient data from a LifeStance marketing vendor and claims it covers about 2.1 million people. LifeStance Health, a US outpatient mental health provider, confirmed on 2 December 2026 that a third party accessed names, phone numbers and email addresses, and says health records were not touched. The story first surfaced on 2 December 2026 through patient emails and TechCrunch's report; Redwire's leak site entry is dated 1 December, according to CyPro.

This article covers what was taken, who Redwire is, why the direct-to-patient email tactic matters, how this compares with other vendor breaches this autumn, and what patients and security teams should do now.

* TOC
{:toc}

## What happened in the LifeStance data breach?

LifeStance says a third party gained unauthorised access to certain LifeStance data, and that the access appears to have come through one of its third-party marketing vendors. The company published that message to patients on 2 December 2026 on a dedicated patient update page.

The vendor is not named. LifeStance stresses that this vendor does not have access to electronic health records, and that its own review of internal systems found no signs of unauthorised access to, or data extraction from, LifeStance systems.

In practice, patients learned about it the other way round. TechCrunch reported on 2 December that patients were alerted overnight by an email from the hackers, sent from what appeared to be compromised email accounts, not from LifeStance. Several patients posted the emails on Reddit, according to Beinsure and IBTimes Singapore.

<figure>
  <img src="/assets/images/experimental/lifestance-data-breach-redwire-patient-emails-timeline.svg" alt="Timeline of the LifeStance breach from the 1 December leak post to the HIBP listing on 2 December." width="1200" height="675" loading="lazy">
  <figcaption>The attackers reached patients before the company's notice went out. Data: CyPro, TechCrunch, LifeStance, Have I Been Pwned.</figcaption>
</figure>

### Who is LifeStance Health?

LifeStance is a national outpatient mental health provider founded in 2017. Its website lists about 8,500 clinicians, more than 550 centres and operations in 35 US states. TechCrunch notes that its online platform is used by more than 8,000 providers.

That scale is why the numbers are large. A single marketing system at a provider of this size can hold contact details for millions of current and past patients.

## What data was stolen from LifeStance?

LifeStance and the attackers describe the data differently, and the difference matters.

LifeStance says the impacted data includes patient names, phone numbers, email addresses and "other limited data elements that are still being assessed." It says Social Security numbers, insurance policy numbers, financial information and electronic health records were not accessed.

TechCrunch saw a copy of the leaked data and verified part of it against public records. It reported names, email addresses, phone numbers and referral sources, plus, in some records, the name of the patient's mental health provider. The attackers' email also claimed insurance carriers and appointment dates.

### Reviews, surveys and support tickets

The leak is more than a contact list. TechCrunch and Have I Been Pwned (HIBP) both report patient reviews and customer support tickets, some containing sensitive personal details. HIBP, the free breach notification service run by Troy Hunt, lists these data classes: appointments, customer feedback, email addresses, health insurance information, names, personal health data, phone numbers, support tickets and survey results.

IBTimes Singapore published larger counts, attributed to other reporting rather than its own analysis of the data.

<figure>
  <img src="/assets/images/experimental/lifestance-data-breach-redwire-patient-emails-records.svg" alt="Bar chart of reported survey responses, reviews, location records and support tickets in the leak." width="1200" height="675" loading="lazy">
  <figcaption>Free-text feedback is where the most sensitive detail is likely to sit. As reported by IBTimes Singapore; not confirmed by LifeStance.</figcaption>
</figure>

### Insurance carrier vs insurance policy number

These two claims can both be true. An insurance carrier is the company that covers a patient, such as a named health insurer. A policy number is the individual identifier on the card. LifeStance denies the second was taken; it has not addressed the first. For a phisher, knowing your insurer is already enough to write a convincing billing email.

## How many people are affected?

There is no confirmed figure. Redwire claims about 2.1 million people. HIBP loaded the data on 2 December and counted 1.7 million unique email addresses, belonging to patients and staff. GBlock gives the exact HIBP count as 1,683,676, roughly 20 percent below the attackers' figure.

<figure>
  <img src="/assets/images/experimental/lifestance-data-breach-redwire-patient-emails-numbers.svg" alt="Four headline figures in the LifeStance data breach: claimed people, HIBP emails, clinicians and health records." width="1200" height="675" loading="lazy">
  <figcaption>The attackers' 2.1 million and HIBP's 1.7 million measure different things: people claimed versus unique addresses found. Data: TechCrunch, HIBP, LifeStance.</figcaption>
</figure>

The gap is not unusual. Some patients have no email address on file, some share one, and extortion groups tend to round up. CyPro notes that TechCrunch's partial verification confirms the data is real, not that the 2.1 million figure is accurate.

## Who is Redwire?

Redwire is a data extortion group with almost no public history. Researcher Aras Nazarovas, quoted by IBTimes Singapore, described it as a newly emerged group that ransomware trackers and dark web search engines had not yet indexed. CyPro dates its LifeStance leak site entry to 1 December 2026.

Sources label it differently: HIBP calls it a ransomware group, GBlock an extortion group, TechCrunch an extortion gang. No source reports file encryption at LifeStance, so "data extortion group" is the safest description: it steals data and threatens to publish it instead of locking systems.

Its leak site says organisations that do not settle are published there. The attackers told patients they had tried to negotiate a payment and that LifeStance did not pay. No ransom amount has been reported, and none of the sources reviewed names any other Redwire victim.

## How did the attackers get in?

Nobody has said. LifeStance points to a third-party marketing vendor, TechCrunch writes that it is unclear how the hackers obtained the data, and CyPro found no CVE, affected software version or published indicators of compromise linked to the incident.

What can be said is where the data lived. Marketing and patient experience platforms hold exactly what this leak contains: contact details, referral source, which clinician a patient sees, appointment reminders, satisfaction surveys and support conversations. They usually sit outside the electronic health record and outside the security controls built around it.

If the vendor route is confirmed, the technique is what MITRE ATT&CK calls T1199, Trusted Relationship: an attacker reaches an organisation's data through a third party that it has granted access to. That is a classification of the reported path, not a published finding by any investigator.

<figure>
  <img src="/assets/images/experimental/lifestance-data-breach-redwire-patient-emails-extortion-flow.svg" alt="Six-step flow of the Redwire extortion from vendor access to emails sent directly to patients." width="1200" height="675" loading="lazy">
  <figcaption>Every step after the theft was designed to put pressure on LifeStance through its own patients. Entry method unconfirmed. Data: LifeStance, TechCrunch, HIBP.</figcaption>
</figure>

## Why emailing patients directly matters

Contacting victims directly is the pressure step. Once a company refuses to pay, the group goes over its head to the people in the data, who then flood support lines, social media and journalists. Here it worked quickly: Reddit posts, press coverage and an HIBP listing all followed within a day.

For patients of a mental health provider, the harm is personal. A message that names your therapist and your last appointment is distressing on its own, and it is also an ideal phishing lure. LifeStance warns that patients have been sent purported links to download their data and says they should not click them.

The emails came from hacked accounts, which also means ordinary sender reputation checks may not flag them. A compromised but legitimate mailbox passes many filters that a newly registered domain would not.

## How does it compare with other vendor breaches?

LifeStance is the latest of several autumn 2026 incidents in which the data was taken from a supplier, not the brand. The table compares it with cases covered here.

| Incident | Vendor named? | Data type | Claimed by | Contact with victims |
|---|---|---|---|---|
| LifeStance (Dec 2026) | No, "marketing vendor" | Patient contacts, provider names, reviews, tickets | Redwire | Attackers emailed patients |
| [Bazaarvoice](/experimental/bazaarvoice-data-breach-dm-noel-leeming/) | Yes | Shopper names, emails, order values | Nobody | Retailers notified customers |
| [Flight Centre](/experimental/flight-centre-data-breach-booking-system/) | No | Names, travel details, some passports | Not stated | Company notification |
| [KARTE / PLAID](/experimental/karte-breach-plaid-integration-keys-754-companies/) | Yes | Integration keys of 754 companies | Not stated | Client companies notified |
| [n0n victims](/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach/) | Partly | Data from shared vendors | n0n | Leak site and countdown |

The pattern is consistent: the brand says its core systems were not breached, which may be true, while its customers' data still leaks from a supplier it chose. LifeStance stands out for the sensitivity of the relationship being exposed and for the attackers going straight to patients.

## What should LifeStance patients do?

1. **Do not click links** in any email or text about the breach, including ones that claim to show your data. LifeStance gives the same advice.
2. **Verify calls and messages independently.** LifeStance says it will never ask for sensitive information or login details through an unsolicited call, text or email. Call the number on its official website instead.
3. **Expect tailored phishing.** Be suspicious of billing, insurance or appointment messages that use your provider's name or your insurer.
4. **Check exposure with HIBP.** Because the breach is marked sensitive, subscribe your address to HIBP's notification service rather than searching publicly.
5. **Change reused passwords and turn on two-factor authentication**, as HIBP advises, especially on email accounts.
6. **Watch the LifeStance patient update page** for any change in what data was involved.

## What should security teams take from this?

### Detection: what to watch

No indicators of compromise have been published for this incident, so detection is about the pattern, not a hash list:

- **Vendor platform audit logs.** Review export, report and API activity in marketing, survey and CRM platforms for bulk downloads, new API tokens and logins from unusual locations.
- **Leak monitoring.** Watch extortion leak sites, HIBP domain search and dark web monitoring for your domain and your vendors' names.
- **Inbound mail to customers.** Track customer reports and support ticket spikes mentioning "your data" or unknown leak links; they can be the first signal of a vendor breach.
- **Lookalike campaigns.** Monitor for phishing that cites your brand alongside real customer details.

### Mitigation, in priority order

1. **Inventory which vendors hold patient or customer data**, including marketing, survey and review tools, and what fields each one receives.
2. **Minimise what you send them.** A reminder or survey tool rarely needs the clinician's name, the referral source or the insurer.
3. **Enforce strong authentication on vendor admin accounts** and require single sign-on with multi-factor authentication where the vendor supports it.
4. **Rotate API keys and integration tokens** shared with vendors on a schedule, and immediately when a vendor reports an incident. The [KARTE breach](/experimental/karte-breach-plaid-integration-keys-754-companies/) showed how long leaked integration keys stay useful.
5. **Prepare a direct-contact response plan.** Have a patient or customer notice and FAQ ready to publish within hours, because attackers may reach your customers first.
6. **Write breach notification and log retention duties into vendor contracts**, so you are not waiting weeks to learn what happened, as retailers did in the [Bazaarvoice case](/experimental/bazaarvoice-data-breach-dm-noel-leeming/).

## Open questions

Several basic facts are still missing as of 3 December 2026:

- **Which vendor?** LifeStance has not named it, so other healthcare clients of the same vendor cannot yet tell whether they are exposed.
- **How did Redwire get in?** No entry method, CVE or indicator has been published.
- **How many people?** 2.1 million claimed, 1.7 million unique emails counted, no official figure.
- **Is the data health information?** LifeStance says no health records were accessed, while HIBP lists personal health data as a data class. A provider name or appointment date tied to a named patient is sensitive whatever label it gets.
- **Regulatory filings.** CyPro found no regulatory notification for this event as of 2 December. Whether and when one appears is unknown.
- **Who else?** No other Redwire victims are named in the sources reviewed, so it is unclear whether this is a one-off or the start of a wider campaign.

## The bottom line

The LifeStance data breach exposed contact details, provider names, reviews and support tickets for up to 2.1 million therapy patients through a marketing vendor, not the health record system. The attackers made sure patients knew before the company could tell them. For patients the immediate risk is convincing phishing; for every healthcare organisation, the lesson is that marketing tools hold sensitive data too and need the same controls as clinical systems.

## Sources

- [TechCrunch: Hacking group claims data breach at therapy platform LifeStance by mass-emailing patients](https://techcrunch.com/2026/12/02/hacking-group-claims-data-breach-at-therapy-platform-lifestance-by-mass-emailing-patients/)
- [LifeStance: Information for LifeStance Patients](https://lifestance.com/patient-update/)
- [LifeStance homepage](https://lifestance.com/) and [About LifeStance](https://lifestance.com/about-us/)
- [Have I Been Pwned: LifeStance breach entry](https://haveibeenpwned.com/Breach/LifeStance)
- [CyPro: LifeStance data breach claims](https://cypro.co.uk/insights/cyber-bulletins/lifestance-data-breach-redwire-emails-patients/)
- [IBTimes Singapore: Hackers target 2.1 million LifeStance Health patients](https://ibtimes.sg/hackers-target-2-1-million-lifestance-health-patients-stolen-data-includes-reviews-appointments-96979)
- [Beinsure: LifeStance Health data breach](https://beinsure.com/news/lifestance-health-data-breach-2mn-affected/)
- [The Brief: Hackers claim breach of LifeStance Health](https://www.thebrief.news/en/standard/article/49620/hackers-claim-breach-of-lifestance-health-affecting-about-21-million-patients)
- [GBlock: LifeStance breach, hackers emailed therapy patients directly](https://www.gblock.app/articles/lifestance-redwire-breach-email-patients-2026)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
