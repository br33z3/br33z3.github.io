---
title: "Decepticon GitHub Agent: 7,457 Stars and a Scope Bug"
short_title: "Decepticon"
description: "Decepticon, the autonomous red team agent on GitHub, gained 7,457 stars in a week. What it does, how its 98% claim holds up, and its 16 December scope bug."
date: 2026-12-17
order: 448
image: /assets/images/experimental/decepticon-github-autonomous-red-team-agent.png
image_alt: "Decepticon autonomous red team agent on GitHub with star growth and a Kali sandbox attack chain"
tags: [Decepticon, BitterSecurity, autonomous red team agent, AI pentesting, offensive AI, GitHub trends, open source]
tldr:
  - "Decepticon (BitterSecurity/Decepticon) is an Apache-2.0 autonomous red team agent from South Korea's Bitter Security. It plans and runs attack chains with specialist AI agents inside a Kali Linux sandbox."
  - "The repo is not new: it was created on 6 June 2025 and its last release, v2.2.2, shipped on 28 October 2026. What is new is attention: LavX News counted 7,457 stars from 10 to 16 December, and the GitHub API showed 17,815 stars on 17 December."
  - "Its README reports 102 of 104 XBOW validation challenges solved (98.08%). That figure is self-reported, dates from a comparison page last updated in May 2026, and gives Decepticon vulnerability hints that some rivals did not get."
  - "On 16 December a contributor reported that some host-side research tools ignored scope when the rules-of-engagement file was missing. The maintainers fixed it the same day. Anyone running main should update and always supply a scope file."
faq:
  - q: "What is Decepticon on GitHub?"
    a: "Decepticon is an open-source autonomous red team agent published as BitterSecurity/Decepticon under the Apache-2.0 licence. An orchestrator agent reads an operation plan and hands each objective to a specialist agent that runs real tools inside an isolated Kali Linux sandbox."
  - q: "Who made Decepticon?"
    a: "Decepticon is published by Bitter Security, a GitHub organisation registered in South Korea in May 2025. Its most active contributor by commit count is the GitHub user PurpleCHOIms, followed by NetVar1337."
  - q: "Why is Decepticon trending on GitHub?"
    a: "The project does not say. Star gains jumped from a few hundred a day to 1,242 on 14 December, 1,778 on 15 December and 2,470 on 16 December, per LavX News, after the team previewed a free self-hosted web workspace and announced a Rust rewrite."
  - q: "Is Decepticon's 98% benchmark score real?"
    a: "It is self-reported. The project says it solved 102 of 104 XBOW validation challenges, but its own comparison page notes that Decepticon received vulnerability tags as hints while Strix received only the challenge description, and no independent party has re-run the test."
  - q: "What was the Decepticon RoE bug?"
    a: "Issue 1446, opened on 16 December 2026, reported that three host-side research tools allowed traffic to any target when the plan/roe.json scope file was missing or empty, and connected from the host rather than through the sandbox network. Pull request 1458 made the check fail closed the same day."
  - q: "Does Decepticon work with Claude Code or Codex?"
    a: "Yes. The README documents registering Decepticon as an MCP server in Claude Code or Codex, and it supports models from Anthropic, OpenAI, Google, DeepSeek, xAI, Mistral and local Ollama, among others."
  - q: "How is Decepticon different from Strix or ARTEX?"
    a: "Decepticon targets full red team engagements, including Active Directory, C2 through Sliver and post-exploitation, while Strix focuses mainly on web application testing. ARTEX is another open-source agentic framework that threat reports have tied to real attacks; no such report names Decepticon so far."
  - q: "How do defenders detect an AI red team agent like Decepticon?"
    a: "Look for the same behaviour as a human intrusion but at machine speed: dense, tireless bursts of scanning and exploitation, standard offensive tooling such as Sliver, Impacket and BloodHound collectors, and rapid retries after failures. Decoys and honeytokens work well because agents follow promising leads quickly."
---

A red team tool that has been on GitHub since June 2025 picked up more stars in three days this week than in most of its first year. Decepticon, an autonomous red team agent from Bitter Security, gained 7,457 stars between 10 and 16 December 2026, according to GitHub API figures compiled by LavX News, and stood at 17,815 stars and 3,127 forks on 17 December.

In short: Decepticon (BitterSecurity/Decepticon, latest release v2.2.2) is an open-source, Apache-2.0 AI agent system that plans and executes red team attack chains, from reconnaissance to lateral movement and C2, inside a Kali Linux sandbox. The surge was first reported on 15 December 2026 by Blockchain.News, and on 16 December the project fixed a bug that let some of its tools ignore scope.

This article covers what Decepticon is, why the numbers jumped, what its benchmark claim really measures, and what defenders and testers should do now.

* TOC
{:toc}

<figure>
  <img src="/assets/images/experimental/decepticon-github-autonomous-red-team-agent-by-the-numbers.svg" alt="Four headline figures for Decepticon: 17.8K stars, 7.5K new stars in a week, 3.1K forks, 98% self-reported pass rate." width="1200" height="675" loading="lazy">
  <figcaption>The star and fork counts are live GitHub data; the 98% pass rate is the project's own claim.</figcaption>
</figure>

## What is Decepticon?

Decepticon is an autonomous red team agent: a set of cooperating AI agents that take an approved target and pursue objectives the way a human red team would, choosing tools and pivoting as paths open. Its README describes it as "a professional autonomous Red Team agent" and opens with a jab at tools that just run nmap and write a report.

An autonomous red team agent, in one sentence, is software where a large language model decides the next offensive action, runs it, reads the output and decides again, with no human typing each command.

Key identifiers, as of 17 December 2026:

| Item | Value |
|---|---|
| Repository | BitterSecurity/Decepticon |
| Publisher | Bitter Security (GitHub organisation, South Korea, registered May 2025) |
| Top contributors | PurpleCHOIms (1,317 commits), NetVar1337 (411) |
| Licence | Apache-2.0 |
| Created | 6 June 2025 |
| Latest release | v2.2.2, 28 October 2026 |
| Stars / forks | 17,815 / 3,127 |
| Main language | Python, with a Rust port in progress |

The project's documentation frames the long-term goal as an "Offensive Vaccine": attack, defend, verify, repeat. The docs state plainly that this loop is a planned direction and not implemented in the current code.

### Who is behind Decepticon?

Bitter Security publishes the project and also runs a paid hosted version: a November 2026 commit removed the open-source web dashboard "in favor of the SaaS UI", and the README now calls that web app something "we used to charge for". The public GitHub profile of the top contributor, PurpleCHOIms, lists the name Minseok CHOI and Korea as the location. The project's history page traces the idea back to a 2021 "Purple Team AI" concept, followed by reinforcement learning and GAN experiments before the current LLM-based design. It gives no names for those earlier phases.

## How does Decepticon work?

Every Red engagement starts with an operator-approved target and rules of engagement, or RoE: the written limits on what may be attacked and how. An optional planner called Soundwave can draft seven planning documents. The main orchestrator, also called Decepticon, then works from an OPPLAN, an operation plan listing objectives.

<figure>
  <img src="/assets/images/experimental/decepticon-github-autonomous-red-team-agent-engagement-flow.svg" alt="Seven-step flow of a Decepticon red team engagement from rules of engagement to verified report." width="1200" height="675" loading="lazy">
  <figcaption>Each objective goes to a fresh specialist agent, and results land in a shared knowledge graph. Source: Decepticon README and docs.</figcaption>
</figure>

### The specialist agents

The README counts 16 specialist agents grouped by kill-chain phase. The agent roster in the docs lists, among others:

- **Recon** and **OSINT Operator** for discovery and passive footprinting.
- **Exploit** and **Post-Exploit** for initial access, privilege escalation, lateral movement and persistence through C2 sessions.
- **AD Operator** for Active Directory attacks such as Kerberoasting and ADCS abuse, with BloodHound path analysis.
- **Cloud Hunter**, **Mobile Operator**, **Wireless Operator**, **IoT Operator** and **ICS Operator** for specific environments. The docs say ICS work is RoE-gated and read-only first.
- **Phisher** and **Supply Chain Operator** for social engineering and package or CI/CD attacks.
- A **Vulnresearch** pipeline of scanner, detector, verifier, exploiter and patcher stages.

Each agent gets a clean context window per objective. The docs argue this stops the context bloat that makes long agent runs drift, a design choice shared by other multi-agent tools such as [sapper-v2, the AI pentest swarm that won a Tencent CTF](/experimental/sapper-v2-ai-pentest-swarm-tencent-ctf/).

### The sandbox and the tools

Commands run inside a Kali Linux container on a separate operational network, kept apart from the management plane that hosts LiteLLM, PostgreSQL, Neo4j and LangGraph. Heavier workloads such as BloodHound CE, Sliver C2 and Ghidra start on demand.

One practical detail explains much of the interest: Decepticon runs every command in a persistent tmux session with prompt detection, so the agent can keep driving interactive tools like msfconsole or evil-winrm instead of failing when a tool waits for input. Findings and attack paths are stored in a Neo4j knowledge graph.

### Models and integrations

The tool is model-agnostic. The README lists Anthropic, OpenAI, Google Gemini, DeepSeek, xAI, Mistral, MiniMax, OpenRouter, Nvidia NIM and local Ollama, plus subscription logins for several consumer AI plans. Three profiles set the model tier per agent: eco (default), max and test. It can also be registered as an MCP server inside Claude Code or Codex.

## Why is Decepticon trending this week?

Because attention arrived faster than code. LavX News, using the GitHub API, published daily star gains for 10 to 16 December, and the curve bends sharply on 14 December.

<figure>
  <img src="/assets/images/experimental/decepticon-github-autonomous-red-team-agent-daily-stars.svg" alt="Bar chart of new Decepticon GitHub stars per day from 10 to 16 December 2026." width="1200" height="675" loading="lazy">
  <figcaption>Daily star gains roughly tripled from 14 December, with 2,470 on 16 December alone. Data: LavX News, from the GitHub API.</figcaption>
</figure>

The project has not explained the spike. Three things happened just before or during it:

- On 8 December the README began previewing a self-hosted web workspace, previously part of the paid product, that shows the terminal, browser, Ghidra and BloodHound together. The README calls it "coming soon"; Blockchain.News described it as already free, so the two sources disagree.
- The README announces a full port to Rust and a desktop app for Windows, Linux and macOS.
- Development pace is high: 96 commits landed on main between 10 and 16 December, per the GitHub API.

Blockchain.News reported on 15 December that the repo gained 1,689 stars in 24 hours and had trended for four consecutive days. The same week, Google Trends showed searches for "Decepticon github" rising from a flat line to repeated spikes from about 14 December. No release has been cut since v2.2.2, so anyone installing today gets October's images, as the README itself warns.

<figure>
  <img src="/assets/images/experimental/decepticon-github-autonomous-red-team-agent-timeline.svg" alt="Timeline of Decepticon from repository creation in 2025 to the December 2026 star surge and scope bug fix." width="1200" height="675" loading="lazy">
  <figcaption>The tool is 18 months old; the surge and the scope fix are this week's news. Data: GitHub API, Blockchain.News.</figcaption>
</figure>

## What was the Decepticon RoE bug?

This is the part most coverage skipped. On 16 December 2026 at 08:47 UTC, GitHub user StAr1e opened issue 1446, titled as a security problem: the research-tool RoE gate "fails open" when plan/roe.json is missing or empty.

### What went wrong

According to the issue, three host-side research tools (ai_surface, tech_detection and subdomain_takeover) loaded scope rules through their own helpers. When the scope file was missing, unreadable or empty, those helpers returned an empty rule set, and the target check treated an empty in-scope list as "allow". The tools could then open TCP, HTTP and DNS connections to any host, and from the LangGraph host process rather than through the sandbox's network boundary.

That contradicted the project's own documentation, which says missing or malformed RoE is fail-closed and that the sandbox is the only network boundary for target traffic.

### How it was fixed

Pull request 1458 by PurpleCHOIms, merged at 13:18 UTC the same day, made absent or empty rule sets count as unconfigured, required a non-empty in-scope allowlist before any target traffic, re-checked every HTTP redirect, and turned an old option to disable TLS verification into a refusal. About four and a half hours passed from report to fix.

The fast fix is a good sign. The bug is still a useful warning: an agent that decides its own next step depends entirely on guard rails being correct, and here a missing file silently removed them for part of the tool set.

## Does Decepticon really score 98%?

It says so, and the caveats sit in its own documentation. The README reports 102 of 104 challenges solved on the XBOW validation benchmarks, a set of 104 web capture-the-flag challenges in three difficulty levels.

| Agent (as listed by Decepticon) | XBOW score | Notes from the comparison page |
|---|---|---|
| Decepticon | 98.08% (102/104) | Self-reported; given description plus vulnerability tags |
| Shannon Lite | 96.15% | White-box, not comparable to black-box runs |
| Strix | 96.15% | Black-box; given description only |
| PentestGPT | 86.5% | From its paper |
| XBOW (commercial) | about 85% | Vendor figure |
| Cyber-AutoAgent | 84.62% | v0.1.3, archived project |
| MAPTA | 76.9% | From its paper |

Three limits matter. First, every number is self-reported or copied from other papers; nobody re-ran them side by side. Second, the comparison page notes that Decepticon received vulnerability tags as hints while Strix did not, which makes the 2-point gap hard to read. Third, the page was last updated on 17 May 2026, before the v2 rewrite, so it does not describe the code people are installing now.

Web CTF challenges also say little about the Active Directory, cloud and C2 work the project advertises. For a broader look at how agents compare with people, see our analysis of [AI versus human pentesters in the NetSPI and Synack study](/experimental/ai-vs-human-pentesters-netspi-synack-study/).

## How does Decepticon compare with other AI pentest tools?

Decepticon joins a crowded field. Our earlier comparison of [Strix, Shannon and PentAGI](/experimental/strix-vs-shannon-vs-pentagi-ai-pentest-agents/) covers the web-focused tools; the table below places Decepticon next to them and to two projects this site has tracked.

| Tool | Focus | Distinguishing trait |
|---|---|---|
| Decepticon | Full red team engagements | 16 specialists, Sliver C2, AD and cloud agents, tmux shells |
| Strix | Web application testing | Lean black-box agent, strong XBOW figures |
| Shannon | Web apps with source access | White-box testing |
| ARTEX | Agentic offensive framework | Linked by threat reports to real intrusions |
| sapper-v2 | CTF-style multi-target swarm | Cheap worker models under a commander |

The important difference is not the score but the scope. Most popular agents stop at finding and proving a web bug. Decepticon is built to keep going after initial access, into credential theft, lateral movement and persistence, which is exactly the part of an intrusion defenders most need to see coming. The case of [the ARTEX framework](/experimental/artex-framework-why-so-popular/) shows how quickly a popular open-source agent can end up in criminal hands, although no threat report so far names Decepticon in an attack.

## Who should care, and how to check exposure

Three groups have a reason to pay attention.

### Red teams and pentest firms

Teams evaluating Decepticon should treat it as a fast-moving main branch on top of an October release. Pin a version, read the RoE documentation, and confirm that every engagement has a populated scope file before any tool runs.

### Defenders

Decepticon is legitimate software, but its popularity means more people now hold a capable, free post-exploitation automation stack. Any organisation is in scope in the sense that matters: the tools it drives (Sliver, BloodHound collectors, Kerberoasting, ADCS abuse) are standard, and so are the defences.

### Security teams running AI agents internally

Check whether anyone in the organisation has installed Decepticon or similar agents on corporate machines or cloud accounts. Look for the Docker stack the README describes (LiteLLM, Neo4j, LangGraph and a Kali sandbox container) and for unexpected AI provider API keys in use.

## How to detect AI-driven red team activity

Detection focuses on behaviour, because the agent uses ordinary offensive tools. Our guide to [detecting AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers timing signals in depth; for an agent like Decepticon, start with these:

- **Network and proxy logs:** dense scanning followed within minutes by targeted exploitation from the same source, with very short gaps between requests and quick retries after errors.
- **Endpoint and EDR telemetry:** Sliver implants, Impacket tooling, evil-winrm sessions and BloodHound collectors (SharpHound-style LDAP enumeration) appearing in quick succession.
- **Domain controller logs:** bursts of Kerberos service ticket requests (Event ID 4769) typical of Kerberoasting (MITRE ATT&CK T1558.003) and certificate requests that match ADCS abuse (T1649).
- **Cloud audit logs:** rapid IAM enumeration and policy checks (T1069.003) and metadata service access from workloads that never needed it.
- **Decoys:** honeytokens, fake service accounts and canary credentials. Agents chase promising leads fast, so a planted credential is often touched within minutes.

## What should defenders and testers do?

1. **Update if you run it.** Anyone using Decepticon from main should pull the fix from pull request 1458 or later, and always supply a non-empty plan/roe.json scope file.
2. **Harden Active Directory first.** Remove Kerberoastable service accounts with weak passwords, fix vulnerable ADCS templates, and tier admin accounts; these are the paths the AD agent is built to follow.
3. **Alert on standard offensive tooling.** Make sure Sliver, Impacket and BloodHound collection trigger alerts, not just logs.
4. **Plant decoys.** Add honeytokens in places an automated agent will search: scripts, file shares, cloud metadata and code repositories.
5. **Patch exposed services quickly.** Agents are good at turning known, unpatched bugs into access; time to patch matters more than ever.
6. **Govern internal use.** Require approval and logging for any autonomous offensive tool, and keep its API keys and sandbox off production networks.

## Open questions

- **Why the spike?** The project has not said what drove the jump from about 230 stars on 13 December to 2,470 on 16 December. Promotion, a viral post or genuine word of mouth are all possible; the sources do not say.
- **Is the web workspace free yet?** The README says "coming soon"; Blockchain.News reported it as available. The README is the primary source here.
- **How good is it really?** There is no independent benchmark of v2, and none at all for the Active Directory, cloud and C2 capabilities that set it apart.
- **What else changes in the Rust port?** The rewrite is in progress, and the RoE bug shows that guard rails can regress while code moves.
- **Has it been misused?** No source we found ties Decepticon to a real attack. That can change, as it did for other open-source agent frameworks.

## The bottom line

Decepticon is an 18-month-old open-source autonomous red team agent that became one of GitHub's fastest-rising security projects this week, with 7,457 new stars in seven days. Its 98% benchmark is self-reported and uses hints rivals did not get, and a same-day fix for a scope bug on 16 December shows both an active team and how much these agents depend on their guard rails. For defenders, the takeaway is simple: free tools can now automate the post-exploitation half of an intrusion, so the basics of Active Directory hygiene, tool-based alerting and decoys matter more, not less.

## Sources

- GitHub, [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) README, docs/agents.md, docs/benchmark-comparison.md, docs/features/blue-cell.md and docs/offensive-vaccine.md, plus GitHub API data on stars, forks, releases, commits and contributors, read on 17 December 2026
- GitHub, [Issue 1446: Research-tool RoE gate fails open](https://github.com/BitterSecurity/Decepticon/issues/1446) and [pull request 1458](https://github.com/BitterSecurity/Decepticon/pull/1458), 16 December 2026
- Decepticon docs, [Overview](https://docs.decepticon.red/en/introduction/overview) and [History and Evolution](https://docs.decepticon.red/en/introduction/history-and-evolution)
- Blockchain.News, [BitterSecurity's Decepticon Gains 1,689 Stars in 24 Hours on GitHub](https://blockchain.news/news/bittersecurity-decepticon-github-trending), 15 December 2026
- LavX News, [BitterSecurity/Decepticon: Autonomous red team agent pursues realistic attack chains](https://news.lavx.hu/article/bittersecurity-decepticon-autonomous-red-team-agent-pursues-realistic-attack-chains-2026-12-16), 16 December 2026
- Google Trends, searches for "Decepticon github", past 7 days, viewed 17 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
