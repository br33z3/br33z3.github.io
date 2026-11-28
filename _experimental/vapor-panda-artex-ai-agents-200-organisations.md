---
title: "VAPOR PANDA: 200+ Targets in 11 Days With ARTEX AI Agents"
short_title: "VAPOR PANDA"
description: "VAPOR PANDA, a China-nexus group, aimed ARTEX AI agents at 200+ organisations in 14 countries in 11 days, CrowdStrike says. Nine were breached. What to fix."
date: 2026-11-28
order: 15
image: /assets/images/experimental/vapor-panda-artex-ai-agents-200-organisations.png
image_alt: "VAPOR PANDA campaign: one ARTEX controller directing AI agents against more than 200 organisations"
tags: [VAPOR PANDA, ARTEX, CrowdStrike, China-nexus, BLOODALCHEMY, offensive AI, threat intelligence]
tldr:
  - "CrowdStrike says the China-nexus group VAPOR PANDA used the ARTEX agent framework against more than 200 organisations in at least 14 countries over 11 days from 17 October 2026."
  - "CrowdStrike confirmed post-exploitation and the BLOODALCHEMY backdoor at nine organisations, plus password spraying against at least 12 more."
  - "The agents ran mostly on DeepSeek. In one intrusion the planning agents used about 1.4 billion input tokens, and a human operator steered them at decision points."
  - "No zero-day or named CVE appears in the reported chains: unsigned SAML, XXE, cloud metadata, unrotated keys and leaked VPN files did the work."
faq:
  - q: "What is VAPOR PANDA?"
    a: "VAPOR PANDA is CrowdStrike's name for a China-nexus espionage group. SafeBreach notes it was first tracked as the cluster VexatiousTemper and overlaps with what Trend Micro calls Earth Estries. CrowdStrike links it to the BLOODALCHEMY backdoor."
  - q: "How many organisations did VAPOR PANDA breach with ARTEX?"
    a: "CrowdStrike says the campaign targeted more than 200 organisations and confirmed post-exploitation activity at nine. SafeBreach stresses that 200+ counts targets, not victims. A larger figure of about 140 has been attributed to CyberScoop, but it could not be verified for this article."
  - q: "Which AI model did VAPOR PANDA use?"
    a: "CrowdStrike says the group ran ARTEX primarily on DeepSeek, supplemented by a second, subscription-based commercial LLM that CrowdStrike could not identify."
  - q: "Is VAPOR PANDA the same as Storm-0940?"
    a: "No. CrowdStrike says this campaign is separate from the ARTEX activity Microsoft reported under the Storm-0940 name, even though both are China-aligned and both used ARTEX."
  - q: "How do you detect ARTEX activity from VAPOR PANDA?"
    a: "CrowdStrike's published hunting leads include command lines containing 'artx' or 'artex', cloud roles with an 'artx' prefix, admin-command comments starting with 'art18-', and a C:\\ProgramData\\artx5v folder. Treat them as leads, since tool strings change."
---

One human, one controller, more than 200 organisations in 11 days. That is the scale CrowdStrike says a Chinese espionage group reached once it handed the legwork to AI agents.

In short: VAPOR PANDA is a China-nexus group that, according to CrowdStrike, used the open-source ARTEX agent framework from 17 October 2026 to target more than 200 organisations in at least 14 countries, with confirmed intrusions at nine. The agents did the scanning, exploiting and pivoting. A human operator picked the targets and stepped in when the agents hit a fork in the road.

CrowdStrike published its findings on 29 October 2026. This article checks that report against coverage by Help Net Security, Security Boulevard, SafeBreach and Cisco Talos.

## What is VAPOR PANDA?

VAPOR PANDA is CrowdStrike's name for a China-nexus espionage actor. SafeBreach notes it was first tracked as the activity cluster VexatiousTemper and overlaps with Trend Micro's Earth Estries.

CrowdStrike's OverWatch team spotted the ARTEX campaign. CrowdStrike Intelligence tied it to VAPOR PANDA because the same intrusions deployed the group's BLOODALCHEMY backdoor and used its command-and-control infrastructure.

If ARTEX is new to you, start with our explainer on [why the ARTEX framework became so popular with attackers](/experimental/artex-framework-why-so-popular/).

## The VAPOR PANDA campaign in numbers

| Metric | Reported figure | Source |
|---|---|---|
| Start date | 17 October 2026 | CrowdStrike |
| Duration | 11 days | CrowdStrike, Help Net Security |
| Organisations targeted | More than 200 | CrowdStrike |
| Countries | At least 14 | CrowdStrike |
| Confirmed post-exploitation | 9 organisations | CrowdStrike |
| Further password spraying | At least 12 organisations | CrowdStrike, Talos |
| US organisations in one engagement | 19 | CrowdStrike |
| Input tokens in one intrusion | About 1.4 billion | CrowdStrike |
| Controllers | 1 | CrowdStrike |

<figure>
  <img src="/assets/images/experimental/vapor-panda-artex-ai-agents-200-organisations-by-the-numbers.svg" alt="VAPOR PANDA campaign headline figures: 200+ targets, 14+ countries, 9 confirmed intrusions, 11 days" width="1200" height="675" loading="lazy">
  <figcaption>Over 200 organisations were targeted in 11 days, but only nine intrusions were confirmed (data: CrowdStrike).</figcaption>
</figure>

The targets were foreign ministries in Latin America, Europe, Asia and the Middle East, a Middle East interior ministry, a European presidency and prime minister's office, telecom providers in the US, Belgium and the Philippines, and US firms in pharma, semiconductors, defence, nuclear and finance.

SafeBreach points out that pharma, semiconductors, nuclear and defence are new sectors for this group. The agents let it go wider than before.

## How did the AI agents get in?

None of the reported break-ins needed a zero-day. Every chain described by CrowdStrike and repeated by Help Net Security and SafeBreach used known weakness classes and old mistakes.

- **A US pharma company:** an unsigned SAML assertion was accepted, an XXE flaw let the agents query cloud instance metadata, and a cloud role that could run commands on thousands of instances led to an enterprise admin account.
- **A second pharma intrusion:** web shells, then an unauthenticated orchestration service that gave root in a production container environment, then LAPS password reads, according to SafeBreach.
- **A Greek government entity:** a 2022 directory export held authentication keys that were likely never rotated. The agents forged an admin token, read mailboxes, pulled VPN configs from sent mail, and used a VPN client key from a May 2024 leak.

CrowdStrike also says the operator told the agents to find hosts without its own Falcon sensor. Unmonitored servers were the preferred path.

<figure>
  <img src="/assets/images/experimental/vapor-panda-artex-ai-agents-200-organisations-pharma-chain.svg" alt="Four-step intrusion chain at a US pharma company from unsigned SAML to enterprise admin" width="1200" height="675" loading="lazy">
  <figcaption>The pharma chain needed no zero-day, only an unsigned SAML assertion, an XXE flaw and an over-powerful cloud role (CrowdStrike).</figcaption>
</figure>

This pattern matches what we saw in [the Swiss AI agent attacks on critical infrastructure](/experimental/swiss-ai-agent-cyberattacks-critical-infrastructure/): the agents are fast and persistent, not clever.

## How much did the human do?

CrowdStrike describes the shift as moving from single intrusions to "multiple simultaneous engagements directed by a human operator". ARTEX calls each engagement a task. A main agent hands work to planner and worker agents that share a graph of findings, as Help Net Security summarises it.

The operator wrote instructions in Chinese and intervened at decision points. The agents did the rest, switching routes when one failed. That is how one person could keep dozens of intrusions moving in parallel.

Compare this with [exploit_agent, the AI that turns patches into exploits](/experimental/exploit-agent-ai-turns-patches-into-exploits/), where Google found no human in the loop at all. VAPOR PANDA is the more common model today: a human in charge, agents doing the labour.

## The catch: it was loud, and most targets held

The headline number is targets, not victims. SafeBreach states plainly that the 200+ figure counts organisations targeted, not compromised. Nine confirmed intrusions out of 200+ attempts is a low hit rate for an espionage team.

Sources also disagree on scale. SafeBreach notes that some coverage, citing CyberScoop, gives a figure of about 140 confirmed or moderate-confidence compromises. That conflicts with the nine in CrowdStrike's own text, and it could not be verified here.

Other caveats worth keeping in mind:

- **The data is one vendor's view.** The counts come from CrowdStrike telemetry and from a controller that leaked transcripts and target files. No victim has spoken publicly.
- **The techniques are old.** SafeBreach notes ARTEX introduced no new exploits here. SafeBreach also cites Check Point research finding that frameworks like ARTEX sometimes report success that did not happen.
- **Model details are partial.** DeepSeek is named. The second commercial model is not.
- **It is not Storm-0940.** CrowdStrike says this is separate from the ARTEX activity Microsoft reported as Storm-0940. Do not merge the two in your threat model.

## What should defenders do about VAPOR PANDA?

CrowdStrike's recommendations, as relayed by Help Net Security and SafeBreach, map directly to the chains above.

1. **Rotate keys after any exposure.** Signing keys, preauthentication keys and service credentials, including copies in backups and directory exports. The Greek intrusion ran on keys from 2022.
2. **Validate SAML signatures and require IMDSv2.** Those two settings would have broken the first pharma chain.
3. **Shrink cloud roles.** No single role should be able to run commands across thousands of instances.
4. **Put EDR on every server.** The operator deliberately hunted for hosts without a sensor. CrowdStrike notes detection only helps where it is deployed.
5. **Patch internet-facing appliances,** including long-lived Linux servers and firmware.
6. **Hunt for ARTEX markers.** Command lines containing "artx" or "artex", cloud roles prefixed "artx", admin-command comments starting "art18-", and a C:\ProgramData\artx5v folder. Treat hits as leads, not proof.
7. **Alert on fast password spraying.** Talos recommends MFA, rate limits and alerts on spraying, which covers the 12 extra organisations that were sprayed.

Talos has also published Snort and ClamAV coverage and indicators for ARTEX-associated infrastructure.

## The bottom line

VAPOR PANDA shows what AI agents change for a state espionage group: reach, not skill. One operator touched more than 200 organisations in 11 days using flaws that a decent hardening checklist already covers. Rotate old keys, validate SAML, and make sure every server has a sensor, because the agents will find the one that does not.

## Sources

- CrowdStrike, [VAPOR PANDA Uses AI-Driven ARTEX to Scale a Global Espionage Campaign](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/) (29 October 2026)
- Help Net Security, [AI agents scale and speed up Chinese-linked attacks](https://www.helpnetsecurity.com/2026/11/03/ai-powered-cyberattacks-artex-cyberstrikeai/) (3 November 2026)
- Security Boulevard, [Chinese Hackers Use DeepSeek AI to Target More Than 200 Organizations](https://securityboulevard.com/2026/10/chinese-hackers-use-deepeesk-ai/) (30 October 2026)
- SafeBreach, [ARTEX and VAPOR PANDA: How One Operator Used an Agentic AI Pentest Framework Against 200+ Organizations](https://www.safebreach.com/blog/artex-ai-pentest-framework-vapor-panda/) (11 November 2026)
- Cisco Talos, [ARTEX and beyond: AI-enabled penetration testing platforms](https://blog.talosintelligence.com/artex-and-beyond/) (13 November 2026)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
