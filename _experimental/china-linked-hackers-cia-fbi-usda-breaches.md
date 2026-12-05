---
title: "China-Linked Hackers Blamed for CIA, FBI, USDA Breaches"
short_title: "CIA, FBI, USDA Breaches"
description: "China-linked hackers most likely used the ARTEX AI tool to breach CIA, FBI NCIC and USDA systems, US officials told the NYT on 4 December. China denies it."
date: 2026-12-05
order: 298
image: /assets/images/experimental/china-linked-hackers-cia-fbi-usda-breaches.png
image_alt: "China-linked hackers suspected in breaches of CIA, FBI and USDA systems using the ARTEX AI tool"
tags: [China-linked hackers, CIA breach, FBI NCIC breach, USDA cyberattack, ARTEX, incident response, threat intelligence]
tldr:
  - "On 4 December 2026 The New York Times reported that US officials believe China-linked hackers most likely breached systems at the CIA, the FBI and the Department of Agriculture, probably with the ARTEX AI hacking framework."
  - "The three incidents were first reported separately between 20 and 24 November: the FBI's NCIC crime database, USDA farmer payment and loan tools, and an unclassified CIA open-source intelligence system."
  - "Attribution is not official. Reuters could not verify the Times report, the FBI's own ARTEX alert did not link the tool to these breaches, and China's embassy rejected the claims as disinformation."
  - "Nobody has said what data, if any, was taken. A CIA-related official said no classified information was involved, and a USDA undersecretary said no personal data was lost."
faq:
  - q: "Did China hack the CIA and FBI?"
    a: "US officials told The New York Times on 4 December 2026 that China-linked hackers were most likely behind intrusions into an unclassified CIA system, the FBI's National Crime Information Center and USDA systems. This is an assessment reported through the press, not a formal government attribution, and China denies it."
  - q: "What systems were hacked at the CIA, FBI and USDA?"
    a: "Reports name an unclassified CIA system used to analyse open-source intelligence, the FBI's National Crime Information Center (NCIC) that police query for warrants and stolen property, and USDA Farm Production and Conservation tools, including Farm Service Agency loan software and the NRCS ProTracts payment program."
  - q: "What is ARTEX?"
    a: "ARTEX is an open-source, multi-agent AI penetration testing framework released in July 2026 by an engineer in China. It automates reconnaissance, credential attacks and web exploitation, and the FBI and Microsoft have both warned that threat actors are using it."
  - q: "Was any data stolen in the CIA, FBI or USDA hacks?"
    a: "That has not been disclosed. A US official told AP that no classified information was involved in the CIA incident, USDA Undersecretary Richard Fordyce said no personally identifiable information was lost, and the FBI has not commented on whether NCIC records were taken."
  - q: "What is the FBI's NCIC database?"
    a: "The National Crime Information Center is an FBI-run database that federal, state and local law enforcement use to share records on wanted and missing persons, warrants, stolen vehicles and firearms, and protection orders."
  - q: "What did China say about the hacking allegations?"
    a: "China's embassy in Washington denied the allegations. Spokesperson Liu Chang said Beijing opposes what he called politically motivated disinformation and the use of cybersecurity issues to smear China, according to The National News Desk."
  - q: "Which Chinese hacking groups use ARTEX?"
    a: "Microsoft said on 25 November 2026 that the Chinese state-backed groups it tracks as Crystal Typhoon and Salt Typhoon have integrated ARTEX into their tooling. Microsoft did not say either group was behind the US agency breaches."
  - q: "How can defenders detect ARTEX attacks?"
    a: "Microsoft says the most reliable signal is behaviour: many varied requests in a short time from one source, with retries of the same technique or jumps to next-stage actions at machine speed. Source IPs and user agents are easy to change, so they are weak indicators."
---

Three US government breaches that surfaced separately in late November now have a single suspect. On 4 December 2026, US officials told The New York Times that China-linked hackers most likely broke into systems at the CIA, the FBI and the Department of Agriculture, and that they probably used ARTEX, an open-source AI hacking framework.

In short: China-linked hackers are the leading suspects, according to US officials quoted by the Times, in intrusions into an unclassified CIA open-source intelligence system, the FBI's National Crime Information Center (NCIC) and USDA farmer payment tools. The attribution is not official, nobody has said what was taken, and China denies it. This article covers what is new, what each breach involved, and what defenders should do.

* TOC
{:toc}

## What is new in the 4 December report?

The new development is the link between the three incidents and the name of a likely actor. The individual breaches were first reported between 20 and 24 November. The Times story of 4 December, carried the same day by Fox News and The National News Desk (TNND), is the first report to tie all three to China-linked hackers.

Fox News, citing the Times, says the breaches were most likely the work of China-linked hackers. TNND, also summarising the Times, uses softer words: officials believe China-linked hackers may have used ARTEX. TNND adds that Reuters could not independently verify the Times report.

If you read our earlier piece, [CIA Breach: Was the ARTEX AI Tool Behind It?](/experimental/cia-breach-artex-ai-tool-us-intelligence/), that story covered only the CIA intrusion as reported on 24 November. This article is about the wider assessment published on 4 December and the two other agencies now in the frame.

<figure>
  <img src="/assets/images/experimental/china-linked-hackers-cia-fbi-usda-breaches-timeline.svg" alt="Timeline from the 13 November FBI ARTEX alert to the 4 December China-linked hackers report" width="1200" height="675" loading="lazy">
  <figcaption>Three breaches surfaced within five days; the China link arrived ten days later. Data: CNN, NBC News, The New York Times via Fox News and TNND.</figcaption>
</figure>

## Which systems were breached?

Three different systems at three agencies, and TNND notes the incidents appear to involve different systems rather than one shared network. Here is what each first report said.

| Agency | System | First reported | Who reported first | What officials said |
|---|---|---|---|---|
| FBI | National Crime Information Center (NCIC) | 20 November 2026 | CNN, citing two people briefed | FBI declined to comment; a law enforcement source confirmed the hack to ABC News |
| USDA | Farm Production and Conservation apps, including FSA loan software and NRCS ProTracts | 20 November 2026 | NBC News, citing two former officials | Undersecretary Richard Fordyce called it a cyberthreat and said no personal data was lost |
| CIA | Unclassified open-source intelligence analysis system | 24 November 2026 | The New York Times | CIA declined to comment; a US official told AP no classified information was involved |

### The FBI NCIC breach

NCIC is the database police query to check for warrants, wanted and missing persons, stolen vehicles and firearms, and protection orders. BleepingComputer, relaying CNN, reported on 21 November that the FBI was investigating an apparent breach discovered "in recent days," with no word on when it began, how attackers got in, or whether records were stolen.

ABC News reported the same day that a law enforcement source confirmed the hack. President Trump told Fox News that the news was "not good." A retired FBI agent quoted by ABC stressed that the FBI maintains NCIC but it connects to agencies nationwide, so the accuracy of what it returns matters to officers on the street.

### The USDA farmer payment outage

NBC News reported on 20 November that hackers breached a USDA system used to pay farmers, and that USDA told staff about it on 19 November. According to an internal email obtained by Nextgov/FCW, the USDA security operations centre found the incident and ordered every database password reset, which forced applications across all environments to restart.

Those resets caused the outages farmers noticed. Staff reported problems from 16 November in Farm Service Agency loan software, the NRCS ProTracts program that releases payments, and Service Desk software, according to Nextgov as summarised by The Daily Hodl on 1 December.

<figure>
  <img src="/assets/images/experimental/china-linked-hackers-cia-fbi-usda-breaches-usda-outage.svg" alt="Timeline of the USDA cyberattack outage from 12 November to the 11 December sign-up deadline" width="1200" height="675" loading="lazy">
  <figcaption>The password reset that contained the USDA incident also caused weeks of outages for farm tools. Data: NBC News, DTN and Nextgov via KOMO and The Daily Hodl.</figcaption>
</figure>

### The CIA open-source intelligence system

The CIA incident hit an unclassified system used to analyse open-source intelligence, meaning information gathered from public sources. TNND reports that AP, citing a US official, said no classified information was involved and the issue had been resolved. The CIA declined to comment.

## Who are the suspected China-linked hackers?

No group has been named for these three breaches. The officials quoted by the Times point to China-linked actors in general, and TNND stresses that investigators have not confirmed who was behind the activity or what was taken.

Two pieces of outside context explain why officials look at China:

- **Microsoft's ARTEX findings.** On 25 November, The Record reported Microsoft's statement that the Chinese state-backed groups it tracks as Crystal Typhoon and Salt Typhoon have integrated ARTEX into their tooling. TNND notes this does not prove either group hit the US agencies.
- **Forensic opinion.** Trevor Hilligoss, chief intelligence officer at SpyCloud, told the Times that several forensic clues point to a Chinese state actor, as Fox News reports. On the USDA angle he said: "China obviously has interest in U.S. agriculture."

China rejects all of it. Embassy spokesperson Liu Chang said Beijing opposes what he called politically motivated disinformation and the use of cybersecurity to smear China, according to TNND.

## What is ARTEX?

ARTEX is an open-source, multi-agent AI penetration testing framework, which means a set of cooperating AI agents that run standard hacking tools on their own. Fox News says an engineer in China released it over the summer as a defensive tool before attackers repurposed it; The Record dates the release to July 2026.

For the full background on the project and why it spread so fast, see [What Is the ARTEX Framework?](/experimental/artex-framework-why-so-popular/). The short version for this story is what US agencies and Microsoft have said about it in the past month.

### What the FBI warned on 13 November

According to TNND and Fox News, the FBI's 13 November alert said ARTEX has been used to automate intrusions from reconnaissance to data exfiltration, and some intrusions reached privileged access in under three hours. Researchers had found more than 1,600 publicly exposed ARTEX consoles by early November, and the FBI said real deployments were likely higher.

TNND points out a detail that matters: the FBI alert did not link ARTEX to these agency breaches and did not attribute them to China.

<figure>
  <img src="/assets/images/experimental/china-linked-hackers-cia-fbi-usda-breaches-key-numbers.svg" alt="Key figures: three agencies, over 1,600 exposed ARTEX consoles, under three hours to access, two weeks of USDA outages" width="1200" height="675" loading="lazy">
  <figcaption>The hard numbers describe the tool and the disruption, not the data taken. Data: FBI alert via TNND, Nextgov via The Daily Hodl.</figcaption>
</figure>

## How do ARTEX intrusions work?

ARTEX does not invent new attacks. Microsoft, as quoted by The Record, says it uses common, pre-existing penetration testing tools and techniques, but chains them at machine speed. Microsoft describes campaigns that used it for network reconnaissance, credential attacks and web application exploitation, and to search public code repositories for exposed secrets.

At a conceptual level, the chain Microsoft and the FBI describe looks like this:

1. Scan internet-facing systems for known weaknesses.
2. Search public repositories for leaked keys and credentials.
3. Spray credentials and test variations quickly.
4. Exploit unpatched web applications, which Fox News describes as rapid scanning and spraying.
5. Gain persistent, privileged access, in minutes according to Microsoft.
6. Automate data collection and exfiltration, per the FBI alert.

<figure>
  <img src="/assets/images/experimental/china-linked-hackers-cia-fbi-usda-breaches-artex-chain.svg" alt="Six-stage ARTEX intrusion chain from reconnaissance and secret hunting to privileged access and exfiltration" width="1200" height="675" loading="lazy">
  <figcaption>Every stage uses ordinary techniques; the speed is what is new. Data: Microsoft via The Record, FBI alert via TNND.</figcaption>
</figure>

None of the reports say which of these steps were used against the CIA, NCIC or USDA. Treat the chain as how the tool works in general, not as a reconstruction of these breaches.

## How do these breaches compare with earlier federal incidents?

The FBI has now been reported breached twice in about two months, and the two cases look nothing alike.

| Incident | When reported | Claimed actor | Entry point | Attribution status |
|---|---|---|---|---|
| FBIJobs.gov platform | About September 2026 | ShinyHunters (extortion group) | Unpatched Oracle PeopleSoft flaw at a third party | Claimed by the group; suspects arrested |
| FBI NCIC | 20 November 2026 | China-linked hackers suspected | Not disclosed | Officials' assessment via the press |
| USDA payment tools | 20 November 2026 | China-linked hackers suspected | Not disclosed | Officials' assessment via the press |
| CIA OSINT system | 24 November 2026 | China-linked hackers suspected | Not disclosed | Officials' assessment via the press |

BleepingComputer says there is no indication the NCIC incident is connected to ShinyHunters. Our write-up of the [ShinyHunters PeopleSoft WAF bypass](/experimental/shinyhunters-peoplesoft-waf-bypass-cve-2026-35273/) covers that earlier campaign.

The bigger difference is motive. An extortion crew posts data and demands payment. A state-linked operator usually stays quiet, which fits the pattern here: no leak site posting, no ransom note and, so far, no stated loss.

## Who is affected?

Directly, the three agencies and the people who rely on their systems. The most visible impact has been on farmers: USDA Undersecretary Richard Fordyce said there are no plans to extend the 11 December deadline for 2026 ARC and PLC programme sign-ups, and that farmers who contact their office before that date will be fine.

Indirectly, any organisation running internet-facing services is exposed to the same tooling. TNND reports that Microsoft saw a China-aligned group use ARTEX against hundreds of organisations worldwide, and The Record links it to attacks on South Korean and Japanese financial institutions and a ConnectWise supply chain attack.

### How to check your exposure

- List every internet-facing application and confirm it is on a supported, patched version.
- Search your public repositories and CI logs for committed secrets, then rotate anything found.
- Check identity logs for password spraying: many accounts, few attempts each, from one source.
- Ask your vendors with access to your network whether they have reviewed the FBI and Microsoft ARTEX guidance.

## How to detect ARTEX-style intrusions

Microsoft's advice, as quoted by The Record, is to look for behaviour rather than fixed indicators. The strongest signal is a wide variety of requests in a short time, with retries of the same technique or a jump to next-stage actions at machine speed. Source IPs and user agents are easy to change, so blocking them alone fails.

Practical log sources and signals:

- **Web server and WAF logs:** bursts of hundreds of distinct paths and payload variants from one source within minutes.
- **Identity provider logs:** password spraying followed within minutes by a successful login and new token issuance.
- **Code hosting audit logs:** clones or API reads of repositories that contain secrets, followed by use of those secrets from new locations.
- **Endpoint telemetry:** standard tools such as scanners and credential dumpers launched in tight sequence with no human pauses.
- **Database logs:** mass password changes or unusual service account activity, which at USDA was the defensive response, not the attack.

Relevant MITRE ATT&CK techniques, matched to the behaviours Microsoft and the FBI describe: Active Scanning (T1595), Exploit Public-Facing Application (T1190), Password Spraying (T1110.003), Unsecured Credentials (T1552) and Exfiltration Over C2 Channel (T1041). For a fuller playbook, see our [ARTEX detection guide based on Microsoft's hunting advice](/experimental/artex-detection-microsoft-hunting-guide/) and [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## What should defenders do now?

1. **Patch internet-facing applications first.** ARTEX relies on known flaws; an unpatched web app is the cheapest way in.
2. **Kill leaked secrets.** Scan public and private repositories, rotate exposed keys, and move secrets into a vault.
3. **Enforce phishing-resistant MFA** on every external login, so sprayed passwords alone do not work.
4. **Rate-limit and alert on bursts.** Speed is the tell; tune WAF and identity alerts to fire on volume and variety from one source.
5. **Rehearse a credential reset.** USDA's database password reset contained the incident but broke farm tools for weeks. Know which apps depend on which credentials before you need to rotate them.
6. **Reduce exposure of management consoles and analytics tools.** The CIA case shows that unclassified, analyst-facing systems are targets too.
7. **Read the primary guidance.** The FBI's 13 November alert and the CISA guidance covered in [Agentic Offensive Frameworks: CISA Names 5 AI Attack Tools](/experimental/agentic-offensive-frameworks-cisa-alert/) list concrete controls.

## The catch: what we still do not know

The reporting is thinner than the headlines suggest. Open questions:

- **Attribution.** All of it comes from unnamed officials quoted by the Times. Reuters could not verify it, the FBI's alert did not make the link, and no government has issued a formal attribution.
- **The tool.** The ARTEX link rests on investigators' belief. No published indicator ties ARTEX to any of the three breaches.
- **Data.** Nobody has said what, if anything, was taken from NCIC or the CIA system. USDA says no personal data was lost.
- **Entry point.** No source names how the attackers got in at any agency.
- **One campaign or three?** TNND says the incidents involve different systems. Whether one team did all three, or several groups used the same tool, is not public.
- **Timing.** CNN reported the NCIC breach was discovered in recent days, but not when it began.

Fox News itself notes the full severity of the intrusions remains unclear. Be wary of any claim that ARTEX "did it" on its own: Microsoft's own description is that it speeds up ordinary techniques, with people deciding where to point it.

## The bottom line

US officials now believe China-linked hackers most likely breached CIA, FBI and USDA systems, probably with the ARTEX AI framework, but that is an anonymous assessment that Reuters could not verify and China denies. What is confirmed is narrower and more useful: an open-source tool that chains ordinary techniques at machine speed is in the hands of state-backed groups, and the fixes are patching, secret hygiene, strong MFA and alerts tuned for speed.

## Sources

- [Fox News: China-linked hackers likely behind AI-driven breaches of CIA, FBI and USDA networks (4 December 2026)](https://www.foxnews.com/us/china-linked-hackers-likely-behind-ai-driven-breaches-cia-fbi-usda-networks-report)
- [The National News Desk via NBC Montana: Who hacked US agencies? China-linked group suspected in AI-assisted intrusions (4 December 2026)](https://nbcmontana.com/news/nation-world/who-hacked-us-agencies-china-linked-group-suspected-in-ai-assisted-intrusions)
- [Yahoo News syndication of the Fox News report (5 December 2026)](https://www.yahoo.com/news/us/articles/china-linked-hackers-likely-behind-002340607.html)
- [BleepingComputer: FBI reportedly hacked again, this time targeting nationwide police database (21 November 2026)](https://www.bleepingcomputer.com/news/security/fbi-reportedly-hacked-again-this-time-targeting-nationwide-police-database/)
- [ABC News: FBI's national crime database targeted in hack, Trump says (21 November 2026)](https://abcnews.com/US/fbis-national-crime-database-targeted-hack-trump/story?id=138347810)
- [KOMO News: Hackers allegedly breach USDA system used to pay farmers (20 November 2026)](https://komonews.com/news/nation-world/hackers-allegedly-breach-usda-system-used-to-pay-farmers-reports-payment-system-us-department-of-agriculture-cybersecurity-cyberthreat-united-states-government)
- [The Daily Hodl: USDA cyberattack disrupts farmer payment systems for more than two weeks (1 December 2026)](https://dailyhodl.com/2026/12/01/usda-cyberattack-disrupts-farmer-payment-systems-for-more-than-two-weeks-report)
- [The Record: Microsoft says China's Salt Typhoon hackers are using Artex (25 November 2026)](https://therecord.media/microsoft-china-salt-typhoon-using-artex-ai-tool)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
