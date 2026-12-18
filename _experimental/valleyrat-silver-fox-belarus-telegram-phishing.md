---
title: "Silver Fox ValleyRAT Hits Belarus via a Telegram Lure"
short_title: "Silver Fox ValleyRAT"
description: "Silver Fox ValleyRAT reached Belarus: Kaspersky traced a Telegram 'urgent purchase order' ZIP to a RAT still built to steal Chinese QQ and TIM data."
date: 2026-12-18
order: 484
image: /assets/images/experimental/valleyrat-silver-fox-belarus-telegram-phishing.png
image_alt: "Silver Fox ValleyRAT infection in Belarus that began with a Telegram archive posing as a purchase order"
tags: [Silver Fox, ValleyRAT, Winos 4.0, Kaspersky, threat intelligence, Telegram phishing, DLL sideloading]
tldr:
  - "Kaspersky first published on 15 December 2026 that a Belarusian organisation was infected with ValleyRAT, also called Winos 4.0, in October 2026. It links the activity to the Silver Fox group with medium confidence, according to The Record."
  - "The lure was a Telegram message carrying a ZIP named, in Russian, 'urgent purchase order'. A shortcut file inside ran PowerShell that fetched signed Tonghuashun and VMware binaries and used them to sideload malicious DLLs."
  - "The malware was not adapted for Belarus: it still targets QQ and TIM, Chinese messengers few people in Belarus use. Kaspersky saw a similar chain on hosts in China, without the Telegram step."
  - "Defenders should watch for chgport.exe or vmtoolsd.exe running from AppData, a Run value such as ChgUpSvc, rundll32.exe with no arguments, and traffic to 137.220.155.23 on port 8088."
faq:
  - q: "What is ValleyRAT?"
    a: "ValleyRAT is a Windows remote access trojan that gives an attacker remote control of an infected computer: running commands, taking screenshots, collecting system information and installing more software. Kaspersky and Check Point also call it Winos or Winos 4.0, and Malpedia lists Winos as an alias."
  - q: "Who is Silver Fox?"
    a: "Silver Fox is a threat group that researchers link to ValleyRAT. The Record describes it as active since at least 2022, financially motivated, focused on Chinese speakers and later seen in Russia, India and South Africa. The Record also lists the names Void Arachne and SwimSnake for it."
  - q: "Who was targeted in Belarus?"
    a: "Kaspersky has not named the organisation. Its report and press release describe one victim in Belarus, infected in October 2026, after someone opened a malicious archive received over Telegram."
  - q: "Is Silver Fox a Chinese state group?"
    a: "The sources do not say so. Kaspersky attributes the Belarus activity to Silver Fox with medium confidence, as reported by The Record, and notes that ValleyRAT is used by multiple groups. The Record's headline calls the attackers suspected Chinese hackers; Kaspersky's press release makes no country attribution."
  - q: "How does the Silver Fox ValleyRAT infection work?"
    a: "A ZIP sent on Telegram contains a shortcut that runs obfuscated PowerShell. That script downloads a second archive into AppData, then starts two signed programs that load malicious DLLs. One DLL sets autostart, the other decrypts shellcode, injects it into rundll32.exe and pulls the ValleyRAT modules from the C2 server."
  - q: "How do I detect ValleyRAT from this campaign?"
    a: "Look for chgport.exe or vmtoolsd.exe running from %APPDATA%\\Adobe, a new Run key value pointing to chgport.exe, rundll32.exe started without parameters, new values under HKCU\\Console, and connections to 137.220.155.23:8088 or 82.23.246.75. Kaspersky's report lists all hashes and indicators."
  - q: "Why does it matter that the malware targets QQ and TIM in Belarus?"
    a: "It suggests the operators reused their usual toolkit without adapting it. Kaspersky reads the case as a sign the same multistage chain could reach other countries, with only the messenger lure changed."
---

A Telegram message with a ZIP file called "urgent purchase order" was enough to put the ValleyRAT remote access trojan inside an organisation in Belarus. The malware never even bothered to fit in: it still hunts for data from QQ and TIM, two Chinese messengers that hardly anyone in Belarus uses.

Silver Fox ValleyRAT is the pairing at the centre of this case: Kaspersky first reported on 15 December 2026 that ValleyRAT, a remote access trojan also known as Winos 4.0, infected a Belarusian organisation in October 2026, and it links the activity to the Silver Fox group with medium confidence, according to The Record. In plain terms, Silver Fox, which earlier reports place mostly in Asia and Russia, appears to have reached Eastern Europe using Telegram as the delivery channel.

Kaspersky has not named the victim. The Record covered the report on 17 December 2026.

* TOC
{:toc}

## What is ValleyRAT (Winos 4.0)?

ValleyRAT is a Windows remote access trojan. A remote access trojan, or RAT, is malware that lets an attacker control an infected computer remotely, as if they were sitting at it.

Kaspersky's report labels the module it found "Winos 4.0", and Check Point's 2025 research describes ValleyRAT as also known as Winos. The Malpedia malware encyclopedia lists the family as win.valley_rat with the alias Winos.

According to The Record, the version in Belarus can take control of the system, collect system information, capture screenshots, run commands and install more software. Kaspersky's press release adds that it collects data from messengers common in parts of Asia.

ValleyRAT is modular. The first piece that reaches the victim does little on its own; it downloads further modules from the command-and-control (C2) server, the attacker's machine that sends instructions and receives stolen data.

## Who is Silver Fox?

Silver Fox is the threat group that researchers most often tie to ValleyRAT. The Record describes it as active since at least 2022, financially motivated, and focused on Chinese-speaking users before expanding to Russia, India and South Africa. The Record also gives two other names for it: Void Arachne and SwimSnake.

Those names come from different vendors, and their overlap is not perfect. Trend Micro's June 2024 report on Void Arachne, for example, describes Winos 4.0 being spread through fake AI tools, VPN installers and Telegram channels aimed at Chinese speakers, but does not itself use the name Silver Fox. Treat the aliases as "tracked under these names by different researchers", not as proof of one identical team.

### Is Silver Fox a state-sponsored group?

The sources do not say so. Check Point's 2025 research calls it "the Silver Fox APT group" and says its infrastructure was hosted in China. The Record's headline calls the Belarus attackers suspected Chinese hackers. Kaspersky's press release makes no country attribution at all.

### How confident is the attribution?

Medium, as reported by The Record. Kaspersky itself warns that ValleyRAT is used by multiple groups, so the malware alone does not identify the operator. The link rests on several features of the activity matching earlier Silver Fox operations.

<figure>
  <img src="/assets/images/experimental/valleyrat-silver-fox-belarus-telegram-phishing-timeline.svg" alt="Timeline from Trend Micro's 2024 Winos report to Kaspersky's December 2026 Belarus findings" width="1200" height="675" loading="lazy">
  <figcaption>ValleyRAT has been documented for over two years; the Belarus case is the one that moves it into Eastern Europe. Data: Trend Micro, Check Point, CloudSEK, Kaspersky, The Record.</figcaption>
</figure>

## How the Silver Fox ValleyRAT attack worked

Kaspersky's Securelist write-up walks through the chain in detail. The summary below is conceptual and leaves out the exact commands.

### Step 1: the Telegram lure

The victim received a Telegram message with an archive named "срочный заказ на закупку.zip", which translates as "urgent purchase order". Inside was a malicious LNK file, a Windows shortcut that can run a command when opened.

### Step 2: PowerShell downloader

The shortcut ran an obfuscated PowerShell command; Kaspersky notes the strings were reversed to hide them. It downloaded a second archive, Yonhu-55.zip, from 82.23.246[.]75, unpacked it into the user's AppData\Adobe folder and launched two programs from there: chgport.exe and vmtoolsd.exe.

Kaspersky says most of that archive is icon files, added to slow down analysis.

### Step 3: DLL sideloading with signed programs

DLL sideloading is a technique where a legitimate, signed program is placed next to a malicious DLL with the name it expects, so the trusted program loads the attacker's code. Here two signed programs were abused:

| Signed program | Real origin | DLL it loads |
|---|---|---|
| chgport.exe | Tonghuashun component, Hithink RoyalFlush Information Network | LoggerCollector.dll |
| vmtoolsd.exe | VMware Tools, VMware Inc. | gmodule-2.0.dll |

### Step 4: persistence

gmodule-2.0.dll adds chgport.exe to autostart through the Windows Run key. In Kaspersky's sample the value name is ChgUpSvc, and the report says the name varies from sample to sample.

### Step 5: process hollowing

LoggerCollector.dll reads an encrypted file, BBC.bin (PW.bin in some samples), decrypts it with a one-byte XOR key, 0x14, and injects the result into rundll32.exe. Process hollowing is a technique where malware starts a legitimate process and replaces its memory with malicious code, so the code runs under a trusted name.

<figure>
  <img src="/assets/images/experimental/valleyrat-silver-fox-belarus-telegram-phishing-infection-chain.svg" alt="Seven-stage Silver Fox ValleyRAT chain from Telegram ZIP to modules downloaded on port 8088" width="1200" height="675" loading="lazy">
  <figcaption>Every stage before ValleyRAT itself leans on something trusted: Telegram, PowerShell, signed binaries and rundll32.exe. Data: Kaspersky Securelist.</figcaption>
</figure>

### Step 6: shellcode and the second stage

The injected shellcode resolves Windows functions by hash, a trick that hides which APIs it uses, and connects to 137.220.155[.]23 on port 8088. After a short handshake it downloads exactly 307,214 bytes, discards the first 14, decrypts the rest with the XOR key 0x9d and runs it.

### Step 7: ValleyRAT modules

That payload is myABC.dll, which Kaspersky calls the ValleyRAT "Online" module. It updates the C2 configuration and fetches a Login module. Both live in the registry rather than as normal files: the Login module under HKCU\Console\0\d33f351a4aeea5e608853d1a56661059, and the configuration under HKCU\Console\IpDate. The chain ends with the main ValleyRAT module, myDCB.dll.

<figure>
  <img src="/assets/images/experimental/valleyrat-silver-fox-belarus-telegram-phishing-key-numbers.svg" alt="Key figures from the Belarus case: one country, two abused signed apps, XOR key and C2 port" width="1200" height="675" loading="lazy">
  <figcaption>The numbers defenders can act on: two signed programs to watch, one port and two simple XOR keys. Data: Kaspersky Securelist.</figcaption>
</figure>

## Why Belarus is the notable part

Kaspersky researchers told The Record that the choice of victim is notable. Earlier Silver Fox activity sat mostly in Asia and Russia, and earlier lures arrived through phishing emails and messengers such as WeChat, QQ and WhatsApp, according to Kaspersky's press release.

What makes the case odd is how little the attackers adapted. Kaspersky found no Belarus-specific features in the backdoor. It kept its routines for QQ and TIM, which the press release says are not widely used in Belarus, and The Record repeats that point.

Kaspersky also saw a similar infection chain on victim hosts in China, without any Telegram phishing. Only the delivery differed. Its conclusion, in the press release, is that the same multistage model could be reused in other countries with different messengers, and that the tooling may be reaching more targets across the CIS region and Asia.

## Who is affected and how to check your exposure

Kaspersky documents one confirmed victim in Belarus. Any organisation is in scope if staff receive files from outside contacts on Telegram, especially on work machines.

To check exposure:

- Search endpoints for chgport.exe or vmtoolsd.exe running from a user profile path, especially %APPDATA%\Adobe. vmtoolsd.exe belongs in the VMware Tools install folder on virtual machines, not in AppData.
- Look for LoggerCollector.dll, gmodule-2.0.dll, BBC.bin or PW.bin in the same folder.
- Review HKCU and HKLM Run keys for values pointing to chgport.exe.
- Check HKCU\Console for unexpected subkeys and values such as IpDate.
- Search proxy, firewall and NetFlow logs for 137.220.155[.]23 and 82.23.246[.]75.

## How do you detect ValleyRAT?

The chain gives defenders several chances. None of them depends on one hash.

### Endpoint telemetry

- **Shortcut to PowerShell:** an LNK file opened from a Telegram download folder that spawns powershell.exe. Script block logging (Event ID 4104) captures the de-obfuscated command.
- **Signed binary in the wrong place:** a vendor-signed EXE loading an unsigned DLL from the same user-writable folder. Sysmon Event ID 7 (image loaded) shows this.
- **Run key changes:** Sysmon Event ID 13 for new values under CurrentVersion\Run.
- **rundll32.exe with no arguments:** legitimate rundll32 almost always names a DLL and function. One started bare and then making network connections is a strong signal of injection.
- **Registry-stored code:** large binary values written under HKCU\Console.

### Network telemetry

- Outbound TCP to port 8088 from a workstation process such as rundll32.exe.
- A fixed-size download of 307,214 bytes from the same host shortly after infection.

### Indicators and ATT&CK techniques

Kaspersky publishes file hashes, file paths, registry keys, command lines and network indicators in the report. Two examples are the MD5 hashes C49E92F2C497DF4D60E9C20077A0124A (LoggerCollector.dll) and BAE3B3B21B3BC5D97D8EC37E2D897379 (gmodule-2.0.dll). Use the original report for the full list.

The report does not give a MITRE ATT&CK mapping. The behaviours it describes correspond to these techniques (our mapping, not Kaspersky's):

| Behaviour | ATT&CK technique |
|---|---|
| Archive sent via Telegram | T1566.003 Spearphishing via Service |
| Victim opens LNK | T1204.002 User Execution: Malicious File |
| Obfuscated PowerShell | T1059.001 PowerShell, T1027 Obfuscated Files |
| Signed EXE loads rogue DLL | T1574.002 DLL Side-Loading |
| Run key autostart | T1547.001 Registry Run Keys |
| Code injected into rundll32 | T1055.012 Process Hollowing |

## How to defend against Silver Fox ValleyRAT

1. **Block execution from user-writable paths.** Application control (WDAC or AppLocker) that stops executables from running out of AppData would have broken this chain at Step 2.
2. **Restrict LNK and script files from messenger downloads.** Telegram Desktop saves files to a predictable folder; block or alert on shortcut and script execution from it.
3. **Hunt for the indicators above now.** The infection happened in October, so a compromise may already be weeks old.
4. **Constrain PowerShell.** Turn on script block logging and use Constrained Language Mode for standard users.
5. **Alert on known-good binaries in unusual locations.** vmtoolsd.exe and chgport.exe outside their install folders should never be normal.
6. **Train staff on messenger lures.** "Urgent" business documents from new contacts on Telegram deserve the same suspicion as email attachments.
7. **Egress filtering.** Workstations rarely need raw TCP to port 8088 on the internet.

## How this compares with earlier Silver Fox campaigns

The Belarus case reuses familiar Silver Fox habits, especially sideloading through signed programs, but changes the delivery channel and the geography.

| Report | Date | Lure or delivery | Notable trick | Targets |
|---|---|---|---|---|
| Trend Micro (Void Arachne) | Jun 2024 | Fake AI tools, VPN installers, Telegram channels | Malicious MSI installers, SEO poisoning | Chinese-speaking users |
| Check Point | Aug 2025 | Not the focus | Vulnerable signed drivers to kill 192 security processes | Activity seen from late May 2025 |
| CloudSEK | Dec 2025 | Income tax PDF lure | Signed Thunder.exe sideloads libexpat.dll | Indian entities |
| Kaspersky | Dec 2026 | Telegram ZIP, "urgent purchase order" | Signed Tonghuashun and VMware binaries sideload DLLs | One organisation in Belarus |

Check Point's 2025 work stands out for its defence evasion: it describes a Microsoft-signed WatchDog driver abused to terminate security tools, and a one-byte change to the timestamp field that gave the driver a new hash while keeping its signature valid. Nothing similar is described in the Belarus report.

Telegram as a delivery channel is not new for this ecosystem either: Trend Micro already listed Telegram channels in 2024. What is new is a direct, business-themed message in Russian to an organisation outside Asia.

Other recent reports show the same pattern of familiar malware with a changed wrapper. The [Pendlock Rust backdoor](/experimental/pendlock-malware-rust-backdoor-opsagent/) withholds its payload until an operator approves the victim, and [StormBamboo's flood-themed phishing](/experimental/stormbamboo-nepal-flood-phishing-sliver/) used a topical lure to deliver an off-the-shelf Sliver implant. For another case of espionage aimed at the former Soviet region, see [Caspian Raven](/experimental/caspian-raven-hackers-kazakhstan-uzbekistan-espionage/).

## What is still unknown

- **The victim.** Kaspersky has not named the organisation or its sector, so the motive is unclear.
- **Whether data was stolen.** The sources describe the infection chain, not what the operators did afterwards.
- **How many victims exist.** Kaspersky documents one case in Belarus and similar chains in China, without counts. Whether this is isolated is, in the analyst's own words in the press release, still to be determined.
- **The motive.** The Record describes Silver Fox as financially motivated, while Check Point calls it an APT group. A single unnamed victim does not settle which applies here.
- **Who exactly is behind it.** With ValleyRAT used by several groups and attribution at medium confidence, another actor using the same toolkit cannot be ruled out.

## The bottom line

Silver Fox ValleyRAT has reached Belarus through a single Telegram message, and the malware did not even change its Chinese messenger targets to get there. The chain relies on trust at every step: a messenger, signed VMware and Tonghuashun binaries, and rundll32.exe. Block executables in AppData, watch for signed programs in the wrong folder, and treat business files arriving over Telegram as untrusted.

## Sources

- [Kaspersky Securelist: Tracking Silver Fox in Belarus: from messenger phishing to ValleyRAT (15 Dec 2026)](https://securelist.com/valleyrat-targets-belarus/122281/)
- [Kaspersky press release: Silver Fox expands attack geography with new campaign (15 Dec 2026)](https://www.kaspersky.com/about/press-releases/silver-fox-expands-attack-geography-with-new-campaign)
- [The Record: Suspected Chinese hackers use Telegram to target organization in Belarus (17 Dec 2026)](https://therecord.media/belarus-silver-fox-china-malware)
- [Check Point Research: Chasing the Silver Fox: Cat and Mouse in Kernel Shadows (28 Aug 2025)](https://research.checkpoint.com/2025/silver-fox-apt-vulnerable-drivers/)
- [CloudSEK: Silver Fox targeting India using tax-themed phishing lures (24 Dec 2025)](https://www.cloudsek.com/blog/silver-fox-targeting-india-using-tax-themed-phishing-lures)
- [Trend Micro: Void Arachne targets Chinese-speaking users with Winos 4.0 (19 Jun 2024)](https://www.trendmicro.com/en_us/research/24/f/behind-the-great-wall-void-arachne-targets-chinese-speaking-user.html)
- [Malpedia: win.valley_rat](https://malpedia.caad.fkie.fraunhofer.de/details/win.valley_rat)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
