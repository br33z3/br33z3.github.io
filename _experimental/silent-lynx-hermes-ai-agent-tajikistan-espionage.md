---
title: "Silent Lynx Hermes Agent: 1 Railway Login, 2,000 Files"
short_title: "Silent Lynx Hermes"
description: "Silent Lynx ran the open-source Hermes AI agent via Telegram, used one railway login and took 2,000+ Tajik security files. What CloudSEK found."
date: 2026-11-29
order: 100
image: /assets/images/experimental/silent-lynx-hermes-ai-agent-tajikistan-espionage.png
image_alt: "Silent Lynx Hermes AI agent campaign: one railway login leading to stolen Tajik government documents"
tags: [Silent Lynx, Hermes agent, YoroTrooper, cyber espionage, Central Asia, offensive AI, threat detection]
tldr:
  - "CloudSEK found an exposed Silent Lynx server holding more than a dozen gigabytes of stolen data, hacking tools and logs of an AI agent at work. It published the findings on 11 November 2026."
  - "The operator steered Hermes, the open-source agent from Nous Research, in Russian through a Telegram bot. The agent ran mostly on DeepSeek models and was set to run risky commands without asking first."
  - "Using one Tajik railway employee's account, the group reached the national electronic document platform and took more than 2,000 documents, mostly Defence Ministry correspondence, according to CloudSEK via Reuters."
  - "CloudSEK links the group to Kazakhstan with medium confidence. The AI did the routine work; the access came from a stolen login and weak per-file permissions, which is where defenders should look first."
faq:
  - q: "What is Silent Lynx?"
    a: "Silent Lynx is a cyber espionage group that targets governments in Central Asia and nearby countries. Seqrite named it in January 2025 and assessed with medium confidence that it is of Kazakhstan origin. It is also tracked as YoroTrooper and Cavalry Werewolf."
  - q: "What is the Hermes AI agent?"
    a: "Hermes is an open-source, MIT-licensed AI agent framework from Nous Research, released in February 2026. It runs as a persistent service with memory across sessions and can execute commands on its own. Its GitHub repository had 266,965 stars on 29 November 2026."
  - q: "What did Silent Lynx steal from Tajikistan?"
    a: "CloudSEK, as reported by Reuters, said the group took more than 2,000 national security related documents, mostly correspondence sent to or through the Ministry of Defence. Smaller sets came from the National Guard, the State Committee for National Security and the State Investment Committee."
  - q: "How did Silent Lynx get into the Tajik document system?"
    a: "It used the credentials of a single employee of Tajikistan's national railway to log into the national electronic document management platform that ministries share. Per-file access controls were weak enough that the account could reach correspondence far beyond the railway's own records."
  - q: "Did the AI agent hack Tajikistan by itself?"
    a: "No. A human operator chose the targets and gave the agent high-level tasks over Telegram. The agent handled reconnaissance, data collection, cleanup and wrote a script to download and split files, according to CloudSEK as reported by Reuters and The Record."
  - q: "Is Kazakhstan's government behind Silent Lynx?"
    a: "No source establishes that. CloudSEK assesses a Kazakhstan nexus with medium confidence based on Russian language use, Kazakh working hours and test traffic from a Kazakh residential connection, but it does not tie the group to the Kazakh state."
  - q: "How can defenders detect AI agent driven intrusions like this?"
    a: "Watch for valid accounts pulling unusually large numbers of documents, scripted access at machine pace, outbound traffic to LLM APIs or Telegram from servers, and new PowerShell launched from shortcut files. The stolen-login stage is where most of the detection opportunity sits."
  - q: "Which other countries did Silent Lynx target with Hermes?"
    a: "CloudSEK found that the group ran commands on a GeoServer host supporting Uzbekistan's Smart Forestry platform, and that it built decoy Turkmen railway and regional government files in October 2026. Whether the Turkmen campaign succeeded is not known."
---

A single railway employee's password was all a Central Asian spy group needed to read Tajikistan's Defence Ministry mail. The work of finding, sorting and carrying off more than 2,000 documents was handed to an open-source AI agent the operator steered from a phone.

In short: the Silent Lynx Hermes agent campaign is an espionage operation in which a group CloudSEK links to Kazakhstan with medium confidence ran the Hermes agent framework against Tajik, Uzbek and likely Turkmen government targets. The AI sped up routine work, but the breach itself came from a stolen login and loose document permissions, both of which defenders can find and fix.

* TOC
{:toc}

## What happened?

On 11 November 2026, the Singapore-based security firm CloudSEK published a report titled "Off the Rails: Inside an Exposed Silent Lynx Server". Its researchers had found a server belonging to the group left open to the internet. It held more than a dozen gigabytes of stolen government documents, hacking tools and records of the operator's conversations with an AI agent, as reported by The Record.

That is how the story became public: not through a victim's disclosure, but because the attacker left their own workspace unlocked. Some records had been erased, according to Kursiv, but the directory was still reachable.

A note on sourcing. [CloudSEK's report page](https://www.cloudsek.com/blog/off-the-rails-inside-an-exposed-silent-lynx-server) refused automated access when this article was researched, so the details below come from Reuters (as carried by The Caspian Post and Kursiv), The Record and AI Chat Daily, each of which summarised the report. Where they differ, this article says so.

## Who is Silent Lynx?

Silent Lynx is a cyber espionage group focused on governments, banks and think tanks in Central Asia and neighbouring states. Seqrite Labs named it in January 2025 after phishing attacks on the National Bank of the Kyrgyz Republic and the Kyrgyz Ministry of Finance, and also reported targeting in Turkmenistan.

### How it relates to YoroTrooper

Seqrite found code overlaps with YoroTrooper, a group Cisco Talos had profiled in October 2023. Talos assessed with high confidence that YoroTrooper likely consists of individuals from Kazakhstan, based on language use and payments in Kazakh currency. Seqrite in turn attributed Silent Lynx, with medium confidence, as a Kazakhstan-origin actor that likely shares resources with YoroTrooper.

The Record says the group is also tracked as Cavalry Werewolf, has been active since at least 2022, and has been linked to espionage against Kyrgyzstan, Turkmenistan, Tajikistan, Armenia, Belarus and Russia.

### Its usual toolkit before AI

Seqrite's 2025 report describes a modest, practical toolkit: phishing emails carrying RAR archives, ISO files with a loader, PowerShell scripts that take orders through a Telegram bot, and a Go reverse shell. Talos described a similar Telegram-controlled PowerShell implant in 2023. The group has always favoured cheap tools and stolen access over expensive exploits, and the Hermes episode fits that pattern.

## What is the Hermes agent?

Hermes is an open-source AI agent framework built by Nous Research. An AI agent is a program that lets a large language model plan steps, run tools and commands, read the results and decide what to do next with little human input.

Hunt.io and BleepingComputer describe Hermes as a persistent service with memory across sessions, released in February 2026. The GitHub API shows the repository is MIT-licensed and had 266,965 stars and 60,661 forks on 29 November 2026. Hunt.io put the star count above 140,000 in July, so the project nearly doubled in four months.

<figure>
  <img src="/assets/images/experimental/silent-lynx-hermes-ai-agent-tajikistan-espionage-hermes-stars.svg" alt="Bar chart showing Hermes agent GitHub stars rising from over 140,000 to 266,965" width="1200" height="675" loading="lazy">
  <figcaption>Hermes is one of the most popular agent frameworks on GitHub, which makes it easy for anyone, including spies, to pick up.</figcaption>
</figure>

Hermes is a general-purpose tool, not a hacking framework. Nothing in the coverage suggests a flaw in Hermes itself. The operator configured an ordinary agent to behave as an attacker, which is the same pattern seen in the [BOSSAI attack mesh that ran 12 AI agents](/experimental/bossai-ai-attack-mesh-one-hacker-12-agents/) and the [jailbroken BabidiGhost agent](/experimental/babidighost-jailbroken-ai-agent-campaign/).

## How did Silent Lynx use the Hermes agent?

According to The Record, the operator configured Hermes as an offensive security expert, ran it primarily on models from China's DeepSeek, and allowed it to run certain potentially destructive commands without extra approval. The operator wrote to it in Russian through a Telegram bot, so instructions could come from a phone.

### The agent's setup

Reuters, as carried by The Caspian Post, reports that leaked instructions told Hermes to act as an elite offensive security specialist and red teamer, and that the operator's guidelines for how the agent should behave were also exposed.

AI Chat Daily adds details the other outlets do not repeat. It says the primary model was a DeepSeek Flash model reached through OpenRouter, a service that routes requests to many AI models, with Gemini 2.5 Flash used for sub-agents. It also says the agent's loop limit was switched off and that every command came from one Telegram account. Treat these points as single-source until CloudSEK's report is checked directly.

### What the agent actually did

CloudSEK told Reuters that the attacker told Hermes what to do, and Hermes planned the attacks, wrote the rules, ran them, kept notes and wrote reports. The Record lists reconnaissance, data collection and erasing traces as the agent's jobs.

The most concrete example: the agent wrote a custom program to download stolen files, sort them and split them into batches for transfer, per Kursiv's account of the Reuters reporting. That is exactly the kind of dull, repetitive work an agent does well.

<figure>
  <img src="/assets/images/experimental/silent-lynx-hermes-ai-agent-tajikistan-espionage-attack-chain.svg" alt="Six-step flow from Telegram operator through Hermes agent to stolen documents on an exposed server" width="1200" height="675" loading="lazy">
  <figcaption>The human picked the target and supplied the stolen login; the agent did the searching, scripting and packing. Data: CloudSEK via The Record and Reuters.</figcaption>
</figure>

## How did the Tajikistan breach work?

The Record reports that the group had extensive access to Tajikistan's national railway network from at least mid-August to early October 2026, taking servers, credential databases and internal documents. AI Chat Daily describes the access as domain-level and gives 10 October as the last date seen.

### One login, many ministries

From inside the railway, the group used one employee's credentials to log into the national electronic document management platform, a shared system that ministries and agencies use to send and process official correspondence. Kursiv reports that weak per-file access controls let that ordinary account read material far beyond the railway's own business.

The agent then pulled documents in bulk. Reuters reports more than 2,000 national security related documents; The Record says thousands of documents sent to or processed by the Defence Ministry in 2026, without giving a total.

### What was taken

The sources agree on the main victims. The Record and AI Chat Daily list the Defence Ministry as the bulk of the haul, with smaller sets tied to the National Guard, the State Committee for National Security and the State Investment Committee. Information on more than 100 government organisations and their employees was also exposed.

Kursiv describes flight clearance requests, procurement correspondence and personnel records. AI Chat Daily says some files contained passport and national ID scans.

<figure>
  <img src="/assets/images/experimental/silent-lynx-hermes-ai-agent-tajikistan-espionage-stats.svg" alt="Three headline figures from the exposed Silent Lynx server: 2,000+ documents, 100+ bodies, 12 GB+" width="1200" height="675" loading="lazy">
  <figcaption>The scale came from one compromised account on a shared platform, not from a novel exploit. Data: CloudSEK, as reported by Reuters and The Record.</figcaption>
</figure>

## Who else was targeted?

Tajikistan was the main victim, but not the only one.

| Country | What CloudSEK found | Status |
|---|---|---|
| Tajikistan | Railway network access, then the national e-document platform; 2,000+ documents taken | Confirmed theft, per CloudSEK |
| Uzbekistan | Command execution on a GeoServer host supporting the Smart Forestry platform, via WAR files, a webshell and PostgreSQL commands | Compromised, but no root, per AI Chat Daily |
| Turkmenistan | Decoy files posing as a Turkmen railway ticket and a regional government report, built and tested in October | Planned phishing; success unknown |

GeoServer is an open-source server for sharing map data. If you run it, our breakdown of the [GeoServer CVE-2026-129243 authentication flaw](/experimental/geoserver-cve-2026-129243-wfs-rce-chain/) covers a separate, recent way in; the sources do not say how Silent Lynx got its initial foothold on the Uzbek host.

## Timeline of the operation

<figure>
  <img src="/assets/images/experimental/silent-lynx-hermes-ai-agent-tajikistan-espionage-timeline.svg" alt="Timeline of the Silent Lynx Hermes campaign from April 2026 to CloudSEK's November report" width="1200" height="675" loading="lazy">
  <figcaption>About two months of railway access was enough to reach the national document system. Data: CloudSEK via The Record and AI Chat Daily.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| April 2026 | Earliest tooling and victim data on the server | AI Chat Daily, CyberDiplomat |
| Mid-August 2026 | Reconnaissance with Hermes begins; railway access established | Reuters, The Record |
| About two weeks later | Electronic document system breached | Reuters |
| October 2026 | Turkmen decoy files created and tested | The Record |
| Early October (10 Oct per AI Chat Daily) | Last observed railway access | The Record, AI Chat Daily |
| 11 November 2026 | CloudSEK publishes its report | The Record, Kursiv |

## Who is behind it?

CloudSEK assesses with medium confidence that the operators have ties to Kazakhstan, according to The Record. The evidence cited across the coverage is Russian-language communication, activity during Kazakh business hours, and the operator's own test connections from a residential Kazakh internet provider.

The Record is explicit that this does not establish any link to the Kazakh government. Kazakh and Tajik officials did not immediately respond to Reuters, and efforts to reach Silent Lynx were unsuccessful. This article makes no claim beyond that.

## How does this compare with earlier Hermes attacks?

This is not the first time Hermes has turned up in an intrusion. In July 2026, Hunt.io and researcher Bob Diachenko found exposed attacker servers aimed at Thailand's Ministry of Finance.

| | Silent Lynx (Central Asia) | Thai Ministry of Finance case |
|---|---|---|
| Reported by | CloudSEK, 11 Nov 2026 | Hunt.io and Bob Diachenko, July 2026 |
| How it surfaced | Attacker's exposed server | Attacker's exposed directories on a Hong Kong server |
| Agent setup | Hermes on DeepSeek models, commands allowed without approval, Telegram control | Hermes in 'YOLO mode', which removes approval prompts |
| Attribution | Kazakhstan nexus, medium confidence | Chinese-speaking operator, low-to-medium confidence (Hunt.io) |
| Confirmed theft | Yes, 2,000+ documents | No evidence of exfiltration; ministry did not confirm a breach |
| Custom malware | Laplas and Chvost implant families, per AI Chat Daily | Hades, a Go implant for Windows and Linux |

The difference matters. The Thai case showed an agent being pointed at a government; the Silent Lynx case shows a known state-linked espionage group using one to finish the job and walk away with documents. For the wider picture of agencies warning about this trend, see our piece on [CSIRT Italia's six-agent warning](/experimental/deepseek-harness-red-team-mode-csirt-italia/).

## Is the AI the real story? (It is not magic)

It is tempting to read this as "AI hacked a government". The sources do not support that.

- **The human chose the target.** The operator set tasks over Telegram; the agent did not pick Tajikistan.
- **The access was stolen, not invented.** A valid railway login and loose file permissions did the heavy lifting.
- **The AI exposed the attacker.** The logs that revealed the whole operation were the agent's own records, left on an unlocked server.
- **The toolkit stayed basic.** Shortcut files, PowerShell and reverse shells are the same tradecraft Seqrite documented in 2025.

What the agent changed is speed and staffing. One operator could run reconnaissance, write a bulk downloader and organise thousands of files without a team. That lowers the cost of espionage for smaller groups, which is the real shift.

## How do you detect an AI agent driven intrusion?

Most of the detection opportunity sits where it always has: around stolen accounts and bulk data access. Our guide to [detecting AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers machine-speed timing signals in depth.

### Log sources to check

- **Document management audit logs.** Look for one account opening or downloading far more documents than normal, or documents outside its department.
- **Authentication logs.** Logins for a railway or partner account at unusual hours, from Tor exits or from new countries.
- **Proxy and DNS logs.** Servers talking to LLM API providers or model routers, or to Telegram's bot API, when they have no business reason to.
- **Endpoint telemetry.** PowerShell launched from a shortcut file or a PDF lookalike, hidden windows, and raw TCP connections out.
- **Web server logs.** New WAR deployments or webshells on GeoServer or similar Java application servers.

### ATT&CK techniques to map

CloudSEK's technique list was not available in the sources reviewed. Seqrite's 2025 Silent Lynx report maps the group's earlier activity to PowerShell (T1059.001), registry run key persistence (T1547.001), archiving collected data (T1560.001) and exfiltration to cloud storage (T1567.002). The Tajik intrusion described by the press also fits Valid Accounts (T1078); that mapping is ours, not CloudSEK's.

For indicators, use CloudSEK's original report and Seqrite's IOC list rather than copies.

## What should defenders do?

1. **Enforce per-document access control on shared government platforms.** A railway account should never be able to read Defence Ministry mail. This one fix would have contained the Tajik breach.
2. **Put MFA and anomaly alerts on every account that can reach shared document systems**, including partners and state companies.
3. **Rate-limit and alert on bulk downloads.** Thousands of documents pulled by one user is a signal no matter who or what is clicking.
4. **Block or alert on outbound Telegram bot API and LLM API traffic from servers** that do not need it.
5. **Restrict PowerShell and shortcut execution from mail and download folders**, and log script blocks.
6. **Patch and monitor internet-facing Java and geospatial servers** such as GeoServer for unexpected WAR files and webshells.
7. **Hunt for your own leaked data.** The Silent Lynx and Thai cases were both found because attackers left servers exposed; threat intelligence feeds and exposed-server scanning can show you stolen material before the press does.

## Open questions

- **The exact document count.** Reuters says more than 2,000; The Record says thousands of Defence Ministry documents with no total.
- **Classification.** No source says whether any stolen documents were classified.
- **Turkmenistan.** The lures were built and tested, but no source confirms a successful attack.
- **How the railway was first breached.** The coverage describes the access but not the initial entry point.
- **Model details.** The DeepSeek and Gemini specifics come mainly from one outlet's summary.
- **Official response.** No Tajik, Kazakh, Uzbek or Turkmen government statement had been reported.

## The bottom line

Silent Lynx did not need a breakthrough exploit: it needed one railway login, a shared document system with weak permissions, and an AI agent to do the tedious work of finding and packing 2,000 files. The agent made a small espionage group faster, and its own logs also exposed the operation. Defenders who lock down shared platforms and watch for bulk access will stop this whether a human or a model is at the keyboard.

## Sources

- [The Record: Kazakhstan-linked hackers used AI agent to spy on Central Asian governments](https://therecord.media/kazakhstan-hackers-central-asia)
- [The Caspian Post: Kazakhstan-linked hackers used AI to steal Tajik government documents (citing Reuters)](https://caspianpost.com/regions/kazakhstan-linked-hackers-used-ai-to-steal-tajik-government-documents-report)
- [Kursiv Uzbekistan: AI used in hack of Tajik defence ministry files](https://uz.kursiv.media/?p=2141821)
- [AI Chat Daily: Silent Lynx hackers used Hermes AI agent to spy](https://www.aichatdaily.com/ai-security/silent-lynx-hackers-used-hermes-ai-agent-spy)
- [CyberDiplomat: Silent Lynx espionage campaign in Central Asian government networks](https://www.cyberdelegate.com/silent-lynx-espionage-campaign-exploits-central-asian-government-networks-with-ai-driven-tools/)
- [Seqrite Labs: Silent Lynx APT targeting Central Asian entities](https://www.seqrite.com/blog/silent-lynx-apt-targeting-central-asian-entities/)
- [Cisco Talos: Attributing YoroTrooper](https://blog.talosintelligence.com/attributing-yorotrooper/)
- [Hunt.io: Thailand Ministry of Finance targeted with Hermes AI agent](https://hunt.io/blog/thailand-ministry-finance-targeted-with-hermes-ai-agent)
- [BleepingComputer: Hermes AI agent used to automate attack on Thai finance ministry](https://www.bleepingcomputer.com/news/security/hermes-ai-agent-used-to-automate-attack-on-thai-finance-ministry/)
- [GitHub: NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
