---
title: "ClickFix EtherHiding Campaign Adds macOS: What Changed"
short_title: "ClickFix EtherHiding"
description: "A ClickFix EtherHiding campaign now serves Windows and macOS malware from blockchain contracts. Point Wild's 2 December report, the RtkAudioService stealer and defences."
date: 2026-12-04
order: 270
image: /assets/images/experimental/clickfix-etherhiding-campaign-macos-rtkaudioservice.png
image_alt: "ClickFix EtherHiding campaign delivering Windows and macOS malware from blockchain smart contracts"
tags: [ClickFix, EtherHiding, RtkAudioService, macOS malware, infostealer, BNB Smart Chain, threat intelligence]
tldr:
  - "On 2 December 2026, Point Wild's Lat61 team reported a ClickFix campaign that uses EtherHiding: hacked websites read their fake CAPTCHA lures from BNB Smart Chain testnet contracts, so the operator can change every infected site with one blockchain transaction."
  - "The Windows chain ends in RtkAudioService, an infostealer posing as a Realtek audio service that Point Wild says targets about 66 browsers, crypto wallets, Steam sessions and Cursor IDE tokens."
  - "What is new is the macOS branch: a LaunchAgent backdoor that reads its C2 address from a Polygon contract, shows a fake System Settings password prompt and checks in every two minutes."
  - "The Windows side is not brand new: Paul Newton documented RtkAudioService and one of the same contracts on 19 October 2026. Treat this as an expanding cluster and hunt for pasted PowerShell and odd LaunchAgents now."
faq:
  - q: "What is the ClickFix EtherHiding campaign?"
    a: "It is a malware campaign that injects a fake reCAPTCHA into hacked websites and tells visitors to paste a command into PowerShell or Terminal. The lure code is stored in smart contracts on the BNB Smart Chain testnet, a technique called EtherHiding. Point Wild described it on 2 December 2026."
  - q: "What is EtherHiding?"
    a: "EtherHiding is the practice of storing malicious code or configuration in a public blockchain smart contract and reading it from a script on a compromised website. Google Threat Intelligence described it in October 2025. Because the data lives on a blockchain, defenders cannot take it down, and the attacker can update it with a cheap transaction."
  - q: "What is RtkAudioService malware?"
    a: "RtkAudioService is a 32-bit Windows infostealer that disguises itself as a Realtek audio component. Point Wild says it targets about 66 browsers, crypto wallet data, Steam sessions and Cursor IDE tokens, and resolves its server through DNS-over-HTTPS. Paul Newton first documented a sample with that name on 19 October 2026."
  - q: "Does ClickFix affect Mac users?"
    a: "Yes. In this campaign macOS visitors are told to run a Terminal command that installs a LaunchAgent backdoor. It shows a fake System Settings password dialog and reads its server address from a Polygon smart contract, according to Point Wild."
  - q: "Which website was compromised in the ClickFix EtherHiding campaign?"
    a: "Point Wild's example is 4cprocessing[.]com, the site of a livestock processing business in Newcastle, Texas, running Joomla 4. The report says the loader is injected into legitimate sites in general, so it is unlikely to be the only one."
  - q: "How do I know if I ran a ClickFix command?"
    a: "On Windows, look for PowerShell launched by explorer.exe with Invoke-RestMethod piped to Invoke-Expression, and for 32-bit PowerShell from SysWOW64 reaching unknown domains. On macOS, look for new LaunchAgents with random names and osascript started from Terminal."
  - q: "Can blocking the malicious domains stop EtherHiding?"
    a: "Only partly. The lures and delivery addresses come from blockchain contracts the operator can update at any time, so blocked domains are replaced quickly. Blocking public blockchain RPC endpoints from ordinary user browsing, and stopping users from running pasted commands, is more durable."
  - q: "Is this campaign linked to UNC5142 or ClearFake?"
    a: "Point Wild does not attribute it. One owner wallet address it lists matches the deployer wallet that LindenSec reported in March 2026 for a ClickFix cluster LindenSec linked to UNC5142, but no source has publicly confirmed the two are the same operator."
---

A fake "I am not a robot" box on a Texas livestock processor's website was enough to infect both Windows PCs and Macs, and the attacker never needed to touch the site again to change what it served. The instructions for each visitor were stored on a public blockchain.

The ClickFix EtherHiding campaign is an active operation, documented by Point Wild's Lat61 Threat Intelligence team on 2 December 2026, that injects a fake reCAPTCHA into hacked websites and pulls its lures from BNB Smart Chain testnet smart contracts. Windows victims end up with an infostealer called RtkAudioService; macOS victims get a LaunchAgent backdoor that reads its control server from a Polygon contract. The Windows side builds on activity Paul Newton first documented on 19 October 2026; the new development in the 2 December report is the macOS chain and fresh delivery infrastructure, which security news sites picked up on 3 December.

* TOC
{:toc}

## What is the ClickFix EtherHiding campaign?

It is a website-compromise campaign that combines two known techniques. ClickFix is a social engineering trick in which a page tells the visitor to "verify" themselves by pasting a command into a system shell. EtherHiding is the practice of storing malicious code in a blockchain smart contract and reading it from a script on the hacked page.

Point Wild's report, written by Prathamesh Shingare and Kedar Shashikant Pandit, walks through one infected site, 4cprocessing[.]com. Point Wild describes it as a Joomla 4 site belonging to a livestock business in Newcastle, Texas. A fake Google reCAPTCHA overlay covers the real page and asks the visitor to run a command.

<figure>
  <img src="/assets/images/experimental/clickfix-etherhiding-campaign-macos-rtkaudioservice-key-numbers.svg" alt="Four key numbers from Point Wild's report on the ClickFix EtherHiding campaign targeting Windows and macOS." width="1200" height="675" loading="lazy">
  <figcaption>Two platforms, one blockchain-controlled lure system, and a stealer aimed at dozens of browsers. Data: Point Wild Lat61.</figcaption>
</figure>

### What is new on 2 December?

Earlier public write-ups of this cluster covered Windows only. Point Wild's report adds three things defenders had not seen documented together:

- a macOS branch with its own lure contract and a persistent backdoor;
- a Polygon smart contract that holds the macOS backdoor's C2 address;
- GitLab-hosted PowerShell and a new stealer C2 domain, build.ultranetqwm[.]cc.

## Background: where ClickFix and EtherHiding came from

Neither technique is new, and that matters for how you defend against them. They have both been around long enough to have mature detection guidance, yet they keep working.

### EtherHiding before this campaign

Google Threat Intelligence Group (GTIG) described EtherHiding in detail on 17 October 2025, in a report on a financially motivated actor it tracks as UNC5142. GTIG said the group used compromised WordPress sites and a JavaScript downloader called CLEARSHORT that queried contracts on BNB Smart Chain. As of June 2025, GTIG had found about 14,000 web pages with injected code consistent with UNC5142.

GTIG also explained why attackers like the method. A contract update cost between $0.25 and $1.50 in its examples, the traffic looks like ordinary blockchain reads, and nobody can take the data down.

### ClickFix before this campaign

ClickFix lures have been the most common initial access trick of the past two years. Our earlier piece on [ClickFix attacks in 2026 and the six new tricks attackers added](/experimental/clickfix-attacks-2026-new-variants-detection/) covers the wider trend. The core idea never changes: the browser cannot run code on the machine, so the page persuades a human to do it.

<figure>
  <img src="/assets/images/experimental/clickfix-etherhiding-campaign-macos-rtkaudioservice-timeline.svg" alt="Timeline of public reporting on this EtherHiding cluster from October 2025 to December 2026." width="1200" height="675" loading="lazy">
  <figcaption>The technique is a year old; the macOS chain in this cluster was first documented on 2 December 2026. Data: GTIG, LindenSec, Paul Newton, Point Wild.</figcaption>
</figure>

## How does the attack work?

The chain has a shared web stage and then splits by operating system. The description below follows Point Wild's report at a conceptual level; it leaves out anything that would help reproduce the attack.

### The web stage: lures read from the blockchain

The hacked page carries a single script tag holding base64-encoded JavaScript. It calls a read function on a BNB Smart Chain testnet contract (0xE75744C53eC0914fE9bE92847019D3d7122B6b77) through public RPC nodes, with several fallbacks. Point Wild's text mentions eight fallback nodes but a later section lists five.

A second script checks for headless browsers and reads the visitor's operating system. Windows visitors are routed to one lure contract and macOS visitors to another. The lure contracts return compressed data that the browser unpacks and runs.

The operator changes lures with ordinary contract transactions. Point Wild stresses the effect: one transaction updates every infected site at once. The page also carries a Yandex Metrika counter, which suggests the operator tracks visits.

### The Windows chain: from PowerShell to RtkAudioService

The fake CAPTCHA tells Windows users to open PowerShell through Windows + X, paste and press Enter. The pasted command downloads a script from a GitLab project and runs it in memory.

Point Wild describes five stages:

1. Stage 1 strips junk code and builds a per-machine URL on backbonedvariety[.]skin using the hardware UUID, then runs it in 32-bit PowerShell from SysWOW64.
2. Stage 2 is about 6 MB and 59,000 lines of PowerShell, decoded with a XOR key.
3. Stage 3 is an injector that resolves Windows APIs by hash and uses APC injection, a method that queues code to run in another process's thread, to load code into MicrosoftEdgeUpdate.exe, with rundll32.exe as a fallback.
4. Stage 4 is 337,709 bytes of compressed shellcode that unpacks a 731,648-byte executable.
5. Stage 5 is RtkAudioService, the infostealer.

<figure>
  <img src="/assets/images/experimental/clickfix-etherhiding-campaign-macos-rtkaudioservice-windows-chain.svg" alt="Six-step Windows attack chain from a hacked website to the RtkAudioService infostealer." width="1200" height="675" loading="lazy">
  <figcaption>Every step after the paste runs in memory or inside a trusted Microsoft process, which is why the paste is the best place to stop it. Data: Point Wild Lat61.</figcaption>
</figure>

### What is RtkAudioService?

RtkAudioService is a 32-bit Windows infostealer that poses as a Realtek audio component. Point Wild says it has no import table, uses 12 indirect system call stubs to avoid user-mode hooks, and resolves its C2 through DNS-over-HTTPS to Google and Cloudflare resolvers.

Its primary server is build.ultranetqwm[.]cc. If that fails, it reads a fallback address from a Telegraph page, which Point Wild says pointed to 212.87.222.10 on 24 November. It talks to its server through a custom TLS client built on Windows Schannel.

The target list is broad: about 66 browsers, Steam sessions, crypto wallet data and the Cursor IDE's local token store (state.vscdb). After the theft, Point Wild saw a second download of about 2.1 MB containing a DLL sideloading kit and a driver pair it says matches a vulnerable ASUS driver, plus injection into smartscreen.exe. A vulnerable signed driver is usually loaded to kill security tools; our article on [the GoddamnEDR killer and its 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/) explains that pattern.

### The macOS chain: a Polygon-controlled backdoor

Mac visitors are given a Terminal command that returns a base64-encoded osascript one-liner. It installs a LaunchAgent, a per-user macOS service that starts at login, named com.Apple.pmtclmnidslogzzw and set to run at load and stay alive.

The backdoor does not hard-code its server. It reads the address from a contract on Polygon, a separate blockchain, and Point Wild says that contract currently points to bigstake[.]club. The contract owner can redirect every infected Mac with one transaction.

Once running, the backdoor shows a fake System Settings dialog to capture the user's password, stores it in a hidden file, resets privacy permissions and checks in every two minutes.

<figure>
  <img src="/assets/images/experimental/clickfix-etherhiding-campaign-macos-rtkaudioservice-macos-chain.svg" alt="Four-step macOS chain from a pasted Terminal command to a LaunchAgent backdoor with a fake password prompt." width="1200" height="675" loading="lazy">
  <figcaption>On macOS the blockchain holds the C2 address itself, so blocking one domain only lasts until the next contract update. Data: Point Wild Lat61.</figcaption>
</figure>

## Is this the same campaign as earlier ClickFix reports?

Partly, and this is the detail most coverage skipped. On 19 October 2026, researcher Paul Newton published an analysis of a ClickFix wave across 16 hacked WordPress sites. It used EtherHiding, injected into MicrosoftEdgeUpdate.exe, used the same XOR key, and delivered a final payload whose original file name was RtkAudioService.exe.

Newton's indicator table already lists the contract 0xE75744C53eC0914fE9bE92847019D3d7122B6b77 as a loader for one sub-cluster. His samples were fetched from GitHub through jsDelivr and used different C2 domains (selectivewilled[.]cc and gorsefield[.]cc). Point Wild's samples come from GitLab and talk to ultranetqwm[.]cc.

The fair reading is one evolving operation, or closely related operators, that keeps the same tooling and rotates hosting. The macOS branch is the genuinely new part.

### The wallet that links it further back

Point Wild prints two different owner wallets for its lure contracts. One of them, 0xd71f4cdC84420d2bd07F50787B4F998b4c2d5290, is the same address LindenSec gave as the deployer of the contracts in a ClickFix case it analysed in March 2026. LindenSec linked that case to UNC5142. Point Wild itself makes no attribution, and the two wallet values in its report are not reconciled, so treat this as a lead, not a conclusion.

| | GTIG UNC5142 (Oct 2025) | Paul Newton (Oct 2026) | Point Wild (Dec 2026) |
|---|---|---|---|
| Hacked platform | WordPress | WordPress, 16 sites | Joomla and others |
| Lure storage | BNB Smart Chain | BNB testnet | BNB testnet |
| Payload hosting | Not compared here | GitHub via jsDelivr | GitLab |
| Windows payloads seen | Vidar, Lumma, RadThief (not formally attributed) | RtkAudioService | RtkAudioService |
| macOS payload | ATOMIC (not formally attributed) | Not reported | LaunchAgent backdoor |
| C2 control | Contracts for lures | Rotating .cc domains | Polygon contract for macOS |

For a different take on blockchain-hosted C2, see our breakdown of [Overlord RAT, which hides its C2 in Solana memos](/experimental/overlord-rat-solana-blockchain-c2-uat-12643/).

## Who is affected and how do you check exposure?

Anyone who visits an infected site and follows the instructions. The lure only accepts a human doing the work, so the risk sits with users who can open PowerShell or Terminal and who trust a CAPTCHA.

Developers are a notable target. Point Wild says the stealer looks for Cursor IDE tokens, which can give access to code and connected services. Check exposure in three places:

- **Web proxy and DNS logs:** visits to 4cprocessing[.]com, and lookups or connections to backbonedvariety[.]skin, ultranetqwm[.]cc, bigstake[.]club, 212.87.222.10 and 104.21.71.201.
- **Endpoint telemetry:** PowerShell started from explorer.exe with a web request piped into an expression, especially to gitlab.com raw URLs.
- **macOS hosts:** LaunchAgents under the user's Library folder whose names start with com.Apple followed by random letters.

Point Wild's report lists four SHA-256 hashes and the full indicator set; use the original report rather than copying values from news coverage.

## How do you detect the ClickFix EtherHiding campaign?

Point Wild does not publish a MITRE ATT&CK mapping. The behaviours it describes map cleanly to the following techniques, which is our mapping, not the vendor's.

| Behaviour | Log source | ATT&CK technique |
|---|---|---|
| User pastes and runs a command | EDR process tree, PowerShell 4104 logs | T1204.004 User Execution: Malicious Copy and Paste |
| PowerShell downloads and runs a script | Script block logging, proxy | T1059.001 PowerShell |
| Lures read from smart contracts | Proxy logs to blockchain RPC hosts | T1102 Web Service |
| Injection into MicrosoftEdgeUpdate.exe | EDR memory and thread events | T1055.004 Asynchronous Procedure Call |
| C2 over DNS-over-HTTPS | Proxy, TLS SNI to DoH resolvers from odd processes | T1071.004 DNS |
| Browser and wallet theft | File access to browser profiles | T1555.003 Credentials from Web Browsers |
| macOS LaunchAgent | Unified log, file creation in LaunchAgents | T1543.001 Launch Agent |
| Fake password dialog | osascript execution | T1056.002 GUI Input Capture |

### Windows signals worth alerting on

- explorer.exe spawning powershell.exe, followed by Invoke-RestMethod or Invoke-WebRequest and Invoke-Expression in the same command line.
- powershell.exe under SysWOW64 making outbound connections from a user session.
- MicrosoftEdgeUpdate.exe or smartscreen.exe making network connections to anything other than Microsoft infrastructure.
- Browsers or user processes calling public BNB or Polygon RPC endpoints on machines that have no reason to touch a blockchain.

### macOS signals worth alerting on

- osascript or bash launched by Terminal right after a browser was active, with base64 in the arguments.
- A new LaunchAgent with RunAtLoad and KeepAlive set and a name that imitates Apple.
- A password dialog drawn by osascript rather than by System Settings.

## How do you mitigate it?

1. **Stop the paste.** Restrict PowerShell for users who do not need it, consider disabling the Run dialog by policy where practical, and enable attack surface reduction rules for obfuscated scripts. On Macs, managed devices can restrict Terminal and script execution for non-technical users.
2. **Turn on PowerShell script block logging** and forward it to your SIEM so in-memory stages are visible.
3. **Block public blockchain RPC endpoints at the proxy** for ordinary user browsing. Most businesses do not need browsers reading BNB testnet or Polygon contracts.
4. **Rotate secrets after any suspected run.** Sign out browser sessions, rotate developer tokens including Cursor and Git credentials, and move crypto wallets.
5. **Block vulnerable drivers.** Enable Microsoft's vulnerable driver blocklist and memory integrity so the follow-up driver kit cannot disable security tools.
6. **Train for the specific lure.** No real CAPTCHA ever asks you to open PowerShell or Terminal. A one-line rule is easier to remember than a full awareness course.
7. **Website owners:** patch Joomla and WordPress, audit templates and the database for injected script tags with base64 data URIs, and check for calls to blockchain RPC hosts in page source.

## What is still unknown?

- **Scale.** Point Wild uses one compromised site as its worked example and gives no site or victim count.
- **Attribution.** No source names an actor for this cluster. The wallet overlap with LindenSec's March case is suggestive only.
- **Wallet discrepancy.** Point Wild's report gives two different owner wallet values without explaining which is correct.
- **Mitigation advice.** The report's own detection section mainly recommends a commercial product from Point Wild, so independent detection guidance has to come from elsewhere.
- **macOS payload capabilities.** The report describes the backdoor's behaviour but not everything it can run on command.

## The bottom line

The ClickFix EtherHiding campaign shows that blockchain-hosted lures have reached macOS. Because the operator controls the lures and the Mac C2 address through smart contracts, blocking domains only buys time. The durable defence is stopping users from pasting commands, logging what PowerShell and osascript do, and rotating every token on a machine that ran one.

## Sources

- [Point Wild Lat61: On-Chain and Out of Reach: ClickFix Campaign Delivers Windows and macOS Malware from the Blockchain](https://www.pointwild.com/threat-intelligence/on-chain-and-out-of-reach-clickfix-campaign-delivers-windows-and-macos-malware-from-the-blockchain/)
- [Paul Newton: From Win+X to EdgeUpdate, Unpacking a jsDelivr Hosted ClickFix Loader](https://newtonpaul.com/blog/werd19327-clickfix-edgeupdate-loader/)
- [LindenSec: Dissecting a Live ClickFix Attack: EtherHiding, WebDAV Abuse, and How ASR Saves the Day](https://www.lindensec.com/post/dissecting-a-live-clickfix-attack-etherhiding-webdav-abuse-and-how-asr-saves-the-day)
- [Google Threat Intelligence Group: UNC5142 Leverages EtherHiding to Distribute Malware](https://cloud.google.com/blog/topics/threat-intelligence/unc5142-etherhiding-distribute-malware)
- [The Hacker News: ThreatsDay Bulletin, 3 December 2026](https://thehackernews.com/2026/12/threatsday-ai-attacks-hit-100-firms-gpu.html)
- [The Daily Tech Feed: Fake reCAPTCHA Checks Leading to Stealthy Windows and Mac Malware](https://thedailytechfeed.com/fake-recaptcha-checks-leading-to-stealthy-windows-mac-malware/)
- [ZeroHour: ClickFix lures on hacked sites install Windows and Mac malware](https://zerohour.day/story/81e422793c00802f3181134e066b0514d3aadf4e)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
