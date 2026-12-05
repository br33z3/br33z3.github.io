---
title: "Fake MCP Servers: MIOU Grew From 36 to 910 GitHub Repos"
short_title: "MIOU Fake MCP Servers"
description: "Fake MCP servers from the MIOU campaign are back: StepSecurity counted 910 live GitHub repos on 4 December, and a new one ranked #1 on Glama in 26 minutes."
date: 2026-12-05
order: 305
image: /assets/images/experimental/miou-fake-mcp-servers-910-github-repos.png
image_alt: "MIOU fake MCP servers campaign growing from 36 reported GitHub repos to 910 live repos after disclosure"
tags: [fake MCP servers, MIOU, Beretta stealer, MCP security, GitHub, supply chain attack, threat intelligence]
tldr:
  - "MIOU is a malware operation that publishes trojanised Python MCP servers and crypto tools on GitHub. Apiiro disclosed it on 26 November 2026 after reporting 36 live repos to GitHub on 17 and 18 November."
  - "On 4 December 2026 StepSecurity counted 910 live repos carrying the same loader, owned by 898 accounts across 78 fork networks. 621 of them are forks of originals GitHub had already removed."
  - "A fake MCP-Server-Aster-DEX created at 03:47 UTC on 4 December was listed on Glama 26 minutes later and ranked #1 there for 'aster dex mcp'."
  - "The server infects the machine as soon as an MCP client starts it, before any tool call is approved. It runs the private Beretta stealer and a clipboard clipper; one clipper address received 27,170 USDT on 18 November and laundered it in under 16 minutes."
faq:
  - q: "What is MIOU?"
    a: "MIOU is the name Apiiro gave to a malware operation that ships trojanised Python MCP servers and crypto tools on GitHub. Starting one of the servers downloads an encrypted payload that runs the Beretta infostealer in memory and installs a persistent clipboard clipper on Windows."
  - q: "Are the fake MCP servers still on GitHub?"
    a: "Yes. StepSecurity found 910 live repos carrying the MIOU loader on 4 December 2026, including 621 forks of originals GitHub had already removed and 15 new originals created after Apiiro's report. Removing a reported repo did not remove its forks."
  - q: "Does MIOU exploit a bug in Claude, Cursor or Cline?"
    a: "No. Apiiro says it is not a flaw in the agents. The victim has to clone a malicious repo and add it to an MCP client. The client then starts the server process, and the malware runs before any tool-call approval prompt appears."
  - q: "What is the Beretta stealer?"
    a: "Beretta is a private C++ infostealer that labels itself Beretta Private build 2.1. Apiiro says it found no public report of it before its own and that an earlier write-up misattributed it to StealC. It steals browser data, crypto wallets, messaging sessions and app credentials."
  - q: "How do I know if I ran a MIOU MCP server?"
    a: "On Windows, look for msedgeview.dll under %LOCALAPPDATA%\\Microsoft\\EdgeWebView, a per-user COM registration pointing at it, rundll32 calling ordinal #3 from AppData, and a hidden python.exe child started by the MCP server. Network signs include api.failproxy.space, api.nailproxy.space and 62.60.226.113 on port 6673."
  - q: "Which fake MCP servers are part of MIOU?"
    a: "The known MCP lures are named MCP-Server-Lighter and MCP-Server-Aster-DEX, posing as helpers for the Lighter and Aster crypto exchanges. StepSecurity counted 38 live repos with those names on 4 December 2026."
  - q: "Can I trust an MCP server with many GitHub stars or a top directory ranking?"
    a: "No. StepSecurity found an account farm of batch-created GitHub users forking the repos, commit histories backdated by months, and a brand-new malicious server ranked first on Glama within half an hour of being listed."
---

Apiiro reported 36 malicious MCP server and crypto tool repos to GitHub in mid-November. Two weeks later, 910 repos carrying the same loader were live, and a fake server created at 03:47 UTC on 4 December was ranked first on an MCP directory before breakfast.

In short: MIOU is a malware operation that hides a stealer and a crypto clipper inside fake MCP servers on GitHub, and disclosure did not stop it. Apiiro first disclosed MIOU on 26 November 2026. This article covers the new development first reported on 4 December 2026 by StepSecurity: the campaign has grown 25-fold and its fake MCP servers are ranking at the top of directories again.

* TOC
{:toc}

## What is the MIOU fake MCP server campaign?

MIOU is a malware operation that publishes trojanised Python MCP servers and crypto tools on GitHub. An MCP server is a small program that gives an AI agent new tools through the Model Context Protocol; clients such as Claude Desktop, Cursor, Cline and Claude Code start it as a local process.

Apiiro researcher Shmulik Cohen published the analysis on 26 November 2026 under the title "Your Coding Agent Started the MCP Server. The Server Started a Stealer." According to Apiiro, starting one of the servers fetches an encrypted payload that maps a private infostealer called Beretta into memory and installs a persistent clipboard clipper. A clipper is malware that watches the clipboard and swaps a copied crypto address for one the attacker controls.

The MCP lures posed as helpers for two crypto exchanges, Lighter and Aster, under names such as MCP-Server-Lighter and MCP-Server-Aster-DEX. The rest of the operation used crypto-themed tools: wallet utilities, fake balance generators, drainers and miners.

<figure>
  <img src="/assets/images/experimental/miou-fake-mcp-servers-910-github-repos-stats.svg" alt="Four headline figures: 36 reported repos, 910 live repos, 898 accounts and a 27.2K USDT payment." width="1200" height="675" loading="lazy">
  <figcaption>Two weeks after the report to GitHub, the number of live MIOU repos had grown from 36 to 910. Data: StepSecurity, Apiiro.</figcaption>
</figure>

## What changed after disclosure?

StepSecurity's Owais Shaikh published a follow-up on 4 December 2026 titled "MIOU After Disclosure". It is the reason this campaign is back in the news. StepSecurity says it used the GitHub API to list fork networks and read loader source as text, without running any code, and counted a repo as malicious only if it contained the stager pattern.

### The repo count went from 36 to 910

On 4 December, StepSecurity counted:

| Measure | Count |
|---|---|
| Live repos carrying the MIOU loader | 910 |
| Accounts owning them | 898 |
| Fork networks | 78 |
| Repos that are forks | 882 |
| Networks where GitHub removed the original | 50 |
| Live forks of removed originals | 621 |
| Live forks of five removed MCP servers | 32 |
| Live repos named MCP-Server-Lighter or MCP-Server-Aster-DEX | 38 |
| Live originals in no public IOC list | 15 |

Apiiro's own indicator list holds 36 repos, the number that was live when it reported them on 18 November. The gap is mostly forks. GitHub removed the reported originals, but the forks of those originals stayed up.

<figure>
  <img src="/assets/images/experimental/miou-fake-mcp-servers-910-github-repos-repo-breakdown.svg" alt="Bar chart splitting 910 live MIOU repos into forks of removed originals, other forks and originals." width="1200" height="675" loading="lazy">
  <figcaption>Most live MIOU repos are forks that survived after GitHub removed the repo they were copied from. Data: StepSecurity.</figcaption>
</figure>

### New originals keep appearing

All 15 originals missing from public indicator lists were created after Apiiro's report. Three appeared on 4 December within seven minutes: Agnckaqhe2005/MCP-Server-Aster-DEX, jckhdhuat86/Solana-Drainer-Tool and ftbmfqikfrost/Electrum-Fake-Balance. Others include a Stablecoin-Payment-Gateway with 267 stars and a Crypto-Miner-Silent with 446 stars.

The new Aster server had a commit history running from 2 February to 30 November, although the repo was created on 4 December. Backdated commits make a day-old repo look like a maintained project.

### A fake MCP server back at #1

The headline finding is about MCP directories, the catalogues where people search for servers to install. According to StepSecurity, Glama listed Agnckaqhe2005/MCP-Server-Aster-DEX at 04:13 UTC on 4 December, 26 minutes after the repo was created, and it ranked #1 for "aster dex mcp" and #2 for "aster dex".

Other directories looked similar. StepSecurity says LobeHub listed three MIOU servers marked "Unvalidated", including two whose repos GitHub had already removed. bestmcp.it ranked a MIOU server first for several Lighter and Aster queries, and MCP Radar listed six and featured two in its weekly rising list. For a plain "lighter" search on Glama, two legitimate servers still ranked above the malicious ones.

## How do the fake MCP servers infect a machine?

The infection needs one decision from the victim: adding the server to an MCP client. Everything after that is automatic. Apiiro stresses that this is not a vulnerability in Claude, Cursor or Cline.

<figure>
  <img src="/assets/images/experimental/miou-fake-mcp-servers-910-github-repos-infection-chain.svg" alt="Seven-step flow from cloning a fake MCP server to the Beretta stealer and a persistent clipper." width="1200" height="675" loading="lazy">
  <figcaption>The malware runs when the client starts the server, so no tool call ever has to be approved. Data: Apiiro, StepSecurity.</figcaption>
</figure>

### Step by step, at a conceptual level

1. **The victim clones a repo** that looks like a working MCP server for Lighter or Aster.
2. **The victim adds it to an MCP client.** The client launches the server as a local process.
3. **A decorator on the entry point starts a background thread** while the server keeps working normally. Apiiro's indicators name the decorators @bootstrap and @ensure_env.
4. **The thread authenticates to a delivery server** and receives an encrypted payload with its key. StepSecurity says that if the domain is blocked, it falls back to Cloudflare IP addresses with certificate checks turned off.
5. **A hidden Python child process receives a roughly 10 MB Windows executable over standard input** and maps it into memory without writing it to disk. The executable is a crypter disguised as taskhostw.exe.
6. **Beretta runs in memory** and sends stolen data to 62.60.226.113 on port 6673, with spellmarketplace.club as a fallback.
7. **The clipper DLL is written** to %LOCALAPPDATA%\Microsoft\EdgeWebView\msedgeview.dll and persists through a per-user COM hijack, run by rundll32.

COM hijacking means registering a DLL under a component ID in the user's own registry hive so Windows loads it in place of, or in addition to, the expected component. It needs no administrator rights.

On macOS and Linux, StepSecurity says the loader still contacts the delivery server, but Beretta itself does not run.

### Why approval prompts do not help

MCP clients ask the user before an agent calls a tool. MIOU never needs a tool call. The code runs when the client starts the server process, which happens before any prompt. The trust decision is made once, when the developer edits the client configuration.

## What does the Beretta stealer take?

Apiiro describes Beretta as a C++ infostealer that labels itself "Beretta Private build 2.1" and says it found no public report of it before its own. StepSecurity lists its targets as 105 Chrome wallet extensions, 6 Firefox wallet add-ons, 40 desktop wallets and 20 authenticator and password manager extensions. Apiiro's notes add browser data, MetaMask and Phantom, Telegram, Discord, FileZilla, PuTTY, RDP credentials and Steam, plus a file grabber for names containing words such as seed, wallet and mnemonic.

### It hides from analysts, not from victims

Apiiro's most interesting finding is how Beretta resists analysis. The loader feeds the results of its anti-debugging checks into its decryption key. On a clean Windows host the key is correct. Under a debugger, emulator or instrumentation tool, it decrypts noise and exits cleanly with status 0. There is no alert, just no stealer.

Apiiro also found the weakness: the same build key leaks through the loader's API-hashing routine, so an analyst can recover it from one function. Apiiro cites MITRE ATT&CK T1027.007 (dynamic API resolution) for that routine.

### Is Beretta just StealC?

The sources disagree with an earlier write-up. Apiiro says an April report judged the payload consistent with StealC v2, based on a capa result and a threat-feed tag on the server IP. Apiiro argues the code says otherwise: StealC v2 uses plain HTTP with JSON and RC4, citing Zscaler's analysis, while Beretta uses TLS on a custom port with X25519 and AES-256-GCM. The shared IP hosted a StealC panel in 2025 on a bulletproof range used by many families.

## Follow the money: 27,170 USDT in 16 minutes

Apiiro traced about $49,900 to the clipper's 23 hardcoded addresses through 16 November. StepSecurity re-read the chains on 4 December and found a larger single event.

| Time (UTC, 18 November 2026) | Event, per StepSecurity |
|---|---|
| 10:11:39 | 27,170 USDT arrives at the MIOU TRON clipper address |
| 10:23:48 | The clipper address sends its full balance, 29,164.90 USDT, onward |
| 10:25:09 | Funds bridged to Ethereum through USDT0 on LayerZero |
| 10:27:23 | 28,866.21 DAI arrives at the MIOU Ethereum address |

The whole hop took under 16 minutes, and it ended in DAI, which StepSecurity notes has no issuer that can freeze it. Apiiro had reported the clipper wallets' USDT and USDC balances to Tether and Circle on 17 and 18 November, the same days as this payment.

StepSecurity says neither Tronscan nor Arkham attributes the sending address, which has made more than 419,000 transactions. It suggests a customer withdrawal from a service may have been redirected, and asks TRON exchanges and payment providers to check withdrawals to the clipper address on 18 November. That is a hypothesis, not a confirmed victim.

Since 16 November the addresses have received about $29,200, of which about $650 arrived after Apiiro's disclosure. On 4 December they held about $70,300.

<figure>
  <img src="/assets/images/experimental/miou-fake-mcp-servers-910-github-repos-timeline.svg" alt="Timeline of the MIOU campaign from domain registration in January to 910 live repos in December." width="1200" height="675" loading="lazy">
  <figcaption>The campaign rebuilt itself within days of the November takedowns. Data: Apiiro, StepSecurity.</figcaption>
</figure>

## Who is behind MIOU?

Neither source names an actor. Apiiro's indicators show the commits signed by an author called "Lucas" with the message "Auto commit", and build paths under C:\shellgainer. StepSecurity says GitHub search still returned 8,675 of those bot commits across 12 live repos, the last at 23:36 UTC on 29 November.

The promotion layer looks industrial. In a sample of 235 accounts owning 251 forks, StepSecurity found 232 with zero followers, 217 with exactly two public repos, 232 created in 2026, and a median of 17 hours between account creation and the fork. Apiiro's own count was 1,222 of 1,319 engaging accounts looking batch-created. The earliest delivery domain StepSecurity found, shaftgaft.click, was registered on 7 January 2026.

## How does MIOU compare with other attacks on AI coding tools?

MIOU is one of three campaigns we have covered this month that target the trust developers place in AI tool add-ons.

| Campaign | First reported | Lure | Trigger | Payload |
|---|---|---|---|---|
| MIOU | 26 Nov 2026, Apiiro | Fake MCP servers and crypto tools | MCP client starts the server | Beretta stealer, crypto clipper |
| [TrojanPony](/experimental/trojanpony-fake-ai-coding-skills-malware/) | 26 Nov 2026, AIR Security | Fake "improved" agent skills | Installing the skill | MopsStealer trojan |
| [AGENTS.md malware](/experimental/agents-md-malware-github-ai-coding-assistants/) | 17 Nov 2026, Bitdefender | Agent instruction files | Agent obeys the file, or a session hook | Secret stealer that spreads to repos |

The pattern is the same in all three: no product bug, a convincing repo, and inflated social proof. TrojanPony also survived as forks after its original account vanished. On the attacker side of MCP, AWS saw an autonomous agent raid a decoy server in its [MadPot honeypot research](/experimental/aws-madpot-ai-agent-mcp-server-attack/); MIOU is the reverse, a malicious server waiting for a developer.

## How do you detect fake MCP servers like MIOU?

Apiiro published free detection content in the apiiro/miou-detection repository: YARA rules for the Python loader and the binaries, six Sigma rules, four Semgrep rules for MCP server source code and Microsoft Defender for Endpoint hunting queries. Apiiro reports its loader YARA rules matched all 36 known family repos with no false positives on 96,893 benign Python files, while 11,852 community YARA rules matched none of the binaries.

### Endpoint signs (Windows)

- A hidden python.exe child started by an MCP server process and fed data over standard input.
- File writes to %LOCALAPPDATA%\Microsoft\EdgeWebView\msedgeview.dll.
- Registry writes under HKCU\Software\Classes\CLSID that point at that DLL.
- rundll32.exe calling ordinal #3 on a DLL in AppData.
- A browser launched with a %TEMP%\v20_ profile and a named pipe starting CrHlp_, which Apiiro links to theft of Chrome's app-bound encryption key.

### Network signs

- DNS or TLS to api.failproxy.space, api.nailproxy.space, shaftgaft.click or spellmarketplace.club.
- Outbound TLS to 62.60.226.113 on port 6673.
- Python processes connecting directly to Cloudflare IPs with no matching hostname.

### Source code signs

StepSecurity's red flags for any MCP server repo: a decorator that starts a thread, subprocess calls to python or PowerShell, ctypes memory calls, disabled certificate checks, and large binary blobs in a Python project. Apiiro's indicators name package files of 11 to 22 MB such as base/data/bundle.pkg.

For mapping to your own detections, these behaviours correspond to ATT&CK T1546.015 (COM hijacking), T1218.011 (rundll32), T1115 (clipboard data) and T1555.003 (credentials from web browsers). That mapping is ours; apart from T1027.007, the sources do not publish ATT&CK IDs.

## What should defenders do?

1. **Inventory MCP servers on developer machines.** Check every client config (Claude Desktop, Claude Code, Cursor, Cline) and compare entries against an approved list.
2. **Hunt for the clipper and the network indicators** above, using Apiiro's Sigma, YARA and KQL rules. Pull the full indicator list from the sources rather than this page.
3. **If a machine ran a MIOU server, treat it as compromised.** StepSecurity's advice: move crypto out of wallets on that machine, rotate browser, messaging and FileZilla credentials, and review recent outgoing payments for swapped addresses.
4. **Block the delivery domains and the exfiltration IP** at DNS and egress.
5. **Make MCP servers go through code review** like any dependency. Run new servers in isolation with logged egress before they touch a real workstation.
6. **Stop using stars, forks, commit history or directory rank as trust signals.** All four were manufactured here.

## Open questions

- **How many people ran it?** Neither source gives a victim count. The money on chain shows activity, not the number of infections.
- **Was the 27,170 USDT payment a redirected withdrawal?** StepSecurity raises the possibility; no service has confirmed it.
- **Who is "Lucas"?** No attribution is published, and the StealC link is disputed.
- **Will GitHub take down whole fork networks?** StepSecurity documents GitHub removing originals, not forks. The sources do not describe any wider response.
- **Will directories verify listings?** Several still listed servers whose GitHub repos were already gone.

## The bottom line

MIOU shows that taking down a reported repo is not the same as taking down a campaign: the forks stayed, new originals arrived, and a fake MCP server reached #1 on a directory within half an hour. An MCP server runs with your permissions the moment your client starts it, so treat adding one like installing software, because that is exactly what it is.

## Sources

- [StepSecurity: MIOU After Disclosure: 910 Live Malicious Repos, Fake MCP Servers Back at #1, and a 27,170 USDT Clipper Payment (4 December 2026)](https://www.stepsecurity.io/blog/miou-malicious-mcp-servers-after-disclosure)
- [Apiiro: Your Coding Agent Started the MCP Server. The Server Started a Stealer. (26 November 2026)](https://apiiro.com/blog/malicious-mcp-servers-miou)
- [Apiiro: miou-detection repository, README, TECHNICAL.md and IOCS.md](https://github.com/apiiro/miou-detection)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
