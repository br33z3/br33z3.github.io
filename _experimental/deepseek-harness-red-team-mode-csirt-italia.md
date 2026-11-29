---
title: "DeepSeek Harness Red Team Mode: Italy's 6-Agent Warning"
short_title: "DeepSeek Harness"
description: "CSIRT Italia says DeepSeek Harness Red Team Mode ran six AI agents in mass compromise campaigns. How it works, the 38 exploited CVEs, and how to defend."
date: 2026-11-29
order: 74
image: /assets/images/experimental/deepseek-harness-red-team-mode-csirt-italia.png
image_alt: "CSIRT Italia warning on DeepSeek Harness Red Team Mode and its six-agent attack setup"
tags: [DeepSeek Harness, CSIRT Italia, AI agent attacks, offensive AI, vulnerability management, threat detection]
tldr:
  - "On 23 November 2026 CSIRT Italia, part of Italy's National Cybersecurity Agency (ACN), reported mass compromise campaigns run by AI agents and named four tools: ARTEX, CyberStrikeAI, PentAGI and DeepSeek Harness with a Red Team Mode plugin."
  - "In the DeepSeek Harness case, one coordinator agent directed five specialist agents from reconnaissance to persistence, and a Markdown system prompt framed the attack as a scored team exercise to get past the model's guardrails."
  - "The bulletin lists 81 CVEs, 38 of them marked as actively exploited. Most of those 38 are old, well-known flaws in firewalls, VPNs, web servers and mail platforms."
  - "CSIRT Italia's main advice: monthly patch cycles are no longer acceptable for internet-facing systems, management interfaces should come off the internet, and detection has to look at behaviour because the indicators change quickly."
faq:
  - q: "What is DeepSeek Harness?"
    a: "DeepSeek Harness (DSH) is an open-source framework for running and coordinating AI agents, published on GitHub under the MIT licence by deepseek-ai in August 2026. It is a general-purpose tool built around plugins; the abuse CSIRT Italia describes comes from a red team plugin and a jailbreak-style system prompt added on top."
  - q: "What is DeepSeek Harness Red Team Mode?"
    a: "It is a plugin that turns DeepSeek Harness into an offensive orchestration setup using DeepSeek's cloud model. CSIRT Italia says it ships with a Markdown system prompt that frames attacks as team penetration test exercises with objectives and scores, so the model accepts requests it would otherwise refuse."
  - q: "How many AI agents did the DeepSeek Harness attack use?"
    a: "CSIRT Italia describes six: a coordinator that plans and assigns work, plus five agents for information gathering, reconnaissance and asset classification, vulnerability identification, exploitation, and penetration and persistence."
  - q: "Which AI tools did CSIRT Italia name?"
    a: "The bulletin body names ARTEX, CyberStrikeAI, PentAGI and DeepSeek Harness Red Team. Its indicator feeds also cover infrastructure for Redamon, CAIRN and HexStrike."
  - q: "Which vulnerabilities did the AI agents exploit in Italy?"
    a: "The bulletin lists 81 CVEs and marks 38 as actively exploited, including flaws in Palo Alto Networks PAN-OS, Zyxel and Sophos firewalls, Citrix NetScaler, Apache HTTP Server, Zimbra and Atlassian products. It does not say which CVE was used against which victim."
  - q: "Were the Italian attacks fully autonomous?"
    a: "CSIRT Italia describes agents working continuously without human input once launched, but an operator still gives the target subnet and steers them through natural-language commands. Canada's Cyber Centre says attacks are not yet fully autonomous and humans still pick targets."
  - q: "How do you detect DeepSeek Harness style AI agent attacks?"
    a: "Load CSIRT Italia's MISP feeds into your SIEM and EDR for the short-lived indicators, then watch behaviour: unusual authentication origins, bursts of admin API calls, bulk data reads, DMZ-to-internal Kerberos, LDAP or SMB traffic, and servers connecting out to tunnelling, OAST or AI services."
  - q: "What is the most important defence against AI agent attacks?"
    a: "Patch internet-facing systems fast, starting with actively exploited CVEs, and take admin consoles, admin APIs and CI/CD interfaces off the public internet. If a system cannot be patched quickly, CSIRT Italia suggests disconnecting or isolating it."
---

Italy's national CSIRT has described, in unusual detail, an attack setup where one AI agent gives orders to five others, and a single text file talks the model into treating a real intrusion as a scored training exercise. The tool at the centre is DeepSeek Harness, an open-source agent framework with 288,000 GitHub stars, running a community "Red Team Mode" plugin.

In short: DeepSeek Harness Red Team Mode is a plugin setup that CSIRT Italia says attackers used in mass compromise campaigns in Italy, with a coordinator agent driving five specialist agents from reconnaissance to persistence. The bugs they used were mostly old ones. The fix is mostly faster patching and less exposure, not new technology.

* TOC
{:toc}

## What did CSIRT Italia report?

On 23 November 2026 CSIRT Italia, the incident response team of Italy's National Cybersecurity Agency (Agenzia per la Cybersicurezza Nazionale, ACN), published bulletin BL01/261123/CSIRT-ITA, titled in Italian "use of AI agents in automated compromise campaigns". It rates the threat critical (94.97) and tags it AI, PoC and Exploited.

The bulletin says CSIRT Italia detected mass compromise campaigns in Italy run by autonomous agents orchestrated through AI. It names four tools seen in real campaigns: ARTEX, CyberStrikeAI, PentAGI and "DeepSeek Harness - Red Team". It does not name victims, sectors or an attacker.

<figure>
  <img src="/assets/images/experimental/deepseek-harness-red-team-mode-csirt-italia-bulletin-numbers.svg" alt="Four headline figures from the CSIRT Italia bulletin: 81 CVEs, 38 exploited, 6 agents, 10 feeds." width="1200" height="675" loading="lazy">
  <figcaption>The bulletin pairs a detailed tool description with 81 CVEs and ten indicator feeds. Data: CSIRT Italia.</figcaption>
</figure>

What makes this bulletin worth reading is that it goes past the usual "AI is speeding up attacks" line. It describes how one of the tools was configured, how its agents split the work, and what the agents did once inside.

### What did the agents actually do?

According to the bulletin, the agents explored several attack paths at the same time, mapped reachable assets and adjusted their next commands based on the responses and errors they got back. In the cases CSIRT Italia observed, a high number of systems were compromised within hours, with several agents working in parallel.

BleepingComputer's English rendering of the bulletin quotes CSIRT Italia saying the agents went as far as "writing malicious code in real time to evade endpoint defenses". The Italian original says the same thing.

## What is DeepSeek Harness?

DeepSeek Harness (often shortened to DSH) is an open-source framework for running and coordinating AI agents. An agent harness is the software layer around a language model that gives it tools, memory and a loop to plan and act; the model itself does not change.

The GitHub API shows the repository deepseek-ai/deepseek-harness was created on 13 August 2026, is MIT-licensed, and had 288,620 stars and 36,072 forks on 29 November 2026. Its tagline is that everything is a plugin, and a large plugin ecosystem has grown around it.

That matters for how you read the Italian warning. DeepSeek Harness itself is a general-purpose tool used for coding, research and automation. The offensive behaviour CSIRT Italia describes comes from what was added on top.

### What is Red Team Mode?

CSIRT Italia says the framework was configured with a "Red Team Mode" plugin so that DeepSeek's cloud AI service could orchestrate offensive work. The plugin ships with an initial system prompt in a Markdown file, which the bulletin calls a prompt injection.

The prompt frames the activity as authorised penetration testing in a controlled environment, set up as team exercises with objectives and scores. The goal, in CSIRT Italia's reading, is to get the model to accept requests it would otherwise refuse.

Several community plugins with "red team mode" in the name exist on GitHub. The most forked one we found, Jueze-2019/dsh-redteam-mode, had 313 stars and 134 forks on 29 November and describes four roles in its README summary, not the six CSIRT Italia lists. The bulletin does not name a specific plugin repository, so it is not possible to say which variant, or which modified copy, the attackers ran.

## How does the six-agent architecture work?

CSIRT Italia describes one coordinator agent and five specialist agents. The coordinator plans the operation, activates the other agents and reads the results and data recorded at the end of each phase to decide what comes next.

<figure>
  <img src="/assets/images/experimental/deepseek-harness-red-team-mode-csirt-italia-six-agent-architecture.svg" alt="Six-stage diagram of the DeepSeek Harness Red Team Mode coordinator and its five specialist agents." width="1200" height="675" loading="lazy">
  <figcaption>A coordinator hands each phase to a specialist agent and reads the results before choosing the next step. Data: CSIRT Italia.</figcaption>
</figure>

| Agent | Role, as CSIRT Italia describes it |
|:--|:--|
| Coordinator | Plans, assigns tasks, reads each phase's results |
| Agent 1 | Information gathering |
| Agent 2 | Reconnaissance and classification of assets |
| Agent 3 | Vulnerability identification |
| Agent 4 | Exploitation |
| Agent 5 | Penetration and persistence after exploitation |

### Step by step, at a conceptual level

1. The operator gives the system a subnet as its target.
2. The agents map the assets in scope and judge how each one could be compromised.
3. They prioritise known vulnerabilities and interfaces reachable without authentication.
4. After a compromise, they set up tunnels and remote-control components.
5. They use the compromised host as a pivot into the internal network and repeat reconnaissance and exploitation there.

The operator drives all of this through a web management interface in plain language: defining scope, starting or resuming work, excluding systems, setting constraints and stopping agents. CSIRT Italia notes that a few commands can steer a whole attack chain.

### Why "scope extension" is the dangerous part

The bulletin warns that agent activity can go beyond the network the operator named. Agents can follow connections from compromised systems into further segments, or repeat their work on other reachable devices, gradually widening the compromise.

CSIRT Italia adds that third parties can become stepping stones through trust relationships or allow-listing. In other words, your exposure is partly set by how well your suppliers and partners patch.

## Which vulnerabilities did the agents exploit?

The bulletin's CVE table lists 81 CVEs with two columns: whether a proof of concept exists and whether exploitation has been seen. By our count, 38 are marked as exploited and 51 have a public proof of concept. The table has no product column and does not tie any CVE to a specific victim.

We matched the 38 exploited CVEs against the CISA Known Exploited Vulnerabilities (KEV) catalog, CISA's list of flaws confirmed as exploited in the wild. 35 of them are in KEV. Most are not new.

<figure>
  <img src="/assets/images/experimental/deepseek-harness-red-team-mode-csirt-italia-exploited-cves-by-product.svg" alt="Bar chart grouping the 38 exploited CVEs in the CSIRT Italia bulletin by product type." width="1200" height="675" loading="lazy">
  <figcaption>Firewalls and VPN gateways lead the list of exploited flaws, and almost all are already in CISA KEV. Data: CSIRT Italia, CISA KEV.</figcaption>
</figure>

| Product type | Examples from the bulletin (CVE, product per CISA KEV) |
|:--|:--|
| Firewalls, VPNs, gateways (10) | CVE-2024-3400 and CVE-2024-9474 (PAN-OS), CVE-2023-4966 (Citrix NetScaler), CVE-2018-13379 (FortiOS), CVE-2024-40766 (SonicOS) |
| Business apps (7) | CVE-2024-40711 (Veeam Backup), CVE-2023-41265 and 41266 (Qlik Sense), CVE-2021-3129 (Laravel Ignition) |
| Web servers and PHP (6) | CVE-2021-41773 and 42013 (Apache HTTP Server), CVE-2026-109618 (PHP) |
| Mail and collaboration (5) | CVE-2025-68645 and CVE-2019-9670 (Zimbra), CVE-2026-21589 (Atlassian) |
| Routers and cameras (5) | CVE-2020-8515 (DrayTek Vigor), CVE-2021-36260 (Hikvision) |

Only four of the 38 exploited CVEs carry a 2025 or 2026 identifier. Seven date from 2021, and one, CVE-2011-3192, is fifteen years old. One recent entry, CVE-2026-20320 in Cisco BroadWorks, is the same flaw at the centre of [Operation Snowball, where a jailbroken DeepSeek agent broke into a telecom](/experimental/operation-snowball-jailbroken-deepseek-agent-telecom/).

## Who is affected and how do you check your exposure?

CSIRT Italia does not name sectors. The Swiss NCSC, publishing a day later, says organisations and critical infrastructure operators in at least two sectors were hit, and that every attack it knew of succeeded. We covered that in [the Swiss AI agent cyberattacks article](/experimental/swiss-ai-agent-cyberattacks-critical-infrastructure/).

You are in the target group if you run internet-facing systems that are not on the latest version. To check:

- Export your external attack surface and compare it against the 81 CVEs in the bulletin, starting with the 38 marked exploited.
- List every admin console, admin API and CI/CD interface reachable from the internet. Each one is a finding.
- Check who depends on your network trust: partners, suppliers and allow-listed IP ranges are paths the agents can use.
- Look for forgotten systems. As reported by GovInfoSecurity, the UK NCSC says old websites and legacy equipment are often the ones compromised.

## How do you detect DeepSeek Harness style attacks?

Detection has two layers: short-lived indicators and longer-lived behaviour. CSIRT Italia says single actions such as a login, an API call or a database read look normal on their own, and only the context gives the attack away.

### Indicators: the MISP feeds

CSIRT Italia publishes ten MISP feeds on csirt.gov.it, updated daily: infrastructure feeds for DeepSeek Harness, PentAGI, CyberStrike, Redamon, ARTEX, CAIRN and HexStrike, plus YARA rules, open proxies and Tor exit nodes. It recommends loading them into SIEM, EDR, NDR, IDS/IPS and SOAR tools for blocking, alerting and retrospective hunting.

Two caveats from the bulletin itself: each indicator is valid only for the time window in its comment, and some of the infrastructure sits on well-known CDNs. Not every indicator is malicious, so test before you auto-block.

### Behaviour: what to watch

| Log source | What to look for (per CSIRT Italia) |
|:--|:--|
| Identity provider, VPN, SSO | Logins from unusual networks, ASNs, cloud regions or hosting providers |
| Cloud and admin API logs | High-frequency admin calls, repeated permission checks, resource enumeration, key retrieval, firewall rule changes |
| Database and storage logs | Unusual enumeration, bulk downloads, odd read, write and delete sequences |
| Network flows from the DMZ | Kerberos, NTLM, LDAP, SMB, database or remote admin traffic into internal zones |
| Server egress | Connections to tunnelling, webhook, OAST, file transfer or unapproved AI services |

The bulletin does not publish MITRE ATT&CK mappings, so we have not added any. The UK NCSC, as quoted by GovInfoSecurity, says current frameworks trade stealth for speed and generate a lot of traffic, but warns that could change. Our guide to [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers timing and volume signals in more depth.

## How do you defend against it?

CSIRT Italia's core argument is about time. Patching used to follow a monthly cycle because there was a gap between a patch and a working n-day exploit (an exploit for a known, already-patched bug). Autonomous agents shrink that gap, so the bulletin calls unpatched internet-facing software unacceptable.

<figure>
  <img src="/assets/images/experimental/deepseek-harness-red-team-mode-csirt-italia-timeline.svg" alt="Timeline from the DeepSeek Harness repository launch in August 2026 to the Italian and Swiss warnings." width="1200" height="675" loading="lazy">
  <figcaption>About three months passed between the harness going public and three national warnings in four days. Data: GitHub API, Cyber Centre, CSIRT Italia, Swiss NCSC.</figcaption>
</figure>

Prioritised actions, drawn from the Italian bulletin with the Swiss and Canadian advice where it adds detail:

1. Patch the CVEs marked as actively exploited in the bulletin first. The Swiss NCSC sets a target of no later than 24 hours after release for critical updates on internet-facing systems.
2. If you cannot patch now, disconnect the system from the internet, segment it from the corporate network and block its outbound traffic until it is fixed.
3. Remove direct internet exposure of admin consoles, admin APIs and CI/CD interfaces. Reach them only through management networks or a VPN with MFA.
4. Enforce MFA on interactive logins, privileged accounts first. Canada's Cyber Centre asks for phishing-resistant MFA.
5. Replace long-lived keys with short-lived, narrowly scoped credentials, and remove secrets from code and repositories.
6. Restrict outbound connections from production servers to the destinations they need.
7. Add rate limits and approval steps for mass exports, privilege changes and configuration changes.
8. Keep offline or immutable backups, and rehearse incidents that unfold in hours, as the Canadian advisory recommends.

GovInfoSecurity also reports that Microsoft recommends honeypots, decoys and tarpits against autonomous attacks. We looked at that approach in [AI agent honeypots](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/).

## How does this compare with other AI agent campaigns?

The Italian bulletin is one of several within days, and they describe similar tools with different levels of detail.

| | CSIRT Italia (23 Nov) | Swiss NCSC (24 Nov) | Canada Cyber Centre (21 Nov) | Operation Snowball (Malbear Labs) |
|:--|:--|:--|:--|:--|
| Tools named | ARTEX, CyberStrikeAI, PentAGI, DeepSeek Harness | ARTEX, CyberStrikeAI as examples | ARTEX, CyberStrikeAI, PentAGI | Custom harness on DeepSeek |
| Agent structure | Coordinator plus five agents | Not described | Not described | Primary agent handing work to workers |
| Way in | Known CVEs, no-auth interfaces | Weak passwords, known CVEs | Internet-facing systems | Cisco BroadWorks flaw |
| Victims named | No | No | No | No |
| Indicators | Ten MISP feeds | Shared with operators privately | None public | See the Malbear report |

The pattern is consistent: off-the-shelf frameworks, a jailbroken or loosely guarded model, and old vulnerabilities on exposed systems.

## Is it really autonomous? The catch

The word "autonomous" in the headlines needs care. CSIRT Italia describes agents running continuously without human input once started, but an operator still chooses the subnet and steers the work through commands. Canada's Cyber Centre says plainly that attacks are not yet fully autonomous.

The tools also fail often. As reported by GovInfoSecurity, Infrawatch says success is roughly a coin flip because models hallucinate, and that the attack infrastructure is observable and blockable. That is a vendor's view, not an independent measurement, but it matches the Italian evidence: the agents won mainly where systems were exposed and unpatched.

## What is still unknown?

- **Victims and scale.** CSIRT Italia gives no number of affected organisations and no sectors.
- **Who ran the campaigns.** There is no attribution in the bulletin.
- **Which plugin.** The bulletin does not identify the Red Team Mode repository, and public plugins describe different agent layouts.
- **Which CVE hit whom.** The table lists 81 CVEs without linking them to incidents.
- **Coverage differences.** CybersecAsia attributes a quote to ACN's director general that we could not find in the bulletin, and outlets disagree on whether the Italian, Swiss and Canadian warnings were a joint effort. We treat them as separate publications.

## The bottom line

CSIRT Italia's bulletin shows what an AI-run intrusion looks like in practice: a coordinator, five workers, a prompt that calls the attack a game, and a list of mostly old CVEs. The new part is the speed and the scale, not the bugs. If your internet-facing systems are patched within days, your admin interfaces are private and your logs can spot bursts of unusual activity, a six-agent swarm has very little to work with.

## Sources

- CSIRT Italia / ACN, [Impiego di agenti di IA in campagne di compromissione automatizzate (BL01/261123/CSIRT-ITA)](https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate), 23 November 2026 (Italian)
- BleepingComputer, [Italy and Switzerland warn of autonomous AI-driven cyberattacks](https://www.bleepingcomputer.com/news/security/italy-and-switzerland-warn-of-autonomous-ai-driven-cyberattacks), 25 November 2026
- GovInfoSecurity, [European Targets Pummeled by Attackers Wielding AI Harnesses](https://www.govinfosecurity.com/european-targets-pummeled-by-attackers-wielding-ai-harnesses-a-33538), 27 November 2026
- Swiss NCSC, [Cyberattacks involving AI agents: First confirmed cases in Switzerland](https://www.bacs.admin.ch/en/26-ki-agenten-1-en), 24 November 2026
- Canadian Centre for Cyber Security, [Cyber threat actors increasingly use automated and AI-enabled tools in cyber attacks](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks), 21 November 2026
- CybersecAsia, [Autonomous AI agents accelerate cyberattacks, Canadian, Italian and Swiss cyber agencies warn](https://cybersecasia.net/news/autonomous-ai-agents-accelerate-cyberattacks-canadian-italian-and-swiss-cyber-agencies-warn/), 27 November 2026
- CISA, [Known Exploited Vulnerabilities catalog (JSON feed)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog version 2026.11.27
- GitHub API data for deepseek-ai/deepseek-harness and Jueze-2019/dsh-redteam-mode, retrieved 29 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
