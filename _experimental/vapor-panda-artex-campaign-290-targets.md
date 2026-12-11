---
title: "VAPOR PANDA ARTEX Campaign: 290 Targets for $2,800"
short_title: "VAPOR PANDA Update"
description: "VAPOR PANDA's ARTEX campaign reached about 290 organisations in nearly 60 countries, CrowdStrike says, on roughly $1,400 to $2,800 of AI model usage."
date: 2026-12-11
order: 384
image: /assets/images/experimental/vapor-panda-artex-campaign-290-targets.png
image_alt: "VAPOR PANDA ARTEX campaign update card showing about 290 targeted organisations"
tags: [VAPOR PANDA, ARTEX, CrowdStrike, offensive AI, China-nexus, threat intelligence, identity security]
tldr:
  - "On 10 December 2026 CrowdStrike said the China-nexus group VAPOR PANDA has now aimed the ARTEX agent framework at about 290 organisations in nearly 60 countries and territories, up from 200+ in its October report."
  - "A single operator likely ran it with about 200 short Chinese-language prompts. The agents made at least 357,953 LLM calls across 9,068 sessions."
  - "CrowdStrike estimates nine days of transcripts from one ARTEX host would cost about $1,400 to $2,800 at public DeepSeek prices."
  - "Three implants are newly reported (Pressgang, Graphode and a staged Cobalt Strike), and CrowdStrike says identity containment was the most effective defence."
faq:
  - q: "What is the VAPOR PANDA ARTEX campaign?"
    a: "It is a China-nexus espionage campaign tracked by CrowdStrike in which the group it calls VAPOR PANDA uses ARTEX, an open-source multi-agent AI framework built for penetration testing, to scan, exploit and move through target networks with little human input."
  - q: "How many organisations did VAPOR PANDA target with ARTEX?"
    a: "CrowdStrike's 10 December 2026 update says approximately 290 organisations in nearly 60 countries and territories. Its first report on 29 October 2026 said more than 200 organisations in at least 14 countries."
  - q: "How much did the VAPOR PANDA AI campaign cost?"
    a: "CrowdStrike estimates about $1,400 to $2,800 in model usage, based on public DeepSeek prices applied to nine days of transcripts from one ARTEX host. It is an estimate for one host, not the cost of the whole campaign."
  - q: "Which AI models did VAPOR PANDA use?"
    a: "According to CrowdStrike, worker agents used DeepSeek models, while planner agents used DeepSeek plus a second, subscription-based LLM that CrowdStrike does not name."
  - q: "What malware did VAPOR PANDA deploy in the ARTEX campaign?"
    a: "CrowdStrike lists the group's BLOODALCHEMY backdoor with a second loader, a Zig-compiled Linux implant called Pressgang, a OneDrive and Graph API backdoor called Graphode, and a staged Cobalt Strike loader that it did not see deployed."
  - q: "Did VAPOR PANDA use zero-days?"
    a: "CrowdStrike's update describes exploitation of internet-facing applications, stolen credentials, phishing, SAML responses taken from debug logs, a forged golden ticket and blind XXE in an Oracle WebLogic upload function. It does not describe a zero-day."
  - q: "How do you defend against ARTEX attacks like VAPOR PANDA's?"
    a: "CrowdStrike recommends identity-layer containment, EDR on every host including Linux servers and domain controllers, alerting on authentication-failure bursts and new web shells, blocking the Entra ID device code flow where unused, disabling SAML debug logging and resetting krbtgt twice after a suspected domain compromise."
  - q: "Is the 41 countries figure for VAPOR PANDA correct?"
    a: "Decrypt reported government agencies in at least 41 countries and attributed it to CrowdStrike, but that number does not appear in CrowdStrike's 10 December blog post, so treat it as unconfirmed."
---

One operator, about 200 short prompts, and roughly 290 organisations in nearly 60 countries. CrowdStrike's new numbers on VAPOR PANDA put the compute bill for part of it at somewhere between $1,400 and $2,800.

In short: the VAPOR PANDA ARTEX campaign is a China-nexus espionage operation in which, according to CrowdStrike, the group it calls VAPOR PANDA uses ARTEX, an open-source multi-agent AI framework built for penetration testing, to do most of the hacking. CrowdStrike first reported it on 29 October 2026. Its update, first published on 10 December 2026 on the CrowdStrike blog and covered the same day by NBC News and Decrypt, shows the campaign has grown by about 90 organisations and adds new malware, new identity attacks and the first cost estimate.

This article covers only what is new in that update. For the October findings, read our earlier piece on [how VAPOR PANDA hit 200+ targets in 11 days](/experimental/vapor-panda-artex-ai-agents-200-organisations/).

* TOC
{:toc}

## What is new in CrowdStrike's 10 December VAPOR PANDA report?

The update reads like a stress test of the earlier one. The target count is up, the country count is up roughly fourfold, and for the first time CrowdStrike quantifies the AI side of the operation: prompts, model calls, sessions, tokens and an estimated price.

<figure>
  <img src="/assets/images/experimental/vapor-panda-artex-campaign-290-targets-by-the-numbers.svg" alt="Headline figures from CrowdStrike's VAPOR PANDA ARTEX campaign update: 290 targets, 60 countries, 358K LLM calls" width="1200" height="675" loading="lazy">
  <figcaption>The December update adds scale and the first hard numbers on AI usage (data: CrowdStrike).</figcaption>
</figure>

| Metric | Figure in the 10 December update |
|---|---|
| Organisations targeted | Approximately 290 |
| Countries and territories | Nearly 60 |
| Operator prompts | About 200, short, in Chinese |
| LLM calls | At least 357,953 |
| Agent sessions | 9,068 |
| Input tokens (one ARTEX host) | About 29 billion |
| Estimated model cost (9 days, one host) | About $1,400 to $2,800 |
| Time to first high or critical finding | 11 minutes to 2.5 hours (fastest tasks) |
| Time to code execution per victim | About 6 to 16 hours |
| Python scripts written by agents | About 5,900 (subset of transcripts) |
| Bespoke web shells | More than 100 |

CrowdStrike calls this one of the largest agentic offensive framework attacks to date. NBC News, which carried the story under Kevin Collier's byline, described it as one of the broadest-reaching campaigns in history, citing CrowdStrike.

## What is ARTEX, and who is VAPOR PANDA?

### ARTEX in one paragraph

ARTEX is described by CrowdStrike as an open-source, multi-agent AI framework originally developed for autonomous penetration testing. A multi-agent framework splits the work: planner agents decide what to try next, and worker agents run scans, write scripts and execute commands. Our explainer covers [why the ARTEX framework became so popular](/experimental/artex-framework-why-so-popular/).

### VAPOR PANDA in one paragraph

VAPOR PANDA is CrowdStrike's name for a China-nexus espionage adversary that uses the BLOODALCHEMY backdoor. CrowdStrike has not tied this campaign to a named government unit in the update, and this article does not either.

### How widespread is ARTEX abuse?

In a companion post dated 9 December 2026, CrowdStrike says AI-assisted intrusions grew 91-fold from July to November 2026, and that ARTEX has been used by espionage and financially motivated actors since August 2026. The new VAPOR PANDA report adds that other China-nexus adversaries will highly likely adopt agentic frameworks within 12 months.

## How did one operator run a 290-target campaign?

CrowdStrike's answer is delegation. The operator likely sent about 200 short prompts. The agents turned those into 9,068 sessions and at least 357,953 model calls.

<figure>
  <img src="/assets/images/experimental/vapor-panda-artex-campaign-290-targets-agent-chain.svg" alt="Six-stage chain from one operator prompt through planner and worker agents to domain admin" width="1200" height="675" loading="lazy">
  <figcaption>The operator set goals; planner and worker agents did the volume work (data: CrowdStrike).</figcaption>
</figure>

### The operator's standing goal

CrowdStrike quotes the operator's objective as a three-step ladder: get a web shell, get domain host access, get domain admin. A web shell is a small script planted on a web server that lets an attacker run commands through ordinary web requests. One instruction became a standing rule for the agents: whenever a web shell could be written, write it, with no restrictions.

### Planners and workers

The split matters for defenders who think about blocking AI services. Worker agents used DeepSeek models. Planner agents used DeepSeek plus a second, subscription-based LLM that CrowdStrike does not name.

### Speed

On the fastest tasks, agents produced their first high or critical finding 11 minutes to 2.5 hours after the task was created. They reached code execution on individual victims within about 6 to 16 hours.

### Noise

Speed came with volume. CrowdStrike says one 11-minute password spray locked 129 of 135 accounts at one organisation, and one task made more than 3 million password attempts. Decrypt reports that CrowdStrike's Adam Meyers called the approach noisy and a campaign of opportunity.

## How much did the VAPOR PANDA AI campaign cost?

CrowdStrike's estimate is about $1,400 to $2,800 in model usage. Read the fine print before quoting it.

- It covers nine days of transcripts from one ARTEX host, not the whole campaign.
- It applies public DeepSeek prices to about 29 billion input tokens found in those transcripts.
- It does not include infrastructure, the second subscription LLM, or the operator's time.

Some coverage rounded this into a headline that the whole campaign cost under $3,000. CrowdStrike's own text does not say that. Decrypt also tied the cost range to the 11-minute spray and the 3-million-attempt task, a link the CrowdStrike post does not make.

<figure>
  <img src="/assets/images/experimental/vapor-panda-artex-campaign-290-targets-tokens-comparison.svg" alt="Bar chart comparing 1.4 billion input tokens in one intrusion with 29 billion on one host" width="1200" height="675" loading="lazy">
  <figcaption>October's report measured one intrusion; December's measures one host over nine days, so the figures are not like for like (data: CrowdStrike).</figcaption>
</figure>

The useful takeaway is the order of magnitude. Thousands of agent sessions against hundreds of organisations cost about as much as a mid-range laptop. Our article on [ARTEX agents stealing LLM API keys](/experimental/artex-ai-agents-steal-llm-api-keys/) shows another way operators push that bill towards zero.

## Who did VAPOR PANDA target?

CrowdStrike lists the following, without naming victims:

- Government ministries and executive offices (defence, interior, justice, finance, intelligence) in eight tasks that each focused on one country's government.
- Foreign ministries in Europe, Asia, South America and the Middle East.
- Pharmaceutical, defence and semiconductor entities in the US.
- Semiconductor and shipping entities in Taiwan.
- Critical minerals and rare-earth mining entities in Australia, Belgium, Canada, Germany, India, Japan, Norway, the US and the UK.
- About 100 US think tanks, federally funded research and development centres (FFRDCs) and other policy organisations, plus US government agencies.

Decrypt reported government agencies in at least 41 countries. That figure is not in CrowdStrike's blog post, so this article treats it as unconfirmed.

### How to check your exposure

If you are in one of those sectors, ask three questions. Do you have internet-facing applications that have not been tested this quarter? Do any servers, especially Linux hosts and domain controllers, run without EDR? Is SAML debug logging enabled on your identity provider?

## How did the agents get in and move around?

CrowdStrike says access came mainly from exploiting internet-facing applications, then stolen credentials and tunnels, with phishing on the side. The update adds identity tradecraft that was not in October's report.

### Identity attacks

- **SAML responses from debug logs.** SAML is the protocol many single sign-on systems use to pass signed login assertions. The agents harvested signed SAML responses from verbose debug logs on two identity provider servers.
- **Golden ticket.** After obtaining the krbtgt hash, the domain key that signs Kerberos tickets, the adversary forged a golden ticket, a self-made ticket that Active Directory trusts.
- **Seamless SSO.** A forged Kerberos ticket was prepared to reach Microsoft Entra ID through Seamless SSO. CrowdStrike says it is unknown whether it was used.
- **Device code phishing.** In late November 2026 a Microsoft 365 device code flow page targeted a North America-based government entity. Device code phishing tricks a user into approving a sign-in code on a real Microsoft page. We covered the wider trend in [device code phishing and rogue Entra devices](/experimental/device-code-phishing-rogue-entra-devices-305-tenants/).

### Application attacks

At a telecom pre-production environment, the agents used blind XML external entity (XXE) exploitation through an Oracle WebLogic upload function. XXE abuses an XML parser that resolves external references, which can leak files or reach internal services.

### Avoiding the sensor

CrowdStrike says the agents concentrated on hosts without its Falcon sensor and made no attempt to tamper with or uninstall it. Unmonitored servers were the path of least resistance.

## Which malware is new in the update?

| Malware | What CrowdStrike says | Status |
|---|---|---|
| BLOODALCHEMY | Malicious DLL run by a renamed, signed executable; second loader acrobat_compat.dll staged with a renamed Nitro Pro executable | Reported in October, new loader now |
| Pressgang | Zig-compiled Linux implant posing as "systemd --user", mimics WordPress URIs in C2 traffic | Newly reported |
| Graphode | Windows backdoor using OneDrive and the Graph API for C2, run by an executable named edge.exe | Newly reported |
| Cobalt Strike | Loader libcef.dll staged with a legitimate JetBrains executable renamed jcef_helper.exe | Newly reported, deployment not observed |

The pattern across all four is the same: a trusted-looking name on disk and C2 traffic that blends into normal services. Detection has to look at behaviour and parent processes, not file names.

## October report vs December update

<figure>
  <img src="/assets/images/experimental/vapor-panda-artex-campaign-290-targets-timeline.svg" alt="Timeline of ARTEX abuse and VAPOR PANDA reporting from August to December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Six weeks separate CrowdStrike's two VAPOR PANDA reports (data: CrowdStrike).</figcaption>
</figure>

| | 29 October 2026 report | 10 December 2026 update |
|---|---|---|
| Organisations | More than 200 | About 290 |
| Countries | At least 14 | Nearly 60 countries and territories |
| Window | 11 days from 17 October | Campaign-wide, ongoing |
| Confirmed intrusions | 9 | No count given |
| Malware | BLOODALCHEMY, web shells, tunnels | Adds Pressgang, Graphode, staged Cobalt Strike |
| Token data | About 1.4 billion input tokens, one intrusion | About 29 billion, one host, nine days |
| Cost estimate | None | About $1,400 to $2,800 |
| Indicators in post | ATT&CK IDs and IOCs | Deferred to a white paper |

Note what is missing: the December post does not give a number of confirmed breaches. "290 targets" is not "290 victims".

## How do you detect VAPOR PANDA and ARTEX activity?

CrowdStrike's December post defers indicators to its white paper, "ARTEX and the Rise of Agentic Cyberattacks". Its October post published ATT&CK techniques and hunting leads that still apply. Microsoft's guidance is summarised in our [ARTEX detection guide](/experimental/artex-detection-microsoft-hunting-guide/), and the FBI's indicators in our [FBI ARTEX warning breakdown](/experimental/fbi-ai-warning-i-120526-psa-artex-indicators/).

### Log sources and behaviours to watch

- **Identity provider logs:** bursts of failed sign-ins and lockouts across many accounts in minutes, device code flow sign-ins from users who never use it, and SAML assertions replayed from unusual IPs.
- **Domain controller logs:** Kerberos tickets with abnormal lifetimes or for accounts that did not request them, a classic golden ticket sign.
- **Web server file monitoring:** new script files in web roots; CrowdStrike saw more than 100 bespoke shells, so hashes alone will miss them.
- **Cloud management tools:** fleet-wide discovery commands run through cloud management utilities.
- **Outbound traffic:** Graph API and OneDrive traffic from servers that have no reason to use them, and WordPress-style URIs from Linux hosts that are not WordPress servers.

### ATT&CK techniques from CrowdStrike's October post

T1190 (exploit public-facing application), T1078 (valid accounts), T1505.003 (web shell), T1110.003 (password spraying), T1606.002 (forge SAML tokens), T1574.001 (DLL search order hijacking), T1036.005 (masquerading), T1572 (protocol tunnelling) and T1588.007 (obtain AI capabilities) are among those listed. Use CrowdStrike's report for the full list and indicators.

## What should defenders do now?

CrowdStrike's December post gives four takeaways. Combined with the ten steps in its companion post, this is the order we would work in:

1. **Contain identity first.** CrowdStrike says revoking compromised credentials, resetting SAML tokens and enforcing MFA proved the most effective defence.
2. **Block the Entra ID device code flow** with Conditional Access wherever it is not needed.
3. **Turn off SAML debug logging** on identity providers, and check old logs for signed responses that should be purged.
4. **Reset krbtgt twice** after any suspected domain compromise, so forged tickets stop working.
5. **Put EDR everywhere,** including Linux servers and domain controllers. The agents chose unmonitored hosts.
6. **Alert on bursts,** not single events: lockout waves, mass discovery and new web shells.
7. **Harden internet-facing applications** and rotate exposed secrets, the first two steps in CrowdStrike's ten-step list.
8. **Restrict egress** so implants that use cloud APIs for C2 stand out.
9. **Do not rely on blocking ARTEX or IP addresses.** CrowdStrike says the agents rerouted quickly.

## What is still unknown?

- **Breach count.** The update gives targets, not confirmed compromises.
- **The second LLM.** CrowdStrike does not name the subscription model the planners used.
- **Whole-campaign cost.** The $1,400 to $2,800 range covers one host for nine days.
- **The 41 countries figure** reported by Decrypt is not in CrowdStrike's post.
- **Indicators.** New IOCs are in the white paper, not the blog, so independent researchers have not yet had a chance to verify them publicly.

## The bottom line

CrowdStrike's update turns VAPOR PANDA from a novelty into a scale problem: about 290 organisations in nearly 60 countries, steered by a single operator with about 200 prompts. The attacks were noisy and used known techniques, which means identity hygiene, full EDR coverage and burst alerting still work. What changed is the price of trying, not the playbook.

## Sources

- [CrowdStrike: New Details Emerge on VAPOR PANDA's Ongoing Global ARTEX Campaign (10 December 2026)](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)
- [CrowdStrike: The Rise of ARTEX: How Security Leaders Must Respond (9 December 2026)](https://www.crowdstrike.com/en-us/blog/rise-of-artex-how-security-leaders-must-respond/)
- [CrowdStrike: VAPOR PANDA Uses AI-Driven ARTEX to Scale a Global Espionage Campaign (29 October 2026)](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)
- [NBC News: Chinese hackers use AI to target 290 organizations (10 December 2026)](https://www.nbcnews.com/tech/security/chinese-hackers-use-ai-artex-290-organizations-sweeping-global-campai-rcna613896)
- [Decrypt: A Free AI Tool Let Chinese Hackers Attack 290 Targets Worldwide (10 December 2026)](https://decrypt.co/384992/free-ai-tool-china-hackers-artex-crowdstrike)
- [ATLABYTE: CrowdStrike: Chinese hackers used AI tool Artex to hit 290 organizations (10 December 2026)](https://atlabyte.com/en/news/crowdstrike-chinese-hackers-used-ai-tool-artex-to-hit-290-organizations-in-nearly-60-countries)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
