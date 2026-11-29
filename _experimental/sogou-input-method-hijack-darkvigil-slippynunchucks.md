---
title: "Sogou Input Method Hijack: Your Keyboard Fetched a Backdoor"
short_title: "Sogou IME Hijack"
description: "Sogou Input Method hijack: ESET says SlippyNunchucks rerouted the IME's plain-HTTP config requests to install the DarkVigil backdoor. Fixed in Sogou 16.10."
date: 2026-11-29
order: 110
image: /assets/images/experimental/sogou-input-method-hijack-darkvigil-slippynunchucks.png
image_alt: "Sogou Input Method hijack delivering the DarkVigil backdoor through a poisoned configuration request"
tags: [Sogou Input Method hijack, SlippyNunchucks, DarkVigil, ESET Research, DNS hijacking, cyber espionage, threat intelligence]
tldr:
  - "ESET Research reported on 4 November 2026 that a China-aligned group it calls SlippyNunchucks abused Sogou Input Method to install its DarkVigil backdoor, starting on 1 July 2026."
  - "Sogou's SGTool.exe fetched a brand-promotion config over plain HTTP; with DNS for config.pinyin.sogou.com under attacker control, the config told it to download a signed Adobe helper and a malicious libcef.dll."
  - "Tencent fixed the issue, tracked as CVE-2026-120422, in Sogou Input Method 16.10 by moving the requests to HTTPS with certificate validation."
  - "ESET does not know where the DNS manipulation happened: compromised routers and ISP-level interception are both possible, so defenders should check network gear as well as endpoints."
faq:
  - q: "What is the Sogou Input Method hijack?"
    a: "It is a 2026 espionage campaign documented by ESET in which attackers answered Sogou Input Method's unencrypted configuration requests with a malicious config. The config made Sogou's own updater download and run the DarkVigil backdoor on Windows machines."
  - q: "Who is SlippyNunchucks?"
    a: "SlippyNunchucks is ESET's name for a China-aligned APT group active since at least September 2023. ESET assesses with high confidence that it supports a nation-state surveillance effort aligned with the interests of the Chinese government."
  - q: "What is DarkVigil malware?"
    a: "DarkVigil, also called FDMTP, is a modular .NET backdoor with more than 20 known plugins. It talks to its servers over DMTP, a binary protocol from the open-source TouchSocket library, and stores pushed plugins in the Windows registry."
  - q: "Which Sogou version fixes CVE-2026-120422?"
    a: "Sogou Input Method 16.10, released by Tencent at the end of October 2026, moves the affected requests from HTTP to HTTPS and adds certificate validation. ESET does not list which older versions were affected, so treat any version before 16.10 as exposed."
  - q: "Is DarkVigil the same as Mustang Panda malware?"
    a: "Public reporting has linked DarkVigil to Mustang Panda, but ESET says its telemetry shows no overlap between the two and treats SlippyNunchucks as a separate group."
  - q: "How did the attackers control DNS?"
    a: "ESET does not know. It lists compromised routers with malicious DNS settings, implanted routers and ISP-level interception as possibilities, without confirming any of them."
  - q: "How do I check if a machine was infected?"
    a: "Look for a SogouComMgr.exe that is actually Adobe Licensing WF Helper, a libcef.dll inside the SogouInput Components folder, values under HKCU\\Software\\Microsoft\\IME\\ named after the host ID, and traffic to the domains and IPs in ESET's malware-ioc repository."
  - q: "Who was targeted?"
    a: "ESET saw victims in Hong Kong, Thailand, Japan, Vietnam, Sri Lanka and Oman, including a Chinese-language online betting operator. It did not publish victim counts."
---

A Chinese keyboard app installed a spy backdoor on its users' computers, and it did so using its own legitimate updater. ESET says the Sogou Input Method sent a configuration request over plain HTTP, the attackers answered it, and Sogou did the rest.

In short: the Sogou Input Method hijack is an espionage campaign in which a China-aligned group ESET calls SlippyNunchucks redirected Sogou's unencrypted config requests to its own server and used them to drop the DarkVigil backdoor. ESET first saw it on 1 July 2026, Tencent fixed it in Sogou 16.10, and the flaw is tracked as CVE-2026-120422.

This article explains how the hijack worked, what DarkVigil does, who was hit, how it compares with earlier attacks on the same software, and what defenders should check.

* TOC
{:toc}

## What is the Sogou Input Method hijack?

It is the abuse of a feature, not a classic exploit. Sogou Input Method (also known as Sogou Pinyin) is a widely used Chinese input method editor, or IME: the software that turns keystrokes into Chinese characters. It launched in 2006 and Tencent has owned it since 2021.

ESET researcher Anh Ho published the analysis on 4 November 2026. The report says SlippyNunchucks controlled the DNS answers for a Sogou configuration host in victims' environments, so the IME downloaded a malicious config from an attacker server and then installed the payloads that config named.

### The brand-promotion feature that was abused

In April 2016 Sogou started a programme that shows approved brand names in its candidate list with a small green sprout icon. To fetch the icons for these branded dictionaries, a Sogou task dispatcher called SGTool.exe requests a config from `config.pinyin.sogou[.]com/api/brandScd/getBrandScd.php`.

The response is encrypted with AES-256-CBC, but the key and IV sit inside SGTool.exe itself. The bigger problem, per ESET, is transport: the host has 20 endpoints that SGTool.exe calls over unencrypted HTTP, even though the server supports HTTPS with a valid Tencent certificate. Anyone who controls the network path or DNS can answer those requests.

## How did the attack work, step by step?

ESET describes a six-stage chain. Each step uses legitimate Sogou or Adobe code until the very last file.

<figure>
  <img src="/assets/images/experimental/sogou-input-method-hijack-darkvigil-slippynunchucks-attack-chain.svg" alt="Six-step diagram of the Sogou Input Method hijack from HTTP config request to DarkVigil side-loading" width="1200" height="675" loading="lazy">
  <figcaption>Only the final DLL is malicious: every earlier step reuses Sogou's own update logic. Data: ESET Research.</figcaption>
</figure>

### Steps 1 to 3: the poisoned config

When SGTool.exe ran its dictionary update command, the name `config.pinyin.sogou[.]com` resolved to one of two attacker staging servers, `47.239.250[.]102` or `47.237.122[.]175`, both serving the attacker domain `sogou-cdn[.]com`. The server returned a config encrypted the same way as Sogou's real one.

That config pointed SGTool.exe at two downloads. The attackers filled in the md5 fields to match their files, so Sogou's integrity check passed. They also used the icon path fields to choose where the files landed on disk.

### Steps 4 to 6: side-loading through a signed binary

The two files were a legitimate, signed Adobe Licensing WF Helper renamed to biz_helper.exe, and a malicious libcef.dll containing DarkVigil. DLL side-loading means placing a malicious library next to a trusted program so the program loads it by name; here the Adobe binary loaded libcef.dll.

ESET saw two placement methods, only one active at a time:

1. **Replace the component manager.** biz_helper.exe is written over `SogouInput\Components\SogouComMgr.exe`. Every time SGTool.exe installs or loads a component, the Adobe binary runs instead and side-loads DarkVigil.
2. **Hide in a versioned folder.** If an update restores SogouComMgr.exe, the payloads go into `Components\biz_center\<version>\`, where Sogou launches them through its BizCenterCom bundle. A later Sogou update with a new version number breaks this method.

ESET calls both methods highly destructive and likely to break parts of Sogou. They also remove the need for separate persistence, because Sogou's own component loading keeps the backdoor running.

## Who is SlippyNunchucks?

SlippyNunchucks is ESET's name for the operator of the DarkVigil toolset, active since at least 15 September 2023. ESET says it assesses with high confidence that the group is associated with a nation-state surveillance effort aligned with Chinese government interests. The Hacker News described the same link more cautiously as suspected.

### The Mustang Panda question

Earlier public reporting tied DarkVigil, under the name FDMTP, to Mustang Panda (also tracked as Twill Typhoon). ESET says its telemetry shows no overlap between DarkVigil activity and Mustang Panda, so it tracks SlippyNunchucks as a separate group. Fortinet, in its own FDMTP report, also declined to attribute firmly and only noted overlap with a campaign another vendor linked to Twill Typhoon.

### A habit of abusing Chinese apps

ESET says the group has abused several Chinese-market applications since 2025, including QuickFox, QingTalk, MiYunChat, SoftCam and tawk.to, as well as Sogou. The pattern is consistent: get inside software a Chinese-speaking target already trusts. A similar trust-the-vendor problem drove the [Q-Dir and DesktopOK supply chain attack](/experimental/q-dir-desktopok-supply-chain-attack-python-rat/), though that one compromised the official downloads rather than the network path.

## What is DarkVigil malware?

DarkVigil is a modular .NET backdoor with more than 20 known plugins. ESET named it after the internal framework name "Vigil", found in .NET library names and debug paths left in samples. The same operators also run a web panel, with a Vigil logo, for browsing stolen data.

### DMTP, the C2 protocol

DarkVigil is built on TouchSocket, an open-source .NET networking library, and uses its Duplex Message Transport Protocol, or DMTP. DMTP is a binary protocol that can run over TCP, UDP, HTTP, WebSocket or named pipes and supports remote procedure calls in both directions.

Every DMTP packet starts with the two-byte magic value "dm", followed by a flag, a length and the data. In the samples ESET analysed, the client used the library's default handshake token, "Dmtp". Both details are useful for network detection.

### How plugins are loaded

The server pushes plugins using DMTP's own file transfer, then tells the client to store them. ESET says each compressed plugin is written under `HKCU\Software\Microsoft\IME\<HWID>\` and later decompressed and loaded straight into .NET memory. One example plugin is named Pillager.

<figure>
  <img src="/assets/images/experimental/sogou-input-method-hijack-darkvigil-slippynunchucks-plugin-loading.svg" alt="Five-step flow showing how DarkVigil receives, stores and runs plugins from its server" width="1200" height="675" loading="lazy">
  <figcaption>Plugins live in the registry, not on disk, which is why registry monitoring matters for DarkVigil. Data: ESET Research.</figcaption>
</figure>

ESET notes that its protocol analysis comes from a 2025 sample, so newer builds may differ.

## Who was targeted, and where?

Since 1 July 2026, ESET observed victims in Hong Kong, Thailand, Japan, Vietnam, Sri Lanka and Oman. Its broader profile of the group also mentions individuals in Germany, Russia, the UK and Austria, a university student in Denmark and an internet cafe in Dubai.

The most notable victim is a multinational Chinese-language online betting operator active in Sri Lanka, the Philippines and Hong Kong. ESET connects this to a wider pattern of China-aligned groups appearing to support Chinese law enforcement against scam and gambling networks in Southeast Asia. ESET did not publish victim counts.

<figure>
  <img src="/assets/images/experimental/sogou-input-method-hijack-darkvigil-slippynunchucks-key-numbers.svg" alt="Four headline numbers from ESET's SlippyNunchucks research on the Sogou hijack" width="1200" height="675" loading="lazy">
  <figcaption>Twenty plain-HTTP endpoints gave the attackers plenty of room; ESET counted victims in six countries. Data: ESET Research.</figcaption>
</figure>

## Timeline: from first activity to the fix

The Sogou campaign started almost immediately after the group lost its previous delivery route. Fortinet reported that QuickFox, a VPN proxy and game accelerator popular with Chinese users abroad, shipped trojanized Windows builds from mid-2025 and that a clean version, 3.59.6, was first seen on 29 June 2026. ESET says Sogou hijacking began on 1 July, three days after QuickFox cleaned up.

<figure>
  <img src="/assets/images/experimental/sogou-input-method-hijack-darkvigil-slippynunchucks-timeline.svg" alt="Timeline from SlippyNunchucks first activity in 2023 to ESET's November 2026 report" width="1200" height="675" loading="lazy">
  <figcaption>The group switched to Sogou within days of QuickFox removing its trojanized code. Data: ESET Research, Fortinet.</figcaption>
</figure>

ESET reported the issue to the Tencent Security Response Center on 11 September 2026. Tencent acknowledged it on 21 September and shipped Sogou 16.10 on 30 October (ESET's own report also gives 29 October in one place). ESET, acting as a CVE Numbering Authority, issued CVE-2026-120422 on 2 November and published two days later.

## How does this compare with earlier attacks on the same users?

Sogou and QuickFox have now been abused three different ways in about a year. The table compares them.

| Case | Reported by | Entry point | Payload | Fix |
|---|---|---|---|---|
| QuickFox trojanized installer | Fortinet, 4 Aug 2026 | Two lines of JavaScript added to the Electron app, loading scripts from a lookalike domain | FDMTP (DarkVigil) | Removed in QuickFox 3.59.6 |
| Sogou CVE-2026-51990 | Gen Digital, 10 Sep 2026 | One-click link to the sgbiz: protocol handler, then an old embedded Chromium exploited | GRAYRABBIT, attributed by Gen to UNC3569 | Sogou 16.3.0.3498 |
| Sogou config hijack (CVE-2026-120422) | ESET, 4 Nov 2026 | Unencrypted config request answered via hijacked DNS | DarkVigil | Sogou 16.10 |

The three cases share one lesson. Software aimed at a specific language community often has a small security team, old components and update paths nobody audits. Gen noted that Tencent's fix for CVE-2026-51990 did not change the outdated embedded browser or its disabled sandbox, which suggests more bugs may follow.

The Sogou hijack is also another example of espionage groups hiding inside trusted traffic rather than writing noisy implants. [Webworm's SoftEther VPN repack](/experimental/webworm-softether-vpn-ntmonitor-espionage/) and the [GitDoor and GraphDoor backdoors](/experimental/gitdoor-graphdoor-backdoors-github-sharepoint-c2/) follow the same logic from different directions.

## Who is affected, and how do you check exposure?

Any Windows machine running Sogou Input Method before 16.10 on a network where an attacker can influence DNS was exposed. That makes three groups most relevant:

- Organisations with Chinese-speaking staff, especially in Southeast Asia, the Gulf and Japan.
- Online gambling and payment operators serving Chinese-language customers.
- Anyone running Sogou on unmanaged or home networks with consumer routers.

To check exposure, inventory Sogou installs and their versions through your software management or EDR tooling. Then review DNS: any resolution of `config.pinyin.sogou[.]com` to an address outside Tencent's ranges, especially the two staging IPs above, is a strong signal.

## How do you detect DarkVigil and the Sogou hijack?

Start with the host artefacts ESET describes, then the network.

### Host and file checks

- A `SogouComMgr.exe` whose signature or version info says Adobe Licensing WF Helper. ESET gives SHA-1 `79188C8DE2378B437D39E867475C5B4714A0D7C9` for the renamed Adobe file.
- A `libcef.dll` inside the SogouInput Components folder or a `biz_center\<version>\` subfolder. ESET lists SHA-1 `8A60A8E90E1F5F08F28FE5A6DD57BD686C20DC23` (Win64/Agent.KSV).
- Large binary values under `HKCU\Software\Microsoft\IME\<HWID>\`, where DarkVigil stores plugins.
- SGTool.exe or SogouComMgr.exe spawning or loading unexpected binaries, which is visible in Sysmon process and image-load events.

### Network checks

- DNS logs where the Sogou config host resolves unusually, and HTTP requests to `getBrandScd.php` going to non-Tencent addresses.
- Connections to `sogou-cdn[.]com`, `blog.wangmengfun[.]top`, `update.mssproxy[.]net` or `img.fusfun[.]top`, all listed by ESET.
- Raw TCP sessions whose payloads start with the ASCII bytes "dm" and contain the default "Dmtp" token.

ESET's full list of hashes, domains and IPs is in its public [malware-ioc repository](https://github.com/eset/malware-ioc/tree/master/slippynunchucks/). Note that The Hacker News maps one staging IP to a different domain than ESET's table does; use ESET's data.

### ATT&CK techniques ESET lists

| Tactic | Technique |
|---|---|
| Initial Access | T1659 Content Injection |
| Stealth | T1574.001 Hijack Execution Flow: DLL |
| Stealth | T1036.005 Masquerading: Match Legitimate Resource Name or Location |
| Defense Impairment | T1112 Modify Registry |
| Credential Access | T1557 Adversary-in-the-Middle |
| Command and Control | T1071.001 Application Layer Protocol: Web Protocols |
| Command and Control | T1105 Ingress Tool Transfer |
| Command and Control | T1573 Encrypted Channel |
| Exfiltration | T1041 Exfiltration Over C2 Channel |

## How do you mitigate it?

ESET's report has no formal recommendations section, so the list below combines the vendor fix with standard practice for this kind of attack.

1. **Update Sogou Input Method to 16.10 or later** everywhere it is installed. This is the fix Tencent shipped for CVE-2026-120422.
2. **Remove Sogou where it is not needed.** Three distinct abuse paths in a year is a reason to treat it as high-risk software on sensitive hosts.
3. **Hunt on machines that ran older versions** using the host and network checks above before assuming the update cleaned them; the update does not remove an existing DarkVigil infection.
4. **Check routers and DNS settings** at affected sites, including branch offices and home workers, since ESET could not rule out compromised routers.
5. **Force DNS through resolvers you control** and alert on endpoints that use other resolvers.
6. **Block the published indicators** from ESET's repository at the proxy, DNS and firewall layers.
7. **Flag any software that updates over plain HTTP.** The same weakness in a different app would allow the same attack.

## What is still unknown?

- **Where DNS was hijacked.** ESET calls the method unresolved and lists routers and ISP-level interception only as possibilities.
- **Which versions were vulnerable.** Neither ESET nor The Hacker News lists the first affected version, only the fix.
- **How many victims there are.** ESET says the volume and spread of compromises first suggested an exploit, but publishes no count.
- **Whether DarkVigil has changed.** The protocol analysis is based on a 2025 sample.
- **One date.** ESET's report gives both 29 and 30 October for the Sogou 16.10 release.

## The bottom line

SlippyNunchucks did not need a zero-day exploit. It needed one unencrypted config request from a trusted keyboard app and control of the DNS answer, and Sogou's own updater installed DarkVigil for it. Update Sogou to 16.10, hunt on machines that ran older versions, and treat any software that updates over plain HTTP as an open door.

## Sources

- [ESET Research: SlippyNunchucks hijacks Sogou Input Method's brand promotion mechanism to distribute malware](https://www.eset.com/blog/en/research/slippynunchucks-hijacks-sogou-input-methods-brand-promotion-mechanism-to-distribute-malware)
- [ESET malware-ioc: slippynunchucks](https://github.com/eset/malware-ioc/tree/master/slippynunchucks/)
- [The Hacker News: China-Aligned Hackers Hijack Sogou Input Method DNS Requests to Deploy DarkVigil Backdoor](https://thehackernews.com/2026/11/china-aligned-hackers-hijack-sogou.html)
- [Fortinet FortiGuard Labs: QuickFox supply chain attack used to deploy FDMTP implant](https://www.fortinet.com/blog/threat-research/quickfox-supply-chain-attack-used-to-deploy-fdmtp-implant)
- [Gen Digital: Gray Rabbits and the Tale of a One-Click Backdoor](https://www.gendigital.com/blog/insights/research/one-click-backdoor-sogou)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
