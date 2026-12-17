---
title: "Telemancon APT: Spyware and a GPS-Logging Aid Site"
short_title: "Telemancon APT"
description: "Telemancon APT, also called Herald Werewolf, hides its TMCShell C2 in daily Telegram channels and ran an aid site that logged Russian soldiers' GPS positions."
date: 2026-12-17
order: 450
image: /assets/images/experimental/telemancon-apt-tmcshell-kisme-aid-site-gps.png
image_alt: "Telemancon APT report: TMCShell backdoor, KisMe Android spyware and a GPS-logging humanitarian aid site"
tags: [Telemancon, Herald Werewolf, TMCShell, KisMe, Telegram C2, threat intelligence, espionage]
tldr:
  - "Malspark reported on 14 December 2026 that Telemancon, also tracked as Herald Werewolf, uses a new TMCShell backdoor variant against suppliers of the Russian military."
  - "The backdoor turns the date into Telegram channel names and reads a signed C2 address from the channel description. A live, correctly signed channel existed on 13 December 2026."
  - "The same operator runs KisMe, an unreported Android spyware posing as a partner phone-pairing app, and a humanitarian aid site whose later version asks every visitor's browser for a precise GPS position."
  - "Malspark links the three with high confidence through one signing key, shared servers and one certificate, and assesses with medium confidence that the operator is Ukraine-aligned."
faq:
  - q: "What is Telemancon?"
    a: "Telemancon is an espionage group that has targeted Russian industrial and defence organisations since at least February 2023. F6 named it in March 2025, Positive Technologies tracks it as Herald Werewolf, and Kaspersky calls its backdoor Telemos."
  - q: "Is Herald Werewolf the same as Telemancon?"
    a: "Yes. Malspark's 14 December 2026 report says Telemancon (F6), Herald Werewolf (Positive Technologies) and the Telemos backdoor described by Kaspersky all refer to the same activity."
  - q: "What is the TMCShell backdoor?"
    a: "TMCShell is a PowerShell backdoor used by Telemancon. It has no built-in commands of its own: it fetches PowerShell scripts from its C2 server, runs them and sends the output back over TLS."
  - q: "How does TMCShell use Telegram for command and control?"
    a: "The new variant generates Telegram channel names from the UTC date, loads each channel's public preview page and reads a 96-byte signed record from the channel description. The record holds the C2 address, port and the fingerprint of the server certificate."
  - q: "What is KisMe Android spyware?"
    a: "KisMe is a Russian-language Android app that presents itself as a way to pair two partners' phones. According to Malspark, it reads contacts, location, photos, videos and notifications, and its March 2026 build adds a reverse SOCKS proxy. An earlier build was called wetdesire."
  - q: "What was the Pomogi Svoim aid site?"
    a: "Pomogi Svoim, meaning Help Your Own, presented itself as a volunteer effort sending aid to Russian soldiers. Malspark found it ran on the operator's servers, and a successor site from August 2025 collected device details, the real IP behind a VPN and asked for a precise GPS position."
  - q: "Who is behind Telemancon?"
    a: "No vendor names a state. Malspark assesses with medium confidence that the operator is aligned with Ukraine, mainly because of the effort to locate Russian soldiers, and says the evidence does not point to a specific agency."
  - q: "How can defenders detect TMCShell?"
    a: "Malspark recommends PowerShell Script Block Logging (event 4104), hunting for scheduled tasks with 48 or more daily triggers, file handlers that pipe a file into PowerShell, double-extension .docx.lnk shortcuts from Telegram downloads, and non-browser requests to random-looking t.me pages."
---

A charity page that asks every visitor for their exact GPS position is not a charity page. Malspark found one on the same servers as an espionage backdoor and an Android "partner pairing" app that reads contacts, photos and location.

Telemancon, also tracked as Herald Werewolf, is an espionage group that has spied on Russian defence suppliers since at least 2023. Malspark first reported its newest tooling on 14 December 2026: a new variant of the TMCShell PowerShell backdoor that finds its server through Telegram channels named after the date, plus an unreported Android spyware called KisMe and a humanitarian aid site for Russian soldiers. The research, written by Düzgün, ties all three to one operator and assesses with medium confidence that the operator is aligned with Ukraine.

The group is not new: F6 named it in March 2025. What is new is the Telegram-based variant, live infrastructure seen on 13 December 2026, and the move from factories to soldiers.

* TOC
{:toc}

## What is the Telemancon APT?

Telemancon is a state-aligned espionage group, in F6's description, that targets Russian industrial organisations, mainly in mechanical engineering and the defence supply chain. An APT, or advanced persistent threat, is a group that runs long, targeted intrusions rather than smash-and-grab crime.

Three vendors track the same activity under different names, which matters if you are searching threat feeds:

| Name | Who uses it | Refers to |
|---|---|---|
| Telemancon | F6 (March 2025) | The group |
| Herald Werewolf | Positive Technologies | The group |
| Telemos | Kaspersky (APT trends, Q2 2024) | The backdoor |
| TMCShell | F6, Malspark | The PowerShell backdoor |
| TMCDropper | F6 | C++ and C# droppers |

According to Malspark, the operator has been active from February 2023 to at least December 2026 and seeks two things: prices and delivery schedules of military products, and the units, needs and locations of soldiers. The sample analysed was uploaded to MalwareBazaar on 10 December 2026, and every C2 server has been a Kamatera VPS in Tel Aviv.

<figure>
  <img src="/assets/images/experimental/telemancon-apt-tmcshell-kisme-aid-site-gps-key-numbers.svg" alt="Four figures: 215 Telegram channel names, 1,769 signed pages, 19 C2 addresses and a 512-bit key" width="1200" height="675" loading="lazy">
  <figcaption>One signing key and a small, predictable set of channel names sit at the centre of the operation. Data: Malspark.</figcaption>
</figure>

## Who does Telemancon target?

Telemancon targets companies that supply the Russian military, and, through separate tools, soldiers and their families. Malspark found that the decoy documents are real procurement paperwork from Russia's state defence order, the system through which the government places military contracts.

### Real documents as lures

Several lures were turned into decoys within days of their own creation. Malspark concludes the operator likely holds genuine correspondence taken from earlier victims' mailboxes and reuses it against the next targets.

Companies named in the lures include the press maker Severny Press, the Kursk maker of mobile power units Elektroagregat and the aviation electrical equipment maker UAPO. One lure concerns the wheeled 2S35 howitzer, whose chassis is made by KamAZ. From mid-2025 the lures switched to humanitarian aid waybills and stock lists for military units.

## How does the TMCShell infection chain work?

The new TMCShell variant arrives as a Windows shortcut disguised as a register of waybills for humanitarian goods. Malspark says lures were most likely sent over Telegram. With a Word icon and the double extension `.docx.lnk`, the file looks like a normal document once Windows hides the final extension.

<figure>
  <img src="/assets/images/experimental/telemancon-apt-tmcshell-kisme-aid-site-gps-infection-chain.svg" alt="Eight-step TMCShell chain from a fake waybill shortcut to PowerShell commands over TLS" width="1200" height="675" loading="lazy">
  <figcaption>The whole chain lives inside one shortcut file, and the C2 address never appears in the code. Data: Malspark.</figcaption>
</figure>

### Stage 1: a shortcut that carries its own script

Opening the shortcut starts a minimised `cmd.exe` with a short PowerShell expression broken up with caret characters. That expression finds the shortcut by name, reads it as text and runs about 16 KB of PowerShell stored after the shortcut structure, where the Windows properties dialog does not show it.

The chain fails silently if the file is renamed, which also defeats sandboxes that rename submitted files.

### Stage 2: checks before anything visible happens

The first stage switches off AMSI, the Antimalware Scan Interface that lets antivirus products inspect scripts. It then exits if the local disks total less than 210 GB, which rules out most analysis virtual machines.

Next it pulls the decoy from a humanitarian aid ZIP, checking the Telegram Desktop downloads folder first, opens it, waits for two mouse movements and writes the second stage under `%ProgramData%` as a hidden `.omwb` file.

### Stage 3: persistence that depends on the antivirus

Persistence takes one of two paths, depending on whether 360 Total Security is installed:

- **With 360 Total Security:** a small VBScript runs the second stage from a scheduled task with 48 daily triggers, one every half hour, with a start date one to five years in the past.
- **Without it:** a file handler for `.omwb` feeds the file to PowerShell, a Run value starts it at logon, the console window is moved off screen, and the machine is forced to restart after an hour.

The reboot, not the first stage, starts the backdoor, so Malspark advises cleaning a suspected machine before it restarts.

## How does TMCShell find its C2 through Telegram?

The backdoor generates Telegram channel names from the current UTC date, opens each channel's public preview page on t.me, and reads a signed C2 record from the channel description. This is a dead drop resolver: the malware reads its real server address from a public service instead of carrying it in the code.

### A domain generation algorithm, applied to Telegram

A domain generation algorithm, or DGA, turns the date into a list of names that changes daily, so the operator knows where victims will look while defenders cannot block a single address. TMCShell applies the idea to Telegram channel names of 8 to 15 lowercase letters.

The seed uses only the sum of the day, month and year. Malspark points out the weakness: the 730 days of 2025 and 2026 reduce to 43 distinct sums, which with the default settings yield only 215 channel names. Defenders can compute the same list, and Malspark publishes it in its report's appendix.

A multiplier in the formula comes from the registry value `RestrictImplicitCharsetCollection` and defaults to 321 when the value is missing, which is normal.

### A signed record tied to the channel name

The channel description holds a Base64 string that decodes to 96 bytes: a masked IPv4 address and port, a 64-byte RSA signature, and the SHA-1 fingerprint of the certificate the C2 server will present. The signature covers the channel name too, so a valid record copied to another channel fails.

The catch, as Malspark notes, is the key size. The RSA key is only 512 bits, a size that has been publicly factored since 1999. Anyone who factors it could sign their own C2 address and take over infected machines.

### Talking to the server

The backdoor sends 3 to 63 random bytes before a TLS handshake and checks only the certificate fingerprint. One connection fetches a compressed PowerShell script, a second returns the output. There are no built-in commands; everything arrives as PowerShell.

## What changed since F6's March 2025 report?

The changes sit in the parts defenders block first: the C2 lookup, the traffic and the delivery chain.

| Trait | F6, 2025 | New variant, 2026 |
|---|---|---|
| C2 lookup | telegra.ph page named from the date | Telegram channel named from the date |
| Configuration | Encoded address and signature | 96-byte signed record with certificate fingerprint |
| Certificate check | Fixed in advance | Taken from the signed record |
| C2 port | TCP 2022 | Read from the record, above 14000 in the live case |
| Delivery | Dropper as SCR, sometimes in a locked archive | Single shortcut carrying the whole chain |
| Payload folder | `%userprofile%\Contacts\` | `%ProgramData%` |
| Anti-analysis | Exits on Task Manager | Also exits on Performance Monitor |

Malspark's strongest link is cryptographic: of 1,770 signed telegra.ph pages since 2 April 2024, 1,769 verify against the key inside the new variant. A copycat could reuse published code, but not the operator's private key.

## What infrastructure is behind Telemancon?

Malspark counted 19 real C2 addresses since February 2023, all rented Kamatera VPS in Tel Aviv, autonomous system 44709.

<figure>
  <img src="/assets/images/experimental/telemancon-apt-tmcshell-kisme-aid-site-gps-timeline.svg" alt="Timeline of Telemancon activity from February 2023 to Malspark's December 2026 report" width="1200" height="675" loading="lazy">
  <figcaption>The group ran for two years before it was named, and kept operating after. Data: Malspark, F6.</figcaption>
</figure>

### A live channel on 13 December 2026

Of the names generated for 13 December 2026, one existed: a channel with one subscriber, created at 01:00 UTC that day, carrying a correctly signed record. The server it named completed a TLS handshake only when the connection began with the backdoor's random prefix, and its self-signed certificate matched the fingerprint byte for byte.

Three more servers present the same certificate, all at Kamatera in Tel Aviv and unrecorded by internet scanners. Malspark assesses with medium confidence that the four form a pool the operator picks from.

## What is KisMe Android spyware?

KisMe is an Android spyware with a Russian-language interface that presents it as an app for pairing two partners' phones. Malspark says it has not been described publicly before, and antivirus products flag later builds only under generic spyware names.

VirusTotal holds three builds: wetdesire (December 2023) and KisMe (June 2024, March 2026). Per Malspark, the app:

- reads contacts, location, photos, videos and notification content;
- collects device identifiers and receives Firebase push messages that can carry instructions;
- in the March 2026 build, adds background location and a native library, `librevsocks.so`, that points to a reverse SOCKS proxy for routing traffic through the phone.

The link to TMCShell is infrastructure: a certificate for a KisMe domain appeared on three earlier TMCShell C2 servers while each was the active C2. Malspark assesses with high confidence that one operator runs both. How KisMe reaches victims is not known.

## How did the aid site track soldiers?

The aid site, Pomogi Svoim ("Help Your Own"), presented itself as the headquarters of a volunteer effort sending humanitarian aid to Russian soldiers. Its domains were registered on 28 and 29 May 2024 and from 30 May pointed to a server that presents the TMCShell certificate today.

### Version one: the messenger hand-off

The April 2025 page told soldiers to list what their unit lacked and message coordinators privately, who could then learn each soldier's identity, unit, needs and delivery location.

### Version two: GPS before the first click

In August 2025 a successor site appeared, registered the same day as a partner site called Zashchitnik ("Defender") and served through the same Cloudflare account. Every page ran a script that, before any click, sent the browser, operating system, languages, time zone and hardware details to the server, used WebRTC to learn the real IP address behind a VPN, and asked the browser for a precise GPS position.

Cyber Press stresses that the location request alone does not prove the site obtained GPS data from every visitor. Malspark assesses with high confidence that the sites ran on the operator's infrastructure, and found no direct evidence that they delivered KisMe or TMCShell.

## Who is behind Telemancon?

No public source names a state. Malspark assesses with medium confidence that the sponsor is aligned with Ukraine and says the evidence does not point to a specific agency. It reached that view with analysis of competing hypotheses, a method that scores each hypothesis against the same evidence and prefers the one with the fewest contradictions.

<figure>
  <img src="/assets/images/experimental/telemancon-apt-tmcshell-kisme-aid-site-gps-attribution.svg" alt="Bar chart of evidence items contradicting five sponsor hypotheses for Telemancon" width="1200" height="675" loading="lazy">
  <figcaption>In Malspark's table, no evidence item contradicts a Ukraine-aligned state sponsor. Data: Malspark.</figcaption>
</figure>

Malspark's main reasons: locating soldiers serves a party at war with Russia, the group has never extorted, leaked or wiped anything, and Russian-language tools argue against Chinese or North Korean operators. It also disputes Positive Technologies' earlier pointer to China, noting that WPS Office metadata in a June 2025 decoy carries the Russian language code 1049.

Treat this as one researcher's assessment, not a settled fact. Aggregators such as Threadlinqs label the actor "Telemancon (Ukraine)", which is firmer wording than the report itself uses.

## How does this compare with earlier dead drop C2?

None of the individual tricks is new, Malspark notes, but no earlier report combines date-generated Telegram names, a signature bound to the channel name and a certificate fingerprint taken from the signed message.

| Malware | Year | Public service | How the lookup name is chosen |
|---|---|---|---|
| Flashback (macOS) | 2012 | Twitter hashtag | Generated from the date |
| HAMMERTOSS (APT29) | 2015 | Twitter handle | New handle generated every day |
| Vidar stealer | 2022 | Telegram channel description | Fixed channel names |
| TMCShell variant | 2026 | Telegram channel description | Generated from the date, record signed with the channel name |

The same idea of hiding a server address in a public service shows up in our breakdown of [Overlord RAT, which reads its C2 from Solana blockchain memos](/experimental/overlord-rat-solana-blockchain-c2-uat-12643/), and in [GitDoor, which hides espionage commands in GitHub commit history](/experimental/gitdoor-espionage-commands-github-commit-history/).

## How to detect TMCShell and KisMe

Detection rests on behaviour, because the code holds no IP address or domain. Malspark's report includes four YARA and eight Sigma rules; the points below are its published recommendations.

### Windows endpoint signals

- PowerShell Script Block Logging, event ID 4104. The script decodes and runs line by line, so decoded lines appear as separate blocks.
- `cmd.exe` launched from a `.docx.lnk` shortcut, especially one opened from the Telegram Desktop downloads folder.
- File handlers under `HKCU\Software\Classes` that combine `type` and `powershell`, and Run values pointing at a non-executable file.
- Scheduled tasks created by users with 48 or more daily triggers and a start date years in the past.
- Hidden `.omwb` files under `%ProgramData%` and logs under `%APPDATA%\tel`.

### Network signals

- PowerShell or any non-browser process requesting t.me pages with random-looking names of 8 to 15 lowercase letters. The channel names in Malspark's appendix can be searched for directly.
- TLS sessions that do not start at the first byte of the connection, to servers presenting the self-signed certificate fingerprint Malspark lists.

### ATT&CK techniques

Threadlinqs' mapping of the report includes T1036.007 (Double File Extension), T1059.001 (PowerShell), T1053.005 (Scheduled Task), T1546.001 (Change Default File Association), T1102.001 (Dead Drop Resolver), T1568.002 (Domain Generation Algorithms), T1430 (Location Tracking) and T1636.003 (Contact List). The sample's SHA-256 on MalwareBazaar starts with `4d1853268dda`; use the Malspark report for the full indicator tables.

## What should defenders do?

1. **Turn on PowerShell Script Block Logging** wherever you could be targeted, and keep the logs centrally.
2. **Block double-extension shortcuts** from messenger download folders, and show file extensions by default.
3. **Hunt the persistence artefacts** listed above, and search proxy logs for the published channel names.
4. **Block the C2 addresses, certificate fingerprint and Android domains** in Malspark's Tables 6 and 9, and check staff phones for `com.axm.kisme`.
5. **Clean before reboot.** Remove the Run value, file handler, scheduled task and second-stage file before restarting, and keep `%APPDATA%\tel` for investigation.

The broader lesson on messenger-delivered lures also runs through our look at the [Azalea Agent RAT campaign against Ukraine](/experimental/azalea-agent-rat-ukraine-phishing/), which shows the same conflict from the other side.

## What is still unknown?

- **How KisMe reaches victims.** Malspark says the report does not establish who installed it; the partner-app pretext as a way to approach soldiers is only a low-confidence assessment.
- **Whether the aid site collected GPS data at scale.** The script asks for it, but browsers prompt first, and no victim count is published.
- **Who the operator works for.** The Ukraine-aligned assessment is medium confidence and names no agency. Positive Technologies earlier pointed toward China, a view Malspark disputes.
- **Independent confirmation.** At the time of writing, coverage by Cyber Press, Mallory and others is based on Malspark's report; no second vendor has published its own analysis of the new variant.

## The bottom line

Telemancon has moved from reading defence suppliers' paperwork to locating the soldiers who use the equipment, with a backdoor, an Android app and a charity site run from the same servers. Its Telegram C2 scheme is clever but brittle: only 215 predictable channel names over two years and a 512-bit signing key. Defenders who log PowerShell and watch for random t.me lookups from non-browser processes have a realistic chance of catching it.

## Sources

- [Malspark: APT Group Telemancon Spies on Russian Arms Makers and Soldiers With TMCShell and KisMe (14 December 2026)](https://malspark.com/blog/telemancon-russian-arms-makers-soldiers/)
- [Cyber Press: Hackers Turn Russian Soldiers' Aid Website Into GPS Tracking Trap](https://cyberpress.org/hackers-weaponize-russian-aidsite/)
- [Mallory: Telemancon Espionage Operation Targeted Russian Defense Firms and Soldiers](https://mallory.ai/stories/01a275be-3dfa-7b4f-b588-01ed1eea1433)
- [Threadlinqs: Telemancon (Herald Werewolf) Espionage Campaign, TL-2026-8531](https://intel.threadlinqs.com/threat/TL-2026-8531)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
