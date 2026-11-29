---
title: "Webworm SoftEther VPN: Spying With Zero New Malware"
short_title: "Webworm SoftEther"
description: "Webworm SoftEther VPN repack NtMonitor adds no malicious code, yet only one antivirus engine flagged it. How Rapid7 found it and how to detect it."
date: 2026-11-29
order: 77
image: /assets/images/experimental/webworm-softether-vpn-ntmonitor-espionage.png
image_alt: "Webworm SoftEther VPN repack called NtMonitor disguised as network monitoring software"
tags: [Webworm, SoftEther VPN, NtMonitor, Rapid7, cyber espionage, threat detection, threat intelligence]
tldr:
  - "Rapid7 published research on 19 November 2026 about NtMonitor, a modified SoftEther VPN Bridge it attributes to the China-aligned espionage group Webworm with moderate confidence."
  - "Rapid7 compared the binary with SoftEther's public source code and found no backdoor and no new commands: every change exists only to hide the tool."
  - "The repack renames the HTTP endpoints, swaps SoftEther's GIF handshake watermark for a PNG one and encrypts its config, which breaks signatures written for stock SoftEther."
  - "Defenders can hunt with Rapid7's YARA rules, the RCEN config magic bytes, the setting.conf file and POST requests to /update/picture.cgi."
faq:
  - q: "What is NtMonitor?"
    a: "NtMonitor is the name Rapid7 gives to a modified build of the SoftEther VPN Bridge, version 4.44 build 9807. It is branded as network monitoring software, ships as netcapa.exe, and gives its operators remote access into a victim network through a VPN bridge."
  - q: "Who is Webworm?"
    a: "Webworm is a China-aligned espionage group first publicly described by Symantec in 2022. ESET says it originally focused on Asia and shifted toward European government targets from 2024, and Rapid7 describes it as targeting government organisations, especially in Europe."
  - q: "Is NtMonitor malware?"
    a: "Rapid7 says the build contains no added malicious functionality. It is legitimate open-source VPN software that has been rebranded and altered only to avoid detection, which is why Rapid7 titled its research around spying with zero lines of malware."
  - q: "Why do attackers use SoftEther VPN?"
    a: "SoftEther is free, open source and widely used, so its traffic and binaries can blend in with legitimate administration. A VPN bridge also gives operators full network-level access to an internal segment, which lets them use ordinary tools instead of a custom backdoor."
  - q: "How do I detect the Webworm SoftEther VPN repack?"
    a: "Scan for Rapid7's three YARA rules, look for files beginning with the RCEN magic bytes and for %TEMP%\\@setting.conf, check the registry for Software\\SoftEther Project\\NtMonitor VPN, and, if you inspect TLS, alert on POST requests to /update/picture.cgi whose body starts with a PNG header."
  - q: "How confident is the attribution to Webworm?"
    a: "Rapid7 states moderate confidence. Its reasons are overlap with techniques ESET documented for Webworm, configs that bridge a remote network into the local one, and remote addresses in AS 20473, a hosting network Rapid7 says has often been linked to Webworm."
  - q: "Where can I get the NtMonitor indicators?"
    a: "Rapid7 published indicators, YARA rules and a config decryption script in its public Rapid7-Labs repository on GitHub, linked from the original blog post."
---

A Chinese-aligned spy group got into government networks with a tool that contains no malicious code at all. Rapid7 says the binary is SoftEther VPN Bridge with a new name, a new handshake and an encrypted config, and that only one antivirus engine on VirusTotal flagged it when Rapid7 looked.

In short: the Webworm SoftEther VPN repack, which the operators call NtMonitor, is legitimate open-source VPN software altered only to hide, and Rapid7 attributes it to the Webworm espionage group with moderate confidence. Rapid7 published the research on 19 November 2026, and the sample had been sitting on VirusTotal since around January.

This article explains what NtMonitor changes, how it fits Webworm's move away from custom malware, who should worry, and what to hunt for.

* TOC
{:toc}

## What is the Webworm SoftEther VPN repack?

It is a rebuilt copy of SoftEther VPN Bridge, version 4.44 build 9807, that Rapid7 found as a single public sample. SoftEther VPN is a free, open-source VPN suite; its main GitHub repository is Apache-2.0 licensed and has about 13,800 stars. The Bridge is the SoftEther component that links a local network segment to a remote VPN server, so machines on both sides behave as if they share one network.

Rapid7 researcher Milan Spinka decompiled the sample and compared it with the public SoftEtherVPN_Stable source code. He found no added backdoor, no new command handling and nothing that would make the program behave differently from stock SoftEther once running. Every change Rapid7 documents serves one purpose: stealth.

### The disguise

The binary's original file name is netcapa.exe. It presents itself as "Network Monitor Software" from "Network Systems Solutions Inc." Inside, the string "SoftEther VPN" is replaced with "NtMonitor VPN" in debug banners, service names, registry keys, the HTTP 401 error page and firewall rule names.

The rebranding is sloppy. Rapid7 notes that the entry point still uses the service name SEVPNBRIDGE, and many registry paths still mention "SoftEther Project". The developer also left a PDB path, a pointer to debugging symbols, under C:\Users\Administrator\Desktop\SoftEtherVPN_Stable, which Rapid7 turned into a YARA rule.

## How does NtMonitor hide from defenders?

NtMonitor changes four things that security products commonly key on: the file identity, the HTTP paths, the handshake watermark and the configuration file.

<figure>
  <img src="/assets/images/experimental/webworm-softether-vpn-ntmonitor-espionage-how-it-hides.svg" alt="Four-step diagram of how the NtMonitor repack disguises a SoftEther VPN Bridge" width="1200" height="675" loading="lazy">
  <figcaption>Each change targets a different kind of detection, while the VPN itself works exactly as stock SoftEther does. Data: Rapid7.</figcaption>
</figure>

### Renamed endpoints

Stock SoftEther talks over HTTPS to /vpnsvc/vpn.cgi and /vpnsvc/connect.cgi. NtMonitor uses /update/alive.cgi and /update/picture.cgi instead, paths that look like a routine update check or image upload.

### A new watermark

A watermark, in SoftEther, is a fixed blob of bytes the client sends during the handshake to prove it is a SoftEther client. The stock version uses a GIF image. NtMonitor replaces it with a truncated PNG of the Windows logo. Two things follow, per Rapid7: signatures looking for the GIF no longer fire, and a normal SoftEther client cannot connect. If the watermark check fails, the server answers with a decoy HTTP response.

### Packed resources and an encrypted config

SoftEther normally ships a resource archive called hamcore.se2 next to the executable. NtMonitor trims it to the minimum and embeds it inside the binary as a PE resource, adding about 1.5 MB, so the tool runs as one self-contained file.

The config file is renamed from vpn_bridge.config to setting.conf and encrypted with what Rapid7 calls a custom RC4-like cipher. Encrypted files begin with the ASCII magic bytes RCEN, and the key is stored inside the file itself. Rapid7's indicator list adds that the plaintext configuration lands at %TEMP%\@setting.conf.

<figure>
  <img src="/assets/images/experimental/webworm-softether-vpn-ntmonitor-espionage-by-the-numbers.svg" alt="Headline figures for NtMonitor including zero new malicious functions and one antivirus detection" width="1200" height="675" loading="lazy">
  <figcaption>The tool adds nothing malicious, which is exactly why so few scanners flagged it. Data: Rapid7, ESET.</figcaption>
</figure>

## Who is Webworm?

Webworm is a China-aligned espionage group. The Hacker News says Broadcom-owned Symantec first publicly detailed it in September 2022. ESET, which has tracked the group since then, says Webworm originally targeted organisations in Asia, slowed down there in 2024 and moved toward Europe. ESET links it to two other China-aligned groups it tracks, SixLittleMonkeys and FishMonger.

### Where it has struck

The sources describe the victims differently, and that difference matters for who should pay attention.

| Source | Victims described |
|---|---|
| Rapid7 (Nov 2026) | Government organisations, especially in Europe |
| ESET (May 2026) | Governments in Belgium, Italy, Serbia and Poland; a university in South Africa; files taken from a Spanish government body |
| The Hacker News (Nov 2026) | Government, IT services and electric power companies in Russia, Georgia, Mongolia and other Asian countries |

The Hacker News list appears to describe the group's earlier history, while Rapid7 and ESET focus on recent European activity. None of the sources names the victim connected to the NtMonitor sample.

## How did Webworm move from malware to legitimate tools?

NtMonitor is the latest step in a shift ESET documented in May 2026. In 2022, according to ESET's summary of Symantec's report, Webworm relied on two remote access trojans, McRat (also known as 9002 RAT) and Trochilus. By 2024 ESET saw the group moving to legitimate or semi-legitimate tools, including SoftEther VPN, which lack a full backdoor command set and leave operators to work through cmd.exe or PowerShell.

<figure>
  <img src="/assets/images/experimental/webworm-softether-vpn-ntmonitor-espionage-timeline.svg" alt="Timeline of Webworm activity from Symantec's 2022 report to Rapid7's NtMonitor research" width="1200" height="675" loading="lazy">
  <figcaption>Four years separate Webworm's first public exposure and a toolset built mostly from legitimate software. Data: ESET, Rapid7, The Hacker News.</figcaption>
</figure>

### The 2025 toolkit ESET found

ESET's research, "Webworm: New burrowing techniques", describes a 2025 toolset with two new backdoors and several proxies:

- **EchoCreep**, a backdoor written in Go that takes commands through Discord. ESET decrypted 433 Discord messages and believes there were four victims, with the first real compromise on 9 April 2025.
- **GraphWorm**, a backdoor that uses the Microsoft Graph API and OneDrive folders as its command channel.
- **Proxies**: the public tools iox and frp, plus custom ones ESET calls WormFrp, ChainWorm, SmuxProxy and WormSocket.
- **Reconnaissance**: dirsearch and nuclei, run against 56 targets in countries including Spain, Hungary, Belgium, Nigeria, Czechia and Serbia.

ESET reached the attribution by decrypting EchoCreep's Discord traffic, which led to a GitHub repository staging a SoftEther VPN application. A SoftEther config in that repository pointed to an IP address already tied to Webworm. ESET says the group likely pairs its proxies with SoftEther VPN to cover its tracks, and that its VPN and proxy servers ran on Vultr and IT7 Networks.

### Where NtMonitor fits

Rapid7 says ESET's report noted the shift to dual-use tools such as SoftEther, and describes NtMonitor as quite likely a new evolution of that tooling. The logic is simple: stock SoftEther is easy to fingerprint, so Webworm rebuilt it until common signatures stopped matching.

## Why is the attribution only moderate confidence?

Rapid7 attributes NtMonitor to Webworm with moderate confidence and gives three reasons. The techniques match ESET's Webworm reporting. The decrypted configs bridge, or "cascade", a remote network into the local one, consistent with how Webworm used SoftEther before. And in configs that did not look like deliberate tests, the remote address sat in AS 20473, The Constant Company, LLC, a network that includes Vultr and that Rapid7 says has often been associated with Webworm.

That is circumstantial evidence. Vultr hosts a huge amount of legitimate and criminal infrastructure, and any group could repack open-source software. Treat the attribution as Rapid7 states it, not as settled fact.

## How does this compare with other stealthy access tools?

NtMonitor belongs to a broader trend of attackers hiding in software or services defenders already trust. The table compares it with Webworm's own earlier tools and with two cases covered on this site.

| Tool | Operator | Custom malicious code? | How it hides |
|---|---|---|---|
| McRat / Trochilus (2022) | Webworm | Yes | Classic RAT traffic |
| EchoCreep / GraphWorm (2025) | Webworm | Yes | Discord and OneDrive as C2 |
| NtMonitor (2026) | Webworm (moderate confidence) | No, per Rapid7 | Rebranded open-source VPN |
| Cereal (2026) | Turla | Yes | Commands inside Exchange web traffic |
| KUKURAT (2026) | Tracked by Unit 42 | Yes | C2 over HTTP/3 and QUIC |

Our breakdown of [Turla's Cereal toolset hiding inside Exchange](/experimental/turla-cereal-malware-exchange-server-detection/) shows a different answer to the same problem: blend into a trusted server instead of a trusted product. The [KUKURAT HTTP/3 RAT](/experimental/kukurat-http3-rat-quic-c2-southeast-asia/) hides in a protocol many networks barely inspect, and [NotC2](/experimental/notc2-aws-bedrock-c2-detection/) shows the red team version of building command channels from legitimate cloud services.

## Who is affected, and how do you check exposure?

Government organisations in Europe are the clearest audience, given both Rapid7's and ESET's descriptions. But the technique is portable. Any network where SoftEther, or any unapproved VPN software, could run unnoticed is exposed to the same idea.

Three quick checks:

1. **Inventory VPN software.** Search endpoints and servers for SoftEther binaries, the SEVPNBRIDGE service and any product calling itself "Network Monitor Software".
2. **Check the registry.** Look for keys under Software\SoftEther Project, including Software\SoftEther Project\NtMonitor VPN.
3. **Review outbound connections.** Long-lived HTTPS sessions from servers to hosting providers such as Vultr deserve a second look, especially from machines that have no business talking to them.

## How do you detect the Webworm SoftEther VPN repack?

Rapid7 published three YARA rules, an indicator list and a script that decrypts RCEN configs in its Rapid7-Labs GitHub repository. Start there, then add behavioural checks, because Rapid7 itself warns that the endpoints and watermark are easy to change.

### Files and host artefacts

- **YARA**: one rule matches the strings @setting.conf, /update/picture.cgi and /update/alive.cgi in a PE file; one matches the leftover PDB path; one matches encrypted configs that start with RCEN.
- **Files**: netcapa.exe, setting.conf and %TEMP%\@setting.conf.
- **Hashes**: Rapid7 lists the SHA-256 of the executable and two config files; use the repository for the full list rather than copying them by hand.
- **Firewall changes**: SoftEther can add Windows Firewall rules on its own. New rules mentioning NtMonitor VPN, or SoftEther rules you did not create, are a strong signal.

### Network detection

<figure>
  <img src="/assets/images/experimental/webworm-softether-vpn-ntmonitor-espionage-detection.svg" alt="Four signals that identify an NtMonitor handshake in inspected HTTPS traffic" width="1200" height="675" loading="lazy">
  <figcaption>The handshake gives itself away when an image upload claims to be JPEG but carries PNG bytes. Data: Rapid7.</figcaption>
</figure>

If you decrypt TLS, Rapid7's guidance is to look for POST requests to /update/picture.cgi with a Content-Type of image/jpeg and a body that begins with a PNG file signature and IHDR header. Without TLS inspection, fall back on flow data: persistent HTTPS sessions from internal hosts to the IP in Rapid7's list or to AS 20473 ranges you do not normally use.

### ATT&CK techniques Rapid7 lists

| Technique | ID |
|---|---|
| Develop Capabilities: Malware | T1587.001 |
| Obfuscated Files or Information: Encrypted/Encoded File | T1027.013 |
| Deobfuscate/Decode Files or Information | T1140 |
| Masquerading: Match Legitimate Resource Name or Location | T1036.005 |
| Obfuscated Files or Information: Indicator Removal from Tools | T1027.005 |
| Network Boundary Bridging | T1599 |
| Application Layer Protocol | T1071 |
| Proxy: Internal Proxy | T1090.001 |

Rapid7 also maps the Windows host firewall modification behaviour; see the original post for its exact mapping.

## How do you mitigate it?

1. **Block unapproved VPN and tunnelling software** with application control. If SoftEther is not part of your estate, no host should be able to run it under any name.
2. **Hunt now with Rapid7's YARA rules** across servers and workstations, and decrypt any RCEN files you find with the published script to recover the remote endpoint.
3. **Restrict server egress.** Servers should reach only the destinations they need. A bridge that cannot reach its remote server is useless.
4. **Alert on new services and firewall rules** created outside change management, especially on domain controllers and file servers.
5. **Inspect TLS where policy allows**, at least for server traffic, so handshake tricks like the PNG watermark are visible.
6. **Track the wider toolkit.** ESET's indicators for EchoCreep, GraphWorm and the custom proxies are still relevant if Webworm is in your threat model.

## What is still unknown?

- **Initial access.** Neither Rapid7 nor ESET says how Webworm got into victim networks. ESET found a SquirrelMail exploit run against a Serbian webmail target but did not confirm an entry point.
- **Victims of NtMonitor.** Rapid7 analysed one public sample and public configs. It does not name a victim or say how many organisations ran the tool.
- **Deployment and persistence.** Rapid7 describes no install path or persistence beyond normal SoftEther service behaviour.
- **Regional focus.** Sources disagree on the group's main targets, as the table above shows.
- **Detection rates today.** The single-engine detection figure is from Rapid7's analysis time; coverage has likely changed since publication.

## The bottom line

NtMonitor shows that an espionage group does not need new malware to get persistent access to a government network; it needs legitimate software that defenders are not watching. Rapid7's moderate-confidence link to Webworm fits a four-year shift from custom RATs to dual-use tools. The fix is less about signatures and more about knowing which VPN and tunnelling software is allowed to run at all.

## Sources

- [Rapid7: Spying on Governments with Zero Lines of Malware: A Custom SoftEther Bridge in Webworm's Toolkit](https://www.rapid7.com/blog/post/tr-spying-on-governments-no-malware-custom-webworms-toolkit-softether-bridge/)
- [Rapid7-Labs: Webworm NtMonitor IoCs](https://github.com/rapid7/Rapid7-Labs/tree/main/IOCs/Webworm_NtMonitor_IOCs.txt)
- [Rapid7-Labs: Webworm NtMonitor YARA rules](https://github.com/rapid7/Rapid7-Labs/tree/main/Yara/Webworm_NtMonitor.yar)
- [ESET Research: Webworm: New burrowing techniques](https://www.eset.com/blog/en/research/webworm-new-burrowing-techniques/)
- [The Hacker News: Webworm Suspected of Modifying SoftEther VPN to Evade Detection and Hide Remote Access](https://thehackernews.com/2026/11/webworm-suspected-of-modifying.html)
- [SoftEtherVPN on GitHub](https://github.com/SoftEtherVPN/SoftEtherVPN)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
