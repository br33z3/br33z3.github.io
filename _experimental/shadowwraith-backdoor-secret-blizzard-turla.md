---
title: "ShadowWraith Backdoor: Turla's New 4-Layer C2 Explained"
short_title: "ShadowWraith Backdoor"
description: "The ShadowWraith backdoor compiles operator C# in memory and hides C2 under 4 layers. What Microsoft found on Secret Blizzard's Storm-2453 and how to hunt it."
date: 2026-12-14
order: 394
image: /assets/images/experimental/shadowwraith-backdoor-secret-blizzard-turla.png
image_alt: "ShadowWraith backdoor used by Storm-2453, a suspected Secret Blizzard sub-cluster"
tags: [ShadowWraith, Secret Blizzard, Turla, Storm-2453, FrostyStash, Microsoft Threat Intelligence, cyber espionage]
tldr:
  - "On 11 December 2026 Microsoft Threat Intelligence published an analysis of ShadowWraith, a 64-bit .NET backdoor used by Storm-2453, which Microsoft assesses with moderate confidence is a sub-cluster of Secret Blizzard (Turla)."
  - "ShadowWraith has almost no built-in features: operators send C# source code, and the implant compiles and runs it in memory, either once or as a named module that stays loaded."
  - "Every C2 message passes through four layers: a registration format, RSA plus AES encryption, an XOR transport mask and an HTTPS POST body."
  - "Microsoft also documented FrostyStash, used by the Kazuar sub-cluster, released a FrostyMorph deobfuscator on GitHub, and published 5 file hashes and 8 Defender detection names. It did not say how the malware is delivered."
faq:
  - q: "What is the ShadowWraith backdoor?"
    a: "ShadowWraith is a 64-bit .NET Windows backdoor described by Microsoft Threat Intelligence on 11 December 2026. It receives C# source code from its operators and compiles and runs it in memory, so most of its capabilities arrive only when an operator sends them."
  - q: "Who uses ShadowWraith?"
    a: "Microsoft attributes it to a cluster it tracks as Storm-2453 and assesses with moderate confidence that Storm-2453 is a sub-cluster of Secret Blizzard, the Russian group also known as Turla, Venomous Bear, Snake and Uroburos. CISA has attributed Secret Blizzard to Center 16 of Russia's FSB."
  - q: "Who does Storm-2453 target?"
    a: "Microsoft says Storm-2453 focuses mainly on Asia and the Middle East and, like the Kazuar sub-cluster, also targets Ukraine. Secret Blizzard's usual targets include foreign ministries, embassies, government offices, defence departments and defence companies."
  - q: "How does ShadowWraith get onto a computer?"
    a: "Microsoft does not say. Its report covers one sample and describes no loader, initial access method, first-seen date or victim count, so defenders should not assume a specific delivery route."
  - q: "What is FrostyStash malware?"
    a: "FrostyStash, also called STOCKSTAY, is a .NET framework used by Secret Blizzard's Kazuar sub-cluster. It runs as three hidden processes for coordination, networking and system tasks, keeps queues in a local SQLite database and talks to its C2 over WebSocket."
  - q: "What is FrostyMorph or K1MORPHER?"
    a: "FrostyMorph, also known as K1MORPHER, is an obfuscation library that protects FrostyStash and Kazuar by hiding data types and resolving them at runtime. Microsoft released a FrostyMorph deobfuscator in its microsoft/MIRAGE GitHub repository."
  - q: "Which Microsoft Defender detections cover ShadowWraith?"
    a: "Microsoft Defender Antivirus detects the samples as Backdoor:Win64/ShadowWraith.A!dha and Backdoor:MSIL/ShadowWraith.B!dha. Defender for Endpoint can raise the alert 'Secret Blizzard actor activity detected'."
  - q: "Is there a patch for ShadowWraith?"
    a: "No patch applies. Microsoft's report does not tie ShadowWraith to any vulnerability; it is post-compromise malware, so the defences are detection, hardening and incident response."
---

Most backdoors ship with a menu of commands. ShadowWraith ships nearly empty: its operators write C# code, send it over an encrypted channel, and the implant compiles and runs it in memory on the victim's machine.

The ShadowWraith backdoor is a 64-bit .NET Windows implant that Microsoft Threat Intelligence first described on 11 December 2026, in a report titled "ShadowWraith & FrostyMorph: Reverse engineering Secret Blizzard's .NET arsenal". Microsoft ties it to Storm-2453, which it assesses with moderate confidence is a sub-cluster of Secret Blizzard, the Russian espionage group better known as Turla. Its job is long-term access: run whatever code the operators send and keep the conversation hidden under four layers of wrapping.

The same report covers two related tools, FrostyStash and FrostyMorph, and comes with a free deobfuscator on GitHub. This article explains what each tool does, what Microsoft did and did not disclose, and how defenders can hunt for it.

* TOC
{:toc}

## What is the ShadowWraith backdoor?

ShadowWraith is a modular remote access tool written in .NET for 64-bit Windows. Microsoft analysed one sample in depth, and the striking design choice is how little fixed functionality it contains.

Instead of hard-coded commands for file theft or screenshots, ShadowWraith accepts C# source code. Microsoft says it can either compile and run that code once, or compile it into a named module that stays loaded in memory for later use. Module requests begin with a "// Refs" comment that lists the .NET libraries the code needs.

This matters for defenders. An implant whose capabilities arrive as source code at runtime leaves very little on disk for a scanner to inspect, and its behaviour can change from one victim to the next.

### Which commands does it support?

Microsoft lists ten command groups for managing persistent modules and the implant itself:

| Command | Purpose, per Microsoft |
|---|---|
| Execute | Run a loaded module |
| ModifyInterval | Change the beacon interval |
| GetId | Return the implant ID |
| GetSettings / SetSettings | Read or change the configuration |
| CleanUp | Clean up implant state |
| RegisterModule | Compile and store a named module |
| Stop | Stop the implant |
| RemovePersistence | Remove persistence |
| ListC2Mods / AddC2Mod / RemoveC2Mod | Manage C2 channels |
| AddC2Layer / RemoveC2Layer | Manage encryption layers |

Note the RemovePersistence command. Microsoft does not describe how ShadowWraith becomes persistent in the first place, only that a command exists to remove it.

### How is it configured?

The configuration is read from a predefined XML file path or, as in the observed sample, from an embedded copy. It is encrypted with AES using a key and salt hard-coded in the binary, and its field tags are deliberately mangled.

The decrypted configuration holds a runtime GUID, a default beacon interval (60 in the sample), the general encryption setting and a list of C2 servers. Each C2 entry carries a URL, its own interval, a transport type and an AES key. Microsoft says the sample's single C2 URL sat on a Japanese (.jp) host under a "smartrelease" subdomain.

<figure>
  <img src="/assets/images/experimental/shadowwraith-backdoor-secret-blizzard-turla-by-the-numbers.svg" alt="Four headline figures from Microsoft's ShadowWraith report: layers, commands, hashes and detections" width="1200" height="675" loading="lazy">
  <figcaption>Microsoft's report is detailed on internals but light on indicators: five hashes and no network IOCs in its table. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

## How does ShadowWraith hide its C2 traffic?

ShadowWraith wraps each message to its command-and-control (C2) server, the attacker system that sends instructions and receives stolen data, in four layers. Microsoft walks through each one.

### Layer 1: registration

The first message uses ID 0 and a plain structure of an internal code, a flag and configuration data. In it the implant sends its XML configuration and a newly generated public key, which the server uses for later replies.

### Layer 2: RSA and AES

For every message, ShadowWraith generates a fresh 32-byte AES key, encrypts the payload with it, then encrypts that AES key with the RSA public key from its configuration. It also signs a SHA-1 hash of the data with its own private key. The output is the wrapped key, the signature and the ciphertext, with the key and signature byte-reversed.

### Layer 3: XOR transport

The transport layer creates a random 51-byte array, masks it with the configured transport key, and then masks the payload with that random array. XOR masking is a simple reversible scrambling step; here it mainly ensures no two messages look alike on the wire.

### Layer 4: HTTPS

Finally the blob is sent in an HTTPS POST. Microsoft names three body formats the implant uses, each placing the encoded data inside what looks like an ordinary form field.

<figure>
  <img src="/assets/images/experimental/shadowwraith-backdoor-secret-blizzard-turla-c2-layers.svg" alt="Flow of the four layers ShadowWraith applies to each command-and-control message" width="1200" height="675" loading="lazy">
  <figcaption>Each ShadowWraith message gets a new AES key, a signature and a random XOR mask before it leaves as an HTTPS POST. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

The design is modular too: the AddC2Layer and RemoveC2Layer commands suggest operators can change the wrapping without redeploying the implant. Network signatures built on a single body format are therefore fragile.

## Who is behind ShadowWraith?

Microsoft attributes ShadowWraith to Storm-2453. "Storm" is Microsoft's prefix for a developing cluster whose identity is not settled. Microsoft "assesses with moderate confidence" that Storm-2453 is part of Secret Blizzard.

Secret Blizzard is Microsoft's name for the group also called Turla, VENOMOUS BEAR, Uroburos, Snake, Blue Python, WRAITH and ATG26 in other vendors' reporting; these names refer to the same actor. In May 2023 CISA, in advisory AA23-129A, attributed the group's Snake malware to Center 16 of Russia's Federal Security Service (FSB).

Microsoft describes at least two Secret Blizzard sub-clusters:

| Sub-cluster | Main tooling | Main regions, per Microsoft |
|---|---|---|
| Storm-2453 | ShadowWraith | Asia and the Middle East, plus Ukraine |
| Kazuar sub-cluster | Kazuar, FrostyStash, FrostyMorph | Europe, Asia and South America, plus Ukraine |

Secret Blizzard's traditional targets, as Microsoft lists them, are ministries of foreign affairs, embassies, government offices, defence departments and defence-related companies. It collects documents, PDFs and email.

Some secondary coverage drops the "moderate confidence" qualifier from its headline. The wording matters: Microsoft is not claiming certainty that Storm-2453 belongs to Secret Blizzard.

## What are FrostyStash and FrostyMorph?

The second half of Microsoft's report covers tooling from the Kazuar sub-cluster. Kazuar itself is a long-running Turla backdoor that Microsoft profiled in a separate May 2026 post.

### FrostyStash

FrostyStash, also tracked as STOCKSTAY, is a .NET framework that Google first exposed in June 2026, according to Microsoft. It runs as three hidden Windows Forms processes:

- **Bridge**: loads an encrypted configuration (decrypted with PBKDF2 using a hard-coded string or the machine name, depending on version) and manages a SQLite database with three tables, Market for status and keys, News for outbound messages and Trade for incoming tasks.
- **Network**: talks to the C2 over WebSocket, with proxy support.
- **System**: runs host reconnaissance, recursive file discovery, in-memory ZIP staging, file writes and deletes, PNG screenshots and process execution with captured output.

The three processes find each other with EnumWindows and pass JSON messages using the Windows SendMessage API. That is unusual: inter-process traffic travels as window messages rather than pipes or sockets.

<figure>
  <img src="/assets/images/experimental/shadowwraith-backdoor-secret-blizzard-turla-frostystash.svg" alt="FrostyStash architecture with bridge, network and system processes linked by window messages" width="1200" height="675" loading="lazy">
  <figcaption>FrostyStash splits coordination, networking and host tasks into three hidden processes that talk through window messages. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

### FrostyMorph (K1MORPHER)

FrostyMorph, also known as K1MORPHER, is an obfuscator that protects FrostyStash and Kazuar. It hides which data types the code uses and resolves them at runtime. Its key is derived from the calling module's ModuleVersionId, a GUID stored in .NET metadata, fed into a fast pseudo-random function called Squirrel3.

Microsoft released a FrostyMorph deobfuscator in its microsoft/MIRAGE repository on GitHub. The GitHub API shows the repository is MIT-licensed and was last updated on 11 December 2026, the day of the report, with the tool under projects/FrostyMorph.

## How does this compare with earlier Turla tools?

Turla has a long habit of building bespoke, careful tooling. The table below compares the three families in Microsoft's report.

| | ShadowWraith | FrostyStash | Kazuar |
|---|---|---|---|
| Used by | Storm-2453 | Kazuar sub-cluster | Kazuar sub-cluster |
| Language | .NET, 64-bit | .NET | .NET |
| Key trait | Compiles operator C# in memory | Three cooperating hidden processes | Long-running botnet-style backdoor |
| C2 | HTTPS POST, 4 layers | WebSocket | Covered in Microsoft's May 2026 post |
| Obfuscation | AES config, mangled tags | FrostyMorph | FrostyMorph |

We previously covered [Turla's Cereal toolset hiding inside Microsoft Exchange](/experimental/turla-cereal-malware-exchange-server-detection/), which also relied on in-memory .NET components. The common thread is a preference for code that lives in memory and borrows legitimate Windows mechanisms.

<figure>
  <img src="/assets/images/experimental/shadowwraith-backdoor-secret-blizzard-turla-timeline.svg" alt="Timeline of public reporting on Secret Blizzard tools from 2023 to December 2026" width="1200" height="675" loading="lazy">
  <figcaption>ShadowWraith is the latest in a run of public exposures of Secret Blizzard tooling in 2026. Data: Microsoft, CISA, Wisevoter.</figcaption>
</figure>

## Who is affected, and how do I check exposure?

Microsoft did not publish a victim count. The organisations most at risk match Secret Blizzard's usual targets: diplomatic, government and defence organisations, especially in Asia, the Middle East and Ukraine for Storm-2453.

To check exposure:

1. Search endpoint and EDR telemetry for the five SHA-256 hashes in Microsoft's indicator table (two ShadowWraith, three FrostyStash). Use the full values from the report.
2. Check Microsoft Defender for the eight detection names listed below and for the "Secret Blizzard actor activity detected" alert.
3. If you have a Defender XDR licence, review the "Actor profile: Secret Blizzard" threat analytics report.

## How do you detect ShadowWraith?

Microsoft's report gives detection names but no hunting queries and no network indicators in its IOC table.

### Detection names

- Backdoor:Win64/ShadowWraith.A!dha and Backdoor:MSIL/ShadowWraith.B!dha
- HackTool:MSIL/FrostyStash.Bdha, .C!dha, .AA!dha, .F!dha and .BA!dha
- HackTool:MSIL/FrostyMorph.A!dha

### Behaviours worth hunting

These follow from the behaviour Microsoft describes; they are hunting leads, not confirmed signatures.

- **Runtime C# compilation**: .NET processes that invoke the C# compiler or load freshly compiled in-memory assemblies without a developer reason. Endpoint telemetry on module loads and the .NET runtime ETW provider are the best sources.
- **Regular HTTPS POSTs** from a non-browser .NET process at a fixed interval to an unfamiliar host, with short form-encoded bodies. Proxy logs are the place to look.
- **FrostyStash pattern**: three related hidden processes exchanging window messages, a local SQLite file with tables named Market, News and Trade, and a non-browser process holding a long-lived WebSocket.

### What about MITRE ATT&CK?

Microsoft's post lists no ATT&CK techniques. Secondary write-ups have mapped their own: Brandefense lists T1027, T1071, T1082, T1083 and T1140, while a write-up based on The Hacker News adds others such as T1620 (reflective code loading) and T1573 (encrypted channel). These sets differ, so treat them as analyst mappings rather than Microsoft's.

## How do you defend against it?

Microsoft's recommendations, in a practical order:

1. Turn on tamper protection so the malware cannot quietly switch off Defender.
2. Run EDR in block mode and set automated investigation and remediation to full automation.
3. Enable cloud-delivered and real-time protection.
4. Turn on network protection to block connections to known-bad hosts.
5. Enable attack surface reduction rules that block obfuscated scripts, executable content from email and webmail, process creation from PSExec and WMI, and executables that do not meet prevalence, age or trusted-list criteria.
6. Use Safe Links and Safe Attachments in Microsoft 365.
7. Restrict outbound RDP at the host and network firewall.

Two additions from the analysis above: alert on .NET processes compiling code at runtime on servers and diplomatic workstations, and baseline which hosts are allowed to make regular outbound HTTPS POSTs from non-browser processes.

## What is still unknown?

Microsoft's report is deep on internals and thin on context. It does not say:

- How ShadowWraith is delivered, or which loader starts it.
- When it was first seen in the wild.
- How it persists, despite having a command to remove persistence.
- How many organisations were affected, or which countries beyond broad regions.

There is also a small inconsistency inside the report: a configuration table calls one field the C2-specific encryption type, while the surrounding text says it sets the general layer. Sources also differ on naming: one secondary write-up says Google calls FrostyMorph K1MORPHER, which Microsoft's post does not state.

For context on other Russian espionage clusters active this quarter, see our reports on [COLD RELIC's Google Workspace intrusions](/experimental/cold-relic-russian-hackers-google-workspace/) and [Caspian Raven's campaign in Central Asia](/experimental/caspian-raven-hackers-kazakhstan-uzbekistan-espionage/).

## The bottom line

ShadowWraith is a small, flexible backdoor whose real capabilities arrive as C# code at runtime, wrapped in four layers of C2 protection. Microsoft ties it with moderate confidence to a Secret Blizzard sub-cluster focused on Asia and the Middle East. With no delivery method and no network indicators published, defenders should lean on behaviour: runtime compilation in .NET processes and quiet, regular HTTPS beacons.

## Sources

- [Microsoft Threat Intelligence: ShadowWraith & FrostyMorph: Reverse engineering Secret Blizzard's .NET arsenal (11 December 2026)](https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/)
- [Microsoft MIRAGE repository on GitHub (FrostyMorph deobfuscator)](https://github.com/microsoft/MIRAGE)
- [Wisevoter: Microsoft links ShadowWraith Windows backdoor to Storm-2453 (12 December 2026)](https://wisevoter.com/world/2026/12/12/microsoft-shadowwraith-backdoor-storm-2453)
- [Brandefense: Secret Blizzard ShadowWraith and FrostyMorph (12 December 2026)](https://brandefense.io/blog/secret-blizzard-shadowwraith-frostymorph/)
- [Hendryadrian: Microsoft details ShadowWraith backdoor used by suspected Turla-linked operators (12 December 2026)](https://cyber.hendryadrian.com/article/21599/microsoft-details-shadowwraith-backdoor-used-by-suspected-turla-linked-operators)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
