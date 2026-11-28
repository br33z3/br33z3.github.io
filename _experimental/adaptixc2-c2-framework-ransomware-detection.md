---
title: "AdaptixC2: The Red Team C2 Now Running Real Intrusions"
short_title: "AdaptixC2"
description: "AdaptixC2 is a free red team C2 with 3,962 GitHub stars. Tropic Trooper, ransomware crews and a PaperCut zero-day intrusion used it. How to detect it."
date: 2026-11-29
order: 54
image: /assets/images/experimental/adaptixc2-c2-framework-ransomware-detection.png
image_alt: "AdaptixC2 open-source red team C2 framework now used in ransomware and espionage intrusions"
tags: [AdaptixC2, command and control, red team tools, Tropic Trooper, PaperCut, threat detection, ransomware]
tldr:
  - "AdaptixC2 is an open-source, GPL-3.0 command-and-control framework for penetration testers. On 29 November 2026 its GitHub repository had 3,962 stars and 728 forks, and Kali Linux ships it as a package."
  - "Unit 42 first saw it in real attacks in May 2025. Since then Silent Push tied it to ransomware operations, Zscaler caught Tropic Trooper using it with GitHub Issues as a C2 channel, and eSentire found it at the end of a PaperCut MF zero-day intrusion."
  - "In the eSentire case the attackers went from an internet-facing print server to a domain controller in under two days and staged the Active Directory database for theft."
  - "Detection works best on behaviour around the beacon: odd parent processes, trojanized copies of signed apps, service binpath changes, credential-dumping BOFs and C2 hidden in trusted services such as GitHub."
faq:
  - q: "What is AdaptixC2?"
    a: "AdaptixC2 is a free, open-source post-exploitation and adversarial emulation framework built for penetration testers. It has a server, a graphical client and beacon agents that talk over HTTP, SMB named pipes or raw TCP, and it can be extended with plugins called extenders and with Beacon Object Files."
  - q: "Is AdaptixC2 malware?"
    a: "No. AdaptixC2 is a legitimate red team tool, packaged by Kali Linux for authorised penetration testing. It becomes malicious when attackers use it, which Unit 42, Silent Push, Zscaler and eSentire have all documented since 2025."
  - q: "Who uses AdaptixC2 in real attacks?"
    a: "Public reports name Tropic Trooper (Zscaler, high confidence), an Akira ransomware affiliate (cited by Silent Push from The DFIR Report), Fog ransomware operators (Unit 42) and unnamed actors who exploited PaperCut MF zero-days against an education customer (eSentire)."
  - q: "Who made AdaptixC2?"
    a: "The top committer to the AdaptixC2 GitHub repository is the user RalfHacker, with 659 commits. Silent Push assesses with moderate confidence that ties between RalfHacker and criminal activity are non-trivial, but says the evidence does not conclusively show direct involvement."
  - q: "Is AdaptixC2 a Cobalt Strike alternative?"
    a: "It fills a similar role: a team server, beacons and Beacon Object File support. Zscaler reported that Tropic Trooper moved to AdaptixC2 after earlier using Cobalt Strike Beacon and Mythic Merlin, which shows attackers treating it as a replacement."
  - q: "How do you detect AdaptixC2?"
    a: "Use the YARA rules Unit 42 published for its beacons and loaders, but do not rely on them alone, since attackers recompile and obfuscate it. Hunt for the surrounding behaviour: in-memory PowerShell loaders, trojanized signed binaries in odd folders, service binpath changes, LSASS access and C2 traffic to GitHub, Teams or cloud storage from unusual processes."
  - q: "What ports and URLs does the default AdaptixC2 beacon use?"
    a: "Unit 42 reports a default HTTP beacon configuration of 172.16.196.1 on port 4443, POST requests to /uri.php and a header named X-Beacon-Id. Real attackers change these: eSentire saw the header replaced with an Authorization header and a Chrome user agent."
  - q: "Which PaperCut vulnerabilities led to AdaptixC2?"
    a: "eSentire tied the intrusion to two PaperCut MF zero-days, CVE-2026-82078 and CVE-2026-81578, exploited on a print server running PaperCut MF 24.0.2. Organisations running PaperCut MF or NG should patch and restrict access to the application server."
---

A free red team framework with a graphical client and 3,962 GitHub stars has turned up in espionage against Taiwan, in ransomware cases and at the end of a print server zero-day that reached a domain controller in under two days. Its name is AdaptixC2.

In short: AdaptixC2 is an open-source command-and-control (C2) framework written for penetration testers, and since May 2025 security vendors have repeatedly found real attackers using it, so defenders should hunt for it the way they already hunt for Cobalt Strike.

This guide covers what AdaptixC2 is, who has used it, how three documented intrusions worked, and what to look for in your logs.

* TOC
{:toc}

## What is AdaptixC2?

AdaptixC2 is a free post-exploitation and adversarial emulation framework. Post-exploitation means everything an operator does after first access: running commands, moving files, stealing credentials and moving to other machines.

A C2 framework is the server and agent software that lets an operator control compromised machines remotely. AdaptixC2 has three parts: a team server, a graphical client for operators and beacon agents that run on targets. A beacon is the small implant that checks in with the server for new tasks.

### The project in numbers

The GitHub API shows the repository `Adaptix-Framework/AdaptixC2` was created on 21 August 2024. On 29 November 2026 it had 3,962 stars, 728 forks and a GPL-3.0 licence, with its last push on 1 November 2026. The code is mostly C++, C and Go. There are no GitHub releases, only tags up to v1.2.

The top committer is the user RalfHacker, with 659 commits. A companion repository, `Adaptix-Framework/Extension-Kit`, holds add-on modules and had 598 stars.

Kali Linux packages it as `adaptixc2`, describing it as a framework for authorised penetration testing. The Kali package installs two programs, `adaptixserver` and `adaptixclient`.

<figure>
  <img src="/assets/images/experimental/adaptixc2-c2-framework-ransomware-detection-github-stats.svg" alt="Headline GitHub figures for AdaptixC2: 3,962 stars, 728 forks and 659 commits by its top author." width="1200" height="675" loading="lazy">
  <figcaption>AdaptixC2 is a mature, actively maintained project, which is exactly why attackers find it useful (data: GitHub API).</figcaption>
</figure>

## What can AdaptixC2 do?

Palo Alto Networks Unit 42 published the first detailed analysis in September 2025. It describes a modular design built around "extenders", plugins that add new listeners and agent types.

### Beacon types

Unit 42 documents three beacon profiles:

| Beacon | How it talks | Why an operator picks it |
|---|---|---|
| BEACON_HTTP | HTTP or HTTPS with configurable servers, ports, URIs, headers and user agent | The most common variant; blends with web traffic |
| BEACON_SMB | Windows named pipes | Useful when HTTP is blocked or watched |
| BEACON_TCP | Direct socket connections, optional prepended data | Simple protocol disguise inside a network |

A named pipe is a Windows channel that lets processes talk to each other, including across the network over SMB. Agents chained over pipes can reach machines that have no internet access.

### Built-in capabilities

According to Unit 42, beacons can list, create, change and delete files; list, kill and start processes; and act as a SOCKS4 or SOCKS5 proxy with port forwarding. Agents come as 32-bit or 64-bit EXE, DLL, service executable or raw shellcode.

Beacons also run Beacon Object Files (BOFs). A BOF is a small compiled module that runs inside the beacon's own process, so no new program appears on disk. Operators can set a kill date and working hours so the agent stops or sleeps outside chosen times.

The beacon's configuration is RC4-encrypted and embedded in the binary. Unit 42 lists the default HTTP settings as server 172.16.196.1 on port 4443, POST requests to `/uri.php` and a header called `X-Beacon-Id`.

## When did attackers start using AdaptixC2?

Unit 42 says it observed AdaptixC2 infections in early May 2025. The timeline since then shows steady adoption by different kinds of attackers.

<figure>
  <img src="/assets/images/experimental/adaptixc2-c2-framework-ransomware-detection-timeline.svg" alt="Timeline of AdaptixC2 from its 2024 GitHub release to the 2026 PaperCut intrusion." width="1200" height="675" loading="lazy">
  <figcaption>Within a year of its first public release, AdaptixC2 was appearing in real intrusions, and the pace has not slowed (data: GitHub API, Unit 42, Silent Push, Zscaler, eSentire).</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| 21 Aug 2024 | GitHub repository created | GitHub API |
| May 2025 | First infections observed | Unit 42 |
| Aug 2025 | Abuse spotted while tracking the CountLoader loader | Silent Push |
| 10 Sep 2025 | First public analysis, two case studies | Unit 42 |
| 30 Oct 2025 | Report on ties to Russian-speaking crime | Silent Push |
| 12 Mar 2026 | Tropic Trooper lure archive discovered | Zscaler |
| 31 Aug 2026 | PaperCut MF zero-day intrusion detected | eSentire |

## Who is using AdaptixC2?

The reports so far name a mix of espionage and financially motivated actors. Attribution below is in each vendor's own terms.

### Ransomware operators

Unit 42 noted Fog ransomware deployed alongside AdaptixC2 in an attack on a financial institution in Asia. Silent Push says it first saw AdaptixC2 abuse in August 2025 while tracking CountLoader, a loader that The Record describes as strongly associated with Russian ransomware gangs. Silent Push also points to a case from The DFIR Report in which an Akira ransomware affiliate used it.

### Tropic Trooper

Zscaler ThreatLabz attributes a 2026 campaign to Tropic Trooper, also known as Earth Centaur and Pirate Panda, "with high confidence". Zscaler says the group previously used Cobalt Strike Beacon and Mythic Merlin and has now moved to AdaptixC2. Targets were Chinese-speaking individuals in Taiwan and individuals in South Korea and Japan.

### Unattributed intrusions

Neither Unit 42's two case studies nor eSentire's PaperCut investigation name an actor. eSentire refers only to "threat actors".

## Who is behind AdaptixC2 itself?

Silent Push reported in October 2025 that the developer persona RalfHacker, the project's top committer, has significant ties to Russia and runs Russian-language Telegram channels promoting the framework. Silent Push "assesses with moderate confidence" that ties between RalfHacker and the criminal activity are non-trivial.

The same report stresses there is insufficient evidence to determine how far RalfHacker is involved. The Record reported that the developer did not immediately respond to a request for comment. An open-source author is not responsible for every misuse of a tool, and none of the sources claims RalfHacker took part in an attack.

## How did the three documented intrusions work?

The three public case studies use AdaptixC2 in very different ways. That variety is the main lesson: the beacon is the constant, the delivery is not.

### Case 1: the fake help desk (Unit 42)

Attackers sent Microsoft Teams messages posing as IT support, with titles such as "Help Desk (External)", and persuaded victims to start a Quick Assist remote session. A multi-stage PowerShell loader then downloaded an encrypted payload from a legitimate service, decrypted it and ran the shellcode in memory. A startup-folder shortcut gave persistence.

This is the same social engineering pattern we covered in [Com vishing attacks that fake an IT help desk call](/experimental/com-vishing-attacks-bling-libra-unit-42/). In Unit 42's second case, an installer script persisted through DLL hijacking of `msimg32.dll` and a Run key named "Updater". Unit 42 assesses with high confidence that this script was written with the help of AI, citing its numbered comments and check-mark output.

### Case 2: C2 over GitHub Issues (Zscaler)

Tropic Trooper's lure was a ZIP with military-themed document names, including a trojanized SumatraPDF reader named after an analysis of nuclear submarine cooperation. It ran a loader Zscaler calls TOSHIS, which showed a decoy PDF and then decrypted and launched an AdaptixC2 beacon in memory.

The notable part is a custom listener that uses the GitHub API as the C2 channel. The beacon posts its session key to an issue in an attacker-controlled repository. The operator creates new issues whose titles carry Base64-encoded commands, the agent polls open issues every 60 seconds and uploads output as files through the GitHub Contents API.

<figure>
  <img src="/assets/images/experimental/adaptixc2-c2-framework-ransomware-detection-github-issues-c2.svg" alt="Five-step flow of Tropic Trooper's AdaptixC2 listener that hides commands in GitHub Issues." width="1200" height="675" loading="lazy">
  <figcaption>All C2 traffic goes to api.github.com, a domain most networks allow, and the operator deleted traces fast (data: Zscaler ThreatLabz).</figcaption>
</figure>

Zscaler says beacons were often deleted within 10 seconds of upload. Because GitHub hides the agent's IP address from the operator, the beacon asked ipinfo.io for it using the hardcoded user agent `curl/8.5.0`. After access, the actor set up VS Code tunnels and scheduled tasks named `\MSDNSvc` and `\MicrosoftUDN`. A VS Code tunnel is a legitimate Microsoft feature for remote development that also gives an attacker a remote shell through Microsoft infrastructure.

Abuse of GitHub as infrastructure is a recurring theme; see also [PolinRider, the campaign that poisoned 7,609 GitHub repositories](/experimental/polinrider-github-repositories-poisoned-north-korea/).

### Case 3: PaperCut MF zero-day to domain controller (eSentire)

eSentire's Threat Response Unit detected exploitation on 31 August 2026 at a customer in the education sector. The entry point was an internet-facing print server running PaperCut MF 24.0.2, attacked through two zero-days, CVE-2026-82078 and CVE-2026-81578. eSentire describes an SQL injection through the card and ID lookup field.

<figure>
  <img src="/assets/images/experimental/adaptixc2-c2-framework-ransomware-detection-papercut-chain.svg" alt="Seven-stage chain from a PaperCut MF zero-day to AdaptixC2 and a stolen Active Directory database." width="1200" height="675" loading="lazy">
  <figcaption>The beacon arrived only after a custom loader and web shell had cleaned the logs, so the print server was the place to catch it (data: eSentire).</figcaption>
</figure>

The stages, as eSentire reports them:

1. A Java class loader was injected in memory, followed by a web shell hidden as a Jetty servlet filter that took commands through an HTTP header. A servlet filter is code that runs on every web request before the application sees it.
2. The web shell deleted application log rows and scrubbed lines from `server.log` that would reveal the exploit. It also blocked other requests using the same exploit path, keeping rival attackers out.
3. An AdaptixC2 beacon arrived as a trojanized copy of a Microsoft Copilot binary named `mscopilot.exe`, downloaded from Alibaba cloud storage. A second sample was a trojanized Pulse Secure helper renamed `PulseSecure.exe`.
4. After roughly a day of silence, operators stole a domain-privileged service account's token, queried DNS for domain controllers and copied the beacon to a domain controller over the `C$` share.
5. They launched it by changing the binary path of the `PlugPlay` service with `sc.exe`, then reverted the change.
6. They dumped credentials with Extension-Kit BOFs (hashdump, nanodump, lsadump), enabled Restricted Admin mode for pass-the-hash over RDP, and used `ntdsutil` to copy NTDS.dit, the Active Directory database, before archiving it with 7-Zip.

eSentire says the attackers reached the domain controller in less than two days. The SOC isolated the host, and the article does not report data leaving the network.

### How attackers modified the beacon

This build was not the stock beacon. eSentire found that the default `X-Beacon-Id` header had become an `Authorization` header, the user agent mimicked Chrome 126 on Windows 10, the code used control-flow flattening and the API-hashing seed was changed. Signatures written for the default build would likely miss it.

## How do the cases compare?

| | Unit 42 cases | Tropic Trooper | PaperCut intrusion |
|---|---|---|---|
| Initial access | Teams vishing and Quick Assist | ZIP lure with trojanized PDF reader | Two PaperCut MF zero-days |
| Loader | PowerShell, in memory | TOSHIS loader, in memory | Java loader and web shell |
| C2 channel | HTTP beacon | Custom GitHub Issues listener | HTTP with Authorization header |
| Persistence | Startup shortcut, Run key, DLL hijack | Scheduled tasks, VS Code tunnel | Not described |
| Goal seen | Foothold, discovery | Espionage | Active Directory database |
| Attribution | None | Tropic Trooper, high confidence | None |

## How do you detect AdaptixC2?

Treat signatures as one layer. The PaperCut and Tropic Trooper samples show that operators recompile, obfuscate and change the transport, so behaviour is more durable than hashes.

### Signatures and scanning

- Unit 42 published three YARA rules for the C beacon, the Go beacon and an API-hash loader, plus a Python extractor for HTTP beacon configs. Run them across EDR file collections and memory captures.
- Silent Push says it built a web-scanner fingerprint for AdaptixC2 servers but shares it only with clients. Defaults such as port 4443 and `/uri.php` are worth a quick check in proxy logs, but expect operators to change them.

### Behaviour to hunt

- **Help-desk to remote tool chains.** Unit 42's hunting query looks for an external Teams chat with a help-desk style title followed within 10 minutes by Quick Assist, AnyDesk, ScreenConnect or LogMeIn, then cmd or PowerShell from the same user.
- **Trojanized signed apps in odd paths.** A `mscopilot.exe` or `PulseSecure.exe` with an invalid signature, a stale checksum or an unexpected folder such as `C:\microsoft.office365\` deserves a look.
- **Service binpath changes.** `sc.exe config` on built-in services such as PlugPlay, especially run remotely and then reverted, is rare in normal admin work.
- **Credential access.** LSASS memory reads, SAM hive copies, `DisableRestrictedAdmin` set to 0 and `ntdsutil` IFM output in unusual folders.
- **C2 inside trusted services.** Non-browser, non-developer processes calling `api.github.com`, a `curl/8.5.0` user agent from a process that is not curl, and new VS Code tunnel logins.
- **Server-side signs on PaperCut.** eSentire recommends alerting on child processes of `pc-app.exe` and on missing, truncated or deleted PaperCut server logs.

### ATT&CK techniques the sources publish

Zscaler lists ATT&CK techniques for the Tropic Trooper campaign, including T1102.002 (bidirectional web service C2), T1053.005 (scheduled task), T1219.001 (IDE tunnelling), T1071.001 (web protocols) and T1620 (reflective code loading). Unit 42 references T1547.001 (Run key). eSentire publishes 14 indicators but no technique list. Use the original reports for full indicator lists.

If your environment also faces fast, automated intrusions, the timeline-hunting approach in [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) applies here too.

## How do you mitigate AdaptixC2 attacks?

AdaptixC2 is a payload, so mitigation means closing the doors it comes through and limiting what it can reach.

1. **Patch internet-facing servers first.** PaperCut MF and NG should be updated for CVE-2026-82078 and CVE-2026-81578, and application servers restricted to trusted IP addresses, as eSentire advises.
2. **Lock down remote support.** Block or restrict external Teams chats and Quick Assist where they are not needed, and train staff that IT never cold-calls to start a remote session.
3. **Limit service account privileges.** The PaperCut attackers stole a domain-privileged service account token. Accounts used by print and application servers rarely need domain admin rights.
4. **Protect credentials.** Enable LSASS protection and Credential Guard where supported, and alert on Restricted Admin registry changes.
5. **Control egress.** Decide which processes may talk to GitHub, cloud storage and tunnel services, and alert on the rest.
6. **Block unsigned or tampered binaries.** Application control that checks signatures stops trojanized copies of legitimate apps with broken signatures.
7. **Monitor log integrity.** Log deletion on an application server is itself an alert; forward logs off the host so they survive.

## Is AdaptixC2 the new Cobalt Strike?

It is too early to say. Zscaler's finding that Tropic Trooper moved from Cobalt Strike and Mythic Merlin to AdaptixC2 shows that at least one established actor treats it as a substitute. The framework offers the same core: team server, beacons and BOF support.

The catch for attackers is the same as for Cobalt Strike: popularity draws signatures. The PaperCut build already shows operators spending effort on obfuscation, which suggests the stock beacon is no longer quiet enough on its own.

## What is still unknown?

- **Scale.** No source gives a count of AdaptixC2 servers or victims. Silent Push withholds its server fingerprint.
- **The PaperCut actor.** eSentire makes no attribution and does not describe the two CVEs in detail, or report whether data left the network.
- **The developer's role.** Silent Push's moderate-confidence assessment about RalfHacker is explicitly not proof of involvement in crime.
- **Source details.** Zscaler's report gives the staging IP address in two different forms, so check the original before blocking.

## The bottom line

AdaptixC2 is a capable, free red team framework, and in 2026 it is also a working tool for espionage groups and intruders who reach domain controllers. Its beacon changes from case to case, but the steps around it do not: a way in, a loader in memory, a stolen credential and a C2 channel hidden in a trusted service. Hunt those steps and you catch AdaptixC2 even when the signature misses.

## Sources

- Unit 42 (Ofek Lahiani, Itay Cohen), [AdaptixC2: A New Open-Source Framework Leveraged in Real-World Attacks](https://unit42.paloaltonetworks.com/adaptixc2-post-exploitation-framework/), 10 September 2025
- Silent Push, [Silent Push Unearths AdaptixC2's Ties to Russian Criminal Underworld](https://www.silentpush.com/?p=14117), 30 October 2025
- The Record (Daryna Antoniuk), [report on AdaptixC2 and Russian-speaking cybercrime](https://therecord.media/open-source-adaptixc2-red-teaming-tool-russian-cybercrime), 30 October 2025
- Zscaler ThreatLabz (Yin Hong Chang, Sudeep Singh), [Tropic Trooper Pivots to AdaptixC2 and Custom Beacon Listener](https://www.zscaler.com/blogs/security-research/tropic-trooper-pivots-adaptixc2-and-custom-beacon-listener), 22 April 2026
- eSentire Threat Response Unit, [PaperCut MF Zero-Day Intrusion: Java Loader, Web Shell, and AdaptixC2](https://www.esentire.com/blog/papercut-mf-zero-day-intrusion-java-loader-web-shell-and-adaptixc2-via-cve-2026-82078-and-cve-2026-81578), 28 September 2026
- Kali Linux, [adaptixc2 package page](https://www.kali.org/tools/adaptixc2/)
- GitHub API, [Adaptix-Framework/AdaptixC2](https://github.com/Adaptix-Framework/AdaptixC2) and [Adaptix-Framework/Extension-Kit](https://github.com/Adaptix-Framework/Extension-Kit), retrieved 29 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
