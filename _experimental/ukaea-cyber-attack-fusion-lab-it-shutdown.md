---
title: "UKAEA Cyber Attack: Fusion Lab Staff Cut Off From IT"
short_title: "UKAEA Cyber Attack"
description: "UKAEA cyber attack: a week after blocking Microsoft 365, Britain's fusion lab stopped all staff IT access on 15 December. What is known and what to check."
date: 2026-12-15
order: 421
image: /assets/images/experimental/ukaea-cyber-attack-fusion-lab-it-shutdown.png
image_alt: "UKAEA cyber attack social card showing the fusion lab IT shutdown of December 2026"
tags: [UKAEA, UK Atomic Energy Authority, cyberattack, Microsoft 365, NCSC, public sector breach, incident response]
tldr:
  - "The UK Atomic Energy Authority (UKAEA), Britain's national fusion laboratory, has been in a cyber incident since Wednesday 9 December 2026. A staff memo first reported by The Times said Microsoft 365 had been blocked for everyone."
  - "UKAEA confirmed the incident on 10 December, said it was contained on 12 December, and on 15 December said it had stopped user access to IT systems on expert advice while recovery continues."
  - "UKAEA says all operational sites remain safe and secure. It has not named the attacker, the entry point, or whether any data was taken."
  - "The incident began on the same day the NCSC warned of active exploitation of the .NET Framework flaw CVE-2026-142748 (NemesIIS). No official source links the two."
faq:
  - q: "What happened in the UKAEA cyber attack?"
    a: "The UK Atomic Energy Authority suffered a cyber incident that began on Wednesday 9 December 2026, according to a staff memo reported by The Times. It blocked Microsoft 365, later stopped user access to its IT systems, and is working with the National Cyber Security Centre on recovery."
  - q: "Is the UKAEA cyber attack contained?"
    a: "UKAEA said on 12 December 2026 that the incident is contained. Its 15 December update says recovery has been under way since 11 December and that user access to IT systems has been stopped, so normal working had not resumed by that date."
  - q: "Who hacked the UK Atomic Energy Authority?"
    a: "Nobody has been named. UKAEA and the NCSC have not attributed the incident to any state or criminal group, and no group had publicly claimed it in the sources reviewed."
  - q: "Was any nuclear material or reactor at risk in the UKAEA incident?"
    a: "UKAEA says all its operational sites and activity remain safe and secure. It is a fusion research body, and IBTimes reports it has no role in Britain's nuclear weapons programme or in running the electricity grid."
  - q: "Was data stolen from UKAEA?"
    a: "UKAEA has not said. As of 15 December 2026, no source reports confirmed data theft, and the authority has not disclosed whether any data was accessed or copied."
  - q: "Is the UKAEA incident linked to the NemesIIS .NET vulnerability?"
    a: "That is not confirmed. The NCSC warned about active exploitation of CVE-2026-142748 on 9 December, the day the incident began, but neither UKAEA nor the NCSC has connected the two, and UKAEA's notices name no vulnerability."
  - q: "What is the UK Atomic Energy Authority?"
    a: "UKAEA describes itself as the UK's national fusion laboratory. It runs research at Culham in Oxfordshire and has sites at West Burton, South Yorkshire and Cumbria, including the MAST Upgrade spherical tokamak and the STEP fusion programme."
  - q: "What should organisations learn from the UKAEA incident?"
    a: "Have a way to keep working when your Microsoft 365 tenant is switched off, patch internet-facing .NET Framework servers quickly, and practise cutting user access to IT without losing control of safety-critical operations."
---

Britain's fusion research agency has spent a week working without email. The UKAEA cyber attack began on Wednesday 9 December 2026, when a staff memo said Microsoft 365 had been blocked for every employee, and on 15 December the agency went further: it stopped user access to its IT systems altogether.

In short: the UKAEA cyber attack is a confirmed but still unexplained intrusion into the IT of the UK Atomic Energy Authority (UKAEA), the national fusion laboratory, which forced it to shut Microsoft services, call in the National Cyber Security Centre (NCSC) and move staff to face-to-face working. It was first reported by The Times from leaked internal documents and confirmed in UKAEA's own notice on 10 December 2026. The agency says its sites are safe. It has not said who did it, how they got in, or what was taken.

* TOC
{:toc}

## What is the UKAEA cyber attack?

The UKAEA cyber attack is a cyber incident affecting the corporate IT of the UK Atomic Energy Authority. UKAEA's first public notice, dated 10 December 2026, says only that it "is currently experiencing a cyber incident" and that it closed some Microsoft services as a precaution.

The internal picture was sharper. A memo reported by The Times, and repeated by The Independent and the Express, said the authority had blocked Microsoft 365 services after an incident on Wednesday and that all staff would lose access to them. The Financial Times reported, as cited by UK Fact Check, that staff still could not use email or Teams on Saturday 12 December.

### Who is the UK Atomic Energy Authority?

UKAEA calls itself "the UK's national fusion laboratory". It is sponsored by the Department for Energy Security and Net Zero, and it is headquartered at Culham in Oxfordshire, with further sites at West Burton, South Yorkshire and Cumbria.

Its best-known machines are MAST Upgrade, which UKAEA describes as the world's largest operational spherical tokamak, and the former JET reactor, now in decommissioning. It also leads STEP (Spherical Tokamak for Energy Production), the UK's prototype fusion power plant programme. IBTimes puts the workforce at about 2,600 people; UKAEA's own pages we read give no figure.

### Is this a nuclear safety incident?

No source suggests so. UKAEA's notice says all its operational sites and activity "remain safe and secure". IBTimes reports that UKAEA has no role in Britain's nuclear weapons programme or in operating the current electricity grid. According to the Times memo, as reported by IBTimes, MAST Upgrade was not affected and was already offline for engineering work.

The disruption is to office IT: email, Teams, documents and the business systems that run on them. For a research body, that still hurts. IBTimes reports that external meetings at Culham were cancelled.

## Timeline: from a memo to a full IT shutdown

The sequence below combines UKAEA's own notices with press reports of the internal memo. Where the date comes only from the press, it is marked as such.

<figure>
  <img src="/assets/images/experimental/ukaea-cyber-attack-fusion-lab-it-shutdown-timeline.svg" alt="Timeline of the UKAEA cyber attack from the 8 December patch to the 15 December IT shutdown" width="1200" height="675" loading="lazy">
  <figcaption>The incident started on the day the NCSC warned of an exploited .NET flaw and had escalated to a full user IT shutdown six days later. Data: UKAEA notices, NCSC, The Times via The Independent.</figcaption>
</figure>

| Date (2026) | Event | Source |
|---|---|---|
| 8 Dec | Microsoft ships .NET Framework fix for CVE-2026-142748 | Coverage of Microsoft's December update |
| Wed 9 Dec | NCSC alert on active exploitation of CVE-2026-142748 | NCSC |
| Wed 9 Dec | Incident begins; memo says Microsoft 365 blocked for all staff | The Times, via The Independent and Express |
| Thu 10 Dec | UKAEA notice: "experiencing a cyber incident", some Microsoft services closed | UKAEA |
| Fri 11 Dec | Recovery work starts | UKAEA (15 Dec update) |
| Sat 12 Dec | "The incident is contained"; NCSC confirms it is working with UKAEA | UKAEA, Al Jazeera |
| Mon 14 Dec | Reported that precautions could last until at least 18 December | BreachNews, citing the BBC |
| Tue 15 Dec | UKAEA says it has stopped user access to IT systems | UKAEA |

### When was it first reported?

The first report came from The Times, which obtained internal documents including the staff memo. UKAEA's own first notice followed on Thursday 10 December. Sources disagree slightly on the day of that notice: UK Fact Check and BreachNews say Thursday, while the Express version on AOL says it appeared on Friday. UKAEA's news page lists it under 10 December.

## What do we actually know about the intrusion?

Very little beyond the response. UKAEA's four public notices describe what it did, not what happened to it.

### What UKAEA has said

- 10 December: it is experiencing a cyber incident, has closed some Microsoft services as a precaution, and is "working closely with the National Cyber Security Centre and external experts".
- 12 December: "The incident is contained." Recovery is part of a "carefully managed, phased return to normal operations", and staff should keep in regular contact with line managers.
- 15 December: recovery has been under way since Friday 11 December. UKAEA has "stopped user access to IT systems" in line with expert advice and best practice. Some individuals can use a protected IT system, and staff are encouraged to hold face-to-face meetings and use non-IT procedures at its sites.

<figure>
  <img src="/assets/images/experimental/ukaea-cyber-attack-fusion-lab-it-shutdown-response-stages.svg" alt="Six stages of the UKAEA response, from blocking Microsoft 365 to stopping user IT access" width="1200" height="675" loading="lazy">
  <figcaption>Each public update widened the shutdown rather than narrowing it, which usually means responders are still rebuilding trust in the environment. Data: UKAEA notices and staff memo via The Times.</figcaption>
</figure>

### What the 15 December update tells defenders

Saying an incident is "contained" and then cutting every user off three days later looks contradictory, but it is a familiar pattern. Containment means the attacker's access has been stopped or boxed in. Recovery means rebuilding identity, endpoints and cloud tenants to a state the responders trust.

Stopping user access while a small "protected IT system" stays up suggests a clean-room approach: a minimal, newly built environment for essential work while the main estate is checked or rebuilt. UKAEA has not described its method, so this is an inference from its wording, not a fact it has stated.

### What UKAEA has not said

UKAEA has not disclosed the cause, the entry point, which Microsoft services were closed, whether data was accessed or copied, or whether ransomware was involved. Help Net Security noted the same gaps on 14 December.

On attribution, BreachNews reports that The Sunday Times, as cited by the Guardian, quoted UKAEA saying there was no evidence of involvement by a hostile state or criminal network. UK Fact Check attributes the line to different coverage, and we could not find it in UKAEA's own notices. Treat it as an early, second-hand assessment.

<figure>
  <img src="/assets/images/experimental/ukaea-cyber-attack-fusion-lab-it-shutdown-key-numbers.svg" alt="Key figures of the UKAEA incident: four sites, about 2,600 staff, seven days, no attacker named" width="1200" height="675" loading="lazy">
  <figcaption>A week in, the only hard numbers are about the disruption, not the attack. Data: UKAEA, IBTimes (staff figure), NCSC.</figcaption>
</figure>

## Is the UKAEA incident linked to the NemesIIS .NET flaw?

Nobody has said so officially. The timing is why the question comes up.

On Wednesday 9 December, the same day the UKAEA incident began, the NCSC published an alert titled "Active exploitation of vulnerability affecting Microsoft .NET Framework ASP.NET". It covers CVE-2026-142748, a code injection flaw that the NCSC says may let an unauthenticated attacker run code remotely. The bug is better known as NemesIIS.

### What is CVE-2026-142748 (NemesIIS)?

CVE-2026-142748 is a code injection vulnerability in classic .NET Framework ASP.NET. Code injection means an attacker can get their own code compiled and run by the application. Per the NCSC, affected versions are .NET Framework 3.5, 4.6.2, 4.7, 4.7.1, 4.7.2, 4.8 and 4.8.1, where the vulnerable ASP.NET functionality is used. Computing reports that Microsoft says .NET 5 and later and .NET Core are not affected.

Exploitation was fast. Computing reports that Huntress saw attempts against more than 1,579 servers across 1,437 organisations at the time of writing. Other outlets attribute different counts to Huntress, from 532 to more than 3,000 servers, so the true scale is unclear. Our earlier pieces cover [how NemesIIS exploitation unfolded in its first two days](/experimental/nemesiis-exploitation-cve-2026-142748-attacks/) and [the self-spreading NemesIIS worm ESET found](/experimental/nemesiis-worm-autohunt-eset/).

### Why the link is still only a lead

Help Net Security points out that UKAEA's statements do not mention the vulnerability, and that UKAEA has not said whether the two are connected. BreachNews says leaked documents reportedly tie the incident to a Microsoft flaw, but the NCSC alert itself does not mention UKAEA.

Two facts cut the other way. Microsoft 365 is a cloud service, and blocking it is a common response to stolen credentials or a compromised identity, not only to a hacked on-premises web server. And many organisations shut down Microsoft services after an intrusion regardless of how it started, because email and Teams are where attackers look next.

## Who else was hit in Britain this month?

UKAEA is one of several UK incidents in December 2026. Al Jazeera, in its UKAEA report, also listed Gumtree, which said some data was copied; Jet2, where about 75,000 customers' personal data was exposed through payment firm APEXX; and Whitbread, owner of Premier Inn, which reported unauthorised access to guest booking information. Earlier this week we covered the [AJ Bell cyber attack](/experimental/aj-bell-cyber-attack-customer-data/), the second UK investment platform hit in five days.

The backdrop is political. Al Jazeera reports that security minister Dan Jarvis warned on Wednesday 9 December of a "national reckoning" on cyber security, as the National Cyber Action Plan was launched, and that the NCSC said £200 million is committed to it. Help Net Security reports that NCSC chief Richard Horne has warned of an unprecedented rise in cyber incidents.

## How does it compare with other government incidents?

The closest recent parallel is France. On the night of 9 to 10 December, an attacker entered the IT system of the French Treasury (DG Trésor) through a recent critical Microsoft flaw that the ministry has not named. We covered it in [the French Treasury cyberattack](/experimental/french-treasury-cyberattack-dg-tresor-microsoft-flaw/).

| Incident | Disclosed | Stated cause | Data theft confirmed? | Attribution |
|---|---|---|---|---|
| UKAEA, UK fusion lab | 10 Dec 2026 | None given | Not disclosed | None |
| DG Trésor, French Treasury | 11 Dec 2026 | Recent critical Microsoft flaw, unnamed | No | None |
| US Cyber Command | 11 Dec 2026 | Unauthorised activity in an unclassified development environment | Not disclosed | None official |
| Sellafield, UK nuclear site | Dec 2023 | Alleged hacking by Russia- and China-linked groups | Government and ONR said they saw no evidence | Disputed |

The pattern across the December cases is the same: an announcement, services taken offline, and almost no technical detail. Our article on [hackers inside US Cyber Command](/experimental/cyber-command-hacked-pentagon-software-offline/) shows the same gap between what officials confirm and what the press reports.

## Who is affected and how do you check exposure?

### UKAEA staff, partners and suppliers

Staff are the most affected group: no normal email, Teams or IT, with work moved to face-to-face and paper processes. Partners and suppliers should expect delays and should be wary of any email claiming to come from UKAEA while its mail system is down. A message from a UKAEA address during the outage deserves a phone call to a known number before anyone acts on it.

### Organisations running .NET Framework web applications

If you run internet-facing IIS with classic ASP.NET, check your exposure to CVE-2026-142748 whatever the UKAEA root cause turns out to be:

- List every server running .NET Framework 3.5 or 4.6.2 to 4.8.1 with ASP.NET enabled.
- Confirm the December 2026 .NET Framework security update is installed and the server has been restarted.
- Include third-party products built on the ASP.NET runtime, which the NCSC calls out as affected.

## How do you detect an intrusion like this?

UKAEA has published no indicators of compromise, so detection has to start from the likely paths: an exploited web server or a compromised Microsoft 365 identity.

### Web servers

- IIS logs: unusual POST requests to ASP.NET pages that do not normally receive them, in the window from 8 December onwards.
- Endpoint telemetry: the IIS worker process `w3wp.exe` starting `csc.exe`, `cmd.exe` or `powershell.exe`, or writing new files into web or ASP.NET temporary directories.
- New `.aspx` or `.ashx` files in web roots that no deployment created.

### Microsoft 365 and Entra ID

- Sign-in logs: new countries, new device registrations, and impossible travel for staff and admin accounts.
- Audit logs: new inbox rules, new app consents or OAuth grants, and mailbox access by service principals.
- Admin changes: new global administrators or conditional access changes made outside change windows.

### MITRE ATT&CK techniques to map

Because UKAEA has published no technical detail, these are the techniques to hunt for on the two likely paths, not techniques observed in this incident:

| Technique | ID | Where to look |
|---|---|---|
| Exploit Public-Facing Application | T1190 | IIS logs, WAF logs |
| Server Software Component: Web Shell | T1505.003 | Web roots, w3wp.exe child processes |
| Valid Accounts: Cloud Accounts | T1078.004 | Entra ID sign-in logs |
| Email Collection | T1114 | Mailbox audit logs |

## What should defenders do now?

The NCSC alert gives the order of work for CVE-2026-142748. The rest of this list comes from the shape of the UKAEA response.

<figure>
  <img src="/assets/images/experimental/ukaea-cyber-attack-fusion-lab-it-shutdown-ncsc-actions.svg" alt="Four NCSC priority actions for the .NET Framework flaw CVE-2026-142748" width="1200" height="675" loading="lazy">
  <figcaption>The NCSC's advice puts isolating exposed servers ahead of patching them, because exploitation was already under way. Data: NCSC alert, 9 December 2026.</figcaption>
</figure>

1. Read Microsoft's advisory for CVE-2026-142748 in full, as the NCSC asks.
2. Isolate affected internet-facing systems and replace them with fully updated ones, or disable the affected components or restrict access to your own IP ranges until patched.
3. Install the latest .NET Framework updates and restart.
4. Hunt for compromise from 8 December onwards, and in the UK report any compromise through gov.uk/report-cyber.
5. Plan for life without Microsoft 365: an out-of-band contact list, a fallback chat channel and printed procedures for critical work.
6. Build and test a clean-room environment for a small group of essential users, so a full user lockout does not stop the organisation.
7. Rehearse the communication: who tells staff, partners and the public, and how they verify that messages are genuine.

## What this incident is not

It is not a reactor or fusion safety event: UKAEA says its sites and activity are safe and secure. It is not, on current evidence, a confirmed data breach. And it is not confirmed as a NemesIIS case. Headlines calling UKAEA "hacked" go further than the agency, which has only said "cyber incident".

## Open questions

- How did the attacker get in, and was it through CVE-2026-142748, another flaw, or stolen credentials?
- Was any research, personal or supplier data accessed or copied?
- Why did UKAEA move from "contained" on 12 December to stopping all user access on 15 December?
- When will normal IT return? BreachNews, citing the BBC, reported precautions could last until at least 18 December.
- Is ransomware involved, and will any group claim the attack?

## The bottom line

The UKAEA cyber attack is a week-old incident with a clear response and almost no explanation. Britain's fusion lab has gone from blocking Microsoft 365 to cutting all users off IT, while saying its sites are safe and naming neither cause nor culprit. Until it says more, the useful lesson is operational: patch .NET Framework servers now, and make sure your organisation can keep working the day your own tenant goes dark.

## Sources

- [UKAEA: news and incident notices of 10, 12 and 15 December 2026](https://ukaea.org/news/)
- [NCSC: Active exploitation of vulnerability affecting Microsoft .NET Framework ASP.NET](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)
- [Help Net Security: Cyber incident disrupts Microsoft services at UK's nuclear fusion research agency](https://www.helpnetsecurity.com/2026/12/14/uk-atomic-energy-authority-cyber-incident-microsoft-services/)
- [Al Jazeera: UK Atomic Energy Authority hit by cybersecurity incident](https://www.aljazeera.com/news/2026/12/12/uk-atomic-energy-authority-hit-by-cybersecurity-incident)
- [The Independent via Yahoo News: Britain's nuclear agency suffers breach in cybersecurity incident](https://uk.news.yahoo.com/britain-nuclear-agency-latest-suffer-130615831.html)
- [Express via AOL: UK's nuclear agency rocked by major cyber breach](https://www.aol.co.uk/articles/uks-nuclear-agency-rocked-major-173200000.html)
- [UK Fact Check: UK Atomic Energy Authority latest to be hit with cybersecurity incident](https://www.ukfactcheck.com/article/648/uk-atomic-energy-authority-latest-to-be-hit-with-cybersecurity-incident)
- [BreachNews: UKAEA confirms cyber incident, Microsoft services shut](https://breachnews.com/cyber-attacks/ukaea-cyber-incident-microsoft-services-shut-down/)
- [IBTimes: UK nuclear research agency hacked as wave of cyberattacks hits Britain](https://www.ibtimes.sg/A000PLt)
- [Computing: Companies told to take immediate action over NemesIIS](https://www.computing.co.uk/news/2026/security/companies-take-immediate-action-over-nemesiis)
- [BleepingComputer: Hackers reportedly breach US Cyber Command](https://www.bleepingcomputer.com/news/security/hackers-reportedly-breach-us-cyber-command-target-pentagon/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
