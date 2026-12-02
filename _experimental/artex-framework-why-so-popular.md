---
title: "What Is the ARTEX Framework? The AI Pentest Tool Explained"
short_title: "ARTEX framework"
description: "ARTEX framework explained: the open-source AI pentest tool by Autumn-27, its forks (RuoJi6/ARTEX, Hinln/ARTEX), who uses it in attacks and how to detect it."
date: 2026-11-28
last_modified_at: 2026-12-02
order: 1
image: /assets/images/experimental/artex-framework.png
image_alt: "ARTEX framework: an open-source AI agent framework for autonomous penetration testing"
tags: [ARTEX, offensive AI, AI pentesting, agentic AI, threat intelligence, AntiFox]
tldr:
  - "ARTEX is an open-source, self-hosted framework where LLM agents plan and run a full penetration test with almost no human input."
  - "Its author pulled the original repository in October 2026 after widespread abuse. The largest community fork alone passed 23,800 GitHub stars within seven weeks."
  - "Check Point counted 2,557 systems hosting ARTEX. Microsoft says six threat groups use it, including Chinese and North Korean state-linked actors."
  - "It brings no new attack techniques. It wins on speed and persistence, so the defence is still credentials, patching and exposure, done faster."
faq:
  - q: "What is the ARTEX framework?"
    a: "ARTEX is an open-source, self-hosted platform that uses large language model agents to run penetration tests autonomously. Google describes it as a multi-agent pentesting and command-and-control platform written in Go with a built-in web console."
  - q: "Who created ARTEX and is it still available?"
    a: "It was published on GitHub in July 2026 by a developer using the handle Autumn-27. Google reports that the creator took the original repository down in October 2026 because of threat actor abuse. The code is AGPL-3.0 licensed, so community forks continue to circulate."
  - q: "Is ARTEX malware?"
    a: "No. It is a penetration testing framework built from standard security tools and an LLM orchestration layer. Like Metasploit or Cobalt Strike before it, the same tool is used by authorised testers and by attackers."
  - q: "What is AntiFox?"
    a: "AntiFox is a fork of ARTEX with a Chinese-language interface. Arctic Wolf observed attackers hosting it on Alibaba Cloud and using it against web applications and AWS environments."
  - q: "How do I detect ARTEX activity?"
    a: "Look for the behaviour, not the binary: bursts of tool execution a few seconds apart, wide credential validation across many cloud services from one identity, and exposed operator consoles. Public detection rule sets from Elastic and ThreatDefence cover ARTEX and similar frameworks."
---

The ARTEX framework is an open-source AI penetration testing tool, first published on GitHub in July 2026 by a developer using the handle Autumn-27, in which LLM agents plan and run a full pentest with almost no human input. The original Autumn-27/ARTEX repository was taken down in October 2026, and the code now lives on in community forks such as RuoJi6/ARTEX and Hinln/ARTEX.

Four months ago almost nobody had heard of ARTEX. Today it is named in threat reports from Google, Microsoft, Check Point and Arctic Wolf, and its forks collect tens of thousands of GitHub stars. This article explains what ARTEX is, why it spread faster than any offensive tool in recent memory, and what that means if you are the one defending.

## What is ARTEX?

ARTEX is an open-source framework that lets large language model (LLM) agents run a penetration test on their own. You give it a target and a goal. It does the reconnaissance, picks the tools, runs them, reads the output and decides the next step.

[Google's Threat Intelligence Group](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks) describes it as an autonomous multi-agent pentesting and command-and-control platform, written in Go, with an embedded Next.js web console and six specialised sub-agents that split the attack lifecycle between them.

[Microsoft's write-up](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) gives the clearest picture of the loop inside:

1. A **planner agent** keeps reviewing a knowledge graph of discovered assets and findings.
2. It writes short attack directions, which ARTEX calls **intents**.
3. **Worker agents** claim those intents and carry them out with a real shell and standard offensive tools.
4. Results go back into the graph, and the planner picks the next move.

That loop is the whole trick. No single step is new. What is new is that nobody has to sit at the keyboard between steps.

<figure>
  <img src="/assets/images/experimental/artex-framework-why-so-popular-agent-loop.svg" alt="Four-step diagram of the ARTEX loop: planner, intents, worker agents and results returning to the graph." width="1200" height="675" loading="lazy">
  <figcaption>The loop repeats with no human between steps, which is the new part. Source: Microsoft's write-up.</figcaption>
</figure>

## A short timeline

| When | What happened |
|:--|:--|
| July 2026 | ARTEX is published on GitHub by a developer known as Autumn-27 |
| October 2026 | The creator takes the original repository down, citing abuse (per Google). Forks appear within days |
| 5 November | Microsoft documents an agentic framework going from a leaked GitHub secret to Azure Key Vault exfiltration in five minutes |
| 12 November | Arctic Wolf reports AntiFox, an ARTEX fork, used against AWS environments |
| 25 November | Microsoft says six threat groups have adopted ARTEX, including Chinese and North Korean state-linked actors |

<figure>
  <img src="/assets/images/experimental/artex-framework-why-so-popular-timeline.svg" alt="Timeline of ARTEX from its July 2026 publication to Microsoft's 25 November report." width="1200" height="675" loading="lazy">
  <figcaption>ARTEX went from first publication to six tracked threat groups in about four months.</figcaption>
</figure>

## Why did ARTEX get so popular?

### 1. It turns a goal into an intrusion attempt

Classic tooling needs an operator who knows which tool to run next. ARTEX needs a sentence. GitGuardian's researchers summed it up when analysing the AntiFox fork: attackers can now hand an agent a goal in plain language. That lowers the skill floor for criminals and removes the boring 80% of the job for skilled operators.

### 2. It is self-hosted and model-agnostic

ARTEX runs on your own server and talks to whatever LLM endpoint you configure. There is no vendor account to ban and no usage policy sitting between the operator and the model. For a legitimate red team that means client data stays in-house. For an attacker it means nothing to shut off.

### 3. The takedown multiplied it

When the original repository disappeared in October, the AGPL-3.0 licence meant anyone holding a copy could republish it. They did. GitHub's API shows the result as of 28 November 2026:

| Fork | Stars | Notes |
|:--|--:|:--|
| BaaRai/ARTEX | 23,864 | "Community continuation", created 8 October |
| jiwoochris/artex-global | 5,227 | English default, with Korean, Chinese, Spanish and Japanese |
| RuoJi6/ARTEX | 2,728 | Maintainer says they are the original repository developer |
| Hinln/ARTEX | 1,834 | Source backup of v0.3.15 with commit history |
| AntiFox-AI/antifox | 928 | Chinese-language derivative seen in attacks |

One repository became dozens, in five languages. Removing the upstream did not remove the tool. It removed the single place where anyone could have added guardrails.

<figure>
  <img src="/assets/images/experimental/artex-framework-why-so-popular-fork-stars.svg" alt="Bar chart of GitHub stars on five ARTEX forks, led by BaaRai/ARTEX with 23,864." width="1200" height="675" loading="lazy">
  <figcaption>The largest fork holds 23,864 stars, far above the other forks. Data: GitHub API, 28 November 2026.</figcaption>
</figure>

### 4. Speed that humans cannot match

Stingrai's comparison of agent frameworks, citing Google's telemetry, notes ARTEX tool executions arriving in bursts 2 to 25 seconds apart. Microsoft observed campaigns reaching privileged access in under three hours. An agent does not get tired, bored or distracted at 4 a.m.

### 5. It works well enough

Check Point Research found **2,557 systems hosting ARTEX, 1,608 of them live and reachable from the internet**. One campaign alone produced 400,791 agent messages across 292 objectives ([Security Boulevard's summary](https://securityboulevard.com/2026/11/attackers-are-using-agentic-ai-offensive-tools-to-automate-intrusions/) has the breakdown). At that volume a modest success rate still means a lot of compromised hosts.

## Who is using it?

Microsoft's 25 November report names six groups. Coverage by [Infosecurity Magazine](https://www.infosecurity-magazine.com/news/chinese-north-korea-artex/) and others lists China-linked Salt Typhoon, Crystal Typhoon and Storm-0940, North Korea-linked Onyx Sleet and Pearl Sleet, and at least one financially motivated cluster. Targets include cloud environments, IT management software and financial institutions.

Arctic Wolf's [AntiFox analysis](https://github.com/rtkwlf/wolf-tools) shows what an agent-driven cloud intrusion looks like in the logs: valid IAM credentials used to enumerate dozens of AWS services, a successful `GetSecretValue` call against a production secret, an ASPX web shell on an IIS server, and S3 objects read, copied and deleted. AWS stated that its services worked as designed and the credentials came from customers' own compromised applications.

## The part the headlines skip: it also fails a lot

ARTEX is not magic, and the same reports say so.

- Microsoft stresses that ARTEX introduces **no new techniques**. It chains common, existing pentest tools.
- Check Point describes a cryptocurrency theft campaign that earned its operator **exactly $0**, because the agents mistook successful API responses for successful theft.
- Operators keep leaving their own consoles exposed without authentication, which is how researchers get such detailed visibility in the first place.

The realistic reading: ARTEX makes average attacks cheaper and far more numerous. It does not make them smarter.

## What defenders should do

The attack surface ARTEX exploits is the one you already know about. The difference is how quickly it gets found.

- **Kill long-lived credentials.** Most documented ARTEX intrusions start with a valid key. Keep access keys out of application configs, rotate what has leaked, and scan your own repositories before an agent does.
- **Harden cloud identity.** AWS recommends least-privilege IAM, enforcing IMDSv2 on EC2 and enabling GuardDuty.
- **Patch internet-facing systems on a shorter clock.** Agents retry known CVEs endlessly and at no cost.
- **Detect the tempo.** Dozens of services enumerated by one identity in minutes, or tool executions seconds apart around the clock, is not a human.
- **Use the public detections.** [Elastic Security Labs](https://www.elastic.co/security-labs/threat-command/agentic-offensive-frameworks-detection-artex) has published detection guidance for agentic frameworks, and the open [ThreatDefence rule set](https://github.com/ThreatDefence/agentic-attack-detections) ships Sigma, KQL, Suricata and YARA content for ARTEX and its relatives.
- **Run it against yourself first.** If you have authorisation and a lab, point an agent framework at your own perimeter. Whatever it finds in an afternoon, someone else's instance will find too.

## The bottom line

ARTEX is popular for the same reason Metasploit became popular twenty years ago: it packaged expert workflow into something anyone can run. The new element is autonomy. An exposed service that used to wait weeks for a human to notice it now waits hours for an agent to try everything against it.

The fundamentals have not changed. The time you have to get them right has.

## Sources

- Google Threat Intelligence Group, [ARTEX and Friends: Enter Agentic Offensive Frameworks](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)
- Microsoft Security, [What defenders need to know about ARTEX](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) (25 November 2026)
- Security Boulevard, [Attackers are Using Agentic AI Offensive Tools to Automate Intrusions](https://securityboulevard.com/2026/11/attackers-are-using-agentic-ai-offensive-tools-to-automate-intrusions/) (12 November 2026), summarising Check Point, Arctic Wolf, GitGuardian and Microsoft
- Infosecurity Magazine, [Chinese, North Korean Hackers Adopt ARTEX AI Offensive Framework](https://www.infosecurity-magazine.com/news/chinese-north-korea-artex/)
- Cloud Security Alliance, [ARTEX and Its Forks: Agentic Pentest Frameworks as Attack Infrastructure](https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-agentic-pentest-frameworks-in-the-wi/)
- Stingrai, [Open-Source AI Pentest Agents Compared](https://www.stingrai.io/blog/open-source-ai-pentest-agents-compared-2026) (13 November 2026)
- GitHub star counts read from the GitHub API on 28 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
