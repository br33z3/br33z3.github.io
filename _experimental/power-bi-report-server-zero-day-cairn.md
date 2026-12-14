---
title: "Power BI Report Server Zero-Day: Cairn AI Hit 50+ Orgs"
short_title: "Power BI zero-day"
description: "A Power BI Report Server zero-day leaked the ASP.NET machine key to a Cairn AI agent in a campaign against 50+ organisations. No CVE or fix yet. What to check."
date: 2026-12-15
order: 403
image: /assets/images/experimental/power-bi-report-server-zero-day-cairn.png
image_alt: "Power BI Report Server zero-day exploited by a Cairn AI agent in a China-nexus campaign"
tags: [Power BI Report Server, zero-day, Cairn, offensive AI, ViewState, Zscaler, threat intelligence]
tldr:
  - "Zscaler ThreatLabz reported on 9 December 2026 that an unidentified Chinese-speaking actor ran the open-source Cairn agent framework against more than 50 organisations, mostly in Taiwan and Southeast Asia, from September to November 2026."
  - "In one intrusion the agent found a Power BI Report Server zero-day that leaked the ASP.NET machine key, then forged a ViewState payload to run code. The attacker already held admin credentials."
  - "There is no CVE, no list of affected versions and no confirmed fix. Microsoft told VentureBeat on 11 December it had no comment to share."
  - "Most of the six documented break-ins used ordinary flaws: self-registered accounts, missing authorisation checks, an exposed Supabase admin API and an old login exploit."
faq:
  - q: "What is the Power BI Report Server zero-day?"
    a: "It is an unpatched flaw in Microsoft Power BI Report Server, described by Zscaler ThreatLabz on 9 December 2026, that leaked the server's ASP.NET machine key. With that key, an AI agent forged a signed ViewState payload and gained remote code execution."
  - q: "Is there a CVE for the Power BI Report Server zero-day?"
    a: "Not as of 15 December 2026. Zscaler names no CVE and no affected versions, and Microsoft told VentureBeat it had no comment to share. Zscaler says it reported the flaw to Microsoft."
  - q: "Does the Power BI Report Server flaw need authentication?"
    a: "In the case Zscaler describes, the attacker already had administrator credentials obtained by other means. Whether the flaw works without admin rights has not been answered publicly."
  - q: "Who was behind the Cairn campaign?"
    a: "Zscaler attributes it with high confidence to a Chinese-speaking threat actor but does not tie it to a known group. It notes tooling overlap with UNC5174, which also uses SNOWLIGHT and VSHELL, and says those tools are not exclusive to that group."
  - q: "What is Cairn?"
    a: "Cairn is an open-source agent framework published on GitHub as oritera/Cairn under the AGPL-3.0 licence. An operator sets a starting point and a goal, and coding agents work through a shared blackboard of facts and intents until the goal is reached."
  - q: "What is DeepSeek-Flash-Cyber?"
    a: "It is the model Zscaler says the attacker configured Cairn to use, reached through the official DeepSeek API. Zscaler says the model was not publicly available when it wrote its report. DeepSeek did not respond to VentureBeat."
  - q: "Is rotating the machine key enough after a ViewState attack?"
    a: "No. Microsoft's February 2025 guidance says key rotation does not remove backdoors or persistence an attacker may already have planted, and that exploited web-facing servers should be investigated and strongly considered for rebuild."
  - q: "How do I check my Power BI Report Server for compromise?"
    a: "Find every instance and remove unneeded internet exposure, audit access to RSReportServer.config, review admin sign-ins since September 2026 with Windows events 4624 and 4625, and hunt the Zscaler indicators, including 170.205.30[.]211 and asdqwe.faoiai68[.]xyz."
---

An AI agent was handed administrator access to a Microsoft Power BI Report Server and told to get code execution. It found a flaw nobody had reported, pulled out the server's cryptographic key and forged its way in. Microsoft has not confirmed the bug, there is no CVE, and nobody knows which versions are affected.

In short: the Power BI Report Server zero-day is an unpatched flaw that leaked the ASP.NET machine key, which a Cairn AI agent then used to forge a ViewState payload and run code. Zscaler ThreatLabz first reported it on 9 December 2026, in a report by Sudeep Singh on an unidentified Chinese-speaking actor that targeted more than 50 organisations between September and November 2026. VentureBeat followed on 11 December with Microsoft's no-comment.

This article explains what the zero-day is, how the wider campaign worked, who is exposed, and what Power BI Report Server admins should do before a patch exists.

* TOC
{:toc}

## What is the Power BI Report Server zero-day?

It is a vulnerability in Microsoft Power BI Report Server (PBIRS) that disclosed the server's ASP.NET machine key during an attack, according to Zscaler. Power BI Report Server is Microsoft's on-premises server for hosting Power BI and paginated reports, and VentureBeat cites a Microsoft FAQ saying it becomes the default on-premises reporting product for SQL Server starting with SQL Server 2025.

Zscaler gives only a short description. The attacker already held admin credentials obtained another way. While the Cairn agent explored the server, it found the key leak, and then forged a `__VIEWSTATE` payload to obtain remote code execution (RCE).

<figure>
  <img src="/assets/images/experimental/power-bi-report-server-zero-day-cairn-attack-chain.svg" alt="Five-step chain from admin login to a leaked machine key, forged ViewState and code execution." width="1200" height="675" loading="lazy">
  <figcaption>The zero-day only turned admin access into code execution; the credentials came first. Data: Zscaler ThreatLabz.</figcaption>
</figure>

### What are ViewState and the machine key?

ViewState is a hidden form field that ASP.NET Web Forms pages use to keep page state between requests. The machine key is the secret the server uses to sign, and optionally encrypt, that field so it cannot be tampered with.

Microsoft Threat Intelligence explained the risk in February 2025: anyone who knows the key can craft a malicious ViewState, and the server will accept it and load the attacker's code into the IIS worker process. At that time Microsoft said it had found more than 3,000 machine keys published online, and described an unattributed actor using one of them in December 2024 to load the Godzilla post-exploitation framework.

The difference this time is where the key came from. In 2025 attackers copied keys from public code. Here, per Zscaler, an agent pulled the key out of a live server through a bug.

### What is still missing from the disclosure?

Almost everything a patch manager needs. Zscaler's report gives no CVE, no affected versions and no mitigation specific to the flaw. Zscaler told VentureBeat it reported the flaw to Microsoft but is limited in what it can share. Microsoft's media team said it had no comment to share at this time.

## Who ran the campaign, and what is Cairn?

Zscaler attributes the activity with high confidence to an unidentified Chinese-speaking threat actor. It bases that on heavy use of Simplified Chinese in prompts, the use of the Chinese search engine FOFA, custom tooling and the concentration of targets in East and Southeast Asia. It does not tie the actor to a known intrusion set.

### The UNC5174 overlap

Zscaler notes overlap with UNC5174, which also uses the SNOWLIGHT dropper and the VSHELL implant, but says those tools may not be exclusive to that group. Mandiant described UNC5174 in March 2024 as an access broker it assesses with moderate confidence operates from China, with signs of contracting for China's Ministry of State Security. Sysdig documented UNC5174's SNOWLIGHT-to-VShell chain in April 2025.

SNOWLIGHT is a Linux downloader that fetches a second stage and runs it in memory. VShell is a remote access trojan popular with Chinese-speaking criminals, which Sysdig observed talking to its server over WebSockets.

### The Cairn framework

[Cairn](https://github.com/oritera/Cairn) is an open-source agent framework by the developer oritera, published as `oritera/Cairn` under AGPL-3.0. Its latest tagged release is v0.2.1 from May 2026, and the repository had 7,337 stars and 1,768 forks on 15 December 2026, per the GitHub API.

Cairn takes an origin and a goal, and coding agents work through a shared "blackboard" of facts and intents until they reach it. The operator can inject hints mid-run. Zscaler says it had full logs of the intents, facts and hints for each operation.

In this campaign, Zscaler says Cairn ran with Claude Code as its harness and a model called DeepSeek-Flash-Cyber, reached through the official DeepSeek API. Zscaler says the model was not publicly available when it wrote the report. DeepSeek did not respond to VentureBeat.

<figure>
  <img src="/assets/images/experimental/power-bi-report-server-zero-day-cairn-toolchain.svg" alt="Six layers from the human operator through Cairn, Claude Code and DeepSeek to SNOWLIGHT and VSHELL." width="1200" height="675" loading="lazy">
  <figcaption>The agents did the probing; classic Chinese-language malware was the fallback for staying in. Data: Zscaler ThreatLabz.</figcaption>
</figure>

For background on the framework, see our earlier pieces on [the Cairn agents that found a MONAI Label zero-day](/experimental/cairn-ai-agents-found-a-zero-day/) and [the Cairn attack Perplexity fought off](/experimental/perplexity-cairn-attack-amazon-bedrock/).

## How did the attack work, step by step?

Zscaler documents six intrusions in detail, plus research on another AI tool. Each began with reconnaissance through FOFA and certificate, favicon-hash and IP pivots to find servers hiding behind Cloudflare.

### The six documented intrusions

| Target | Way in | Result |
|---|---|---|
| Semiconductor maker, East Asia | Unauthenticated file read exposed an unchecked upload route | Web shell, RCE |
| Ministry of Home Affairs, Southeast Asia | Self-registered account, broken access control in an admin API | PHP web shell, RCE as SYSTEM |
| Government personnel system, East Asia | Years-old login exploit, unprotected role-grant endpoint | Admin, SQL injection, database access |
| Immigration application system | API key could create users; Firestore writable by any signed-in user | Admin, private applications read |
| Power BI Report Server | Admin credentials plus the zero-day key leak | Forged ViewState, RCE |
| Telecom HR portal | Self-registered account, open Supabase Studio admin API | SQL as supabase_admin, RCE via COPY TO PROGRAM |

Source: Zscaler ThreatLabz. i10x News counted only one of the six, the Power BI case, as labelled a zero-day by Zscaler. Zscaler itself says "at least one" exploited flaw was a zero-day.

### Targeting the targeter: ARTEX

Zscaler also says the actor told Cairn to find a pre-authentication RCE in ARTEX v0.3.15, another open-source AI attack framework. The agent was given the source code, a local copy and two public instances whose owners are unknown. Our coverage of [the CISA alert on agentic offensive frameworks](/experimental/agentic-offensive-frameworks-cisa-alert/) explains where ARTEX and Cairn sit in that group.

### The operator's rules of engagement

The prompts Zscaler read show an operator trying to stay quiet:

- At most 2 requests per second per host.
- No password spraying or brute force, and at most three default-credential attempts per account.
- No destructive writes, and no password-reset flows that send real email.
- After 45 minutes without progress, drop the target and pick a new one from FOFA.
- Skip Cloudflare-only hosts with no discoverable origin.
- Only RCE counted as success. Read-only access, IDOR and database dumps did not.

<figure>
  <img src="/assets/images/experimental/power-bi-report-server-zero-day-cairn-numbers.svg" alt="Four figures: 50+ organisations, one named zero-day, two requests per second, 45 minutes." width="1200" height="675" loading="lazy">
  <figcaption>The agent was told to be slow and patient per host, and fast at moving on. Data: Zscaler ThreatLabz.</figcaption>
</figure>

### The crypto side job

Later prompts turned to cryptocurrency platforms with their own token, real liquidity and a self-built login or API. The stated goal was 200,000 USDT. After a first shell, the agent was told to hunt for private keys and mnemonic phrases in `.env` files, configs, databases and wallet services, and to skip the top 20 exchanges.

### Tools built on the side

Zscaler also describes the actor's separate development workspace, which used a DeepSeek harness. It produced a custom Mimikatz build altered to avoid a Windows Defender signature, a DLL side-loading builder called Shellcode Loader Pro Generator v1.9.1, AI-assisted phishing kits including a lure about the Philippines Department of Foreign Affairs, and an IMEI-based phone tracking dashboard.

## Who is affected?

Directly, the more than 50 organisations Zscaler says were targeted, mainly government bodies, cryptocurrency firms and companies in Taiwan and Southeast Asia, with reconnaissance later reaching organisations worldwide. Zscaler did not say how many were compromised.

For the zero-day, any organisation running Power BI Report Server should treat itself as potentially exposed until Microsoft says otherwise. VentureBeat notes it remains unclear whether the latest update fixes the flaw.

### How to check your exposure

1. List every PBIRS instance, including those added during SQL Server 2025 migrations.
2. Check which are reachable from the internet.
3. Note which accounts hold administrator rights, since the known attack needed them.
4. Record the current build against Microsoft's change log, knowing a current build is not confirmed safe.

## How do you detect it?

There is no signature for the zero-day itself. Detection has to focus on the steps around it.

### Log sources and behaviours

- **Config file access.** VentureBeat and i10x point to `RSReportServer.config`, which holds the machine key for custom forms authentication. Microsoft's 2025 guidance is to audit object access on key-bearing config files and watch Windows Security Event ID 4663 for any account other than the app pool identity, or any process other than `w3wp.exe`.
- **Admin sign-ins.** Review events 4624 and 4625 for PBIRS administrators since September 2026.
- **Worker process behaviour.** Microsoft Defender for Endpoint raises "IIS worker process loaded suspicious .NET assembly" for possible ViewState code injection.
- **Low and slow probing.** At two requests per second, the agent stays under most rate limits. Look for long sessions of API route enumeration and many new accounts from disposable email services such as mail.tm.

### Indicators and techniques Zscaler publishes

Zscaler lists three network indicators and two SHA-256 hashes. The network indicators are the Cairn server `170.205.30[.]211`, and `asdqwe.faoiai68[.]xyz` and `170.205.31[.]53` for SNOWLIGHT and VSHELL staging and C2. Zscaler detects the malware as `Shell.Downloader.Snowlight` and `Shell.Downloader.VShell`. Use [the original report](https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack) for the hashes.

Zscaler publishes no ATT&CK table. The behaviour it describes maps to familiar techniques such as exploiting a public-facing application, web shells, DLL side-loading and credential dumping.

## How do you mitigate it before a patch?

1. **Remove internet exposure.** Put every PBIRS instance behind a VPN or zero-trust access unless it truly needs to be public.
2. **Cut and review admin accounts.** The documented exploit started from admin credentials. Enforce MFA and remove stale admins.
3. **Lock down RSReportServer.config.** Restrict file permissions and enable access auditing.
4. **Hunt before you rotate.** Search for the Zscaler indicators and for signs of code execution by the report server process.
5. **Rotate the key, then go further if needed.** Microsoft's 2025 guidance says rotation will not remove backdoors; exploited servers should be investigated and strongly considered for rebuild from clean media.
6. **Fix the boring flaws.** Close self-registration where it is not needed, check authorisation on admin APIs, and never expose database admin consoles such as Supabase Studio.
7. **Watch for Microsoft's advisory** and patch as soon as a CVE and fix appear.

## How does this compare with earlier cases?

<figure>
  <img src="/assets/images/experimental/power-bi-report-server-zero-day-cairn-timeline.svg" alt="Timeline from Microsoft's 2025 machine key warning to Zscaler's December 2026 Cairn report." width="1200" height="675" loading="lazy">
  <figcaption>Machine keys went from copied out of public code in 2025 to extracted by an agent in 2026. Data: Microsoft, Zscaler, VentureBeat.</figcaption>
</figure>

| Case | Reported by | Zero-day | Agent stack | Outcome |
|---|---|---|---|---|
| Godzilla via public keys (Dec 2024) | Microsoft | No, key copied from public code | None reported | Code injection on IIS |
| MONAI Label (Sep 2026) | Amazon | Yes, path traversal | Cairn | Root shell |
| Perplexity (Oct to Nov 2026) | Perplexity | No | Cairn | Blocked at Perplexity, two others breached |
| This campaign (Sep to Nov 2026) | Zscaler | Yes, PBIRS key leak | Cairn, Claude Code, DeepSeek-Flash-Cyber | RCE at multiple organisations |

The pattern is consistent: Cairn agents grind through ordinary weaknesses at scale, and occasionally turn up a real zero-day along the way.

## It is not magic

The agent did not break into Power BI Report Server from nothing. It had admin credentials first. Five of the six documented break-ins used self-service accounts, missing authorisation, an old exploit or an exposed admin API. The operator also wrote careful rules and steered with hints. What the AI added was persistence and volume across many targets, not a new class of attack.

## What is still unknown?

- **The bug itself.** Its root cause, affected versions and whether it works without admin rights.
- **Microsoft's position.** No confirmation, CVE or fix as of 15 December 2026.
- **The victim count.** Zscaler said multiple organisations were compromised but declined to give a number.
- **The model.** How the attacker reached a DeepSeek model Zscaler says was not public.
- **The harnesses.** Zscaler mentions both Claude Code and a DeepSeek harness without fully explaining how they fit together.
- **The actor.** No link to a named group beyond tooling overlap.

## The bottom line

An AI agent turned stolen admin access into code execution on Power BI Report Server through a flaw Microsoft has not yet acknowledged. Until there is a CVE and a fix, take report servers off the internet, guard the admins and the config file, and hunt before you rotate keys. The bigger lesson from the other five intrusions is that the agents mostly won on basics.

## Sources

- [Zscaler ThreatLabz: China-Nexus Threat Actor Weaponizes Cairn In Large-Scale AI-Assisted Attack](https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack), 9 December 2026
- [VentureBeat: An AI agent exploited a Power BI Report Server zero-day, Zscaler says](https://venturebeat.com/security/an-ai-agent-exploited-a-power-bi-report-server-zero-day-zscaler-says-and-microsoft-hasnt-confirmed-a-fix), 11 December 2026
- [i10x News: Power BI Report Server Zero-Day Found by an AI Agent: No CVE Yet](https://i10x.ai/news/power-bi-report-server-zero-day-ai-agent-cairn-machine-key-no-cve-what-to-check), 12 December 2026
- [Microsoft Threat Intelligence: Code injection attacks using publicly disclosed ASP.NET machine keys](https://www.microsoft.com/en-us/security/blog/2025/02/06/code-injection-attacks-using-publicly-disclosed-asp-net-machine-keys/), 6 February 2025
- [Sysdig: UNC5174's evolution from SNOWLIGHT to VShell](https://www.sysdig.com/blog/unc5174-chinese-threat-actor-vshell), 15 April 2025
- [Mandiant: Initial Access Brokers Exploit F5 BIG-IP and ScreenConnect](https://cloud.google.com/blog/topics/threat-intelligence/initial-access-brokers-exploit-f5-screenconnect), 21 March 2024
- [GitHub: oritera/Cairn](https://github.com/oritera/Cairn)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
