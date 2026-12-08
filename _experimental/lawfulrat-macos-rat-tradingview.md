---
title: "LawfulRAT: The Mac RAT That Calls Its Hijacks Support"
short_title: "LawfulRAT macOS RAT"
description: "LawfulRAT is a Rust macOS RAT posing as TradingView. Jamf found it with zero AV detections; it hides a browser on a virtual screen. How to detect it."
date: 2026-12-08
order: 346
image: /assets/images/experimental/lawfulrat-macos-rat-tradingview.png
image_alt: "LawfulRAT macOS RAT disguised as a TradingView installer opening a hidden remote session"
tags: [LawfulRAT, macOS malware, remote access trojan, infostealer, Jamf Threat Labs, threat intelligence]
tldr:
  - "LawfulRAT is a Rust-based macOS remote access trojan disclosed by Jamf Threat Labs (Thijs Xhaflaire) on 7 December 2026. It ships as a 3.2 MB disk image named SystemInstall with a TradingView icon."
  - "No antivirus engine flagged the sample when Jamf found it on VirusTotal, where the same file was uploaded four times in about 56 hours from four countries under four different names."
  - "It persists four ways (a LaunchAgent, a .zshrc line, global Git hooks and a repair job every 300 seconds) and can run a browser on a hidden 1920x1080 virtual display that the victim never sees."
  - "Fastest checks: ~/Library/Application Support/com.apple.updateservice/, the LaunchAgents com.apple.updateservice.plist and com.apple.updateservice.repair.plist, and a ~/.githooks folder you did not create."
faq:
  - q: "What is LawfulRAT?"
    a: "LawfulRAT is a macOS remote access trojan written in Rust that Jamf Threat Labs published on 7 December 2026. It steals browser, keychain, wallet and messaging data and gives an operator hidden remote control of the desktop and browser."
  - q: "Why is it called LawfulRAT?"
    a: "Jamf named it after a label inside the sample that describes its remote control sessions as lawful support. Jamf notes the label is self-applied by the malware author and appears only once in the code."
  - q: "How does LawfulRAT infect a Mac?"
    a: "It arrives as a disk image that mounts a volume called SystemInstall and shows a TradingView icon. The app is not notarized, so Gatekeeper blocks it until the victim goes to Privacy and Security and clicks Open Anyway. Jamf did not recover the download page."
  - q: "Is LawfulRAT related to the fake TradingView YouTube ads reported earlier?"
    a: "Jamf says no link has been established. SafeDep reported a fake TradingView installer promoted through a YouTube ad in August 2026, but it used a different payload and different command servers; Jamf sees only an overlap in lure and technique."
  - q: "How do I check if my Mac has LawfulRAT?"
    a: "Look for the folder ~/Library/Application Support/com.apple.updateservice/, the files com.apple.updateservice.plist and com.apple.updateservice.repair.plist in ~/Library/LaunchAgents, a ~/.githooks folder you did not create, and a ~/Library/Updates folder, which macOS does not create by default."
  - q: "How do I remove LawfulRAT?"
    a: "Remove the repair LaunchAgent first, because it recreates the other persistence every 300 seconds, then unload and delete the main LaunchAgent, the support folder, the .zshrc line and the Git hooks setting. Because it steals keychains, browser sessions and wallet data, treat the Mac as compromised and rotate passwords and keys from a clean device."
  - q: "Does LawfulRAT work on the latest macOS?"
    a: "Jamf detonated it on macOS 27.2. Its Finder-based trick to read protected files no longer works on recent macOS and fails silently, and if the hidden virtual display does not come up the malware falls back to off-screen windows."
  - q: "Who is behind LawfulRAT?"
    a: "No source attributes it to a known group. Jamf tracks it as a distinct family whose collection targets overlap with the MacSync and AmnesiaStealer infostealers, and it found no operator panel or sibling builds."
---

A Mac app with a TradingView icon sat on VirusTotal with zero detections. Inside was a Rust remote access trojan that can open a second, invisible 1920x1080 screen, start your browser on it with a copy of your profile, and let an operator click around your logged-in accounts while you keep working.

LawfulRAT is a macOS remote access trojan and infostealer that Jamf Threat Labs, in a report by researcher Thijs Xhaflaire, first published on 7 December 2026. It is delivered as a fake TradingView installer, persists four separate ways, and gives an unattributed operator hidden desktop and browser control on top of a broad steal-everything command. Jamf named it after a string in which the malware labels its remote sessions as lawful support.

This article explains how LawfulRAT works, what it takes, how it compares with other hidden-desktop malware, and exactly where defenders should look.

* TOC
{:toc}

## What is LawfulRAT?

LawfulRAT is a remote access trojan, or RAT: malware that gives an attacker interactive control of an infected machine. Jamf tracks it as a distinct family, not a variant of an existing one. Its data theft targets overlap with commodity macOS infostealers such as MacSync and AmnesiaStealer, but Jamf says it is built for hands-on remote access to the victim's desktop and browser.

That difference matters. An infostealer grabs files and leaves. A RAT like this keeps a session open, so an operator can use a live, already authenticated browser instead of trying to replay stolen cookies from somewhere else.

<figure>
  <img src="/assets/images/experimental/lawfulrat-macos-rat-tradingview-key-numbers.svg" alt="Four headline figures on LawfulRAT: zero AV detections, four uploads, 785 strings, 300-second repair" width="1200" height="675" loading="lazy">
  <figcaption>LawfulRAT went unflagged at first and was built to stay installed. Data: Jamf Threat Labs.</figcaption>
</figure>

### Key facts at a glance

| Item | Detail |
|---|---|
| Disclosed by | Jamf Threat Labs (Thijs Xhaflaire), 7 December 2026 |
| Type | macOS remote access trojan and infostealer |
| Language | Rust, universal binary (Intel and Apple Silicon) |
| Lure | TradingView icon, disk image volume named SystemInstall |
| Disk image size | 3.2 MB; main binary 4.5 MB |
| Signing | Ad-hoc, no Developer ID, not notarized |
| First seen | VirusTotal, 27 November 2026, zero detections |
| Command prefix | rra: (for example rra:steal) |
| Attribution | None; Jamf found no operator panel or sibling builds |

## How was LawfulRAT discovered?

Jamf found it during routine monitoring of executables on VirusTotal, the file scanning service. The same byte-identical disk image was uploaded four times in roughly 56 hours, from four countries, under four unrelated names: Modular Character Mega Bundle, LX480Essentials, Tracery and NormalScanner.

Jamf's reading is that the delivery side renames the file at download time, a pattern common on fake and cracked-software sites. It did not recover the download page, and VirusTotal recorded no in-the-wild URL. SecurityOnline, which covered the report on 8 December, notes that the number of victims is unknown.

### Why the TradingView icon?

TradingView is a popular charting platform for traders, and traders are the people most likely to hold crypto wallets. Jamf points to an earlier case: in August 2026 SafeDep reported a fake TradingView installer pushed through a YouTube ad. Jamf is careful to say that campaign used a different payload and different command servers, so the overlap is in the lure, not the operator.

## How does LawfulRAT infect a Mac?

The disk image mounts as SystemInstall and shows a plain drag-to-Applications layout with SystemInstall.app. There are no instructions. The app is ad-hoc signed, meaning it carries a signature with no developer identity behind it, and its signing identifier borrows the com.apple. prefix to look like Apple code.

Because the app is neither Developer ID signed nor notarized, Gatekeeper, the macOS check that blocks untrusted downloads, refuses the first launch. The victim has to open System Settings, Privacy and Security, and click Open Anyway. That single click is the whole infection requirement.

<figure>
  <img src="/assets/images/experimental/lawfulrat-macos-rat-tradingview-infection-chain.svg" alt="Eight-step chain from the fake TradingView disk image to operator tasking over mutual TLS" width="1200" height="675" loading="lazy">
  <figcaption>One Gatekeeper override is enough for LawfulRAT to install four layers of persistence and phone home. Data: Jamf Threat Labs.</figcaption>
</figure>

### Step by step, as Jamf observed it

Jamf detonated the sample on a macOS 27.2 virtual machine with Endpoint Security logging. At a conceptual level:

1. The app takes a single-instance lock in a folder named com.apple.updateservice under Application Support.
2. After a ten-second pause it copies itself into that folder as a file named core.
3. It writes and loads a LaunchAgent, appends a line to the user's .zshrc, and creates three Git hooks.
4. It writes a repair script and a second LaunchAgent that runs it every 300 seconds.
5. It reads hardware identifiers with ioreg to build a device ID and resolves its relay host.
6. launchd starts core, which connects to the relay on port 443 and waits.

In Jamf's second run, core held one idle connection for 13 minutes. Within a couple of hours a Screen Recording permission prompt for core appeared, which Jamf reads as the operator most likely tasking the agent.

## How does LawfulRAT stay on the machine?

A LaunchAgent is a small property list file that tells macOS to start a program when the user logs in. LawfulRAT uses one, but does not trust it alone.

| Mechanism | Location | What it does |
|---|---|---|
| LaunchAgent | ~/Library/LaunchAgents/com.apple.updateservice.plist | Starts core at login, restarts on error |
| Shell profile | One line appended to ~/.zshrc | Relaunches when a terminal opens |
| Git hooks | ~/.githooks/ (post-checkout, pre-commit, post-merge) | Relaunches on everyday Git use |
| Repair job | ~/Library/LaunchAgents/com.apple.updateservice.repair.plist | Every 300 seconds, recreates anything missing |

The Git hooks trick targets developers. Git is pointed at the new hooks folder globally, so every commit, checkout or merge in any repository restarts the agent. A side effect Jamf highlights: a repository's own hooks in .git/hooks stop running, which may be the first thing a developer notices.

### The bugs in the repair script

Jamf found two mistakes. The restore-binary branch copies the script itself over core, so on the first run core ended up byte-identical to the repair script. A quoted heredoc also means a restored plist contains literal placeholder text instead of real values. The design is redundant; the execution is sloppy.

## How does LawfulRAT talk to its operator?

The agent connects over TLS to a relay, upgrades to a WebSocket with browser-like headers, and then opens a second, mutually authenticated TLS session inside that WebSocket to a hub. Mutual TLS means both sides present certificates. The agent trusts only a private certificate authority named RRA-Hub-Inner-Server-CA.

Jamf found the client private key embedded in plaintext in the binary, so every agent from this build likely shares one client identity, RRA-Shared-Agent. Victims are told apart by a device ID derived from the hardware UUID and serial number. Messages use a compact binary format with 35 message types.

Both relay domains sit behind Cloudflare. The IP addresses Jamf saw, 188.114.96[.]0 and 188.114.97[.]0, are shared Cloudflare addresses, and Jamf warns they are not reliable indicators on their own. A separate live-control channel uses a support. prefix; passive DNS showed support[.]serevantaitalio[.]pro.

<figure>
  <img src="/assets/images/experimental/lawfulrat-macos-rat-tradingview-timeline.svg" alt="Timeline from relay domain registration in September 2026 to Jamf's report in December" width="1200" height="675" loading="lazy">
  <figcaption>The infrastructure was ready almost three months before the sample surfaced. Data: Jamf Threat Labs.</figcaption>
</figure>

## What can LawfulRAT do?

Jamf recovered 785 encrypted strings by reimplementing the malware's own string decryption. Each string has its own 64-bit seed, so there is no single key to pull out. From those strings, imports and partial decompilation, Jamf rebuilt the command set. It stresses that it did not see the operator issue any of these commands.

### The hidden desktop

A hidden virtual network computing (HVNC) feature runs programs on a desktop the user cannot see. LawfulRAT creates a virtual display through a private macOS API, hardcoded at 1920x1080 and 60 Hz and named HVNC Display. If the display will not come online, it reports a macOS 26+ limitation and falls back to windows placed far off-screen.

The browser command launches Chrome, Brave, Edge or Opera with remote debugging enabled and a copy of the victim's profile. Through the Chrome DevTools Protocol the operator can navigate, type, click, run JavaScript, take screenshots and inject cookies. The victim's real browser stays untouched on screen.

### Theft, phishing and surveillance

The rra:steal command runs a full collection pass and zips the results in ~/Library/Updates, a folder macOS does not create by default.

<figure>
  <img src="/assets/images/experimental/lawfulrat-macos-rat-tradingview-steal-targets.svg" alt="Bar chart of named theft targets led by 16 crypto wallets and keystores" width="1200" height="675" loading="lazy">
  <figcaption>Crypto wallets dominate the named targets, but developer and cloud secrets come second. Data: Jamf Threat Labs.</figcaption>
</figure>

| Category | Named targets |
|---|---|
| Browsers | Chrome, Chromium, Brave, Edge, Opera, Opera GX, Firefox, Safari cookies |
| Keychains | Login and System, via the security tool |
| Password managers | 1Password, Bitwarden, KeePassXC |
| Wallets | Exodus, Electrum, Ledger Live, Trezor Suite, Sparrow, MetaMask and others |
| Messaging | Telegram, Signal, Session, Discord, Apple Notes, Messages |
| Developer secrets | ~/.ssh, ~/.gnupg, ~/.aws, ~/.kube, ~/.docker, ~/.npmrc, .env files |

Other commands show a fake dialog saying Software Update needs your password, checked locally against the real account; fake Ledger Live and Trezor Suite recovery phrase prompts; a keylogger helper that writes to a hidden file for 120 seconds at a time; a clipboard watcher that swaps crypto addresses; plus screenshots, webcam, microphone, file transfer and shell access.

## What LawfulRAT cannot do (the honest part)

LawfulRAT is capable, but it is not magic, and the report shows real limits:

- **It needs a user click.** Without the Open Anyway override, nothing runs.
- **Privacy prompts still apply.** Screen Recording, Accessibility and Input Monitoring each need consent. The malware can trigger the prompts and open the right settings pane, but Jamf says the victim must be at the keyboard to toggle them, and it did not observe how operators get past that.
- **Its Finder file-access trick is dead.** Asking Finder to copy protected files no longer works on recent macOS, and the error path is empty, so it fails silently.
- **The code is buggy.** The repair script can overwrite the main binary with itself.
- **One shared client key.** Every agent from this build presents the same certificate, which is a gift to anyone writing network detections.

## How does LawfulRAT compare with similar malware?

Hidden-desktop malware is common on Windows and rare on the Mac. We covered a Windows example in our [PavokwiLoader HVNC analysis](/experimental/pavokwiloader-malware-hvnc-browser-stealer/), and the delivery pattern echoes the [fake GitHub repositories pushing Windows app lures](/experimental/fake-github-repos-windows-apps-clickfix/).

| Feature | LawfulRAT (Jamf) | PavokwiLoader (OALABS) | Commodity macOS stealers |
|---|---|---|---|
| Platform | macOS | Windows | macOS |
| Lure | Fake TradingView installer | Cracked software, fake unlock tools | Varies, often ClickFix or cracked apps |
| Hidden browser session | Yes, virtual display plus DevTools | Yes, hidden desktop with cloned browser | No |
| Long-term persistence | Four mechanisms | Varies by build | Often minimal |
| Main goal | Live remote use of accounts | Session and credential theft | Grab and exfiltrate once |

Jamf names MacSync and AmnesiaStealer as the stealers whose targets overlap. The shift worth noting is from one-shot theft to live access, which defeats protections that bind a session to the original device.

## Who is affected and how do you check exposure?

The obvious risk group is people who download trading, crypto and creative tools from unofficial sites, given the TradingView icon and the file names seen. Developers face extra exposure because of the Git hooks and the theft of SSH, cloud and Kubernetes credentials. Jamf has not published victim numbers or locations beyond the four upload countries.

Quick checks on a Mac:

1. Does ~/Library/Application Support/com.apple.updateservice/ exist? Apple does not use that path for user software.
2. Are com.apple.updateservice.plist or com.apple.updateservice.repair.plist in ~/Library/LaunchAgents?
3. Is there a ~/.githooks folder, and is Git's global hooks path set when you never set it?
4. Is there a ~/Library/Updates folder, especially with hidden .kls or .klh.lock files?
5. Does ~/.zshrc contain a line you did not add?

## How do you detect LawfulRAT?

### Endpoint signals

- **Process telemetry:** a binary named core running from the com.apple.updateservice folder; ioreg executed shortly after a new app launch; /usr/bin/security dump-keychain or find-generic-password run by a non-Apple process.
- **Browser abuse:** Chrome, Brave, Edge or Opera started with --remote-debugging-port and a --user-data-dir pointing at a copied profile, launched by something other than the user's normal shell or IDE.
- **Persistence:** new files in ~/Library/LaunchAgents with com.apple. names that are ad-hoc signed. Jamf suggests hunting for the string AfterInitialLaunch in LaunchAgent plists, a key launchd does not recognise.
- **Phishing dialogs:** osascript showing a password dialog with the Software Update wording, followed by dscl validation.
- **Clipboard:** repeated pbpaste and pbcopy calls from a background process.

### Network signals

- DNS lookups for support[.]serevantaitalio[.]pro or similar support.-prefixed relay names.
- Long-lived WebSocket sessions on 443 from an unsigned process. Do not block the Cloudflare IPs alone.
- TLS certificates naming RRA-Hub-Inner-Server-CA or RRA-Shared-Agent if you can inspect inner sessions.

Jamf did not publish a MITRE ATT&CK mapping. Our own mapping of the observed behaviour, for hunting: T1543.001 (Launch Agent), T1546.004 (Unix shell configuration modification), T1555.001 (Keychain), T1539 (steal web session cookie), T1056.001 (keylogging), T1056.002 (GUI input capture), T1115 (clipboard data) and T1071.001 (web protocols for command and control). See the Jamf report for the full indicator list.

## How do you mitigate LawfulRAT?

1. **Block the Gatekeeper override for managed users.** On managed Macs, restrict installs to notarized software and remove the ability to click Open Anyway where possible.
2. **Remove persistence in the right order.** Unload and delete the repair LaunchAgent first, then the main LaunchAgent, the support folder, the .zshrc line, the ~/.githooks folder and the global hooks setting.
3. **Treat the Mac as compromised.** Rotate keychain passwords, browser-saved passwords, SSH keys, cloud and Kubernetes credentials and API tokens from a clean device, and revoke active browser sessions.
4. **Move wallet funds.** If a hardware wallet recovery phrase was typed into any prompt, that wallet is lost; move funds to a new seed.
5. **Audit privacy permissions.** Review Screen Recording, Accessibility, Input Monitoring and Full Disk Access lists for unknown entries.
6. **Hunt across the fleet.** Search EDR telemetry for the paths and browser flags above; Jamf customers can set threat prevention and web protection to Block and Report, as Jamf recommends.

## Open questions

- **Delivery:** no download page or in-the-wild URL has been found.
- **Real use:** Jamf did not see the operator issue commands, so the command list is reconstructed from code.
- **Victims:** no count or region beyond four upload countries.
- **The lawful label:** it appears once, and Jamf did not fully trace how the support session ties to it.
- **Wording:** The Hacker News recap describes the malware as posing as system components, while Jamf and SecurityOnline emphasise the TradingView lure. Both are true: the outer lure is TradingView, the installed files use Apple-style names.

For more on how stealers mix lures and persistence, see our [ClickFix EtherHiding macOS analysis](/experimental/clickfix-etherhiding-campaign-macos-rtkaudioservice/).

## The bottom line

LawfulRAT shows macOS malware moving from grab-and-go theft to live, hidden control of a victim's real browser. It still depends on one Gatekeeper override and on privacy prompts the victim must approve, so blocking unsigned installs and hunting for its com.apple.updateservice persistence are the fastest wins.

## Sources

- [Jamf Threat Labs: LawfulRAT, a Rust-based macOS RAT](https://www.jamf.com/blog/lawfulrat-macos-rat/)
- [SecurityOnline: LawfulRAT macOS RAT brings hidden desktop control to Macs](https://securityonline.info/lawfulrat-macos-rat-rust-malware/)
- [The Hacker News: weekly recap, 7 December 2026](https://thehackernews.com/2026/12/weekly-recap-exchange-0-day-iphone.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
