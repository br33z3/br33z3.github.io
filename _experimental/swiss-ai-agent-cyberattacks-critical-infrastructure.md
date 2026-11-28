---
title: "Swiss AI Agent Cyberattacks: 4 of 5 Targets Breached"
short_title: "Swiss AI agent attacks"
description: "Swiss AI agent cyberattacks: the NCSC confirmed its first cases on 24 November 2026, and Reuters reports 4 of 5 targets breached. What happened and what to do."
date: 2026-11-28
order: 5
image: /assets/images/experimental/swiss-ai-agent-cyberattacks-critical-infrastructure.png
image_alt: "Swiss AI agent cyberattacks: first confirmed cases against critical infrastructure operators in Switzerland"
tags: [Switzerland, AI agent cyberattacks, critical infrastructure, ARTEX, CyberStrikeAI, offensive AI, NCSC]
tldr:
  - "On 24 November 2026 Switzerland's National Cyber Security Centre (NCSC) published its first confirmed cases of cyberattacks carried out with AI agents, against companies and critical infrastructure operators."
  - "Reuters, citing the agency, reports five attacks, four of them successful, with three critical infrastructure operators among the targets. The advisory itself says every attack it knew of succeeded."
  - "The way in was ordinary: default or easily guessed passwords and known vulnerabilities in internet-facing systems. The agency names ARTEX and CyberStrikeAI as examples of the tools."
  - "The Swiss advice is concrete: patch critical flaws on internet-facing systems within 24 hours, put MFA or passkeys on everything reachable from the internet, and cut exposure."
faq:
  - q: "What happened in the Swiss AI agent cyberattacks?"
    a: "Switzerland's National Cyber Security Centre confirmed in November 2026 that attackers used AI agents to break into companies and critical infrastructure operators. According to Reuters, five attacks were confirmed and four succeeded. The victims and the attackers have not been named."
  - q: "Which sectors were hit in Switzerland?"
    a: "The official advisory says operators in at least two critical infrastructure sectors were affected, without naming them. Reuters, citing Swiss broadcaster SRF, lists providers of electricity, water and telecommunications among the targets."
  - q: "Which AI tools were used in the Swiss attacks?"
    a: "The NCSC did not tie a specific tool to a specific incident. It names ARTEX and CyberStrikeAI as examples of AI agents available on the internet and says their number has almost doubled since October 2026."
  - q: "Who was behind the attacks on Swiss critical infrastructure?"
    a: "No one has been named. Reuters reports that the Swiss agency gave no details of who could be behind the attacks, and the advisory contains no attribution."
  - q: "How can organisations defend against AI agent attacks?"
    a: "Both the Swiss and UK national cyber centres point to the basics, done faster: know and reduce what is exposed to the internet, patch internet-facing systems quickly, enforce MFA or passkeys, apply least privilege and watch for unusual bursts of activity."
---

Switzerland now has its first confirmed cyberattacks carried out by AI agents, and the agency that confirmed them says every one it knew about worked. Attackers used autonomous tools to break into companies and operators of critical infrastructure, getting in through weak passwords and old, known vulnerabilities.

In short: the Swiss AI agent cyberattacks were not clever, they were fast. Reuters, citing the Swiss Federal Office for Cybersecurity, reports five attacks and four successful compromises, with three critical infrastructure operators among the targets.

## What happened in Switzerland?

On 24 November 2026 Switzerland's National Cyber Security Centre (NCSC), which Reuters refers to as the Federal Office for Cybersecurity (BACS), published an advisory titled "Cyberattacks involving AI agents: First confirmed cases in Switzerland". It says the agency had received its first reports "in recent days" of attacks on various organisations and on critical infrastructure operators in at least two sectors.

The advisory describes the tools as agentic offensive frameworks. In the agency's words, they search for vulnerabilities on their own, pick attack tools, judge the results and plan the next step. When one method is blocked, they switch to another known one.

<figure>
  <img src="/assets/images/experimental/swiss-ai-agent-cyberattacks-critical-infrastructure-agent-loop.svg" alt="Four-step loop showing how agentic attack frameworks find flaws, pick tools, judge results and plan." width="1200" height="675" loading="lazy">
  <figcaption>The agency says these frameworks loop on their own and switch to another known method when one is blocked.</figcaption>
</figure>

Two days later, Reuters added the numbers the advisory leaves out.

| Detail | Official advisory (24 Nov) | Reuters, citing BACS (26 Nov) |
|:--|:--|:--|
| Number of attacks | Not stated | 5 |
| Successful compromises | All attacks known to the NCSC | 4 of 5 |
| Critical infrastructure | At least two sectors, unnamed | 3 operators among the targets |
| Sectors | Not named | Electricity, water, telecoms (via SRF) |
| Attribution | None | None given |
| Tools named | ARTEX, CyberStrikeAI as examples | Not linked to specific attacks |

<figure>
  <img src="/assets/images/experimental/swiss-ai-agent-cyberattacks-critical-infrastructure-by-the-numbers.svg" alt="Three headline figures: five attacks, four successful, and three critical infrastructure operators targeted." width="1200" height="675" loading="lazy">
  <figcaption>Reuters, citing BACS, reports four of five attacks succeeded, with three critical infrastructure operators among the targets.</figcaption>
</figure>

## Do the sources agree?

Not completely, and it is worth saying so. The advisory states that in all attacks known to the NCSC the AI agents led to a successful compromise. Reuters says four of five succeeded. The likeliest explanation is that the count changed between the two statements, but neither source says that, so treat "four of five" as the most recent public figure rather than a settled one.

The victims, the damage and the attackers are all unknown in public. The agency says it shares technical detection indicators with critical infrastructure operators, but they are not in the public advisory.

## How did the AI agents get in?

The entry points were boring. The NCSC lists standard or easily guessed passwords and known vulnerabilities in software or in internet-connected systems. Nothing in the advisory suggests a zero-day.

That matches what other agencies are seeing. On the same day, the UK's NCSC published a blog post reporting a marked rise in AI-assisted attacks since September 2026. Its authors write that none of the weaknesses being exploited are new: leaked credentials in code repositories, default or missing authentication, misconfigured infrastructure and weak APIs. What changed is speed and persistence at low cost.

This is the same pattern seen with [ARTEX in the wild](/experimental/artex-framework-why-so-popular/): no new attack techniques, just an agent that never gets bored of retrying them. The [Cairn intrusion](/experimental/cairn-ai-agents-found-a-zero-day/), where AI agents found a zero-day of their own, is the warning that this will not stay true forever.

## What are ARTEX and CyberStrikeAI?

ARTEX is a multi-agent penetration testing tool that, as the UK NCSC puts it, was originally built for authorised security testing. Both national cyber centres name it, and the UK post calls it synonymous with this wave of activity.

CyberStrikeAI is less covered in English. GitHub shows several Apache-2.0 forks of a project credited to the account Ed1s0nZ, with descriptions in Chinese calling it an AI-assisted platform for authorised penetration testing. When we queried the GitHub API on 28 November 2026, that original repository returned "not found", while forks remained online. We could not confirm why it is gone.

The Swiss agency's most striking claim is about supply: it says the number of such AI agents available on the internet has almost doubled since October 2026.

<figure>
  <img src="/assets/images/experimental/swiss-ai-agent-cyberattacks-critical-infrastructure-timeline.svg" alt="Four-point timeline of the rise in agentic attacks from September to the 26 November Reuters report." width="1200" height="675" loading="lazy">
  <figcaption>The UK and Swiss agencies both describe a sharp rise in agentic attacks over recent months (UK NCSC, Swiss NCSC, Reuters).</figcaption>
</figure>

## The catch: this is not AI magic

It is tempting to read this as AI becoming unstoppable. The evidence says otherwise.

- **Every reported entry point is a known weakness.** Patched systems with MFA and no default passwords would have closed the doors the advisory describes.
- **These tools are noisy.** The UK NCSC notes that current frameworks trade stealth for speed, producing bursts of requests and error spikes that monitoring can catch. It warns this may change.
- **Five cases is a small sample.** It shows the tools work against weak targets, not that they beat mature defences.

The real problem is time. The Swiss advisory says the speed of these attacks leaves defenders significantly less time to detect one.

## What should defenders do?

The Swiss advisory lists six measures. The UK guidance overlaps on most and adds detail on detection.

| Measure | Swiss NCSC | UK NCSC |
|:--|:--|:--|
| Reduce exposure | Minimise internet-facing systems; geo-blocking or IP allow lists | Map everything exposed; move services behind identity-aware proxies |
| Patching | Critical updates on internet-facing systems within 24 hours | Patch known flaws and fix misconfigurations quickly |
| Authentication | MFA or passkeys on all internet-reachable internal resources | Strong authentication; expect brute-forcing of weak passwords |
| Privileges | Least privilege | Watch for over-privileged credentials and flat networks |
| Detection | Spot deviations in identities, apps and data volumes | Look for request bursts, odd endpoints, error spikes; keep logs |
| Testing | Regular penetration tests | External attack surface reviews, adversary simulation |
| Deception | Not mentioned | Honeytokens, decoys and tarpits |

One point of tension: the Swiss list suggests IP allow lists and geo-blocking, while the UK post says blocking IP addresses is often ineffective because agents rotate proxies and VPNs. Both can be true. An allow list that only admits known ranges works; a block list chasing attacker IPs does not.

For deception, see our piece on [AI agent honeypots](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/), which covers why agents take bait so readily. Public detection content is also appearing: the MIT-licensed [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections) repository, created on 20 November 2026 with 803 stars on 28 November, describes rules for ARTEX, CyberStrikeAI and other frameworks. We have not reviewed its rules; test them before relying on them.

## The bottom line

Switzerland is the first country to publicly confirm that AI agents broke into its critical infrastructure operators, and they did it through default passwords and unpatched systems. The tools are new; the doors they walked through are not. Patch internet-facing systems within a day, put MFA on everything reachable, and assume the next scan of your perimeter is an agent that will not give up.

## Sources

- National Cyber Security Centre (Switzerland), [Cyberattacks involving AI agents: First confirmed cases in Switzerland](https://www.bacs.admin.ch/en/26-ki-agenten-1-en), 24 November 2026
- Reuters via Global Banking and Finance Review, [AI agents used in five cyber attacks in Switzerland, government says](https://www.globalbankingandfinance.com/ai-agents-used-five-cyber-attacks-switzerland-government/), 26 November 2026
- EM360Tech, [AI Agent Attacks Critical Infrastructure, Hits Swiss Firms](https://em360tech.com/tech-articles/ai-agent-attacks-critical-infrastructure-hits-swiss-companies), 26 November 2026
- UK National Cyber Security Centre, [Familiar weaknesses, exploited faster: defending against agentic cyber attacks](https://www.ncsc.gov.uk/blogs/familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks), 24 November 2026
- GitHub API data for CyberStrikeAI forks and [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections), read on 28 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
