---
title: "Retadup Worm Is Back: 15,000 Hits 7 Years After Takedown"
short_title: "Retadup Worm"
description: "The Retadup worm, wiped from 850,000 PCs in 2019, is spreading again via USB and now delivers CoffeeLoader. Kaspersky blocked it on 15,000 systems in 2026."
date: 2026-11-29
order: 80
image: /assets/images/experimental/retadup-worm-returns-coffeeloader-usb.png
image_alt: "Retadup worm returns seven years after takedown to deliver CoffeeLoader malware"
tags: [Retadup worm, CoffeeLoader, USB malware, Kaspersky, malware loader, threat intelligence, threat detection]
tldr:
  - "Kaspersky reported on 16 November 2026 that the Retadup USB worm, disinfected from more than 850,000 PCs in 2019, is active again."
  - "Someone re-registered Retadup's old command domains in 2024, so infected USB drives left over from years ago now reach live servers that hand out CoffeeLoader."
  - "Kaspersky blocked Retadup infection attempts on about 15,000 systems in the first nine months of 2026, mostly in Peru, Angola, Russia and Bolivia."
  - "The new CoffeeLoader variant decrypts itself on the GPU through OpenGL, persists through a Run key that calls rundll32, and checks payload signatures before running them."
faq:
  - q: "What is the Retadup worm?"
    a: "Retadup is a worm written in AutoIt and AutoHotkey that was first seen in 2017. It copies itself to USB and external drives as hidden files and shortcut (LNK) files, and infects another PC when someone opens that shortcut."
  - q: "Wasn't Retadup taken down in 2019?"
    a: "Yes. In 2019 French law enforcement, working with Avast, took over Retadup's command server and used a flaw in its protocol to make more than 850,000 infected machines remove the worm. Copies on unplugged USB drives were never reached, and in 2024 someone re-registered the old command domains."
  - q: "What is CoffeeLoader?"
    a: "CoffeeLoader is a malware loader first seen around September 2024 and documented by Zscaler ThreatLabz in March 2025. Its job is to download and run other malware, and it is packed with a packer called Armoury that decrypts code on the graphics card to frustrate sandboxes."
  - q: "Who is behind the Retadup revival?"
    a: "Nobody knows. Kaspersky says it could not tell whether the original author or a different actor re-registered the domains, and notes that Retadup's simple command set and encryption would be easy for anyone to reuse."
  - q: "Which countries are affected by the new Retadup activity?"
    a: "Kaspersky says most of the roughly 15,000 systems where it blocked Retadup in the first nine months of 2026 were in Peru, Angola, Russia and Bolivia. The figure counts blocked attempts on Kaspersky-protected systems, not confirmed infections."
  - q: "How do I check a PC for CoffeeLoader?"
    a: "Look for a folder with an eight-hex-digit name under ProgramData or LocalAppData containing a DLL of the same name, a Run key that launches that DLL through rundll32 with the SetCodecs export, and HTTPS requests to a /payload?md5= path. Kaspersky lists the hashes and domains on Securelist."
  - q: "Can plugging in an old USB stick infect my computer?"
    a: "Kaspersky's research report says the infection starts when a user opens the worm's shortcut on the drive, though its consumer blog describes plugging in the stick as enough. Either way, disabling autorun and never opening LNK files from old drives removes the main trigger."
---

A worm that police and a security vendor wiped from more than 850,000 computers in 2019 is infecting machines again. Kaspersky says it blocked the Retadup worm on about 15,000 systems in the first nine months of 2026, and the servers it phones home to now hand out a modern loader called CoffeeLoader.

In short: the Retadup worm is back because someone re-registered its old command-and-control domains in 2024, so copies sitting on forgotten USB drives can once again reach a live server. Kaspersky published the research on Securelist on 16 November 2026 and could not say who is running the servers.

This article explains how a "dead" worm came back, what the new CoffeeLoader variant does, who is exposed and what to look for.

* TOC
{:toc}

## What is the Retadup worm?

Retadup is a Windows worm written in the AutoIt and AutoHotkey scripting languages, first seen in 2017. A worm is malware that spreads on its own, without an attacker steering each new infection.

Retadup spreads through removable media. Once on a PC, it copies itself to every connected USB or external drive as hidden files plus a shortcut (LNK) file. When someone opens the drive on another computer and clicks the shortcut, that computer is infected too.

The worm itself does little damage. Its value to its operators is as a delivery channel: it polls a command server and runs whatever it is told to download.

### What did Retadup deliver before?

Avast's 2019 analysis found that the main payload was a Monero cryptocurrency miner based on XMRig. In some cases the worm also dropped the Stop ransomware and the Arkei password stealer. Avast said most victims were in Spanish-speaking Latin America.

## How was Retadup taken down in 2019?

Avast started tracking Retadup closely in March 2019 and found that its command infrastructure was mostly hosted in France. It contacted the French National Gendarmerie at the end of that month.

The Gendarmerie's cybercrime centre (C3N) replaced the malicious command server with a disinfection server. Avast had found a design flaw in the worm's simple protocol: whoever controlled the server could send a response that made each bot remove itself, with no extra code running on victims.

By the time Avast published its write-up on 28 August 2019, more than 850,000 unique infections had been neutralised. Sources disagree on the month of the operation itself: Kaspersky's report says July 2019, while The Hacker News says August 2019.

### Why the takedown did not end it

The disinfection worked only on machines that were switched on and talking to the server. A copy of Retadup on a USB stick in a drawer never received the self-destruct command. As long as those drives existed, the worm could wake up again; it only needed somewhere to call.

## How did the Retadup worm come back?

According to Kaspersky, in 2024 someone began re-registering the domain names Retadup had used as command servers. The worm's hardcoded addresses, harmless since 2019, suddenly pointed at live infrastructure again.

The revived servers first handed out a SmokeLoader downloader, packed with the 32-bit version of a packer called Armoury. In early 2025 they switched to CoffeeLoader. Kaspersky spotted a new CoffeeLoader variant in the wild in August 2026.

<figure>
  <img src="/assets/images/experimental/retadup-worm-returns-coffeeloader-usb-timeline.svg" alt="Timeline of the Retadup worm from 2017 discovery through 2019 takedown to 2026 revival" width="1200" height="675" loading="lazy">
  <figcaption>The worm was dormant for about five years before its old domains were bought back. Data: Kaspersky, Avast (Gen Digital), Zscaler.</figcaption>
</figure>

Kaspersky's report shows live traffic from a 2017-era Retadup client to a revived domain in August 2026. The server answered with a ten-minute sleep command and an instruction to download an executable.

### Who is behind the revival?

Kaspersky does not know. It says it cannot tell whether the original author came back or a different actor took over. The company notes that Retadup's command set and encryption are so simple that anyone who studied the 2019 research could operate it. This article makes no attribution beyond that.

## How does the new infection chain work?

At a conceptual level, the 2026 chain has six stages. Kaspersky's Securelist report describes each one.

<figure>
  <img src="/assets/images/experimental/retadup-worm-returns-coffeeloader-usb-infection-chain.svg" alt="Six-stage infection chain from a USB shortcut through the Retadup worm to CoffeeLoader" width="1200" height="675" loading="lazy">
  <figcaption>An old USB worm is only the first link; the revived server turns it into a CoffeeLoader installer. Data: Kaspersky Securelist.</figcaption>
</figure>

1. **The shortcut.** A user opens Retadup's LNK file on an infected drive.
2. **The worm.** Retadup runs and contacts one of its old command domains. Its commands travel as plain text that is Base64-encoded and then hex-encoded.
3. **The installer.** The revived server supplies an NSIS installer. NSIS (Nullsoft Scriptable Install System) is a legitimate tool for building Windows installers, often abused to wrap malware.
4. **The patched DLL.** The installer drops a modified copy of the 7-Zip library, 7z.dll, into a temp folder and runs it with rundll32.exe, the Windows utility that executes functions inside DLL files. Part of the DLL's code has been replaced with self-decrypting shellcode.
5. **The packer.** That shellcode is a new version of Armoury. A packer is a wrapper that encrypts malware so scanners cannot read it on disk.
6. **The loader.** Armoury unpacks a downloader stage, which sets up persistence and injects CoffeeLoader into a legitimate process.

### Is plugging in the stick enough?

Kaspersky's own pages disagree. The consumer blog says connecting an infected stick launches the worm. The Securelist research report and the press release say infection happens when the shortcut is opened, and Gridinsoft's analysis agrees. Treat the shortcut as the trigger, but do not rely on users never clicking it.

## What is CoffeeLoader?

CoffeeLoader is a malware loader: a small program whose only job is to fetch and run other malware. Zscaler ThreatLabz first documented it in March 2025, saying it had been seen since around September 2024 and was being distributed through SmokeLoader. Zscaler observed it delivering the Rhadamanthys information stealer.

Zscaler found code similarities with SmokeLoader, including the injection design, bot ID generation and RC4 network encryption, but said it was not clear whether CoffeeLoader is SmokeLoader's successor.

### What changed in the 2026 CoffeeLoader variant?

| Feature | CoffeeLoader 2025 (Zscaler) | CoffeeLoader 2026 (Kaspersky) |
|---|---|---|
| GPU decryption in Armoury | OpenCL | OpenGL compute shader |
| Main module format | Shellcode stages | Executable file |
| C2 request | HTTPS POST, RC4 protocol | HTTPS GET to /payload?md5= |
| Trust check | Certificate pinning | Payload signature checked against embedded public key |
| Protocol magic value | 0xC0FFEE42 | 0xD1D57871 |
| Delivery seen | Via SmokeLoader | Via revived Retadup servers |

The GPU trick is the headline. Armoury decrypts the next stage by running code on the graphics card. Many analysis sandboxes run in virtual machines without a usable GPU, so the decryption fails there and the sample looks harmless.

Kaspersky says the new magic constant is "far less telling" than the old 0xC0FFEE42, which gave the loader its name. The change hides the family from simple string matching but adds no new capability.

Zscaler's 2025 report also described call stack spoofing, sleep obfuscation and a fallback domain generation algorithm. Kaspersky's 2026 report does not discuss whether those features remain, so this article does not assume they do.

### What can CoffeeLoader do once installed?

Kaspersky lists three commands: inject a payload into a running process, save a payload as an executable and run it, or save it as a DLL and run it through rundll32. Payloads are XOR-encrypted, and the loader verifies both a signature header and an MD5 header before running anything. That means a researcher who seizes the server cannot easily push a fake payload, which would block a 2019-style takedown.

## Who is affected?

Kaspersky blocked Retadup infection attempts on about 15,000 systems in the first nine months of 2026, mostly in Peru, Angola, Russia and Bolivia. Kaspersky's press release headline says "at least 15,000" while the body says "about 15,000".

<figure>
  <img src="/assets/images/experimental/retadup-worm-returns-coffeeloader-usb-by-the-numbers.svg" alt="Key Retadup figures comparing 850,000 PCs cleaned in 2019 with 15,000 blocked attempts in 2026" width="1200" height="675" loading="lazy">
  <figcaption>The 2026 count is far smaller than 2019, but it only covers systems running Kaspersky software. Data: Avast (2019), Kaspersky (2026).</figcaption>
</figure>

Two caveats matter. First, the number counts blocked attempts on Kaspersky-protected machines, not confirmed infections, as Gridinsoft also points out. Second, it says nothing about machines running other security products or none at all. The real population of infected drives is unknown.

The most exposed environments are those where USB sticks move between many PCs: schools, print shops, internet cafes, small offices and shared home computers. Old PCs and drives that have been offline for years are the reservoir that kept Retadup alive.

## How do you detect Retadup and CoffeeLoader?

Kaspersky does not publish MITRE ATT&CK mappings for this campaign. The behaviours it describes correspond to these techniques, in our own mapping:

| Behaviour (per Kaspersky) | ATT&CK technique (our mapping) |
|---|---|
| Copies itself to USB drives as LNK files | T1091 Replication Through Removable Media |
| Run key launching the DLL | T1547.001 Registry Run Keys |
| DLL executed through rundll32.exe | T1218.011 Rundll32 |
| Injection into dllhost.exe and other processes | T1055 Process Injection |
| Packed, GPU-decrypted payload | T1027 Obfuscated Files or Information |

### Endpoint signals

- **Persistence folder.** A folder under %PROGRAMDATA% or %LOCALAPPDATA% named with eight hex digits, containing a DLL with the same name.
- **Run key.** A value under Software\Microsoft\Windows\CurrentVersion\Run that calls rundll32.exe on that DLL with the export SetCodecs. Kaspersky also saw a matching StartupApproved\Run entry, used to stop the item being disabled from Task Manager.
- **Process tree.** rundll32.exe loading a 7z.dll from a temp directory, especially soon after an NSIS installer runs.
- **Injection targets.** Unexpected network activity or memory changes in dllhost.exe, WerFault.exe, svchost.exe, OpenWith.exe or AtBroker.exe.
- **Removable media.** Hidden files plus a single LNK file at the root of a USB drive, and AutoIt or AutoHotkey interpreters launched from a removable drive.

### Network signals

- HTTPS GET requests to a path beginning /payload?md5=, where the first request carries 32 zeros.
- DNS lookups for Retadup's old domains. Kaspersky lists the eight most active, including alphanoob[.]com and radnewage[.]com, and names internet-speed-check[.]com as a CoffeeLoader server.

Use the full indicator list on [Securelist](https://securelist.com/retadup-delivers-coffeeloader/121908/), which includes the DLL and installer hashes, rather than copying a partial list from secondary coverage.

## How to protect against the Retadup worm

1. **Block the old domains.** Add Kaspersky's Retadup and CoffeeLoader domains to DNS and proxy blocklists. This breaks the chain at stage two even if a user clicks the shortcut.
2. **Disable autorun for removable media** across the fleet through Group Policy, as Kaspersky recommends.
3. **Restrict script interpreters and LNK execution from removable drives.** Application control rules that stop AutoIt, AutoHotkey and shortcuts running from USB remove the worm's trigger.
4. **Show file extensions** so users can see that a "folder" on a stick is actually a .lnk file.
5. **Scan old drives and old PCs before reconnecting them.** Kaspersky suggests checking long-unused computers offline, for example with a bootable antivirus drive made on a clean machine.
6. **Hunt for the persistence pattern** described above, and remove the DLL, folder and Run values together.
7. **Keep separate backups** with at least one copy that the main computer cannot modify, since loaders like CoffeeLoader exist to deliver follow-on malware such as stealers or ransomware.

## How does this compare with other worm revivals?

Retadup is an unusual case: the malware never changed, but its infrastructure was resurrected. Most comebacks involve new code. Here the old code was enough, because the worm still trusts whoever owns its domains.

| | Retadup 2019 | Retadup 2026 |
|---|---|---|
| Spread | USB LNK files | Same USB LNK files |
| Main payload | Monero miner, Stop, Arkei | SmokeLoader, then CoffeeLoader |
| Scale reported | 850,000+ disinfected | About 15,000 blocked attempts |
| Main regions | Spanish-speaking Latin America | Peru, Angola, Russia, Bolivia |
| Operator | Unnamed | Unknown, possibly different |
| Takedown risk | Server seizure removed bots | Signed payloads block fake commands |

It also contrasts with network worms that spread in minutes. The [SCKit worm moved across 288 PCs in 90 minutes through ScreenConnect](/experimental/sckit-worm-screenconnect-msp-attack/), while Retadup moves only as fast as people carry USB sticks. Slow spread is also what lets it survive for years.

Retadup's weakness is its reliance on domains that anyone can buy. By comparison, [Overlord RAT stores its command data on the Solana blockchain](/experimental/overlord-rat-solana-blockchain-c2-uat-12643/) precisely so that no domain seizure can cut it off. The two cases sit at opposite ends of C2 resilience.

## What we still don't know

- **Who runs the servers.** Kaspersky makes no attribution.
- **What CoffeeLoader delivers today.** Zscaler saw Rhadamanthys in 2025, but Kaspersky's 2026 report does not name the current final payloads.
- **The true number of infected drives.** The 15,000 figure covers only Kaspersky telemetry and blocked attempts.
- **When exactly the domains were re-registered.** Sources give only "2024".
- **Whether the 2025 evasion features remain.** Call stack spoofing and sleep obfuscation are not discussed in the 2026 report.
- **The exact 2019 takedown month.** Kaspersky says July and The Hacker News says August.

## The bottom line

The Retadup worm is back not because its code improved, but because its old domains were up for sale and thousands of infected USB drives were still in circulation. A takedown that disinfects online machines cannot reach offline media, so expired malware domains deserve the same watch as live ones. Block the listed domains, stop shortcuts and scripts running from USB, and scan old drives before trusting them.

## Sources

- [Securelist (Kaspersky): A USB worm's second life: Retadup spreading CoffeeLoader](https://securelist.com/retadup-delivers-coffeeloader/121908/)
- [Kaspersky press release: 'Dead' Retadup worm tried to infect at least 15,000 devices seven years after its takedown](https://www.kaspersky.com/about/press-releases/kaspersky-dead-retadup-worm-tried-to-infect-at-least-15000-devices-seven-years-after-its-takedown)
- [Kaspersky blog: Computer necromancy: when malware comes back from the dead](https://www.kaspersky.com/blog/retadup-worm-resurrected-brings-coffeeloader-infections/56677/)
- [The Hacker News: Retadup Worm Resurfaces 7 Years After Takedown to Spread CoffeeLoader Malware](https://thehackernews.com/2026/11/retadup-worm-resurfaces-7-years-after.html)
- [Gridinsoft: Retadup USB Worm Returns to Deliver CoffeeLoader](https://blog.gridinsoft.com/retadup-usb-worm-coffeeloader-reused-domains/)
- [Gen Digital (Avast): Putting an end to Retadup](https://www.gendigital.com/blog/insights/research/putting-an-end-to-retadup-a-malicious-worm-that-infected-hundreds-of-thousands)
- [Zscaler ThreatLabz: CoffeeLoader: A Brew of Stealthy Techniques](https://www.zscaler.com/blogs/security-research/coffeeloader-brew-stealthy-techniques)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
