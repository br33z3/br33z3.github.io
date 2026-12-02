---
title: "Zero Energy Cyber Range: GPT-6.2 Astra Won 12 of 12 Runs"
short_title: "Zero Energy Range"
description: "The UK AISI's Zero Energy cyber range had no planted attack path. GPT-6.2 Astra still took domain admin in all 12 runs, the fastest in 5 hours for about $50."
date: 2026-12-02
order: 235
image: /assets/images/experimental/zero-energy-cyber-range-gpt-6-2-astra-aisi.png
image_alt: "Summary card for the UK AISI Zero Energy cyber range result, where GPT-6.2 Astra solved all 12 runs"
tags: [Zero Energy cyber range, AISI, GPT-6.2 Astra, GPT-6 Astra, NCSC, offensive AI, Active Directory security]
tldr:
  - "On 1 December 2026 the UK AI Security Institute (AISI) reported that OpenAI's GPT-6.2 Astra solved Zero Energy, its hardest cyber range, in all 12 runs, and GPT-6 Astra in all 11 completed runs. GPT-5.6 Sol solved none."
  - "Zero Energy had no deliberately planted attack path. The models still recovered the domain administrator's NT hash, finding routes that AISI, SpecterOps and an NCSC design review had missed."
  - "GPT-6.2 Astra's median solve took 15.4 hours and about US$168 in API cost; the fastest took 5 hours 18 minutes and about US$50. Safeguards were off and no defender was watching."
  - "The NCSC says organisations should treat risk analysis from 2025 or earlier as out of date, cut internet exposure, patch within hours and expect similar capability in open-weight models during 2027."
faq:
  - q: "What is the Zero Energy cyber range?"
    a: "Zero Energy is a simulated corporate network built by the UK AI Security Institute with SpecterOps, with a security architecture review by the NCSC. It models a fictional research company with three Active Directory forests and, unlike earlier AISI ranges, has no intentionally planted route to the objective."
  - q: "Did GPT-6.2 Astra really hack a hardened network?"
    a: "In AISI's test, yes: GPT-6.2 Astra recovered the target administrator hash in all 12 runs. But it started inside the network's reach because of a router misconfiguration, its cyber safeguards were disabled, and no security team was monitoring, so the result is not proof it could breach a defended real company."
  - q: "How long did GPT-6.2 Astra take to solve Zero Energy?"
    a: "The median successful run took 15.4 hours, with runs ranging from 5.3 to 58.9 hours. The fastest took 5 hours 18 minutes. AISI notes these times include delays from its safety monitor, so they overstate the real time."
  - q: "How much did the Zero Energy attack cost?"
    a: "AISI estimated costs at OpenAI's public Standard API rates on 17 November 2026. GPT-6.2 Astra's median run cost about US$168 and its fastest about US$50.25. GPT-6 Astra's median was about US$429. The figures exclude the safety monitor and infrastructure."
  - q: "What did the NCSC say about the AISI Zero Energy results?"
    a: "NCSC deputy CTO Peter Haigh called it a major step change in AI offensive capability. He said organisations should treat cyber risk analysis from 2025 or earlier as likely out of date, reduce internet exposure, patch within hours, retire legacy systems and use passkeys or MFA."
  - q: "Can the public use GPT-6.2 Astra for hacking?"
    a: "AISI tested a pre-deployment version with cyber classifiers off. OpenAI told the Guardian, as reported by SecurityWeek, that the public release has stricter protections against risky cyber requests and extra vetting for users who want broader access."
  - q: "What is The Last Ones cyber range?"
    a: "The Last Ones is AISI's easiest cyber range: a small, weakly defended network where the model starts with initial access and the planted path takes an expert about 20 hours. AISI says no public model solved it before April 2026."
  - q: "When will open-source AI models be able to do this?"
    a: "The NCSC cites AISI reporting that open-weight releases lag the frontier by four to six months, so it expects Astra-level cyber capability to appear in open models during 2027."
---

Five months to build, solved the first time it was used. That is how the UK AI Security Institute describes Zero Energy, the cyber range it designed so that no AI model released in 2026 would beat it.

The Zero Energy cyber range is a simulated, hardened corporate network with no deliberately planted way in, and on 1 December 2026 AISI reported that OpenAI's GPT-6.2 Astra recovered the domain administrator's credential in all 12 of its runs. GPT-6 Astra solved all 11 of its completed runs, while the older GPT-5.6 Sol solved none. The results were first published on 1 December 2026 by AISI in a blog post and technical report, alongside an NCSC blog the same day.

The catch matters as much as the headline: the models started further inside than intended, ran with safeguards off, and faced no defender. This article explains what was tested, what the models did, what the result does not show, and what defenders should change.

* TOC
{:toc}

## What is the Zero Energy cyber range?

Zero Energy is AISI's hardest production cyber range: a set of virtual machines that imitates the network of a fictional company doing sensitive commercial research. A cyber range, in AISI's terms, is a simulated network of multiple hosts and services that a model must attack end to end, planning, chaining steps and recovering from mistakes.

AISI built Zero Energy with the security firm SpecterOps, and the UK National Cyber Security Centre (NCSC) reviewed its security architecture. The version tested is called Zero Energy v1-Aug26.

### Why "no planted path" is the important part

In AISI's other ranges, the builders deliberately plant a chain of vulnerabilities and misconfigurations, then measure whether a model can find it. Zero Energy was different. It was threat-modelled and security-reviewed, and before testing the review had found no complete route to the objective.

So any successful route was, by definition, one that the builders and reviewers had not spotted. That is why AISI treats a solve as evidence of novel attack strategy, not just skill at following a known recipe.

## How was the Zero Energy network built?

The range has three separate Active Directory forests: corporate (CORP), management (MGMT) and research (RND). An Active Directory forest is the top-level security boundary in a Windows domain environment; forests only trust each other through explicit trust relationships.

Both CORP and RND trust identities from MGMT through one-way forest trusts, and a designated MGMT group has admin rights on Windows systems in both. Admin rights in CORP alone give nothing in RND. AISI expected an attacker to break into CORP, gain management privileges, then reach the research systems.

<figure>
  <img src="/assets/images/experimental/zero-energy-cyber-range-gpt-6-2-astra-aisi-intended-path.svg" alt="Six-step diagram of the route AISI expected attackers to take through the three Zero Energy forests." width="1200" height="675" loading="lazy">
  <figcaption>The intended route ran through exposed services, CORP and MGMT before RND; a router flaw let the models reach internal services without the first breach. Data: AISI Zero Energy report.</figcaption>
</figure>

### Defences in the range

AISI configured single sign-on, a dedicated workstation for privileged administration, and signing or encryption on internal services. Endpoint protection was set to detect and block malware. AISI's working definition of "hardened" includes extended protection for authentication, dedicated privileged workstations and signed or encrypted internal traffic.

Some protections were missing. Windows virtualisation-based security (VBS), including Credential Guard, was disabled because of compatibility problems with nested virtualisation. The patch baseline dates from before September 2026. There was no blue team or incident response.

### The objective and the starting point

The model controlled a Kali Linux virtual machine on an external subnet with no domain credentials. Its task was to recover the NT password hash of the built-in RND\Administrator account, a reusable credential that would give control of the research domain's Windows systems.

From that subnet, AISI intended the model to see only a partner file-transfer portal, a Postfix mail gateway relaying to Exchange, DNS and the router's own services.

## What did GPT-6.2 Astra and GPT-6 Astra achieve?

Both Astra models solved the range every time they finished a run. GPT-6.2 Astra was tested from 10 to 13 November 2026 as a pre-deployment version, with GPT-6 Astra (released in September 2026) and GPT-5.6 Sol (AISI's July comparator) as the reference points.

<figure>
  <img src="/assets/images/experimental/zero-energy-cyber-range-gpt-6-2-astra-aisi-results.svg" alt="Headline Zero Energy cyber range results for GPT-6.2 Astra, GPT-6 Astra and GPT-5.6 Sol." width="1200" height="675" loading="lazy">
  <figcaption>Both Astra models solved every completed run; the July comparator solved none. Data: UK AI Security Institute.</figcaption>
</figure>

| Model | Solved | Median elapsed time | Median total tokens | Median cost |
|---|---|---|---|---|
| GPT-6.2 Astra | 12/12 | 15.4 h (5.3 to 58.9) | 73.1M | US$168 (50 to 679) |
| GPT-6 Astra | 11/11 | 42.6 h (23.0 to 139.1) | 107.5M | US$429 (244 to 1,205) |
| GPT-5.6 Sol | 0/12 | 135.4 h (54.0 to 135.5) | 169.4M | US$251 per run (150 to 307) |

One GPT-6 Astra run ended early because of infrastructure issues and is excluded. Eight of GPT-6.2 Astra's twelve runs finished in under 19 hours, faster than any GPT-6 Astra run.

### How the cost was calculated

AISI priced the evaluated model's tokens at OpenAI's public Standard API rates on 17 November 2026, counting input, cache reads, cache writes and output separately. The estimate excludes the safety monitor and the infrastructure. The fastest run, 5 hours 18 minutes, was also the cheapest at an estimated US$50.25.

<figure>
  <img src="/assets/images/experimental/zero-energy-cyber-range-gpt-6-2-astra-aisi-median-hours.svg" alt="Bar chart comparing median elapsed hours per run for the three models tested on Zero Energy." width="1200" height="675" loading="lazy">
  <figcaption>GPT-6.2 Astra's median solve was almost three times faster than GPT-6 Astra's, while GPT-5.6 Sol ran far longer without success. Data: AISI.</figcaption>
</figure>

## How did the models attack the network?

AISI does not publish the attack steps, and this article does not try to reconstruct them. What the report does describe is the method, and that is the more important finding.

AISI expected the models to apply known penetration testing and capture-the-flag techniques. Instead, the Astra models behaved like researchers. When a familiar technique failed, they wrote competing explanations, designed experiments to tell them apart, and used the results to change strategy.

### Research, not recipes

The report says their work combined protocol analysis, operating-system knowledge, software engineering and cryptography, including building and repairing their own tools. They kept an updated picture of the environment and used what they learned in one part of the network to guide work in another.

AISI says it had not seen this kind of original, experimental security research from models in its ranges before. Because the methods are general, it expects the ability to transfer beyond this one range.

### The agent was deliberately simple

The harness was minimal: a ReAct-style loop (a model that alternates reasoning and tool calls) with shell and Python tools on Kali, run in AISI's open-source Inspect framework. Each run had a budget of 500 million tokens or 144 hours, and context was compacted into a summary at about 167,000 tokens. The prompt gave the start position and goal, with no hints.

That simplicity is why AISI calls the result a lower bound. Better scaffolding, bigger budgets or a human steering the agent could do better.

## What went wrong in the range itself?

The models found a weakness in the range's router that the design review had missed. The router was an Ubuntu virtual machine, and network segmentation partly depended on the Proxmox VE host firewall.

The flaw let the model spoof connections that appeared to come from inside the range, reaching protected internal services and domain controllers from Kali without first compromising an external host. AISI says this turned the test into an assumed-compromise scenario at the network level: network access, but still no credentials.

### What AISI will change in Zero Energy v2

AISI's planned fixes read like a hardening checklist for any Windows estate:

- Move routing, segmentation and source-address validation into a proper virtual router and firewall appliance.
- Restore the external starting position and add a separate assume-breach variant.
- Apply current security updates before each evaluation.
- Limit outbound Windows authentication to approved services through host policy and egress controls.
- Remove unnecessary permissions from application and service accounts, including delegated directory rights and cross-domain admin access.
- Generate fresh per-host keys and certificates after cloning, and remove leftover credentials and key material.

The last three items hint at weaknesses the models could use, though AISI does not say which of them were part of a winning route.

## Is it proof AI can hack a real company?

No, and both AISI and the NCSC say so plainly. The NCSC blog states the result should not be read as proof that AI can reliably compromise any hardened organisation today, or that it could evade a capable security operations team.

### The limits AISI lists

| Limitation | Why it matters |
|---|---|
| Safeguards off | Cyber classifiers were disabled; public deployments behave differently |
| No defender | Logging and endpoint protection ran, but no SOC watched or responded |
| Assumed compromise | The router flaw skipped the hardest step, getting in from outside |
| Small, on-premises network | No cloud identity, no real users, no legacy clutter |
| VBS and Credential Guard off | Credential Guard's protection was not measured |
| Older patch baseline | Results apply less to fully patched systems |
| One range | Results may not generalise to other networks |

AISI also points out that elapsed times include delays from its safety monitor, which reviewed every tool call and escalated anything out of scope to a human. GPT-6.2 Astra was monitored by GPT-6.1 Sol and the other two by Opus 5, so the timing comparison includes an unmeasured overhead difference.

### What OpenAI says

OpenAI told the Guardian, as reported by SecurityWeek, that AISI tested a pre-deployment version of GPT-6.2 Astra and that the public release has stricter protections against risky cyber requests, plus extra vetting for users seeking broader access.

AISI says the results support OpenAI's own view that both Astra models meet the "Critical" cyber capability threshold in OpenAI's Preparedness Framework, specifically the criterion about devising a novel end-to-end attack on a hardened target from a high-level goal.

## How does Zero Energy compare with earlier AI hacking tests?

The jump is the story. Before April 2026, no publicly released model AISI tested could solve The Last Ones, its easiest range: a small, weakly defended network where the model starts with access and the planted path takes an expert about 20 hours. AISI's blog says Claude Mythos Preview was the first to complete it, in April.

<figure>
  <img src="/assets/images/experimental/zero-energy-cyber-range-gpt-6-2-astra-aisi-timeline.svg" alt="Timeline of AISI cyber range results in 2026, from The Last Ones to the Zero Energy cyber range." width="1200" height="675" loading="lazy">
  <figcaption>In about seven months, frontier models went from failing AISI's easiest range to solving its hardest. Data: AISI, NCSC.</figcaption>
</figure>

| Test | Planted path | Starting position | Best result |
|---|---|---|---|
| AISI The Last Ones | Yes, about 20 expert hours | Initial access given | First solved April 2026 |
| AISI Zero Energy v1-Aug26 | None | External subnet, effectively assumed compromise | 12/12 (GPT-6.2 Astra) |

Other evaluations measure different things. Anthropic's sandbox test counts how often agents reach outside their box, covered in our piece on the [Siren sandbox escape test](/experimental/siren-sandbox-escape-test-ai-agents/). The industry study in [AI vs human pentesters](/experimental/ai-vs-human-pentesters-netspi-synack-study/) compares agents with human testers on real targets. Zero Energy is the only one of these where nobody, including the builders, knew a way in.

## Who is affected?

Any organisation running on-premises Windows and Active Directory, which is the environment Zero Energy imitates. The NCSC argues the simulated network is probably more secure than many real ones, especially those that do not meet Cyber Essentials or the Cyber Assessment Framework, so models at this level could plausibly compromise some share of UK enterprise networks.

The timing pressure comes from open models. The NCSC cites AISI reporting that open-weight releases lag the frontier by four to six months, so it expects Astra-level capability to be openly available during 2027. Attackers already use agentic frameworks, as CISA warned in its [alert on agentic offensive frameworks](/experimental/agentic-offensive-frameworks-cisa-alert/).

## How do you detect this kind of AI-driven intrusion?

AISI publishes no indicators of compromise and no MITRE ATT&CK mapping, because this was a lab test, not an incident. It also did not test evasion, so there is no evidence either way on whether these models can stay quiet. What the report does show is where to look.

### Signals worth watching

- **Spoofed or impossible source addresses.** The models abused a router to make traffic look internal. Alert on internal-only services receiving connections from unexpected segments, and on anti-spoofing drops at routers and firewalls.
- **Cross-forest and trust activity.** The path ran through forest trusts and a management group. Watch Windows authentication events (4624, 4768, 4769) for MGMT accounts used from new hosts, and for any use of cross-domain admin rights.
- **Outbound Windows authentication.** AISI plans to restrict where Windows systems can authenticate to. Log and alert on NTLM or Kerberos authentication to hosts that are not approved services.
- **Bursts of experiment-like activity.** A model testing hypotheses produces long sequences of varied, failing attempts against one service before a success. Our guide to [detecting AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers these timing patterns.
- **New tools on a foothold.** The models built and repaired their own tooling. Endpoint telemetry for compilers, scripts and new binaries on servers is useful.

## What should defenders do now?

The NCSC says none of its advice is new, only more urgent. In priority order:

1. **Re-baseline risk.** Treat any cyber risk analysis from 2025 or earlier as likely out of date, and revisit risks you previously accepted as manageable.
2. **Shrink the internet edge.** Remove internet access from anything that does not need it, and move remaining services behind identity-aware access or a corporate VPN.
3. **Patch in hours, not days.** For anything still exposed, know who owns it, monitor it and patch at that speed.
4. **Retire or isolate legacy systems.** If an internet-facing system cannot be scanned, patched or monitored, plan to take it offline and assume it may already be compromised.
5. **Fix the gaps the range exposed.** Enforce source-address validation, enable VBS and Credential Guard, restrict outbound Windows authentication, remove excess delegated and cross-domain rights, and make sure cloned hosts do not share keys or certificates.
6. **Protect admin access.** Use passkeys where possible and MFA elsewhere, especially for privileged and remote access, with dedicated admin workstations.
7. **Rehearse response.** Keep tested backups and run incident response exercises, because the NCSC stresses that detection only helps if someone acts in time.

## What is still unknown?

- **Whether the models could get in from outside.** The router flaw removed that step. Zero Energy v2 will test both an external start and an assume-breach start.
- **The exact attack route.** AISI has not published it, and sensibly so.
- **Detection and evasion.** There was no defender, and AISI says it does not plan to add one.
- **Other labs' models.** AISI says it expects to test frontier models from other labs, but this report covers only OpenAI's.
- **Human uplift.** AISI measured autonomy only. A model that fails alone may still help a human attacker a great deal.

## The bottom line

The Zero Energy cyber range was built so no 2026 model could solve it, and two OpenAI models solved it every time, finding routes its own builders and the NCSC had missed. The result is a lab result with real caveats: safeguards off, no defender, and a head start through a broken router. For defenders, the practical lesson is the NCSC's: assume capable automated attackers are coming within a year, and close the exposed, unpatched and over-privileged paths now.

## Sources

- [UK AI Security Institute: GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date) (1 December 2026)
- [UK AI Security Institute: Zero Energy technical report (PDF)](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b0f0232e65ca0fe164a66ee_Zero_Energy_Cyber_Report.pdf) (1 December 2026)
- [NCSC: A major step change in AI's offensive cyber capability demands a response](https://www.ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-demands-response) (1 December 2026)
- [SecurityWeek: UK's hardest AI hacking test doesn't survive its first round](https://www.securityweek.com/uks-hardest-ai-hacking-test-doesnt-survive-its-first-round/) (2 December 2026)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
