---
title: "HMRC Data Breach: 8.5 Million Records, Nobody Told"
short_title: "HMRC Data Breach"
description: "The HMRC data breach exposed 8.5 million contact records through a 2017 Oracle WebLogic flaw HMRC chose not to patch. The people affected were never told."
date: 2026-12-19
order: 507
image: /assets/images/experimental/hmrc-data-breach-8-5-million-weblogic.png
image_alt: "HMRC data breach of 8.5 million records through an unpatched Oracle WebLogic server"
tags: [HMRC data breach, HMRC cyber attack, ICO reprimand, Oracle WebLogic, CVE-2017-10271, UK GDPR, patch management]
tldr:
  - "On 18 December 2026 the UK data protection regulator reprimanded HMRC over a 2023 intrusion that took about 8.5 million customer contact records: names, addresses and the dates and times people called HMRC."
  - "The way in was CVE-2017-10271, an Oracle WebLogic Server flaw published in October 2017 and on the CISA Known Exploited Vulnerabilities list since February 2022. HMRC was told about it in March 2023 and accepted the risk instead of patching."
  - "The attacker got in on 1 September 2023, pulled data out several times until at least 25 October 2023, and was spotted only when the National Cyber Security Centre alerted HMRC in January 2024."
  - "HMRC has not told the 8.5 million people and says it will not, because it judges names and addresses to be low risk. Expect phishing that pretends to be HMRC."
faq:
  - q: "What happened in the HMRC data breach?"
    a: "In September and October 2023 an attacker exploited an unpatched Oracle WebLogic server in an HMRC legacy data centre and copied about 8.5 million customer contact records. The UK data protection regulator published a reprimand about it on 18 December 2026."
  - q: "Was my data in the HMRC data breach?"
    a: "HMRC has not notified anyone and says it will not. If you phoned HMRC before late October 2023, your name, address and the time of your call could be in the stolen records. HMRC says no tax accounts were accessed and you do not need to contact it."
  - q: "What data was stolen from HMRC?"
    a: "Call-centre contact records: names, addresses and the dates and times people contacted HMRC. City A.M. reports that for one person the data also included date of birth, sex, phone numbers and National Insurance number."
  - q: "What is CVE-2017-10271?"
    a: "CVE-2017-10271 is a vulnerability in Oracle WebLogic Server, published in October 2017, that lets an unauthenticated attacker with network access over the T3 protocol take over the server. CISA added it to its Known Exploited Vulnerabilities catalog on 10 February 2022."
  - q: "Why did HMRC not patch the WebLogic vulnerability?"
    a: "According to the reprimand as reported by The Record, HMRC judged the risk acceptable because it planned to move out of the data centre where the server sat, and said patching the old system needed heavy planning and could disrupt services. The move slipped and the server was breached about five months later."
  - q: "Why was HMRC reprimanded and not fined?"
    a: "The coverage of this decision does not explain it. The UK regulator generally uses reprimands rather than fines for public bodies and keeps fines for the most serious cases, which is why a fine for an NHS board earlier the same week was described as unusual."
  - q: "Who hacked HMRC?"
    a: "Nobody has said. The reprimand does not name the attacker, and HMRC declined to name one or say whether the intrusion was part of a wider campaign, citing operational details."
  - q: "How do I protect myself after the HMRC data breach?"
    a: "Treat unexpected calls, texts and emails that claim to come from HMRC with suspicion, do not click links or open attachments in them, and never share personal or bank details unless you started the contact through an official HMRC channel."
---

The UK tax authority was told about a six-year-old hole in one of its servers, decided it was an acceptable risk, and was breached through it about five months later. More than three years on, the 8.5 million people whose details were taken have still not been told, and HMRC says it will not tell them.

In short: the HMRC data breach is a 2023 intrusion into a legacy HM Revenue and Customs data centre in which an attacker used CVE-2017-10271, a known flaw in Oracle WebLogic Server, to copy about 8.5 million customer contact records. It became public on 18 December 2026, when the UK data protection regulator (the Information Commission, still widely called the ICO) published a reprimand, first reported that day by The Record and City A.M. and confirmed in a statement HMRC published on GOV.UK the same day. The attacker has not been named.

* TOC
{:toc}

## What is the HMRC data breach?

It is the theft of roughly 8.5 million call-centre contact records from HMRC, the UK's tax authority, between 1 September 2023 and at least 25 October 2023. The records hold names, addresses and the dates and times people contacted HMRC, according to HMRC's own statement.

HMRC describes the incident as a third party gaining access to "a limited subset" of customer contact records held in a legacy data centre. It reported the incident to the regulator in February 2024, but did not announce it publicly at the time. The public learned of it only through the reprimand.

A reprimand is a formal written finding by the regulator that an organisation broke data protection law. It carries no fine, but it is published and can require improvements.

<figure>
  <img src="/assets/images/experimental/hmrc-data-breach-8-5-million-weblogic-key-numbers.svg" alt="Four headline figures: 8.5M records taken, 0 people notified, a six-year-old flaw, legacy data centres closing in 2028" width="1200" height="675" loading="lazy">
  <figcaption>The scale is large, the data is basic, and nobody affected has been told. Data: HMRC, The Record, City A.M.</figcaption>
</figure>

### Records or people?

The sources do not use the same unit. HMRC's GOV.UK statement says 8.5 million customer contact records. City A.M. and The Record describe it as the data of about 8.5 million people. Several records could belong to the same caller, so the true number of individuals is not stated anywhere we could read.

## Why HMRC chose not to patch

This is the part of the story that makes it unusual. HMRC did not miss the flaw. It was told about it and made a decision.

According to the reprimand as reported by The Record, a third party reported the WebLogic vulnerability to HMRC in March 2023. HMRC's own patching policy, set two months earlier, required high-risk fixes within 30 days. The UK government's Cyber Essentials scheme, the minimum baseline it promotes to businesses, asks for 14 days.

HMRC instead rated the risk as acceptable. Its reasoning, as described in the reprimand coverage, was that it planned to migrate out of the data centre where the server sat, and that patching the ageing system needed a high degree of planning and could have disrupted customer-facing services. The migration deadline slipped. The server stayed online, unpatched.

<figure>
  <img src="/assets/images/experimental/hmrc-data-breach-8-5-million-weblogic-patch-window.svg" alt="Bar chart comparing 14-day and 30-day patch targets with roughly five months HMRC left the flaw open" width="1200" height="675" loading="lazy">
  <figcaption>HMRC's own policy allowed 30 days; the flaw stayed open for about five months until it was exploited. Data: The Record, City A.M.</figcaption>
</figure>

The regulator did not accept that trade-off. It found the risk to people's data should have outweighed the cost and effort of patching, and concluded that the breach could have been avoided, The Record reports.

### No scanning, no penetration tests

The reprimand also found, per The Record, that before the intrusion HMRC had neither run vulnerability scans on the affected systems nor commissioned penetration tests of them. A penetration test is an authorised simulated attack that checks whether weaknesses can really be exploited. Either check would have been a second chance to see the exposed server.

## What is CVE-2017-10271?

CVE-2017-10271 is a vulnerability in the WLS Security subcomponent of Oracle WebLogic Server, the Java application server in Oracle Fusion Middleware. The National Vulnerability Database (NVD) published it on 19 October 2017 and lists versions 10.3.6.0.0, 12.1.3.0.0, 12.2.1.1.0 and 12.2.1.2.0 as affected.

NVD describes it as easily exploitable by an unauthenticated attacker with network access over T3, WebLogic's own remote protocol, and says a successful attack can result in takeover of the server. Its official CVSS 3.0 base score is 7.5 (High), because Oracle scored it for availability impact only. That score understates what the bug allowed in practice: full control of the server.

The flaw was not obscure. The US Cybersecurity and Infrastructure Security Agency (CISA) added it to its Known Exploited Vulnerabilities (KEV) catalog on 10 February 2022, more than a year before HMRC was warned about it. The KEV catalog lists flaws with confirmed real-world exploitation; our breakdown of [this week's 22 CISA KEV additions](/experimental/cisa-kev-22-known-exploited-vulnerabilities-december-2026/) explains how defenders use it.

### The second flaw: CVE-2020-2555

HMRC told the regulator that the attacker also tried a second unpatched flaw, CVE-2020-2555, to reach more of the network, and that the attempt failed. NVD describes CVE-2020-2555 as a flaw in Oracle Coherence, a caching product in the same middleware family, again reachable unauthenticated over T3, with a CVSS 3.0 score of 9.8 (Critical). CISA added it to the KEV catalog on 3 November 2021.

So two flaws, each on the KEV list for well over a year before the intrusion, were present in the same estate.

## Timeline: from 2017 flaw to 2026 reprimand

<figure>
  <img src="/assets/images/experimental/hmrc-data-breach-8-5-million-weblogic-timeline.svg" alt="Timeline from the 2017 WebLogic flaw disclosure to the December 2026 HMRC data breach reprimand" width="1200" height="675" loading="lazy">
  <figcaption>The flaw was public for almost six years and on the CISA KEV list for more than 18 months before HMRC was breached. Data: NVD, The Record, City A.M., HMRC.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| 19 Oct 2017 | CVE-2017-10271 published | NVD |
| Jan 2022 | Regulator's earlier reprimand of HMRC, requiring security improvements | The Record |
| 10 Feb 2022 | CVE-2017-10271 added to CISA KEV | NVD |
| Mar 2023 | Third party reports the flaw to HMRC; risk accepted | The Record, City A.M. |
| 25 Aug 2023 | Regulator stops requiring HMRC progress reports | The Record |
| 1 Sep 2023 | Attacker exploits the server | City A.M. |
| to 25 Oct 2023 | Data extracted on multiple occasions | The Record |
| Jan 2024 | National Cyber Security Centre alerts HMRC | HMRC, City A.M. |
| Feb 2024 | HMRC confirms personal data involved, reports to regulator, starts patching | HMRC, The Record |
| Dec 2024 | Patching of affected systems completed | The Record |
| 16 Oct 2026 | Regulator sends notice of intended reprimand | City A.M. |
| 18 Dec 2026 | Reprimand published; HMRC accepts findings | The Record, City A.M., HMRC |

One date stands out. The regulator stopped asking HMRC for progress reports on its earlier security commitments on 25 August 2023, one week before the attacker got in.

## How the intrusion unfolded

<figure>
  <img src="/assets/images/experimental/hmrc-data-breach-8-5-million-weblogic-attack-chain.svg" alt="Six-step chain from the reported WebLogic flaw to the NCSC alert that exposed the intrusion" width="1200" height="675" loading="lazy">
  <figcaption>Every step after the first was preventable or detectable inside HMRC; the alarm came from outside. Data: The Record's reading of the reprimand.</figcaption>
</figure>

The public sources describe the intrusion at a high level only:

1. **Initial access.** The attacker exploited CVE-2017-10271 on an internet-reachable server in a legacy data centre, starting on 1 September 2023.
2. **Data theft.** Contact records were extracted on multiple occasions. HMRC told City A.M. the attacker struck repeatedly in October 2023 and was not detected.
3. **Attempted expansion.** The attacker tried CVE-2020-2555 to move further into the network. HMRC says this failed.
4. **Last activity.** The final recorded activity was on or after 25 October 2023.
5. **Discovery.** The National Cyber Security Centre (NCSC), the UK's national cyber authority, alerted HMRC in January 2024, about three months later. Nobody has said how the NCSC found out.

The key failure is not only the missing patch. HMRC did not detect repeated bulk extraction from its own systems for almost two months, and found out from another government body three months after the attacker had gone quiet.

## Who is affected and how to check exposure

Anyone whose contact with HMRC's call centre was logged in the affected records could be in the data. HMRC has not published a date range for the records, so there is no way for an individual to check.

What was taken, according to HMRC and City A.M.:

- full names
- home addresses
- dates and times of contact with HMRC
- for one individual only: date of birth, sex, phone numbers and National Insurance number

HMRC says no personal or business tax accounts were accessed and it found no evidence of fraud or financial loss. Permanent Secretary John-Paul Marks said HMRC accepts the regulator's findings "in full" and that customers do not need to contact HMRC.

### Why notification matters even for "low risk" data

HMRC's spokesperson said it will not contact the 8.5 million people, judging names and addresses to be low risk. The regulator did not find that HMRC was legally required to notify them, calling the decision reasonable given the data's low sensitivity and the distress notification could cause.

But HMRC's own internal breach report, quoted in the reprimand, warned that the people affected could become targets of follow-up phishing and that their details could be sold on the dark web, The Record reports. The regulator itself acknowledged that without notice, people may be unable to link any harm to this breach.

That is the real risk. A scammer who knows your name, your address and the exact day you called HMRC can write a very convincing message.

## How to detect this kind of intrusion

The sources do not publish indicators of compromise or MITRE ATT&CK mappings. Based on what is described, the activity fits ATT&CK T1190 (Exploit Public-Facing Application) for entry and T1005/T1041-style collection and exfiltration afterwards; treat that as our mapping, not the regulator's.

For organisations still running Oracle WebLogic or Coherence, the practical checks are:

- **Exposure.** Find every WebLogic and Coherence instance, including in "legacy" and "to be decommissioned" environments, and confirm whether the T3 protocol is reachable from outside the network.
- **Versions.** Compare against the affected versions NVD lists for CVE-2017-10271 and CVE-2020-2555.
- **Process behaviour.** Alert when the WebLogic Java process starts shells, scripting engines or network tools. An application server rarely needs to.
- **Outbound volume.** Baseline normal outbound traffic from application servers and database hosts, and alert on repeated large transfers to unfamiliar destinations. That is what ran undetected at HMRC for weeks.
- **Database reads.** Log and review bulk queries against customer contact tables from service accounts.

## What defenders should do: prioritised steps

1. **Patch or remove anything on the CISA KEV list.** A flaw with confirmed exploitation on an internet-facing system should not wait for a migration. If it cannot be patched, take it off the internet.
2. **Put an end date on every risk acceptance.** HMRC's decision depended on a migration that slipped. A risk acceptance should expire automatically and be re-approved by a named senior owner.
3. **Treat legacy estates as in scope.** Include "soon to be retired" data centres in vulnerability scanning and penetration testing until the day they are switched off.
4. **Block T3 and similar admin protocols at the edge.** Management and remote-object protocols rarely need to be reachable from the internet.
5. **Build exfiltration detection.** Multiple extractions over almost two months should have triggered an alert.
6. **Plan notification honestly.** Even low-sensitivity data fuels phishing. Telling people lets them recognise and report scams.

## How HMRC compares with other recent UK public sector cases

Two days before the HMRC reprimand, the same regulator fined NHS Dumfries and Galloway over a 2024 attack. Our [NHS Dumfries and Galloway fine breakdown](/experimental/nhs-dumfries-and-galloway-fine/) covers that case in detail.

| | HMRC | NHS Dumfries and Galloway |
|---|---|---|
| Announced | 18 December 2026 | 16 December 2026 |
| Outcome | Reprimand, no fine | Fine |
| Intrusion | Sep to Oct 2023 | Feb 2024 |
| Way in | Unpatched 2017 WebLogic flaw | Valid password on VPN, no MFA |
| Warning ignored | Flaw reported March 2023 | Auditors flagged weaknesses in 2023 |
| Who raised the alarm | NCSC | National Crime Agency |
| People affected | About 8.5 million records | At least 474,741 people |
| Data | Names, addresses, contact times | Medical, ID and personal data |
| Victims told | No | Board disclosed the attack in 2024 |

The pattern is the same in both: a known weakness, a warning, no internal detection and an outside agency sounding the alarm. The difference in outcome likely reflects how sensitive the stolen data was, although the HMRC coverage does not explain why the regulator chose a reprimand.

## Open questions

The public record leaves several gaps:

- **Who did it?** The reprimand does not name the attacker, and HMRC declined to say, citing operational details.
- **How did the NCSC know?** Neither HMRC nor the reprimand says how the NCSC learned of the intrusion.
- **How many individuals?** HMRC counts records; others count people. The difference is unknown.
- **Why no fine?** City A.M. and The Record report no reasoning for choosing a reprimand.
- **Is anything else still exposed?** HMRC would not say whether systems in its remaining legacy data centres still carry known unpatched flaws. It expects to close them all by the end of 2028.
- **Why stay silent publicly in 2024?** HMRC calls this an incident "we reported in 2024", meaning to the regulator. There was no public statement then.

## The bottom line

The HMRC data breach was not a sophisticated zero-day. It was a six-year-old, publicly exploited Oracle WebLogic flaw that HMRC knew about and chose to leave open while it waited for a migration that slipped. The 8.5 million people in the data have not been told, so the most useful thing any reader can do is treat every unexpected message claiming to be from HMRC as suspect.

## Sources

- [The Record: British tax agency was hacked and never told 8.5 million people (18 December 2026)](https://therecord.media/british-tax-agency-hacked-and-never-told-victims)
- [City A.M.: HMRC reprimanded by data watchdog over cyberattack affecting 8.5m people (18 December 2026)](https://www.cityam.com/hmrc-reprimanded-by-data-watchdog-over-cyberattack-affecting-8-5m-people/)
- [GOV.UK: HMRC's response to the Information Commission report on a 2023 data incident (18 December 2026)](https://www.gov.uk/government/publications/hmrcs-response-to-the-information-commission-report/hmrcs-response-to-the-information-commission-report-on-a-2023-data-incident)
- [NVD: CVE-2017-10271](https://nvd.nist.gov/vuln/detail/cve-2017-10271)
- [NVD: CVE-2020-2555](https://nvd.nist.gov/vuln/detail/cve-2020-2555)
- [BreachNews: HMRC reprimanded after unpatched 2017 flaw exposes 8.5 million records](https://breachnews.com/breaches/hmrc-data-breach-8-5-million-ico-reprimand/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
