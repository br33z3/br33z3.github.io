---
title: "ARTEX Detection: Microsoft Says Blocking It Won't Work"
short_title: "ARTEX Detection"
description: "ARTEX detection, per Microsoft's 25 November report: six named actors, two telltale user agents, and the behaviour signals that outlast a changed IP."
date: 2026-11-29
order: 108
image: /assets/images/experimental/artex-detection-microsoft-hunting-guide.png
image_alt: "ARTEX detection guide based on Microsoft's hunting advice for AI agent intrusions"
tags: [ARTEX detection, ARTEX, Microsoft Threat Intelligence, Storm-0940, threat hunting, Microsoft Entra ID, offensive AI]
tldr:
  - "On 25 November 2026 Microsoft Threat Intelligence named six actors using the ARTEX AI pentest framework: Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal Typhoon and Salt Typhoon."
  - "Microsoft says ARTEX introduces no new attack techniques and that blocking its IPs and user agents will not stop an AI agent, which changes them quickly."
  - "The durable ARTEX detection signal is behaviour: machine-speed request bursts, web servers spawning shells, rapid reads of secret files, and one IP signing in to many app identities."
  - "Microsoft's earlier Storm-0940 case shows the scale: more than 151,000 failed sign-ins, a peak of 2,900 per minute, and privileged access in under three hours in several intrusions."
faq:
  - q: "What is ARTEX?"
    a: "ARTEX is an open-source AI penetration-testing framework published on GitHub in July 2026. A Go backend coordinates several LLM agents that plan, run real offensive tools and report findings with little human involvement."
  - q: "Which threat actors use ARTEX according to Microsoft?"
    a: "Microsoft's 25 November 2026 report names Storm-0940, Storm-3358, Onyx Sleet, Pearl Sleet, Crystal Typhoon and Salt Typhoon. It gives detailed activity only for Storm-0940 and, in a separate post, Storm-3358."
  - q: "What user agents does ARTEX use?"
    a: "Microsoft lists artex-enrich, sent in a short GET to each newly found web asset, and norma, sent by the agents' built-in web-fetch tool. Microsoft warns attackers can change both, so they are leads, not proof."
  - q: "Can you block ARTEX by IP address or user agent?"
    a: "Not reliably. Microsoft says blocking the tool's characteristic traffic will not stop an AI agent attack because the agent quickly changes it. Behaviour-based detection lasts longer."
  - q: "What is the best ARTEX detection signal?"
    a: "Microsoft calls behaviour its most reliable and durable signal: bursts of many varied requests, retries of the same technique, and moves to the next attack stage at machine speed, combined with system signals such as web server processes starting shells."
  - q: "Which logs do you need to hunt for ARTEX?"
    a: "Microsoft lists Entra ID audit and sign-in logs including service principal sign-ins, Microsoft Graph activity logs, IIS, App Service and Application Gateway logs, WAF logs, and endpoint telemetry on internet-facing servers."
  - q: "Does Microsoft Defender detect ARTEX?"
    a: "Microsoft names a Defender Antivirus detection, Behavior:Win64/ArtexAI, plus many generic Defender for Endpoint, Defender for Identity and Entra ID Protection alerts. Microsoft notes these alerts can also fire on unrelated activity."
  - q: "Is Salt Typhoon using ARTEX?"
    a: "Microsoft says Salt Typhoon and Crystal Typhoon are integrating ARTEX into their tooling, but its report gives no targets, dates or victim counts for either group."
---

Microsoft has now named six threat actors running ARTEX, the open-source AI pentest framework, and its main advice to defenders is unusual: do not rely on blocking it. Its 25 November report says the agents change IPs and user agents too quickly for indicator blocking to hold.

In short: ARTEX detection works best on behaviour, not indicators. Microsoft's guidance is to watch for machine-speed request bursts, web servers spawning shells, fast reads of secret files and app identities signing in from one IP, then use the two ARTEX user agents only as supporting evidence.

This guide walks through what Microsoft found, how ARTEX runs an intrusion, the exact hunting thresholds Microsoft suggests, and what the report leaves unanswered.

* TOC
{:toc}

## What did Microsoft report on 25 November?

Microsoft Threat Intelligence published a long defender guide on 25 November 2026 titled "What defenders need to know about ARTEX, the agentic AI framework threat actors abuse". It names six actors that it has observed using ARTEX for network reconnaissance, credential attacks and web application exploitation.

| Actor | Microsoft's description | ARTEX detail in Microsoft's posts |
|---|---|---|
| Storm-0940 | China-state-aligned, active since 2021 | Detailed: cloud identity abuse, password spraying, ConnectWise supply chain case |
| Storm-3358 | Financially motivated, Cambodia-based | Detailed in a 6 November post: finance sector, web exploits, open-source RATs |
| Onyx Sleet | North Korea | Using ARTEX since late October 2026, per a 29 October post |
| Pearl Sleet | North Korea | Same 29 October statement, no targets given |
| Crystal Typhoon | China | Named only, "integrating" ARTEX |
| Salt Typhoon | China | Named only, "integrating" ARTEX |

The headline names drew most of the coverage. The Record and The Next Web led with Salt Typhoon, the group tied to the 2024 US telecom breaches. But Microsoft's own post gives no targets, sectors or timeframes for Salt Typhoon or Crystal Typhoon. The detail sits almost entirely with Storm-0940.

The report also landed one day after reports tied ARTEX to intrusions at three US intelligence agencies, which we covered in [our CIA breach analysis](/experimental/cia-breach-artex-ai-tool-us-intelligence/). Microsoft's posts do not mention those incidents.

## What is ARTEX and how does it work?

ARTEX is an AI penetration-testing platform that coordinates several large language model (LLM) agents through reconnaissance, exploitation, verification and reporting. Microsoft says a GitHub user called Autumn-27 published it in July 2026 with a Chinese-language interface. The original source was removed in October, but forks keep circulating.

For the wider history of the tool and why criminals adopted it so fast, see [why ARTEX became so popular with hackers](/experimental/artex-framework-why-so-popular/).

### The agent loop

Microsoft describes a Go backend with an embedded Next.js web interface and a PostgreSQL database. The operator sets the target scope. A goals agent then breaks the job into verifiable objectives, and a planner agent reads a knowledge graph of assets and findings and issues short "intents".

Worker agents claim those intents and act through a real shell. They write new assets, facts and confirmed vulnerabilities back to the graph, which wakes the planner again. The loop stops when the goals are met or a time or step limit is reached. A reporter agent then documents each confirmed finding with reproduction steps.

<figure>
  <img src="/assets/images/experimental/artex-detection-microsoft-hunting-guide-agent-loop.svg" alt="Six-stage ARTEX agent loop from operator scope through planner and workers to the reporter." width="1200" height="675" loading="lazy">
  <figcaption>ARTEX keeps cycling between planner, workers and a shared knowledge graph until a goal or limit is hit. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

### Any model, ordinary tools

ARTEX works with any LLM, including frontier models, open-weight models and "abliterated" models, meaning models with their safety refusals removed. An optional pool feature fails over between models or API keys when one hits a quota or rate limit.

Microsoft points out what that means for defenders: ARTEX activity is not bound by any single AI provider's safety controls, and it may not show up in any single provider's telemetry.

The tools are familiar. Microsoft lists nmap, netcat, curl, wget, dig, Playwright with Chromium, Python and git as preinstalled, and says operators commonly add sqlmap, hydra, nuclei, ffuf, gobuster, Metasploit, john and hashcat.

### What it goes after

Microsoft says ARTEX focuses mainly on web applications: SQL injection, server-side template injection (SSTI, where user input is executed by a page template engine), XML external entity flaws, file upload bugs, authentication bypass and insecure direct object references. It also runs password spraying, Kerberoasting and cloud identity abuse.

## What did Storm-0940 do with ARTEX?

Storm-0940 is the clearest case of ARTEX in a real campaign. In an earlier post on 21 October 2026, Microsoft assessed that the actor was responsible for the compromise of ConnectWise Cloud Backup and said it had used ARTEX against hundreds of organisations from as early as September.

### The password spray

Between 10 and 14 October, a single IP address sprayed passwords at 327 accounts across eight organisations. Microsoft recorded more than 151,000 failed logons, with a peak on 11 October of 2,900 failures per minute and over 111,000 failures in one day. Account lockouts made up nearly 98 percent of the activity, and Microsoft saw no successful sign-in from this phase.

<figure>
  <img src="/assets/images/experimental/artex-detection-microsoft-hunting-guide-storm-0940-stats.svg" alt="Four headline figures from Storm-0940's ARTEX campaign, including 2,900 failed sign-ins per minute." width="1200" height="675" loading="lazy">
  <figcaption>The spray mostly failed, but the stolen app credentials gave agents a much wider reach. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

### The app identity pivot

The more serious phase used stolen application credentials. After gaining control of identities for several ConnectWise cloud apps, the agents tried to sign in to more than 2,250 customer tenants with those credentials. No user had to log in interactively.

In some tenants the agents went on to Microsoft Graph reconnaissance, added credentials to applications for persistence and changed groups and privileged roles. In one case, an application assigned itself the Global Administrator role. In several intrusions, Microsoft says privileged access came less than three hours after initial targeting.

This pattern, abusing app identities rather than user accounts, is the same one behind the separate [Key Eater campaign against Entra ID app secrets](/experimental/key-eater-entra-id-app-credentials-msp-attack/).

## What about Storm-3358 and the finance sector?

Microsoft's 6 November post describes Storm-3358 as a financially motivated, Cambodia-based cluster that started in October 2026. It mainly targets financial organisations in Southeast Asia, plus a smaller number of large financial firms worldwide.

Storm-3358 combines ARTEX with conventional scanners to find internet-facing systems, then exploits anonymous file upload and server-side request forgery (SSRF, where a server is tricked into making requests on the attacker's behalf) flaws. The agents used netcat and curl to pull down open-source remote access tools named WISP, vshell and AdaptixC2.

AdaptixC2 is a red team framework that has turned up in several real intrusions; our [AdaptixC2 detection guide](/experimental/adaptixc2-c2-framework-ransomware-detection/) covers it separately.

<figure>
  <img src="/assets/images/experimental/artex-detection-microsoft-hunting-guide-timeline.svg" alt="Timeline of Microsoft's ARTEX reporting from the July 2026 release to the 29 November post." width="1200" height="675" loading="lazy">
  <figcaption>Microsoft published four ARTEX posts in under six weeks, each adding actors or guidance. Data: Microsoft Threat Intelligence, The Record.</figcaption>
</figure>

## How do you detect ARTEX?

The short answer: hunt for the behaviour of a tireless operator, and treat the tool's fingerprints as a bonus. Microsoft calls behaviour its most reliable and durable signal: bursts of many varied requests, retries of the same technique, and moving to the next stage at machine speed.

### The ARTEX user agents

Microsoft lists two user agent strings that ARTEX sends by default:

- **artex-enrich/** followed by a version: a short GET sent to each newly discovered web asset. It does not follow redirects, closes the connection early and reads only enough to get the page title.
- **norma/** followed by a version: sent by the agents' built-in web-fetch tool, not by shell tools.

Default tool user agents such as curl, Wget, python-requests, Go-http-client, HeadlessChrome and Nmap appear too. Microsoft says to flag those only alongside other signals, because they are common in legitimate traffic.

### Microsoft's hunting thresholds

Microsoft's report includes KQL queries for Defender XDR and Microsoft Sentinel. In words, they look for the following, each with a default threshold you can tune:

| Signal | Default threshold in Microsoft's query | Data needed |
|---|---|---|
| Web request bursts | One client IP hits 100+ distinct paths with 50+ client errors in a minute, or sends an ARTEX user agent | IIS, App Service, Application Gateway logs |
| Web server spawning shells | 10+ distinct shell or download commands within 5 minutes | Endpoint sensor on internet-facing servers |
| Script files in web folders | A database process writes a script, or 3+ script files appear in 10 minutes | Endpoint file events |
| Secret file access | Commands touch 3+ kinds of credential files in 10 minutes | Endpoint process events |
| App identity sprawl | One IP signs in to 3+ apps in an hour, with failures and successes | Entra service principal sign-ins (needs Entra ID P2) |
| Credential plus role change | Same identity adds app credentials and a role assignment within an hour | Entra audit logs |

<figure>
  <img src="/assets/images/experimental/artex-detection-microsoft-hunting-guide-signals.svg" alt="Six ARTEX detection signals Microsoft recommends hunting, from web bursts to role changes." width="1200" height="675" loading="lazy">
  <figcaption>The signals follow an intrusion from the first web probe to cloud persistence, so one missed stage can be caught at the next. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

### System signals on the host

On compromised servers, Microsoft lists behaviours that fit an agent at work: web server processes such as w3wp.exe, php-fpm, Apache or Java app servers starting sh, bash, cmd or PowerShell; several short-lived web shells with incrementing names; and fast reads of /etc/shadow, .env files, private keys and cloud credentials.

It also flags reverse shells, outbound requests to webhook or file-sharing services, and two or three attack chains running at the same time. A human operator rarely works on three paths at once.

### Identity signals in Entra ID

Microsoft highlights Entra error codes 7000215 and 7000222, which mean an invalid or expired client secret, followed by a successful sign-in from the same IP. That sequence suggests someone cycling through stolen app secrets until one works.

### MITRE ATT&CK techniques to map

Microsoft's report maps ARTEX activity to MITRE ATT&CK, the public catalogue of attacker techniques. Useful ones to check your coverage against include T1190 (exploit public-facing application), T1078.004 (valid cloud accounts), T1199 (trusted relationship), T1110.003 (password spraying), T1505.003 (web shell), T1098.001 and T1098.003 (added cloud credentials and roles), T1552.005 (cloud instance metadata API) and T1558.003 (Kerberoasting). The full list is in Microsoft's post.

Microsoft's 6 November post also lists IP addresses for ARTEX servers and Storm-3358 command and control. Use [the original post](https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/) for the full indicator table rather than a copy. One address appears with a different second octet in its table and in its hunting query, so check both.

## How do you mitigate ARTEX attacks?

Microsoft's mitigations are long. These are the ones that map most directly to what the agents were seen doing, in rough priority order:

1. **Rotate and retire leaked secrets.** Invalidate any secret that has ever sat in an .env file or repository, move workloads to managed identities, and turn on secret scanning with push protection.
2. **Lock down app identities.** Apply Conditional Access for workload identities, restrict who can register apps and grant consent, and alert on new credentials added to existing apps.
3. **Shrink the web attack surface.** Put a web application firewall in prevention mode, add rate limiting and bot protection, and remove anonymous file upload endpoints.
4. **Restrict web server egress.** Agents download tools with curl and netcat; outbound filtering from web servers blocks that step.
5. **Harden user sign-in.** Require MFA for all users and phishing-resistant MFA for admins, block legacy authentication, and use banned-password lists against spraying.
6. **Cover servers with EDR in block mode.** Internet-facing Linux and Windows servers are where the shells and web shells appear.
7. **Use deception.** Microsoft's 6 November post says honeypots, decoys and fake signals of success helped reduce attack traffic reaching real assets in its testing. We looked at this idea in [how defenders trap AI pentest agents](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/).

## How does this compare with other ARTEX detection advice?

Microsoft is not the first to publish signals for AI agent intrusions. Its guidance is the most identity-focused, which reflects what it sees from Entra ID telemetry.

| Source | Main focus | Distinctive signal |
|---|---|---|
| Microsoft (Nov 2026) | Cloud identity and web servers | Service principal sign-in sprawl, Entra codes 7000215 and 7000222 |
| Unit 42 and UK NCSC | Tempo of agent actions | Machine-speed timing between steps |
| Microsoft Perception demo | Exposure checks against a threat report | Found 183 internet-facing candidate resources in a demo tenant |

The timing-based approach is covered in our earlier piece on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/). The two approaches fit together: timing tells you something non-human is active, and Microsoft's identity signals tell you where it is going.

### Microsoft's Perception demo

On 29 November Microsoft published a follow-up showing Microsoft Perception, a multi-agent system for Defender customers, working from an ARTEX threat report. In one run it mapped 11 ATT&CK techniques for Storm-3358, found 183 internet-facing candidate resources and proposed 9 detections, 3 of them ready to deploy.

Microsoft is open about the limits. The runs used its internal simulation environment, not a real production deployment, and the post says its numbers are not a scorecard. Treat it as a product demonstration, not independent evidence.

## What is still unknown?

Several things the headlines implied are not in Microsoft's posts:

- **Salt Typhoon and Crystal Typhoon.** Microsoft names them but gives no victims, sectors, dates or confidence level. Headlines saying the tool is now in Salt Typhoon's hands go beyond what the report shows.
- **North Korean targets.** Microsoft's October post says Onyx Sleet and Pearl Sleet have used ARTEX since late October 2026, and that North Korean AI-enabled operations remain human-directed. It ties no specific campaign to ARTEX.
- **The ThreatBook question.** Microsoft says China-based ThreatBook claimed ownership of ARTEX in November and began selling access to "ARTEX Pro". It does not link ThreatBook to any attack or explain its relationship to Autumn-27.
- **Government breaches.** Neither Microsoft post confirms ARTEX use in the reported CIA, NGA and ODNI incidents.
- **Dates in coverage.** TechRadar says ARTEX first emerged in summer 2025; Microsoft and The Record both say July 2026.

Microsoft also adds its own caveat: its named alerts can fire on unrelated activity, other AI offensive frameworks produce similar patterns, and an empty hunting result proves nothing if the logs were never collected.

## The bottom line

ARTEX does not give attackers new techniques; it gives them old ones at a speed and volume humans cannot sustain. Microsoft's guidance is to stop chasing its user agents and IPs and instead hunt for the behaviour: request bursts, shells under web servers, fast secret reads and app identities signing in where they should not. If your service principal sign-in logs are not collected today, that is the first gap to close.

## Sources

- [Microsoft Threat Intelligence: What defenders need to know about ARTEX, the agentic AI framework threat actors abuse (25 Nov 2026)](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/)
- [Microsoft Threat Intelligence: ARTEX abuse expands as cybercriminals target financial sector (6 Nov 2026)](https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/)
- [Microsoft Threat Intelligence: AI-driven, large-scale nation-state campaign using ARTEX enables supply chain compromise (21 Oct 2026)](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)
- [Microsoft Threat Intelligence: Tracking AI adoption in North Korean threat actor tradecraft (29 Oct 2026)](https://www.microsoft.com/en-us/security/blog/2026/10/29/tracking-ai-adoption-in-north-korean-threat-actor-tradecraft/)
- [Microsoft Security: Defending against ARTEX with Microsoft Perception (29 Nov 2026)](https://www.microsoft.com/en-us/security/blog/2026/11/29/defending-against-artex-with-microsoft-perception/)
- [The Record: Microsoft says China's Salt Typhoon hackers are using Artex](https://therecord.media/microsoft-china-salt-typhoon-using-artex-ai-tool)
- [TechRadar: Microsoft says Chinese and North Korean hacking groups are now actively using ARTEX](https://www.techradar.com/pro/security/microsoft-says-chinese-and-north-korean-hacking-groups-are-now-actively-using-artex-in-their-attacks)
- [The Next Web: Microsoft says China's Salt Typhoon and North Korean hackers now use ARTEX](https://thenextweb.com/news/microsoft-artex-salt-typhoon-north-korea-state-hackers)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
