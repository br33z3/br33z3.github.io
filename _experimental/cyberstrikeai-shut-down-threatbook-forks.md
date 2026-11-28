---
title: "CyberStrikeAI Shut Down: 7,000 Stars Gone, Forks Remain"
short_title: "CyberStrikeAI shut down"
description: "CyberStrikeAI shut down: ThreatBook pulled the 7,000-star AI pentest framework on 26 November 2026 after attacker misuse. Why, what is left, and what to do."
date: 2026-11-28
order: 6
image: /assets/images/experimental/cyberstrikeai-shut-down-threatbook-forks.png
image_alt: "CyberStrikeAI shut down by ThreatBook in November 2026 while forks of the AI pentest framework stay online"
tags: [CyberStrikeAI, ThreatBook, offensive AI, AI pentesting, agentic offensive frameworks, open source, threat intelligence]
tldr:
  - "On 26 November 2026 ThreatBook discontinued the open-source version of CyberStrikeAI and removed it and related projects from GitHub, citing growing use by attackers."
  - "CyberStrikeAI appeared on GitHub in late 2025 and passed 7,000 stars. ThreatBook bought it in September 2026 and now sells a closed CyberStrikeAI Pro to verified companies only."
  - "Shadowserver counted more than 4,200 servers running agentic offensive frameworks on 23 November; 6% were CyberStrikeAI and 87% were ARTEX."
  - "The code has not vanished. Apache-2.0 copies stayed on GitHub, and two new backups were created on the day of the shutdown. Defenders should keep hunting for it."
faq:
  - q: "Why was CyberStrikeAI shut down?"
    a: "ThreatBook, which acquired the project in September 2026, said attackers worldwide were using AI pentest tools including CyberStrikeAI in malicious campaigns. It discontinued the open-source version on 26 November 2026 and kept a closed enterprise edition."
  - q: "Who owns CyberStrikeAI?"
    a: "ThreatBook, a security company based in Singapore and Hong Kong, says it acquired CyberStrikeAI in September 2026. It also says it owns ARTEX, which it discontinued as open source on 8 October 2026."
  - q: "Is CyberStrikeAI still available?"
    a: "The official open-source repository is gone; the GitHub API returned 'not found' for it on 28 November 2026. Apache-2.0 copies and forks are still on GitHub, and a closed CyberStrikeAI Pro is sold through ThreatBook's RedAgents service."
  - q: "Was CyberStrikeAI used in real attacks?"
    a: "India's CERT-In warned that a group tracked as Crafty Falcon used several AI tools, including CyberStrikeAI, against financial and cryptocurrency organisations. Google's threat intelligence team, as reported by Security Affairs, said it saw CyberStrikeAI still being tested rather than in confirmed attacks."
  - q: "Are CyberStrikeAI forks safe to use?"
    a: "ThreatBook warns users to question the safety and reliability of forks that appear elsewhere. Treat any copy from an unknown account as untrusted code and review it before running it anywhere near production."
---

CyberStrikeAI had more than 7,000 GitHub stars, and on 26 November 2026 its owner deleted it. ThreatBook, the company that bought the AI penetration testing framework two months earlier, says attackers were using it to run campaigns at a speed and scale that had not been possible before.

In short: CyberStrikeAI was shut down because its owner says it was being abused, but the shutdown removed the official repository, not the code. Copies were still on GitHub two days later.

This matters beyond one tool. It is the second agentic offensive framework ThreatBook has pulled in seven weeks, after [ARTEX](/experimental/artex-framework-why-so-popular/), and both now live on as forks and as paid closed versions.

## What is CyberStrikeAI?

CyberStrikeAI is an AI-driven penetration testing platform, the kind of tool researchers now call an agentic offensive framework (AOF). An LLM plans the work and calls security tools to carry it out.

Security Affairs, summarising Google's threat intelligence report of 16 November, describes it as connecting commercial and open-weight models to more than 100 security tools. Copies on GitHub describe it in Chinese as a Golang platform with built-in tools driven through MCP. Forks credit the original repository to the account Ed1s0nZ, which we noted had disappeared in our coverage of the [Swiss AI agent cyberattacks](/experimental/swiss-ai-agent-cyberattacks-critical-infrastructure/). We now know why.

## A short timeline

| Date | Event | Source |
|---|---|---|
| Late 2025 | CyberStrikeAI published on GitHub | ThreatBook, Infosecurity Magazine |
| 30 Sep 2026 | ThreatBook announces it acquired CyberStrikeAI | ThreatBook |
| 8 Oct 2026 | ThreatBook discontinues ARTEX as open source | ThreatBook |
| 16 Oct 2026 | ThreatBook launches RedAgents, its closed agent service | ThreatBook |
| Oct 2026 | CERT-In warns that Crafty Falcon uses CyberStrikeAI and other AI tools | Infosecurity Magazine |
| 16 Nov 2026 | Google names CyberStrikeAI among abused frameworks | Security Affairs |
| 23 Nov 2026 | Shadowserver counts 4,200+ AOF servers, 6% CyberStrikeAI | Infosecurity Magazine |
| 26 Nov 2026 | Open-source CyberStrikeAI discontinued and removed | ThreatBook |
| 28 Nov 2026 | Original repo returns 'not found'; copies remain | GitHub API |

<figure>
  <img src="/assets/images/experimental/cyberstrikeai-shut-down-threatbook-forks-timeline.svg" alt="Timeline from ThreatBook acquisition on 30 September to the shutdown and surviving copies." width="1200" height="675" loading="lazy">
  <figcaption>The official repository vanished within two months of the acquisition, but copies were still live two days later.</figcaption>
</figure>

## Why was CyberStrikeAI shut down?

ThreatBook's stated reason is abuse. Its announcement says attackers are increasingly using AI pentest tools, CyberStrikeAI included, to run malicious attacks, and that several well-known open-source frameworks have been exploited in one way or another.

The company frames it as an owner's duty: as the owner of both CyberStrikeAI and ARTEX, it says it is obliged to prevent abuse of its attack technology. It also says CyberStrikeAI was a favourite among enterprises, with public scanning data pointing to several thousand instances worldwide.

There is outside evidence of misuse. According to Infosecurity Magazine, India's CERT-In warned financial and cryptocurrency firms about a group tracked as Crafty Falcon that used several AI tools, including CyberStrikeAI. Google's threat intelligence group also lists it alongside ARTEX, Cairn and PentAGI as frameworks attackers are adopting.

## How big was CyberStrikeAI compared with ARTEX?

Much smaller. The Shadowserver Foundation's 25 November report, as reported by Infosecurity Magazine, counted more than 4,200 servers running identified AOFs on 23 November, up from under 3,700 a day earlier.

| Framework | Share of servers (23 Nov) | Rough count |
|---|---|---|
| ARTEX | 87% | about 3,650 |
| CyberStrikeAI | 6% | about 250 |
| Others | 7% | about 300 |

The rough counts are our arithmetic from the published percentages. Shadowserver itself cautions that a server running one of these tools is not necessarily malicious, because authorised testers use them too.

<figure>
  <img src="/assets/images/experimental/cyberstrikeai-shut-down-threatbook-forks-server-share.svg" alt="Bar chart of ARTEX, other frameworks and CyberStrikeAI shares of agentic offensive framework servers." width="1200" height="675" loading="lazy">
  <figcaption>CyberStrikeAI was a small slice of exposed servers compared with ARTEX (Shadowserver, 23 November).</figcaption>
</figure>

Google's view, as Security Affairs reports it, is that CyberStrikeAI and HexStrike AI were still being tested by threat actors, while Cairn and PentAGI had been seen in real attacks. For what an observed Cairn intrusion looks like, see [Cairn: the AI agents that found a zero-day](/experimental/cairn-ai-agents-found-a-zero-day/).

## The catch: deleting a repo does not delete the code

CyberStrikeAI was released under the Apache-2.0 licence, so anyone who already had a copy may keep and republish it. GitHub shows that many did. When we queried the GitHub API on 28 November 2026:

| Repository | Created | Stars | Forks | Note |
|---|---|---|---|---|
| langbyyi/CyberStrikeAI-SRC | 4 Jun 2026 | 138 | 19 | Apache-2.0 source copy |
| Sycun/CyberStrikeAI | 3 Nov 2026 | 47 | 77 | Describes itself as a maintained mainline |
| smile178998/CyberStrikeAI | 26 Nov 2026 | 13 | 31 | Backup of v1.8.1, made on shutdown day |
| smile178998/CyberStrikeAI-community | 26 Nov 2026 | 5 | 1 | 'Community continuation' |
| chigejuzi520/CyberStrikeAI | 8 Nov 2025 | 3 | 2,377 | Early copy with a large fork network |

The same thing happened to ARTEX: the BaaRai/ARTEX continuation, created on 8 October, had 23,940 stars on 28 November. Attackers who wanted CyberStrikeAI already have it.

Two more points deserve scepticism. First, ThreatBook sells the replacement. The closed CyberStrikeAI Pro and ARTEX Pro are available only through its RedAgents service, so the shutdown also moves users toward a paid product. Second, the misuse claims come mostly from ThreatBook and CERT-In. Shadowserver's data shows where the tools run, not who runs them.

## What should defenders do?

The shutdown changes little on your side of the wire. The tools still exist, and the weaknesses they exploit are the usual ones.

- **Keep detections in place.** Do not retire hunts for CyberStrikeAI or ARTEX because the official repos are gone. Fork traffic looks the same.
- **Watch your perimeter for agent-speed activity.** These frameworks chain scanning, credential attempts and exploitation without a human pausing between steps, so look for dense bursts from one source.
- **Fix the basics fast.** In the [Swiss cases](/experimental/swiss-ai-agent-cyberattacks-critical-infrastructure/) the way in was weak passwords and known, unpatched flaws. Patch internet-facing systems and enforce MFA there first.
- **Treat forks as untrusted software.** If your own red team uses CyberStrikeAI, ThreatBook's warning applies to you: a backup from an unknown account can carry changes you did not write. Review the code, pin a version you have checked, and run it isolated.
- **Use deception.** Agents take bait readily; our piece on [AI agent honeypots](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/) covers how to start.

Public detection content exists, such as the MIT-licensed ThreatDefence/agentic-attack-detections repository (803 stars on 28 November), which lists CyberStrikeAI among the frameworks it covers. Test any rule before you rely on it.

## The bottom line

CyberStrikeAI was shut down because its owner says attackers were using it, but the Apache-2.0 code is still a GitHub search away. Pulling an open-source attack tool closes the front door and leaves the copies running. Defend against the framework class, not the repository name.

## Sources

- ThreatBook, [ThreatBook Discontinues CyberStrikeAI (Open Source Version)](https://threatbook.io/press-releases/threatbook-discontinues-cyberstrikeai-open-source-version), 26 November 2026
- Infosecurity Magazine, [CyberStrikeAI Creator Shuts Down Open-Source AI Offensive Framework](https://www.infosecurity-magazine.com/news/cyberstrikeai-shut-down-threatbook/), 27 November 2026
- Security Affairs, [Google GTIG warns AI agents automate exploits, steal credentials and scale cybercrime](https://securityaffairs.com/203260/hacking/google-gtig-warns-ai-agents-automate-exploits-steal-credentials-and-scale-cybercrime.html), 16 November 2026
- ZeroHour, [ThreatBook shuts down open-source CyberStrikeAI after attacker misuse](https://zerohour.day/item/cae8c467ed0ccfced1ab0aad5185568d498e269f), 27 November 2026
- GitHub API data for CyberStrikeAI copies and [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections), read on 28 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
