---
title: "KuboShell: The Iranian Backdoor That Takes Orders via IPFS"
short_title: "KuboShell Backdoor"
description: "KuboShell, a new Volant Manticore backdoor, pulls commands from IPFS via Pinata every 60 seconds. How it works, who it targets and how to detect it."
date: 2026-11-28
order: 29
image: /assets/images/experimental/kuboshell-volant-manticore-ipfs-backdoor.png
image_alt: "KuboShell, the IPFS-based backdoor Check Point Research linked to the Iran-nexus group Volant Manticore"
tags: [KuboShell, Volant Manticore, IPFS, MuddyWater, Check Point Research, threat intelligence, Iran]
tldr:
  - "Check Point Research published a report on 24 November 2026 about Volant Manticore, a previously undocumented Iran-nexus espionage group that focuses on Cyprus."
  - "Its KuboShell backdoor uses IPFS through the commercial Pinata pinning service for command and control, checking for a new command every 60 seconds."
  - "KuboShell is a scout: operators use it for reconnaissance, then deploy the Homa Framework, a JavaScript rebuild of MuddyWater's old MuddyC2Go client."
  - "Defenders should flag Pinata and IPFS gateway traffic from machines with no reason to use them, and watch C:\\Users\\Public for MAC-address-named files."
faq:
  - q: "What is KuboShell?"
    a: "KuboShell is a 64-bit Windows backdoor that Check Point Research attributes to the Iran-nexus group Volant Manticore. It receives commands as files stored on IPFS through the Pinata pinning service and runs them in a hidden PowerShell window."
  - q: "Who is Volant Manticore?"
    a: "Volant Manticore is Check Point Research's name for a previously undocumented Iran-nexus espionage group. Check Point assesses with medium confidence that it is at least historically linked to Iran's Ministry of Intelligence and Security and that it likely consists of former MuddyWater operators."
  - q: "Who does Volant Manticore target?"
    a: "Check Point says its main focus is Cyprus, including a Cyprus-based airline, telecoms and a likely government entity. From September 2026 it pivoted to Saudi Arabia, mainly the healthcare sector."
  - q: "Why do attackers use IPFS for command and control?"
    a: "IPFS content is fetched through public gateways and commercial pinning services that legitimate developers also use, so the traffic goes to a reputable provider instead of an attacker-owned server. That makes simple domain or IP blocklists much less useful."
  - q: "How do I detect KuboShell?"
    a: "Look for connections to Pinata or IPFS gateways from endpoints that do not normally use them, PowerShell launched in a hidden window by an unknown binary, and files named after a MAC address in C:\\Users\\Public. Check Point publishes hashes, domains and IP addresses in its report."
---

An Iranian espionage group has been running its backdoor without a command server of its own. Its KuboShell implant asks the InterPlanetary File System (IPFS) for orders every 60 seconds, through the same commercial pinning service web3 developers use.

In short: KuboShell is a Windows backdoor that Check Point Research tied to Volant Manticore, a newly named Iran-nexus group, and it hides its command traffic inside requests to the Pinata IPFS service. If your network treats Pinata like any other cloud API, KuboShell blends in.

## What is KuboShell?

KuboShell is a 64-bit Windows backdoor that uses IPFS, via the Pinata pinning service and its public gateway, as its command channel. Check Point Research described it on 24 November 2026 in a report called "Volant Manticore: Flying Under the Radar". The name comes from Kubo, the reference IPFS implementation, which appears in the malware's debug path.

The design is simple, and that is the point:

| Step | What KuboShell does |
|---|---|
| Start-up | Checks for admin rights and, if missing, relaunches itself, which triggers a UAC prompt |
| Victim ID | Uses the MAC address of the first network adapter |
| Check-in | Uploads a small file to Pinata using a hard-coded access token, and keeps a local copy at C:\Users\Public\ named after the MAC |
| Tasking | Looks for a file called after the MAC with a .txt extension, then downloads it through the Pinata gateway |
| Execution | Passes the text to PowerShell in a hidden window |
| Output | Uploads a results file only if the command itself wrote it |
| Interval | Checks for a new command every 60 seconds |

<figure>
  <img src="/assets/images/experimental/kuboshell-volant-manticore-ipfs-backdoor-how-it-works.svg" alt="Five-step flow of how KuboShell identifies a victim, checks in via Pinata and runs commands" width="1200" height="675" loading="lazy">
  <figcaption>KuboShell polls Pinata every 60 seconds, so its traffic looks like ordinary IPFS use. Data: Check Point Research.</figcaption>
</figure>

Check Point calls KuboShell a guardrail. Operators use it to look around (whoami, ipconfig, netstat, domain admin queries) before they decide to drop a heavier payload.

## Who is Volant Manticore?

Volant Manticore is a previously undocumented espionage group that Check Point assesses with high confidence is Iran-nexus. It assesses with medium confidence that the group is at least historically linked to Iran's Ministry of Intelligence and Security (MOIS), and says it cannot rule out that the group now works for a different Iranian entity.

On the link to MuddyWater, Check Point's view is that the group "likely consists of former MuddyWater operators" who split off and now run a separate cluster. Its evidence includes reuse of MuddyWater's old MuddyC2Go protocol, a shared developer path, overlapping infrastructure, and operator activity that fits Iranian working hours and a Thursday to Friday weekend. Check Point also says this may be the first Iranian group to make Cyprus a primary espionage target.

## What did Volant Manticore target?

Check Point traces the wider cluster to September 2025, with the first KuboShell campaign in July 2026.

| When | Target | Lure |
|---|---|---|
| January 2026 | Likely Cypriot government entity | Word document about a military heritage proposal, with VBA macros |
| July 2026 | Cyprus-based airline flying to Israel | Fake CV from an AI-generated travel professional persona, linking to an archive |
| From September 2026 | Saudi healthcare organisations | ZIP files posing as an AI healthcare seminar, some sent from a likely compromised Saudi hospital mailbox |

<figure>
  <img src="/assets/images/experimental/kuboshell-volant-manticore-ipfs-backdoor-targets.svg" alt="Timeline of Volant Manticore targets from September 2025 through Cyprus to Saudi healthcare in late 2026" width="1200" height="675" loading="lazy">
  <figcaption>The group moved from Cypriot targets to Saudi healthcare in 2026. Dates as reported by Check Point Research.</figcaption>
</figure>

Check Point links the Saudi pivot to escalation between Saudi Arabia and the Houthis and describes it as closer to spray-and-pray. A Saudi KuboShell variant still carried debug strings, which Check Point reads as a sign of rushed work.

## What happens after KuboShell?

If the operators like what they see, they deploy the Homa Framework, a three-stage chain that ends in a JavaScript backdoor. Check Point says that final stage is a reimplementation of MuddyWater's older MuddyC2Go client, keeping its C2 protocol.

The chain starts with an obfuscated PowerShell stager that pulls the next stage from a hard-coded IP on port 8000 and runs it in memory. A PowerShell loader then decodes and launches the JavaScript client, which runs PowerShell, SSH and cmd.exe commands and checks in again every 10 seconds. Check Point says Homa has further modules it could not recover.

The group also leans on legitimate remote management tools. Check Point lists MeshCentral, NetLock RMM, N-able RMM and an installer for Remotely. That pattern, abusing trusted software instead of custom infrastructure, is the same idea behind the HTTP/3 trick in our [KUKURAT breakdown](/experimental/kukurat-http3-rat-quic-c2-southeast-asia/).

## How do you detect KuboShell?

Most organisations have no business reason to talk to IPFS. That makes KuboShell easier to catch than it looks.

1. **Baseline Pinata and IPFS traffic.** Review connections to Pinata and public IPFS gateways from endpoints that have no reason to use them. Block IPFS gateways outright where nothing depends on them.
2. **Watch C:\Users\Public.** Alert on files named after a MAC address (with .log, .txt or re.txt suffixes) and on outputt2.txt, which the Homa client uses for command output.
3. **Catch hidden PowerShell.** Flag powershell.exe launched with a hidden window by an unsigned or unknown parent, and in-memory execution through Invoke-Expression.
4. **Inventory RMM tools.** Any MeshCentral, NetLock, N-able or Remotely agent your IT team did not install is an incident until proven otherwise.
5. **Treat a UAC prompt as a signal.** Users who see an unexpected elevation request after opening a CV or seminar archive should report it, not click through.
6. **Sweep the indicators.** Check Point publishes hashes, domains and IPs, including the Homa stager address 185.205.187[.]109. Use the report for the full list and expect the infrastructure to change.

If phishing was the way in, it is worth remembering how fast exposed services get abused too; the [GT13 Check Point campaign](/experimental/gt13-check-point-management-servers-campaign/) is a reminder that perimeter devices are the other front door.

## What the report does not tell us

Check Point does not give a victim count or say whether any Cypriot or Saudi target was fully compromised. It could not recover all Homa modules, and it says it cannot tell whether the messy Saudi activity reflects rushed tasking, multiple lures, or both. Some secondary write-ups describe a "UAC bypass" and confirmed data theft; Check Point's own text describes a relaunch that triggers a UAC prompt, which is not the same thing.

IPFS for C2 is also not magic. KuboShell depends on one hard-coded Pinata token, so revoking it would cut every implant using it, and the backdoor cannot even capture its own command output.

## The bottom line

KuboShell shows a small Iranian spin-off group swapping its own servers for a reputable IPFS service and plain PowerShell. The technique only works where nobody asks why a laptop is talking to Pinata. Baseline that traffic, lock down RMM tools, and treat unexpected UAC prompts as alerts.

## Sources

- Check Point Research, [Volant Manticore: Flying Under the Radar](https://research.checkpoint.com/2026/volant-manticore-flying-under-the-radar/), 24 November 2026
- InfoSec Today, [Iran-Aligned Volant Manticore Uses IPFS-Based KuboShell Backdoor in Espionage Campaigns](https://www.infosectoday.io/iran-aligned-volant-manticore-uses-ipfs-based-kuboshell-backdoor-in-espionage-campaigns/), 25 November 2026
- Aviatrix Threat Research Center, [Volant Manticore IPFS KuboShell Backdoor](https://aviatrix.ai/threat-research-center/iran-aligned-volant-manticore-ipfs-kuboshell-backdoor-espionage-2026/), 24 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
