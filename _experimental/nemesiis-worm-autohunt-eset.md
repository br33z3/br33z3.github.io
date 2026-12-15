---
title: "NemesIIS Worm: Autohunt Picks Its Own IIS Victims"
short_title: "NemesIIS Worm"
description: "ESET found NemesIIS Autohunt, a worm that scans whole /16 blocks with 512 threads to exploit unpatched IIS servers. How it spreads and how to detect it."
date: 2026-12-15
order: 417
image: /assets/images/experimental/nemesiis-worm-autohunt-eset.png
image_alt: "Social card about the NemesIIS worm Autohunt found by ESET spreading through IIS servers"
tags: [NemesIIS, CVE-2026-142748, worm, ESET, Microsoft IIS, ASP.NET, threat intelligence]
tldr:
  - "ESET Research disclosed NemesIIS Autohunt on 14 December 2026: a self-spreading worm that finds, exploits and reports internet-facing IIS servers running classic ASP.NET that lack the 8 December .NET Framework fix for CVE-2026-142748."
  - "It picks a country (70% of the time from a preferred list of 34), downloads that country's IP ranges from ipdeny, and scans a random /16 block on ports 80 and 443 with 512 threads."
  - "The worm drops a downloader that fetches a file called iis.exe. ESET says the Simplified Chinese status messages suggest a Chinese-speaking author and names no group."
  - "A worm means nobody has to choose your server. Patch and reboot, then hunt for w3wp.exe spawning compilers or shells, and for IIS hosts making thousands of outbound connections."
faq:
  - q: "What is the NemesIIS worm?"
    a: "NemesIIS Autohunt is a self-spreading worm disclosed by ESET Research on 14 December 2026. It scans the internet for Microsoft IIS servers running classic ASP.NET, exploits CVE-2026-142748 (NemesIIS) on unpatched ones and installs a downloader for further malware."
  - q: "Who named NemesIIS Autohunt?"
    a: "Its authors did. ESET says the worm was named NemesIIS Autohunt by the people who wrote it, and ESET kept that name in its disclosure."
  - q: "How does the NemesIIS worm choose targets?"
    a: "It accepts targets from its operator or picks a country at random: about 70% of the time from a preferred list of 34 countries, and about 30% from a broader list of 74. It then scans a random /16 block from that country's IP ranges on ports 80 and 443."
  - q: "Who is behind NemesIIS Autohunt?"
    a: "No group has been named. ESET says the worm appears to have been written by a Chinese-speaking author because all of its progress and status messages are in Simplified Chinese. Language alone does not identify an actor."
  - q: "Does patching stop the NemesIIS worm?"
    a: "Patching and rebooting closes the hole the worm uses, and Microsoft says restarting IIS alone is not enough. Patching does not remove anything already installed, so servers that were exposed while unpatched still need to be investigated and have their machine keys replaced."
  - q: "Is ASP.NET Core affected by NemesIIS?"
    a: "Huntress says ASP.NET Core is not affected. The flaw is in classic ASP.NET on .NET Framework, which Unit 42 lists as versions 3.5, 4.6.2 to 4.7.2, 4.8 and 4.8.1."
  - q: "How do I detect the NemesIIS worm on my network?"
    a: "Look for w3wp.exe starting vbc.exe, MSBuild.exe, cmd.exe or PowerShell, for a downloaded file named iis.exe, and for connections to the domains ESET published. A web server suddenly opening thousands of outbound connections to ports 80 and 443 is a strong sign that it has started scanning for the next victim."
  - q: "Is the NemesIIS worm the same as the Go worm Unit 42 found?"
    a: "No. Unit 42 saw a separate Go worm bundled with an XMRig miner that spreads over SSH, PostgreSQL, Docker and ActiveMQ, and it says that payload never ran. Autohunt spreads through NemesIIS itself."
---

Until 14 December, every NemesIIS break-in had a person or a framework somewhere choosing what to hit. ESET has now found a worm that makes that choice itself: it picks a country, works through a /16 block of addresses with 512 threads, and exploits any unpatched IIS server it finds.

The NemesIIS worm, called NemesIIS Autohunt by its own authors, is self-spreading malware that exploits CVE-2026-142748, the CVSS 9.8 pre-authentication flaw in classic ASP.NET on Microsoft IIS that Microsoft fixed on 8 December 2026. ESET Research first disclosed it in a series of posts on X on 14 December 2026, reported the next day by Security Affairs and The Hacker News. It finds vulnerable servers, exploits them, reports back and installs a downloader for the next stage.

* TOC
{:toc}

## What is the NemesIIS worm?

NemesIIS Autohunt is a worm: malware that spreads from machine to machine without anyone picking each target. ESET describes it as built to discover, exploit and report internet-facing IIS servers running ASP.NET.

It is the newest stage of a campaign that started within a day of Microsoft's patch. We covered the [NemesIIS flaw itself](/experimental/nemesiis-cve-2026-142748-iis-asp-net-rce/) and the [first wave of mass exploitation](/experimental/nemesiis-exploitation-cve-2026-142748-attacks/), when operators sprayed public exploit code at anything that looked like IIS. A worm changes the economics, because every infected server becomes another scanner.

### Key facts

| Item | Detail |
|---|---|
| Name | NemesIIS Autohunt (named by its authors) |
| Found by | ESET Research, disclosed on X on 14 December 2026 |
| Exploits | CVE-2026-142748 (NemesIIS), CVSS 9.8, no login needed |
| Affected | IIS with classic ASP.NET on .NET Framework 3.5 and 4.6.2 to 4.8.1 |
| Fix | .NET Framework security update of 8 December 2026, plus a reboot |
| Spreads by | Random /16 scans on ports 80 and 443, 512 threads |
| Payload | Downloader that fetches iis.exe |
| Attribution | Chinese-speaking author per ESET, no group named |

## How does NemesIIS Autohunt spread?

It runs a simple loop: pick a place, scan it exhaustively, exploit what answers, repeat. The steps below are ESET's description, as quoted by Security Affairs and The Hacker News.

<figure>
  <img src="/assets/images/experimental/nemesiis-worm-autohunt-eset-self-spreading-cycle.svg" alt="Six stage cycle the NemesIIS worm uses to pick a country, scan, exploit and load iis.exe" width="1200" height="675" loading="lazy">
  <figcaption>Each infected server runs the same loop, so the worm's reach grows with every victim. Data: ESET Research via Security Affairs and The Hacker News.</figcaption>
</figure>

### Step 1: choose a country

The worm supports two modes. An operator can hand it specific targets, or it can choose victims automatically. In automatic mode it picks a country at random, but the dice are weighted.

About 70% of the time it draws from a preferred list of 34 countries that includes the United States, China, Russia, the United Kingdom, France, Germany, the Netherlands, Canada, Australia and Japan. The other 30% of the time it draws from a broader list of 74 countries, including Vietnam, Thailand, Turkey, Romania, Indonesia, the Philippines, India, Brazil, Mexico and Argentina.

### Step 2: fetch the address ranges

The worm downloads the chosen country's IP zone list from ipdeny, a public site that publishes IP address blocks grouped by country. This saves the authors from shipping any target list inside the malware.

### Step 3: scan a whole /16

It picks one random /16 block from that list and scans every address in it on ports 80 and 443, using 512 concurrent threads. A /16 is a block of 65,536 consecutive IPv4 addresses, so each round touches a large slice of a network.

### Step 4: fingerprint and exploit

Hosts that answer are fingerprinted to find IIS with ASP.NET. Those are attacked with the CVE-2026-142748 exploit. Because NemesIIS needs no credentials and one crafted request, nothing in this step needs a human.

### Step 5: report and load the next stage

A successful infection sends a confirmation back to the operators and installs the payload, which ESET calls a downloader that fetches the next-stage malware. Security Affairs lists three URLs that serve a file named iis.exe and a confirmation endpoint called iispost.php.

## What does the NemesIIS worm install?

A downloader, and then a file called iis.exe. The published reporting does not say what iis.exe does once it runs, so the end goal of the worm is not yet public.

That gap matters. On the same vulnerability, other vendors have documented cryptominers, web shells, Cobalt Strike, ransomware and an EDR killer, so a downloader could lead anywhere. Treat any server where iis.exe arrived as fully compromised, not as one that merely got a miner.

## Who is behind NemesIIS Autohunt?

Nobody has been named. ESET says the worm appears to have been written by a Chinese-speaking author, because all of its progress and status messages are in Simplified Chinese.

That is a language observation, not an attribution. ESET does not link the worm to a known group or a government, and neither Security Affairs nor The Hacker News adds one. Other NemesIIS reports have also seen Chinese-language material; our [Infrawatch and ARTEX article](/experimental/nemesiis-artex-us-government-servers-infrawatch/) covers how researchers disagreed over what such notes prove.

## Timeline: from patch to worm

Six days separate Microsoft's fix from ESET's worm disclosure.

<figure>
  <img src="/assets/images/experimental/nemesiis-worm-autohunt-eset-timeline.svg" alt="Timeline of NemesIIS from the 8 December patch to ESET disclosing the Autohunt worm on 14 December" width="1200" height="675" loading="lazy">
  <figcaption>Automated, self-spreading exploitation arrived less than a week after the fix. Data: Microsoft, Huntress, Unit 42, ESET.</figcaption>
</figure>

- **8 December 2026.** Microsoft releases the .NET Framework security update for CVE-2026-142748.
- **9 December.** Mass exploitation begins. Unit 42 reports a mass scanner using a modified public proof of concept that day.
- **11 December.** Microsoft publishes detection and mitigation guidance, and Unit 42 publishes its threat brief.
- **12 December, 13:33 UTC.** Huntress counts at least 3,395 compromised servers in about 3,066 organisations.
- **14 December.** ESET discloses the NemesIIS Autohunt worm.

## How big is the NemesIIS campaign?

Large, but every count measures something different. None of the figures below is a count of worm infections; ESET has not published one.

<figure>
  <img src="/assets/images/experimental/nemesiis-worm-autohunt-eset-vendor-counts.svg" alt="Bar chart comparing NemesIIS figures from Huntress, Previdian and SOCRadar, each measuring something different" width="1200" height="675" loading="lazy">
  <figcaption>The numbers come from different vantage points, so they cannot be added up. Data: Huntress, Previdian, SOCRadar.</figcaption>
</figure>

| Source | What it counted | Figure |
|---|---|---|
| Huntress | Compromised servers in its customer base, 12 December | 3,395 servers, about 3,066 organisations |
| Huntress | Peak rate of new compromises, evening of 9 December UTC | About 145 per hour |
| Previdian | Exploitation attempts | 289,100 from 3,647 IPs in 76 countries |
| SOCRadar | Organisations with confirmed code execution | 96 |
| Unit 42 | Internet-exposed ASP.NET instances, 2 to 8 December | More than 1.2 million on about 869,000 IPs |
| Acronis | Separate operations using the exploit | At least 8 within 48 hours |

Huntress also says that on nearly a third of impacted servers, attackers went beyond the initial exploit. By 11 December its rate of new compromises had fallen to about three an hour. A worm is the kind of tool that keeps that tail going for weeks, because it keeps finding servers that were missed.

## NemesIIS Autohunt compared with other NemesIIS tooling

The worm is one of several automated tools now aimed at the same bug. They are easy to mix up.

| | NemesIIS Autohunt | Unit 42 Go worm | nms tooling | ARTEX-driven operations |
|---|---|---|---|---|
| Reported by | ESET, 14 December | Unit 42 | Unit 42, 12 December | Microsoft, Infrawatch, Sophos |
| Spreads by itself | Yes, via NemesIIS | Yes, via SSH, PostgreSQL, Docker, ActiveMQ | No | No, an agent chooses targets |
| What it does | Scans, exploits, loads iis.exe | Bundled with XMRig | Hidden admin nmsadm, RDP and WinRM in about 75 seconds | Recon, credential hunting, lateral movement |
| Status | Active | Payload never ran, per Unit 42 | Account never used, per Unit 42 | Active |

The Go worm is the one most likely to cause confusion. Unit 42 found it in an XMRig bundle downloaded with certutil, but it spreads over other services and Unit 42 says it did not run. Autohunt is the first worm reported that uses NemesIIS itself to spread.

ARTEX is the opposite design: an AI agent framework that Microsoft says it observed in many of the attacks, working slowly and deliberately on chosen targets. Our [ARTEX detection guide](/experimental/artex-detection-microsoft-hunting-guide/) covers how to spot it.

<figure>
  <img src="/assets/images/experimental/nemesiis-worm-autohunt-eset-key-numbers.svg" alt="Four key numbers for the NemesIIS Autohunt worm: 512 threads, a /16 block, 70 percent, three URLs" width="1200" height="675" loading="lazy">
  <figcaption>The worm's design favours breadth: large blocks, many threads and several download mirrors. Data: ESET Research via Security Affairs.</figcaption>
</figure>

## Who is affected and how to check your exposure

Any internet-facing IIS server running classic ASP.NET on .NET Framework that was not patched and rebooted after 8 December 2026. Unit 42 lists .NET Framework 3.5, 4.6.2 to 4.7.2, 4.8 and 4.8.1 on Windows 10, Windows 11 and Windows Server 2016 to 2025. Huntress says ASP.NET Core is not affected.

Sources disagree about older systems. Huntress puts the affected range at Windows Server 2012 to 2025 and notes that 2012 R2 is past extended support, so it has no patch. Unit 42's list starts at 2016. Treat any 2012-era IIS server as exposed and unpatchable.

### Quick checks

1. **Reboot status.** Microsoft and Huntress both say a server is not patched until it has rebooted; restarting IIS or recycling application pools is not enough.
2. **What faces the internet.** Microsoft suggests Defender Vulnerability Management to find devices missing the update. Remote Desktop Web Access, WSUS, Exchange and line-of-business ASP.NET sites all count.
3. **Silent IIS.** Huntress advises stopping or disabling W3SVC on servers that run IIS without hosting an application.

## How to detect the NemesIIS worm

The worm uses the same exploit as every other NemesIIS operator, so the exploitation signals are shared. What is new is that an infected server starts behaving like a scanner.

### Exploitation on the host

- **Compiler under IIS.** Microsoft flags w3wp.exe, the IIS worker process, spawning vbc.exe, the Visual Basic compiler. It also lists loads of App_Web_*.dll files and odd child processes from the same worker.
- **MSBuild under IIS.** Unit 42 treats w3wp.exe starting MSBuild.exe as a high-fidelity sign of compromise.
- **Shells and downloads.** Alert on w3wp.exe starting cmd.exe, powershell.exe or pwsh.exe, and on any process writing a new iis.exe.
- **Discovery commands.** Microsoft lists whoami, hostname, ipconfig, tasklist, netstat -ano, net user and route print run from w3wp.exe.

### Exploitation in the logs

- **Request shapes.** Unit 42 advises searching for overlong URLs with multi-dot traversals such as /.../, cookieless tokens of the form /(X(...))/, and encoded Unicode delimiters aimed at WinSxS paths.
- **Do not trust the status code.** Unit 42 says exploitation can succeed even when IIS logs HTTP 500.
- **Do not trust one header.** Unit 42 saw the header that carries the payload URL change its name on each run.
- **Corroborate.** Huntress warns that a suspicious request or child process alone is not enough to confirm exploitation.

### Worm behaviour on the network

These follow directly from ESET's description of how Autohunt spreads:

- **ipdeny lookups from a web server.** A production IIS host has no reason to fetch country IP lists.
- **Fan-out on 80 and 443.** Hundreds of simultaneous outbound connections across a single /16 are the signature of 512 scan threads.
- **Published infrastructure.** Security Affairs lists the hosts i.jiancai008[.]com, i.zhzy999[.]net and x.trustx[.]cc for downloads, ftp.jiancai008[.]com as a command server, and an iispost.php confirmation path. Use the source for the full list.

### MITRE ATT&CK mapping

Our mapping of the behaviour ESET describes: Exploit Public-Facing Application (T1190), Active Scanning: Scanning IP Blocks (T1595.001), Ingress Tool Transfer (T1105) and Application Layer Protocol: Web Protocols (T1071.001). For the wider campaign, web shells fit Server Software Component: Web Shell (T1505.003).

## How to protect IIS servers from NemesIIS Autohunt

In priority order, drawing on Microsoft, Huntress and Unit 42:

1. **Patch and reboot.** Install the 8 December .NET Framework update and reboot. Microsoft says the 10 December out-of-band IIS update does not replace the .NET update.
2. **Block outbound traffic from web servers.** A server that cannot reach ipdeny, the download hosts or the internet at large cannot fetch iis.exe or scan for the next victim.
3. **Investigate anything that was exposed.** Microsoft says patching or key rotation alone does not remove attacker persistence. Huntress advises isolating a suspect host before rebooting and preserving IIS logs.
4. **Replace machine keys.** Microsoft advises new keys on every node of a web farm if a server was compromised, and Huntress says to do the same on restored servers. Our [IIS2Bleed article](/experimental/iis2bleed-cve-2026-145705-http-sys-machinekey-leak/) explains why the keys matter.
5. **Rotate other secrets.** Huntress recommends rotating application pool and configuration credentials.
6. **Use the interim controls if you cannot patch.** Microsoft lists restricting access, Azure WAF custom rules, turning off legacy path handling and URL line pragmas, and removing Defender exclusions for the ASP.NET temporary compilation folder.
7. **Retire 2012 R2.** If Huntress is right that it is affected, there is no fix to install.

Unit 42's interim guidance lists restarting IIS as a step. Microsoft and Huntress say that is not sufficient. Follow the stricter advice and reboot.

## What is still unknown

- **The final payload.** Public reporting stops at iis.exe. What it installs is not described.
- **The infection count.** ESET has not said how many servers the worm has reached.
- **The list sizes.** Security Affairs and The Hacker News describe 34 preferred and 74 broader countries. A DEV Community write-up says the full target list covers 74, so the exact split may differ in ESET's own data.
- **Indicators.** The domains above come from Security Affairs. We could not read ESET's original posts directly, and no file hashes were in the coverage we opened.
- **Who runs it.** A Chinese-speaking author is ESET's only clue.

## The bottom line

NemesIIS Autohunt turns an unpatched IIS server from a target into a scanner, picking countries and /16 blocks on its own and loading a downloader whose final payload is still unknown. If a classic ASP.NET server faced the internet without the 8 December fix and a reboot, assume something found it, then patch, hunt, replace machine keys and stop web servers from reaching the internet.

## Sources

- [Security Affairs: ESET identified a self-spreading worm that exploits the NemesIIS vulnerability](https://securityaffairs.com/205607/hacking/eset-identified-a-self-spreading-worm-that-exploits-the-nemesiis-vulnerability.html)
- [The Hacker News: Self-spreading worm exploits critical ASP.NET RCE flaw to infect Microsoft IIS servers](https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html)
- [ESET Research on X: NemesIIS Autohunt disclosure](https://x.com/ESETresearch/status/2132531261348487376)
- [DEV Community: A self-spreading worm is hunting Microsoft web servers](https://dev.to/hackerme/a-self-spreading-worm-is-hunting-microsoft-web-servers-nobody-has-to-choose-your-site-3hp3)
- [Microsoft Security: Critical ASP.NET and IIS vulnerabilities, exploitation and Defender guidance](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)
- [Huntress: NemesIIS exploitation of IIS servers running ASP.NET](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)
- [Unit 42: NemesIIS, CVE-2026-142748](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
