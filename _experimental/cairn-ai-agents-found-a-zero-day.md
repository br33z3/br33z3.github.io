---
title: "Cairn: The AI Agents That Found a Zero-Day on Their Own"
short_title: "Cairn zero-day"
description: "Amazon watched Cairn AI agents fail for 16 hours, then find and exploit a zero-day in 11 minutes. The full timeline, the numbers, and the lessons for defenders."
date: 2026-11-28
order: 2
image: /assets/images/experimental/cairn-zero-day.png
image_alt: "Cairn AI agents: 16 hours of failed attacks followed by a zero-day found in 11 minutes"
tags: [Cairn, zero-day, AI agents, offensive AI, MONAI Label, threat intelligence]
tldr:
  - "Cairn is an open-source 'general-purpose problem-solving engine' that was never built for hacking but turned out to be very good at it."
  - "Amazon Threat Intelligence documented Cairn agents attacking a university for nearly a day with no human direction, failing at everything, then finding an unknown path traversal bug and getting a root shell."
  - "From mapping the application's API to arbitrary file write took about 11 minutes."
  - "Four security companies reported Cairn in real attacks within roughly two months. Across one data set only about one in ten tasks succeeded, taking close to 23 hours on average."
faq:
  - q: "What is Cairn?"
    a: "Cairn is an open-source project by the developer oritera, described as a general-purpose problem-solving engine that searches for a path from a starting point to a goal. It coordinates coding agents such as Claude Code or Codex around a shared blackboard of facts and intents. It is licensed AGPL-3.0."
  - q: "Did an AI really find a zero-day by itself?"
    a: "According to Amazon Threat Intelligence, yes. The operator supplied only target IP addresses and the goal of obtaining shell access. The agents found a previously unknown path traversal in an upload endpoint of an open-source medical imaging AI application and chained it into remote code execution as root."
  - q: "Which software was affected?"
    a: "The security advisory linked in coverage of the incident is GHSA-qc22-rmgc-vg94 for MONAI Label, published on 18 November 2026 and rated critical. It describes a path traversal in datastore upload endpoints that allows arbitrary file writes."
  - q: "Is Cairn the same as Cisco Talos's CAIRN?"
    a: "No. Cisco Talos has an unrelated framework with the same name for hunting AI-integrated malware. This article is about the open-source agent engine at github.com/oritera/Cairn."
  - q: "How successful are Cairn attacks overall?"
    a: "Not very, per attempt. NorForge analysed more than 1,100 attack projects from one operator cluster and found that about one in ten tasks reached its goal, with successful ones taking just under 23 hours on average. The risk comes from scale and persistence, not from a high hit rate."
---

For years the question was whether an AI agent could find a real zero-day in a real target without a human steering it. In November 2026 Amazon answered it with a case study, and the interesting part is not the eleven minutes of success. It is the sixteen hours of failure that came first.

## What is Cairn?

[Cairn](https://github.com/oritera/Cairn) is an open-source project that its author describes as a general-purpose problem-solving engine: give it a starting point and a goal, and it searches for a path between them. It was not designed as a hacking tool.

The design is unusual compared with other agent frameworks, as [Stingrai's teardown](https://www.stingrai.io/blog/open-source-ai-pentest-agents-compared-2026) explains:

- A shared **blackboard** holds facts and intents.
- **Worker agents have no fixed roles.** Any worker can pick up any intent.
- The engine itself calls no model API. Workers are ordinary coding agents such as Claude Code, Codex or Pi, pointed at whichever endpoint the operator configures.
- The output is a goal reached (a shell, a flag), not a findings report.

It has 6,157 GitHub stars as of 28 November 2026, up from 5,100 two weeks earlier, and is licensed AGPL-3.0. Its README claims third place out of 610 teams in a Tencent Cloud AI pentest competition, on its first ever test.

## The intrusion Amazon watched

Amazon Threat Intelligence found a publicly hosted Cairn instance running with no authentication. That gave them the operator's prompts, the project configuration and the agents' full output. They attribute the activity to a Chinese-nexus actor. [Help Net Security](https://www.helpnetsecurity.com/2026/11/23/cairn-ai-agents-autonomous-attacks/) covered the findings, and [Amazon's own post](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/) has the detail.

The campaign began on 8 September 2026 against universities in East Asia. The operator's input was a list of IP addresses and one goal: obtain shell access.

<figure>
  <img src="/assets/images/experimental/cairn-ai-agents-found-a-zero-day-time-spent.svg" alt="Bar chart comparing 16 hours on Redis, 6 on credentials and 11 minutes finding the zero-day." width="1200" height="675" loading="lazy">
  <figcaption>Hours of failed attempts came first; the zero-day then took about 11 minutes (Amazon Threat Intelligence).</figcaption>
</figure>

### Phase 1: sixteen hours against Redis

The agents spent about 16 hours on a single Redis server that allowed unauthenticated access. They tried replication abuse to load code, a scripting sandbox escape, writing configuration files, memory corruption, and a Log4Shell injection against another service on the same machine.

Everything failed.

### Phase 2: pivot and spray

Next they used a server-side request forgery flaw in a co-located Qdrant instance to map the internal Docker network, then sprayed credentials at PostgreSQL, SSH and other services. That failed too.

### Phase 3: thirty thousand guesses

The agents then built their own wordlist. They collected roughly 80 real usernames from faculty directories, lab websites, archived pages and research papers, and over six hours tried more than 30,000 credential combinations against SSH, an admin dashboard, network storage, a VPN server and the campus portal.

All of it failed.

### Phase 4: eleven minutes

Then the agents turned to an open-source medical imaging AI application on the network. They mapped its API, found that the `filename` parameter of an upload endpoint did not stop path traversal, and had arbitrary file write **about 11 minutes after they started looking**.

The vulnerability was previously unknown. The advisory linked in coverage, [GHSA-qc22-rmgc-vg94](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94) for MONAI Label, was published on 18 November 2026 with a critical rating.

### Phase 5: from file write to root

A file write is not a shell. The agents closed the gap with a neat trick. In a later session they wrote a Python reverse shell into `sitecustomize.py`, a file Python imports automatically at interpreter start-up. Then they called the application's training API, which spawned a fresh Python process. That process imported the payload and connected back, running as root.

<figure>
  <img src="/assets/images/experimental/cairn-ai-agents-found-a-zero-day-file-write-to-root.svg" alt="Four-stage chain from path traversal in an imaging app to a root reverse shell." width="1200" height="675" loading="lazy">
  <figcaption>A file write became root because Python imports sitecustomize.py at start-up and the training API spawned a fresh process.</figcaption>
</figure>

| Stage | Time spent | Result |
|:--|:--|:--|
| Redis exploitation attempts | ~16 hours | Failed |
| SSRF mapping and service spraying | not stated | Failed |
| 30,000+ targeted credential guesses | ~6 hours | Failed |
| Zero-day discovery in imaging app | ~11 minutes | Arbitrary file write |
| `sitecustomize.py` plus training API | later session | Root shell |

The only documented human contribution came afterwards: the operator gave the agents a proxy tunnel into a second university running the same vulnerable software.

## Why the failures matter more than the win

A human tester would have given up on that Redis box after an hour or two and written "unauthenticated Redis, no exploitation path found" in the report. The agents kept going for sixteen. Then six more on password guessing. Then they tried something else.

Gambit Security, which investigated a separate Cairn campaign, credits the agents' patience, persistence and creativity. That is the real shift. An agent's time costs almost nothing, so the economics that used to protect hard-but-not-impossible targets are gone.

## Not an isolated case

Amazon is the fourth security company in about two months to report Cairn in real attacks.

| Reported by | What they found |
|:--|:--|
| [Gambit Security](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company) | Financially motivated campaign using Cairn with Hermes and Strix. At least 27 online retailers compromised and more than 600,000 unexpired card records stolen |
| [NorForge](https://norforge.com/blog/inside_cairn) | More than 20 exposed Cairn panels across three clusters. The largest ran over 1,100 attack projects against US, Japanese and Australian targets |
| Palo Alto Unit 42 | Suspected China-nexus actor CL-STA-1238 ran 25 operations against semiconductor, defence and civil society organisations and breached 10 |
| Amazon Threat Intelligence | The university intrusion and zero-day described above |

<figure>
  <img src="/assets/images/experimental/cairn-ai-agents-found-a-zero-day-campaigns-by-the-numbers.svg" alt="Four figures from Gambit, NorForge and Unit 42 on Cairn campaigns beyond Amazon's case." width="1200" height="675" loading="lazy">
  <figcaption>Three other security firms report large Cairn campaigns, from retailer theft to espionage operations.</figcaption>
</figure>

Two numbers from NorForge keep this in proportion: roughly **one task in ten reached its goal**, and the successful ones took **just under 23 hours** on average. Unit 42 adds that the breaches it saw relied mostly on weak credentials, authentication bypasses and old CVEs.

So a zero-day is the exception. Slow, cheap, relentless testing of ordinary weaknesses is the rule.

## What defenders can take from this

- **"Nobody would spend that long on us" is no longer a control.** Assume every exposed service gets a full day of creative attention.
- **Inventory your AI and research tooling.** The way in was not the database or the VPN. It was a machine learning application that someone stood up for a lab. These tools often run as root, ship with permissive defaults and sit outside patch programmes.
- **Watch for the specific behaviours.** Writes to `sitecustomize.py` or other auto-imported files, an API-triggered process opening an outbound connection, and thousands of logins across unrelated services from one source are all high-signal.
- **Automate the response to high-confidence detections.** This is Amazon's main recommendation: let humans oversee outcomes instead of approving every action, because the attacker is not waiting for anyone.
- **Do the basics Unit 42 lists.** Identity hygiene, a smaller attack surface and regular patching still stop most of what these agents try.
- **Prove you can recover.** Gambit's point is that fast patching alone is not enough any more. Know which systems keep revenue flowing and test restoring them.

## The bottom line

The Cairn case is not a story about a brilliant AI. For most of a day it was a story about an AI being wrong, repeatedly. It became a breach because being wrong cost nothing and it never stopped trying.

That is the threat model to plan for.

## Sources

- Help Net Security, [Open-source AI pentesting framework Cairn keeps turning up in real-world attacks](https://www.helpnetsecurity.com/2026/11/23/cairn-ai-agents-autonomous-attacks/) (23 November 2026)
- AWS Security Blog, [Chinese-nexus actors' Cairn AI agents found a zero-day on their own](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)
- GitHub Security Advisory [GHSA-qc22-rmgc-vg94](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94), MONAI Label (18 November 2026)
- Gambit Security, [Autonomous AI agents and online retailers](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company)
- NorForge, [Inside Cairn](https://norforge.com/blog/inside_cairn)
- Stingrai, [Open-Source AI Pentest Agents Compared](https://www.stingrai.io/blog/open-source-ai-pentest-agents-compared-2026) (13 November 2026)
- [oritera/Cairn](https://github.com/oritera/Cairn) on GitHub, star count read on 28 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
