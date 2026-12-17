---
title: "Oktos C2 Framework: A Vibe-Coded 'Toy' Hits 60+ Sites"
short_title: "Oktos C2"
description: "The Oktos C2 framework (1y0n/oktos) calls itself a half-finished toy. SOCRadar found 67 exposed servers and links it to attacks on 60+ sites and payment firms."
date: 2026-12-17
order: 458
image: /assets/images/experimental/oktos-c2-framework-socradar-attacks.png
image_alt: "Oktos C2 framework with an AI assistant, linked by SOCRadar to attacks on payment gateways and 60+ websites"
tags: [Oktos, Oktos C2 framework, 1y0n, XRED.TEAM, SOCRadar, C2 detection, red team tools]
tldr:
  - "Oktos (GitHub: 1y0n/oktos, latest release 0.3.0) is a Chinese-language post-exploitation and C2 platform with a built-in AI assistant and MCP server, published by the developer 1y0n as part of XRED.TEAM."
  - "Its own README calls it entirely AI-written, under-tested and unfit for real targets. On 16 December 2026 SOCRadar reported that attackers are using it anyway."
  - "SOCRadar counted 67 exposed Oktos servers, tied it to intrusions at Indonesian payment gateways in late September and to a December campaign that compromised more than 60 e-commerce and gambling sites."
  - "Default deployments are easy to spot: the admin panel listens on port 8080, and the stock HTTP profile beacons to fake static files with the victim hostname in a SESSID cookie."
faq:
  - q: "What is Oktos?"
    a: "Oktos is a red team post-exploitation and command-and-control (C2) platform published on GitHub as 1y0n/oktos. It runs commands as in-memory Beacon Object Files, talks to implants over HTTP and cloud storage channels, and includes an AI assistant and MCP server that can plan or run post-exploitation tasks."
  - q: "Who made the Oktos C2 framework?"
    a: "Oktos is published by the GitHub user 1y0n as part of the XRED.TEAM tool suite. SOCRadar describes it as Chinese-developed, and the README is written in Chinese. The developer says the project is for authorised red teams only."
  - q: "Is Oktos open source?"
    a: "No. The GitHub repository holds a README and compiled teamserver downloads for Linux, macOS and Windows, but no source code and no licence file. The README says the code cannot be open-sourced because of abuse concerns."
  - q: "Has Oktos been used in real attacks?"
    a: "Yes, according to SOCRadar's 16 December 2026 report. It links Oktos to intrusions against Indonesian payment gateways in late September 2026 and to an early December campaign that compromised more than 60 e-commerce and gambling websites."
  - q: "How do I detect Oktos on my network?"
    a: "Look for HTTP POSTs with JSON session and block keys to /v1/init, /auth or /login, beacons with a Google referrer and the hostname in a SESSID cookie, and polling of fake files such as /jquery-3.3.1.min.js with an underscore cache parameter. On the internet, its admin panel title and favicon hash identify teamservers."
  - q: "What port does Oktos use?"
    a: "The teamserver's management interface listens on port 8080 by default and can be changed with a command-line flag. SOCRadar found that most of the 67 exposed Oktos servers it counted kept the default port."
  - q: "Which AI models does Oktos support?"
    a: "SOCRadar lists integrations with Anthropic, OpenAI, Kimi, Xiaomi and DeepSeek models. The README says the developer tested deepseek-v4-flash and added MCP support in version 0.1.3."
  - q: "How is Oktos different from ARTEX or Cairn?"
    a: "SOCRadar describes ARTEX, Cairn and similar agentic frameworks as outside-in tools that find and exploit exposed systems. Oktos works inside out: it takes over once an attacker already has a foothold and automates what happens next."
---

A C2 framework whose own README warns that it is a half-finished toy, written entirely by AI, and easy to lose control of, is now being used against real payment companies. That is the finding of a report SOCRadar's threat research unit published on 16 December 2026 about Oktos.

In short: the Oktos C2 framework (GitHub: 1y0n/oktos, latest release 0.3.0) is a Chinese-developed post-exploitation platform from the developer 1y0n and the XRED.TEAM suite, with an AI assistant and MCP server that can drive compromised machines. SOCRadar found 67 exposed Oktos servers and linked the tool to attacks on Indonesian payment gateways and on more than 60 websites.

The tool itself is not new: the repository was created on 26 July 2026. What is new, and first reported on 16 December 2026 by SOCRadar (and reposted the same day by Malware News and summarised by Mallory), is the evidence of criminal use. This article covers what Oktos is, what SOCRadar found, how to detect it and what is still unclear.

* TOC
{:toc}

<figure>
  <img src="/assets/images/experimental/oktos-c2-framework-socradar-attacks-by-the-numbers.svg" alt="Four headline figures: 67 exposed Oktos hosts, 60+ sites hit, default port 8080, release 0.3.0." width="1200" height="675" loading="lazy">
  <figcaption>A niche tool with few public servers, already linked to real intrusions. Data: SOCRadar, GitHub API.</figcaption>
</figure>

## What is the Oktos C2 framework?

Oktos is a red team post-exploitation platform: software an operator uses after the first break-in to control compromised machines, collect data and move further into a network. A C2 (command-and-control) framework, in one sentence, is the server and implant pair that lets an attacker send commands to hacked machines and receive the results.

Key identifiers, as read from the GitHub API on 17 December 2026:

| Item | Value |
|---|---|
| Repository | 1y0n/oktos |
| Developer | 1y0n, part of XRED.TEAM |
| Created | 26 July 2026 |
| Latest release | 0.3.0, published 17 October 2026 |
| Earlier tags | 0.1.0 to 0.1.7, 0.2.0 |
| Stars and forks | 224 stars, 27 forks |
| Licence | None listed; binaries only, no source |
| Default admin port | 8080 |

The repository describes Oktos as modular, with dynamic BOF loading, multi-channel asynchronous communication, in-memory evasion and an AI assistant that can orchestrate or automatically carry out post-exploitation tasks.

A Beacon Object File (BOF) is a small compiled module that runs inside the implant's own memory, a format popularised by Cobalt Strike. Running commands this way means fewer new processes on the victim machine, which the README says is deliberate, to avoid detection based on process chains.

### What the developer says about it

The README is unusually candid. Paraphrasing it:

- The project is "vibe coded" with no human-written code, built with AI to test the author's C2 ideas quickly.
- It is a half-finished toy that has not been properly reviewed or tested, should not be used on real targets, and can easily lose control of sessions.
- It is meant for authorised red team work. The author refuses to help grey or black market users, which is why the code is not open-sourced.
- Antivirus will flag the teamserver because it bundles tools such as mimikatz.
- Stronger evasion features are offered to members of the author's paid community on Knowledge Planet, a Chinese subscription platform.

None of these warnings stopped criminal use. That pattern is familiar: our coverage of [AdaptixC2, a red team C2 later found in real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/), tells a similar story.

## How does Oktos work?

Oktos has a Go teamserver with a Vue.js web interface, according to SOCRadar, and ships as ready-made downloads for Linux, macOS and Windows on amd64 and arm64.

### Implants and payloads

The README lists Windows payloads (x86, amd64 and raw shellcode), Linux amd64 executables, .NET webshells, DLL side-loading packages, one-line commands and a port-reuse forward beacon. SOCRadar adds that the one-liners cover PowerShell plus built-in Windows tools such as certutil and bitsadmin, and notes they could be pasted by victims in ClickFix lures, the fake "fix this error" prompts that trick users into running commands.

Release 0.3.0 added a forward beacon that reuses an IIS web server's port, compatibility with what the developer says is more than 80% of Cobalt Strike plugins, and a page that reads saved passwords from common remote-control software.

### C2 channels

Oktos can beacon directly over HTTP or HTTPS, through Windows' kernel HTTP.sys driver and over WebSockets, per SOCRadar. It can also communicate asynchronously by dropping messages into Alibaba Cloud OSS, Tencent Cloud COS, Redis or RabbitMQ. The README says these cloud channels let traffic hide behind trusted domains, and the 0.3.0 notes claim the Redis channel now rivals a direct connection in speed.

### Evasion features

SOCRadar lists a long set of options: rotating user agents, custom URIs and headers, sleep with jitter, sleep masking, heap encryption, API hashing, thread-pool callbacks, ETW and AMSI bypasses, and JA3 spoofing so the TLS fingerprint looks like Chrome, Firefox or Internet Explorer. ETW and AMSI are Windows telemetry and script-scanning features that endpoint security relies on.

### The AI layer

This is what puts Oktos in the "agentic" category. SOCRadar says it integrates models from Anthropic, OpenAI, Kimi, Xiaomi and DeepSeek, gives each session an AI assistant and offers attack orchestration templates for goals such as reconnaissance, privilege escalation and lateral movement. A built-in MCP (Model Context Protocol) server, a standard way to expose tools to AI agents, lets an outside agent drive Oktos sessions directly. The README says the operator can set a goal manually or hand planning and execution entirely to the AI, and that AI can also write the final report.

## What did SOCRadar find?

SOCRadar's threat research unit ran Oktos in an isolated sandbox and then searched internet scanning data from FOFA and Shodan for live teamservers. Its main findings, as published on 16 December 2026:

<figure>
  <img src="/assets/images/experimental/oktos-c2-framework-socradar-attacks-timeline.svg" alt="Timeline of the Oktos C2 framework from its July 2026 GitHub debut to the December SOCRadar report." width="1200" height="675" loading="lazy">
  <figcaption>Malicious use followed the public release within about two months. Data: GitHub API, SOCRadar, Acronis TRU.</figcaption>
</figure>

### 67 exposed Oktos servers

Oktos teamservers first appeared on scanning platforms in early August 2026. SOCRadar counted 67 hosts running Oktos infrastructure, mostly in China, the United States and Hong Kong, largely on GNET and Cogent networks. Most exposed the default management interface on port 8080. Hosting location says nothing about victims; Mallory's summary makes the same point.

### Indonesian payment gateways, late September

SOCRadar linked an open directory at 178.16.52[.]239:8000, belonging to a Chinese-speaking actor, to intrusions against Indonesian payment gateways. The operator used the Hermes AI agent framework connected to Oktos's MCP server to register hosts, troubleshoot and enumerate internal networks. Hermes has appeared in other AI-assisted operations, including the [Silent Lynx espionage case built on a Hermes agent](/experimental/silent-lynx-hermes-ai-agent-tajikistan-espionage/).

### More than 60 sites, early December

A second open directory, at 91.223.82[.]186:8899, was tied to a campaign that compromised more than 60 e-commerce and gambling websites. ASP.NET downloader pages named go.aspx and go3.aspx fetched both Oktos and VShell agents. VShell is a separate remote access tool; seeing the two together suggests the operator kept a second implant as backup, though SOCRadar does not state the reason.

<figure>
  <img src="/assets/images/experimental/oktos-c2-framework-socradar-attacks-attack-chain.svg" alt="Six-step chain from web server foothold to ASP.NET downloader, Oktos agent, beacon, in-memory BOFs and AI control." width="1200" height="675" loading="lazy">
  <figcaption>The AI layer sits at the end of the chain: Oktos automates what happens after access, not the break-in. Data: SOCRadar.</figcaption>
</figure>

### An earlier sighting: BOSSAI

Oktos was not completely unknown before this report. Acronis TRU's 4 November 2026 analysis of [BOSSAI, the AI attack mesh run by one operator](/experimental/bossai-ai-attack-mesh-one-hacker-12-agents/) lists an Oktos post-exploitation server on port 8443 of the operator's main node, alongside HexStrike AI and a Kali MCP server. That report mentions Oktos only in passing. SOCRadar's report is the first, as far as we could find, to analyse the tool and tie it to specific campaigns.

## Who is affected?

Two groups should pay attention. Organisations running internet-facing IIS and ASP.NET applications, especially e-commerce, gambling and payment businesses, match the victims SOCRadar describes. Anyone who has seen VShell activity should also look for Oktos, since the December campaign staged both.

To check exposure:

- Search web roots on IIS servers for unexpected .aspx files, particularly small downloader pages like go.aspx.
- Review outbound connections from web servers to the IP addresses SOCRadar published.
- Hunt for the HTTP patterns in the detection section below in proxy and firewall logs from the last three months.

## How to detect Oktos

The good news for defenders: default Oktos deployments leave clear marks, and SOCRadar published them.

### Network traffic from the default HTTP profile

| Stage | What to look for |
|---|---|
| Registration | HTTP POST with JSON keys "session" and "block" to /v1/init, /auth or /login |
| Beaconing | Referer of https://www.google.com/ and the victim hostname in a Cookie named SESSID |
| Beacon URIs | /v1/status, /favicon.ico, /static/logo.png or /jquery-3.3.1.min.js with "_=" and "cb=" parameters |
| Output upload | HTTP POST with a JSON "data" key to /upload, /submit.php or /v1/data |

A web server that requests a jQuery file from an unknown host every few seconds, with the server's own hostname in a cookie, deserves a closer look. Operators can change all of this, so treat it as a detection for lazy deployments, not a guarantee.

### Teamserver fingerprints

SOCRadar released Athar fingerprint rules for internet-facing teamservers: the page title "Oktos · Adaptive Offensive Intelligence." and a favicon MurmurHash3 value of 128846438. Threat intelligence teams can use these to find and block new Oktos servers before they are used against them.

### Host behaviour

On Windows, watch for in-memory execution with few child processes, AMSI and ETW tampering, certutil or bitsadmin downloading executables, and DLL side-loading next to signed binaries. On IIS hosts, new .aspx files followed by outbound HTTP from w3wp.exe are a strong lead.

### Indicators and ATT&CK

SOCRadar's published indicators include the staging hosts 178.16.52[.]239, 91.223.82[.]186 and 91.223.82[.]229 (VShell), plus SHA-256 hashes for go.aspx, go3.aspx and the Windows, Linux and VShell agents. Get the full list from the report rather than copying it piecemeal. The only ATT&CK technique SOCRadar tags is T1588.002 (Obtain Capabilities: Tool). Our own reading of the described behaviour also points to T1071.001 (web protocol C2) and T1102 (web service C2) for the cloud storage channels, but that mapping is ours, not SOCRadar's.

<figure>
  <img src="/assets/images/experimental/oktos-c2-framework-socradar-attacks-downloads.svg" alt="Bar chart of Oktos teamserver downloads on GitHub: 204 for release 0.2.0 and 665 for 0.3.0." width="1200" height="675" loading="lazy">
  <figcaption>Fewer than 900 public downloads: a niche tool, which makes each exposed server more telling. Data: GitHub API.</figcaption>
</figure>

## How to defend against Oktos

1. **Block the published indicators** at the firewall and proxy, and search 90 days of logs for past contact.
2. **Hunt the default HTTP profile** described above in web proxy logs, focusing on servers rather than user workstations.
3. **Audit IIS web roots** for new or unexplained .aspx files and review who can write to them.
4. **Restrict outbound traffic from web servers.** Most never need to reach arbitrary internet hosts, Redis instances or cloud storage buckets they do not own.
5. **Alert on AMSI and ETW tampering** and on certutil or bitsadmin fetching remote files.
6. **Add the Athar teamserver fingerprints** to your threat intelligence platform so new Oktos servers are flagged as they appear.
7. **Train staff on ClickFix lures**, since Oktos one-liners are built to be pasted into a Run box or terminal.

## How does Oktos compare with other offensive frameworks?

SOCRadar places Oktos in a family it calls agentic offensive frameworks, and draws a useful line between them. Our earlier piece on [the agentic offensive frameworks CISA named](/experimental/agentic-offensive-frameworks-cisa-alert/) covers several of these.

| Tool | Where it works | AI role, per SOCRadar | Seen with Oktos |
|---|---|---|---|
| Oktos | Inside out: after a foothold | Assistant, orchestration, MCP server | n/a |
| ARTEX | Outside in: finding and exploiting targets | Autonomous agents | No |
| Cairn | Outside in | Autonomous agents | No |
| Hermes | Agent framework, not a C2 | Drove Oktos through MCP | Yes, September |
| VShell | Remote access tool | None stated | Yes, December |

The practical point: tools like ARTEX get attackers in, and tools like Oktos make the post-break-in work faster. Defenders who only watch the perimeter will miss the second half.

## It is not magic

Oktos is not a breakthrough. Its developer calls it unstable, the 0.3.0 release notes admit the rebuilt attack orchestration page is still hard to use, and the release had been downloaded 665 times by 17 December. Several of its core ideas come from older C2 frameworks, such as the BOF execution model and Cobalt Strike plugin support.

Its weak operational security also helps defenders. Most exposed servers kept the default port, the stock profile uses fixed URIs and cookies, and both campaigns were found through open directories the operators left browsable. The AI layer speeds up routine work but does not replace the initial access, which in the December case meant already-compromised web servers.

## Open questions

- **The original report.** SOCRadar's own page blocked our requests, so this article relies on the full repost on Malware News and Mallory's summary of the same report.
- **Version dates.** SOCRadar refers to 0.3.0 binaries released in late July 2026. The GitHub API shows the repository created on 26 July but release 0.3.0 published on 17 October. The difference is unexplained.
- **Who the operators are.** SOCRadar calls the September actor Chinese-speaking and names no group. Nothing in the report suggests the developer is involved in the attacks.
- **Victims and impact.** The payment gateways and the 60+ websites are not named, and the report does not say what data was taken.
- **Paid features.** Whether the attackers used the public build or the stronger evasion offered to paying community members is not known.

## The bottom line

Oktos shows how fast an AI-written red team C2 can move from a GitHub release to criminal use: about two months. Its defaults are noisy, so defenders who hunt the published HTTP patterns, lock down outbound traffic from web servers and watch IIS web roots can catch it. The bigger lesson is that "for authorised use only" in a README stops nobody.

## Sources

- SOCRadar Threat Research Unit, Oktos: An Agentic C2 Framework for Post-Exploitation, 16 December 2026, original at [socradar.io](https://socradar.io/blog/oktos-agentic-c2-framework/), read via the full repost on [Malware News](https://malware.news/t/oktos-an-agentic-c2-framework-for-post-exploitation/128356)
- Mallory, [Oktos AI-Driven C2 Framework Linked to Attacks on Payment and E-Commerce Sites](https://mallory.ai/stories/01a27efa-781f-7ba5-84a6-b8e20d56eec3), 16 December 2026
- GitHub, [1y0n/oktos](https://github.com/1y0n/oktos) README, releases and repository data via the GitHub API, read on 17 December 2026
- Acronis TRU, [BOSSAI: Inside the AI attack mesh that targeted Taiwan's emergency services](https://www.acronis.com/en/tru/posts/bossai-inside-the-ai-attack-mesh-that-targeted-taiwans-emergency-services/), 4 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
