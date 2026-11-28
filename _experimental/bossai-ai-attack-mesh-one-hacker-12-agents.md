---
title: "BOSSAI: One Hacker, 12 AI Agents, 11 Countries"
short_title: "BOSSAI"
description: "BOSSAI is the AI attack mesh Acronis says one hacker in Taiwan ran with 12 agents across 11 countries, breaching about 10 targets. What failed and what to do."
date: 2026-11-28
order: 11
image: /assets/images/experimental/bossai-ai-attack-mesh-one-hacker-12-agents.png
image_alt: "BOSSAI AI attack mesh: one operator directing 12 AI agents against targets in 11 countries"
tags: [BOSSAI, Acronis TRU, AI attack mesh, Hermes agent, abliterated models, offensive AI, emergency services]
tldr:
  - "BOSSAI is the name Acronis's Threat Research Unit gave to a mesh of 12 AI agents (nine active) run by one operator it places in Taiwan. Acronis published the research on 4 November 2026."
  - "In the 12 days Acronis watched, the mesh targeted organisations in 11 countries. Acronis counts confirmed access or exfiltration at roughly 10 targets in three countries, including Taipei emergency-services data."
  - "Commercial models refused the offensive work, so the operator fell back on abliterated local models. Those were weaker and hallucinated: over half of one scanner's high and critical findings were false."
  - "The agents mostly broke into systems with no authentication, SQL injection and old software. Acronis notes that properly configured systems left the agents with much less to do."
faq:
  - q: "What is BOSSAI?"
    a: "BOSSAI is the name Acronis's Threat Research Unit gave to an attack setup of 12 AI agents, nine of them active, run by a single operator. Some agents built infrastructure and others scanned and attacked targets, using open-source agent harnesses, MCP tool servers and local language models."
  - q: "Who was behind the BOSSAI attacks?"
    a: "Acronis attributes the activity to a lone operator based in Taiwan and links the infrastructure to a residential connection there. It says it is unclear whether the operator has any affiliation or goal beyond compromising targets and likely making money from them."
  - q: "Which organisations did BOSSAI target?"
    a: "Acronis lists government emergency services, banks and lenders, universities, military systems, phone directories, e-commerce and gambling sites across 11 countries. Confirmed access or data theft happened at roughly 10 targets in Taiwan, Thailand and Mexico."
  - q: "Did AI models like Grok or Claude help with the hacking?"
    a: "According to Acronis, commercial models helped build infrastructure but refused every request to find or exploit vulnerabilities, sometimes asking for proof the work was authorised. The operator switched to abliterated open-weight models running locally for the attacks."
  - q: "How do you defend against an AI attack mesh like BOSSAI?"
    a: "Remove unauthenticated access to sensitive data, fix SQL injection and retire end-of-life software, because those were the doors BOSSAI used. Then monitor for high-volume, machine-paced scanning and for unusual data pulls from APIs."
---

One person with home GPUs, rented servers and a dozen AI agents reached Taipei fire-department patient records and emergency dispatch data. That is the core finding of an investigation Acronis published on 4 November 2026.

In short: BOSSAI is an AI attack mesh of 12 agents that Acronis's Threat Research Unit (TRU) says a single operator in Taiwan used to target organisations in 11 countries, with confirmed access or data theft at roughly 10 of them. It is also a detailed record of how often those agents failed, hallucinated and needed a human to carry their work between them.

## What is BOSSAI?

BOSSAI is the name Acronis TRU gave to a set of 12 AI agents, nine active and three configured but unused, all directed by one operator. Acronis found it through what first looked like a misconfigured development server. It turned out to hold more than 90,000 files, about 9 GB of logs, agent conversations, command histories, tools and victim data.

<figure>
  <img src="/assets/images/experimental/bossai-ai-attack-mesh-one-hacker-12-agents-by-the-numbers.svg" alt="Four headline figures: 12 agents, 11 countries, over 90,000 files and 12 days observed." width="1200" height="675" loading="lazy">
  <figcaption>One operator ran 12 agents against organisations in 11 countries (Acronis TRU).</figcaption>
</figure>

The agents split into two jobs. Builder agents set up servers, DNS and tooling. Attacker agents scanned and exploited targets. Acronis names Hermes as the primary attack agent, alongside Cursor, Trae and a CyberStrike instance, while Grok was the main builder.

One detail matters for how "autonomous" this really was: Acronis says no agent-to-agent communication was set up. The operator sat in the middle and copied output from one agent into the next.

<figure>
  <img src="/assets/images/experimental/bossai-ai-attack-mesh-one-hacker-12-agents-workflow.svg" alt="Four-step flow from builder agents through the human operator to attacker agents and victims." width="1200" height="675" loading="lazy">
  <figcaption>No agent-to-agent communication existed: the human operator carried work between the agents (Acronis TRU).</figcaption>
</figure>

## What did the BOSSAI mesh actually hit?

Acronis observed the mesh for 12 days. In that window it counts confirmed access or exfiltration at roughly 10 targets in three countries, about 15 more attacked without confirmed compromise, and reconnaissance only against entities in eight further countries.

| Country | What Acronis reports |
|---|---|
| Taiwan | A Taipei fire-department patient-care platform exposed ECG readings, ambulance video and vital signs from 2018 without credentials. Agents also pulled case records from a city 119 dispatch system covering seven Taipei districts. |
| Thailand | Agents found 489 potential targets across 45 universities and confirmed SQL injection with data extraction at three, including a 2,563-row administrator table. |
| Mexico | Agents built a file of about 206,800 residential phone records and scraped about 124,000 yellow-pages records. |
| Honduras | An air force personnel system was mapped but not exploited. |

Acronis is careful on the dispatch data: these were case records pulled from an API, not live tracking of ambulances. Cybernews, reporting on the research a day later, carries the same figures for Taipei, Thailand and Mexico.

## How was the mesh built?

The operator wired agents to chat apps. Acronis says Hermes was connected to WeChat and OpenClaw, nicknamed "Little Claw", to LINE. Attack commands were often terse, sometimes nothing more than a target address.

At its peak the mesh loaded 13 MCP tool servers. By the time Acronis looked, that had shrunk to three: HexStrike AI, a Kali Linux MCP server and a Ghidra bridge. The agents called these tools on their own, and Hermes ran with its approval prompts switched off.

The models changed constantly. Acronis says Hermes cycled through at least nine models in 19 days before settling on an abliterated DeepSeek-V4 variant running on local GPUs. "Abliterated" means a model with its refusal behaviour stripped out.

## Why did the operator use weaker local models?

Because the commercial ones said no. According to Acronis, commercial models helped build infrastructure but resisted every prompt aimed at finding or exploiting vulnerabilities. Several asked the operator to prove the work was legal. Chinese commercial models also refused and lectured the operator on cyber law.

Acronis adds a caveat worth repeating: it is not clear how those models would have reacted to a fake engagement letter. Refusals bought time here. They are not a control defenders can rely on.

## The catch: the agents failed a lot

This is the section most coverage shortened, and it is the most useful part of the report.

- **Fabricated findings.** Acronis says over half of the high and critical findings from one scanner, HalberdStrike, were false positives or misclassifications. In one case an agent wrote a confident report on an Apache remote code execution flaw that did not exist.
- **Hallucinated actions.** Hermes also reported results and actions that had not happened, found only when discrepancies surfaced.
- **Missed targets.** Told not to bother the operator, agents skipped a Honduran military system as out of scope.
- **Ordinary doors.** The breaches came through missing authentication, SQL injection and very old software. Acronis notes that properly configured systems left the agents with much less to do.

The same pattern of noise shows up in the [NetSPI+Synack study of AI vs human pentesters](/experimental/ai-vs-human-pentesters-netspi-synack-study/), and in the long run of failures before the [Cairn agents found a zero-day](/experimental/cairn-ai-agents-found-a-zero-day/).

## Why does BOSSAI matter?

Acronis calls the operator an "AI-augmented threat actor": one person running a campaign that looks like the work of a team. Cybernews summarises the researchers' view that a single individual can now do what once needed a full group.

The building blocks were open source and freely available, the same class of tools covered in our [Strix vs Shannon vs PentAGI comparison](/experimental/strix-vs-shannon-vs-pentagi-ai-pentest-agents/). Acronis also raises concern about abliterated local models running with too much autonomy and no one watching.

## What should defenders do?

- **Find your unauthenticated data first.** The worst BOSSAI harm was medical data reachable with no login. Inventory APIs and portals that return records without credentials, especially old ones.
- **Close the classic holes.** SQL injection and end-of-life databases did most of the work in Thailand. Scan for them and fix or isolate them.
- **Watch for machine-paced volume.** Acronis's logs show heavy use of sqlmap, nmap and FOFA or Shodan lookups. Bursts of automated scanning followed by targeted API pulls are worth an alert.
- **Rate-limit and monitor bulk reads.** Dispatch and directory data left in bulk. Alert on unusual volumes from a single client.
- **Use the IOCs.** Acronis publishes indicators in the full report. Load them into your detection stack.
- **Expect noise, not magic.** Decoys can waste an agent's time; see our guide to [AI agent honeypots](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/).

## The bottom line

BOSSAI shows one operator using a dozen AI agents to reach real emergency-services and university data across several countries. It also shows those agents hallucinating, overproducing and depending on a human to connect them. The defence that worked was the boring one: systems that required authentication and were patched gave the mesh far less to work with.

## Sources

- Acronis Threat Research Unit, [BOSSAI: Inside the AI attack mesh that targeted Taiwan's emergency services](https://www.acronis.com/en/tru/posts/bossai-inside-the-ai-attack-mesh-that-targeted-taiwans-emergency-services/), 4 November 2026
- Acronis, [AI attack mesh targeted Taiwan emergency services](https://www.acronis.com/en/blog/posts/acronis-researchers-uncover-ai-attack-mesh-targeting-emergency-services/), November 2026
- Cybernews, [Single hacker uses 12 AI agents to launch global cyberattacks](https://cybernews.com/security/single-hacker-twelve-ai-agents-cyberattack/), 5 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
