---
title: "Fake GTA 6 PC Port on GitHub Drops Cobalt Strike"
short_title: "Fake GTA 6 PC Port"
description: "A fake GTA 6 PC port posing as the KytyPS5 emulator spread across 59 GitHub accounts and 124 repos, installing a Cobalt Strike Beacon, Flare reports."
date: 2026-12-04
order: 287
image: /assets/images/experimental/fake-gta-6-pc-port-github-kytyps5-cobalt-strike.png
image_alt: "Fake GTA 6 PC port on GitHub: KytyPS5 lure repositories that install a Cobalt Strike Beacon"
tags: [GTA 6 malware, GitHub malware, Cobalt Strike, KytyPS5, Microsoft Defender, threat intelligence]
tldr:
  - "Flare reported on 4 December 2026 that 59 GitHub accounts and organisations and 124 repositories offered a fake 'GTA VI for PC' build presented as the KytyPS5 PS5 emulator."
  - "The download is a Rust loader that adds Microsoft Defender exclusions, removes the Mark-of-the-Web, tries a UAC bypass and then installs a Cobalt Strike Beacon."
  - "The malware sits only in GitHub Release ZIP files, so the repository code itself looks clean; the latest wave passed 2,500 release downloads."
  - "As of 2 December GitHub had suspended 13 of the 59 accounts; Rockstar has not announced any PC version of GTA VI, so every PC download is fake."
faq:
  - q: "Is there a real GTA 6 PC port on GitHub?"
    a: "No. Rockstar has released GTA VI only on PS5 and Xbox Series X|S and has not announced a PC version. GitHub repositories offering a GTA 6 PC port, emulator build or key are fake, and Flare found 124 of them delivering malware."
  - q: "Is KytyPS5 a virus?"
    a: "The real Kyty emulator is an open-source PS4 and PS5 emulator project on GitHub under InoriRus/Kyty, MIT licensed. The KytyPS5 GTA 6 builds in this campaign are not that project: they are look-alike repositories whose release ZIP contains a Rust loader and Cobalt Strike."
  - q: "What does the fake GTA 6 download install?"
    a: "According to Flare, kyty.exe or Setup.exe decrypts a hidden DLL that adds Microsoft Defender exclusions and removes the downloaded-file mark, then drops a fake RuntimeBroker.exe that loads a Cobalt Strike Beacon from a file named d3d10warp.dll."
  - q: "What is Cobalt Strike?"
    a: "Cobalt Strike is a commercial adversary simulation tool whose Beacon implant gives an operator remote control of a computer. Pirated copies are widely used by criminals, and Flare says this campaign uses a cracked build."
  - q: "How do I know if I ran the fake GTA 6 PC installer?"
    a: "Check for C:\\vxfe\\, for C:\\ProgramData\\Windows\\Microsoft\\RuntimeBroker.exe, and for unexpected folders in your Microsoft Defender exclusion list such as Desktop, AppData, ProgramData or Windows Temp. Any of these is a strong sign of infection."
  - q: "What should I do if I ran it?"
    a: "Disconnect the PC, then from a clean device change passwords for email, Steam, Discord, banking and any account used on it, and sign out of all sessions. Because Cobalt Strike gives full remote access, reinstalling Windows is the safest fix."
  - q: "Is cloning the fake repository dangerous?"
    a: "Flare says the malware is not in the git tree, only in the GitHub Release assets, so a git clone contains no payload. The danger is downloading and running the release ZIP."
  - q: "Who is behind the fake GTA 6 GitHub campaign?"
    a: "Flare does not name an actor. It links the campaign's loader and command server to the earlier TrojanPony toolchain reported by AIR Security and suggests a single operator, which remains a hypothesis."
---

GTA VI came out on consoles only, and people who play on PC are searching for any way to run it. One GitHub campaign is using that demand: dozens of polished repositories offer a free "GTA VI for PC" build, and the download gives an attacker remote control of the computer.

The short answer: a fake GTA 6 PC port is being spread across 59 GitHub accounts and organisations and 124 repositories that pose as the KytyPS5 PS5 emulator. Security firm Flare, in research by Assaf Morag first published on 4 December 2026, found that the release ZIP contains a Rust loader that switches off Microsoft Defender scanning for key folders and installs a Cobalt Strike Beacon, a remote-control implant. There is no real GTA 6 PC version.

* TOC
{:toc}

## What is the fake GTA 6 PC port campaign?

It is a malware distribution operation that uses GitHub as a storefront. Each repository promises a Windows build of GTA VI running through KytyPS5, a name borrowed from Kyty, a real open-source PS4 and PS5 emulator. Flare started from one seed repository, HazeCheetahDoor67/GTA-6-KytyPS5-GTA6, and clustered it out to the full set of accounts.

Flare counted 59 accounts and organisations, 124 malicious repositories and 797 evidence records across 14 evidence types. It also found 53 GitHub organisations pointing visitors to an external download site Flare calls Veneracloud.

<figure>
  <img src="/assets/images/experimental/fake-gta-6-pc-port-github-kytyps5-cobalt-strike-campaign-numbers.svg" alt="Four figures: 59 GitHub accounts, 124 malicious repositories, 797 evidence records, 13 accounts suspended." width="1200" height="675" loading="lazy">
  <figcaption>One seed repository led Flare to a network of 124 repositories, most still online two days before the report. Data: Flare.</figcaption>
</figure>

### Why this is new now

GTA VI lures are not new. On 26 November 2026 AIR Security reported TrojanPony, a campaign across 487 repositories that included one fake GTA VI port and 50 bot forks of it, which we covered in [TrojanPony: 487 Repos Hide Malware in Fake AI Skills](/experimental/trojanpony-fake-ai-coding-skills-malware/). Flare's 4 December report is a new and larger finding: a separate KytyPS5-branded wave that went live on 1 December, a full analysis of the loader, and a Cobalt Strike payload that AIR did not describe. Flare links the two through the same loader DLL and the same command server.

### Is there a real GTA 6 PC version?

No. Digital Trends reported on 19 November that Rockstar lists only PS5 and Xbox Series X|S and has given no PC release date, and that Microsoft confirmed it will not stream GTA VI to PCs. Any "PC port", "emulator build", "pre-load" or key is fake by definition.

## Who is KytyPS5, and is the real emulator safe?

Kyty is a genuine open-source project. Its GitHub repository, InoriRus/Kyty, describes itself as a PS4 and PS5 emulator, is MIT licensed and has about 3,300 stars according to the GitHub API at the time of writing. Its latest published release is v0.2.0 from August 2022, and the code was last pushed in May 2024.

That history is exactly what makes it a good lure. The name is known among emulator fans, the project is quiet, and nobody official is publishing new builds that could contradict a fake one. Flare says the fake repositories pitch KytyPS5 as a ready-made way to play GTA VI on Windows, which the real project has never claimed.

## How do the fake repositories look so convincing?

Flare describes the READMEs as AI-generated and unusually complete: system requirements, TOML configuration examples, Mermaid diagrams, a troubleshooting FAQ and animated "Download for Windows" buttons. Some include fake licence keys. Initial commits carry a trailer naming Claude as co-author, which suggests the operator used an AI coding assistant to produce the pages.

### The trick that beats casual checks

The malware is not in the repository files at all. It sits only in the GitHub Release assets, the ZIP files attached to a release. A developer who clones the repository and reads the code sees nothing wrong. A gamer who clicks the download button gets the payload. Flare notes that newer archives renamed kyty.exe to Setup.exe.

### Coordinated accounts

Flare found shared fingerprints across accounts: the same licence file in 7 accounts, the same button graphic in 10, identical commit messages and timestamps, and a ring of 5 accounts created within seconds of each other on 2 November. Some batches of repositories had exactly 6 stars each and a later batch exactly 12, a pattern consistent with automated or purchased stars.

## How does the fake GTA 6 installer infect a PC?

Flare breaks the infection into four stages. This is a conceptual walk-through for defenders, not a recipe.

<figure>
  <img src="/assets/images/experimental/fake-gta-6-pc-port-github-kytyps5-cobalt-strike-infection-chain.svg" alt="Four-stage chain from a GitHub release ZIP to a Rust loader, Defender exclusions and a Cobalt Strike Beacon." width="1200" height="675" loading="lazy">
  <figcaption>Defender is blinded before the real payload ever touches the disk. Data: Flare.</figcaption>
</figure>

### Stage 1: the GitHub release

The victim downloads KytyPS5-GTA-6-v2.0.1-win64.zip, a 9.3 MB archive, which contains kyty.exe at 16.4 MB. The size makes it feel like a real emulator.

### Stage 2: the Rust loader

kyty.exe is a small program compiled in Rust with a large encrypted block appended to it, called an overlay. It checks whether a debugger is attached, reads its own file, finds the start of the hidden block and decrypts an embedded DLL with a rolling XOR key. The DLL is written to C:\vxfe\ under a random hexadecimal name.

### Stage 3: switching off Defender for key folders

The DLL, which Flare says exports 19 functions with names starting "excl_", prepares the ground. It runs 11 PowerShell commands that add Microsoft Defender exclusion paths, covering the user's Desktop, AppData, ProgramData and the Windows Temp folder. It also imports a registry file that writes exclusions under the Defender policy key. It removes the Mark-of-the-Web, the Zone.Identifier tag Windows adds to downloaded files so they get extra checks. Finally, it attempts a UAC bypass through the ICMLuaUtil COM interface to gain administrator rights without a prompt. The main payload is only released into folders that are already excluded.

### Stage 4: the Cobalt Strike Beacon

The payload copies itself to C:\ProgramData\Windows\Microsoft\RuntimeBroker.exe, borrowing the name of a real Windows process. It then loads d3d10warp.dll, 7.2 MB and named after a real DirectX component, from its own folder. This is DLL search-order hijacking: placing a malicious DLL where a program looks for it first. The DLL is a packed Cobalt Strike Beacon that talks to its server over HTTPS on port 443. Flare says the Beacon uses a public Malleable C2 profile and carries watermark 987654321, which points to a cracked copy of Cobalt Strike.

## How many people downloaded the fake GTA 6 PC port?

Nobody knows how many PCs were infected, and Flare is explicit that downloads are not victims. What it did measure is release downloads. One snapshot showed 193 downloads; about 12 hours later the same set showed 329, a rise of roughly 70%. In the latest wave, Flare counted more than 2,500 release downloads, with many repositories sitting at 175 to 187 downloads each.

<figure>
  <img src="/assets/images/experimental/fake-gta-6-pc-port-github-kytyps5-cobalt-strike-download-growth.svg" alt="Bar chart of release downloads rising from 193 to 329 to more than 2,500 in the latest wave." width="1200" height="675" loading="lazy">
  <figcaption>Download counts grew by hundreds within hours, though downloads are not confirmed infections. Data: Flare.</figcaption>
</figure>

Some of those downloads will be researchers, scanners and the operator testing its own links. Even so, a few hundred real installs of a remote-control implant is a serious outcome, because each one hands over a full Windows session.

## Who is affected?

The direct targets are PC gamers looking for GTA VI, often younger users on family or shared computers. The indirect risk is wider: a gaming PC is frequently also the machine used for school, work-from-home, a crypto wallet or a parent's banking. Cobalt Strike is a post-exploitation tool, so whoever runs it can browse files, take screenshots, harvest credentials and install more malware.

Organisations should care too. Flare's chain disables Defender for common folders and removes download markings, which can survive on a laptop that later joins a corporate network or VPN.

### How to check your exposure

- Look for the folder C:\vxfe\ and for RuntimeBroker.exe inside C:\ProgramData\Windows\Microsoft\. The real RuntimeBroker.exe lives in C:\Windows\System32.
- Open Windows Security, go to virus and threat protection settings, and review exclusions. Folders such as your Desktop, AppData, ProgramData or Windows\Temp that you did not add are a red flag.
- Search downloads for KytyPS5-GTA-6-v2.0.1-win64.zip, kyty.exe or a Setup.exe that came from a GTA 6 repository.

## How do you detect the fake GTA 6 Cobalt Strike campaign?

Flare published concrete indicators and behaviours. The full list, including file hashes and domains, is in the [Flare report](https://flare.io/learn/resources/blog/fake-gta-vi-cobalt-strike-github); the most useful are summarised here.

### Network indicators

| Indicator | Detail (per Flare) |
|---|---|
| C2 address | 39.106.219[.]216 over HTTPS, port 443 |
| Beacon URIs | GET /updates, POST /aero2/fly.php |
| Header typo | Content-Type value "application/x-www-form-urltrytryd" |
| User-Agent | Outdated Firefox/24.0 string |
| IDS rules | Suricata SIDs 10007273 and 10007274 (PT Security) |
| Monitored domains | Four domains listed by Flare, including google.luccycatch[.]tech |

Flare notes the C2 address was not listed in ThreatFox, URLhaus or AbuseIPDB when it checked, so blocklists alone would have missed it.

### Endpoint behaviours

- Bursts of Add-MpPreference -ExclusionPath from PowerShell, or direct writes to the Defender Exclusions\Paths policy key.
- RuntimeBroker.exe running from C:\ProgramData\Windows\Microsoft\, and the mutex Global\RuntimeBrokerAds.
- A process loading d3d10warp.dll from outside System32.
- For the older TrojanPony variant: gup.exe, the Notepad++ updater, loading libcurl.dll outside a Notepad++ folder.

### MITRE ATT&CK techniques published by Flare

| Technique | ID |
|---|---|
| Supply chain compromise: software distribution | T1195.002 |
| User execution: malicious file | T1204.002 |
| DLL search-order hijacking | T1574.001 |
| Impair defenses: disable or modify tools | T1562.001 |
| PowerShell | T1059.001 |
| Masquerading: legitimate name or location | T1036.005 |
| Process hollowing | T1055.012 |
| Bypass UAC | T1548.002 |
| Web protocols C2 | T1071.001 |
| Encrypted channel: symmetric | T1573.001 |
| Obfuscated files | T1027 |
| Obtain capabilities: tool | T1588.002 |

## How to protect against fake game downloads

Ordered by impact:

1. **Treat every GTA 6 PC download as malware.** Until Rockstar announces a PC version on its own site, there is nothing real to download. Tell family members, not only colleagues.
2. **Turn on Tamper Protection and manage exclusions centrally.** In organisations, block local users from adding Defender exclusions through policy, and alert on any new exclusion. This breaks stage 3 of the chain.
3. **Block unsigned executables from Downloads and Temp.** Application control such as Smart App Control or WDAC stops an unknown kyty.exe from running at all.
4. **Do not run day to day as a local administrator.** The chain tries a UAC bypass to gain admin rights; a standard user account makes that harder.
5. **Hunt for the indicators above** in EDR, DNS and proxy logs, especially the header typo and the Beacon URIs.
6. **Report fake repositories to GitHub.** Flare says 46 accounts and all 55 linked organisations were still live on 2 December; the seed repository now returns "not found" from the GitHub API.

## How does this compare with earlier GTA 6 and game-cheat lures?

<figure>
  <img src="/assets/images/experimental/fake-gta-6-pc-port-github-kytyps5-cobalt-strike-timeline.svg" alt="Timeline from the first accounts in September 2026 to Flare's report on 4 December 2026." width="1200" height="675" loading="lazy">
  <figcaption>The toolchain was active for weeks before the KytyPS5 wave went live on 1 December. Data: Flare.</figcaption>
</figure>

Game lures have been one of 2026's most reliable malware channels. What sets this campaign apart is the payload: most earlier waves dropped an infostealer and left, while this one installs a hands-on remote access tool.

| Campaign | Reported | Lure | Platform | Payload |
|---|---|---|---|---|
| Fake GTA 6 demo sites | Malwarebytes, 24 Aug 2026 | "GTA 6 demo" installer | Look-alike websites | Vidar infostealer |
| TrojanPony | AIR Security, 26 Nov 2026 | AI skills, GTA VI port, cheats | 487 GitHub repos | Trojan via Notepad++ updater sideload |
| [Hugging Face game cheats](/experimental/hugging-face-fake-game-cheats-malware/) | JFrog Security Research | Game cheats | 3,501 Spaces, 1,559 repos | Stealer with blockchain C2 |
| [Roblox extensions](/experimental/roblox-malware-youtube-chrome-extensions-stealer/) | Check Point, 4 Dec 2026 | Roblox tools | 1,075 YouTube videos | Chrome extension stealer |
| Fake KytyPS5 GTA 6 port | Flare, 4 Dec 2026 | GTA VI PC emulator build | 124 GitHub repos | Cobalt Strike Beacon |

Kaspersky gave a sense of the overall volume in a post cited by Digital Trends on 19 November: 27,416 detections of GTA VI-related malware and unwanted apps since June.

## What is still unknown?

- **Victim count.** Downloads are known, infections are not. Flare does not report confirmed victims.
- **Who runs it.** Flare does not name an actor. It suggests a single operator behind both TrojanPony and the KytyPS5 wave, based on the shared DLL and C2, but frames that as a hypothesis.
- **What happens after the Beacon.** The report documents the implant and its server, not what operators did on infected machines. Cobalt Strike is often a step towards stealing data or deploying ransomware, but there is no public evidence of that here yet.
- **Takedown progress.** The seed repository is gone, but as of 2 December most accounts were still live, and new waves have appeared after previous removals.

## The bottom line

There is no GTA 6 for PC, and the most polished "KytyPS5" download on GitHub installs Cobalt Strike after quietly switching Defender off for the folders it needs. The payload hides in release ZIPs, not in the code, so a clean-looking repository proves nothing. Defenders should alert on new Defender exclusions and the RuntimeBroker.exe masquerade; everyone else should simply not download it.

## Sources

- [Flare: Fake GTA VI for PC Is a Cobalt Strike Trap (4 December 2026)](https://flare.io/learn/resources/blog/fake-gta-vi-cobalt-strike-github)
- [Threadlinqs: Fake GTA VI for PC (KytyPS5) GitHub Release Campaign, TL-2026-7520](https://intel.threadlinqs.com/threat/TL-2026-7520)
- [Digital Trends: 27,000 reasons not to download GTA VI for PC (19 November 2026)](https://www.digitaltrends.com/gaming/27000-reasons-not-to-download-gta-vi-for-pc)
- [Malwarebytes: Fake GTA 6 Extended Look and demo sites deliver an infostealer (24 August 2026)](https://www.malwarebytes.com/blog/threat-intel/2026/08/fake-gta-6-extended-look-and-demo-sites-deliver-an-infostealer)
- [GitHub: InoriRus/Kyty, the real Kyty emulator](https://github.com/InoriRus/Kyty)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
