---
title: "COBA Backdoor: Malware Hidden in a Microsoft-Signed DLL"
short_title: "COBA Backdoor"
description: "The COBA backdoor hides inside a Microsoft-signed vcruntime140.dll whose signature still validates. ExaTrack tracked 3 waves against Ukraine. How to detect it."
date: 2026-12-16
order: 442
image: /assets/images/experimental/coba-backdoor-microsoft-signed-dll-ukraine.png
image_alt: "COBA backdoor hidden inside the certificate table of a Microsoft-signed Windows DLL used against Ukraine"
tags: [COBA backdoor, ExaTrack, Ukraine, DLL sideloading, Authenticode, threat intelligence, threat detection]
tldr:
  - "COBA is a remote access backdoor that French security firm ExaTrack documented on 10 December 2026. It was used against Ukrainian government and defence organisations between September and December 2026."
  - "The final payload sits encrypted inside the certificate table of a genuine, Microsoft-signed vcruntime140.dll. Authenticode does not hash that table, so the file's signature still validates."
  - "A renamed, signed Office 2016 WinWord.exe side-loads a malicious WWLIB.dll, which decrypts COBA and runs it in memory. COBA then takes cmd and PowerShell commands over a WebSocket."
  - "ExaTrack has strong confidence the actor is Russian but cannot link it to any documented group. The simplest detection: a signed DLL whose certificate directory is much larger than the signature inside it."
faq:
  - q: "What is the COBA backdoor?"
    a: "COBA is a Windows remote access implant described by ExaTrack on 10 December 2026. It connects to its server over a WebSocket, sends a JSON beacon with host details, and runs cmd.exe or PowerShell commands the operator sends. It exists in a PowerShell version and a native DLL version."
  - q: "How does COBA hide inside a Microsoft-signed file?"
    a: "The attackers append an AES-encrypted blob after the genuine PKCS#7 signature in the certificate table of a Microsoft-signed vcruntime140.dll. The Authenticode hash deliberately excludes the certificate table, so Windows still reports the file as validly signed."
  - q: "Who did the COBA campaign target?"
    a: "ExaTrack says the campaign targeted Ukrainian government and defence organisations. Named recipients of the November wave included a Kyiv state design bureau, a second Kyiv design bureau and the Kharkiv office of the State Labour Service of Ukraine."
  - q: "Who is behind the COBA malware?"
    a: "ExaTrack says it has strong confidence the actor is Russian, but that the techniques are so generic it cannot link the activity to any documented threat actor. No government or vendor has publicly attributed it to a named group."
  - q: "What is WWLIB.dll and why is it in the COBA attack?"
    a: "WWLIB.dll is a library that Microsoft Word loads at start-up. The attackers ship a genuine, renamed WinWord.exe together with a malicious WWLIB.dll in the same folder, so Word loads the attacker's file instead. This is called DLL side-loading."
  - q: "How do I detect COBA on Windows?"
    a: "Hunt for signed vcruntime140.dll files whose certificate directory is clearly larger than the signature structure, WinWord or a renamed Office binary running outside Program Files and loading a local WWLIB.dll, scheduled tasks that imitate Edge or Windows Update and launch PowerShell, and the mutex Global\\WdiHubSession."
  - q: "Was COBA written with AI?"
    a: "ExaTrack says the code bears many marks of LLM generation, with verbose debug logging and comments, and is consistent with code produced by an AI assistant and then lightly edited. It does not say which tool was used."
  - q: "Where are the COBA IOCs?"
    a: "ExaTrack's report lists the indicators: file hashes, command-and-control domains such as vcred-lb[.]club, IP addresses, mutexes, scheduled task names and file paths. Use the full list in the original report rather than partial copies."
---

A Microsoft signature is supposed to mean a file has not been tampered with. In a campaign against Ukraine this autumn, attackers carried their backdoor inside a Microsoft-signed DLL, and Windows still said the signature was fine.

The COBA backdoor is a remote access implant that French security firm ExaTrack first reported on 10 December 2026, in a write-up titled "COBA autumn campaign against Ukraine". It was used against Ukrainian government and defence organisations between September and December 2026. In short: a renamed, genuine copy of Microsoft Word side-loads a malicious loader, which pulls the encrypted COBA payload out of the certificate table of a signed vcruntime140.dll and runs it in memory, giving the operator a remote shell.

ExaTrack says it has strong confidence the actor is Russian, but cannot tie it to any known group. Cyberpress and several other outlets picked up the report from 12 December.

* TOC
{:toc}

## What is the COBA backdoor?

COBA is a Windows backdoor that connects to its command-and-control (C2) server over a WebSocket, reports basic host details and runs whatever cmd.exe or PowerShell commands the operator sends back. ExaTrack found two forms of it: an obfuscated PowerShell script used in September and October, and a native Windows DLL used from late October onwards.

What makes COBA notable is not what it does once running, which is fairly basic, but how it gets loaded. The operators built a chain of trusted, Microsoft-signed files so that the malicious part stays hidden where many tools do not look.

### Key facts at a glance

| Item | Detail |
|---|---|
| Name | COBA (the actor's own panel label suggests "BSF RAT" for its tooling) |
| Reported by | ExaTrack, 10 December 2026 |
| Targets | Ukrainian government and defence organisations |
| Active | September to December 2026; related activity since late April 2026 |
| Delivery | Phishing links to RAR archives with a decoy PDF and a VBS script |
| Loader | Malicious WWLIB.dll side-loaded by a renamed, signed WinWord.exe |
| Hiding place | Certificate table of a Microsoft-signed vcruntime140.dll |
| C2 | WebSocket over TLS, JSON messages |
| Attribution | Russian actor with strong confidence, no link to a known group |

<figure>
  <img src="/assets/images/experimental/coba-backdoor-microsoft-signed-dll-ukraine-key-numbers.svg" alt="Four headline figures from the COBA campaign: three waves, 20 task names, 12 mutexes, 10-minute checks" width="1200" height="675" loading="lazy">
  <figcaption>COBA is simple once running, but the persistence around it is heavy: 20 fake task names and a watchdog every 10 minutes. Data: ExaTrack.</figcaption>
</figure>

## Who was targeted, and when?

ExaTrack describes three phishing waves, all written in Ukrainian and themed on official correspondence. Each wave used a lure a civil servant or defence engineer would expect to open.

### Wave 1: an official information request (28 October 2026)

A RAR archive titled as a request for information and a template to fill in, with a PDF lure styled as an official request. ExaTrack says it was sent the same day to recipients in several cities, including Kyiv, Dnipro, Zhytomyr and Chernivtsi, and calls it a likely bulk mailing.

### Wave 2: a technical committee ballot (18 November 2026)

An email from a Gmail address posing as the secretariat of technical committee TK 176 asked members to return a remote voting ballot "without changing the subject" so votes could be counted. The archive sat behind a Google Drive link. ExaTrack names three recipients: the Kyiv state design bureau Luch, a second Kyiv design bureau ExaTrack labels KB-A, and the Kharkiv office of the State Labour Service of Ukraine. The reply deadline in the email, 16 November, was already in the past when it was sent.

### Wave 3: comments on the "Asystent" project (2 December 2026)

The last lure claimed to carry comments from Ukraine's State Service of Special Communications and Information Protection (SSSCIP) on a research project called "Asystent". ExaTrack notes that the PDF from the second wave was reused inside this wave's second-stage archive.

<figure>
  <img src="/assets/images/experimental/coba-backdoor-microsoft-signed-dll-ukraine-timeline.svg" alt="Timeline of the COBA campaign from the first loader build in September to ExaTrack's December report" width="1200" height="675" loading="lazy">
  <figcaption>The first loader was compiled five weeks before the first phishing wave, and the toolkit kept changing until the week of disclosure. Data: ExaTrack.</figcaption>
</figure>

ExaTrack also found earlier activity from April to July 2026 that did not involve COBA payloads. It reads this as a first attempt, pointing to an actor active against Ukraine since at least late April.

## How does the COBA infection chain work?

The chain has six stages. None of them needs an exploit; each one relies on a user opening a file or on Windows trusting a signed binary.

1. **Phishing link.** The email links to a RAR archive holding a decoy PDF and a Visual Basic Script (VBS) file.
2. **VBS downloader.** The script runs anti-analysis checks (memory size, disk model, install age and system language, depending on the version) and then downloads a ZIP. ExaTrack's report describes two delivery routes: curl from Cloudflare Workers or Netlify, and a GitHub repository named to look like a .NET runtime distribution. It does not reconcile the two, so both were likely used at different times.
3. **Trusted bundle.** The ZIP contains a genuine, Microsoft-signed Office 2016 WinWord.exe under a new name (for example OfficeClickToRun.exe), a malicious WWLIB.dll, and a Microsoft-signed vcruntime140.dll carrying the payload.
4. **Side-loading.** When the renamed Word starts, it loads WWLIB.dll from its own folder. DLL side-loading is a technique where a legitimate program is tricked into loading an attacker's library because it looks for that library by name in its own directory first.
5. **Payload extraction.** WWLIB.dll reads the certificate table of vcruntime140.dll, finds the data placed after the real signature, decrypts it with AES-256 and loads COBA in memory.
6. **C2.** COBA connects over a TLS WebSocket and waits for commands.

<figure>
  <img src="/assets/images/experimental/coba-backdoor-microsoft-signed-dll-ukraine-infection-chain.svg" alt="Six-stage COBA backdoor infection chain from a phishing link to a WebSocket command channel" width="1200" height="675" loading="lazy">
  <figcaption>Only one file in the bundle, WWLIB.dll, is unsigned; everything else carries a real Microsoft signature. Data: ExaTrack.</figcaption>
</figure>

### What the loader does before COBA runs

ExaTrack lists a long set of evasion and persistence steps in WWLIB.dll. It checks whether it runs with high integrity and may try a UAC bypass. It hides its thread from debuggers, removes user-mode hooks in ntdll, disables Event Tracing for Windows (ETW) write functions and uses indirect system calls, all of which aim to blind endpoint security tools.

It then copies itself into folders under C:\ProgramData\Microsoft or %LOCALAPPDATA%, marks the files hidden and system, and timestomps them to match kernel32.dll. Timestomping means changing a file's timestamps so it blends in with old system files.

## How does COBA hide in a Microsoft-signed DLL?

This is the core trick. Authenticode, Microsoft's code-signing format, computes its hash over most of a PE file but deliberately leaves out the certificate table, the area where the signature itself is stored. That is by design: the signature cannot sign itself.

The attackers take a genuine, Microsoft-signed vcruntime140.dll (the Visual C++ runtime library found on most Windows machines) and add their encrypted blob after the real PKCS#7 signature in that table. The hash still matches, so signature checks still pass. ExaTrack's key takeaway puts it plainly: the payload is hidden in the certificate directory of a legitimate, Microsoft-signed file.

<figure>
  <img src="/assets/images/experimental/coba-backdoor-microsoft-signed-dll-ukraine-certificate-table.svg" alt="Diagram of a signed DLL showing COBA appended after the genuine signature in the certificate table" width="1200" height="675" loading="lazy">
  <figcaption>The signature covers the code but not its own storage area, which is where the encrypted COBA payload rides along. Concept based on ExaTrack's description.</figcaption>
</figure>

ExaTrack describes two loader versions. Version 1 of WWLIB.dll searches for a fixed marker after the signature. Version 2, from late October, drops the marker and uses a container of random padding, a key, an IV and the AES-CBC ciphertext, which carries both a DLL and an EXE; only the DLL is loaded.

### The catch for the attacker

The same trick leaves a measurable trace. The certificate directory size in the PE header must grow to hold the hidden blob, while the signature structure inside it keeps its original length. ExaTrack's detection advice is to flag signed files where the directory size "clearly exceeds" the length of the signature structure. A clean vcruntime140.dll has no reason to carry extra data there.

## What can COBA do once it is running?

COBA is a plain remote shell. It opens a WebSocket through WinHTTP to a configured domain on port 443 and sends a JSON beacon with the local IP address, time, computer name, campaign ID, user name, process ID, domain and privilege level.

Commands arrive as base64-encoded JSON with three fields: a cmd command run through cmd.exe, a psh script written to a temporary file and run with PowerShell, and a command identifier. Results go back with the output, working directory, a hardware ID taken from the MachineGuid registry value and the process ID.

ExaTrack also lists anti-sandbox checks in COBA itself (sleep timing, RAM, process counts, user names, BIOS vendor strings and mouse movement) and a separate PowerShell stealer on the same infrastructure that collects browser data.

### Persistence that keeps coming back

ExaTrack lists 20 scheduled task names, six Run registry values and an Explorer icon-overlay COM handler, all named after Edge, Office, OneDrive, Adobe, Teams, NVIDIA or Windows Update. A watchdog thread checks every 10 minutes and reinstalls anything that was removed. Later versions also plant fake version.dll files in the folders of Discord, OneDrive, Signal, Teams and Slack, and abuse the AlwaysInstallElevated policy with fake Microsoft installer packages to gain SYSTEM rights.

For responders this matters: deleting one task or one file is not enough while the watchdog is still running.

## Who is behind COBA?

ExaTrack says it has strong confidence that the actor is Russian, but that the observed techniques are "so generic" it cannot link the activity to any documented threat actor. A panel on the actor's infrastructure was labelled BSF RAT, which ExaTrack thinks is very probably the actor's own name for its tooling; no public malware family by that name is known.

Coverage differs on tone. Cyberpress headlined the story as Russian hackers, while its own text says the artefacts do not conclusively attribute the campaign to a named actor or state agency. ExaTrack's hedged wording is the reference.

### Was COBA written with AI?

ExaTrack says the code bears many marks of LLM generation and is consistent with code produced by an AI assistant and then lightly edited, citing verbose debug logs and Russian-language comments. That is an assessment of style, not proof of a specific tool. It fits a wider pattern covered on this site, such as [VAPOR PANDA's AI-driven ARTEX campaign against 290 organisations](/experimental/vapor-panda-artex-campaign-290-targets/).

## How to detect the COBA backdoor

ExaTrack does not publish MITRE ATT&CK technique IDs. The behaviours it describes map to these techniques (our mapping, not ExaTrack's): phishing link (T1566.002), DLL side-loading under hijack execution flow (T1574), PowerShell (T1059.001), scheduled tasks (T1053.005), Run keys (T1547.001), timestomping (T1070.006), UAC bypass (T1548.002) and web protocol C2 (T1071.001).

### File and signature checks

- Signed vcruntime140.dll files outside normal system and application folders, and any whose certificate directory size is clearly larger than the signature inside it.
- Hidden, system pairs of WWLIB.dll and vcruntime140.dll in user profile folders such as %LOCALAPPDATA%\Microsoft\Office\16.0\DeviceMetadata, %LOCALAPPDATA%\Microsoft\PackageCache or C:\ProgramData\Microsoft\EdgeUpdate.
- A version.dll inside Discord, Signal, Slack, Teams or OneDrive folders that is not the vendor's file.
- The file OfficeSessionTrace.log in %TEMP%, which the December kit writes.

### Process and registry telemetry

- WinWord.exe, or a signed Office binary under another name, running outside Program Files and loading WWLIB.dll from its own folder. Sysmon Event ID 7 (image loaded) and EDR module-load events capture this.
- Run values that call rundll32 with WWLIB.dll and DllRegisterServer.
- Scheduled tasks named like Edge or Windows Update (for example MicrosoftEdgeUpdateCore or WinUpdateKB5034441) that launch a .ps1 file. Check Windows Event ID 4698 and the Task Scheduler operational log.
- AlwaysInstallElevated set to 1, together with unsigned MSI files that imitate KB5034441 or Edge WebView2.
- The mutexes Global\WdiHubSession and Global\DropboxAutoUpdate.

### Network

- WebSocket upgrades from Office or Edge-named binaries to newly registered domains.
- Connections to the published C2 domains, which include vcred-lb[.]club, vcre-labs[.]club and serviceupd[.]club, and to workers.dev or netlify.app subdomains fetching ZIP files after a VBS runs.

The full list of hashes, domains, IP addresses, tasks and paths is in [ExaTrack's report](https://exatrack.com/publications/coba-autumn-campaign.html); use it rather than partial copies.

## How to protect against COBA: priority actions

1. **Block script attachments and archives from external mail.** Stop VBS and JS from running out of downloaded archives, for example by changing the default handler for .vbs and .js to Notepad.
2. **Load the IOCs.** Import ExaTrack's hashes, domains and IP addresses into your EDR, proxy and DNS blocklists, and search back to late April 2026.
3. **Restrict execution from user-writable folders.** Application control (WDAC or AppLocker) rules that block signed Office binaries from running outside their install path would break this chain at stage 4.
4. **Hunt for oversized certificate tables.** A scheduled check of signed DLLs in profile and ProgramData folders catches the hiding place directly.
5. **Set AlwaysInstallElevated to 0** through Group Policy for both machine and user keys.
6. **Clean up completely.** If you find COBA, remove every task, Run value, COM entry and fake version.dll at once, or the 10-minute watchdog will reinstall them. Rebuilding the host is safer.
7. **Treat a valid signature as one signal, not proof.** A signed file can still carry data its signature does not cover.

## How does COBA compare with other recent malware?

| Malware | Hiding trick | Target | Signed component abused |
|---|---|---|---|
| COBA | Payload in the certificate table of a signed DLL | Ukrainian government and defence | Office 2016 WinWord.exe, vcruntime140.dll |
| [Azalea Agent RAT](/experimental/azalea-agent-rat-ukraine-phishing/) | For-sale .NET RAT in a fake military letter | Ukrainian government | Not the main trick |
| [BubbleLoader](/experimental/bubbleloader-malware-png-loader-detection/) | Code hidden in two PNG files, patched copies of WinRAR and Media Player | Broad | Legitimate application binaries |
| [Emperador SystemKiller](/experimental/emperador-ransomware-systemkiller-edr-killer/) | EDR killer using a Microsoft-signed driver | Ransomware victims | Signed kernel driver |

The common thread is trust borrowed from a legitimate vendor. COBA goes further than most by keeping the signed file's signature intact while still carrying a payload inside it.

## What is still unknown about COBA?

- **Impact.** ExaTrack does not say how many hosts were infected or whether any data was taken from the named recipients.
- **Delivery route.** The report describes both a Cloudflare or Netlify download and a GitHub download for the second stage without saying which wave used which.
- **The actor.** Strong confidence in a Russian actor, but no link to a known group. No government agency has commented publicly.
- **EDR killing.** File names such as edrkill.dat and a driver name that ExaTrack says has reportedly been abused to disable EDRs appear in the report, but how far that capability was used is not detailed.
- **AI use.** The LLM assessment is based on code style; the tools and the degree of automation are not known.

## The bottom line

COBA is an ordinary remote shell wrapped in an unusually careful delivery chain: genuine Microsoft-signed Word and runtime files, with the payload riding inside a signature area the signature does not cover. A valid signature is not a clean bill of health. Check certificate-table sizes, block Office binaries from running out of user folders, and hunt the published IOCs back to April.

## Sources

- [ExaTrack: COBA autumn campaign against Ukraine](https://exatrack.com/publications/coba-autumn-campaign.html)
- [Cyberpress: Russian Hackers Deploy COBA Backdoor in Multi-Stage Cyber Espionage Campaign Targeting Ukraine](https://cyberpress.org/coba-backdoor-cyber-espionage-campaign/)
- [Cryptika: Hackers Hide Remote Access Malware Inside Microsoft-Signed Windows File to Target Ukrainian Agencies](https://www.cryptika.com/hackers-hide-remote-access-malware-inside-microsoft-signed-windows-file-to-target-ukrainian-agencies/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
