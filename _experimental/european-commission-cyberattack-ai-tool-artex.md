---
title: "European Commission Cyberattack: AI Tool, 28 Silent Days"
short_title: "EU Commission Attack"
description: "The European Commission cyberattack used a public AI tool, took HR and medical claim systems offline, and stayed secret for 28 days. What is known and what to do."
date: 2026-12-01
order: 166
image: /assets/images/experimental/european-commission-cyberattack-ai-tool-artex.png
image_alt: "European Commission cyberattack summary card showing an AI-assisted campaign detected on 22 October 2026"
tags: [European Commission cyberattack, ARTEX, CERT-EU, AI-assisted attacks, incident response, government security]
tldr:
  - "The European Commission detected a cyber campaign on 22 October 2026, confirmed it on 26 October, and only acknowledged it publicly on 19 November, after Politico reported it."
  - "Spokesperson Thomas Regnier said it was an AI-generated cyber campaign using a publicly available AI tool. The Commission has not named the tool; Politico's sources point to ARTEX."
  - "Several internal applications were taken offline, reportedly including the Sysper HR platform and the MyPMO medical reimbursement portal. Most have been restored."
  - "The Commission says it has no evidence of a breach affecting staff as a whole, while Politico reports large amounts of data may have been compromised. Attribution, entry point and scale are still unknown."
faq:
  - q: "Was the European Commission hacked in 2026?"
    a: "Yes. The Commission confirmed on 19 November 2026 that a cyber campaign detected on 22 October was carried out with a publicly available AI tool. It temporarily took several internal applications offline and says most have been restored."
  - q: "What AI tool was used in the European Commission cyberattack?"
    a: "The Commission has not named it. Politico, citing unnamed sources, reported that the attackers used ARTEX, an open-source AI penetration testing framework. CERT-EU had warned on 5 November that AI-driven activity against EU institutions highly likely involved ARTEX."
  - q: "Which European Commission systems were affected?"
    a: "The Commission did not publish a list. Press reports citing Politico name Sysper, the HR platform for pay, leave and timesheets, and MyPMO, the medical reimbursement portal. Some reports also mention translation systems."
  - q: "Was personal data stolen in the European Commission attack?"
    a: "It is not settled. The Commission says it found no evidence of a data breach affecting Commission staff as a whole, but Politico reported that large amounts of data may have been compromised, and CERT-EU is still checking."
  - q: "Who was behind the European Commission cyberattack?"
    a: "No one has been named. Spokesperson Thomas Regnier declined to discuss attribution and said he was not aware of any ransom demand."
  - q: "What is ARTEX?"
    a: "CERT-EU describes ARTEX as an open-source, LLM-driven autonomous penetration testing platform. An operator gives it a goal in plain language and its agent workers run reconnaissance and testing with real tools. The original repository was pulled in October 2026, but forks remain."
  - q: "Why did the European Commission wait to disclose the cyberattack?"
    a: "Regnier said some measures must stay private to be effective and that the Commission followed its usual processes. The incident became public only when Politico reported it on 19 November, 28 days after detection."
  - q: "How can organisations defend against ARTEX-style attacks?"
    a: "CERT-EU recommends finding and shrinking internet exposure, removing management panels from the internet, emergency patching of exposed assets, MFA on critical systems, watching privileged accounts and fixing low-severity findings so they cannot be chained."
---

The European Commission spotted an intruder on 22 October 2026, confirmed the attack four days later, and said nothing in public until a journalist broke the story on 19 November. When it finally spoke, the Commission described an "AI generated cyber campaign" run with a tool anyone can download.

In short: the European Commission cyberattack was a campaign carried out with a publicly available AI tool, which press reports link to the ARTEX framework, that forced the Commission to take staff HR and medical reimbursement systems offline. Who did it, how they got in and how much data left the building are still unknown.

* TOC
{:toc}

## What happened in the European Commission cyberattack?

The Commission's spokesperson, Thomas Regnier, confirmed the incident at the midday press briefing in Brussels on Thursday 19 November 2026. According to Help Net Security and SecurityWeek, the attack was detected on 22 October and confirmed after an initial investigation on 26 October.

Regnier said the Commission "temporarily took down several applications" and that most of them had since been restored, as reported by SecurityWeek. He called it a campaign, meaning a series of incidents rather than one break-in, according to the Cloud Security Alliance (CSA) research note on the case.

He also drew clear lines around what he would not discuss. He would not describe the scale, would not say whether the attack had ended, and would not name the services hit. On attribution, Help Net Security quotes him as saying "I will not go there." He said he was not aware of any ransom demand.

### Why the disclosure date matters

The story did not come from the Commission. Politico published it on the morning of 19 November, and the confirmation followed at the briefing the same day. Brussels Signal notes that this came four weeks after detection, and that Politico reported internal services had been disrupted for more than 10 days.

Asked about the delay, Regnier said measures stay private so they can be effective and that the Commission followed its usual processes. Help Net Security quotes him: "There was no hiding whatsoever."

<figure>
  <img src="/assets/images/experimental/european-commission-cyberattack-ai-tool-artex-timeline.svg" alt="Timeline from the July 2026 ARTEX release to the European Commission's 19 November confirmation." width="1200" height="675" loading="lazy">
  <figcaption>The Commission detected the intrusion two weeks after ARTEX's original repository was pulled, and confirmed it publicly after both CERT-EU and the FBI had warned about the tool. Data: CERT-EU, CSA (citing FBI), Help Net Security, SecurityWeek.</figcaption>
</figure>

## Timeline of the attack

The dates below come from the Commission's briefing as reported by Help Net Security, SecurityWeek and RTE, plus the CSA research note, which cites the FBI and CERT-EU documents.

| Date (2026) | Event | Source |
|---|---|---|
| July | ARTEX released on GitHub by a developer using the handle 'Autumn-27' | FBI FLASH, as summarised by CSA |
| August | Earliest observed malicious use of ARTEX | FBI FLASH, as summarised by CSA |
| 8 October | Developer makes the ARTEX repository unavailable after abuse reports | FBI FLASH, as summarised by CSA |
| 22 October | Commission detects the intrusion | Commission briefing |
| 26 October | Incident confirmed after initial investigation | Commission briefing |
| 5 November | CERT-EU publishes its ARTEX warning | CERT-EU |
| 13 November | FBI publishes FLASH-20261113-001 on ARTEX | CSA |
| 18 November | Commissioner Henna Virkkunen briefs fellow commissioners; Sysper goes offline again | CSA, RTE |
| 19 November | Politico reports the attack; Commission confirms it | Brussels Signal, RTE |

## Which systems were affected?

The Commission has not published a list. Every named system in the coverage comes from Politico's reporting, relayed by other outlets.

- **Sysper**, the Commission's HR platform for salaries, leave and timesheets (SecurityWeek, Brussels Signal).
- **MyPMO**, the portal staff use to claim medical expenses (SecurityWeek, Brussels Signal).
- **Translation systems**, named by SecurityWeek and the CSA note, but listed as unconfirmed by other trackers.

Brussels Signal, citing two EU officials who spoke to Euronews, reported that Sysper was working again on 19 November while the staff health insurance scheme was still unavailable. These platforms store names, pay grades, home addresses and contact details, and are separate from the Commission's document system.

According to the CSA note, the Commission described the shutdowns as a protective measure and said it was preventively checking other systems. Politico reported that technical support first blamed the Sysper outages on a general malfunction without mentioning an attack.

<figure>
  <img src="/assets/images/experimental/european-commission-cyberattack-ai-tool-artex-numbers.svg" alt="Key figures: 28 days to public confirmation, over 10 days of disruption, third Commission incident of 2026." width="1200" height="675" loading="lazy">
  <figcaption>The only hard numbers are dates; the length of the disruption comes from Politico, not the Commission. Data: European Commission briefing, Politico via SecurityWeek, CSA.</figcaption>
</figure>

## Was personal data stolen?

Nobody has a firm answer yet, and the sources point in different directions.

The Commission says it has found no evidence of a data breach affecting Commission staff "as a whole". That wording is narrower than "no data was taken": it leaves room for some people's records being exposed.

Politico, as relayed by SecurityWeek and RTE, reported that the attackers potentially compromised large amounts of data, and RTE's version says personal data. Investing.com, syndicated on Yahoo, reported that CERT-EU investigators are working to determine whether staff personal data was compromised. Regnier said the Commission is in close contact with CERT-EU and the European Data Protection Supervisor (EDPS), the EU body that oversees how EU institutions handle personal data.

If you work at the Commission, the practical reading is simple: assume your HR and medical claim details may have been in reach, and treat unexpected messages about pay, leave or reimbursements with suspicion until the investigation reports.

## What AI tool was used?

The Commission says only that it was "an AI tool that is publicly available", per Help Net Security. It has not named it.

ARTEX enters the story through Politico. Help Net Security reports that, according to Politico, CERT-EU detected the attackers using ARTEX. Investing.com describes ARTEX as the tool hackers used to execute the breach, again citing Politico. No outlet has independent confirmation, and the CSA note is careful to call the incident consistent with documented ARTEX activity, not a confirmed ARTEX intrusion.

### What is ARTEX?

ARTEX is, in CERT-EU's words, "an open-source, LLM-driven autonomous penetration testing platform." A large language model (LLM) is the type of AI model behind chatbots; ARTEX has none of its own, so operators plug in an external one.

CERT-EU explains the workflow: the operator writes a security objective in natural language, the platform breaks it into goals and intents, and one or more agent workers run reconnaissance and testing with real tools inside a scope the operator sets. A dashboard shows tasks, recorded traffic, findings, coverage and an approval queue. CERT-EU stresses that scope limits rely on configurable rules and the model itself, with "no hard technical enforcement."

We covered why the framework spread so fast in [ARTEX Framework: Why Is It So Popular With Hackers?](/experimental/artex-framework-why-so-popular/).

<figure>
  <img src="/assets/images/experimental/european-commission-cyberattack-ai-tool-artex-how-artex-works.svg" alt="Four-step flow of how ARTEX turns an operator objective into agent-run tests and dashboard findings." width="1200" height="675" loading="lazy">
  <figcaption>ARTEX automates the whole test loop; the only brake on scope is configuration and the model's own judgement. Data: CERT-EU, 5 November 2026.</figcaption>
</figure>

### What CERT-EU had already seen

CERT-EU's 5 November post did not mention the Commission by name. It said CERT-EU had observed AI-driven activity against its constituency, meaning the EU institutions, bodies and agencies it protects, and that this activity "highly likely" involved ARTEX. It also said several threat actors around the world had used ARTEX in recent weeks, and assessed that the tool's public availability will likely accelerate adoption.

The FBI's FLASH alert of 13 November, as summarised by CSA, adds scale: malicious use since at least August 2026 across sectors from finance and government to healthcare and telecoms, some intrusions reaching privileged access in under three hours, and more than 1,600 ARTEX consoles exposed on the internet by early November.

## How did the attackers get in?

This is the biggest gap. None of the sources reviewed say which vulnerability, credential or service gave the attackers their first foothold, and the CSA note lists the entry point as unknown.

What the sources do describe is the kind of weakness ARTEX-style tooling is good at finding. CERT-EU says these frameworks test many low-complexity misconfigurations at scale, work through long attack chains without fatigue, and craft complex payloads a manual tester might skip. The FBI's ATT&CK mapping, as listed by CSA, includes SQL injection, server-side request forgery, XXE, unsigned SAML assertions, insecure direct object references, hardcoded credentials in JavaScript bundles, Kerberoasting and DCSync.

None of these are new techniques. Microsoft made the same point in its own ARTEX guidance, quoted by The Record: "ARTEX does not introduce new attack techniques." The danger is speed and persistence, not novelty.

## Who is affected and how to check your exposure

Directly affected are Commission staff whose records sit in Sysper and MyPMO, plus anyone who relies on the services that went offline. Indirectly, every organisation with a public attack surface is in scope, because the tool is freely available and CERT-EU says multiple actors are using it.

To check your own exposure, ask three questions:

1. **Do you know every internet-facing asset?** CSA recommends comparing your attack surface inventory with the scope of your latest penetration test and treating any gap as a priority finding.
2. **Are management interfaces reachable from the internet?** CERT-EU and the FBI both single out admin consoles, hypervisors, backup platforms and device management services.
3. **Are secrets sitting in code or front-end bundles?** Hardcoded credentials in JavaScript appear in the FBI's mapping and are exactly what an automated agent finds first.

## How to detect ARTEX-style intrusions

CERT-EU publishes no indicators of compromise for ARTEX, so detection has to focus on behaviour. Its post maps the activity to three MITRE ATT&CK techniques:

| ATT&CK ID | Technique | What to watch |
|---|---|---|
| T1595 | Active Scanning | Bursts of systematic probing across many paths and parameters from one source |
| T1588.002 | Obtain Capabilities: Tool | Threat actors adopting public frameworks; track forks and exposed consoles |
| T1190 | Exploit Public-Facing Application | Web server and WAF logs showing chained injection, SSRF or IDOR attempts |

Useful log sources:

- **WAF and reverse proxy logs**, for high-volume, methodical request patterns and error-triggering payloads.
- **Identity provider sign-in and audit logs**, which CSA says should be preserved early, without slowing containment.
- **Privileged account activity**, including Kerberos ticket requests (Kerberoasting) and replication requests (DCSync) from unusual hosts.
- **EDR telemetry**, for privilege-escalation-like behaviour, as CERT-EU recommends.
- **Application logs on partner and staff portals**, where CSA advises alerting on sequential record lookups.

For deeper hunting guidance, see [ARTEX Detection: Microsoft Says Blocking It Won't Work](/experimental/artex-detection-microsoft-hunting-guide/) and [How to Detect AI Agent Attacks: The 1.4-Second Tell](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## What defenders should do now

These steps come from CERT-EU's recommendations and the CSA note, in priority order.

1. **Shrink internet exposure.** Inventory internet-facing assets and take management and control panels off the public internet.
2. **Emergency-patch exposed systems.** Automated agents find known bugs on forgotten hosts faster than any quarterly cycle.
3. **Enforce MFA on critical systems** and closely monitor privileged and admin accounts.
4. **Hunt for secrets** in configuration, infrastructure as code, CI/CD pipelines and front-end bundles, and rotate anything exposed.
5. **Fix low-severity findings too.** CERT-EU warns that minor misconfigurations get chained; keep them in the remediation cycle.
6. **Sanitise error responses** so stack traces and SQL errors do not guide an attacker, and put a WAF in front of exposed applications.
7. **Decide shutdown authority in advance.** The Commission chose precautionary shutdowns; CSA recommends setting who can order one, and on what criteria, before an incident.
8. **Record AI involvement** as an incident attribute, so you can measure how often it shows up in your own cases.

## How does this compare with other incidents?

The Commission has now disclosed three incidents in 2026, according to the CSA note and Brussels Signal. Officials have not linked them.

| Incident | When | Entry point reported | Data reported |
|---|---|---|---|
| Mobile device management intrusion | Detected 30 January | Widely attributed to Ivanti Endpoint Manager Mobile (per CSA) | Possibly names and phone numbers |
| Europa.eu cloud breach | March | Trivy supply-chain compromise (CERT-EU, per CSA) | About 91.7 GB including names, emails and email content (Brussels Signal) |
| AI-tool campaign | Detected 22 October | Unknown | Disputed: no staff-wide breach per the Commission, large amounts per Politico |

The AI angle also links the Commission to a wider wave. Switzerland's federal cybersecurity office confirmed AI-agent attacks on operators in November, covered in [Swiss AI Agent Cyberattacks: 4 of 5 Targets Breached](/experimental/swiss-ai-agent-cyberattacks-critical-infrastructure/). The Record reported that NYT and NextGov stories alleged ARTEX use against US intelligence agencies, which we examined in [CIA Breach: Was the ARTEX AI Tool Behind It?](/experimental/cia-breach-artex-ai-tool-us-intelligence/).

The common thread is not a new exploit. It is commodity AI tooling hitting large organisations whose exposed surface was bigger than they knew.

## Open questions

The sources leave several important things unanswered or disputed:

- **Was ARTEX really the tool?** The link rests on Politico's unnamed sources and CERT-EU's general assessment. The Commission has not confirmed it.
- **How did the attackers get in?** No entry point has been reported.
- **How much data was taken?** The Commission's 'no staff-wide breach' and Politico's 'large amounts of data' have not been reconciled.
- **Is it over?** Regnier said many elements were contained but would not say the attack had ended.
- **Who did it?** No attribution, no claimed group and, as far as the Commission knows, no ransom demand.
- **Which services were hit?** Only Sysper and MyPMO are consistently named; translation systems and others vary by source.

Expect the answer on staff data to come last, because it depends on forensic work that CERT-EU and the EDPS are still doing.

## The bottom line

The European Commission cyberattack shows that a free AI pentesting framework can force one of the world's largest administrations to pull staff systems offline. The tool did not need new techniques; it needed exposed services and time. Shrink what you expose, fix the small findings, and decide in advance who can pull the plug.

## Sources

- [Help Net Security: European Commission confirms AI-generated cyberattack disrupted its systems](https://www.helpnetsecurity.com/2026/11/20/european-commission-ai-generated-cyberattack-publicly-available-tool/)
- [SecurityWeek: European Commission Confirms AI-Assisted Cyberattack Disrupted Services](https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/)
- [RTE: AI tools used in cyberattack on European Commission](https://www.rte.ie/news/technology/2026/1119/1599850-eu-cyberattack/)
- [Brussels Signal: European Commission confirms AI-driven cyberattack weeks after detecting it](https://brusselssignal.eu/2026/11/european-commission-confirms-ai-driven-cyberattack-weeks-after-detecting-it/)
- [Cloud Security Alliance: AI-Tool Attack on the European Commission, Lessons for Defenders](https://labs.cloudsecurityalliance.org/research/csa-research-note-european-commission-ai-cyberattack-2026112/)
- [CERT-EU: From Penetration Testing to Cyber Threat, Beware of ARTEX](https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex)
- [Investing.com via Yahoo News: European Commission confirms October cyberattack powered by AI tool](https://www.yahoo.com/news/world/articles/european-commission-confirms-october-cyberattack-180920161.html)
- [The Record: Microsoft says China's Salt Typhoon hackers are using Artex](https://therecord.media/microsoft-china-salt-typhoon-using-artex-ai-tool)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
