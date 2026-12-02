---
title: "Pacific Blue Cross Cyberattack: 1.7M Members on Hold"
short_title: "Pacific Blue Cross"
description: "Pacific Blue Cross cyberattack: BC's largest health benefits insurer took its website, contact centre and claims offline for 1.7 million members. What we know."
date: 2026-12-02
order: 237
image: /assets/images/experimental/pacific-blue-cross-cyberattack-claims-on-hold.png
image_alt: "Pacific Blue Cross cyberattack halting claims processing for 1.7 million British Columbia members"
tags: [Pacific Blue Cross cyberattack, healthcare cybersecurity, insurance, Canada, incident response, phishing]
tldr:
  - "Pacific Blue Cross, British Columbia's largest health benefits provider with about 1.7 million members, detected a cyber incident early on Wednesday 25 November 2026 and took its website and contact centre offline."
  - "Claims and plan administration are paused. Members are asked to keep their receipts and submit them once services return; coverage is unchanged and disability payments continue."
  - "As of 30 November there was no restoration date, no confirmed cause, no ransomware claim and no answer on whether personal or health data was accessed."
  - "The most immediate risk for members is fraud: Pacific Blue Cross warns that it will never ask for passwords, banking details or personal information by call, text, email or social media."
faq:
  - q: "What happened to Pacific Blue Cross?"
    a: "Pacific Blue Cross says it experienced a cyber incident that affected some of its systems. It first became aware of the disruption early on 25 November 2026, contained the incident, took its website and contact centre offline and paused claims processing while external specialists investigate."
  - q: "Is the Pacific Blue Cross website down because of a cyberattack?"
    a: "Yes. The website and contact centre went offline because of the cyber incident detected on 25 November 2026. As of 30 November, the insurer had not given a date for restoring services."
  - q: "Was my personal information stolen in the Pacific Blue Cross cyberattack?"
    a: "It is not known yet. Pacific Blue Cross says it is still investigating the extent of the incident, and none of the published reports confirms whether personal, health, claims or banking data was accessed or copied."
  - q: "Is the Pacific Blue Cross cyberattack ransomware?"
    a: "Pacific Blue Cross has not said. It has not described the attack as ransomware, and as of 30 November no ransomware or extortion group had publicly claimed it, according to Insurance Business."
  - q: "Can I still submit Pacific Blue Cross claims?"
    a: "Not normally. Pacific Blue Cross asks members to hold claims, receipts and plan administration requests until services resume. Member coverage has not changed, and short-term and long-term disability payments continue."
  - q: "How do I make an emergency travel claim during the Pacific Blue Cross outage?"
    a: "Members travelling in Canada or the US should contact Medi-Assist. Members outside Canada and the US should contact Pacific Blue Cross directly, according to the insurer's statement as reported by CBC and BleepingComputer."
  - q: "Are other Blue Cross plans affected?"
    a: "No. According to BankInfoSecurity, Pacific Blue Cross says each Blue Cross plan in Canada is independent and that the incident is specific to Pacific Blue Cross."
  - q: "Does Pacific Blue Cross have to notify members of a data breach?"
    a: "Insurance Business notes that British Columbia's private-sector privacy law, PIPA, has no mandatory breach notification requirement. The BC privacy commissioner's office recommends voluntary notification, so any notice depends on what the investigation finds and on the insurer's own decision."
---

Since early on 25 November 2026, about 1.7 million people in British Columbia have had a health benefits plan they cannot claim against online. Pacific Blue Cross, the province's largest health benefits provider, took its website and contact centre offline after what it calls a cyber incident, and five days later it still had no restoration date.

In short: the Pacific Blue Cross cyberattack is a confirmed but unexplained intrusion at a not-for-profit insurer based in Burnaby. The company says it contained the incident and is working with external specialists; it has not said how attackers got in, whether data was taken, or who was behind it. The story was first reported in the press on 27 November 2026 by CBC News and the Vancouver Sun.

This article sets out what Pacific Blue Cross has confirmed, how the outage spreads to clinics and members, how it compares with earlier attacks on health insurers, and what members, employers and security teams should do while the investigation runs.

* TOC
{:toc}

## What happened in the Pacific Blue Cross cyberattack?

Pacific Blue Cross says it experienced a cyber incident that affected some of its systems. According to CBC, the company first became aware of the disruption early on Wednesday, 25 November 2026.

Its statement, quoted by BleepingComputer, says it has taken steps to contain the incident and is working to restore services securely. External specialists are investigating how far the incident reached.

The visible damage is broad. The public website and the contact centre went offline, and claims processing and plan administration stopped. BankInfoSecurity reports that the insurer took certain IT systems offline itself as part of containment.

### Who is Pacific Blue Cross?

Pacific Blue Cross is a not-for-profit health, dental and travel insurance provider headquartered in Burnaby, British Columbia. Insurance Business describes it as the largest health benefits provider in British Columbia and Yukon.

It covers about 1.7 million members through employer-sponsored group plans and individual policies. Its products include extended health, dental, life, disability and travel coverage, according to CBC.

### What is a health benefits provider?

A health benefits provider pays for care that public health insurance does not cover, such as dental work, prescription drugs, physiotherapy and vision care. In Canada, most people get this coverage through their employer, which buys a group plan from an insurer such as Pacific Blue Cross.

That matters here because the insurer sits between three parties: the member, the employer that pays for the plan, and the clinic or pharmacy that bills the insurer directly.

## Pacific Blue Cross cyberattack timeline

The sources give a consistent sequence, with one small disagreement over the date of the formal statement.

| Date | Event | Source |
|---|---|---|
| 25 Nov 2026, early morning | Pacific Blue Cross becomes aware of the disruption | CBC |
| 25 Nov 2026 | Clinic software provider Jane reports that Pacific Blue Cross claims sent through its integration are failing | Insurance Business |
| 26 Nov 2026, late | Member notification emails sent, about 24 hours after detection | Insurance Business |
| 27 Nov 2026 | CBC News and the Vancouver Sun report the incident | CBC, Insurance Business |
| 27 Nov 2026 | Jane says its own platform is operating normally, but provider payments may be delayed | Insurance Business |
| 28 Nov 2026 | Formal statement published by Pacific Blue Cross (some outlets date it 27 November) | Insurance Business |
| 30 Nov 2026 | Still no restoration date; no group has claimed the attack | Insurance Business, BleepingComputer |
| 1 Dec 2026 | First Nations Health Authority publishes an advisory for its members | FNHA |

<figure>
  <img src="/assets/images/experimental/pacific-blue-cross-cyberattack-claims-on-hold-timeline.svg" alt="Timeline of the Pacific Blue Cross cyberattack from detection on 25 November to the FNHA advisory on 1 December" width="1200" height="675" loading="lazy">
  <figcaption>Clinics saw claims fail on the first day, but members heard from the insurer only late on day two. Data: CBC, Insurance Business, BleepingComputer, FNHA.</figcaption>
</figure>

The first-day signal came from outside the insurer. Clinics using Jane, a practice management platform, saw claims fail on 25 November, before members had been told anything.

## Which Pacific Blue Cross services are down?

Pacific Blue Cross confirmed disruption of the services members touch most. These are the services the sources name:

- **Website and member access.** The public site went offline, and BankInfoSecurity reports that member access to the website was disrupted.
- **Contact centre.** CBC reports the contact centre was unavailable, though the FNHA advisory still lists contact centre numbers for urgent cases.
- **Claims processing.** Claims submitted directly or through clinic integrations stopped going through.
- **Plan administration.** Requests from members and employers, such as changes to coverage, are on hold.

Some things have not changed, according to the insurer. Member coverage itself is unchanged, and members receiving short-term or long-term disability benefits will keep getting their payments.

<figure>
  <img src="/assets/images/experimental/pacific-blue-cross-cyberattack-claims-on-hold-key-figures.svg" alt="Key figures: 1.7 million members, about 24 hours to notify, five days offline, no group claiming it" width="1200" height="675" loading="lazy">
  <figcaption>Five days after detection, the insurer still had no restoration date and no attacker had come forward. Data: CBC, Insurance Business, BankInfoSecurity.</figcaption>
</figure>

### Emergency travel claims

Travel emergencies are handled separately. Members travelling in Canada or the US are told to contact Medi-Assist; members outside both countries should contact Pacific Blue Cross directly, as reported by CBC and BleepingComputer.

## Who is affected and how to check your exposure

Everyone with a Pacific Blue Cross plan is affected by the outage. That is roughly 1.7 million members, most of them in British Columbia. The company has not said how many, if any, are affected by a data exposure, because it does not yet know.

Other Blue Cross plans are not involved. BankInfoSecurity reports that Pacific Blue Cross stresses each Canadian Blue Cross plan is independent and the incident is specific to it.

### Members

Members are affected in two ways. First, they cannot claim, so anyone who pays at the counter carries the cost until claims reopen. Second, if data was taken, they may later be targeted with fraud that uses real plan details.

The First Nations Health Authority (FNHA), whose members are among those notified by Pacific Blue Cross, told its members on 1 December that anyone who has to pay out of pocket for a service such as dental or vision care should call the Pacific Blue Cross contact centre straight away. According to FNHA, the insurer has committed to contacting the provider promptly.

### Clinics and other providers

Clinics that bill Pacific Blue Cross directly lose that channel. The Jane example shows the effect: the software kept working, but claims sent to the insurer failed, and provider payment schedules may be delayed.

<figure>
  <img src="/assets/images/experimental/pacific-blue-cross-cyberattack-claims-on-hold-claims-chain.svg" alt="Flow showing how the insurer outage spreads to clinic billing, members paying upfront and phishing risk" width="1200" height="675" loading="lazy">
  <figcaption>The intrusion hit one insurer, but the cost lands on clinics, members and their inboxes. Data: CBC, Insurance Business, FNHA.</figcaption>
</figure>

### Employers

Employers that sponsor group plans cannot send plan administration requests, such as enrolments or changes, until services return. HR and benefits teams also become a likely target for fraud, because they hold the employee lists and the plan relationship an impersonator would want to exploit.

## What is confirmed and what is still unknown?

The insurer has said very little beyond the outage itself. Keeping the confirmed facts apart from the open questions avoids repeating rumours.

| Question | Status | Source |
|---|---|---|
| A cyber incident affected some systems | Confirmed | Pacific Blue Cross statement |
| Incident contained, external specialists engaged | Confirmed | Pacific Blue Cross statement |
| Website, contact centre and claims disrupted | Confirmed | CBC, BleepingComputer, BankInfoSecurity |
| Coverage unchanged, disability payments continue | Confirmed | Pacific Blue Cross statement |
| How the attackers got in | Not disclosed | All sources |
| Whether it is ransomware | Not disclosed | BankInfoSecurity, Insurance Business |
| Whether personal or health data was accessed | Unknown | All sources |
| Who is behind it | Unknown; no claim as of 30 Nov | Insurance Business |
| When services return | No date as of 30 Nov | Insurance Business |

None of the sources reports a leak-site post, a ransom note or a named group. This article does not speculate about who might be responsible.

## How to detect fraud linked to the Pacific Blue Cross attack

Pacific Blue Cross has published no indicators of compromise, no attacker infrastructure and no MITRE ATT&CK techniques. Detection advice therefore has to focus on what is already happening around the incident: impersonation.

The insurer's own warning is specific. It says it will never ask for a password, banking details or personal information through a call, text, email or social media message, including messages about this incident. It also tells members not to open attachments or click links in messages they did not expect.

### Signals for members

Treat any of these as a likely scam:

- A message about the outage that asks you to log in, confirm your identity or update banking details.
- An offer to "process your held claims" now in return for card or account details.
- A refund or reimbursement that needs a fee, a code or a remote access tool.
- A caller who knows your plan number and uses it to sound legitimate.

### Signals for security and HR teams

For organisations whose staff hold Pacific Blue Cross plans, the useful log sources are ordinary ones:

1. **Email gateway logs.** Search for messages that mention Pacific Blue Cross, claims or benefits and come from domains that are not the insurer's real ones. Watch for look-alike domains registered after 25 November.
2. **User reports.** Brief staff and ask them to forward suspicious benefits messages to the security team.
3. **Payroll and HR systems.** Flag any request to change a direct deposit account or plan details that arrives by email, especially one that references the outage.
4. **Identity provider logs.** If staff reused a corporate password on the Pacific Blue Cross member portal, watch for sign-in attempts against corporate accounts.

### ATT&CK techniques to watch

The following mapping is our own, based on the fraud risks the insurer describes. It is not published by Pacific Blue Cross or any source.

| Risk | MITRE ATT&CK technique | What to look for |
|---|---|---|
| Fake outage emails with links | T1566 Phishing | Benefits-themed mail from unknown domains |
| Callers posing as the insurer | T1656 Impersonation | Phone or text requests for logins or bank data |
| Reused member portal passwords | T1078 Valid Accounts | Unusual logins to corporate accounts |

For a recent example of how attackers turn a real incident into a phishing lure, see our write-up on [Microsoft 365 outage phishing that reuses real incident IDs](/experimental/microsoft-365-outage-phishing-held-messages-lure/).

## What should members and employers do now?

Most of the useful steps are simple, and they work whether or not data turns out to have been taken. In priority order:

1. **Keep every receipt.** Pacific Blue Cross will process held claims and receipts once services resume. Store them in one place with the date and provider.
2. **Do not respond to inbound requests.** Ignore any message about the incident that asks for passwords, banking details or personal information. Contact the insurer only through numbers you already know.
3. **Use the right channel for urgent care.** For travel emergencies, use Medi-Assist in Canada and the US. FNHA members facing out-of-pocket costs should call the contact centre, as the FNHA advisory advises.
4. **Change reused passwords.** If your Pacific Blue Cross portal password is used anywhere else, change it on those other services now and turn on multi-factor authentication.
5. **Employers: brief HR and payroll.** Warn benefits and payroll staff about fake insurer messages and require a call-back on any request to change bank or plan details.
6. **Watch for an update on data.** The investigation will decide whether personal data was accessed. If it was, expect a notice and follow its advice on credit monitoring and fraud alerts.

<figure>
  <img src="/assets/images/experimental/pacific-blue-cross-cyberattack-claims-on-hold-response.svg" alt="Six response steps for Pacific Blue Cross members and employers, from holding claims to tracking updates" width="1200" height="675" loading="lazy">
  <figcaption>Most protective steps do not depend on what the investigation finds. Guidance based on Pacific Blue Cross statements and the FNHA advisory.</figcaption>
</figure>

### Do they have to tell members if data was stolen?

Not necessarily. Insurance Business notes that British Columbia's Personal Information Protection Act (PIPA), the provincial law for private organisations, does not currently require breach notification. The BC privacy commissioner's office recommends voluntary notification instead.

## How does it compare with other attacks on health insurers?

Pacific Blue Cross is not the first Canadian Blue Cross plan to lose its services to a cyberattack, and it will be compared with the largest health payments attack on record. BankInfoSecurity draws that comparison itself, citing the 2024 Change Healthcare attack.

| | Pacific Blue Cross (2026) | Saskatchewan Blue Cross (2021) | Change Healthcare (2024) |
|---|---|---|---|
| Detected | 25 Nov 2026 | 20 Apr 2021 | 21 Feb 2024 |
| Public | 27 Nov 2026 | By 26 Apr 2021 | 22 Feb 2024 (SEC filing) |
| Who is affected | About 1.7 million members | Members of the Saskatchewan plan | Nearly 192.7 million people (2025 UnitedHealth estimate) |
| What went down | Website, contact centre, claims | Contact centre, member and broker portals | Electronic payments and claims nationwide |
| Cause named | No | No | ALPHV/BlackCat ransomware |
| Restore date given early | No | No | No |

The Saskatchewan case, reported by Global News, followed the same pattern: unusual network activity, systems shut down, experts hired and no timeline for restoring the contact centre and member portal. The chief executive said at the time that she could not yet say whether private information had been compromised.

Change Healthcare shows how bad the tail can get. According to Wikipedia's summary of the attack, providers reported losses of up to $100 million per day, patients paid for medicines out of pocket, and UnitedHealth Group had advanced more than $2 billion to affected providers by 18 March 2024. Pacific Blue Cross is far smaller, but the mechanism is the same: when the payer stops paying, the cost moves to clinics and patients.

### A crowded month for Canadian organisations

The attack lands in a busy month. BleepingComputer notes that Bell and Staples Canada were also hit in November. We have covered [what the 'agentic' hacker took in the Bell Canada breach](/experimental/bell-canada-breach-agentic-hacker-maximo/) and the [AI-assisted breach of Canada's NEXCOL export permit portal](/experimental/canada-ai-cyberattack-nexcol-export-portal-breach/). Nothing published links those incidents to Pacific Blue Cross.

## Why do attackers target health insurers?

Health insurers hold a combination of data that is valuable to criminals: identity details, health information, employer relationships and, for direct deposit of claim payments, banking details. They also run time-sensitive services, so every day offline creates pressure on the organisation.

That pressure is visible here. Clinics lose a billing channel, members pay up front, and employers cannot administer plans. Insurance Business cites IBM's 2026 Cost of a Data Breach figure of CA$7.11 million as the Canadian average cost of a breach, before counting any of those knock-on effects.

## Open questions

The sources leave the central facts open, and they differ on small details.

- **How did the attackers get in?** No entry point, vulnerability or phishing lure has been named.
- **Is it ransomware?** The behaviour fits a disruptive attack, but nobody has said so, and no group has claimed it as of 30 November.
- **Was data taken?** Pacific Blue Cross says it is still investigating the extent of the incident.
- **When was the statement published?** Insurance Business dates the formal statement to 28 November; other outlets date it to 27 November.
- **How many members?** CBC says about 1.7 million British Columbians; Insurance Business says about 1.7 million members across British Columbia and Yukon.
- **When will services return?** No date has been given.

## The bottom line

The Pacific Blue Cross cyberattack has left about 1.7 million members unable to claim since 25 November 2026, with no cause, no attacker and no restoration date published. Members should keep their receipts and ignore every incoming message about the incident that asks for credentials or bank details. Employers should brief payroll and HR now, because fraud around a real outage usually arrives before the investigation ends.

## Sources

- [BleepingComputer: Insurance provider Pacific Blue Cross investigates cyberattack](https://www.bleepingcomputer.com/news/security/insurance-provider-pacific-blue-cross-investigates-cyberattack/)
- [CBC News via Yahoo News Canada: Cyber incident disrupting services for Pacific Blue Cross members](https://ca.news.yahoo.com/cyber-incident-disrupting-services-pacific-210225609.html)
- [BankInfoSecurity: Pacific Blue Cross Responding to Cyberattack](https://www.bankinfosecurity.com/pacific-blue-cross-responding-to-cyberattack-a-33551)
- [Insurance Business: BC's largest health benefits provider hit by cyberattack](https://www.insurancebusinessmag.com/ca/news/cyber/bcs-largest-health-benefits-provider-hit-by-cyberattack-affecting-1-7-million-members-599427.aspx)
- [First Nations Health Authority: Pacific Blue Cross cyber incident advisory](https://fnha.ca/pacific-blue-cross-cyber-incident-important-information-for-fnha-members/)
- [Global News: Cyberattack shuts down Saskatchewan Blue Cross services (2021)](https://globalnews.ca/news/7809877/cyberattack-saskatchewan-blue-cross/)
- [Wikipedia: Change Healthcare, 2024 cyberattack](https://en.wikipedia.org/wiki/Change_Healthcare#2024_cyberattack)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
