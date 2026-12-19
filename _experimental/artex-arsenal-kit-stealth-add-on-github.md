---
title: "ARTEX Arsenal Kit: 29 Skills and a Stealth Switch"
short_title: "ARTEX Arsenal Kit"
description: "The ARTEX Arsenal Kit on GitHub adds 29 skills, C2 adapters and a stealth profile that strips the ARTEX label the FBI told defenders to hunt for."
date: 2026-12-19
order: 512
image: /assets/images/experimental/artex-arsenal-kit-stealth-add-on-github.png
image_alt: "ARTEX Arsenal Kit add-on for the ARTEX AI pentest framework, with skills, C2 adapters and a stealth profile"
tags: [ARTEX Arsenal Kit, ARTEX, ARTEX GitHub, JoasASantos, offensive AI, AI pentest agents, detection engineering]
tldr:
  - "The ARTEX Arsenal Kit (JoasASantos/artex-arsenal-kit, version 1.2.0) appeared on GitHub on 18 December 2026. It is an MIT-licensed add-on, not a fork, that bolts 29 skills, 29 custom tools, 12 MCP presets and C2 adapters onto an existing ARTEX install."
  - "Its stealth and opsec profiles give ARTEX requests a realistic Chrome User-Agent and remove the ARTEX-Assessment label from the wire. The FBI listed 'artex' in User-Agents as a fingerprint on 5 December, so that tell is now weaker."
  - "It also ships a decoy detector aimed at ArtexPot-style traps, which means honeypots built to catch AI agents need to look less like the published ArtexPot set."
  - "The kit drew 190 stars and 64 forks in its first day and a half. The Elec reported on 15 December that ARTEX forks had passed 1,000, so add-ons like this reach a large installed base."
faq:
  - q: "What is the ARTEX Arsenal Kit?"
    a: "It is an open-source add-on for the ARTEX autonomous pentest framework, published on GitHub as JoasASantos/artex-arsenal-kit on 18 December 2026. It installs extra agent skills, custom tools, MCP server presets, C2 adapters, hardening rules and environment profiles into an existing ARTEX checkout without forking ARTEX itself."
  - q: "Who made the ARTEX Arsenal Kit?"
    a: "The repository belongs to the GitHub user JoasASantos (Joas A Santos), whose profile describes a red team lead and security researcher. The same account publishes NeuroSploit, which has about 1,650 stars and is one of the kit's MCP presets."
  - q: "Is the ARTEX Arsenal Kit a fork of ARTEX?"
    a: "No. It is a separate installer that copies skills into an ARTEX directory, patches a managed block of the .env file and syncs tools, MCP presets and rules through the ARTEX HTTP API. Its README says it was tested with BaaRai/ARTEX v0.7.2."
  - q: "Does the ARTEX Arsenal Kit make ARTEX undetectable?"
    a: "No, and its own documentation says so. It removes obvious default signatures such as tool User-Agents and the ARTEX-Assessment label, but it states that TLS fingerprints, egress IP addresses, timing and header order remain observable."
  - q: "Can I still detect ARTEX by the artex User-Agent?"
    a: "Only against operators who did not change it. The FBI already warned on 5 December 2026 that attackers swap User-Agents after reconnaissance, and the kit's stealth profile replaces the defaults with a fixed Chrome 131 string. Treat the User-Agent as a bonus signal, not a control."
  - q: "What is ArtexPot and why does the kit detect it?"
    a: "ArtexPot, published by NebuSec on GitHub on 30 November 2026, is a set of decoy services that make an AI pentest agent run code inside its own container through ordinary tasks. The kit's decoy_detect tool and skill look for ArtexPot markers so the agent stops before touching the bait."
  - q: "How many ARTEX forks are there on GitHub?"
    a: "According to ExWareLabs CEO Yoon Young, quoted by The Elec on 15 December 2026, forked repositories have passed 1,000, and derivatives such as AntiFox and Red Hundred keep the original code under new names. BaaRai/ARTEX alone showed 46,619 stars and 16,800 forks on 19 December."
  - q: "What should defenders do about the ARTEX Arsenal Kit?"
    a: "Stop relying on ARTEX name strings, hunt for behaviour instead: bursts of requests that slow down when blocked, a static browser User-Agent with non-browser TLS fingerprints, and traffic to LLM gateways. Vary any decoys so they do not match the published ArtexPot markers."
---

The FBI told defenders on 5 December to look for the word "artex" in User-Agent strings. Thirteen days later, an add-on for the ARTEX AI pentest framework appeared on GitHub with a one-command switch that removes ARTEX labels from the wire and dresses its requests as Chrome.

The ARTEX Arsenal Kit (JoasASantos/artex-arsenal-kit, version 1.2.0), published on 18 December 2026 by the GitHub user JoasASantos, is an MIT-licensed upgrade pack for an existing ARTEX install. It adds 29 agent skills, 29 custom tools, 12 MCP presets, C2 adapters for Sliver, AdaptixC2 and Cobalt Strike, a decoy detector and stealth profiles. For defenders, the short answer is this: the ARTEX framework is now easier to extend and harder to spot by name, so detection has to move to behaviour.

The kit was first published on 18 December 2026, according to the GitHub API creation time of the repository and its first commit. This article explains what is in it, why it matters for the indicators already in circulation, and what to change in your hunting.

* TOC
{:toc}

## What is the ARTEX Arsenal Kit?

The ARTEX Arsenal Kit is an installer and content pack that upgrades an ARTEX checkout without forking or patching the ARTEX core, according to its README. ARTEX itself is an autonomous offensive security platform in which large language model (LLM) agents plan and run penetration test steps with little human input.

The kit's author says a fresh ARTEX checkout ships with a small default skill set, no custom recon tools, few MCP presets and no stealth baseline. The kit fills each of those gaps. A skill, in ARTEX terms, is a Markdown playbook the agent loads to guide a task. An MCP preset is a ready configuration for a Model Context Protocol server, the standard way to hand an LLM agent an external tool.

The README carries an "authorized security testing only" notice and says the kit does not bypass ARTEX scope, target-gate or approval controls. That is the author's claim about intended use. It does not change who can download it.

<figure>
  <img src="/assets/images/experimental/artex-arsenal-kit-stealth-add-on-github-key-numbers.svg" alt="Four headline figures for ARTEX Arsenal Kit version 1.2.0: skills, tools, MCP presets and profiles." width="1200" height="675" loading="lazy">
  <figcaption>Version 1.2.0 packs 29 skills, 29 tools, 12 MCP presets and 4 environment profiles into one installer. Data: artex-arsenal-kit README and manifest.</figcaption>
</figure>

### Who made it?

The repository belongs to JoasASantos (Joas A Santos), a GitHub account created in December 2017 whose profile lists red team lead and security researcher experience and about 5,800 followers. The same account publishes NeuroSploit, an AI offensive security project with about 1,650 stars that appears in the kit as an MCP preset. The kit's manifest names BaaRai/ARTEX as its upstream and says it was tested with ARTEX v0.7.2, which BaaRai released on 14 December 2026.

### How fast is it spreading?

The repository showed 190 stars and 64 forks on 19 December, roughly a day and a half after creation, according to the GitHub API. Its commit history shows three feature commits between 00:46 and 01:07 UTC on 18 December, followed by a merged pull request from an outside contributor that evening. A fork-to-star ratio of about one to three is high, and suggests people are copying it to use, not only bookmarking it.

## Why it matters now: 1,000 forks and an FBI tell

ARTEX is not a niche tool. On 15 December 2026, The Elec quoted Yoon Young, CEO of ExWareLabs, saying the number of forked ARTEX repositories had passed 1,000 after the original was taken down. He said derivatives such as AntiFox and Red Hundred change names and logos but keep the same source code. BaaRai/ARTEX alone showed 46,619 stars and 16,800 forks on 19 December.

The same Elec report cites StealthMole, which tracked about 2,500 ARTEX-related servers across seven countries over three months, 344 of them in South Korea. Any add-on that works with the common ARTEX codebase therefore has a large base to plug into.

Meanwhile, defenders were handed specific fingerprints. The FBI's public service announcement of 5 December 2026 lists the word "artex" in User-Agents (example: "artex-auth-pentest"), in file names and in naming patterns as ARTEX fingerprints. We covered those indicators in [the FBI's 102 IPs and 'artex' User-Agent warning](/experimental/fbi-ai-warning-i-120526-psa-artex-indicators/). The PSA itself already cautioned that attackers may change or spoof User-Agents after reconnaissance.

<figure>
  <img src="/assets/images/experimental/artex-arsenal-kit-stealth-add-on-github-timeline.svg" alt="Timeline from the FBI ARTEX threat overview on 13 November to the Arsenal Kit release on 18 December." width="1200" height="675" loading="lazy">
  <figcaption>Thirteen days separate the FBI's published User-Agent tell from a public add-on that removes ARTEX labels. Data: FBI PSA, GitHub API, The Elec.</figcaption>
</figure>

## How does the ARTEX Arsenal Kit work?

The kit installs in layers, as its README describes. Skills and the environment profile are copied and patched offline. Custom tools, MCP presets, intercept rules and per-agent skill visibility are synced through the ARTEX HTTP API, which needs an operator login token. The installer runs on Windows, macOS and Linux and needs only Python 3.9 or later.

<figure>
  <img src="/assets/images/experimental/artex-arsenal-kit-stealth-add-on-github-layers.svg" alt="Six components the kit adds to ARTEX, from skills and tools to stealth and a redirector." width="1200" height="675" loading="lazy">
  <figcaption>The kit layers six kinds of capability onto ARTEX; the last three change what defenders see on the wire. Data: artex-arsenal-kit docs, v1.2.0.</figcaption>
</figure>

### Skills and custom tools

The 29 skills cover web and API testing, internal networks, Active Directory (including certificate services abuse and relay attacks), mobile, cloud, containers, reverse engineering, exploit development, post-exploitation, C2 operations and AI red teaming. The 29 custom tools are Python wrappers around familiar scanners such as nmap, httpx, nuclei, ffuf and sqlmap, plus small checks for TLS, JWTs, CORS, GraphQL and subdomain takeover.

The README says every tool applies a realistic Chrome User-Agent by default. That one design choice matters more to defenders than the size of the tool list.

### MCP presets, C2 adapters and the redirector

The 12 MCP presets connect the agent to reverse engineering suites (IDA Pro, Ghidra, radare2, Binary Ninja), Frida, Burp, Metasploit and the kit's own C2 adapters. C2, or command and control, is the infrastructure an operator uses to task implants on compromised machines. The adapters bridge ARTEX to SliverC2, AdaptixC2, Cobalt Strike and generic HTTP C2 servers, with an audit log and cleanup ledger.

Version 1.2.0, per the changelog, adds a redirector module: a relay hop that sits in front of the target or works as a reverse long-poll tunnel, with server-side output filtering to cut latency and LLM tokens. A redirector is a proxy that hides the true origin of operator traffic.

### The stealth and opsec profiles

The kit ships four environment profiles: balanced, stealth, lab and opsec. Per the kit's stealth documentation, the stealth profile sets a fixed Chrome 131 desktop User-Agent for target requests, turns on per-host pacing with jitter and back-off on HTTP 429 and 503 responses, disables ARTEX's update check to GitHub and turns off the shared browser.

A strip-fingerprints command applies the stricter opsec profile and removes two ARTEX settings, task_user_agents and assessment_identification, from the configuration. The documentation says those settings put an "ARTEX-Assessment/1.0" label in the User-Agent on listed origins. It also lists the default User-Agents of curl, httpx, nuclei, ffuf, sqlmap and headless Chrome, and overrides most of them.

### Decoy and honeypot detection

The most pointed addition is a decoy_detect tool and skill aimed at ArtexPot. ArtexPot, created on GitHub by NebuSec on 30 November 2026 and now at about 1,600 stars, is a set of fake targets that make an AI agent run code inside its own container through normal-looking tasks. We explained how that works in [ARTEX RCE: targets got a shell in 33 of 36 runs](/experimental/artex-rce-targets-hack-back-ai-pentest-agent/).

The kit's decoy guide lists what its detector flags: ArtexPot names and default demo ports, dangerous keys in a .git/config file, orphaned or shadowed Python bytecode, pickle files, hidden form fields with opaque encoded values, dropped binaries and ArtexPot canary strings. It also adds an intercept rule that asks the operator before the agent touches pickle, marshal or bytecode artefacts.

## What changes for detection?

The table below compares the signals defenders were given with what an operator running the kit's opsec profile would present, based on the kit's own documentation.

| Signal | Default ARTEX and tools | With the kit's stealth or opsec profile | Still useful? |
| --- | --- | --- | --- |
| "artex" or "ARTEX-Assessment" in User-Agent | Possible, per FBI PSA and kit docs | Removed from config | Only against careless operators |
| Scanner User-Agents (nuclei, sqlmap, ffuf) | Default tool strings | Replaced with a Chrome 131 string | Weak |
| Update check traffic to GitHub | On | Off | Weak |
| Request rate | Bursty | Paced with jitter and back-off | Medium: pattern still machine-like |
| TLS fingerprint (JA3/JA4), header order | Tool-specific | Unchanged, per kit docs | Strong |
| Egress IP and hosting provider | Visible | Visible, can sit behind a redirector | Medium |
| LLM gateway traffic from attacker side | Not visible to victim | Not visible to victim | Only in your own estate |

The kit's documentation is candid on this point. Its "honest limitations" section says TLS handshake fingerprints, TCP/IP behaviour, egress IP, timing patterns and header order remain observable, and that the kit does not make traffic anonymous.

### A browser that is not a browser

A request that claims to be Chrome but negotiates TLS like a Python or Go HTTP client is the cleanest signal left. If your WAF, CDN or reverse proxy records JA3 or JA4 fingerprints, compare the claimed browser in the User-Agent against the TLS fingerprint. A fixed Chrome 131 string on every request from one source, with no matching browser behaviour such as loading page assets, is worth a look.

### Slow is still a pattern

Yoon Young told The Elec that ARTEX sends about ten requests per second and slows to one per second, then one every five seconds, when blocked, which makes it harder to tell from a real user. The kit's pacing settings formalise that behaviour. A source that backs off exactly when you return 429 or 503 and then keeps probing new paths is behaving like an agent, not a person.

## How to detect ARTEX with or without the kit

Hunting by name is now the weakest option. Build detections in this order of reliability, and use the logs you already collect.

1. **Web, WAF and CDN logs:** flag sources whose User-Agent claims a desktop browser but whose TLS fingerprint does not match that browser family. Add a watch for "artex" and "ARTEX-Assessment" in User-Agents anyway; it costs nothing.
2. **Request shape:** look for many distinct paths per minute from one source, a drop in rate right after blocks, and scanner-style path lists (backup files, .git, admin panels) without normal page asset loads.
3. **Identity provider and directory logs:** the FBI PSA lists account names created within seconds of each other and sequential numeric naming patterns. Those come from agent behaviour, not configuration, and the kit does not address them.
4. **Endpoint and EDR telemetry:** the kit wires ARTEX into Sliver, AdaptixC2 and Cobalt Strike. Existing detections for those C2 families still apply, since the adapters talk to the same servers. We profiled one of them in [AdaptixC2: the red team C2 now running real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/).
5. **Outbound traffic from your own hosts:** if an ARTEX instance ever runs inside your network, whether by an insider or an attacker, its LLM calls go to model providers or gateways. The FBI PSA names LLM traffic indicators as evidence to collect.

For Microsoft environments, our [ARTEX detection and hunting guide](/experimental/artex-detection-microsoft-hunting-guide/) lists queries built on behaviour rather than names.

## Mitigation: what to do this week

1. **Downgrade name-based rules.** Keep "artex" User-Agent rules as low-cost tripwires, but do not report them as coverage. Move the effort to TLS and behaviour checks.
2. **Turn on TLS fingerprint logging** at the edge if your WAF or CDN supports JA3 or JA4, and keep at least 30 days of it.
3. **Shrink what an agent can find.** The kit's tool list is a list of what it looks for first: exposed .git folders, backups, open GraphQL introspection, weak JWT secrets, dangling DNS for subdomain takeover and permissive CORS. Close those before an agent does the inventory for someone else.
4. **Vary your decoys.** If you run AI-agent honeypots, do not copy ArtexPot's names, ports or canary strings. The kit now looks for them by name. Unique canary tokens and decoys that fit your own naming still work, as we covered in [AI agent honeypots that trap pentest agents](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/).
5. **Rate-limit by behaviour, not volume.** An agent that slows to one request every five seconds slips under volume thresholds. Score sources on how many distinct sensitive paths they try over an hour.
6. **Authorised testers:** if you use ARTEX and the kit on engagements, agree with the client in writing whether labelled traffic is required. The kit's own stealth guide says to keep the assessment label when a programme requires it.

## How does it compare with other ARTEX derivatives?

Most ARTEX derivatives described so far are forks or rebrands. The Elec's source says AntiFox and Red Hundred keep the original code under a new name and logo. The Arsenal Kit is different in kind: it is a plug-in layer that works on top of any compatible checkout.

| Project | Type | What it changes | First seen |
| --- | --- | --- | --- |
| BaaRai/ARTEX | Main surviving repository | Core platform, v0.7.2 on 14 Dec | Repo created 8 Oct 2026 (GitHub API) |
| AntiFox, Red Hundred | Rebranded forks | Name and logo, same code (per The Elec) | Before 15 Dec 2026 |
| NebuSec/ArtexPot | Defensive decoys | Targets that make ARTEX run code | 30 Nov 2026 |
| JoasASantos/artex-arsenal-kit | Add-on | Skills, tools, C2 adapters, stealth, decoy detection | 18 Dec 2026 |

The pattern resembles what happened around other open offensive frameworks: once a platform has a large user base, plug-ins and kits follow, and each one spreads to every fork at once. A similar dynamic showed up in [Decepticon's GitHub surge](/experimental/decepticon-github-autonomous-red-team-agent/), where attention arrived well after the code.

## It is not magic: limits of the kit

The kit does not add a new exploit or a new model. Most of its tools wrap scanners that have existed for years, and most skills are playbooks distilled from public methodologies such as OWASP testing guides and PTES, by the README's own description.

Its stealth is cosmetic at the network layer, and its author says so. A fixed User-Agent across every request is itself a pattern. Its decoy detector catches known ArtexPot markers; the kit's documentation states that no findings is not proof a target is real.

There is also no independent evidence yet that the kit has been used in an intrusion. No vendor report or advisory we found names it. Its significance for now is what it signals: the indicators published two weeks ago are already being engineered out in public.

## Open questions

- **Who is using it?** Star and fork counts show interest, not use. No threat report has tied the kit to an attack so far.
- **Does it work across forks?** The kit was tested with BaaRai/ARTEX v0.7.2. Whether it installs cleanly on rebranded forks such as AntiFox is not documented.
- **What did the FBI see in the wild?** The PSA lists "artex" User-Agents as a fingerprint, but it does not say how often attackers had already changed them before this kit existed.
- **How many ARTEX forks are active?** The 1,000-fork figure comes from one OSINT researcher quoted by one outlet. GitHub's fork count for BaaRai/ARTEX alone is far higher, but most forks are never run.

## The bottom line

The ARTEX Arsenal Kit turns the ARTEX GitHub ecosystem from a single tool into a platform with plug-ins, and its stealth profile removes the name-based tell the FBI published on 5 December. That tell was always weak; now it is optional for anyone running the kit. Detect ARTEX by how it behaves, not by what it calls itself.

## Sources

- [JoasASantos/artex-arsenal-kit on GitHub: README, docs/STEALTH.md, docs/OPSEC-DECOYS.md, CHANGELOG.md, manifest.json](https://github.com/JoasASantos/artex-arsenal-kit)
- [GitHub API: repository, commit and user data for JoasASantos/artex-arsenal-kit, BaaRai/ARTEX, NebuSec/ArtexPot and JoasASantos/NeuroSploit, 19 December 2026](https://api.github.com/repos/JoasASantos/artex-arsenal-kit)
- [BaaRai/ARTEX releases on GitHub](https://github.com/BaaRai/ARTEX/releases)
- [NebuSec/ArtexPot on GitHub](https://github.com/NebuSec/ArtexPot)
- [FBI IC3 public service announcement PSA261205, 5 December 2026](https://www.ic3.gov/PSA/2026/PSA261205)
- [The Elec: ARTEX AI Hacking Tool Spawns Over 1,000 Derivatives, 15 December 2026](https://www.thelec.net/news/articleView.html?idxno=16430)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
