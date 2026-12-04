---
title: "ARTEX Financial Campaign: 100 Firms, 6,028 Findings"
short_title: "ARTEX Financial Campaign"
description: "The ARTEX financial campaign hit about 100 firms in five weeks, 80% in finance. Sophos read it all from an open server: 6,028 findings, 16 tasks at once."
date: 2026-12-04
order: 288
image: /assets/images/experimental/artex-financial-campaign-sophos-100-organisations.png
image_alt: "ARTEX financial campaign: AI agents aimed at about 100 banks, payment and crypto firms"
tags: [ARTEX financial campaign, ARTEX, Sophos CTU, AdaptixC2, offensive AI, SQL injection, financial sector security]
tldr:
  - "Sophos Counter Threat Unit published on 2 December 2026 an analysis of an ARTEX campaign against about 100 organisations between 9 October and 11 November 2026."
  - "About 80% of the 103 named targets are financial firms and 75% are payment or digital-asset platforms, with a cluster in Southeast Asia, including at least seven Indonesian providers."
  - "The operators left a Python web server open on the campaign host, exposing 143 task records, 6,028 agent findings, admin scripts and an AdaptixC2 backdoor."
  - "No zero-day was needed: blind SQL injection, overprivileged database accounts, linked servers, xp_cmdshell and secrets in config files and Git history did the work."
faq:
  - q: "What is the ARTEX financial campaign?"
    a: "It is Sophos CTU's name for an intrusion campaign that used the ARTEX agentic offensive framework against about 100 organisations between 9 October and 11 November 2026. About 80% of the named targets are in financial services, mostly payment and digital-asset platforms."
  - q: "Who is behind the ARTEX financial campaign?"
    a: "Sophos says there is insufficient evidence to attribute it to a known group. The prompts are in simplified Chinese and many tasks exclude mainland Chinese IP ranges, but Sophos says language shows the operators' working language, not their affiliation or nationality."
  - q: "How did Sophos find the ARTEX campaign data?"
    a: "An operator left a Python SimpleHTTPServer running on port 9999 of the campaign host 85.202.161.25, serving its /tmp directory. That exposed the task database, findings, per-target reports, admin scripts, a private key and a Windows backdoor."
  - q: "Did the ARTEX financial campaign steal data or deploy ransomware?"
    a: "Sophos found no evidence in the exposed data of bulk exfiltration, ransomware, extortion or crypto theft. It warns that the campaign still built an inventory of working access paths, credentials and network maps for about 100 organisations."
  - q: "Which AI models did the ARTEX operators use?"
    a: "A gateway on port 8888 called 'Azure AI Key Proxy' advertised DeepSeek-V4-Flash, GPT-4o-mini and GPT-5-mini and managed a pool of API keys. The records do not show which model handled which task."
  - q: "Is ARTEX malware?"
    a: "No. Sophos describes ARTEX as an agentic offensive framework, not a malware family. It directs LLM agents that run ordinary recon and exploitation tools. The backdoor found on the same server was AdaptixC2, a separate open-source C2 framework."
  - q: "How do you detect the ARTEX financial campaign?"
    a: "Sophos points to database telemetry: time-delay SQL constructs, server-role checks by application accounts, xp_cmdshell use, new MySQL user-defined functions and statements over linked servers. Also watch for out-of-band DNS callbacks from app and database servers, and the two published IP addresses."
---

One forgotten command left an entire AI-driven hacking campaign readable on the open internet. Sophos researchers browsed the operators' own scratch folder and found every task, every target and every finding their ARTEX agents had logged against about 100 banks, payment apps and crypto platforms.

The ARTEX financial campaign is an intrusion campaign that used ARTEX, an open-source agentic offensive framework, against roughly 100 organisations between 9 October and 11 November 2026. Sophos Counter Threat Unit (CTU) first reported it on 2 December 2026. About 80% of the 103 named targets are financial firms, and the agents chained old, well-known weaknesses rather than any new vulnerability. Sophos does not attribute the campaign to any known group.

* TOC
{:toc}

## What is the ARTEX financial campaign?

It is a campaign of 143 automated intrusion tasks that Sophos CTU reconstructed from data the operators exposed by mistake. Sophos found the server in November 2026 and published its analysis, titled "Access granted: Backstage at an ARTEX financial campaign", on 2 December 2026. Daily CyberSecurity and The Hacker News covered it in the following two days.

ARTEX itself is the engine. Sophos calls it an agentic offensive framework (AOF): software that gives large language model (LLM) agents a target domain and a goal, then lets them run conventional recon and exploitation tools on their own. Given one domain, ARTEX can enumerate subdomains, fingerprint services, match known CVEs, harvest credentials and try to reach remote code execution.

If ARTEX is new to you, our explainer on [what the ARTEX framework is and why attackers adopted it](/experimental/artex-framework-why-so-popular/) covers its origins.

<figure>
  <img src="/assets/images/experimental/artex-financial-campaign-sophos-100-organisations-key-numbers.svg" alt="Four headline figures from the ARTEX financial campaign: 103 targets, 143 tasks, 6,028 findings, 16 concurrent tasks" width="1200" height="675" loading="lazy">
  <figcaption>The exposed task database shows a campaign run like a work queue, not a one-off attack. Data: Sophos CTU.</figcaption>
</figure>

## Background: why ARTEX matters now

ARTEX has been the most visible AI attack tool of the autumn. Daily CyberSecurity, citing Critical Start and GoSecure, reports that its author pulled ARTEX from GitHub on 8 October 2026 because of abuse, while forks and a paid build stayed online. The same outlet says the FBI issued a FLASH alert about it on 13 November.

Several vendors have already tied ARTEX to real intrusions. CrowdStrike linked it to the China-nexus group VAPOR PANDA, which we covered in [VAPOR PANDA's 200-target ARTEX campaign](/experimental/vapor-panda-artex-ai-agents-200-organisations/). Microsoft published hunting guidance, summarised in our [ARTEX detection guide](/experimental/artex-detection-microsoft-hunting-guide/).

What makes the Sophos report different is the view from the operator's side. Most reports reconstruct an attack from victim logs. Here, Sophos read the attackers' own task records, prompt templates and scorekeeping.

## How did Sophos find the campaign data?

The operators exposed it themselves. Port 9999 on the host 85.202.161.25 ran a Python SimpleHTTPServer, a one-line web server that publishes a browsable list of files in the folder it starts in.

Sophos noticed folders such as .X11-unix and .ICE-unix in the listing. Those are standard contents of /tmp on Linux, so the server was sharing the machine's scratch directory. Sophos concludes an operator almost certainly started an ad hoc web server there and forgot it.

Everything stored in /tmp became public: the task database, aggregated findings, per-target report folders, the operators' admin scripts, a private key and a Windows backdoor.

### What else ran on the server?

Port 8888 served an OpenAI-compatible API that called itself "Azure AI Key Proxy" version 1.0.0. It advertised three models, DeepSeek-V4-Flash, GPT-4o-mini and GPT-5-mini, and its health endpoint reported on a key pool. In plain terms, it was a gateway that rotated through a set of LLM API credentials.

The admin scripts showed ARTEX installed under /opt/artex/, with folders for tasks, agent transcripts, logs, a "skills" module and a retest directory. The orchestrator ran in a container with an authenticated admin API on loopback port 8787.

### A second operator host

Sophos linked a second server, 45.249.89.172, through the same gateway fingerprint on port 8888. That host also looked like a C2 team server, the central server operators use to command implants. Sophos lists Go-style "404 page not found" replies on several ports, self-signed certificates with the common name "dc-https-443" and an odd SSH banner on port 54444.

## Who was targeted?

Financial firms, overwhelmingly. After cleaning the data, Sophos counted 103 distinct named organisations, plus 25 task records with an empty name field.

- 80% of named targets are in financial services.
- 75% are specifically digital-asset or payment platforms.
- At least 14 are headquartered in, or mainly serve, Southeast Asia.
- At least seven are Indonesian payment, e-wallet and digital banking providers.

Other Southeast Asian targets sat in Thailand, Vietnam, the Philippines and Malaysia, with more in the Middle East, South Asia and West Africa. Sophos thinks gaming and gambling firms appear because they rely on payment intermediaries and cryptocurrency, not because they were a separate focus. Sophos does not name any victim.

### How the operators fed the queue

Tasks were created on 26 different days, with a peak of 12 new targets in one day. Sophos saw no clear phases: crypto, payments, banking and gaming targets were hit in parallel, and some were revisited with revised prompts. Sophos reads this as a continuously fed queue, not planned waves.

<figure>
  <img src="/assets/images/experimental/artex-financial-campaign-sophos-100-organisations-timeline.svg" alt="Timeline of the ARTEX financial campaign from the first task on 9 October to the Sophos report on 2 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The campaign ran for five weeks and three tasks were still active when the data was exposed. Data: Sophos CTU.</figcaption>
</figure>

## How did the ARTEX agents run the campaign?

Each job was a "task record": a target, a goal in natural language, a prompt template, a status, a running token count, findings by severity, and two numbers for goals met versus goals set. The operators defined success, and the framework decided for itself when it had reached it.

Figures from the task database, which Sophos published as a screenshot, show the scale:

| Metric | Value |
|---|---|
| Task records | 143 (134 done, 6 paused, 3 running) |
| Activity window | 9 Oct to 11 Nov 2026 |
| Peak concurrency | 16 tasks, on 5 Nov 2026 |
| Median task duration | 3.4 hours |
| Goals recorded as met | 338 of 351 |
| Tasks with every goal met | 114 of 124 |
| Findings logged | 6,028 |
| Prompt tokens | about 44.9 billion, 62% served from cache |
| Output tokens | about 443 million |

Sophos stresses that the token numbers come from the framework's own counters and are not verified. Output was only about 1% of the total, which Sophos says fits a long tool-calling loop that resends a big working context at every step.

### Prompts with "iron law" rules

Task metadata is in simplified Chinese. One recurring template is described as a one-stop, full-process penetration template with "iron law constraints" added. Goals were blunt: 126 of 143 records aimed for remote code execution or CVE validation, and 111 aimed for internal network access.

The "iron law" guardrails, present in 130 records, were mostly restrictive. They banned scanning unauthorised addresses and internet-wide scanning, limited databases to read-only queries, forbade backdoors, config changes and restarts, and kept request rates low to avoid web application firewalls. Code execution had to be proven with a harmless out-of-band callback, such as a unique DNS lookup.

Sixty-four records told the agent to skip mainland Chinese IP ranges, several pointing to a local list at /etc/ispip.clang.cn/all_cn.txt.

## What did one ARTEX attack chain look like?

Sophos describes its best-evidenced case step by step. One continuously running task mapped more than 30 subdomains of a target and found an internet-facing integration API. It then used a Boolean oracle, sending pairs of true and false inputs and comparing the replies, to confirm a blind SQL injection.

Blind SQL injection is a flaw where an attacker cannot see query results directly, but can infer them from how the application responds or how long it takes.

From there the agent confirmed the database was Microsoft SQL Server and that the application's account held sysadmin rights. It found an existing linked-server trust, a configured connection that lets one SQL Server run queries on another, and used it to execute commands on a second host.

<figure>
  <img src="/assets/images/experimental/artex-financial-campaign-sophos-100-organisations-attack-chain.svg" alt="Six-step ARTEX attack chain from subdomain mapping through blind SQL injection to command execution on a linked server" width="1200" height="675" loading="lazy">
  <figcaption>Each stage was conditioned on the previous result, with no operator direction. Redrawn from Sophos CTU's description.</figcaption>
</figure>

A second branch of the same engagement went from an exposed administration console to credentials in its config file, then to command execution on an end-of-life MySQL server through user-defined functions, and finally to a PHP web shell written into a mounted backup share.

Sophos's quote on this point is direct: "All stages were chained by the framework without operator direction."

### Techniques Sophos confirmed

| Technique | MITRE ATT&CK |
|---|---|
| Subdomain, port and bucket discovery | T1590, T1595, T1596, T1594 |
| SSRF to probe internal ports | T1046, T1190 |
| Time-based blind SQL injection | T1190 |
| xp_cmdshell and MySQL UDF command execution | T1059.003, T1059.004 |
| Linked-server lateral movement | T1021 |
| PHP web shell on a backup share | T1505.003 |
| Secrets from config files and Git history | T1552.001 |
| Forged session tokens from a leaked signing key | T1606, T1550.001 |

One technique stands out for its age: the agents pulled library members from an IBM AS/400 midrange system over FTP and decoded them from EBCDIC to recover cloud credentials.

## Was AdaptixC2 used against victims?

Possibly, but the campaign records do not show it. The exposed folder held a 6 MB 64-bit Windows executable named msdtc.exe, posing as the Microsoft Distributed Transaction Coordinator. Sophos identified it as an AdaptixC2 backdoor, built in Go from a locally modified source tree.

AdaptixC2 is an open-source command-and-control framework; our [AdaptixC2 detection guide](/experimental/adaptixc2-c2-framework-ransomware-detection/) covers it in detail. Sophos says the same executable was seen on victims' systems under randomly generated file names.

However, neither the sample nor AdaptixC2 appears in the task database. Sophos ties it to the campaign through colocation and the shared infrastructure, and says the operators may have deployed it by hand outside ARTEX.

## The catch: ARTEX gets things wrong

ARTEX is not an infallible hacker. Sophos found a high-severity finding against a workflow-automation platform at a digital-asset firm that was simply wrong. The agent compared version numbers incorrectly: the detected version was newer than the patched one, so the target was never vulnerable.

The agent's own evidence showed the target rejecting all three bypass attempts, yet the "high" rating stayed in the record. The findings chart below should be read with that in mind.

<figure>
  <img src="/assets/images/experimental/artex-financial-campaign-sophos-100-organisations-findings-by-severity.svg" alt="Bar chart of 6,028 ARTEX findings by severity: 919 critical, 2,142 high, 2,134 medium, 833 low" width="1200" height="675" loading="lazy">
  <figcaption>The agents rated more than half of their 6,028 findings high or critical, but Sophos proved at least one of those ratings false. Data: Sophos CTU.</figcaption>
</figure>

There are other limits. The report directories were uneven: only four of 61 held every output type (asset CSV, credential JSON, vulnerability and pentest reports). And no task recorded bulk data theft, ransomware, extortion or crypto theft.

## How does it compare with other ARTEX campaigns?

| | ARTEX financial campaign | VAPOR PANDA |
|---|---|---|
| Reported by | Sophos CTU, 2 Dec 2026 | CrowdStrike, 29 Oct 2026 |
| Scale | ~100 organisations, 5 weeks | 200+ targets, 11 days |
| Focus | Finance, payments, crypto | Mixed, 14+ countries |
| Attribution | None; "insufficient evidence" | China-nexus group |
| Post-exploitation | AdaptixC2 found on server | BLOODALCHEMY backdoor |
| Evidence source | Operator's own exposed data | Victim telemetry |

The VAPOR PANDA figures are CrowdStrike's, as summarised in our earlier article. The common thread is that neither campaign needed a zero-day. Both turned familiar misconfigurations into access at a pace no small human team could match.

## Who is behind it?

Sophos does not know, and says so. It weighs three hypotheses: state-sponsored espionage mapping financial infrastructure, a financially motivated crew building access to use or resell, or an unauthorised research effort.

The Chinese prompts and the China IP exclusion fit operators managing domestic legal risk, but Sophos notes they would equally fit a Chinese-developed security product shipping a default domestic-scope guard. The poor operational security suggests neither a mature threat group nor a legitimate pentest firm, though Sophos allows the operators may simply have been careless.

## How do you detect ARTEX financial campaign activity?

Start with the database tier, because most of the confirmed escalation paths ran through a database. Sophos recommends alerting on:

- Deliberate time-delay constructs in queries, such as WAITFOR DELAY.
- Server-role membership checks (IS_SRVROLEMEMBER) run by application service accounts.
- Any invocation or enabling of xp_cmdshell.
- Creation of MySQL user-defined functions.
- Statements executed across linked-server relationships.

### Network and endpoint signals

Watch outbound traffic, especially DNS, from application and database servers: ARTEX proved code execution with out-of-band callbacks. Block or alert on the two published IP addresses, 85.202.161.25 and 45.249.89.172, remembering that IPs get reassigned.

For AdaptixC2, Sophos notes its C2 messages use MessagePack rather than JSON, which helps separate it from other commodity frameworks. Sophos detects the sample as ATK/AdaptixC2-U and publishes the hashes in its report.

## How do you defend against agentic attack frameworks?

1. **Fix SQL injection in custom web apps first.** Sophos expects it to grow as an access vector because AI agents are good at blind probing at scale.
2. **Take sysadmin away from application database accounts.** In the best-documented chain, the sysadmin account is what turned a SQL injection into command execution.
3. **Disable xp_cmdshell and remove stale linked servers.** Inventory trust relationships and drop them when the integration ends.
4. **Rotate secrets in config files and Git history.** Then scan repositories so they do not return.
5. **Validate server-side URL fetching.** Block loopback, link-local and private ranges to shut down SSRF probing.
6. **Inventory the forgotten edge.** Staging systems, old subdomains and third-party delegations get the same attention from an agent as production does.
7. **Monitor egress from app and database tiers.** A DNS callback from a database server is rarely legitimate.

## Open questions

- **Who ran it?** Sophos offers three hypotheses and picks none.
- **Was any access used?** The task data shows no theft, but the AdaptixC2 backdoor proves the operators could go further by hand.
- **What did it cost?** Token counts are self-reported, and Sophos says the commercial terms for model access are unknown.
- **Who else has the data?** The access inventory sat on an open server, so third parties may have copied it.
- **Were victims told?** Sophos does not say whether the roughly 100 organisations have been notified.

## The bottom line

The ARTEX financial campaign shows what an AI attack framework looks like from the inside: a queue of about 100 targets, 16 running at once, and agents that chain old SQL and configuration mistakes into code execution without a human at each step. It also shows the limits, from a wrong high-severity finding to operators who exposed everything through one forgotten web server. For banks, payment and crypto firms, the defence is unglamorous and urgent: least-privilege databases, no xp_cmdshell, no secrets in Git, and eyes on outbound DNS.

## Sources

- [Sophos CTU: Access granted: Backstage at an ARTEX financial campaign](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)
- [Daily CyberSecurity: Sophos Exposes ARTEX Financial Campaign Hitting 100 Firms](https://securityonline.info/sophos-ctu-artex-financial-campaign/)
- [The Hacker News: ThreatsDay bulletin, 3 December 2026](https://thehackernews.com/2026/12/threatsday-ai-attacks-hit-100-firms-gpu.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
