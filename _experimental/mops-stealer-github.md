---
title: "Mops Stealer: 3,560 Fake GitHub Repos Built in 22 Hours"
short_title: "Mops Stealer GitHub"
description: "Mops Stealer spread through at least 3,560 fake GitHub repos from 350+ dormant accounts. How the campaign worked, what it steals and how to detect it."
date: 2026-12-13
order: 389
image: /assets/images/experimental/mops-stealer-github.png
image_alt: "Mops Stealer GitHub campaign using thousands of fake repositories to deliver an infostealer"
tags: [Mops Stealer, infostealer, GitHub, malware, threat intelligence, Socket, supply chain]
tldr:
  - "Socket reported on 7 December 2026 that at least 3,560 malicious GitHub repositories across more than 350 accounts distributed Mops Stealer, a Windows infostealer."
  - "The accounts were registered in batches between June and September 2026, sat idle for a median of 66 days, then published 95% of the repos in one 22-hour window on 24 and 25 November."
  - "Lures posed as Roblox scripts, game cheats, cracked software, local AI tools and crypto bots, and delivered a password-protected ZIP (password 2026) with a Rust installer inside."
  - "The stealer targets browsers, 85 crypto wallet extensions, password managers, 2FA extensions, chat and gaming accounts, VPN logins and the .claude, .codex and .gemini folders."
faq:
  - q: "What is Mops Stealer?"
    a: "Mops Stealer is a Windows infostealer that Socket describes as relatively new. It works in stages: an installer stub, a loader that takes commands from a server, and downloaded plugins that do the actual stealing."
  - q: "How many GitHub repositories spread Mops Stealer?"
    a: "Socket counted at least 3,560 malicious repositories across more than 350 accounts, grouped into 220 lure families. More than 3,400 of the repos were forks of about 100 original lures, and Socket calls all its figures minimums."
  - q: "How was the Mops Stealer GitHub campaign delivered?"
    a: "Each fake repo had a GitHub Pages site that linked to a password-protected ZIP of about 5 MB. The page showed the password, 2026, and the archive held a setup EXE that the README told users to run as Administrator."
  - q: "What does Mops Stealer steal?"
    a: "According to Socket, it takes browser passwords and cookies, crypto wallets, password manager and 2FA extension data, Discord and Telegram sessions, gaming accounts, VPN and remote access credentials, and the full .claude, .codex and .gemini folders."
  - q: "Is Mops Stealer the same as TrojanPony?"
    a: "TrojanPony is the name AIR Security gave to a November 2026 campaign of fake AI coding skills. Socket says that campaign used the same infrastructure as Mops Stealer, so it is an earlier delivery method for the same malware family."
  - q: "How many people were infected by Mops Stealer?"
    a: "Nobody knows. GitHub counters showed at least 2,446 downloads of the archives Socket could see, but Socket says it cannot tell how many downloads turned into infections."
  - q: "Did GitHub remove the Mops Stealer repositories?"
    a: "GitHub was removing content while Socket scanned. By the end of the scan it had removed 112 repos and more than 150 accounts, and Socket reports the campaign accounts were later deleted and the ZIPs stopped downloading."
  - q: "How can I tell if a GitHub repository is fake?"
    a: "Stars, forks and recent commits are not proof. Warning signs from this campaign are young accounts with name-plus-digits handles, hourly trivial commits, a GitHub Pages download page and an archive that needs a password."
---

Somebody registered hundreds of GitHub accounts over the summer, left them untouched for two months, and then used them to publish more than 3,500 malware repositories in less than a day. Every one of them led to the same Windows infostealer.

Mops Stealer is a Windows infostealer that a single operation pushed through at least 3,560 fake GitHub repositories from more than 350 accounts, according to Socket researcher Brian Baskin, who first reported the campaign on 7 December 2026. The repos posed as game cheats, cracked software, local AI tools and crypto bots, and the malware steals browser passwords, crypto wallets, chat sessions and even the folders of AI coding assistants such as Claude, Codex and Gemini.

The malware family itself is not brand new. Socket links it to earlier waves reported in September and November 2026, including the fake AI coding skills we covered in [TrojanPony: 487 Repos Hide Malware in Fake AI Skills](/experimental/trojanpony-fake-ai-coding-skills-malware/). What is new, and what this article covers, is the scale and the patience of the GitHub flood disclosed on 7 December.

* TOC
{:toc}

## What is Mops Stealer?

Mops Stealer is an information stealer for Windows: malware built to copy saved passwords, cookies, wallets and session tokens from a PC and send them to the attacker. Socket calls it a relatively new family.

It runs in three stages. A small installer, called a stub, unpacks a loader. The loader contains no stealing code at all; it acts as a remote controller that waits for commands and downloads plugins, and the plugins do the theft. Splitting the work this way keeps the first file on disk small and lets the operator change what is stolen without rebuilding the installer.

### Is Mops Stealer the same as TrojanPony?

Not exactly. TrojanPony is the name AIR Security gave on 26 November 2026 to a campaign of trojanised AI coding-agent skills. Socket says that campaign used the same infrastructure, so TrojanPony is a delivery campaign and Mops Stealer is the malware. Socket also cites two earlier sightings: a September variant analysed by researcher f4n6 that arrived as a fake libcurl.dll, and an early-November version profiled by STEALINT that started with a PowerShell script.

In Help Net Security's coverage, Baskin summed up the pattern: the malware keeps changing its wrapper and its command servers, and Socket expects the operators to return with new accounts and lures.

## How big was the Mops Stealer GitHub campaign?

Big, and Socket's numbers are minimums. They come from one scan that ran on 24 and 25 November and only counted what GitHub still served at the time.

<figure>
  <img src="/assets/images/experimental/mops-stealer-github-campaign-stats.svg" alt="Four headline figures from Socket's analysis of the Mops Stealer GitHub campaign" width="1200" height="675" loading="lazy">
  <figcaption>Thousands of repos and hundreds of accounts, but only 2,446 counted downloads: the campaign bet on volume. Data: Socket.</figcaption>
</figure>

| Measure | Socket's figure |
|---|---|
| Malicious repositories | at least 3,560 |
| Accounts | more than 350 (361 collected in the scan) |
| Lure families | 220 |
| Forks among the repos | more than 3,400, of about 100 original lures |
| Unique ZIP archives seen | 104, all carrying the same installer |
| Counted downloads | at least 2,446 |
| Stars on a source repo | 75 on average within a day, up to 206 |

The download figure is the one to read carefully. Socket counted downloads only for archives it could see, and those had been public for a day or less. It says there is no way to know how many downloads turned into infections.

## How did the attackers prepare the accounts?

This is the part of the story that sets the campaign apart: the operators invested months before they spent a single account.

### Registration in batches

Of the roughly 200 accounts Socket could date, nearly all were created between June and September 2026, in clear batches: about 40 between 30 June and 5 July, 13 on 30 and 31 August, and 126 between 17 and 21 September. The handles followed one pattern, a first name or surname plus digits, and had almost no followers.

### A long sleep

The accounts then sat idle for a median of 66 days before posting their first lure. An account that has existed for two months looks less suspicious to a casual visitor, and to some automated checks, than one created that morning.

### Four older accounts

Four accounts registered between 2020 and 2024 started hosting lures within two hours of each other on 25 November. At least two had earlier personal projects, so Socket believes they were probably taken over. It did not name them.

<figure>
  <img src="/assets/images/experimental/mops-stealer-github-campaign-timeline.svg" alt="Timeline from account registration in June 2026 to Socket's report on 7 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The setup took months; the flood took less than a day. Data: Socket, times in UTC.</figcaption>
</figure>

## What happened on 24 and 25 November?

The first confirmed lure, a repo named blox-fruits-script-keyless-2026, was created on 24 November at 08:56 UTC, and its release ZIPs appeared that evening. At 19:07 UTC the accounts started forking each other's lures.

From there the pace was extreme. Socket counted a peak of 162 forks in a single minute, and one wave in which 65 accounts made 77 forks of a German ComfyUI lure in 55 seconds. About 95% of all malicious repos were created in one 22-hour window that ended at 18:23 UTC on 25 November. A typical account forked ten different lures.

### How the repos faked legitimacy

A fork is a copy of a repository under another account; on GitHub, a high fork count usually signals a popular project. The campaign manufactured every signal people use to judge a repo:

- **Stars and forks.** Most recorded star events came from the campaign's own accounts.
- **Activity.** Each lure ran a GitHub Actions workflow every hour that committed trivial changes with messages like "refresh fix", so the repo always looked recently maintained.
- **Camouflage.** About 200 accounts also forked roughly 3,000 legitimate open-source projects, so their profiles looked like normal developers.
- **Polish.** READMEs carried detailed feature tables full of generic technical text, and each lure had its own GitHub Pages site.

Template reuse gave the operation away. Socket found 111 sites across 46 lure families that still contained file names from an older Roblox executor lure called Nezur.

## What did the lures pretend to be?

The repos targeted people who already expect to download unofficial software, often to a gaming PC with weak controls. Socket grouped them into a few families:

| Lure type | Example repo names from Socket |
|---|---|
| Roblox scripts and executors | blox-fruits-script-keyless-2026, 99-nights-in-the-forest-script-2026 |
| Game cheats and mods | cs2-cheat-external-esp-triggerbot-v2, fortnite-hwid-spoofer-eac-battleye-cleaner |
| Cracked software | adobe-acrobat-pro-2026-x64-suite, autocad-2027-revit-bim-arquitectura-suite-es |
| Local AI tools | comfyui-0-46-flux-local-ai-generator-de |
| Crypto bots | polymarket-trading-bot-clob-arbitrage, shuriken-solana-evm-sniper-bot |
| Emulators | nsp-box-switch-recompiler-pc |

Many names were localised. Socket saw Turkish, Polish, German, Indonesian, Vietnamese, Korean, Brazilian Portuguese, Spanish, French, Japanese and Italian lures, which widens the reach well beyond English-language search results.

## How does the infection chain work?

At a conceptual level, the chain has six steps. None of them uses a software vulnerability; every step depends on the victim choosing to download and run the file.

<figure>
  <img src="/assets/images/experimental/mops-stealer-github-infection-chain.svg" alt="Six-step chain from a fake GitHub repo to Mops Stealer plugins on a Windows PC" width="1200" height="675" loading="lazy">
  <figcaption>No exploit is involved: the victim downloads, unpacks and runs the file as Administrator. Data: Socket.</figcaption>
</figure>

### The download page

Each GitHub Pages site stored its visible text encrypted in hidden page elements, and a short script decoded it in the browser. A scanner that reads the raw HTML sees noise rather than a download page. More than a quarter of the pages linked to a different lure's ZIP, so the page name and the file often did not match.

### The password-protected ZIP

The archive was about 5 MB and protected with the password 2026, printed right next to the link. Socket's view is that the password exists to stop automated scanners from opening the archive. Inside were a setup EXE, a README_QUICKSTART.txt telling the user to run it as Administrator, and filler files.

### The Rust stub

The analysed installer is written in Rust and impersonates a generic application. According to Socket, it removes the Mark of the Web (the tag Windows adds to downloaded files so SmartScreen and Office can warn about them), requests administrator rights, and adds Microsoft Defender exclusions for the Downloads and Temp folders and a pkgcache folder. It then decrypts the loader and writes it as Application.exe into a folder whose name starts with pkgcache_, appdata_, localapp_ or pkg_. If that fails, it falls back to process hollowing, which means starting a legitimate process and replacing its code in memory.

### The loader

The loader installs itself as RuntimeBroker.exe under C:\ProgramData\Windows\Microsoft with hidden and system attributes, uses the mutex Global\RuntimeBrokerAds, and can create several scheduled tasks named to look like Microsoft components. Before doing anything useful it checks whether it is running in a sandbox: it looks for virtual machine drivers and devices, CPU vendor strings for hypervisors such as VMware, KVM and QEMU, virtual GPU names, and even a monitor refresh rate of 50 Hz or lower. Its code is heavily obfuscated.

## What does Mops Stealer steal?

The stealing happens in plugins the loader downloads from the command server. Socket's list, as reported by PiunikaWeb and Help Net Security, is broad.

<figure>
  <img src="/assets/images/experimental/mops-stealer-github-targets.svg" alt="Bar chart of browser paths and extension types Mops Stealer searches for" width="1200" height="675" loading="lazy">
  <figcaption>Crypto wallets lead the target list, but every saved browser login is in scope. Data: Socket via PiunikaWeb.</figcaption>
</figure>

- **Browsers.** It checks 76 locations for Chromium-based browsers and 8 for Firefox-based ones, including Pale Moon, Waterfox and Tor Browser. For Chrome, Brave, Edge and CocCoc it bypasses App-Bound Encryption, the Chrome protection that ties cookie and password decryption to the browser itself.
- **Extensions.** 102 in total: 85 crypto wallets, 8 password managers and 9 two-factor authentication tools.
- **Chat and gaming.** Discord and Telegram data, plus logins for game platforms such as Steam.
- **Remote access and VPN.** Remote access, VPN and server credentials.
- **AI coding tools.** The entire .claude, .codex and .gemini folders in the user profile, which can hold session data and configuration for those assistants.

That last item is why developers should care even if they never download a game cheat. A developer's home PC is often the same machine that holds AI assistant sessions, cloud CLI tokens and SSH keys.

## How does it compare with other GitHub malware campaigns?

GitHub has become a favourite host for fake software. Two campaigns we covered recently make useful comparisons.

| | Mops Stealer flood | Fake Windows apps campaign | TrojanPony |
|---|---|---|---|
| First reported | 7 Dec 2026, Socket | 30 Nov 2026, MAT Armel | 26 Nov 2026, AIR Security |
| Repos | at least 3,560 | 942 across three waves | 487 |
| Lure | Game cheats, cracks, AI tools, crypto bots | Fake Zoom, ChatGPT, Bitdefender and others | Fake "improved" AI coding skills |
| Victim action | Download ZIP, enter password, run EXE | Paste a ClickFix command | Install a skill |
| Payload | Mops Stealer | cmmd.exe infostealer | Mops Stealer |

The fake Windows apps wave, described in [Fake GitHub Repos: 942 Windows App Lures in 11 Days](/experimental/fake-github-repos-windows-apps-clickfix/), also launched its repos on 24 November, but it used ClickFix and a different payload, and no source links the two. The overlap in timing shows how crowded the space is, not a proven connection. For another recent stealer with an unusual delivery trick, see [StormStealer: A Playable MP4 That Hides an Infostealer](/experimental/stormstealer-mp4-steganography-infostealer/).

## Who is affected and how do you check exposure?

Anyone who downloaded and ran a game cheat, Roblox executor, cracked tool, local AI installer, emulator or crypto bot from GitHub from 24 November 2026 onward should check their machine. Gamers and hobbyists are the main target, but developers who test local AI tools on a personal PC are in scope too.

Quick checks on a Windows machine:

1. Look for C:\ProgramData\Windows\Microsoft\RuntimeBroker.exe. The real RuntimeBroker.exe lives in C:\Windows\System32.
2. Review Defender exclusions for Downloads, Temp or pkgcache paths you did not add.
3. Search LocalAppData, Temp and ProgramData for folders starting with pkgcache_, appdata_, localapp_ or pkg_ that contain Application.exe.
4. Check scheduled tasks with Microsoft-style names that point outside System32.

## How to detect Mops Stealer

Socket publishes file hashes, the command server details, the lure archive hashes and the account list in its report; use the [full indicator list on Socket's blog](https://socket.dev/blog/github-mops-stealer) rather than copying it from secondary sources, because Socket warns the indicators change often.

### Log sources and behaviours

- **Defender configuration changes.** Windows Defender operational events and PowerShell script block logging (Event ID 4104) catch new ExclusionPath and ExclusionProcess entries.
- **Process creation.** Sysmon Event ID 1 or Security Event ID 4688 for a RuntimeBroker.exe outside System32, or a setup EXE extracted from a ZIP in Downloads that immediately spawns PowerShell.
- **Scheduled tasks.** Security Event ID 4698 for new tasks with Microsoft-style names pointing at ProgramData.
- **Browser data access.** EDR alerts for non-browser processes reading browser credential databases or extension storage.
- **Proxy logs.** Downloads of password-protected ZIP release assets from GitHub repos created very recently.

### ATT&CK techniques

Socket does not publish a MITRE ATT&CK mapping. Based on the behaviour it describes, the most relevant techniques are User Execution: Malicious File (T1204.002), Impair Defenses (T1562.001), Subvert Trust Controls: Mark-of-the-Web Bypass (T1553.005), Process Hollowing (T1055.012), Scheduled Task (T1053.005), Masquerading (T1036), Virtualization/Sandbox Evasion (T1497) and Credentials from Web Browsers (T1555.003). This mapping is ours, not Socket's.

## What should defenders do?

In priority order:

1. **Treat infected machines as fully compromised.** Rebuild or clean the PC, then change every password from a different, clean device and sign out all active sessions.
2. **Move crypto funds.** Transfer them to a new wallet with a new seed phrase; a stolen wallet file and password give the attacker everything.
3. **Revoke developer and AI tokens.** Rotate GitHub tokens, cloud CLI credentials and SSH keys, and sign out of Claude, Codex and Gemini sessions on that machine.
4. **Block the pattern.** Alert on downloads of password-protected archives and on Defender exclusion changes made by non-admin tools.
5. **Remove local admin rights.** The stub asks for administrator rights to add exclusions; standard user accounts blunt the most damaging step.
6. **Teach the real red flags.** Stars, forks and fresh commits prove nothing. A download that needs its own password is hostile by default.

## Mops Stealer is not magic: the limits

This campaign did not breach GitHub or touch any legitimate project. It used no exploit and no zero-day. It needed the victim to find a cheat or crack, enter a password, and run an EXE as Administrator.

It was also noisy. Hundreds of accounts with name-plus-digits handles, a fork rate of 162 per minute and hourly bot commits are exactly the patterns platform abuse teams look for. GitHub removed 112 repos and more than 150 accounts while Socket's scan was still running, and later deleted the campaign accounts. The weak point is the delay: during the first hours thousands of copies were still live.

## Open questions

- **Who runs it?** Socket does not attribute the campaign. It describes a small operation using a shared toolkit.
- **How many victims?** 2,446 downloads is a floor for downloads, not a count of infections.
- **Who were the hijacked accounts?** Socket withheld the names of the four older accounts and six lures from compromised owners.
- **Were the deleted accounts bought or stolen?** 152 accounts were removed before they could be dated, so their origin is unknown.
- **What comes next?** Socket expects new accounts and new lures; the September, November and December waves each used a different wrapper.

## The bottom line

Mops Stealer's GitHub campaign shows that patience can beat detection: accounts aged for two months, then thousands of repos with fake stars and hourly commits appeared in 22 hours. The malware is ordinary, but its reach comes from abusing trust signals people rely on. If a download from GitHub comes in a password-protected ZIP and asks for Administrator rights, treat it as malware.

## Sources

- [Over 3,500 GitHub Repositories Distribute Mops Stealer Through Fake Software Downloads](https://socket.dev/blog/github-mops-stealer) - Brian Baskin, Socket, 7 December 2026
- [Hackers stockpiled hundreds of GitHub accounts for months before flooding the site with malware](https://www.helpnetsecurity.com/2026/12/09/github-infostealer-campaign-mops-stealer/) - Help Net Security, 9 December 2026
- [Browser users warned as Mops Stealer spreads through 350+ GitHub accounts](https://piunikaweb.com/2026/12/08/mops-stealer-github-browser-passwords-warning/) - PiunikaWeb, 8 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
