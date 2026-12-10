---
title: "StormStealer: A Playable MP4 That Hides an Infostealer"
short_title: "StormStealer MP4"
description: "StormStealer hides in a 6.2 MB MP4 that plays as a black clip, then steals cookies and 186 browser extensions. How the chain works and how to detect it."
date: 2026-12-11
order: 371
image: /assets/images/experimental/stormstealer-mp4-steganography-infostealer.png
image_alt: "StormStealer infostealer hidden inside a playable MP4 video file, Point Wild analysis"
tags: [StormStealer, infostealer, steganography, PowerShell, browser cookies, threat intelligence, Point Wild]
tldr:
  - "On 8 December 2026, Point Wild's Lat61 Threat Intelligence Team published an analysis of StormStealer, a Windows infostealer delivered inside an MP4 file that still plays as a short black video."
  - "Almost all of the 6.2 MB file, wp1.mp4, is a hidden uuid box that media players skip. A Python stage carves it out, XOR-decrypts it and decompresses it to recover the stealer, cF2PROTEctION.Exe."
  - "The chain starts at a fake Cloudflare-style site, cloudflare2protection[.]com, that serves PowerShell. The loader installs an official Python runtime from python.org if the victim has none."
  - "StormStealer downloads its target list from a C2 server at 196.251.122[.]23:2356, covering browser passwords and cookies, 186 extension IDs, desktop wallets and password managers. Revoke sessions, not only passwords, after an infection."
faq:
  - q: "What is StormStealer?"
    a: "StormStealer is a Windows information stealer. In the campaign Point Wild analysed in December 2026, it steals saved browser logins, session cookies, autofill data, crypto wallet data, password manager and authenticator extension data, screenshots and clipboard contents."
  - q: "How does StormStealer hide inside an MP4 file?"
    a: "The file wp1.mp4 is a valid video that plays as a short black clip. The attackers added a custom uuid box, a section media players ignore, that makes up nearly all of the 6.2 MB file. It holds the next stage encrypted with XOR and compressed with gzip."
  - q: "Is StormStealer the same as the Storm infostealer Varonis reported?"
    a: "Not confirmed. Varonis reported in April 2026 that the Storm infostealer is sold by a forum user with the handle StormStealer. Point Wild's December report does not mention Varonis or say whether its sample is the same product, so treat the link as unproven."
  - q: "Can StormStealer bypass MFA?"
    a: "It does not break MFA directly. It steals session cookies, which Point Wild says can let attackers get past multifactor authentication because a valid session cookie skips the login step. Revoking active sessions is the fix."
  - q: "Does StormStealer bypass Chrome App-Bound Encryption?"
    a: "Its configuration references App-Bound Encryption keys for Chrome and Edge, and it launches a hidden copy of the victim's browser against the real profile, a method stealers use to get cookies decrypted. Point Wild did not show this succeeding."
  - q: "What are the StormStealer indicators of compromise?"
    a: "Point Wild lists the delivery domain cloudflare2protection[.]com, the MP4 host 13.143.167[.]42, the C2 address 196.251.122[.]23 on port 2356, and SHA-256 hashes for wp1.mp4 and cF2PROTEctION.exe. The full values are in the Point Wild report."
  - q: "How do I detect StormStealer?"
    a: "Look for PowerShell that contacts the Telegram Bot API or ip-api.com, Python embeddable packages unpacked into hidden AppData folders, MP4 downloads from raw IP addresses over plain HTTP, and browser processes started with --user-data-dir by a non-browser parent."
  - q: "Who was the first to report StormStealer's MP4 campaign?"
    a: "Point Wild credits the researcher Malwarehunterr, who flagged the activity on X in a post dated 17 November 2026. Point Wild's 8 December report added the full analysis of the MP4 carrier and the C2 configuration."
---

The video plays. It is a short black clip with normal playback controls, and nothing about it looks dangerous. Yet almost the whole 6.2 MB file is a hidden compartment carrying StormStealer, a Windows infostealer that goes after browser cookies, password managers and 186 browser extensions.

StormStealer is an information stealer analysed by Point Wild's Lat61 Threat Intelligence Team in research published on 8 December 2026 by Onkar Sonawane and Amol Swami. In short: a fake Cloudflare-style site serves PowerShell, the PowerShell installs a legitimate Python runtime, and the Python code pulls the stealer out of a playable MP4 file. The activity was first flagged on X by the researcher Malwarehunterr in a post dated 17 November 2026; Point Wild's report is the new development, because it is the first public breakdown of how the MP4 carrier hides its payload and what the stealer's C2 configuration targets. Infosecurity Magazine covered the report on 9 December.

This article explains how the StormStealer MP4 chain works, how it relates to the "Storm" infostealer Varonis described in April, and what defenders should hunt for.

* TOC
{:toc}

## What is StormStealer?

StormStealer is a Windows information stealer. An infostealer is malware that collects saved passwords, session cookies, wallet data and other secrets from a computer and sends them to the attacker, who then sells or uses them.

In the campaign Point Wild studied, the final payload is a Windows executable named cF2PROTEctION.Exe. Once it runs, it does not carry a fixed list of targets. It asks its command-and-control (C2) server, the attacker's control server, for a configuration that says what to collect.

### What does StormStealer steal?

According to the configuration Point Wild captured, StormStealer collects:

| Target | What Point Wild found |
|---|---|
| Chromium browsers | Saved logins, autofill and saved cards, session cookies, history, and the master key in Local State |
| Browsers named | Chrome, Edge, Brave, Avast, Vivaldi, Opera, Opera GX, Yandex, Coc Coc, Chromium |
| Extensions | 186 extension IDs, including wallets, authenticators, password managers and note apps |
| Desktop wallets | Wallet folders on disk, checked one by one |
| Other data | Telegram and Discord sessions, SSH and cloud credentials, screenshots, clipboard, a system profile |

The system profile records the operating system, CPU, RAM, GPU and screen resolution. Point Wild notes that stealer operators use such details to sort and price stolen logs and to spot sandboxes.

<figure>
  <img src="/assets/images/experimental/stormstealer-mp4-steganography-infostealer-mp4-carrier-stats.svg" alt="Key StormStealer figures: 6.2 MB carrier file, 2 KB of real video, 186 extensions, 10 browsers" width="1200" height="675" loading="lazy">
  <figcaption>The video a player sees is tiny; the rest of the file is the hidden payload. Data: Point Wild Lat61.</figcaption>
</figure>

## How does the StormStealer MP4 infection chain work?

The chain has four stages, each hidden behind something that looks legitimate: a Cloudflare-like domain, an official Python download, a playable video and a configuration that lives on the server. The steps below describe what each stage does, at the level defenders need to recognise it.

### Stage 1: a fake Cloudflare check that serves PowerShell

The earliest stage Point Wild found is the domain cloudflare2protection[.]com. The name imitates a Cloudflare protection or verification service. Instead of a web page, it returns raw, obfuscated PowerShell, and the victim is tricked into running it. Point Wild says the lure that sends people to the site has not been identified.

The PowerShell loader then:

- Exits if the computer name matches hidden patterns for test machines or sandboxes.
- Forces TLS 1.2 and turns off certificate validation.
- Profiles the victim (IP address, location, ISP, time zone, Windows version, architecture, admin rights and user name) through ip-api.com, with api.ipify.org as a fallback.
- Sends that profile to the attacker through the Telegram Bot API, labelled "ClickHunter/Event: launch".
- Hides its own console window.
- Writes a marker file under ProgramData so it runs only once, unless an override environment variable is set.

### Stage 2: borrowing a real Python runtime

Next the loader writes a Python script to the temp folder and looks for a Python interpreter in a hidden folder under the user's LocalAppData. If none exists, it downloads the official embeddable Python 3.12.7 package from python.org, picking the 32-bit or 64-bit build to match the machine. If that fails it tries the official installer, then any Python already on the system.

This matters for detection. Point Wild notes that by fetching Python itself, the loader works on Windows machines that never had Python installed, and the download comes from a domain no reputation filter would block.

<figure>
  <img src="/assets/images/experimental/stormstealer-mp4-steganography-infostealer-infection-chain.svg" alt="Eight-step StormStealer infection chain from a fake Cloudflare site to data exfiltration" width="1200" height="675" loading="lazy">
  <figcaption>Every stage before the stealer itself uses a trusted-looking service or file type. Data: Point Wild Lat61.</figcaption>
</figure>

### Stage 3: the MP4 carrier

The Python script downloads hxxp://13.143.167[.]42/wp1.mp4 over plain HTTP. This is where the steganography happens. Steganography means hiding data inside another file so that the file still looks and works normally.

An MP4 file is built from labelled sections called boxes. Media players read the boxes they understand and skip the rest. Point Wild parsed wp1.mp4 and found a valid container: a file-type box, an 889-byte moov box with metadata, a 2,024-byte mdat box with the actual video, and a free box. After the media data sits a custom uuid box, a box type meant for vendor-specific extensions, identified by a 16-byte ID that the Python stage has hardcoded.

That uuid box is nearly the entire 6.2 MB file. Its contents are XOR-encrypted and gzip-compressed, so they look like random noise. The Python stage walks the boxes, finds the one with the expected ID, checks a 4-byte header, decrypts and decompresses it. The result contains a Base64-encoded Windows executable, cF2PROTEctION.Exe.

Chrome plays the file as a black frame with normal controls. That is the point: anyone who opens it, and any tool that classifies files by type, sees a real video.

### Stage 4: StormStealer runs and asks for orders

In Point Wild's lab, the executable opened outbound TCP connections to 196.251.122[.]23 on port 2356, a non-standard port. The traffic captured in Wireshark included HTTP headers and a configuration listing browser, wallet and extension targets.

Keeping the target list on the server means the binary itself reveals little. The operator can change what is collected without rebuilding the malware.

## How does StormStealer handle Chrome App-Bound Encryption?

App-Bound Encryption is a Chrome protection, introduced by Google in 2024, that ties cookie decryption to the browser itself so other programs cannot simply read the keys. Varonis dates its arrival to Chrome 127 in July 2024.

StormStealer's configuration references the App-Bound key fields for Chrome and the Edge equivalent, plus a kernel-style disk path that malware often uses to compare process image paths. It also contains a list of command-line flags for launching the victim's own browser against the real profile, silently, with sync and first-run screens disabled.

Point Wild describes launching a real browser process this way as a common method for getting cookies decrypted under the browser's identity. It is careful on one point that other coverage repeated: the researchers did not show this bypass succeeding in their test.

## Which extensions does StormStealer target?

Point Wild says 186 extension IDs were targeted in total, but its report tables list only 41 of them. Those 41 break down into four groups.

<figure>
  <img src="/assets/images/experimental/stormstealer-mp4-steganography-infostealer-extension-targets.svg" alt="Bar chart of StormStealer extension targets: wallets, note apps, password managers, authenticators" width="1200" height="675" loading="lazy">
  <figcaption>Crypto wallets lead the published list, but password managers and 2FA apps are close behind. Data: Point Wild Lat61.</figcaption>
</figure>

The named wallets include MetaMask (Chrome, Edge and Opera builds), Phantom, Rabby, Solflare and Backpack. Password managers include Bitwarden, 1Password, LastPass, Dashlane, Keeper, NordPass and Proton Pass. Authenticators include Authy and 2FAS.

For wallets, the stealer copies the extension's local settings and IndexedDB folders, which hold the encrypted vault. Point Wild notes that whether attackers can open a stolen vault offline depends on the wallet's protections and the strength of the user's password.

The stealer also walks every installed extension folder looking for logins.json, the file Firefox uses for saved passwords. Point Wild suggests this is either a generic credential search or a Firefox target list applied to Edge folders by mistake.

## Is this the same Storm infostealer Varonis found?

This is the most important open question, and the sources do not answer it. On 1 April 2026, Varonis researcher Daniel Kelley described a new infostealer called Storm. Varonis listed the seller's forum handle as "StormStealer", with the account registered on 12 December 2025.

Point Wild's December report does not mention Varonis or say whether its sample is the same product. The name match is suggestive, but stealer names are reused often, so treat the link as unproven.

| | Storm (Varonis, April 2026) | StormStealer MP4 chain (Point Wild, December 2026) |
|---|---|---|
| Delivery | Loader runs PowerShell payloads | Fake Cloudflare site, PowerShell, Python, MP4 carrier |
| Decryption | Ships encrypted browser data to attacker servers | Config references App-Bound keys; hidden browser launch |
| Browsers | Chromium and Gecko (Firefox, Waterfox, Pale Moon) | 10 Chromium browsers named; probes for Firefox files |
| Extra data | Telegram, Signal, Discord, documents, wallets | Telegram, Discord, wallets, SSH and cloud credentials |
| Business model | $300 7-day demo, $900 a month, $1,800 team licence | Not stated |
| Build | C++, about 460 KB, version v0.0.2.0 | Not stated in comparable form |

Varonis also reported that Storm's panel can restore hijacked sessions from a stolen Google refresh token and a matching SOCKS5 proxy, and that its logs panel held 1,715 entries from India, the US, Brazil and other countries. None of that has been tied to the MP4 campaign.

<figure>
  <img src="/assets/images/experimental/stormstealer-mp4-steganography-infostealer-timeline.svg" alt="Timeline of StormStealer reporting from December 2025 to December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The name has circulated for a year; the MP4 delivery chain was only documented in December. Data: Varonis, Point Wild, Infosecurity Magazine.</figcaption>
</figure>

## Who is affected?

Point Wild does not give victim counts, countries or sectors for the MP4 campaign. What it does say is who is at risk: anyone on Windows who can be convinced to run the PowerShell, with or without Python installed.

The damage reaches beyond the single machine. Point Wild warns that one infection can lead to stolen crypto funds, account takeovers and access to corporate systems, because session cookies, SSH keys and cloud credentials all leave with the stealer.

### How to check your exposure

- Search proxy and DNS logs for cloudflare2protection[.]com, 13.143.167[.]42 and 196.251.122[.]23.
- Check endpoints for the run-once marker file named .ch_d3a67089e1a0 in ProgramData and for a hidden .jd09ead98a0d folder under LocalAppData.
- Look for Python scripts named ch_w_ followed by a GUID in user temp folders.
- Match file hashes against the two SHA-256 values in the Point Wild report.

## How do you detect StormStealer?

Point Wild's own detection section is a product note for its UltraAV antivirus, so the guidance below is built from the behaviours it documented. These signals work even if the domains and IP addresses change.

### Endpoint signals

- PowerShell that compiles inline C# with Add-Type and then hides its console window.
- PowerShell or Python contacting api.telegram.org, ip-api.com or api.ipify.org shortly after a browser download.
- The python.org embeddable zip being downloaded and unpacked into a hidden folder under AppData.
- A browser process (chrome.exe or msedge.exe) started with --user-data-dir and flags like --no-first-run by a parent that is not the browser or Explorer.
- An unknown process reading wallet extension folders and Local State files in quick succession.

### Network signals

- MP4 files fetched over plain HTTP from a bare IP address, especially by a script host rather than a browser.
- Outbound connections from user processes to raw IPs on non-standard ports such as 2356.
- A large "video" download followed within seconds by a new executable starting.

### MITRE ATT&CK techniques Point Wild lists

| Tactic | Technique |
|---|---|
| Execution | T1204 User Execution; T1059.001 PowerShell |
| Defense Evasion | T1027.003 Steganography; T1140 Deobfuscate/Decode Files |
| Discovery | T1082 System Information Discovery; T1083 File and Directory Discovery |
| Credential Access | T1555.003 Credentials from Web Browsers; T1555.005 Password Managers |
| Collection | T1113 Screen Capture; T1115 Clipboard Data; T1119 Automated Collection |
| Command and Control | T1105 Ingress Tool Transfer |
| Exfiltration | T1041 Exfiltration Over C2 Channel |

Point Wild lists no persistence technique, and its report describes none. The run-once marker only prevents the loader from running twice.

## How to mitigate StormStealer

1. **Block the known infrastructure** in DNS, proxy and firewall: the delivery domain, the MP4 host and the C2 address from the Point Wild report.
2. **Restrict who can run PowerShell from the browser path.** Constrained Language Mode, script block logging and application control (WDAC or AppLocker) for script hosts stop the first stage on most managed machines.
3. **Block unapproved Python** in user-writable folders with application control, unless your developers need it there.
4. **If a machine was infected, revoke sessions first.** Stolen cookies outlive a password change. Sign the user out of all SaaS and cloud sessions, then reset passwords from a clean device.
5. **Rotate secrets that were on the machine:** SSH keys, cloud CLI credentials and API tokens.
6. **Move crypto funds** from any wallet that was installed on the machine, using a clean device.
7. **Treat user reports of a 'Cloudflare check' that asked them to run something** as an incident, not a curiosity. Train staff that real verification pages never ask you to paste or run commands.

## How does it compare with other recent stealer campaigns?

Fake verification pages that end in PowerShell are now a standard opening move. Our [ClickFix attacks guide for 2026](/experimental/clickfix-attacks-2026-new-variants-detection/) covers the variants and the detection logic in more depth. Lunex Stealer also moved to a new delivery chain this month, documented in our [Lunex Stealer analysis](/experimental/lunex-stealer-fake-google-translate-extension/), and another December campaign turned a coding tool into the thief, as described in the [OpenCode ClickFix campaign](/experimental/opencode-clickfix-campaign-ai-agent-crypto/).

What sets the StormStealer chain apart is where the payload sits. Most chains hide the next stage in a script, an archive or a fake installer. Here it rides in a container format that security tools usually treat as passive media.

## What is still unknown?

- **The lure.** Point Wild has not identified how victims reach the fake Cloudflare site.
- **Scale.** No victim counts, regions or sectors are given for this campaign.
- **The Varonis link.** Whether this StormStealer is the forum-sold Storm product is not established.
- **The remaining 145 extension IDs.** Only 41 of the 186 targeted IDs are listed publicly.
- **App-Bound Encryption.** The configuration points at a bypass, but no working result was shown.
- **Who runs it.** No source attributes the campaign to a named actor, and this article does not either.

## The bottom line

StormStealer's MP4 chain shows that "it is just a video" is no longer a safe assumption: a file can play normally and still carry a full infostealer in a section players skip. The defences that work are behavioural, catching PowerShell that fetches Python and a browser launched by the wrong parent. If a machine is hit, revoke every session before anything else, because the cookies are what the attackers came for.

## Sources

- [Point Wild: Hidden in Plain Sight: StormStealer's MP4 Steganography Infection Chain (8 December 2026)](https://www.pointwild.com/threat-intelligence/hidden-in-plain-sight-stormstealers-mp4-steganography-infection-chain/)
- [Infosecurity Magazine: StormStealer Infostealer Hides Payload Inside Playable MP4 Video (9 December 2026)](https://www.infosecurity-magazine.com/news/stormstealer-malware-mp4/)
- [Varonis: A Quiet "Storm": Infostealer Hijacks Sessions, Decrypts Server-Side (1 April 2026)](https://www.varonis.com/blog/storm-infostealer)
- [Malwarehunterr on X: first public report (17 November 2026)](https://x.com/Malwarehunterr/status/2122789499545735566)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
