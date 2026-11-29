---
title: "SpecterOps Sage: The AI Operator Living Inside Mythic C2"
short_title: "SpecterOps Sage"
description: "SpecterOps Sage is an open-source AI operator in Mythic C2 that chains 15 Active Directory attack steps under human approval. How it works and how to detect it."
date: 2026-11-29
order: 85
image: /assets/images/experimental/specterops-sage-mythic-c2-ai-operator.png
image_alt: "SpecterOps Sage, an AI operator that runs inside the Mythic command and control framework"
tags: [SpecterOps Sage, Mythic C2, offensive AI, red team tools, Active Directory, BloodHound, threat detection]
tldr:
  - "SpecterOps Sage is an open-source AI assistant that installs into the Mythic C2 server as a chat container. It reads live callbacks, tasks, credentials and BloodHound data, then proposes the next attack step as a normal Mythic task."
  - "By default every action against a target needs an operator's approval. An experimental auto mode can chase an objective alone, but SpecterOps says it has only been exercised against the GOAD lab."
  - "The README documents a 15-step capability layer that chains BloodHound collection, GPO abuse, DCSync, golden tickets and certificate abuse, with each step unlocked only by proof of the last."
  - "Sage adds no new implant, so defenders detect it the way they detect the Mythic agent and the Active Directory techniques it drives. Speed, not stealth, is the change to plan for."
faq:
  - q: "What is SpecterOps Sage?"
    a: "Sage is an open-source AI operator for the Mythic command-and-control framework, released by SpecterOps under GPL-3.0. It runs as a chat container inside a Mythic v4 server, reasons over the operation's data and BloodHound graph, and proposes or runs Mythic tasks."
  - q: "Does Sage hack targets on its own?"
    a: "Not by default. Conversation mode is read-only and supervised mode stops every guarded action at an approval card. A separate auto mode can work an objective without per-action approval, but SpecterOps calls it experimental and says it was only exercised against the GOAD lab."
  - q: "Which AI models does Sage support?"
    a: "The README lists OpenAI, AWS Bedrock, Anthropic and Ollama as the tested providers. The OpenAI setting also works with any OpenAI-compatible endpoint, such as a LiteLLM proxy or a self-hosted model, and version 0.4.0 added settings for OpenAI's Responses API and Daybreak access programs."
  - q: "Which Mythic agents work with Sage?"
    a: "Sage discovers commands from any payload's advertised schema, but only the Apollo agent has been live-validated. Automated graph collection has profiles for Apollo and Merlin only, and other agents are untested."
  - q: "Is Sage the same as ARTEX?"
    a: "No. ARTEX is a separate agentic pentest framework that the FBI warned about on 13 November 2026 after threat actors used it in intrusions. Sage is a SpecterOps project that lives inside Mythic, gates actions behind operator approval by default and is published for authorised use."
  - q: "How do you detect Sage activity?"
    a: "Sage itself never connects to targets, so there is no Sage traffic to catch. Detect the Mythic payload it drives and the Active Directory techniques in its capability chain: BloodHound-style collection, GPO changes, new replication rights, DCSync, forged Kerberos tickets and unusual certificate enrolment."
  - q: "Can attackers use Sage?"
    a: "The code is public under GPL-3.0, so anyone running Mythic can install it. SpecterOps marks it as beta, authorised use only, and says its behaviour on production networks is not yet well understood."
  - q: "What does Sage send to the AI model?"
    a: "The README says Mythic-derived content may reach the configured model route, checkpoints and traces. It warns that the read_credentials tool can place raw secrets in the model context, so teams should pick a model route they trust with client data."
---

A red team operator types a goal into a chat window inside their C2 server, and an AI proposes the next Active Directory attack step as a ready-to-run task. That is SpecterOps Sage, released on 10 November 2026 and updated to version 0.4.0 two weeks later.

In short: SpecterOps Sage is an open-source AI operator that lives inside the Mythic command-and-control (C2) framework and drives existing Mythic implants under human approval, so defenders face familiar techniques arriving faster, not a new kind of malware.

This guide covers what Sage is, how it works, what it can and cannot do, how it compares with ARTEX, and what defenders should watch for.

* TOC
{:toc}

## What is SpecterOps Sage?

Sage is an AI assistant for Mythic, the open-source C2 framework that SpecterOps maintains. A C2 framework is the server and implant software an operator uses to control compromised machines. The Mythic repository, `its-a-feature/Mythic`, had 4,954 GitHub stars on 29 November 2026.

Sage installs into a Mythic v4 server as a chat container, the same way a payload type or C2 profile does. It has no function outside Mythic. The SpecterOps launch post, written by Russel Van Tuyl, describes it as an AI harness: code that wraps a general-purpose language model with tools, prompts, state and checks so it can do a specialised job.

The README states the key design rule plainly: Sage drives Mythic and operates through your Mythic payloads, and the Sage process must not connect directly to target LDAP, SMB, Kerberos, WinRM, RPC or HTTP services. Every target-facing action is an ordinary Mythic task run by an implant that is already in place.

### The project in numbers

The GitHub API shows `MythicAgents/sage` was created on 3 April 2025 and is licensed GPL-3.0. On 29 November 2026 it had 54 stars, 7 forks and a push that same day. Releases run from v0.1.0-alpha in January 2026 to v0.4.0 on 24 November 2026, which GitHub marks as a pre-release.

The top contributor account, Ne0nd0g, has 649 commits. SpecterOps says development and testing so far have largely been done by one person.

<figure>
  <img src="/assets/images/experimental/specterops-sage-mythic-c2-ai-operator-key-numbers.svg" alt="Four headline figures for Sage: 237 tradecraft files, 15 capabilities, 6 specialist agents and 54 stars." width="1200" height="675" loading="lazy">
  <figcaption>Sage is small by star count but ships a large tradecraft library and a fixed attack-capability chain (data: GitHub API, Sage README, SpecterOps).</figcaption>
</figure>

## Why does Sage matter now?

Sage arrives in a month dominated by attackers using AI agent frameworks. On 13 November 2026 the FBI issued a FLASH advisory on ARTEX, which SpecterOps summarises as describing attacks that went from initial targeting to privileged access in under three hours. Our earlier piece on [why ARTEX became popular with attackers](/experimental/artex-framework-why-so-popular/) covers that tool in depth.

Sage is the other side of the same trend: a mainstream red team vendor building AI into the C2 that many testers already use. In a September 2026 post on AI for offensive security, SpecterOps disclosed that it is an OpenAI Daybreak Cyber Partner. Sage 0.4.0 added settings for OpenAI's Daybreak access programs, linking it to the models described in our article on [OpenAI Daybreak Red Team](/experimental/openai-daybreak-red-team-ai-pentesting/).

For defenders, the point is simple. The same graph-driven Active Directory tradecraft that red teams have run by hand for years can now be proposed and sequenced by a model inside the C2 console.

## How does Sage work?

Sage runs an observe, model, select, execute, verify loop. It observes state from Mythic and BloodHound, models the available actions as typed capabilities, selects one, runs it as a Mythic task, checks the effect against real output and then re-plans.

### Six specialist agents under a supervisor

Requests go to a Supervisor agent, which routes work to specialists. The README lists six: Mythic_Operator for C2 tasking, Mythic_Payload for building payloads, BloodHound for collecting and analysing the attack graph, MCP_Manager for third-party MCP servers, a Generalist with no tool access, and a local Sandbox for scratch computation.

MCP, the Model Context Protocol, is a standard way to plug external tools into an AI model. Sage reaches BloodHound through a community MCP server and can bridge others, such as SpecterOps' Nemesis.

Each agent's instructions are plain Markdown files. An operator can edit one, start a new chat and change that agent's behaviour without touching Python, which is how a team ships its own playbook with an engagement.

### Three modes of authority

Every chat channel runs in one of three modes:

| Mode | What Sage may do | Validation stated by SpecterOps |
|---|---|---|
| Conversation (default) | Read and answer only | Not applicable |
| Supervised | Propose one guarded action at a time; it runs only after Accept | Live evidence from GOAD with an Apollo foothold and one model route |
| Auto | Pursue a configured objective without per-action approval | Experimental, GOAD lab only; not run live on 0.4.0 |

In supervised mode, approval is default-deny. The operator can Accept the exact prepared action, Reject it, or Respond with guidance that Sage considers before proposing again. GOAD (Game of Active Directory) is a public vulnerable lab used for practising Active Directory attacks.

### Code builds the commands, not the model

The most interesting design choice is in auto and objective-led runs. A deterministic controller honours the model's intent to act but owns which capability runs and how its command is built. The README cites planning research such as LLM+P and LLM-Modulo frameworks for this split: let the model judge, let code execute and verify.

Sage also validates every argument against the live payload's advertised command schema before tasking. This reduces the invented commands and wrong parameters that make naive AI agents unreliable.

### Progress needs proof

Sage records gains in an Engagement State Ledger. A gain counts as achieved only with proof, such as a Mythic callback, task, credential ID or a BloodHound fact derived from collected data. Operators can view the ledger with `/state`, retract rows and export it as JSON.

## What can Sage actually do?

Sage ships two layers of offensive knowledge. The first is a corpus of tradecraft references: the README counts 237 files, while the launch post says more than 200 playbooks covering Active Directory attack paths, ADCS abuse and ACL chains.

The second is a 15-step capability layer of typed actions with preconditions, expected effects and verifiers. The README gives an example chain, shown below.

<figure>
  <img src="/assets/images/experimental/specterops-sage-mythic-c2-ai-operator-capability-chain.svg" alt="Six-stage flow from BloodHound collection through GPO abuse, DCSync and golden tickets to ADCS abuse." width="1200" height="675" loading="lazy">
  <figcaption>Each step in Sage's capability chain unlocks only after verified proof of the previous one (data: Sage README).</figcaption>
</figure>

In plain terms: collect BloodHound data, turn write access on a Group Policy Object into SYSTEM-level code execution, grant directory replication rights, pull the krbtgt account's secret with DCSync, forge a golden ticket, then abuse Active Directory Certificate Services (ADCS). DCSync is a technique that impersonates a domain controller to request password hashes. A golden ticket is a forged Kerberos ticket signed with the krbtgt key.

The launch post's demo shows the start of this chain in a lab: from a foothold, Sage collects BloodHound data and turns GPO write access into Domain Admin, with the operator approving each step.

### Tools come from the operator

Sage bundles no offensive binaries. Its tools folder ships empty, and operators drop in programs such as Rubeus, Certify or SharpHound. Sage then stages them into Mythic and runs them through a callback. The README notes that staging a file never authorises running it.

### Which Mythic agents and models work?

Sage discovers commands from any payload type, but live qualification has used only the Apollo agent, at version v0.1.0-rc1. Automated graph collection has profiles for Apollo and Merlin only.

The tested model providers are OpenAI, AWS Bedrock, Anthropic and Ollama. Pointing the OpenAI setting at any OpenAI-compatible endpoint, such as a LiteLLM proxy or a self-hosted model, also works. SpecterOps says the only live-validated route so far is LiteLLM.

## Timeline

<figure>
  <img src="/assets/images/experimental/specterops-sage-mythic-c2-ai-operator-timeline.svg" alt="Timeline of Sage from repository creation in April 2025 to release 0.4.0 on 24 November 2026." width="1200" height="675" loading="lazy">
  <figcaption>Sage spent about 18 months in development before its public launch post, then shipped two releases in two weeks (data: GitHub API, SpecterOps).</figcaption>
</figure>

Version 0.4.0 added chats that survive a Sage restart, in-place model switching, OpenAI Responses API support and a rule that each supervised step must match an action current evidence supports. The release notes state that a restart never restarts autonomous work and that an approved action interrupted by a restart is never resent.

## Sage vs ARTEX: how do they compare?

Both are AI agent systems for offensive work, but they sit in very different places. The table compares what public sources opened for this article say.

| | SpecterOps Sage | ARTEX |
|---|---|---|
| Where it runs | Inside a Mythic v4 server | Standalone framework |
| Touches targets | Only through existing Mythic implants | Directly, per the FBI advisory as summarised by SpecterOps |
| Default autonomy | Read-only; actions need approval | Automates reconnaissance, exploitation and privilege escalation |
| Documented speed | No timing figures published | Privileged access in under three hours in some attacks |
| Real-world misuse reported | None found | FBI FLASH advisory, 13 November 2026 |
| Licence | GPL-3.0, public | See our [ARTEX article](/experimental/artex-framework-why-so-popular/) |

The difference that matters for defenders is the foothold. ARTEX-style tools can start from the internet. Sage starts from an implant that is already running, so it changes the speed of post-exploitation rather than the way in.

### What the research says about AI autonomy

SpecterOps cites outside research to explain why it built a heavy harness. The Incalmo paper reports that existing LLM attack systems succeeded on 3 of 40 multi-host networks, and on 37 of 40 when a separate service tracked context and assets. The September post also cites AutoPenBench, where a fully autonomous agent succeeded 21% of the time.

<figure>
  <img src="/assets/images/experimental/specterops-sage-mythic-c2-ai-operator-autonomy-research.svg" alt="Bar chart comparing AI attack success: 3 of 40 alone, 37 of 40 with state tracking, 21 percent autonomous." width="1200" height="675" loading="lazy">
  <figcaption>The harness, not the model, made the biggest difference in the research SpecterOps cites (data: Incalmo and AutoPenBench, as cited by SpecterOps).</figcaption>
</figure>

These are third-party lab results quoted by SpecterOps, not Sage measurements. SpecterOps says its own Sage evaluation will come in a later post.

## Is Sage magic? The limits SpecterOps admits

Sage's documentation is unusually blunt about what is not proven:

- **Beta and authorised use only.** The README warns that behaviour on a production network is not yet well understood and that an autonomous agent driving a C2 carries real risk of unintended impact.
- **Auto mode is troublesome.** The September post says autonomous mode has been troublesome in practice, and SpecterOps keeps it in research status.
- **Narrow validation.** One payload (Apollo), one model route (LiteLLM) and one lab (GOAD). Other agents, models and networks are unvalidated.
- **The Supervisor can over-delegate.** The README notes it does not yet plan bounded steps and can hand a specialist the whole objective.
- **No published benchmark.** The launch post gives no success rates or time comparisons for Sage itself.
- **Mostly self-reported.** At the time of writing, the public material on Sage comes from SpecterOps and its repository. We found no independent testing.

The September post also lists general limits of AI in offensive work: models grade themselves generously, one misread tool output can corrupt later steps, and lab success does not transfer cleanly to networks with active defenders.

## Who is affected?

Sage does not exploit any vulnerability, so no product is affected in the CVE sense. It matters to three groups:

1. **Organisations that hire red teams.** Testers using Sage may move through Active Directory faster. Ask your provider whether they use AI operators, which model route sees your data and what approval mode they run.
2. **Defenders of Active Directory and ADCS.** Every capability in the chain depends on misconfigurations that already exist: writable GPOs, excess replication rights and weak certificate templates.
3. **Anyone who hunts for open-source C2.** Mythic, its agents and now Sage are all public code. Our [AdaptixC2 article](/experimental/adaptixc2-c2-framework-ransomware-detection/) shows how quickly a free red team C2 can turn up in real intrusions.

## How do you detect Sage activity?

There is no Sage network traffic to catch at the target, because Sage talks only to Mythic and BloodHound on the control plane. Detection therefore means catching the implant and the techniques.

### Log sources to use

- Domain controller security logs and directory service change auditing, for GPO edits and permission changes.
- Kerberos ticket events on domain controllers, for forged or anomalous tickets.
- ADCS issuance logs, for unusual certificate requests.
- EDR process and module telemetry on endpoints running the Mythic agent.

### Behaviours and ATT&CK techniques

SpecterOps publishes no indicators or ATT&CK mappings for Sage. The mapping below is our own, based on the capability chain in the README:

| Capability step | MITRE ATT&CK technique | What to watch |
|---|---|---|
| Collect graph | T1087 Account Discovery, T1069 Permission Groups Discovery | Bursts of LDAP enumeration from one host |
| GPO to SYSTEM | T1484.001 Group Policy Modification | GPO changes outside change windows |
| Grant DCSync | T1222 Permissions Modification | New replication rights on the domain object |
| DCSync krbtgt | T1003.006 DCSync | Replication requests from non-DC hosts |
| Golden ticket | T1558.001 Golden Ticket | Tickets with odd lifetimes or missing pre-auth events |
| ADCS abuse | T1649 Steal or Forge Authentication Certificates | Enrolment in sensitive templates by unusual accounts |

### Watch the tempo

AI-driven chains compress hours of manual work. A tight sequence of enumeration, GPO change, rights change and DCSync from related accounts is a stronger signal than any single event. Our guide on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers timing-based signals in more depth.

## What should defenders do?

1. **Remove the paths first.** Audit who can edit GPOs that apply to servers and domain controllers, and who holds replication rights. SpecterOps' own advice after the ARTEX advisory is to work backward from critical systems and fix the permissions that remove the most paths.
2. **Fix ADCS templates.** Review certificate templates for the ESC-style weaknesses BloodHound flags. Our [BloodHound 9.10 article](/experimental/bloodhound-9-10-adcs-esc11-esc16-attack-paths/) lists the newest ones.
3. **Alert on DCSync from non-DCs.** This single detection catches the most damaging step in the chain.
4. **Plan for a krbtgt reset.** If DCSync of the krbtgt account is ever confirmed, assume forged tickets are possible and have a tested procedure ready for resetting it.
5. **Set rules for your own red team.** Agree in writing which approval mode is allowed, which model provider sees engagement data and whether auto mode is banned on production.
6. **Test detection speed.** Run a purple team exercise where the chain executes in minutes, and measure whether your SOC responds before the DCSync step.

## Open questions

- **How well does it work?** SpecterOps has not yet published its Sage evaluation.
- **Data exposure.** The README says Mythic content may reach the model route, and that reading credentials can place raw secrets in the model context. How testers handle that with client data is up to each team.
- **Misuse.** We found no public report of attackers using Sage. Whether criminal operators adopt it, as they adopted other open red team tools, is unknown.
- **Auto mode's future.** SpecterOps describes it as research. Whether it becomes a supported feature is not stated.

## The bottom line

SpecterOps Sage puts an AI planner inside the Mythic console, and by default it still waits for a human to approve every move. It does not invent new attacks; it sequences known Active Directory abuse faster. Defenders who remove writable GPOs, stray replication rights and weak certificate templates take away most of what it can do.

## Sources

- SpecterOps, [Sage: AI for Assumed-Breach Operations, Built Into Mythic](https://specterops.io/blog/2026/11/10/sage-ai-for-assumed-breach-operations-built-into-mythic/) (10 November 2026)
- SpecterOps, [AI for Offensive Security: What Works, What Does Not, and How to Adopt It](https://specterops.io/blog/2026/09/24/ai-for-offensive-security/) (24 September 2026)
- SpecterOps, [The FBI ARTEX Advisory and the Paths to Your Critical Systems](https://specterops.io/blog/2026/11/19/blog-fbi-artex-warning-attack-paths) (19 November 2026)
- GitHub, [MythicAgents/sage repository, README and CHANGELOG](https://github.com/MythicAgents/sage) and GitHub API data retrieved 29 November 2026
- GitHub, [Sage release notes](https://github.com/MythicAgents/sage/releases)
- SpecterOps, [Sage documentation](https://docs.specterops.io/mythic-agents/sage-docs/home)
- GitHub, [its-a-feature/Mythic](https://github.com/its-a-feature/Mythic)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
