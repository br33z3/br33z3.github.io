---
title: "Overlord RAT: The Malware That Survives a Windows Reset"
short_title: "Overlord RAT"
description: "Overlord RAT hides its C2 address in Solana blockchain memos and reinstalls itself after 'Reset this PC'. How UAT-12643 works and how to detect it."
date: 2026-11-29
order: 66
image: /assets/images/experimental/overlord-rat-solana-blockchain-c2-uat-12643.png
image_alt: "Overlord RAT reading an encrypted command server address from a Solana blockchain memo"
tags: [Overlord RAT, UAT-12643, Cisco Talos, Solana, blockchain C2, infostealer, threat intelligence]
tldr:
  - "Cisco Talos published research on 18 November 2026 on UAT-12643, a financially motivated group it assesses with low confidence to be North Korea-aligned."
  - "The group's Overlord RAT, written in Go, reads its encrypted command server address from Solana transaction memos, so operators can move infrastructure without touching infected machines."
  - "Overlord plants a copy in the Windows Recovery Environment and edits ResetConfig.xml, so it runs again during a 'Reset this PC' recovery."
  - "Talos released 13 ClamAV signatures, Snort rules and indicators on GitHub. Defenders should watch for Solana RPC traffic from endpoints and for unexpected files in the Recovery\\OEM folder."
faq:
  - q: "What is Overlord RAT?"
    a: "Overlord is a modular remote access trojan written in Go. Cisco Talos counts 35 commands covering keylogging, webcam and microphone capture, file theft, a reverse SOCKS proxy and in-memory plugin loading. It looks up its command server address in Solana blockchain transactions."
  - q: "Who is UAT-12643?"
    a: "UAT-12643 is the name Cisco Talos uses for a financially motivated threat cluster. Talos assesses with low confidence that it is North Korea-aligned, based on overlaps in tools and techniques with known North Korean actors."
  - q: "How does Overlord RAT use the Solana blockchain?"
    a: "The operators post a transaction from a wallet they control and put an encrypted WebSocket address in the memo field. The RAT asks a public Solana RPC node for that wallet's recent transactions, keeps only data strings of exactly 43 characters, decrypts them and connects. Commands and stolen data do not travel over the blockchain."
  - q: "Can Overlord RAT survive 'Reset this PC'?"
    a: "Yes, according to Talos. It copies itself to the Recovery\\OEM folder used by the Windows Recovery Environment and edits ResetConfig.xml so that a batch file launches it during the reset. A full wipe from external installation media is the safer recovery path."
  - q: "What is the Good Game stealer?"
    a: "Good Game is a publicly available Python infostealer by the developer CirqueiraDev. Talos says UAT-12643 did not write it but deployed version 1.1.2 to steal browser data from 23 browsers, Discord and Roblox tokens, 21 crypto wallets and personal files."
  - q: "Who is targeted by UAT-12643?"
    a: "Talos says the potential targets are mainly in Europe, based on the English, French, Spanish and Portuguese keywords the stealer searches for. Lures point at crypto holders, gamers, finance staff, Viber users and VoIP softphone users. No victim count has been published."
  - q: "How do I detect Overlord RAT?"
    a: "Look for endpoints making Solana RPC calls such as getTransaction, files written to Recovery\\OEM or changes to ResetConfig.xml, LNK files that call MpCmdRun.exe or certutil to download files, and processes marked critical that crash the system with CRITICAL_PROCESS_DIED when killed. Talos publishes ClamAV and Snort coverage."
  - q: "Is blockchain C2 new?"
    a: "No. Talos notes that Glupteba used Bitcoin as a dead drop in 2019 and that EtherHiding used Ethereum-compatible smart contracts. The Solana memo version was first reported in March 2026 in connection with Lazarus Group."
---

Most malware dies when its owner loses a server or the victim resets the PC. Overlord RAT is built to shrug off both: it reads its next server address from the Solana blockchain, and it hides a copy in the Windows recovery partition so that "Reset this PC" reinstalls it.

In short: Overlord RAT is a Go-based remote access trojan used by UAT-12643, a financially motivated group that Cisco Talos assesses with low confidence to be North Korea-aligned. It stores its command-and-control (C2) address in Solana transaction memos and survives a Windows reset. Talos published the research on 18 November 2026, together with detection signatures and indicators.

* TOC
{:toc}

## What is Overlord RAT?

Overlord RAT is a modular Windows remote access trojan (RAT), a program that gives an attacker hands-on control of an infected computer. Talos describes it as written in Go and counts 35 commands grouped into seven categories.

Those categories cover surveillance (keylogging, webcam, microphone, desktop audio and screenshots), file system access, process control, script execution with live console output, a reverse SOCKS proxy for reaching other machines on the victim's network, plugin delivery through reflective DLL injection in memory, and anti-analysis features.

Overlord is not unique to UAT-12643. Proofpoint reported in June 2026 that a cluster it calls UNK_DeadDrop used Go-based Overlord builds derived from an open-source framework, and Talos notes that other actors have used it too. What makes this case worth reading is the combination of tools around it and the two resilience tricks.

<figure>
  <img src="/assets/images/experimental/overlord-rat-solana-blockchain-c2-uat-12643-by-the-numbers.svg" alt="Four headline figures from the Talos analysis of Overlord RAT and the Good Game stealer" width="1200" height="675" loading="lazy">
  <figcaption>Overlord is a full-featured RAT, and the stealer bundled with it sweeps browsers and wallets at scale. Data: Cisco Talos.</figcaption>
</figure>

### The kill flag

One feature stands out for incident responders. If Overlord has administrator rights, it enables SeDebugPrivilege and marks its own process as critical through the Windows API call NtSetInformationProcess. Killing a critical process crashes Windows with the stop code CRITICAL_PROCESS_DIED. A responder who simply terminates the process causes a blue screen.

## Who is UAT-12643?

UAT-12643 is the tracking name Talos gives this cluster. Talos calls it financially motivated and says it assesses with low confidence that the group is a North Korea-aligned actor, based on overlaps in tactics, techniques and procedures (TTPs) with known North Korean groups.

Talos gives two reasons for the link. First, Overlord was used earlier by UNK_DeadDrop, which Proofpoint judged very likely North Korea-aligned. Second, the Solana memo technique was first reported in March 2026 for Lazarus Group, whose version used Node.js.

Talos is careful about the limits. It notes that other actors also use Overlord and the Solana technique, so neither overlap proves who runs UAT-12643. Some news coverage dropped that nuance: one headline called it a "North Korean cybercampaign" without the low-confidence qualifier.

### How Talos found it

The research started with an operational security mistake by the operators. Talos says a staging server at 41.216.188.11 exposed its root directory, revealing the toolset and how ports were assigned. Port 8000 served payloads through a Flask file-drop service, port 5173 hosted the Overlord WebSocket C2, and ports 5656 and 5959 received connections from Python stealers.

## How does the UAT-12643 infection chain work?

Talos did not observe how the first file reached victims, so email, messaging apps and fake download sites all remain possible. What it did recover is a set of initial access files that all abuse legitimate Windows programs to fetch the payload. Security teams call these LOLBins (living-off-the-land binaries): signed system tools that attackers misuse so their activity blends in.

<figure>
  <img src="/assets/images/experimental/overlord-rat-solana-blockchain-c2-uat-12643-infection-chain.svg" alt="Five-stage UAT-12643 infection chain from fake document shortcut to data theft" width="1200" height="675" loading="lazy">
  <figcaption>Every stage before the payload uses a signed Windows tool, which is where most detection opportunities sit. Data: Cisco Talos.</figcaption>
</figure>

### Stage 1: shortcut files posing as documents

Talos found Windows shortcut (LNK) files with document icons. One calls Microsoft Defender's own command-line tool, MpCmdRun.exe, with its download option and saves the payload as RuntimeBroker.exe, the name of a real Windows process. A second uses a double file extension, a Microsoft Edge PDF icon and certutil to download. Talos also recovered the builder script that makes these shortcuts, which can disguise them as PDF, Word or Windows Update files.

### Stage 2: HTA and MSBuild stagers

Two other loaders do the same job. An HTML Application run by mshta.exe downloads a file to the temp folder and runs it hidden. An MSBuild project file compiles and runs inline C# code in memory, and it downloads with a User-Agent that imitates Microsoft BITS.

### Stage 3: the payloads

Three payloads were on the server:

| Component | Language | What it does | Persistence |
|---|---|---|---|
| Overlord RAT | Go | 35 commands, reverse SOCKS proxy, plugins | HKCU Run key and WinRE reset hook |
| Good Game stealer | Python (PyInstaller) | Browsers, tokens, wallets, files, webcam frame | HKCU Run value 'Zoipers' and Startup folder |
| Clipboard hijacker | C++ | Swaps copied crypto addresses for the attacker's | HKCU Run value 'MsgEdgeUpdate' |

The lures match the payloads: a fake financial statement PDF, a trojanized Viber installer, and files named after the MicroSIP softphone.

## How does the Solana blockchain C2 work?

A dead drop resolver is a public place where malware looks up its real C2 address, so the address can change without updating the malware. Overlord uses the Solana blockchain as that public place. The blockchain only stores the address; commands and stolen data travel over a normal WebSocket connection.

<figure>
  <img src="/assets/images/experimental/overlord-rat-solana-blockchain-c2-uat-12643-solana-memo-lookup.svg" alt="Four steps Overlord RAT follows to read and decrypt its C2 address from a Solana memo" width="1200" height="675" loading="lazy">
  <figcaption>Changing the C2 address costs the operator one cheap transaction, and every deployed RAT picks it up on its next lookup. Data: Cisco Talos.</figcaption>
</figure>

According to Talos, the operator posts a transaction from a wallet they control and uses Solana's Memo Program to attach text, which can be up to 566 bytes. The RAT asks a Solana RPC node for that wallet's signatures, newest first, then requests each transaction and walks through its instructions.

It keeps only data strings exactly 43 characters long, which Talos says matches a Base58-encoded WebSocket URL after AES-256 encryption. Everything else is ignored. Talos did not publish the wallet address in its blog post.

### Why attackers like it

Blockchain records cannot be deleted, there is no single host for defenders or registrars to take down, and updates are cheap. In a companion post, Talos researcher Chetan Raghuprasad calls these "bulletproof dead drops" and argues that blocking them is hard because the traffic goes to legitimate public RPC providers.

## How does Overlord survive 'Reset this PC'?

Overlord has two persistence mechanisms. The simple one is a registry Run key under HKCU with a random value name, pointing to a copy of the RAT in the user's AppData folder.

The second one targets the recovery process itself. The Windows Recovery Environment (WinRE) is a small operating system that Windows uses to repair or reset itself, and it can run OEM scripts during a reset. Talos says Overlord writes its binary under a random 20-character name to the Recovery\OEM folder on the system drive, adds a batch file that starts it, backs up ResetConfig.xml and then edits it so the payload runs during "Reset this PC".

For a victim, the result is that the standard reset does not remove the infection. Talos summed it up plainly: "the implant survives a full system reset", as quoted by CryptoNews.

## How does the Good Game stealer exfiltrate data?

Good Game is a public Python stealer by a developer called CirqueiraDev. Talos found version 1.1.2 packaged with PyInstaller and says UAT-12643 did not write it.

Before stealing anything, it checks for sandboxes and virtual machines: known analysis DLLs, VM network card prefixes, less than 2 GB of RAM, uptime under five minutes, and Wine. On a real machine it opens a decoy PDF once, then collects data from 23 Chromium and Firefox based browsers, Discord and Roblox tokens (which it validates against their APIs), 21 crypto wallets, four game launchers, a screenshot and a webcam frame.

It also sweeps Desktop, Downloads, Documents, OneDrive and other folders for 45 file extensions and keywords in English, French, Spanish and Portuguese. That keyword list is the basis for Talos's view that targets are potentially mainly in Europe.

Stolen data is zipped into an archive whose name starts with "SK_", uploaded to the file-sharing site gofile.io, and the download link is posted to a Discord webhook with host details. Talos notes the RAT's C2 is not used for bulk exfiltration.

## Who is affected and how do you check exposure?

Talos has not published a victim count. Based on the lures and the data stolen, the people most at risk are crypto holders, gamers, finance and accounting staff, Viber users and VoIP or call centre users, mainly in Europe.

To check your exposure:

- Search endpoint telemetry and proxy logs for the indicators in the [Cisco Talos IOC repository](https://github.com/Cisco-Talos/IOCs/tree/main/2026/11), including the staging IP 41.216.188.11.
- List the contents of Recovery\OEM on Windows endpoints. On most corporate machines it should be empty or contain only known vendor files.
- Look for outbound connections to TCP ports 5173, 5656 and 5959 on unfamiliar hosts.
- Check for HKCU Run values named Zoipers or MsgEdgeUpdate and a file called MsgEdgeUpdate.exe in AppData.

## How do you detect Overlord RAT and UAT-12643?

Talos released 13 ClamAV signatures, including Win.Trojan.OverlordRAT-10060615-0 and Win.Infostealer.GoodGame-10060617-0, plus Snort 2 rules 1:67490 and 1:67491 and Snort 3 rules 7:74 and 7:75. Behaviour-based hunting catches what signatures miss.

### Endpoint behaviours

- MpCmdRun.exe with the DownloadFile option, certutil with urlcache, mshta.exe launched from a shortcut, and msbuild.exe running a project file from a user folder.
- A file named RuntimeBroker.exe outside System32.
- File writes to Recovery\OEM or changes to ResetConfig.xml by anything other than an imaging or vendor tool.
- A user process calling NtSetInformationProcess to become critical, or crash dumps with CRITICAL_PROCESS_DIED.
- A temporary DisableTaskMgr policy change, which Good Game sets during theft and resets afterwards.

### Network behaviours

- JSON-RPC calls to public Solana endpoints such as getSignatures or getSignaturesForAddress and getTransaction from workstations that have no reason to use a blockchain. Talos's companion post recommends restricting or monitoring this traffic and flagging high-frequency calls.
- Uploads to gofile.io followed by requests to Discord webhook URLs.
- HTTP downloads with a User-Agent claiming to be Microsoft BITS from a process that is not the BITS service.

### MITRE ATT&CK mapping

Talos does not list technique IDs. Based on the behaviours it describes, the closest matches are T1204.002 (malicious file), T1218.005 (Mshta), T1127.001 (MSBuild), T1105 (ingress tool transfer), T1547.001 (Registry Run keys), T1102.001 (dead drop resolver), T1056.001 (keylogging), T1115 (clipboard data) and T1567 (exfiltration over web service). This mapping is ours, not Talos's.

## How do you mitigate it?

1. **Do not trust 'Reset this PC' on a suspected infection.** Reimage from known-good external media, or clear Recovery\OEM and restore ResetConfig.xml before resetting.
2. **Block or alert on Solana RPC traffic** from endpoints that do not need it. Most corporate laptops do not.
3. **Restrict LOLBin downloads.** Use application control or attack surface reduction rules to stop mshta.exe, msbuild.exe and certutil from fetching files for standard users.
4. **Do not kill critical processes blindly.** Isolate the host on the network first, then collect memory, so a blue screen does not destroy evidence.
5. **Block file-sharing and webhook exfiltration** such as gofile.io and Discord webhooks where business use does not require them.
6. **Deploy the Talos signatures** and load the GitHub indicators into your SIEM and EDR.
7. **Train finance and support staff** on fake statements and trojanized installers, the lures this group uses.

## How does this compare with other blockchain and decentralised C2?

Using public, censorship-resistant platforms as a C2 lookup is a growing trend. The Talos companion post traces it from Bitcoin to Ethereum smart contracts to Solana, and the same idea appeared recently with IPFS.

<figure>
  <img src="/assets/images/experimental/overlord-rat-solana-blockchain-c2-uat-12643-timeline.svg" alt="Timeline of Overlord RAT and Solana memo dead drops from March to November 2026" width="1200" height="675" loading="lazy">
  <figcaption>The Solana memo trick spread from one reported Lazarus case to several actors within eight months. Data: Cisco Talos, Proofpoint.</figcaption>
</figure>

| Case | Platform | What is stored | Source |
|---|---|---|---|
| Glupteba (2019) | Bitcoin | C2 lookup data | Cisco Talos companion post |
| EtherHiding | Ethereum-compatible smart contracts | Data held in contracts | Cisco Talos companion post |
| Lazarus (March 2026) | Solana memos | C2 address, Node.js client | Cisco Talos |
| UAT-12643 Overlord | Solana memos | AES-encrypted WebSocket URL | Cisco Talos |
| KuboShell | IPFS via Pinata | Commands for the backdoor | Check Point Research, via our earlier article |

The difference from IPFS-based tools like [KuboShell, the Iranian backdoor that takes orders via IPFS](/experimental/kuboshell-volant-manticore-ipfs-backdoor/), is that Overlord only resolves an address on the blockchain and does the real work over a direct connection. That makes the blockchain lookup the early warning sign, and the WebSocket session the thing to block. For another recent example of C2 hiding inside legitimate traffic, see [KUKURAT, the HTTP/3 RAT that hides C2 in QUIC](/experimental/kukurat-http3-rat-quic-c2-southeast-asia/).

The North Korea angle also connects to wider developer-focused campaigns, such as [PolinRider and its 7,609 poisoned GitHub repositories](/experimental/polinrider-github-repositories-poisoned-north-korea/), although Talos does not link UAT-12643 to that activity.

## What is still unknown?

- **Initial access.** Talos did not see how the LNK, HTA or MSBuild files reached victims. One threat summary site describes the lures as the confirmed entry point; Talos does not.
- **Victims and scale.** There is no victim count, and Europe as a target region is an inference from keywords.
- **Attribution.** The North Korea link is low confidence and rests on shared tools that other actors also use.
- **Timing.** The main Talos post is dated 18 November 2026, while the companion post places the discovery of UAT-12643 in September 2026. Neither says how long the group has been active.
- **Relationship to UNK_DeadDrop.** Both use Overlord with WebSocket C2 on port 5173, but neither Talos nor Proofpoint says they are the same group, and the Windows tooling Proofpoint described was a Node.js and Python chain, not a Go binary.

## The bottom line

Overlord RAT shows two cheap ideas working together: a blockchain memo that keeps the C2 reachable after takedowns, and a recovery partition hook that keeps the malware alive after a reset. Neither requires a zero-day. Watch for Solana RPC calls from ordinary workstations, check Recovery\OEM, and reimage from clean media instead of trusting "Reset this PC".

## Sources

- [Cisco Talos: UAT-12643, suspected North Korea-aligned actor blends blockchain resilience with targeted infostealing](https://blog.talosintelligence.com/uat-12643-suspected-north-korea-aligned-actor-blends-blockchain-resilience-with-targeted-infostealing/)
- [Cisco Talos: The challenge of defending against bulletproof dead drops on public blockchains](https://blog.talosintelligence.com/the-challenge-of-defending-against-bulletproof-dead-drops-on-public-blockchains/)
- [Cisco Talos IOC repository, November 2026](https://github.com/Cisco-Talos/IOCs/tree/main/2026/11)
- [Proofpoint: Don't Fear the Repo, UNK_DeadDrop phishing campaign targets developers](https://www.proofpoint.com/us/blog/threat-insight/dont-fear-repo-unkdeaddrop-phishing-campaign-targets-developers-steal)
- [Intelligent CISO: Cisco Talos uncovers suspected North Korean campaign using blockchain](https://www.intelligentciso.com/2026/11/20/cisco-talos-uncovers-suspected-north-korean-cybercampaign-using-blockchain-to-evade-detection/)
- [CryptoNews: Suspected North Korea malware uses Solana memos to switch servers](https://cryptonews.net/news/security/33782697/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
