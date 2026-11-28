---
title: "ARES Red Team Platform: 66 Modules, One Developer"
short_title: "ARES Red Team Platform"
description: "ARES red team platform runs 66 attack modules against Active Directory and cloud, with 1,118 GitHub stars. What it does, its gaps and how to detect it."
date: 2026-11-28
order: 24
image: /assets/images/experimental/ares-red-team-platform-active-directory-cloud.png
image_alt: "ARES red team platform module catalog for Active Directory and cloud attack path validation"
tags: [ARES, red team tools, Active Directory, BloodHound, Kerberoasting, MITRE ATT&CK, open source]
tldr:
  - "ARES is a self-hosted, MIT-licensed red team platform on GitHub (Mafifrizi/ARES) that runs 66 active modules mapped to more than 60 MITRE ATT&CK techniques across Active Directory, cloud, Windows, Linux and EDR."
  - "It plans attacks toward a goal such as domain_admin using BloodHound data and graph heuristics. LLM planning with Claude, OpenAI or a local Ollama model is optional, not the default."
  - "The repository has 1,118 stars and 257 forks, but 467 of its 468 commits come from one pseudonymous developer, and its own docs say audited P0/P1 execution defects remain unfixed."
  - "Its modules use well-known techniques such as Kerberoasting, AS-REP roasting, DCSync and NTLM relay, so standard Kerberos and replication detections still apply."
faq:
  - q: "What is the ARES red team platform?"
    a: "ARES is an open-source, self-hosted platform that runs offensive validation modules against Active Directory, cloud and endpoints inside a defined scope, maps attack paths and produces reports. It is published on GitHub as Mafifrizi/ARES under the MIT licence."
  - q: "Is ARES an AI hacking tool?"
    a: "Not by default. Its planner uses graph rules and a local scoring engine. An optional module called ai.autonomous_planner can ask Claude, OpenAI or a local Ollama model to propose a plan, but the operator has to enable it."
  - q: "Is ARES the same as IBM ARES or Dreadnode Ares?"
    a: "No. IBM ARES is an AI robustness evaluation system for testing language models, and Dreadnode's ares is a platform where LLM red and blue team agents fight on live infrastructure. Mafifrizi/ARES is a separate Active Directory and cloud red team tool."
  - q: "Is ARES safe to run on a production network?"
    a: "Treat it with caution. It is mostly the work of one developer, has had one tagged release, and its own module guide says execution defects found in an internal audit are not fixed yet. Review the code and test in a lab first."
  - q: "How do I detect ARES in my environment?"
    a: "Detect the techniques, not the tool. Watch for RC4 Kerberos service ticket requests (event 4769, encryption type 0x17), AS-REP requests without pre-authentication (event 4768, pre-auth type 0), unexpected directory replication and NTLM relay activity, and file reads of Linux keytabs and SSSD caches."
---

A red team platform with 66 attack modules, 1,118 GitHub stars and an encrypted loot vault was built almost entirely by one person who gives no real name. That is ARES, and a 3 November write-up put it in front of a much wider audience.

In short: the ARES red team platform is a free, MIT-licensed tool that chains Active Directory and cloud attack techniques toward a goal such as Domain Admin, then writes up what it proved. It is useful for authorised testing, but it is not finished, and its own documentation says so.

## What is the ARES red team platform?

ARES is a self-hosted web application with a Python FastAPI backend and a React dashboard. Its README describes it as operator-directed red team orchestration for enterprise red teams, MSSPs and SOCs.

The idea is simple. You define a campaign and its scope, pick a goal, and ARES runs real modules against real targets, keeping only findings it could prove. Cyber Security News, which covered it on 3 November 2026, framed it as the opposite of a vulnerability scanner that lists CVEs nobody verified.

| Fact | Value | Source |
|---|---|---|
| Repository | Mafifrizi/ARES | GitHub API |
| Created | 21 June 2026 | GitHub API |
| Stars / forks | 1,118 / 257 | GitHub API, 28 November 2026 |
| Licence | MIT | GitHub API and README |
| Tagged releases | 1 (v6.0.0, 22 June 2026) | GitHub API |
| Last push | 12 November 2026 | GitHub API |
| Commits by top author | 467 of 468 | GitHub contributors API |
| Active modules | 66 (70 catalogued, 4 disabled) | Module guide |
| Unit tests claimed | 5,074 | README |

<figure>
  <img src="/assets/images/experimental/ares-red-team-platform-active-directory-cloud-by-the-numbers.svg" alt="Three headline figures for ARES: 66 active modules, 1,118 GitHub stars and 5,074 claimed unit tests." width="1200" height="675" loading="lazy">
  <figcaption>ARES pairs a large module catalogue with wide popularity, though the test count is the README's own claim.</figcaption>
</figure>

One detail differs between sources. Cyber Security News calls ARES open-core, with a sponsorship page funding work. The repository itself is MIT-licensed and lists GitHub Sponsors and Saweria for donations, with no paid tier described.

## What can ARES actually do?

The module guide sorts its catalogue into 13 categories: recon, network, Active Directory, credential, lateral movement, Windows, Linux, cloud, EDR, OPSEC, AI, exfiltration and persistence. Each module is tagged with ATT&CK techniques and a noise level.

For Active Directory, ARES ingests BloodHound data or maps sessions live, then computes the shortest path to Domain Admin and the chokepoints along the way. Its documented reference chain enumerates users and service accounts, then runs Kerberoasting against a chosen service account.

<figure>
  <img src="/assets/images/experimental/ares-red-team-platform-active-directory-cloud-reference-chain.svg" alt="Four-step flow of the ARES Active Directory reference chain ending in Kerberoasting." width="1200" height="675" loading="lazy">
  <figcaption>ARES ingests BloodHound data, computes the path to Domain Admin, then runs documented techniques such as Kerberoasting.</figcaption>
</figure>

High-noise modules in the catalogue include DCSync, authentication coercion, NTLM relay and PsExec-style lateral movement. The guide says these should be treated as approval-only actions.

Cloud modules cover AWS, Azure and GCP posture and identity paths. There is also a gateway that lets AI coding clients such as Cursor or Claude Desktop drive ARES through MCP, with scope checks and single-use confirmation tokens.

## Is ARES an AI pentest agent?

Not by default, and that sets it apart from the agent frameworks we compared in [Strix vs Shannon vs PentAGI](/experimental/strix-vs-shannon-vs-pentagi-ai-pentest-agents/). Its internal planner ranks next steps with local scoring and graph heuristics.

An optional module, ai.autonomous_planner, can ask Claude, OpenAI or a local Ollama model to propose a plan toward goals such as domain_admin, cloud_admin or full_compromise. The module guide itself labels this planner billable and nondeterministic.

## Which ARES is this?

The name is crowded, which matters if you are searching for it. Several unrelated projects share it:

- **Mafifrizi/ARES**: the AD and cloud red team platform in this article.
- **IBM ARES**: an AI robustness evaluation system for testing language models.
- **dreadnode/ares**: a platform where LLM-driven red and blue team agents operate against each other on live infrastructure.
- **dutchcoders/ares**: an older phishing toolkit from 2017.

The README also carries a notice that the project has no connection to any cryptocurrency token using the ARES name.

## What are the limits of ARES?

This is the part the launch coverage skipped. The project's own module guide is unusually frank about it.

- **Execution safety is not finished.** The guide says P0/P1 execution defects found in an internal audit "remain unfixed until later Phase 5C work", and that the dashboard and API are not yet one canonical execution gateway.
- **Retries and timeouts are unproven.** The guide records idempotency as unproven for 61 modules, and compensation and timeout settlement as unproven for all 62 first-party modules it audited.
- **Scope safety is self-enforced.** ARES promises a fail-closed scope enclave using an application check plus the OS firewall. That is a design claim, and no independent test of it has been published.
- **Bus factor of one.** One developer wrote nearly every commit. There is one tagged release, from June, despite months of later work.

None of this makes ARES useless. It means you should read the code, run it in a lab, and confirm the scope controls block out-of-range addresses before pointing it at anything that matters, which is also what Cyber Security News advised.

## How do you detect ARES activity?

Detect the techniques, not the tool name. ARES automates attacks defenders already know how to see.

1. **Kerberoasting.** Alert on successful service ticket requests (event 4769) with RC4 encryption type 0x17, especially many distinct services from one account in a short window. Elastic and Splunk both ship rules for this.
2. **AS-REP roasting.** MITRE's detection strategy flags event 4768 with pre-authentication type 0 against accounts that should require it.
3. **DCSync and relay.** Watch for directory replication requests from hosts that are not domain controllers, and for coercion followed by NTLM authentication to unexpected hosts.
4. **Linux AD hosts.** ARES's Linux suite parses keytabs, credential caches and SSSD databases in Python without launching tools like klist or secretsdump. Its docs say this avoids execve telemetry, so add file-access auditing on those files instead of relying on process logs.
5. **Exposed dashboards.** ARES serves a web dashboard. Hunt for unexpected FastAPI and React consoles on internal hosts, a lesson covered in our report on [4,200 exposed attack framework servers](/experimental/exposed-ai-attack-framework-servers-shadowserver/).

If you run ARES yourself, its noise ratings are a free purple team exercise: run a low-noise chain, then check which steps your SOC saw. Our piece on [AI agent honeypots](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/) shows how decoy accounts can make the same paths noisy for real attackers.

## The bottom line

ARES packages well-known Active Directory and cloud techniques into a goal-driven, reportable workflow, and its popularity shows demand for that. It is also a one-person project whose own docs list unfixed execution defects. Use it in a lab, keep your Kerberos and replication detections sharp, and the tool will tell you more about your defences than about its author.

## Sources

- Cyber Security News, [ARES AI Red Team Platform Automates 66 Attack Modules for Active Directory and Cloud Security Testing](https://cybersecuritynews.com/ares-ai-red-team-platform/), 3 November 2026
- GitHub, [Mafifrizi/ARES repository, README and docs/modules.md](https://github.com/Mafifrizi/ARES), accessed 28 November 2026
- MITRE ATT&CK, [Detect AS-REP Roasting Attempts (T1558.004)](https://attack.mitre.org/detectionstrategies/DET0113)
- MITRE ATT&CK, [Detect Kerberoasting Attempts (T1558.003)](https://attack.mitre.org/detectionstrategies/DET0157/)
- Elastic, [Newly Observed RC4 Kerberos Service Ticket Request](https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/windows/credential_access_kerberos_service_ticket_rc4)
- Splunk, [Kerberoasting SPN request with RC4 encryption](https://research.splunk.com/endpoint/5cc67381-44fa-4111-8a37-7a230943f027)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
