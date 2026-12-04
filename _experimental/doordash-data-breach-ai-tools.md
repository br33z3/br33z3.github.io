---
title: "DoorDash Data Breach: AI Tools, 34 Days, No User Count"
short_title: "DoorDash Data Breach"
description: "The DoorDash data breach was carried out with automated AI tools, DoorDash says. What was taken, who is affected, and what users and defenders should do now."
date: 2026-12-04
order: 272
image: /assets/images/experimental/doordash-data-breach-ai-tools.png
image_alt: "DoorDash data breach summary card showing an AI-tool attack that exposed user contact details"
tags: [DoorDash data breach, AI-powered cyberattack, data breach, phishing, agentic offensive frameworks, incident response]
tldr:
  - "DoorDash disclosed on 3 December 2026 that unauthorized actors used automated AI tools to exploit a vulnerability and reach user data. It found the activity in November, cut off access and patched the affected systems."
  - "Most of the exposed data is contact information: names, email addresses, phone numbers and delivery or drop-off addresses. For a small group of Dashers, delivery counts, first delivery dates and some referral bonus amounts may also have been accessed."
  - "DoorDash says no passwords, payment card data or full bank account details were accessed, and that users do not need to change their passwords. It has not said how many people were affected or which system was breached."
  - "This is DoorDash's fourth publicly reported security incident since 2019 and its second in about 13 months. The main risk to users now is targeted phishing that uses their real name, phone number and address."
faq:
  - q: "Was DoorDash hacked in 2026?"
    a: "Yes. DoorDash disclosed on 3 December 2026 that unauthorized actors used automated AI tools to gain access to information about its users. It says it discovered the activity in November 2026, shut it down and patched the affected systems."
  - q: "What data was exposed in the DoorDash data breach?"
    a: "Mostly contact information: names, email addresses, phone numbers and delivery addresses or drop-off locations. For a relatively small subset of Dashers, the number of deliveries made or assigned, the date of their first delivery and certain referral bonus amounts may also have been accessed."
  - q: "Do I need to change my DoorDash password?"
    a: "DoorDash says no, because passwords were not accessed. It still recommends a strong password that you do not reuse on any other site, and it says it will never ask you for your password or sign-in code."
  - q: "Was my credit card exposed in the DoorDash breach?"
    a: "DoorDash says no payment card information and no full bank account information were accessed. For Dashers, it says no government ID numbers or driver's license information were accessed either."
  - q: "How many people were affected by the DoorDash data breach?"
    a: "DoorDash has not said. Coverage citing Bloomberg says affected users are in the US, Canada, Australia and New Zealand, and that DoorDash's Deliveroo and Wolt brands were not affected."
  - q: "How did AI tools hack DoorDash?"
    a: "DoorDash says attackers used automated AI tools to exploit a vulnerability that gave them access. It has not named the vulnerability, the system involved or the tools. BleepingComputer reports the attackers probed DoorDash systems for vulnerabilities between 22 October and 25 November 2026."
  - q: "How do I know if I was affected by the DoorDash breach?"
    a: "DoorDash says it has notified affected users directly and set up a dedicated call center. Its FAQ gives the engagement number B177701 to quote when calling. If you are unsure, contact DoorDash through the app rather than through a link in a message."
  - q: "Is this the same as the 2025 DoorDash breach?"
    a: "No. The October 2025 breach started with a social engineering attack on a DoorDash employee. The 2026 incident is described by DoorDash as an attack using automated AI tools against a vulnerability. Both exposed similar contact details."
---

DoorDash says the people who got into its systems this autumn did not phish an employee or buy a stolen password. They pointed automated AI tools at its infrastructure, found a vulnerability and used it to reach user data. It is one of the first times a large consumer platform has blamed a breach on AI tooling in its own words.

In short: the DoorDash data breach was disclosed on 3 December 2026, when DoorDash published a security incident FAQ and began notifying users. BleepingComputer first reported it that evening, followed by Digital Trends and Bloomberg. DoorDash says unauthorized actors used automated AI tools to gain access to mostly contact information, such as names, email addresses, phone numbers and delivery addresses, and that no passwords or payment card data were accessed. It has not said how many people are affected.

This article covers what DoorDash confirmed, what the reporting adds, how this breach compares with DoorDash's earlier incidents, and what users and security teams should do now.

* TOC
{:toc}

## What happened in the DoorDash data breach?

According to its FAQ, DoorDash discovered in November 2026 that unauthorized actors had used AI tools to access information about its users. The company says it shut down the access, launched an investigation and quickly patched the affected systems.

The FAQ answers the question "How did the incident happen?" in one line: its investigation indicates the actors used automated AI tools to gain access. BleepingComputer, citing DoorDash's notification, adds that the tools were used to exploit a vulnerability. DoorDash has not described that vulnerability.

<figure>
  <img src="/assets/images/experimental/doordash-data-breach-ai-tools-incident-flow.svg" alt="Six-stage flow of the 2026 DoorDash breach from automated probing to user notification." width="1200" height="675" loading="lazy">
  <figcaption>DoorDash has confirmed every stage of the incident except the one that matters most to defenders: which flaw was exploited. Data: DoorDash FAQ, BleepingComputer.</figcaption>
</figure>

### When did the attack happen?

BleepingComputer reports, as part of an update to its story, that the attackers probed DoorDash's systems for vulnerabilities between 22 October and 25 November 2026. That is a 34-day window. DoorDash's own FAQ gives no dates beyond saying the activity was discovered in November.

Sources describe the window differently. Crypto Briefing writes that the actors had access during those dates, while BleepingComputer describes the same period as probing and says DoorDash has not disclosed when the attackers first got in or how long they kept access. Until DoorDash clarifies, treat 34 days as the probing window, not a confirmed dwell time. Dwell time means how long an attacker stays inside a network before being removed.

### When did the story first become public?

DoorDash's FAQ and notification emails went out on Thursday 3 December 2026. BleepingComputer published at 8:08 PM that day and Digital Trends at 8:56 PM. Hacker News picked up the story the same day. A search for earlier reporting on a 2026 DoorDash breach found only coverage of the separate October 2025 incident, so 3 December is the first public date.

## What data was exposed?

DoorDash says the data varied by person, but the vast majority was contact information.

| Data type | Exposed? | Who |
|---|---|---|
| Names | Yes | Users |
| Email addresses | Yes | Users |
| Phone numbers | Yes | Users |
| Delivery addresses or drop-off locations | Yes | Users |
| Number of deliveries made or assigned | Possibly | A relatively small subset of Dashers |
| Date of first delivery | Possibly | A relatively small subset of Dashers |
| Certain referral bonus amounts | Possibly | A relatively small subset of Dashers |
| Passwords | No | All |
| Payment card information | No | All |
| Full bank account information | No | All |
| Government ID or driver's license numbers | No | Dashers |

The missing passwords and card data are good news, but the exposed fields are enough for convincing fraud. A name, phone number and home delivery address are what a scammer needs to make a fake DoorDash message look real.

### Were customers, Dashers and merchants all affected?

DoorDash's FAQ talks about "users" and gives extra detail only for Dashers, its delivery drivers. Crypto Briefing's headline says customer, Dasher and merchant data was taken, but Digital Trends and BleepingComputer do not mention merchants, and the DoorDash FAQ does not either. BleepingComputer says DoorDash has not said whether customers or merchants were affected. The safest reading is that Dashers are confirmed and other groups are not ruled out.

## How many people were affected?

DoorDash has not said. Digital Trends, citing Bloomberg, reports that affected users are in the US, Canada, Australia and New Zealand, and that DoorDash's international brands Deliveroo and Wolt were not affected. Crypto Briefing reports that Canadian media were told DoorDash could not say how many Canadian accounts were involved.

<figure>
  <img src="/assets/images/experimental/doordash-data-breach-ai-tools-key-numbers.svg" alt="Four headline figures from the 2026 DoorDash breach, including the 34-day probing window." width="1200" height="675" loading="lazy">
  <figcaption>The only firm figures describe time and geography; the number of affected users is still unknown. Data: DoorDash, BleepingComputer, Digital Trends.</figcaption>
</figure>

The market reaction was small. Crypto Briefing reports DoorDash shares fell 1.5% in after-hours trading after the announcement, to $174.53. None of the sources mentions a regulatory filing about the incident.

## What does 'automated AI tools' mean here?

DoorDash has not named the tools, and nobody has published technical evidence. What the phrase usually describes is software where an attacker sets a goal and AI agents then scan for weaknesses, try exploits and report back with little human input.

CISA calls this class of software agentic offensive frameworks (AOFs). In an alert dated 30 November 2026, it describes them as LLM-driven frameworks that automate stages of offensive cyber activity, names ARTEX, Cairn, PentAGI, HexStrike and Cyber Strike AI as examples, and says it has observed numerous incidents involving them in the US. CISA's key point is that AOFs do not change attacker techniques or the vulnerabilities targeted. They change speed and scale.

That fits DoorDash's account: a long stretch of automated probing, followed by the exploitation of one vulnerability. It does not prove any particular tool was used. DoorDash says it has no evidence of the identity or motive of the attackers. Our [breakdown of CISA's agentic offensive frameworks alert](/experimental/agentic-offensive-frameworks-cisa-alert/) covers the named tools in detail.

### Is DoorDash right to blame AI?

There is no way to check from outside. DoorDash has not said whether its conclusion came from request patterns, tooling artifacts or an outside firm. The claim is plausible given what CISA and others report, but it is DoorDash's own assessment, not independent fact. The company has hired an independent cybersecurity firm, so more detail may follow.

## How does this compare with DoorDash's earlier breaches?

This is the fourth publicly reported DoorDash security incident since 2019, and each one started differently.

<figure>
  <img src="/assets/images/experimental/doordash-data-breach-ai-tools-history.svg" alt="Timeline of DoorDash security incidents from the 2019 breach to the December 2026 disclosure." width="1200" height="675" loading="lazy">
  <figcaption>Four incidents, four different ways in, and contact data exposed every time. Data: Wikipedia, SecurityWeek, BleepingComputer, DoorDash.</figcaption>
</figure>

| Incident | Disclosed | Way in | Data exposed | Number affected |
|---|---|---|---|---|
| 2019 breach | 2019 | Not described in sources used here | Data of customers, delivery workers and merchants | 4.9 million |
| 2022 vendor incident | August 2022 | Third-party vendor access abused, linked to the 0ktapus phishing campaign | Names, emails, delivery addresses, phone numbers; some card type and last four digits | "A small percentage" |
| 2025 social engineering | November 2025 | An employee fell for a social engineering scam | Names, physical addresses, phone numbers, emails | Not disclosed |
| 2026 AI-tool attack | 3 December 2026 | Automated AI tools exploited a vulnerability | Mostly contact information, some Dasher activity data | Not disclosed |

Two patterns stand out. First, the same kind of data keeps leaking: name, address, phone and email. That is exactly the data DoorDash needs to run deliveries, so it sits in many systems. Second, the 2025 and 2026 incidents both left the count of affected users unstated. In the 2025 case, one user told BleepingComputer it took 19 days to be notified after DoorDash identified the incident on 25 October 2025.

### How does it compare with other 'AI-powered' attacks?

DoorDash joins a cluster of organisations that have attributed incidents to AI tooling in the past few weeks. Digital Trends notes the UK government described a cyberattack on its welfare department as AI-enabled, and that the European Commission said an attack on it was carried out with AI tools. We covered both in [the DWP cyber attack article](/experimental/dwp-cyber-attack-universal-credit-pip-offline/) and [the European Commission cyberattack article](/experimental/european-commission-cyberattack-ai-tool-artex/). The American Bar Association also took its website offline over what it called AI-powered activity, as covered in [our ABA outage article](/experimental/aba-website-down-ai-powered-cyberattack/).

The difference with DoorDash is scale of audience: this is a consumer app with customers in four countries, and the people now at risk of follow-up scams are ordinary users, not IT teams.

## Who is at risk now, and from what?

DoorDash says it has no evidence the information has been used to cause harm. The realistic risk is phishing. Its FAQ lists the warning signs: urgency, requests for sign-in codes or payment details, unfamiliar links and unexpected "verify your account" prompts. It adds that scammers may use your real name, phone number or address, and that AI can make scam messages more polished.

### What should DoorDash users do?

1. **Do not share sign-in codes.** DoorDash says it will never ask for your password or login code.
2. **Contact DoorDash only through the app.** Do not use links or phone numbers in unexpected messages about refunds, payouts or account checks.
3. **Expect texts that use your real details.** A message that knows your address is not proof it comes from DoorDash.
4. **Use a unique password.** No change is required for this incident, but a password reused elsewhere remains a risk.
5. **Dashers: be wary of payout and referral bonus messages.** Referral bonus amounts were among the data that may have been accessed for some Dashers, which makes bonus-themed lures more believable.

If you have questions, the FAQ gives a dedicated call center with the engagement number B177701.

## How can defenders detect this kind of attack?

DoorDash has published no indicators and no source has mapped the incident to MITRE ATT&CK techniques. What can be used is CISA's guidance for AOF-driven intrusions, which centres on tempo rather than new techniques. CISA recommends:

- **Centralised, protected logging.** Send security and operational logs to a separate SIEM that attackers cannot tamper with.
- **Alerts on high-volume bursts.** Watch web server, API gateway and WAF logs for sudden spikes in requests or errors from a small set of sources. A 34-day probing campaign should leave a trail of this kind.
- **Alerts on disabled security tools.** Endpoint or logging agents that stop reporting after a period of probing deserve immediate attention.
- **Outbound traffic review.** CISA notes AOFs may connect to external services while exploiting or exfiltrating data, so new outbound destinations from application tiers matter.

For timing-based signals that separate agents from human operators, see our guide on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

### Detecting the follow-on phishing

For companies whose staff or customers may be on the DoorDash list, the near-term threat is smishing (phishing by SMS) and email lures branded as DoorDash. Mail gateway rules for newly registered lookalike domains and user reporting channels will catch more here than network detection.

## What should organisations do to prevent this?

CISA's 30 November alert lists the actions it urges organisations to take. In order:

1. **Reduce internet exposure.** Remove internet-facing assets you do not need and add compensating controls where you cannot.
2. **Patch the highest-risk vulnerabilities first.** If a fix cannot be applied quickly, take the asset offline or shield it.
3. **Adopt phishing-resistant MFA** and eliminate legacy authentication.
4. **Apply least privilege** to public-facing appliances and service principals.
5. **Segment networks** so one compromise stays contained.
6. **Rehearse incident response plans** for public-facing exploitation, identity compromise, API authorization abuse and exposed secrets, with named owners allowed to run pre-approved containment steps.
7. **Practise forensic collection** so evidence can be preserved quickly.

One lesson specific to DoorDash: minimise where contact data lives. If the same names, phones and addresses are reachable from many services, any one vulnerable service exposes them. DoorDash says it is expanding its own use of AI to find and fix vulnerabilities, which is the defensive mirror of the attack it describes.

## What we still do not know

- **How many users were affected.** DoorDash has given no number for any country.
- **Which vulnerability and which system.** The FAQ says only that a vulnerability was patched.
- **How long the attackers had access.** Sources disagree on whether 22 October to 25 November was probing or access.
- **Whether merchants were affected.** Only one outlet says so.
- **What tools were used, and by whom.** DoorDash says it does not know the identity or motive of the actors.
- **How DoorDash concluded AI was involved.** No evidence has been published.

## The bottom line

The DoorDash data breach exposed mostly names, emails, phone numbers and addresses, not passwords or card data, and DoorDash says automated AI tools exploited a vulnerability to get them. The missing user count and unnamed flaw limit what defenders can learn from it. For users, the practical step is simple: treat any unexpected DoorDash message that knows your details as a likely scam, and act only inside the app.

## Sources

- [DoorDash Help Center: What to know about a recent DoorDash security incident (December 2026)](https://help.doordash.com/en-us/dashers/article/dx-november-2026-security-incident)
- [BleepingComputer: DoorDash discloses data breach caused by AI-powered cyberattack (3 December 2026)](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/)
- [Digital Trends: DoorDash is the latest victim of an AI-powered cyberattack (3 December 2026)](https://www.digitaltrends.com/phones/doordash-is-the-latest-victim-of-an-ai-powered-cyberattack/)
- [Crypto Briefing: DoorDash says hackers used AI tools to steal customer, Dasher and merchant data (3 December 2026)](https://cryptobriefing.com/doordash-ai-assisted-data-breach/)
- [CISA: Defending Against Malicious Use of Agentic Offensive Frameworks (30 November 2026)](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)
- [BleepingComputer: DoorDash hit by new data breach in October exposing user information (13 November 2025)](https://www.bleepingcomputer.com/news/security/doordash-hit-by-new-data-breach-in-october-exposing-user-information/)
- [SecurityWeek: DoorDash says personal information stolen in data breach (17 November 2025)](https://www.securityweek.com/doordash-says-personal-information-stolen-in-data-breach/)
- [SecurityWeek: DoorDash discloses data breach related to attack that hit Twilio (26 August 2022)](https://www.securityweek.com/doordash-data-compromised-following-twilio-hack/)
- [Wikipedia: DoorDash](https://en.wikipedia.org/wiki/DoorDash)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
