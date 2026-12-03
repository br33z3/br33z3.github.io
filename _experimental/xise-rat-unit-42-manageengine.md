---
title: "XiSe RAT: A Fake Statement That Installs a Rogue RMM Agent"
short_title: "XiSe RAT"
description: "XiSe RAT, named by Unit 42 on 2 December 2026, hides its shellcode in a PNG, then installs a ManageEngine agent the attackers control. How to detect it."
date: 2026-12-03
order: 261
image: /assets/images/experimental/xise-rat-unit-42-manageengine.png
image_alt: "XiSe RAT attack chain from a fake statement of account to a rogue ManageEngine agent"
tags: [XiSe RAT, Unit 42, ManageEngine Endpoint Central, DLL side-loading, steganography, RMM abuse, threat intelligence]
tldr:
  - "XiSe RAT is a new Windows remote access trojan that Palo Alto Networks Unit 42 described on 2 December 2026. It arrives in a disk image called Monthly SOA.img, posing as a statement of account sent over a messaging app in November 2026."
  - "A signed, legitimate program side-loads a malicious Rust DLL, which rebuilds shellcode from the red channel of a 239x239 PNG and runs XiSe RAT in memory. The RAT talks to 202.61.160[.]251 on TCP port 5788."
  - "Within seconds the RAT silently installs a real ManageEngine Endpoint Central agent that enrolls into an attacker server at 156.234.7[.]141:8383, giving the attackers a second, signed remote access channel."
  - "Removing the RAT is not enough. Hunt for unexpected UEMSAgent installs, the Run value 'Microsoft OfficeI', C:\\Users\\Public\\UserOOBEBrokeu.exe and outbound traffic to port 8383 or 5788."
faq:
  - q: "What is XiSe RAT?"
    a: "XiSe RAT is a Windows remote access trojan that names itself 'Xise' in its code. Palo Alto Networks Unit 42 published the first description on 2 December 2026, after seeing it delivered through a fake statement of account disk image."
  - q: "How is XiSe RAT delivered?"
    a: "Unit 42 saw a disk image named Monthly SOA.img shared through an online messaging and communications app in November 2026. Opening it mounts a virtual drive whose files run a DLL side-loading chain that ends with XiSe RAT in memory."
  - q: "Why does XiSe RAT install ManageEngine Endpoint Central?"
    a: "The RAT installs an unmodified ManageEngine Endpoint Central agent configured to enroll into an attacker-controlled server. That gives the attackers remote desktop and remote management through legitimate, signed software, separate from the RAT itself."
  - q: "How do I detect XiSe RAT?"
    a: "Look for the Run value 'Microsoft OfficeI' pointing to C:\\Users\\Public\\UserOOBEBrokeu.exe, a C:\\ProgramData\\Xise folder, dllhost.exe launched with the CMSTPLUA class ID, msiexec installing UEMSAgent.msi from C:\\111a\\, and outbound connections to 202.61.160[.]251:5788 or 156.234.7[.]141:8383."
  - q: "Who is behind XiSe RAT?"
    a: "Unit 42 does not attribute it. The report notes that the RAT's default group and remark settings are the Chinese word for 'default' and that the attacker's management server reports a Simplified Chinese edition of Windows 10 Pro, but it draws no conclusion about who runs it."
  - q: "Is XiSe RAT related to PureRAT?"
    a: "There is no reported link. Both campaigns, reported in the same week, use a renamed legitimate PDF tool to side-load a malicious DLL, but XiSe RAT ends with a rogue ManageEngine agent, while Sublime Security's KRAFTON lure ends with PureRAT."
  - q: "Does uninstalling the RAT remove the attackers?"
    a: "Not necessarily. Unit 42 says the attacker's Endpoint Central server can push more ManageEngine modules, including kernel drivers that protect the agent's folder and make manual removal harder, so the rogue agent must be found and removed too."
---

The most dangerous part of XiSe RAT is not the RAT. Seconds after it starts, it installs a genuine, signed ManageEngine Endpoint Central agent that reports to a server the attackers run, so anyone who cleans up the malware alone leaves a second remote access tool behind.

XiSe RAT is a Windows remote access trojan that Palo Alto Networks Unit 42 first described on 2 December 2026, in a report by Nikhil Godishela and Abhiram Patiballa. It hides inside a fake monthly statement of account, loads from a PNG image through DLL side-loading, and gives its operators two ways in: its own encrypted channel and a rogue remote monitoring and management (RMM) agent. The Hacker News picked up the report on 3 December.

This article walks through how the XiSe RAT chain works, what makes it hard to spot, how it compares with the KRAFTON-themed PureRAT campaign Sublime Security reported a day earlier, and what defenders should hunt for now.

* TOC
{:toc}

## What is XiSe RAT?

XiSe RAT is a new remote access trojan, a program that lets an attacker control an infected computer from afar. The malware calls itself "Xise" in its own code, so Unit 42 nicknamed it XiSe RAT. No earlier public report under that name exists in the sources reviewed for this article.

Unit 42 published the findings in its Timely Threat Intel repository on GitHub, a feed of short, indicator-heavy reports. The report gives a full infection chain, seven file hashes, two command and control (C2) endpoints, a download URL, file paths and registry keys. It does not name a threat actor or a victim.

What sets XiSe RAT apart is what it does after it lands. Many RATs drop extra malware. This one drops legitimate management software and points it at the attackers, which is harder to flag because the software is real and signed.

## How does the XiSe RAT attack work?

The chain has six steps, from a disk image to a rogue management agent. Each step uses a legitimate component or a hiding place that defenders often trust.

<figure>
  <img src="/assets/images/experimental/xise-rat-unit-42-manageengine-rmm-attack-chain.svg" alt="Six-step XiSe RAT attack chain from a disk image lure to a rogue ManageEngine agent" width="1200" height="675" loading="lazy">
  <figcaption>Every stage leans on something trusted: a signed program, an image file, a Windows COM object and finally a real RMM agent. Data: Unit 42.</figcaption>
</figure>

### Step 1: a statement of account in a disk image

Unit 42 saw a disk image named Monthly SOA.img distributed through an online messaging and communications app in November 2026. SOA stands for statement of account, a routine finance document, which makes it a natural lure for accounts staff.

An .img file is a disk image. Windows mounts it as a virtual CD-ROM drive when it is opened. Unit 42 notes that the files inside then do not carry the Mark-of-the-Web, the tag Windows adds to downloaded files so that SmartScreen and Office can warn the user.

### Step 2: a signed program loads a fake DLL

Inside the image is PDF2-page.exe, a renamed copy of a legitimate, validly signed 32-bit program. Next to it sits libcef.dll, which the program loads from its own folder. This is DLL side-loading: placing a malicious library where a trusted program will load it in place of the real one.

Unit 42 stresses that the executable's signature and hash do not look malicious on their own. The bad code is all in the DLL.

### Step 3: shellcode hidden in a PNG

The malicious libcef.dll is a 32-bit loader written in Rust. Its DllMain entry point does nothing, so the code only runs when the host program calls one of its exports. It exports more than 54,000 functions, mostly Windows API names with random letters inserted, which buries the real export in noise.

The third file, 33bbf5a.cat, looks like a Windows catalog file but is a 239x239 PNG. The loader reads every pixel through GDI+, keeps only the red values, and base64-decodes them into shellcode. Hiding data inside an image like this is called steganography.

<figure>
  <img src="/assets/images/experimental/xise-rat-unit-42-manageengine-stats.svg" alt="Key numbers from the XiSe RAT loader: over 54,000 fake exports, a 239-pixel PNG, 7 hashes" width="1200" height="675" loading="lazy">
  <figcaption>The loader hides one useful export among tens of thousands of fake ones and its payload inside an image. Data: Unit 42.</figcaption>
</figure>

### Step 4: XiSe RAT runs in memory

The shellcode runs from read-write-execute memory, decrypts itself with an xorshift-based XOR routine, and loads the XiSe RAT implant without writing it to disk. The RAT resolves Windows APIs by hash and decrypts an AES-256-GCM configuration block that begins with "XCS1".

It stores its settings as environment variables with the prefix XISE_, including the C2 address 202.61.160[.]251, port 5788 and the folder C:\ProgramData\Xise. Two settings, the default group and the default remark, are set to the Chinese word for "default".

### Step 5: C2, privilege escalation and persistence

XiSe RAT talks over raw TCP, with no TLS or HTTP wrapper. Every message starts with the ASCII tag QMSG and a four-byte length. The two sides swap XISEHS handshake messages carrying an ECDH P-256 public key, tagged ECK1, and everything after that is sent as AES-GCM encrypted XISEEG records. Those tags travel in cleartext, which matters for detection.

To get admin rights, the RAT restarts itself at high integrity through dllhost.exe and the CMSTPLUA COM object, a known User Account Control (UAC) bypass. Unit 42 notes that this only works when the logged-on user is a local administrator.

For persistence, it copies its files to C:\Users\Public\ and renames the executable UserOOBEBrokeu.exe, one letter off the real Windows binary UserOOBEBroker.exe. A Run registry value named "Microsoft OfficeI" starts it at every logon.

### Step 6: a rogue ManageEngine agent

The elevated process then runs one cmd.exe command line. It uses curl to fetch 111a.zip from a cloud object storage URL on myqcloud[.]com, extracts it with tar to C:\111a\, deletes the ZIP, and silently installs UEMSAgent.msi with msiexec and a transform file, UEMSAgent.mst.

Unit 42 says the MSI is an unmodified ManageEngine installer. The attacker's settings live only in the transform file and in DCAgentServerInfo.json. The agent enrolls into an Endpoint Central server at 156.234.7[.]141 on HTTPS port 8383, under the server name DESKTOP-74QBDFT.

## Why install a legitimate RMM agent?

Because it survives the cleanup. ManageEngine Endpoint Central is a real endpoint management platform used by IT teams to push software, patch machines and take remote control. An agent enrolled into the attacker's server gives the attackers remote desktop and remote management through signed software, separate from the RAT.

Unit 42 adds that the attacker's server can push more ManageEngine modules, including kernel drivers that protect the agent's folder and make manual removal harder. An incident responder who finds and kills XiSe RAT, but treats the ManageEngine agent as the company's own IT tooling, leaves the door open.

This pattern, abusing RMM software as a backdoor, is not new. We saw a worm spread through a remote support tool in the [SCKit worm and ScreenConnect](/experimental/sckit-worm-screenconnect-msp-attack/) case. What is notable here is the speed: Unit 42 says the install happens within seconds of infection, before an analyst is likely to look.

## What do we know about the attackers' server?

Not much beyond the technical details. The management server reports a Simplified Chinese edition of Windows 10 Pro. The root CA certificates inside the agent package were generated on 11 October 2026, so Unit 42 concludes the server has existed since at least that date.

<figure>
  <img src="/assets/images/experimental/xise-rat-unit-42-manageengine-timeline.svg" alt="Timeline from October 2026 server setup to the December 2026 XiSe RAT and PureRAT reports" width="1200" height="675" loading="lazy">
  <figcaption>The rogue management server was ready weeks before the lure was seen; both reports landed in the first days of December. Data: Unit 42, Sublime Security, The Hacker News.</figcaption>
</figure>

Unit 42 does not attribute the campaign to any group or country, and neither does The Hacker News. The Chinese-language default settings and the server's Windows edition are observations, not attribution, and this article does not treat them as such.

## Who is at risk from XiSe RAT?

The report does not name victims, sectors or countries. The lure points at people who handle invoices and account statements, and the delivery channel was a messaging and communications app rather than email, which means email gateways may never see it.

Three conditions make an organisation more exposed:

- Users can mount .img files. Windows does this by default with a double-click.
- Users work as local administrators. The CMSTPLUA UAC bypass needs that to escalate.
- ManageEngine Endpoint Central is already in use. A rogue agent then blends in with legitimate ones, although Unit 42's indicators let you tell them apart by server address.

## How to detect XiSe RAT

Start with the indicators Unit 42 published, then hunt for the behaviours, which will outlast the current infrastructure. The full list of hashes is in the [Unit 42 report](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-02-Disk-image-uses-Side-Loading-and-Steganography-for-XiSe-RAT-leading-to-an-RMM-Agent.txt).

### Host indicators

| What to look for | Where |
|---|---|
| Run value "Microsoft OfficeI" pointing to C:\Users\Public\UserOOBEBrokeu.exe | HKCU Run key, EDR registry telemetry |
| libcef.dll and 33bbf5a.cat in C:\Users\Public\ | File creation events |
| C:\ProgramData\Xise\ folder | File system |
| C:\111a.zip created and deleted, C:\111a\UEMSAgent.msi | File events, Sysmon event 11 and 23 |
| DCServerIPAddress 156.234.7[.]141 or DCServerName DESKTOP-74QBDFT | HKLM\SOFTWARE\WOW6432Node\AdventNet\DesktopCentral\DCAgent\ServerInfo |
| Loader internal name 0c553c7ac3bc.dll | DLL metadata in EDR |

### Network indicators

- Outbound TCP to 202.61.160[.]251:5788, the XiSe RAT C2.
- Outbound HTTPS to 156.234.7[.]141:8383, the rogue Endpoint Central server.
- Downloads from xy2-1469461062.cos.ap-jakarta.myqcloud[.]com.
- Raw TCP sessions containing the cleartext strings QMSG, XISEHS, ECK1 or XISEEG. These make a good IDS signature because they appear before encryption starts.

### Behaviours worth a rule

- dllhost.exe started with /Processid:{3E5FC7F9-9A51-4367-9063-A120244FBEC7}, the CMSTPLUA class, by a process that is not a known installer.
- A single cmd.exe line chaining curl, tar and msiexec /i with a .mst transform.
- A process in C:\Users\Public\ whose name is a near-miss of a Windows binary.
- A program launched from a mounted virtual drive that loads a DLL from the same drive.
- A ManageEngine agent whose server address does not match your own Endpoint Central server.

### ATT&CK mapping

Unit 42 does not publish MITRE ATT&CK IDs for this report. The mapping below is this article's own reading of the behaviours Unit 42 describes.

| Behaviour | ATT&CK technique |
|---|---|
| Disk image avoids Mark-of-the-Web | T1553.005 Mark-of-the-Web Bypass |
| Signed program loads libcef.dll | T1574.001 DLL side-loading (Hijack Execution Flow) |
| Shellcode in PNG red channel | T1027.003 Steganography |
| CMSTPLUA via dllhost.exe | T1548.002 Bypass User Account Control |
| Run value "Microsoft OfficeI" | T1547.001 Registry Run Keys |
| Rogue Endpoint Central agent | T1219 Remote Access Software |

## How to mitigate the risk

1. **Check every ManageEngine agent's server.** Query the DCAgent ServerInfo registry key across your fleet and alert on any server address that is not yours. Remove rogue agents with care, since Unit 42 warns the attackers can push protective drivers.
2. **Block the published infrastructure** at the firewall and proxy: 202.61.160[.]251, 156.234.7[.]141 and the myqcloud download host.
3. **Allow-list your RMM tools by server, not just by vendor.** A rule that trusts any signed ManageEngine, ScreenConnect or AnyDesk binary is exactly what this campaign relies on.
4. **Stop disk images from auto-mounting** for users who do not need them, or block .img, .iso and .vhd attachments and downloads from messaging apps.
5. **Remove local admin rights** from everyday accounts. Without them, the CMSTPLUA bypass fails.
6. **Watch outbound connections on unusual ports** such as 5788 and 8383 from workstations.
7. **Train finance teams** that statements and invoices never arrive as disk images.

## XiSe RAT vs the KRAFTON PureRAT campaign

XiSe RAT is not the only campaign this week to hide behind a renamed PDF tool. On 1 December 2026 Sublime Security, in a post by Brandon Murphy and Victor Olendi, described Korean-language emails posing as copyright notices from KRAFTON, the publisher of PUBG. HackRead and SC Media covered it on 2 December.

<figure>
  <img src="/assets/images/experimental/xise-rat-unit-42-manageengine-vs-purerat.svg" alt="Five-step KRAFTON PureRAT chain using a renamed PDF reader to side-load oledlg.dll" width="1200" height="675" loading="lazy">
  <figcaption>The PureRAT lure uses the same core trick as XiSe RAT, a renamed PDF tool that side-loads a malicious DLL. Data: Sublime Security.</figcaption>
</figure>

There, a password-protected ZIP on Google Drive holds hpreader.exe 1.5.7.0, a renamed PDF reader that side-loads an unsigned oledlg.dll. Sublime lists four sandbox checks, a scheduled task named DriversPackage_EveryMinuteb that runs every minute, and PureRAT loaded in memory with a C2 host built to look like Microsoft's on TCP ports 56001 to 56003.

| | XiSe RAT (Unit 42) | PureRAT KRAFTON lure (Sublime) |
|---|---|---|
| First reported | 2 December 2026 | 1 December 2026 |
| Lure | Monthly statement of account | Copyright infringement notice |
| Delivery | Disk image via a messaging app | Email linking to a Google Drive ZIP |
| Trusted program | Renamed signed EXE, PDF2-page.exe | Renamed PDF reader, hpreader.exe |
| Malicious DLL | libcef.dll, Rust | oledlg.dll, unsigned |
| Payload hiding | Shellcode in PNG pixels | In-memory loaders, Triple DES |
| Persistence | Run key | Scheduled task every minute |
| Second access channel | Rogue ManageEngine agent | None reported |
| Attribution | None given | None given |

Nothing in either report links the two campaigns. The overlap shows how standard DLL side-loading through a harmless-looking document tool has become. For a related loader that also hides payloads in images, see our article on [BubbleLoader and its two PNGs](/experimental/bubbleloader-malware-png-loader-detection/).

## Open questions

Several things the sources do not say:

- **Which messaging app?** Unit 42 says only "an online messaging and communications app".
- **Which signed program was renamed?** The report calls PDF2-page.exe a renamed legitimate executable but does not name the original product.
- **How many victims?** No numbers, sectors or countries are given.
- **Who runs it?** There is no attribution, and the Chinese-language defaults are not evidence of one.
- **What happens after enrollment?** Unit 42 describes what the rogue server can push, not what it was seen pushing.

The PureRAT capabilities also differ by source. HackRead and SC Media describe keylogging and screenshots; Sublime's own post describes PureRAT more generally as a remote control tool sold to criminals.

## The bottom line

XiSe RAT is a reminder that the payload is no longer the end of the chain. Its operators use the RAT only to get a legitimate ManageEngine agent enrolled into their own server, which then looks like ordinary IT tooling.

If you run any RMM platform, the most useful check this week is simple: list every agent and the server it reports to. An agent you did not enroll is an intrusion, whatever its signature says.

## Sources

- [Palo Alto Networks Unit 42: Disk Image Uses DLL Side-Loading and Steganography for XiSe RAT Leading to RMM Agent (2 December 2026)](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-02-Disk-image-uses-Side-Loading-and-Steganography-for-XiSe-RAT-leading-to-an-RMM-Agent.txt)
- [The Hacker News: ThreatsDay roundup (3 December 2026)](https://thehackernews.com/2026/12/threatsday-ai-attacks-hit-100-firms-gpu.html)
- [Sublime Security: Fake KRAFTON copyright notice delivers PureRAT (1 December 2026)](https://sublime.security/blog/fake-krafton-copyright-notice-delivers-purerat/)
- [HackRead: Fake copyright notice from PUBG publisher KRAFTON delivers PureRAT (2 December 2026)](https://hackread.com/fake-copyright-notice-pubg-publisher-krafton-purerat/)
- [SC Media: Fake Krafton copyright notice distributes PureRAT malware (2 December 2026)](https://www.scworld.com/brief/fake-krafton-copyright-notice-distributes-purerat-malware)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
