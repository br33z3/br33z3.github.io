---
title: "Azalea Agent RAT: For-Sale Spyware Aimed at Ukraine"
short_title: "Azalea Agent RAT"
description: "Azalea Agent, a .NET RAT sold as a service with 87 commands, reached Ukrainian government inboxes in a fake military letter. How it works and how to detect it."
date: 2026-11-30
order: 164
image: /assets/images/experimental/azalea-agent-rat-ukraine-phishing.png
image_alt: "Azalea Agent RAT phishing chain aimed at Ukrainian government bodies"
tags: [Azalea Agent, remote access trojan, malware-as-a-service, Ukraine, phishing, Seqrite, threat intelligence]
tldr:
  - "On 13 October 2026 a phishing email sent from a Sumy region gov.ua account to Donetsk regional government addresses carried a shortcut file that started a five-stage chain ending in Azalea Agent 1.21.3, Seqrite Labs reported on 23 November."
  - "Azalea is a commercial .NET remote access trojan advertised on underground forums. Rubrik Zero Labs counted 87 command handlers in a July build, including keylogging, a hidden desktop, Active Directory changes and a crypto clipper."
  - "Seqrite has not linked the campaign to any known group. Because Azalea is sold to anyone, the tool alone says little about who is using it."
  - "Defenders should block .lnk files in archives from email, alert on cmd.exe launching curl to a raw IP, and hunt for the UpdateTask scheduled task, Run key entries pointing at update.exe and traffic to /api/health."
faq:
  - q: "What is Azalea Agent?"
    a: "Azalea Agent, also called Azalea RAT, is a .NET remote access trojan sold as malware-as-a-service on underground forums. It gives an operator remote control of a Windows PC, including keylogging, screen streaming, file theft, registry and Active Directory changes, and add-on plugins."
  - q: "Who was targeted by Azalea Agent?"
    a: "Seqrite Labs documented an October 2026 phishing email aimed at Ukrainian government bodies. It was sent from an account on the Sumy regional domain sm.gov.ua to recipients on dn.gov.ua, the Donetsk regional government domain."
  - q: "Who is behind the Azalea Agent campaign against Ukraine?"
    a: "Nobody has been named. Seqrite says it has not linked the campaign to a known threat actor and found no confirmed infrastructure overlap with earlier clusters. Because Azalea is sold commercially, many different operators could use it."
  - q: "How does Azalea Agent infect a computer?"
    a: "In the Ukraine campaign a RAR archive held a shortcut disguised as a PDF. Opening it made cmd.exe use curl to download a dropper, which unpacked two loaders in memory that finally fetched and ran the .NET Azalea payload without writing it to disk."
  - q: "How do I detect Azalea RAT?"
    a: "Look for cmd.exe spawning curl.exe to a raw IP, executables launched from the Temp folder right after a .lnk is opened, a scheduled task named UpdateTask, Run keys pointing at update.exe and beacons to an /api/health path. Rubrik also published a YARA rule."
  - q: "Can Azalea Agent hide from Sysmon?"
    a: "The seller claims an Event Log hook can stop events containing chosen keywords, including Sysmon events, from being logged. Rubrik found the code that controls this hook but not the hook DLL itself, so the claim is unverified."
  - q: "What is HVNC in Azalea RAT?"
    a: "HVNC stands for hidden virtual network computing. Azalea can create a second, hidden Windows desktop where the operator runs applications such as a browser without the logged-in user seeing anything on screen."
  - q: "Was anyone infected in the Azalea Agent campaign?"
    a: "Seqrite's report does not say. It documents the email and the full chain, but gives no count of victims and makes no claim that a specific machine was compromised."
---

A letter about redistributing a military subvention, sent from one Ukrainian regional government domain to another, was really a delivery vehicle for spyware anyone can rent. The payload, Azalea Agent, ships with 87 remote commands, according to researchers who took an earlier build apart.

Azalea Agent is a commercial .NET remote access trojan (RAT), a program that gives an attacker hidden remote control of a Windows PC, and Seqrite Labs found it at the end of a five-stage phishing chain aimed at Ukrainian government bodies in October 2026. Seqrite published the report on 23 November and has not attributed the campaign to any known group.

This article combines Seqrite's campaign analysis with Rubrik Zero Labs' July teardown of the malware itself, then covers detection, mitigation and what is still unknown.

* TOC
{:toc}

## What is Azalea Agent?

Azalea Agent, which Rubrik calls Azalea RAT, is malware-as-a-service (MaaS): a criminal product sold or rented to other people, who then run their own campaigns with it. Rubrik Zero Labs says it was advertised on underground cybercrime forums as a modular platform, and it cites a forum advert shared by the account DarkWebInformer.

The advert pitched two selling points: interaction with Active Directory and the ability to keep chosen events out of the Windows Event Log. Rubrik says its reverse engineering only partly backs those claims up.

<figure>
  <img src="/assets/images/experimental/azalea-agent-rat-ukraine-phishing-key-numbers.svg" alt="Four headline figures: 87 command handlers, 5 infection stages, 4 plugin IDs, 20 ATT&amp;CK techniques" width="1200" height="675" loading="lazy">
  <figcaption>Azalea is a full post-compromise toolkit, not a simple stealer. Data: Rubrik Zero Labs and Seqrite Labs.</figcaption>
</figure>

### Two versions, two reports

The two public analyses looked at different builds:

| | Rubrik Zero Labs | Seqrite Labs |
|---|---|---|
| Published | 31 July 2026 | 23 November 2026 |
| Azalea version | 1.19.1 | 1.21.3 |
| Lure file | Ukrainian-named shortcut ('proposal') posing as a PDF | Shortcut posing as a military funding letter |
| Download method | cmd.exe and curl to a raw IP | cmd.exe and curl to a raw IP |
| Final load | .NET assembly loaded in memory via the CLR | .NET assembly loaded in memory via the CLR |
| Named targets | None given | Ukrainian government bodies |
| Attribution | None given | Unattributed |

Seqrite says its sample matches the variant Rubrik described and that the main difference is the infrastructure.

## What happened in the Ukraine campaign?

On 13 October 2026, Seqrite's APT team saw a spear-phishing email, a targeted phishing message written for a specific recipient. It came from an account on sm.gov.ua, the Sumy region's government domain, and went to recipients on dn.gov.ua, which Seqrite identifies as the Donetsk regional government domain.

The email was framed as a forwarded message about the Ukrainian armed forces. Its RAR attachment was named after a letter from the Sumy Regional Military Administration to military unit A1836 about redistributing a three-million subvention.

### Was the sender account hacked?

Seqrite's report does not say how the attacker came to send mail from a sm.gov.ua account. A compromised real mailbox and a spoofed sender are both possible, and the sources do not settle it. Either way, an email that appears to come from a neighbouring government body is far more likely to be opened than one from a stranger.

The archive held a single file: a Windows shortcut (.lnk) with a double extension, so it looked like a PDF to anyone with file extensions hidden.

## How does the Azalea infection chain work?

The chain has five stages. According to Seqrite, the only executable written to disk is the stage 2 dropper; the later stages run from memory.

<figure>
  <img src="/assets/images/experimental/azalea-agent-rat-ukraine-phishing-infection-chain.svg" alt="Six-step flow of the Azalea Agent infection chain from fake letter to in-memory .NET RAT" width="1200" height="675" loading="lazy">
  <figcaption>After the dropper, every stage of the chain runs from memory, which leaves little for file scanners to find. Data: Seqrite Labs.</figcaption>
</figure>

### Stage 1: the shortcut

Opening the fake PDF runs cmd.exe with a one-line command. That command uses curl, the download tool built into modern Windows, to fetch a file from a bare IP address, save it in the user's Temp folder as rrfv01nekfc.exe and start it in the background.

### Stage 2: HIODropper

The downloaded executable dresses itself up as a harmless utility, with an 'Event Inspector Controller' description, a made-up company name and an NVIDIA-style icon. Hidden in data appended to the end of the file (the overlay) are two encrypted blocks. It decrypts the first into a DLL and hands the second to it.

### Stage 3: StageLoader

The DLL decrypts its 89,600-byte share of the data and maps the result as a program in memory using low-level Windows functions. Seqrite stresses that this program is never written to disk.

### Stage 4: NativeLoader

This loader reads an obfuscated configuration from an added section of its own file, downloads an encrypted blob over plain HTTP on port 80 from the same IP address, and decodes it. It then starts the .NET runtime (the CLR) inside its own process and loads the decoded assembly straight from memory. Rubrik calls this technique reflective code loading.

### Stage 5: Azalea Agent 1.21.3

The final payload beacons to an /api/health path on port 443 over TLS. Seqrite adds that the agent uses RuntimeBroker.exe, a normal Windows process, to host its plugins.

### What the July chain added

Rubrik's July sample used the same opening move but showed more of the loader's tricks. It created and opened an empty decoy PDF so the victim saw something happen. It added its working folder to Microsoft Defender's exclusion list through WMI. It also cached the encrypted payload in a GUID-named value under HKCU\Software\Microsoft\Windows\CurrentVersion\DefaultAppPool, so later runs did not need to contact the server.

## What can Azalea Agent do once it is running?

Rubrik counted 87 built-in command handlers in version 1.19.1 and published a table of them. Most are standard RAT features, but several are unusual for a commodity tool.

<figure>
  <img src="/assets/images/experimental/azalea-agent-rat-ukraine-phishing-command-groups.svg" alt="Bar chart of the largest Azalea RAT command groups, led by file and registry operations" width="1200" height="675" loading="lazy">
  <figcaption>File and registry control dominate, but six commands can create and delete Active Directory objects. Data: Rubrik Zero Labs command table, grouped by this site.</figcaption>
</figure>

### Standard remote access features

- Keylogging, clipboard monitoring and live screen streaming.
- File browsing, copying, deletion and upload to the attacker.
- Process listing, suspension and termination, plus registry editing.
- Download-and-run of further payloads, including through transacted process hollowing, a technique that runs malicious code inside a process that looks legitimate.

### The less common features

- **HVNC.** A hidden virtual desktop, invisible to the logged-in user, where the operator can open applications such as a browser.
- **Active Directory.** Commands to search directory objects, create and delete them, and add objects to groups. With a privileged account, that supports domain persistence and privilege escalation.
- **Token impersonation.** Copying another process's access token to act with its rights.
- **Crypto clipper.** Swapping cryptocurrency addresses on the clipboard for the attacker's own.
- **A HID mouse driver install command.** Rubrik lists it without further detail.

### Plugins

Rubrik found four plugin IDs: a stealer, a remote injector, an antivirus killer and a cryptocurrency miner. Only the stealer was present in its sample. It targets saved passwords, cookies, card data and history in Chromium-based browsers, plus Discord, Telegram, Steam, FileZilla, MobaXterm, RDCMan, Thunderbird and Foxmail.

In that sample's configuration, the keylogger, stealer and crypto clipper started automatically, while the miner, Event Log hook, AMSI patch and UAC bypass were switched off.

### Evasion and privilege escalation

Azalea checks for debuggers, sandboxes and virtual machines and exits if it finds them. One check starts a thread that sleeps for an hour while the main thread hashes a string 100,000 times: if the sleep ends first, a sandbox has probably fast-forwarded time. It can also patch AMSI, the Windows interface that lets security tools scan scripts and in-memory content, and it carries two User Account Control (UAC) bypasses, one through COM and one through RPC.

## Can Azalea really hide events from Sysmon?

This is the claim most likely to worry defenders, and it is not proven. According to the seller, an Event Log hook drops any event containing an operator-chosen keyword, Sysmon events included, before it reaches the log.

Rubrik found five commands that deploy and manage this hook, but the hook DLL itself was not in its sample. It says it could not confirm which functions are hooked or how suppression works. Treat it as a stated capability, not a demonstrated one, and plan as if it might work: forward logs off the host quickly so that a local hook cannot rewrite history.

## Who is behind the Azalea Agent campaign?

Seqrite tracks the campaign as unattributed. It says it has not linked the activity to any known threat actor and found no confirmed overlap with infrastructure from earlier reports. It also notes that because Azalea is sold to multiple operators, the malware itself is a weak clue to identity.

Seqrite does say that nation-state actors have begun adopting Azalea against other countries, but it does not name them.

### What the infrastructure shows

The single IP address in the chain sits in AS399486, registered to a numbered Canadian company with no public brand. Passive DNS showed a reverse DNS name under an Iranian ISP's domain from mid-2022 to early 2025, which Seqrite says reflects the address range's earlier history. The report does not use that history to attribute the attack, and neither should readers.

The same host exposed RDP with a self-signed certificate issued on 23 October 2026, a Go web service on port 8010 that Seqrite suspects is the Azalea panel, about 30 HTTP listeners on high ports and an authenticated SOCKS5 proxy. Seqrite suggests a tunnelling setup in the style of FRP, an open-source reverse proxy.

<figure>
  <img src="/assets/images/experimental/azalea-agent-rat-ukraine-phishing-timeline.svg" alt="Timeline of Azalea Agent RAT reporting and the October 2026 phishing campaign against Ukraine" width="1200" height="675" loading="lazy">
  <figcaption>Azalea was publicly documented more than two months before the Ukraine email went out. Data: Rubrik Zero Labs, Seqrite Labs.</figcaption>
</figure>

## Who is affected and how do you check exposure?

The documented targets are Ukrainian government bodies, but the tool is for sale, so any Windows network is a potential target. Organisations that work with Ukrainian public bodies, defence suppliers and humanitarian groups should pay the most attention.

To check exposure, search mail gateway logs for RAR or ZIP attachments containing .lnk files since July 2026, and search endpoint telemetry for the published hashes and the C2 IP address. Seqrite lists the Azalea 1.21.3 SHA-256 as 564754458cf28616e072c9b5fcb01ebe1de452a652c9b74fd1548c95ae257f5b and the server as 151[.]244[.]30[.]176. Use the original reports for the full indicator lists rather than copies.

## How do you detect Azalea Agent?

Detection works best on behaviour, because the later stages never touch disk and the infrastructure changes between campaigns.

### Endpoint behaviours to alert on

- explorer.exe launching cmd.exe from a .lnk, followed by curl.exe downloading from a bare IP address.
- An executable in %TEMP% with a random name starting right after that download.
- A non-.NET process loading clr.dll and the .NET runtime unexpectedly (Sysmon Event ID 7 image loads).
- RuntimeBroker.exe being created and written to by an unusual parent, a sign of remote process injection.
- WMI calls to MSFT_MpPreference adding a Defender exclusion, and Defender's own exclusion-change events (Event ID 5007).

### Persistence to hunt for

Rubrik documents four persistence options: the HKLM or HKCU Run key, the Explorer Policies Run key, and a scheduled task named UpdateTask, all pointing at a dropped update.exe in a Temp subfolder. Also check for GUID-named REG_BINARY values under the DefaultAppPool key.

### Network signals

Look for HTTP GET requests to a UUID-style path on a raw IP with the bare user agent 'Mozilla/5.0', and for TLS beacons to /api/health on IP addresses rather than domain names.

### Rules and ATT&CK mapping

Rubrik published a YARA rule, rbrk_Azalea_RAT, that matches internal plugin resource names. Key techniques from the two reports:

| Technique | ID | Where it appears |
|---|---|---|
| Spearphishing Attachment | T1566.001 | Fake military letter |
| User Execution: Malicious File | T1204.002 | Shortcut posing as a PDF |
| Ingress Tool Transfer | T1105 | curl download of the dropper |
| Reflective Code Loading | T1620 | .NET payload loaded in memory |
| Process Hollowing | T1055.012 | Transacted hollowing commands |
| Bypass User Account Control | T1548.002 | COM and RPC bypasses |
| Registry Run Keys | T1547.001 | Run and Policies Run keys |
| Scheduled Task | T1053.005 | UpdateTask |
| Sandbox Evasion: System Checks | T1497.001 | Timing, VM and sandbox checks |
| Credentials from Web Browsers | T1555.003 | Stealer plugin |
| Encrypted Channel | T1573 | TLS beacon on 443 |

If you are building wider C2 hunting, our guide to [detecting the GSocket backdoor's relay traffic](/experimental/gsocket-backdoor-gs-netcat-c2-detection/) covers complementary network checks.

## How do you protect against Azalea Agent?

1. **Block shortcut files in email archives.** Strip or quarantine .lnk files inside RAR, ZIP and ISO attachments at the gateway.
2. **Show file extensions.** Turn off 'hide extensions for known file types' by policy so a .pdf.lnk looks like what it is.
3. **Restrict curl.exe and cmd.exe for ordinary users.** Use application control rules (WDAC or AppLocker) or at least alert on curl reaching raw IP addresses.
4. **Lock down Defender exclusions.** Enable tamper protection and alert on any new exclusion path.
5. **Ship logs off the host.** Central collection limits the damage an Event Log hook could do.
6. **Tighten Active Directory rights.** Azalea's directory commands only work with the rights of the account it runs as, so remove standing admin rights from everyday accounts.
7. **Set UAC to always prompt for admins.** Rubrik notes the COM bypass checks the ConsentPromptBehaviorAdmin setting and only proceeds when it is not 2, the 'always prompt on the secure desktop' level.

## How does this compare with similar campaigns?

Shortcut files inside archives, sent to government staff, are one of the most common opening moves in regional espionage. Our report on [Silent Lynx's Hermes agent in Tajikistan](/experimental/silent-lynx-hermes-ai-agent-tajikistan-espionage/) describes a group with a similarly basic RAR and shortcut toolkit. What sets Azalea apart is the back end: a bought, feature-rich RAT instead of a home-grown script.

| | Azalea campaign (Ukraine) | Falcon C2 (Unit 42) | Silent Lynx (Seqrite, CloudSEK) |
|---|---|---|---|
| Entry point | Shortcut in a RAR attachment | Compromised webmail portals | RAR and shortcut phishing |
| Payload source | Commercial MaaS RAT | Custom browser framework | Custom scripts and shells |
| Targets | Ukrainian government bodies | Government Roundcube users | Central Asian governments |
| Attribution | Unattributed (Seqrite) | See our Falcon C2 article | Named group (see linked article) |

For the webmail-based approach, see our breakdown of [Falcon C2 and the 39 hijacked government portals](/experimental/falcon-c2-browser-framework-antino-implant/).

## What is still unknown?

- **Whether anyone was infected.** Seqrite documents the email and the chain but gives no victim count and does not claim a confirmed compromise.
- **How the sender account was used.** The report does not say whether the sm.gov.ua mailbox was compromised or spoofed.
- **Who bought this copy of Azalea.** No actor is named, and the MaaS model makes the malware a weak attribution clue.
- **Whether the Event Log hook works.** The seller's Sysmon claim has not been validated by either research team.
- **Gaps between the two reports.** Seqrite's ATT&CK table lists scheduled task and Run key persistence, which its own text does not describe; Rubrik's analysis of the older build does. Seqrite's table also places keylogging, clipboard and screen capture under Discovery, where ATT&CK files them under Collection.

## The bottom line

Azalea Agent shows how little effort a government-targeted phishing campaign now needs: a convincing letter, a shortcut file and a rented RAT with 87 commands. The opening steps are old and detectable, so blocking shortcuts in archives and alerting on cmd.exe running curl to a raw IP stops this chain before the clever parts begin.

## Sources

- [Seqrite Labs: From Phishing Email to Azalea Agent, Uncovering a Multi-Stage Attack on Ukrainian Government Bodies (23 November 2026)](https://www.seqrite.com/blog/from-phishing-email-to-azalea-agent-uncovering-a-multi-stage-attack-on-ukrainian-government-bodies/)
- [Rubrik Zero Labs: Azalea RAT, From Stealthy Loader to Full-System Control (31 July 2026)](https://zerolabs.rubrik.com/blog/azalea-rat-stealthy-loader-full-system-control)
- [Wisevoter: Ukrainian Agencies Targeted by Azalea Malware Phish (30 November 2026)](https://wisevoter.com/world/2026/11/30/azalea-malware-phishes-ukrainian-government-bodies)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
