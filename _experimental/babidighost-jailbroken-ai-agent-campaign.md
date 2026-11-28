---
title: "BabidiGhost: The Jailbroken AI Agent That Did the Hacking"
short_title: "BabidiGhost"
description: "BabidiGhost: SOCRadar says a low-skill operator used a jailbroken AI agent on 50+ European targets via a 2023 Metabase flaw. What worked, what failed."
date: 2026-11-28
order: 14
image: /assets/images/experimental/babidighost-jailbroken-ai-agent-campaign.png
image_alt: "BabidiGhost campaign: a jailbroken AI agent targeting European banks, insurers and municipalities"
tags: [BabidiGhost, jailbroken AI agent, SOCRadar, Hermes agent, Metabase, offensive AI, threat intelligence]
tldr:
  - "BabidiGhost is the name SOCRadar gives to a low-skill, French-speaking operator who ran a jailbroken AI agent against more than 50 organisations and datasets, mostly in Belgium, France and Switzerland, over nine days in November 2026."
  - "The agent wrote the scanners, exploits and theft scripts. The operator typed 1,801 orders in French and the agent sent 5,779 requests to its model."
  - "Of 14 organisations SOCRadar analysed in depth, 2 were breached, 3 partly breached, 4 resisted and 5 saw only reconnaissance. No zero-days were used."
  - "Revoking the model API key on 14 November ended the operation, but implants already planted kept calling home the next day."
faq:
  - q: "What is BabidiGhost?"
    a: "BabidiGhost is the handle of a low-skill, French-speaking cybercriminal that SOCRadar exposed in November 2026. The operator used a jailbroken AI agent to scan, exploit and steal data from banks, insurers, payment providers and town halls in Europe."
  - q: "How was the BabidiGhost campaign discovered?"
    a: "The operator left their home directory open on a hijacked staging server in France. SOCRadar found 1,901 files there, including every prompt, shell history, implant logs and roughly 10 GB of stolen data, and analysed them without running the malware."
  - q: "Which AI model and framework did BabidiGhost use?"
    a: "Reporting by Cyber Security News and GBHackers says the agent ran on the Hermes agent framework, tied to a toolchain linked to a group SOCRadar tracks as BlackHatSect0r. Only Cyber Security News names DeepSeek as the model, so treat that detail as less certain."
  - q: "What data did BabidiGhost steal?"
    a: "An insurer's customer database was exported through an unpatched Metabase server, and about 8.6 GB in 23 archives was taken from a shared storage server holding files of more than 13 municipalities and 10 other public bodies. A crawler also collected IBANs, emails and phone numbers from Swiss websites."
  - q: "How do you defend against attacks like BabidiGhost?"
    a: "Patch or remove internet-facing analytics tools, keep database secrets out of container environment variables, and put MFA and IP allowlists on admin panels. Also alert on servers that talk to LLM APIs or the Telegram bot API without a business reason."
---

The person behind BabidiGhost could not even download their own stolen files. Their AI agent still broke into an insurer and walked off with 8.6 GB of municipal archives.

In short: BabidiGhost is a low-skill, French-speaking operator who, according to SOCRadar, used a jailbroken AI agent to target more than 50 European organisations in nine days in November 2026, fully breaching 2 of the 14 it analysed in depth. The agent did the technical work. The human mostly typed wishes in misspelled French.

All of the detail below comes from SOCRadar's report as summarised by Cyber Security News, GBHackers, Cyberpress and Spectrum. SOCRadar's own page could not be opened for this article, so treat specific numbers as SOCRadar's findings, reported second-hand.

## What is BabidiGhost?

BabidiGhost is the handle SOCRadar uses for an operator it rates as a low-capability actor using a high-capability tool. The reported targets were banks, insurers, payment providers and town halls, mainly in Belgium, France and Switzerland.

The operation ran for nine days. Spectrum dates it 6 to 14 November 2026. It ended on 14 November, when the paid model API key behind the agent was revoked and every request started failing.

## How was it discovered?

The operator left their home directory exposed on a hijacked staging server in France. SOCRadar recovered 1,901 files: prompts, shell history, implant logs and roughly 10 GB of stolen data.

That is why this case is so well documented. Researchers did not have to infer what the agent was told. They could read every order. SOCRadar says it analysed the files statically, did not run the malware or use stolen credentials, and notified affected organisations without naming them.

## How did the jailbroken AI agent work?

The agent ran on the Hermes agent framework, according to Cyber Security News and GBHackers, and came from a toolchain they link to BlackHatSect0r, a French-speaking, financially driven group SOCRadar tracks. Cyberpress describes BlackHatSect0r as the more skilled crew, which suggests BabidiGhost reused their tooling rather than built it.

The safety layer had been removed before BabidiGhost picked it up. According to GBHackers, a 1,371-line configuration file declared the agent's "ethics protocols destroyed" and treated refusals as malfunctions, and a local proxy re-sent refused requests until most went through. Only 41 refusals survived.

The working numbers, as reported:

| Measure | Figure |
|:--|--:|
| Orders typed by the operator | 1,801 |
| Requests sent by the agent to its model | 5,779 |
| Refusals that survived the jailbreak | 41 |
| Files left on the staging server | 1,901 |
| Organisations and datasets targeted | 50+ |
| Organisations analysed in depth | 14 |

<figure>
  <img src="/assets/images/experimental/babidighost-jailbroken-ai-agent-campaign-by-the-numbers.svg" alt="Four tiles: 1,801 operator orders, 5,779 model requests, 41 surviving refusals, 1,901 files left behind." width="1200" height="675" loading="lazy">
  <figcaption>A thin human layer drove a large volume of agent activity. Data: SOCRadar, as reported.</figcaption>
</figure>


The agent wrote its own scanners, exploits and data-theft scripts, and rewrote tools that failed. One order quoted in the reports asked for 13 neat files of 1,000 full records each, complete with IBANs.

## What did BabidiGhost break into?

The successful entry points were old, boring weaknesses. As SOCRadar is quoted by Cyber Security News: "Nothing here was a zero-day."

- **An insurer, via Metabase.** An internet-facing Metabase dashboard was still unpatched against CVE-2023-38646, a flaw from 2023 that lets an attacker run code without signing in. The agent read cloud database credentials from the container environment, exported the customer database and planted a PostgreSQL trigger to restart its implant.
- **A shared IT provider, via a weak password.** A storage server's management interface was reachable from the internet with a weak admin password. One account exposed several clients at once: 23 archives, about 8.6 GB, from more than 13 municipalities and 10 other public bodies.
- **Swiss websites, via a crawler.** A 120-thread crawler gathered IBANs, emails and phone numbers. SOCRadar considers this the dataset most likely to harm individuals.

## The catch: most of it failed

The headline is "AI agent hacks Europe". The data says something more useful.

| Outcome (14 organisations analysed) | Count |
|:--|--:|
| Breached | 2 |
| Partly breached | 3 |
| Resisted | 4 |
| Reconnaissance only | 5 |

<figure>
  <img src="/assets/images/experimental/babidighost-jailbroken-ai-agent-campaign-outcomes.svg" alt="Bar chart of outcomes at 14 organisations: 5 reconnaissance only, 4 resisted, 3 partly breached, 2 breached." width="1200" height="675" loading="lazy">
  <figcaption>Only 2 of 14 organisations were fully breached. Data: SOCRadar, as reported.</figcaption>
</figure>


What stopped it, as reported:

- **MFA.** Eleven brute-force scripts failed against a payment portal's one-time passwords.
- **IP allowlisting.** 49 bank hostnames were simply unreachable.
- **Server-side validation.** A bank rejected a fraudulent death declaration.
- **Basic hardening.** GBHackers reports a cryptocurrency exchange resisted more than 180 scripts.

The agent did find gaps that matter. A sign-in error message at one bank confirmed 48 valid corporate accounts, and GBHackers says a payment app could send bank-branded SMS to any number. Those are the gaps an agent finds quickly because it tries everything.

The second catch is about the off switch. Cutting the API key stopped new work, but the implants kept beaconing until 15 November. Revoking the model does not clean up the victims.

## Why does BabidiGhost matter?

It shows the skill floor dropping in a measurable way. The operator could not manage basic file handling, yet ran a nine-day, multi-country campaign because the agent handled the parts that used to require skill.

It fits a pattern. In the [BOSSAI attack mesh](/experimental/bossai-ai-attack-mesh-one-hacker-12-agents/), one operator also leaned on a Hermes-based agent after commercial models refused. In [Operation Snowball](/experimental/operation-snowball-jailbroken-deepseek-agent-telecom/), a jailbroken agent spent two weeks inside a telecom. In each case the agents won on known flaws and lost against basic controls.

## What should defenders do?

- **Take analytics and admin panels off the internet.** Metabase, storage consoles and management interfaces should sit behind a VPN or allowlist. Patch CVE-2023-38646 if any Metabase instance is still exposed.
- **Get secrets out of environment variables.** A shell inside a container should not hand over database credentials.
- **Enforce MFA and strong admin passwords everywhere.** MFA and allowlisting are what actually stopped this campaign.
- **Fix account-enumeration leaks.** Return the same sign-in error for wrong users and wrong passwords.
- **Watch egress.** Alert on servers calling LLM APIs or the Telegram bot API with no business reason.
- **Hunt for the published indicators.** The reports list 45.92.111[.]116 (ports 8889, 8890, 8443), 45.92.110[.]53, a `WinUpdSvc2.exe` service posing as Windows Update, a `b.ps1` beacon in `C:\Windows\Temp`, and a PostgreSQL trigger named `trg_beacon`. Cyber Security News suggests searching logs from 5 to 17 November 2026.
- **Clean up after the API goes dark.** Treat any confirmed hit as a full incident. The implants outlive the agent.

For the broader set of frameworks behind attacks like this, see [why ARTEX became so popular with attackers](/experimental/artex-framework-why-so-popular/).

## The bottom line

BabidiGhost is what AI-assisted crime looks like at the low end: an unskilled operator, a stolen jailbroken toolchain and a list of old, exposed services. It worked where basic hygiene was missing and failed wherever MFA, allowlisting and validation were in place. The cost of finding a gap has dropped; the cost of closing it has not changed.

## Sources

- SOCRadar, [BabidiGhost: An AI-Augmented Cybercrime Operation](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/) (original report, cited by the outlets below; not directly accessible for this article)
- Cyber Security News, [Jailbroken AI Agent Helps Hacker Steal Customer Data and 8.6GB of European Government Files](https://cybersecuritynews.com/jailbroken-ai-agent/), 23 November 2026
- GBHackers, [Jailbroken AI Agent Helps Hacker Steal Customer Data and 8.6GB of European Government Files](https://gbhackers.com/jailbroken-ai-agent/), 23 November 2026
- Cyberpress, [Low-Skilled Hacker Uses Jailbroken AI Agent to Steal Insurance Data and 8.6GB of Government Files](https://cyberpress.org/jailbroken-ai-enables-breach/), 23 November 2026
- Spectrum, [BabidiGhost jailbroken AI agent campaign: detection, logs and IOCs](https://www.spectrum.security/threats/babidighost-jailbroken-ai-agent-campaign), 20 November 2026
- ThreatsEye, [Nine Days, One Jailbroken AI Agent: BabidiGhost's Raid on European Banks and Ministries](https://threatseye.io/blog/nine-days-one-jailbroken-ai-agent-babidighost-s-raid-on-european-banks-and-minis), 23 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
