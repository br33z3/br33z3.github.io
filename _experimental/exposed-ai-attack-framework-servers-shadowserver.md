---
title: "AI Attack Frameworks: 4,200 Exposed Servers Found"
short_title: "Exposed AI attack servers"
description: "Shadowserver found about 4,200 exposed AI attack framework servers on 23 November 2026, around 70% ARTEX. What its honeypots saw, and how to check yours."
date: 2026-11-28
order: 18
image: /assets/images/experimental/exposed-ai-attack-framework-servers-shadowserver.png
image_alt: "Shadowserver scan data showing about 4,200 internet-exposed AI attack framework servers in November 2026"
tags: [AI attack frameworks, Shadowserver, ARTEX, honeypots, exposure management, offensive AI, threat detection]
tldr:
  - "Shadowserver now scans the internet daily for 15 AI attack frameworks. It counted around 4,200 exposed instances on 23 November 2026, up from just under 3,700 the day before."
  - "ARTEX made up around 70% of exposed instances on most days. PentestCode was around 600, CyberStrikeAI around 500 and the ARTEX-based AntiFox around 200."
  - "Shadowserver's honeypots logged more than 10,000 events from more than 80 framework IPs between 9 and 23 November. Nearly nine in ten fingerprinted as ARTEX Gateway."
  - "Exposure is not the same as attack. Defenders should subscribe to Shadowserver's free reports, verify any flagged deployment, and patch the old bugs these agents still reach for."
faq:
  - q: "How many AI attack framework servers are exposed online?"
    a: "The Shadowserver Foundation counted around 4,200 internet-exposed AI attack framework instances on 23 November 2026, up from just under 3,700 on 22 November. Nearly half were in Asia and over a third in North America."
  - q: "Which AI attack framework is most common?"
    a: "ARTEX. Shadowserver says it accounted for around 70% of exposed instances on most days, and nearly nine in ten of the framework IPs that hit its honeypots were fingerprinted as ARTEX Gateway."
  - q: "Are all 4,200 servers attacking people?"
    a: "No. The 4,200 figure measures exposure, and some of these frameworks are used for authorised testing. Only more than 80 IP addresses were seen sending traffic to Shadowserver's honeypots between 9 and 23 November."
  - q: "How do I know if an AI attack framework is running on my network?"
    a: "Subscribe to Shadowserver's free Device Identification report for your networks and look for device_type 'ai-attack-framework'. If nobody can confirm the deployment is approved, Shadowserver advises isolating it and investigating it as compromised or misused."
  - q: "What did the AI agents try to exploit?"
    a: "About one in ten framework IPs sent exploit or injection payloads, most often for Metabase CVE-2023-38646. Shadowserver also names PHPUnit CVE-2017-9841, Cisco IOS XE CVE-2023-20198 and GeoServer CVE-2024-36401."
---

Around 4,200 servers running AI attack frameworks were sitting on the open internet on 23 November 2026, about 500 more than the day before. That is the count from the Shadowserver Foundation, which has started scanning daily for 15 of these agentic offensive tools and published its first findings on 25 November.

The short answer: most exposed AI attack framework servers run ARTEX, only a small fraction were seen attacking anything, and the ones that did attack went after old, well-known bugs. That makes this a visibility problem defenders can act on today.

<figure>
  <img src="/assets/images/experimental/exposed-ai-attack-framework-servers-shadowserver-by-the-numbers.svg" alt="Four headline figures from Shadowserver: 4,200 exposed servers, 500 more, 15 frameworks, 80 attacking IPs" width="1200" height="675" loading="lazy">
  <figcaption>About 4,200 servers were exposed, but only the 80-plus honeypot IPs were seen attacking. Data: Shadowserver.</figcaption>
</figure>

## What did Shadowserver find?

Shadowserver found around 4,200 exposed instances on 23 November, up from just under 3,700 the day before. Earlier in the week the count had peaked at 3,850 on 17 November, dipped, then climbed again from the 21st.

Nearly half of the instances were in Asia, over a third in North America and most of the rest in Europe. Shadowserver tracks 15 frameworks, from ARTEX and CyberStrikeAI to Cairn, Strix, PentAGI and Xalgorix, and says more are being added.

## Which AI attack frameworks are exposed?

ARTEX dominates. Shadowserver's figures are approximate and read from its dashboard charts, but the shape is clear.

| Framework | Exposed instances (approx.) | Note |
|---|---|---|
| ARTEX | around 70% of the total on most days | Shadowserver links to an FBI alert on it |
| PentestCode | over 600 | Tripled on 23 November, driving the jump |
| CyberStrikeAI | around 500 | Also seen in honeypot traffic |
| AntiFox | around 200 | ARTEX-based; grew from a handful |
| PentAGI | below 200 | Fell from over 400 on 17 November |
| All others combined | fewer than 100 | Includes Cairn, Strix, PentestGPT, Xalgorix |

<figure>
  <img src="/assets/images/experimental/exposed-ai-attack-framework-servers-shadowserver-frameworks.svg" alt="Bar chart of approximate exposed instances for PentestCode, CyberStrikeAI, AntiFox, PentAGI and others" width="1200" height="675" loading="lazy">
  <figcaption>After ARTEX, PentestCode and CyberStrikeAI are the largest exposed groups. Approximate figures from Shadowserver.</figcaption>
</figure>

By 22 November, ARTEX and AntiFox together made up three-quarters of everything Shadowserver saw. If you have followed our coverage of [why ARTEX became so popular](/experimental/artex-framework-why-so-popular/), that share will not surprise you.

One oddity: the PentestCode repository Shadowserver links to had zero GitHub stars when we checked on 28 November, against 35,197 for PentAGI and 929 for AntiFox. Popularity on GitHub and deployment on the internet are clearly not the same thing.

## What were the AI agents actually doing?

Shadowserver's honeypot network logged more than 10,000 events from more than 80 IP addresses fingerprinted as running AI attack frameworks, between 9 and 23 November. A handful of addresses produced most of the events.

Nearly nine in ten of those IPs were ARTEX Gateway. CyberStrikeAI, Cairn, PentAGI and RedAmon accounted for five IPs or fewer each, but one of only two PentAGI IPs was the busiest address Shadowserver observed.

What the traffic looked like:

- **Relaying.** About six in ten IPs tried to tunnel traffic through the sensors. Over 40% of relay requests went to payment, banking and crypto services, though most came from two IPs. (The post's own heading says half, so treat six in ten as approximate.)
- **Credential hunting.** Roughly one in ten looked for `.env` files and Git metadata or tried default logins such as admin/admin on Jenkins.
- **Exploits.** About one in ten sent exploit or injection payloads, most often for Metabase CVE-2023-38646, a 2023 bug that also featured in the [BabidiGhost jailbroken agent campaign](/experimental/babidighost-jailbroken-ai-agent-campaign/).
- **AI targets.** A smaller group probed n8n, Dify, Flowise, MLflow, LLM model-listing endpoints and MCP endpoints.

The most active IPs went after VPN and remote-access gateways, VMware vSphere, Jenkins, Metabase and GeoServer. At peak, some sent dozens of requests a minute, while nearly half were active for under an hour in total.

## The catch: exposure is not attack

The headline number is easy to misread. Cyber Security News ran the story as servers "actively attacking", but its own body text, like Shadowserver's post, says the 4,200 figure measures exposure, not malicious activity. Only the 80-plus honeypot IPs were seen sending traffic.

Shadowserver adds several caveats of its own:

- Some of these frameworks are built for authorised penetration testing and red teaming.
- Almost all attacking IPs were on cloud networks, concentrated in the United States and Hong Kong. Shadowserver says that most likely reflects hosting, not where operators are based.
- Cloud IPs are reassigned often, and some traffic comes through proxies.

Earlier coverage, including ours, cited an 87% ARTEX share for the exposed count. Shadowserver's post puts ARTEX at around 70% of exposed instances; the "nearly nine in ten" figure applies to the attacking IPs. The post is also not fully consistent with itself on the weekly peak and the relay share, so use these as directional numbers.

## How to check if an AI attack framework is on your network

Start with the data Shadowserver gives away. Its free Device Identification report labels these servers with `device_type` set to `ai-attack-framework`, with the framework named in the vendor and model fields. The public dashboard has no IP-level data; you need the report.

Shadowserver's advice, paraphrased:

1. **Subscribe** to the free daily network reports for your IP ranges or ASN.
2. **Verify every hit.** If the deployment is approved, restrict it to trusted addresses or a VPN, enforce strong authentication and keep it updated. If nobody can vouch for it, isolate it and investigate it as compromised or misused.
3. **Watch the honeypot reports** for framework IPs hitting your space, and confirm whether that testing was sanctioned.
4. **Block with care.** Review block lists often, because cloud IPs move, and do not block your own authorised testers.
5. **Alert on fast, repeated probing** of a single target, and make sure someone acts on it outside business hours.

Then close the doors these agents keep knocking on. Patch Metabase, GeoServer, Cisco IOS XE and anything else on the list above, take Jenkins and `.env` files off the internet, and put VPN gateways behind MFA. Our guide to [detecting AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers the timing signals, and [AI agent honeypots](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/) explains how to run your own decoys.

If you run one of these frameworks for legitimate testing, do not leave its gateway or dashboard open to the internet. An exposed attack server is both a target and, to everyone scanning, indistinguishable from a criminal one.

## The bottom line

Shadowserver has turned AI attack frameworks into something defenders can count, and the count is around 4,200 and rising, mostly ARTEX. Only a small share was seen attacking, and what attacked went after years-old bugs and default passwords. The fix is unglamorous: subscribe to the reports, verify what is yours, and patch what these agents already know how to break.

## Sources

- [Shadowserver: Agentic AI Attack Frameworks in the Wild: What Our Scans and Honeypots Show (25 November 2026)](https://www.shadowserver.org/news/agentic-ai-attack-frameworks-in-the-wild-what-our-scans-and-honeypots-show/)
- [Shadowserver: Device Identification report](https://www.shadowserver.org/what-we-do/network-reporting/device-identification-report/)
- [Cyber Security News: 4,000+ Servers Running AI Hacking Agents Are Exposed to the Internet (26 November 2026)](https://cybersecuritynews.com/4000-servers-running-ai-hacking-agents-are-exposed/)
- GitHub API data for vxcontrol/pentagi, AntiFox-AI/antifox and Arpitpm23/pentestcode, retrieved 28 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
