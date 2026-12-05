---
title: "FBI Countershift: 6 Shifts, 6 Fixes for AI-Speed Attacks"
short_title: "FBI Countershift"
description: "FBI Countershift is a 90-day campaign launched 30 November 2026 that names six attack shifts, from ARTEX-speed intrusions to fake hires, and one fix for each."
date: 2026-12-05
order: 294
image: /assets/images/experimental/fbi-countershift-six-shifts-ai-attacks.png
image_alt: "Social card for the FBI Countershift campaign and its six shifts against AI-speed attacks"
tags: [FBI Countershift, ARTEX, Winter SHIELD, AI-enabled attacks, machine identities, cyber resilience, threat intelligence]
tldr:
  - "FBI Countershift is a national cyber defence and resilience campaign the FBI launched on 30 November 2026. It runs for about 90 days and builds on Operation Winter SHIELD."
  - "It names six shifts in how attackers operate and pairs each with one countershift: defend at machine speed, secure machine identities, secure trusted software, secure and harness SI, verify who gets access, and operate through disruption."
  - "The trigger is speed. The FBI says some ARTEX intrusions went from targeting to privileged access in under three hours, and the campaign's first focus is defending at machine speed."
  - "The page gives one line of advice per shift and no indicators. The detail will arrive as guidance and self-checks during the campaign, so teams should map the six areas to their own controls now."
faq:
  - q: "What is FBI Countershift?"
    a: "Countershift is an FBI-led national cyber defence and resilience campaign launched on 30 November 2026. It identifies six shifts in the threat landscape and six actions organisations can take to counter them, and it builds on the earlier Operation Winter SHIELD."
  - q: "How long does the FBI Countershift campaign last?"
    a: "Cybersecurity Dive, CyberScoop and Unite.AI describe it as a 90-day campaign. Beinsure, citing Axios, says it runs through 1 March 2027 and involves all 55 FBI field offices; the FBI page itself gives no end date."
  - q: "What are the six Countershift actions?"
    a: "Defend at machine speed, secure machine identities, secure the software you trust, secure and harness SI, verify who gets access, and operate through disruption. Each answers a specific attacker shift named on the FBI's campaign page."
  - q: "Why does the FBI say SI instead of AI?"
    a: "FBI pages note that, per a 29 September 2026 executive order, artificial intelligence is now called super intelligence (SI). The Countershift page uses SI throughout, so 'secure and harness SI' simply means secure and use AI tools."
  - q: "How is Countershift related to ARTEX?"
    a: "Countershift follows the FBI's 13 November 2026 threat overview of ARTEX, an open-source AI penetration testing framework that attackers abused. The FBI says some ARTEX intrusions reached privileged access in under three hours, which is why the first countershift is defending at machine speed."
  - q: "What is the difference between Winter SHIELD and Countershift?"
    a: "Winter SHIELD lists the FBI's 10 most impactful resilience actions, such as phishing-resistant MFA and offline backups. Countershift sits on top of that baseline and targets six newer attacker shifts, including stolen machine credentials, poisoned updates, fake hires and AI tools connected without controls."
  - q: "How do I report an intrusion under Countershift?"
    a: "The FBI asks organisations to contact their local FBI field office or report at the Internet Crime Complaint Center (IC3). The FBI investigates and warns others but does not restore systems or data, so your own recovery plan still matters."
---

The FBI says some attackers now go from picking a target to holding privileged access in under three hours. Its answer, launched on 30 November 2026, is a 90-day campaign called Countershift that tells organisations to stop defending at human speed.

In short: FBI Countershift is a national cyber defence and resilience campaign that names six shifts in how attackers operate and gives one countermeasure for each, from securing machine identities to verifying remote hires. It was first announced on Monday 30 November 2026 on the FBI's campaign page and in a launch video, and reported on 30 November by Beinsure and Unite.AI and on 1 December by Cybersecurity Dive and CyberScoop. It builds on the FBI's earlier Operation Winter SHIELD and follows the bureau's November warning about the ARTEX AI attack framework.

* TOC
{:toc}

## What is FBI Countershift?

FBI Countershift is an FBI-led national cyber defence and resilience initiative. The FBI's campaign page says it identifies six shifts in the threat landscape and six corresponding actions, and that it draws on FBI investigations plus input from government and industry partners.

The tagline on the page is "Deny the advantage". The stated goal is to help organisations strengthen their defences and keep essential services running during a cyber incident.

### Who announced it?

Brett Leatherman of the FBI's cyber organisation introduced the campaign in a video released on launch day. Sources give him different titles: Cybersecurity Dive calls him operations director of the FBI's Cyber Branch, while CyberScoop and the FBI's own Winter SHIELD page call him assistant director of the Cyber Division.

### How long does it run?

Cybersecurity Dive, CyberScoop and Unite.AI all describe a 90-day campaign. Beinsure, citing Axios, says it runs through 1 March 2027 and involves all 55 FBI field offices. The FBI page itself does not give an end date, so treat the exact end as reported, not confirmed.

<figure>
  <img src="/assets/images/experimental/fbi-countershift-six-shifts-ai-attacks-key-numbers.svg" alt="Four headline figures: six shifts, 90 days, under three hours to privileged access, ten Winter SHIELD actions." width="1200" height="675" loading="lazy">
  <figcaption>Countershift is short and focused: six shifts over roughly 90 days, built on Winter SHIELD's ten actions. Data: FBI, Cybersecurity Dive, CyberScoop.</figcaption>
</figure>

## Why did the FBI launch Countershift now?

The short answer is ARTEX. On 13 November 2026 the FBI published a threat overview of ARTEX, an open-source autonomous penetration testing framework driven by large language models (LLMs). An LLM is the kind of AI model behind chatbots; ARTEX uses several AI agents that plan an attack and run ordinary security tools to carry it out.

According to the coverage of that warning, attackers have used ARTEX since at least August 2026, and some intrusions went from targeting to privileged access in less than three hours. CyberScoop adds a useful caveat: the announcement did not say how common that timetable was.

### What ARTEX did before Countershift

IBTimes UK, summarising the FBI advisory, lists the sectors hit as financial services, government, technology, defence, energy, healthcare, manufacturing, telecommunications and legal services. It reports a South Korean financial campaign that exposed personal data of about 67,000 people, and sign-in attempts against more than 2,250 downstream tenants after a ConnectWise Cloud Backup compromise. It stresses that the 2,250 figure counts attempts, not confirmed breaches.

The developer removed the original GitHub repository on 8 October 2026, but forks, archived copies and a commercial ARTEX PRO edition remain. CyberScoop says recent breaches at the CIA, the Treasury Department and the College Board have been linked to ARTEX use. We covered the [CIA breach linked to ARTEX](/experimental/cia-breach-artex-ai-tool-us-intelligence/) and [CISA's alert naming five agentic offensive frameworks](/experimental/agentic-offensive-frameworks-cisa-alert/) separately.

### The responder shortage

Cybersecurity Dive reports a second pressure: incident responders are stretched. Charles Carmakal of Mandiant Consulting told the outlet that incident response volume has spiked and is straining capacity. A campaign that pushes organisations to prepare before they need help is partly a response to that bottleneck.

## What are the six shifts and countershifts?

The FBI page pairs each attacker shift with one countershift and one line of advice. The table below paraphrases each pair from the FBI's campaign page.

| # | The shift (what attackers do) | The countershift | FBI advice in brief |
|---|---|---|---|
| 1 | Use automated tools to break in faster | Defend at machine speed | Decide in advance who can act, confirm every affected system is protected after a warning, cut access when an account is taken over |
| 2 | Steal passwords and keys built into software and services | Secure machine identities | Know what each key can reach and how to shut it off |
| 3 | Hide malicious code in updates from trusted companies | Secure the software you trust | Check updates before installing, be ready to remove a bad one fast |
| 4 | Organisations connect SI tools faster than they secure them | Secure and harness SI | Use SI for defence, limit what it can do, require human approval for important decisions |
| 5 | Pose as job applicants, employees or vendors to get real accounts | Verify who gets access | Confirm identity before granting access, including in hiring and account recovery |
| 6 | Attacks or outages disable the systems needed to recover | Operate through disruption | Plan to keep essential services running, check systems are safe before bringing them back |

<figure>
  <img src="/assets/images/experimental/fbi-countershift-six-shifts-ai-attacks-six-countershifts.svg" alt="Six numbered boxes listing the FBI Countershift actions, from machine-speed defence to operating through disruption." width="1200" height="675" loading="lazy">
  <figcaption>Each countershift answers one attacker shift; together they cover speed, credentials, supply chain, AI, identity and recovery. Data: FBI Countershift campaign page.</figcaption>
</figure>

### What does "SI" mean?

SI stands for super intelligence. The FBI's Winter SHIELD page notes that, per a 29 September 2026 executive order, artificial intelligence is now known as super intelligence. In practice "secure and harness SI" means: secure the AI tools you connect to your systems, and use them for defence.

## Shift by shift: what each countershift means in practice

The FBI page is brief. The sections below explain what each countershift asks for in plain terms, staying inside what the FBI and the coverage actually say.

### 1. Defend at machine speed

This is the campaign's first focus, according to Cybersecurity Dive. Beinsure frames it as deciding which defences activate automatically and setting clear approval rules for actions that could interrupt essential services.

The point is simple. If an AI-driven intrusion can reach admin rights in under three hours, a response that waits for a Monday meeting is too slow. Decisions about who may isolate a server or disable an account have to be made before the incident.

<figure>
  <img src="/assets/images/experimental/fbi-countershift-six-shifts-ai-attacks-machine-speed.svg" alt="Four-step checklist for defending at machine speed: name who acts, set automatic blocks, confirm coverage, cut access." width="1200" height="675" loading="lazy">
  <figcaption>Machine-speed defence is mostly decided in advance: authority, automation, coverage checks and fast access removal. Data: FBI Countershift campaign page.</figcaption>
</figure>

### 2. Secure machine identities

A machine identity is a credential used by software rather than a person: an API key, a service account password, an OAuth client secret or a cloud access key. Beinsure notes that compromised application credentials let attackers bypass employee accounts entirely, which also bypasses the MFA those accounts have. Our piece on the [Key Eater attack on Entra ID app credentials](/experimental/key-eater-entra-id-app-credentials-msp-attack/) shows how this plays out.

### 3. Secure the software you trust

This is the supply-chain shift: malicious code inside updates from vendors you already trust. Leatherman told viewers that attackers are getting in through trusted suppliers, according to Cybersecurity Dive. The countershift is two-sided: verify updates before rollout, and have a tested way to pull one back quickly.

### 4. Secure and harness SI

The FBI's shift statement is pointed: organisations are connecting AI tools to systems and data faster than they put controls around them. The fix has three parts: use AI for defence, limit what AI tools are allowed to do, and keep a person's approval on important decisions.

### 5. Verify who gets access

Attackers pose as job applicants, employees or vendors to obtain real accounts, the FBI says, increasingly with help from AI tools. Remote hiring and account recovery are the two doors named. Help desk resets and onboarding are where identity proofing most often breaks down.

### 6. Operate through disruption

The last shift covers attacks or outages that take out the very systems you need to recover, such as backups or identity services. The FBI asks organisations to plan how essential services keep running, and to confirm systems are clean before restoring them.

## How does Countershift compare with Winter SHIELD?

Countershift explicitly builds on Operation Winter SHIELD (Securing Homeland Infrastructure by Enhancing Layered Defense). Winter SHIELD distils what the FBI calls its 10 most impactful resilience actions for IT and operational technology (OT) environments. The FBI's Winter SHIELD roundtable video is dated 6 March 2026.

| | Operation Winter SHIELD | Countershift |
|---|---|---|
| Format | 10 baseline actions | 6 shifts, 6 countershifts |
| Focus | Resilience basics across IT and OT | Newer attacker shifts, led by AI-driven speed |
| Examples | Phishing-resistant MFA, risk-based patching, retire end-of-life tech, offline immutable backups, protect logs, reduce admin privileges, exercise the IR plan | Machine-speed response, machine identities, trusted updates, AI tool controls, identity proofing, operating through outages |
| Timing | 2026 campaign (roundtable video dated 6 March) | Launched 30 November 2026, about 90 days |
| Reporting path | Partner with local field office | Local field office or IC3 |

Read them as layers. Winter SHIELD is the floor; Countershift assumes you have it and adds the controls that fail first when attackers automate. CyberScoop describes Winter SHIELD as focused on Chinese threats, while the FBI page frames it as general resilience; the sources differ on that point.

<figure>
  <img src="/assets/images/experimental/fbi-countershift-six-shifts-ai-attacks-timeline.svg" alt="Timeline from Winter SHIELD in March 2026 through the ARTEX warning to the Countershift launch and reported end." width="1200" height="675" loading="lazy">
  <figcaption>Countershift arrived 17 days after the FBI's ARTEX warning and builds on the earlier Winter SHIELD baseline. Data: FBI, Unite.AI, Beinsure citing Axios.</figcaption>
</figure>

## Who should act on Countershift?

The campaign targets businesses, financial institutions, utilities and government agencies, according to Beinsure, which also says it is open to organisations of different sizes. Ben Bernstein of Huntress told Cybersecurity Dive that larger enterprises, utilities and MSPs can build relationships with field offices, but small businesses increasingly bear the brunt of attacks, and he urged the FBI to reach them.

You are most exposed if any of these are true:

- Internet-facing apps, supplier portals or cloud consoles that an automated tool could scan in minutes.
- Long-lived API keys or service account credentials with broad reach and no owner.
- Updates that deploy automatically to every endpoint with no staging ring.
- AI assistants or agents connected to email, code, tickets or production data with write access.
- Remote hiring or self-service account recovery that relies on a video call or knowledge questions.
- Backups or identity systems that sit in the same blast radius as production.

## How do you detect the attacks Countershift targets?

The Countershift page publishes no indicators or ATT&CK mappings. Detection guidance has to come from the shift descriptions plus the FBI's ARTEX advisory, which IBTimes summarises as: monitor unusual sign-ins, credential changes and new admin privileges, limit high-impact API requests, preserve logs and investigate automated activity.

### Log sources to prioritise

- Identity provider sign-in and audit logs, including service principal and workload identity sign-ins.
- Cloud control plane logs for new access keys, key use from new locations and role changes.
- Software deployment and update logs, to tie a suspicious process back to the update that delivered it.
- AI tool and agent logs: which connectors, scopes and actions each tool used.
- Help desk ticketing for password, MFA and device resets.
- Backup and recovery system admin logs, which attackers target early.

### Behaviours worth alerting on

- Bursts of requests or logins with machine-regular timing, followed by a privilege change.
- A machine credential used from a new IP, region or user agent.
- Consent grants or new secrets added to existing applications.
- MFA or password resets for privileged users shortly after a help desk call.
- Deletion or modification of backups, snapshots or retention policies.

For ARTEX-specific hunting queries, see our [Microsoft ARTEX hunting guide](/experimental/artex-detection-microsoft-hunting-guide/).

## What should defenders do first?

A prioritised list, mapped to the six countershifts:

1. **Write down emergency authority.** Name who can isolate hosts, disable accounts and revoke keys without further approval, and pre-approve the automatic blocks you trust.
2. **Inventory machine identities.** List API keys, service accounts and app secrets, their owners and what they can reach. Rotate anything with no owner, and test that you can revoke each one.
3. **Stage updates.** Put a pilot ring in front of broad rollout for critical software, and document how to roll back a bad update across the fleet.
4. **Restrict AI tool permissions.** Give AI assistants and agents read-only or narrowly scoped access, and require human approval for actions that change data, money or access.
5. **Harden identity proofing.** Add out-of-band verification to remote hiring, vendor onboarding and help desk resets for privileged accounts.
6. **Isolate recovery.** Keep offline, immutable backups and a recovery path that does not depend on the production identity system, and rehearse it.
7. **Pre-register with the FBI.** Identify your local field office contact before an incident. Report intrusions there or at IC3; the FBI notes it investigates but does not restore systems or data.

## What is still unclear?

- **The end date and scale.** Only Beinsure, citing Axios, gives 1 March 2027 and 55 field offices. The FBI page states neither.
- **The detail.** Each countershift is one line today. The FBI says practical guidance and self-checks will follow during the campaign, so the depth is still to come.
- **Who it reaches.** Huntress's concern about small businesses is unanswered so far.
- **How common three-hour intrusions are.** CyberScoop notes the FBI did not say how often that timetable occurred.
- **Leatherman's title.** Sources describe his role differently, which matters only for citation.

## The bottom line

FBI Countershift turns the ARTEX warning into a defensive agenda: six attacker shifts, six fixes, about 90 days. None of the fixes is exotic; what changes is the deadline, because decisions that used to wait for a meeting now have to be made before an AI-driven intrusion starts. Map the six countershifts to your own controls this month, then fill the gaps as the FBI's guidance arrives.

## Sources

- FBI, [Countershift: National Cyber Defense and Resilience Campaign](https://www.fbi.gov/investigate/cyber/countershift), launched 30 November 2026
- FBI, [Operation Winter SHIELD](https://www.fbi.gov/investigate/cyber/wintershield)
- Cybersecurity Dive, [FBI rolls out Countershift program in response to surge in AI-enabled attacks](https://cybersecuritydive.com/news/fbi-countershift-program-surge-ai-enabled-attacks/875996), 1 December 2026
- CyberScoop, [FBI's Countershift cyber campaign focuses on thwarting attackers' use of AI tools](https://cyberscoop.com/fbi-countershift-cyber-campaign-artex-ai/), 1 December 2026
- Beinsure, [FBI launches Countershift to strengthen defenses against AI cyberattacks](https://beinsure.com/news/fbi-launches-defenses-against-ai-cyberattacks/), 30 November 2026
- Unite.AI, [FBI Launches Countershift to Defend Against Automated Intrusions](https://www.unite.ai/?p=540756), 30 November 2026
- IBTimes UK, [FBI Warns Hackers Are Using AI to Automate Attacks on Banks, Hospitals and Government Systems](https://www.ibtimes.co.uk/fbi-warns-ai-artex-cyberattacks-1833001), 18 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
