---
title: "RandApp: Fake Atlantic Council Invites That Run a Backdoor"
short_title: "RandApp Malware"
description: "RandApp is a suspected Iranian spy campaign using fake Atlantic Council and CBS News pages to plant the DotNetAgent backdoor. 0 of 59 engines caught it."
date: 2026-12-18
order: 495
image: /assets/images/experimental/randapp-iranian-espionage-fake-atlantic-council.png
image_alt: "RandApp campaign card: fake Atlantic Council and CBS News invite pages that install the DotNetAgent backdoor"
tags: [RandApp, DotNetAgent, Iru, Iran, cyber espionage, ClickFix, macOS malware]
tldr:
  - "RandApp is an espionage campaign that Iru, an Apple-focused endpoint security firm, disclosed on 17 December 2026. Iru links it to the Iranian state with moderate confidence and names no specific group."
  - "Lookalike Atlantic Council meeting pages and a fake CBS News guest form show a fake Cloudflare check that asks visitors to paste a command. On a Mac that installs DotNetAgent, a .NET NativeAOT backdoor; on Windows a separate C++ backdoor, umpdc.dll."
  - "The December macOS build was detected by 0 of 59 antivirus engines on VirusTotal when Iru checked it on 10 December. Iru knows of no confirmed victims as of 14 December."
  - "Targets are think-tank fellows, former officials and policy experts. Defenders should treat any meeting or booking page that asks for a pasted command as malicious and hunt for the LaunchAgent com.updatechecker.myrandapp."
faq:
  - q: "What is RandApp?"
    a: "RandApp is the name Iru gave to a cyber espionage campaign it disclosed on 17 December 2026, after the name of its macOS download. Fake Atlantic Council meeting pages and a fake CBS News guest form trick visitors into pasting a command that installs a backdoor on macOS or Windows."
  - q: "What is DotNetAgent?"
    a: "DotNetAgent is the macOS backdoor that RandApp installs. It is a .NET program compiled ahead of time with NativeAOT into a native Mach-O binary, persists as a LaunchAgent, polls its server every 60 to 120 seconds, and can run shell commands, download files and upload files."
  - q: "Who is behind the RandApp campaign?"
    a: "Iru assesses with moderate confidence that the operator is linked to the Iranian state and runs espionage, based on the targets, the invitation lures and the delivery method. Iru explicitly declines to name a group. Some news coverage connects the NativeAOT tooling to a cluster Check Point calls Cavern Manticore, but Iru does not make that link."
  - q: "Were the Atlantic Council, CBS News or RAND hacked?"
    a: "No evidence says so. The attackers registered lookalike domains such as atlanticcouncil[.]co and cbsnews[.]date. Iru says it found no evidence that the real organisations' systems were involved, and CyberScoop reports they have no affiliation with the campaign."
  - q: "Who does RandApp target?"
    a: "Iru assesses with high confidence that the lures are aimed at the US foreign-policy community: think-tank fellows, former officials, academics and outside experts who are often invited to meetings or interviews. Iru had found no confirmed victims as of 14 December 2026."
  - q: "Does macOS Gatekeeper stop RandApp?"
    a: "No. Iru notes that a file downloaded with curl carries no quarantine attribute, so Gatekeeper never assesses it, and the ad-hoc signed build ran on macOS 15.7.7 in Iru's lab. Blocking unsigned executables in user-writable folders with an enforcing tool or MDM policy is the control that stops this chain."
  - q: "How do I check a Mac for RandApp?"
    a: "Look for ~/Library/LaunchAgents/com.updatechecker.myrandapp.plist, a folder named updatecheckerApp under Application Support, a file called app in the home folder, and the log /tmp/updatechecker.out. On the network, look for HTTPS requests to paths starting /edr/path and the static cookie xyt."
  - q: "Where are the RandApp indicators of compromise?"
    a: "Iru's report lists 12 SHA-256 hashes, 14 domains, five IP addresses, the URL paths, HTTP headers and host artefacts for macOS and Windows. Two of the IPs are shared hosting or parking addresses, so Iru treats them as hunting context rather than block candidates."
---

A meeting invite from the Atlantic Council, a guest booking form from CBS News, then a routine-looking Cloudflare check. Paste one command, and a backdoor that no antivirus engine recognised is running on your Mac.

RandApp is a cyber espionage campaign that the security firm Iru first disclosed on 17 December 2026, in a report by researcher Cristian Molina. It uses lookalike Atlantic Council and CBS News pages to trick policy experts into installing DotNetAgent, a macOS backdoor, or a separate Windows backdoor called umpdc.dll. Iru assesses with moderate confidence that the operator has an Iranian state nexus; CyberScoop covered the report the same day and The Hacker News on 18 December.

The December macOS build was detected by 0 of 59 engines on VirusTotal. Iru has found no confirmed victims, which makes this a rare chance to block a campaign before it lands.

* TOC
{:toc}

## What is RandApp?

RandApp is both the name of the campaign and the name of its macOS download. Iru named it after the file the fake pages serve. The backdoor that RandApp installs is what Iru calls DotNetAgent.

The campaign has three parts:

- **Lures:** lookalike domains for the Atlantic Council, a Washington think tank, and CBS News, the US broadcaster. They host fake meeting portals, guest-invitation forms and booking pages.
- **A ClickFix step:** ClickFix is a social engineering trick where a web page tells the visitor to copy and paste a command into a terminal or the Windows Run box to "fix" or "verify" something. Here the page imitates a Cloudflare "Just a moment" check.
- **Two backdoors:** DotNetAgent on macOS and a native C++ backdoor, umpdc.dll, on Windows. Iru says the two share no code but do the same job.

Iru found the campaign when its machine learning malware classifier flagged a new macOS app on 8 December 2026. When Iru checked VirusTotal on 10 December, no engine flagged either architecture slice of that build.

<figure>
  <img src="/assets/images/experimental/randapp-iranian-espionage-fake-atlantic-council-key-numbers.svg" alt="Four figures: 0 of 59 detections, a 300 second restart interval, 14 domains and zero confirmed victims" width="1200" height="675" loading="lazy">
  <figcaption>RandApp was invisible to antivirus engines when Iru found it, but no victim has been confirmed yet. Data: Iru.</figcaption>
</figure>

## Who is behind RandApp?

Iru is careful with attribution, and the wording matters. It gives three separate confidence levels:

| Claim | Iru's confidence |
|---|---|
| The four core domains, both lures and both backdoors are one campaign cluster | High |
| The operator has an Iranian state nexus | Moderate |
| The operator's goal is espionage | Moderate |
| The operator will rotate to new lure brands and C2 domains | Low |

Iru bases the Iran assessment on the targets, the invitation lures and the delivery method, which it says match documented Iranian espionage against the same community. It states plainly that it names no group for this campaign. Iru adds that third-party enrichment also points to an Iranian state-sponsored cluster, but it did not use that to raise its confidence.

### What about APT42, TA453 and Cavern Manticore?

Iru's source list includes Mandiant's May 2024 report on APT42 and two Proofpoint posts on TA453, from July 2021 and July 2023. They are cited as background on Iranian groups that send fake meeting invitations and, in the 2023 case, a macOS backdoor. They are not an attribution.

The Hacker News notes that Check Point described NativeAOT-compiled tooling in July 2026 from a cluster it calls Cavern Manticore. Iru also cites that Check Point report but says it covers separate activity. Treat any link between RandApp and a named Iranian group as unconfirmed.

For another recent Iran-nexus espionage case with its own custom backdoor, see our breakdown of [KuboShell and Volant Manticore](/experimental/kuboshell-volant-manticore-ipfs-backdoor/).

## Who is being targeted?

Iru assesses with high confidence that RandApp aims at the US foreign-policy community: think-tank fellows, former officials, academics and the outside experts whom news desks call for comment.

The lures copy the routines these people go through every week. A CBS News guest-invitation form fits someone booked for a TV segment. An Atlantic Council meeting portal fits someone invited to a panel. A request to "confirm your booking" does not feel unusual to them.

### Were the real organisations breached?

No evidence says so. The attackers registered their own lookalike domains, including atlanticcouncil[.]co, meet.atlanticcouncil[.]co, meet.atlanticcouncil[.]live and cbsnews[.]date. Iru says it found no evidence that the real organisations' systems were involved. CyberScoop goes further and reports that CBS News, the Atlantic Council and RAND have no affiliation with the campaign.

### Are there victims?

Iru said it had found no recipients or victims as of 14 December 2026. That does not mean nobody was hit: the infrastructure has been live since at least July, and a 0/59 detection rate means victims would not have been alerted by antivirus.

## How the RandApp attack works on macOS

Iru reconstructed the full Mac chain in its lab. At a conceptual level it runs in six stages.

<figure>
  <img src="/assets/images/experimental/randapp-iranian-espionage-fake-atlantic-council-macos-attack-chain.svg" alt="Six stage RandApp macOS chain from fake invite page to DotNetAgent polling its C2" width="1200" height="675" loading="lazy">
  <figcaption>Every stage after the paste runs without a single macOS security prompt. Data: Iru.</figcaption>
</figure>

### Stage 1 and 2: the lure and the fake check

The visitor lands on a lookalike meeting portal or guest form. The page shows a fake Cloudflare verification and tells Mac users to paste a command into Terminal. This is the ClickFix pattern, which MITRE ATT&CK now tracks as T1204.004, User Execution: Malicious Copy and Paste.

### Stage 3: curl fetches RandApp

The pasted command uses curl, a standard command-line download tool, to save a universal binary as a file named app in the user's home folder, marks it executable and runs it. The December universal binary is 17,334,136 bytes.

The page's verify button then checks a server on port 7443 and redirects the visitor to a calendar page, so the "meeting" still seems to work.

### Stage 4 and 5: DotNetAgent and persistence

RandApp installs DotNetAgent. It is written in .NET but compiled with NativeAOT, a Microsoft feature that turns .NET code into a native executable ahead of time. Iru points out that this defeats ordinary .NET decompilers such as ILSpy, which is one reason analysis is slower.

The backdoor copies itself to a folder named updatecheckerApp under Application Support as myrandapp and registers a LaunchAgent, the macOS mechanism for starting a program when a user logs in. The label is com.updatechecker.myrandapp. It runs at load, restarts every 300 seconds and writes output to /tmp/updatechecker.out.

### Stage 6: command and control

DotNetAgent polls its command-and-control (C2) server over HTTPS every 60 to 120 seconds, at random. The December C2 domain is politicsurvey[.]com; the July build used politicrand[.]org.

It supports three task types:

| Task | What it does | Result path |
|---|---|---|
| c | Runs a shell command through /bin/bash with a 120 second timeout | /edr/pathC/ |
| d | Downloads a file to a chosen path | /edr/pathD/ |
| u | Uploads a file from the Mac | /edr/pathU/ |

In Iru's lab, a test command returned its output in the same second. That is enough for an operator to browse documents, steal files and drop more tools.

### Hidden settings and fallback domains

The C2 domain and headers are stored as arrays of base-100 integers rather than plain text, a light obfuscation that hides them from simple string searches. If the main C2 is lost, the backdoor tries fallback names made by adding a letter prefix, a to d, to the domain. Iru checked on 11 December 2026 that all eight fallback names for the two builds were unregistered.

## The Windows side of the same lure

The same lure page serves Windows visitors a different chain. Its script reads the browser's platform value and picks a branch.

<figure>
  <img src="/assets/images/experimental/randapp-iranian-espionage-fake-atlantic-council-windows-chain.svg" alt="Four step Windows chain: browser storage, Run box command, XOR decoding and COM hijack persistence" width="1200" height="675" loading="lazy">
  <figcaption>On Windows the payload files arrive through the browser itself, before the victim pastes anything. Data: Iru.</figcaption>
</figure>

### How the payload arrives

The page writes four files into the browser's private file storage. The Run-box command then copies the stager into the user profile as t.ps1 and runs it with PowerShell.

The stager finds the other three files by their exact size, decodes them with a single-byte XOR key, and writes comdll.dll, aa.xml and umpdc.dll to C:\ProgramData. It also places a copy of DataExchangeHost.exe there.

### How it persists

Persistence uses two tricks. First, a COM hijack: comdll.dll is registered under the current user as the handler for the CLSID normally used by the Certificate Services Client task. COM hijacking means pointing a Windows component lookup at an attacker's DLL so a trusted process loads it. Second, a scheduled task named "Check System Updates" starts the copied DataExchangeHost.exe every five minutes.

Iru is open about the gaps here. It says DLL side-loading is suggested but not confirmed, and it did not confirm that the copied executable loads umpdc.dll. The link between one stored file and umpdc.dll rests on file size alone.

### What umpdc.dll does

umpdc.dll is a 355,840-byte native C++ backdoor. It runs commands through cmd.exe and talks to C2 paths under /scf/api/ for fetching tasks, returning output, downloading and uploading. Iru says the roles match the macOS backdoor even though the wire format differs.

## Timeline of the RandApp campaign

The infrastructure is older than the disclosure. Iru dates the first domain registration to February 2026.

<figure>
  <img src="/assets/images/experimental/randapp-iranian-espionage-fake-atlantic-council-timeline.svg" alt="RandApp timeline from first C2 domain in February 2026 to Iru detection in December" width="1200" height="675" loading="lazy">
  <figcaption>RandApp infrastructure was built over ten months before a security vendor flagged it. Data: Iru.</figcaption>
</figure>

| Date (2026) | Event, per Iru |
|---|---|
| 17 February | July C2 domain registered, the campaign's first registration |
| 20 May | cbsnews[.]date registered |
| 5 July | First RandApp build appears on VirusTotal, served from cbsnews[.]date |
| 28 July | atlanticcouncil[.]co re-registered, last of four core domains |
| 13 August | Atlantic Council lure page stored by VirusTotal |
| 1 September | Second Atlantic Council lookalike points to the portal host |
| 22 September | Windows delivery URLs first recorded |
| 8 December | New macOS build flagged by Iru's classifier |
| 17 December | Iru publishes its report |

## How RandApp compares with other ClickFix campaigns

RandApp is not the first ClickFix campaign to reach macOS. Earlier this month we covered a [ClickFix EtherHiding campaign that added a macOS branch](/experimental/clickfix-etherhiding-campaign-macos-rtkaudioservice/). The differences say a lot about the operators' goals.

| | RandApp (Iru, Dec 2026) | ClickFix EtherHiding (Point Wild, Dec 2026) |
|---|---|---|
| Goal | Espionage, per Iru's moderate confidence | Theft: browsers, wallets, sessions |
| Lure | Targeted fake meeting and guest forms | Fake CAPTCHAs on hacked websites |
| Targets | Policy experts and former officials | Broad, opportunistic |
| macOS payload | DotNetAgent, NativeAOT .NET backdoor | LaunchAgent backdoor with blockchain C2 |
| Windows payload | umpdc.dll C++ backdoor | RtkAudioService infostealer |
| C2 lookup | Hard-coded domain plus letter-prefixed fallbacks | Address read from a Polygon contract |

The shared lesson is that the paste step is now cross-platform. Microsoft counted ClickFix-style commands on more than 1.1 million devices in early 2026, as we covered in [ClickFix attacks in 2026](/experimental/clickfix-attacks-2026-new-variants-detection/). RandApp shows a state-linked operator adopting the same trick for a handful of chosen targets.

Iru also places RandApp in a longer pattern. It cites reporting since at least 2021 on Iranian groups sending fake meeting invitations, a 2023 case that delivered a macOS backdoor, and a late-2024 case that used a clipboard prompt for delivery.

## How to detect RandApp

Iru published detection guidance mapped to MITRE ATT&CK v20 and a full indicator list. The behaviours below come from that guidance; get the hashes, domains and IP addresses from [Iru's report](https://www.iru.com/blog/randapp-iranian-espionage-campaign).

### macOS endpoint signals

- **Process chain:** curl writing to a file named app in a user's home folder, then chmod +x and execution within five minutes (T1204.004). Iru warns that ordinary install scripts look similar, so pair this with the domains.
- **Unsigned binaries:** an unsigned or ad-hoc signed Mach-O in the home folder that runs launchctl and copies itself into Application Support.
- **Files:** ~/Library/LaunchAgents/com.updatechecker.myrandapp.plist, an updatecheckerApp folder, and writes to /tmp/updatechecker.out (T1543.001).

### Network and DNS signals

- HTTPS requests to paths starting /edr/pathG/, /edr/pathC/, /edr/pathD/ or /edr/pathU/.
- A Mac sending a Windows Firefox 120 User-Agent. Iru notes the string pairs Firefox/120.0 with rv:109.0, a combination stock Firefox does not send.
- A static cookie value of xyt.
- DNS lookups for the C2 domains and their single-letter-prefixed fallbacks (T1008). Watch new registrations of the eight fallback names, as a lead rather than proof.
- Mail and web gateway hits on lure URLs, including /RandApp and the Guest-Invitation-Form path (T1566.002).

### Windows signals

- cmd or PowerShell reading files from Chrome's file system storage, and a t.ps1 file in the user profile.
- DLLs in C:\ProgramData plus DataExchangeHost.exe running from outside System32 (T1036.005).
- A per-user InprocServer32 value for the Certificate Services Client CLSID (T1546.015) and a scheduled task named "Check System Updates" (T1053.005).
- Proxy traffic to /scf/api/ paths or /vfffv/setvfied/win.

Each Windows signal on its own matches some legitimate software, Iru says, so combine them with the campaign paths before raising an alert.

### ATT&CK techniques Iru maps

| Tactic | Techniques |
|---|---|
| Initial access and execution | T1566.002, T1204.004, T1059.004, T1059.001, T1059.003 |
| Persistence | T1543.001, T1546.015, T1053.005 |
| Stealth and defense impairment | T1684.001, T1036.005, T1027, T1140, T1222.002 |
| Discovery, C2 and exfiltration | T1082, T1071.001, T1008, T1105, T1041 |
| Resource development | T1583.001, T1608.001 |

## How to protect against RandApp

In priority order:

1. **Block unsigned code in user folders.** Use an enforcing binary authorisation tool such as Santa in Lockdown mode, or an MDM execution policy, so ad-hoc signed binaries in the home folder cannot run. This is the control that breaks the macOS chain.
2. **Do not rely on Gatekeeper.** Iru notes that curl downloads carry no quarantine attribute, so Gatekeeper never checks them. Keep notarisation enforced as defence in depth only.
3. **Brief high-risk staff now.** Tell anyone who gets invited to panels, interviews or briefings that no real booking page asks them to paste a command into Terminal or the Run box. Confirm unexpected invitations through a known contact.
4. **Alert on new LaunchAgents** for high-risk users, or restrict which processes may write to the LaunchAgents folder.
5. **Restrict the Run dialog and PowerShell** for standard Windows users where the business allows it.
6. **Load the indicators.** Add the 14 domains and the URL paths to DNS and proxy blocklists. Treat the two shared hosting and parking IPs as hunting context, not block entries.
7. **Check both platforms.** Iru advises that if DotNetAgent turns up on a Mac, the same person's Windows machines should be checked for the scheduled task, the COM registration and the ProgramData files.

## What we still do not know

- **Who the operator is.** Iru names no group. The Iranian link is moderate confidence, and the Cavern Manticore connection comes from news coverage, not from Iru.
- **Whether anyone was compromised.** No victims were confirmed by 14 December, but the campaign ran for months with zero antivirus detection.
- **How targets were reached.** Iru maps the delivery to spearphishing links, but the reporting does not describe the actual emails or messages that sent people to the pages.
- **How the Windows chain loads its backdoor.** Iru could not confirm whether DataExchangeHost.exe side-loads umpdc.dll.
- **What happens next.** Iru gives only low confidence that the operator will rotate to new brands and domains, and it found the fallback names unregistered.

## The bottom line

RandApp is a small, targeted campaign, not a mass infection, and that is exactly why it matters: it went unflagged by every antivirus engine on VirusTotal while aiming at the people who advise governments. The defence is simple and cheap. No genuine meeting invite needs you to paste a command, and a Mac that blocks unsigned code in the home folder stops this chain at stage three.

## Sources

- [Iru: Iranian espionage campaign uses fake Atlantic Council and CBS News pages to stage macOS and Windows backdoors (17 December 2026)](https://www.iru.com/blog/randapp-iranian-espionage-campaign)
- [CyberScoop: Iranian espionage campaign targeting academics, former officials tracks alongside war](https://cyberscoop.com/iranian-hackers-fake-cbs-news-atlantic-council-randapp-dotnetagent/)
- [The Hacker News: Suspected Iranian Hackers Use Fake Atlantic Council and CBS News Sites to Deliver Backdoors](https://thehackernews.com/2026/12/suspected-iranian-hackers-use-fake.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
