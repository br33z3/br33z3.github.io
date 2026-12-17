---
title: "Justice Department Hack: Exposed AI Logs Gave It Away"
short_title: "DOJ Alert System Hack"
description: "The Justice Department hack hit a legacy emergency alert system via the NemesIIS IIS flaw. The attackers' own exposed ARTEX logs revealed it. What is confirmed."
date: 2026-12-17
order: 460
image: /assets/images/experimental/justice-department-hack-emergency-alert-system-nemesiis.png
image_alt: "Justice Department hack of an emergency alert system through the NemesIIS flaw in Microsoft IIS"
tags: [Justice Department hack, DOJ data breach, NemesIIS, CVE-2026-142748, ARTEX, Gambit Security, Microsoft IIS]
tldr:
  - "The US Department of Justice confirmed on 16 December 2026 that a legacy system used to send emergency alerts to its staff was breached. It says the system was already being decommissioned and has been taken offline."
  - "Israeli firm Gambit Security found the breach because the attackers left logs from ARTEX, an AI-driven penetration testing framework, exposed online. Forbes first reported it on 16 December."
  - "The entry point was NemesIIS (CVE-2026-142748), a CVSS 9.8 flaw in Microsoft IIS with classic ASP.NET that Microsoft patched on 8 December. Gambit says files were copied on 10 December."
  - "The DOJ has not confirmed that data was stolen, and SOCRadar says it has not seen a successful breach of any DOJ system. The exact scope is still disputed."
faq:
  - q: "Was the Justice Department hacked?"
    a: "Yes. On 16 December 2026 the DOJ confirmed to Reuters and Politico that an incident affected a legacy system that was already being decommissioned. The system has been taken offline and the matter is under investigation."
  - q: "What DOJ system was breached?"
    a: "Reports describe an emergency communications system used to notify Justice Department personnel during emergencies. Engadget, citing Forbes, says it is operated by the department's Office of the Chief Information Officer."
  - q: "What data was stolen in the DOJ breach?"
    a: "Gambit Security says the attackers' logs show access to databases that likely held employee phone numbers and text communications, and a source told Forbes there was evidence of stolen data on federal law enforcement personnel. The DOJ has not confirmed any theft."
  - q: "How did hackers get into the Justice Department system?"
    a: "Reports say they exploited NemesIIS (CVE-2026-142748), a pre-authentication remote code execution flaw in Microsoft IIS running classic ASP.NET on .NET Framework. It can be triggered with a single crafted HTTP request."
  - q: "Was AI used in the Justice Department hack?"
    a: "Gambit Security found the breach through exposed logs from ARTEX, an open-source framework that chains AI models to automate penetration testing. Engadget reports the attackers used AI to analyse the system and find other targets. Who drove the tool has not been established."
  - q: "Who hacked the Justice Department?"
    a: "No one has been named. Infrawatch describes a Chinese-speaking actor behind a related wave on about 80 government sites, but it is unclear whether the same actor hit the DOJ alert system, and no government body has attributed the attack."
  - q: "Is NemesIIS patched?"
    a: "Yes. Microsoft released .NET Framework updates on 8 December 2026 and says applying them and restarting the server is the primary fix. Patching does not remove a web shell that was installed before the update."
  - q: "How many organizations were hit by the NemesIIS hacking wave?"
    a: "Counts differ by vendor. Huntress reported at least 3,395 servers at 3,066 organizations on 12 December. SOCRadar counted 532 IIS servers in 56 countries, and Infrawatch counted about 80 US government sites at 65 entities."
---

The US Justice Department did not find its own breach. An Israeli security firm did, because the attackers left the logs of their AI hacking tool open on the internet.

The Justice Department hack, confirmed by the DOJ on 16 December 2026, hit a legacy system used to send emergency alerts to department staff. Researchers at Gambit Security say attackers broke in through NemesIIS (CVE-2026-142748), a critical flaw in Microsoft IIS with classic ASP.NET on .NET Framework 3.5 to 4.8.1, while running ARTEX, an AI-powered penetration testing framework. Forbes first reported the breach on 16 December 2026; Microsoft had patched the flaw eight days earlier, on 8 December.

This is a new victim in a hacking wave that has been public since 9 December. The DOJ is the first federal law enforcement body confirmed in it, and the evidence behind the claim, and the disagreements about it, are worth reading closely.

* TOC
{:toc}

## What happened in the Justice Department hack?

According to BleepingComputer, which credits Forbes with the first report, Gambit Security discovered the intrusion after the threat actors mistakenly exposed logs from ARTEX. Those logs indicate the attackers accessed databases believed to contain government employees' phone numbers and text communications.

A source familiar with the incident told Forbes there was evidence that data on federal law enforcement personnel had been stolen. Gambit says the attackers copied files from the system's databases on 10 December.

Gambit reportedly notified the DOJ late in the previous week, and the system was taken offline. In a statement to Reuters on Wednesday 16 December, a DOJ spokesperson said the system "has been taken offline" and that there were no significant service disruptions. Engadget reports the department gave Politico a similar statement, calling it a "legacy system that was being decommissioned".

<figure>
  <img src="/assets/images/experimental/justice-department-hack-emergency-alert-system-nemesiis-timeline.svg" alt="Timeline from the 8 December NemesIIS patch to the Justice Department confirming the breach on 16 December" width="1200" height="675" loading="lazy">
  <figcaption>Eight days separated Microsoft's patch from the DOJ's confirmation. Data: Help Net Security, Political.org, BleepingComputer.</figcaption>
</figure>

### What the DOJ has and has not confirmed

| Claim | Source | Confirmed by DOJ? |
|---|---|---|
| A legacy system was affected | DOJ via Reuters and Politico | Yes |
| The system is offline and under investigation | DOJ via Reuters | Yes |
| It is the emergency alert system for staff | Forbes, Gambit Security | Not explicitly |
| Phone numbers and texts were accessed | Gambit Security | No |
| Law enforcement personnel data was stolen | Source cited by Forbes | No |
| Files were copied on 10 December | Gambit Security | No |

## What is the DOJ emergency alert system?

An emergency notification system is a platform that pushes messages to staff by text, call or email during incidents such as building closures or security threats. To do that, it has to hold current contact details for a large share of the workforce.

Engadget, citing Forbes, says the DOJ system is operated by the department's Office of the Chief Information Officer and is used to send emergency communications to federal employees. Political.org reports one account that it was hosted on Amazon Web Services' GovCloud, a separate cloud region for US government workloads. That detail has not been confirmed by the DOJ.

### Why this data matters

In a law enforcement agency, a contact list is not routine data. Political.org notes that such systems can include personnel in sensitive roles. Phone numbers tied to named investigators are useful for targeted phishing, SIM-swap fraud and harassment, even when no case files are touched.

## What is NemesIIS (CVE-2026-142748)?

NemesIIS is CVE-2026-142748, a pre-authentication remote code execution flaw in Microsoft IIS running classic ASP.NET on .NET Framework. Pre-authentication means an attacker needs no account or password to trigger it.

Microsoft says an unauthenticated attacker could send a specially crafted request to an ASP.NET application that allows runtime compilation and run code with the application's permissions. The Cyber Security Agency of Singapore lists a CVSS v3.1 score of 9.8.

### Who found it and what is affected

Help Net Security reports the flaw was found by Adam Kues of Searchlight Cyber (Assetnote) with help from OpenAI's Daybreak AI models. Kues describes it as logic-based, not memory corruption, and exploitable with one HTTP request.

CSA Singapore lists these affected versions on supported Windows 10, Windows 11 and Windows Server 2016 to 2025:

- .NET Framework 3.5
- .NET Framework 4.6.2
- .NET Framework 4.7, 4.7.1 and 4.7.2
- .NET Framework 4.8 and 4.8.1

VulnCheck adds SharePoint and Exchange servers as potential targets, because they use the same ASP.NET runtime compilation pipeline. For a deeper look at the flaw's spread, see our article on the [NemesIIS Autohunt worm found by ESET](/experimental/nemesiis-worm-autohunt-eset/).

## What is ARTEX, and how was it involved?

ARTEX is an open-source framework that chains AI models to automate penetration testing tasks, such as reconnaissance, exploitation and reporting, that would otherwise need a human operator at each step. BleepingComputer calls it an AI-powered framework increasingly used in cyberattacks.

Engadget reports the attackers used AI to analyse the DOJ system's weaknesses and to identify other potential targets. Gambit Security, which published a report earlier in December on hundreds of AI-assisted and fully autonomous attacks it investigated over the past year, says AI agents can exploit flaws, build custom tools and adapt to defences with little human input.

We explained the tool itself in [What Is the ARTEX Framework?](/experimental/artex-framework-why-so-popular/).

<figure>
  <img src="/assets/images/experimental/justice-department-hack-emergency-alert-system-nemesiis-attack-chain.svg" alt="Six-stage attack chain from an exposed IIS host to copied DOJ alert system files and leaked logs" width="1200" height="675" loading="lazy">
  <figcaption>The reported sequence, at a conceptual level; each stage comes from Gambit's account as reported by Forbes, BleepingComputer and Engadget.</figcaption>
</figure>

## How did the attack work, step by step?

Only Gambit has seen the logs, so this is a conceptual outline drawn from what the reports say, not a reconstruction.

### 1. Find an exposed IIS server

The wider campaign targeted internet-facing IIS servers running classic ASP.NET. The alert system was one of them.

### 2. Exploit NemesIIS

A single crafted request gives code execution as the web application. No credentials are needed.

### 3. Let the agent explore

ARTEX automates the follow-up: mapping the system, finding databases and, per Engadget, flagging more targets.

### 4. Copy the data

Gambit says files were copied from the databases on 10 December, two days after the patch.

### 5. Leave a trail

The logs that recorded all of this were exposed online. That is how Gambit found the intrusion, and how SOCRadar and Infrawatch tracked related activity.

## How big is the NemesIIS hacking wave?

The DOJ breach is one data point in a campaign several firms have measured, each with a different method.

<figure>
  <img src="/assets/images/experimental/justice-department-hack-emergency-alert-system-nemesiis-vendor-counts.svg" alt="Bar chart comparing SOCRadar and Infrawatch counts of servers and organizations hit by NemesIIS attacks" width="1200" height="675" loading="lazy">
  <figcaption>Vendors count servers, sites and organizations differently, so their numbers do not line up. Data: SOCRadar, Infrawatch via BleepingComputer and Political.org.</figcaption>
</figure>

### The numbers, by source

| Source | What it counted | Figure |
|---|---|---|
| Huntress (12 Dec) | Servers / organizations impacted | 3,395 / 3,066 |
| SOCRadar | Internet-facing IIS servers breached | 532, in 56 countries |
| SOCRadar | Organizations in exposed attacker logs | 96 |
| SOCRadar | Web shells / servers / organizations | 150 / 92 / 78 |
| SOCRadar | Hosts with SYSTEM privileges | 38 |
| Infrawatch | US government servers, under 13 hours | 81 |
| Reuters (14 Dec) | US government entities in hacker data | About 80 |

Reuters named NASA, the Department of Energy, the National Park Service and the US Patent and Trademark Office among the victims. Infrawatch, per Political.org, counts seven federal agencies, three federal courts, 10 state agencies and 45 municipal bodies, with an agent running at least 928 tasks. We covered Infrawatch's findings in [NemesIIS and ARTEX: 81 US Government Servers in 13 Hours](/experimental/nemesiis-artex-us-government-servers-infrawatch/).

<figure>
  <img src="/assets/images/experimental/justice-department-hack-emergency-alert-system-nemesiis-key-numbers.svg" alt="Four headline numbers from the NemesIIS wave including CVSS score, patch gap and servers hit" width="1200" height="675" loading="lazy">
  <figcaption>Infrawatch estimates about 23 hours from patch to working access on government servers. Data: CSA Singapore, Huntress via BleepingComputer, Infrawatch via Political.org.</figcaption>
</figure>

## Who is affected and how to check exposure

Any organization running internet-facing IIS with classic ASP.NET on an unpatched .NET Framework is exposed, along with SharePoint and Exchange servers that use the same pipeline. Kues says all current Windows Server versions from 2012 to 2025 with ASP.NET Framework are vulnerable.

To check exposure:

- List every IIS host, including legacy and "being decommissioned" systems. The DOJ breach shows these are the ones that get missed.
- Confirm the December .NET Framework security update is installed and the server has been restarted.
- Check internet exposure from the outside, not only the asset inventory.
- Treat any host that was exposed and unpatched after 8 December as possibly compromised.

The same pattern of rapid AI-assisted exploitation also showed up in the [unemployment system attacks across 17 states](/experimental/unemployment-cyberattack-17-states-ai-attacks/).

## How to detect NemesIIS and ARTEX activity

Kevin Beaumont told Help Net Security that a good EDR tool should already spot exploitation, because it triggers well-known indicators. watchTowr has flagged exploitation attempts.

### Log sources and behaviours

- **IIS process tree:** the worker process w3wp.exe spawning shells or scripting engines is the clearest sign. Beaumont lists abnormal subprocess spawns, web shells and unusual DLL loads.
- **Web folders:** new or modified .aspx files since 8 December.
- **IIS logs:** unusual requests to ASP.NET endpoints from unfamiliar sources, especially bursts that suggest automation.
- **Database logs:** large reads or exports by the web application's service account.
- **Outbound traffic:** data transfers from web servers that normally only answer requests.

### ATT&CK techniques

The sources do not publish an ATT&CK mapping; the following is ours, based on the reported behaviour: T1190 Exploit Public-Facing Application, T1505.003 Web Shell, T1005 Data from Local System and T1041 Exfiltration Over C2 Channel. For full indicators, follow the SOCRadar, Infrawatch and Huntress reports linked from BleepingComputer.

## What should defenders do now?

1. **Patch every IIS host** with the December .NET Framework update and restart it. Microsoft calls this the primary way to fully remediate the flaw.
2. **Use Microsoft's Azure WAF rules** as a stopgap where patching must wait. Beaumont advises patching or applying WAF mitigations on internet-facing hosts within a day or two.
3. **Hunt for web shells** on any host exposed after 8 December. Political.org notes analysts warn that web shells survive the patch.
4. **Retire or isolate legacy systems.** A system "being decommissioned" still needs patching until it is switched off.
5. **Review contact and alert platforms** as sensitive data stores, with access logging on their databases.
6. **Warn staff** whose contact details sit in exposed systems about targeted phishing and SIM-swap attempts.
7. **Check related IIS flaws.** CSA Singapore lists CVE-2026-105519 as reportedly exploited too, and CVE-2026-145705 (IIS2Bleed) as a memory disclosure bug.

## How does this compare with earlier DOJ breaches?

Political.org points to the 2020 SolarWinds intrusion, when the DOJ disclosed that its email systems had been accessed by hackers suspected of acting for Russia.

| | SolarWinds (2020) | NemesIIS wave (2026) |
|---|---|---|
| Entry point | Poisoned software update | Public web server flaw |
| Speed | Long, covert access | Hours after a patch |
| Tooling | Custom implants | Public exploit plus AI framework |
| How it surfaced | Vendor and government investigation | Attackers' own exposed logs |
| DOJ asset hit | Email systems | Legacy emergency alert system |

The method has flipped. The older case relied on patience and stealth; this one relied on speed and automation, and lost stealth along the way.

## Open questions

- **Was data actually stolen?** Gambit and a Forbes source say yes; the DOJ has not confirmed it.
- **Did the breach happen at all as described?** SOCRadar says it has not seen a successful breach of any DOJ system. Infrawatch says the same group tried a DOJ recruitment site for immigration judges, but it is unclear whether that worked.
- **Who did it?** Infrawatch describes a Chinese-speaking actor behind the wider wave, but it is unclear whether the same actor hit the alert system. No government has attributed the attack.
- **How long was access open?** No source says when the intrusion began or ended.
- **How many people are affected?** No count of exposed employee records has been published.

## It is not magic

The AI label makes this sound new. Most of it is not. The entry point was a public, patched flaw. The defence was a patch that had been available for two days before the files were copied, per Gambit's timeline. And the attackers were caught because their tooling leaked its own logs, which is an operational mistake, not superhuman skill. Beaumont's point holds: you do not need AI to spot this, just working alerts on IIS servers.

## The bottom line

The Justice Department hack shows that a patched flaw plus an automated attack tool can reach a federal law enforcement system within two days. The fix was available; a legacy system on its way out did not get it in time. Patch every IIS host, hunt for web shells, and treat "decommissioning" systems as live until they are gone.

## Sources

- [BleepingComputer: US Justice Department confirms cyberattack amid AI hacking wave](https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/)
- [Engadget: The Justice Department was targeted in an AI-powered cyberattack](https://www.engadget.com/2348824/justice-department-targeted-ai-powered-cyberattack/)
- [Political.org: Justice Department emergency alert system breached in AI-powered hacking wave](https://political.org/2026/12/16/justice-department-emergency-alert-system-breached-in-ai-powered-hacking-wave-targeting-microsoft-flaw/)
- [Help Net Security: Microsoft fixes NemesIIS, a one-request RCE hitting IIS, SharePoint and Exchange](https://www.helpnetsecurity.com/2026/12/09/nemesiis-cve-2026-142748-december-2026-patch-tuesday/)
- [Cyber Security Agency of Singapore: Multiple vulnerabilities affecting Microsoft IIS servers (AL-2026-180)](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-180/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
