---
title: "Fake GitHub Repos: 942 Windows App Lures in 11 Days"
short_title: "Fake GitHub Repos"
description: "Fake GitHub repos posing as Zoom, ChatGPT and Bitdefender came back in two new waves. The ClickFix chain drops an infostealer that blinds Defender."
date: 2026-12-08
order: 339
image: /assets/images/experimental/fake-github-repos-windows-apps-clickfix.png
image_alt: "Fake GitHub repos impersonating Windows apps lead to a ClickFix infostealer"
tags: [fake GitHub repos, ClickFix, infostealer, GitHub Pages, malware, threat intelligence, Windows]
tldr:
  - "On 22 November 2026, 214 GitHub accounts were created in 39 minutes. Two days later they published 215 repos named after Windows software such as Zoom, ChatGPT, Docker Desktop and Bitdefender, with no real code inside."
  - "GitHub removed 213 of those repos by 28 November, but the researcher who found them, MAT Armel of Upstar, reported on 7 December that 267 more appeared on 28 November and 460 more between 2 and 4 December."
  - "BleepingComputer's 7 December analysis found the ClickFix lure runs PowerShell that installs cmmd.exe, an infostealer that tries to exclude the C: drive from Microsoft Defender, screenshots the desktop and wipes its tracks."
  - "Anyone who pasted a command from one of these pages should treat the PC as compromised: scan or rebuild it, reset passwords from a clean device and revoke active sessions."
faq:
  - q: "Are the fake Windows app repos on GitHub still active?"
    a: "Yes, as of 7 December 2026. The researcher reported that about 260 repos from the later waves were still online that evening, even though GitHub had removed the first 213 and the 460-repo third wave."
  - q: "Which apps do the fake GitHub repos impersonate?"
    a: "BleepingComputer lists ChatGPT, Zoom, WhatsApp Business, Adobe Premiere Pro, AutoCAD, GitHub Desktop, Docker Desktop, VMware Workstation, Epic Games Launcher, ASUS Armoury Crate, OpenVPN Connect and security tools such as Bitdefender, Avast, Kaspersky, Proton VPN, Bitwarden and LastPass. The researcher also names Rancher Desktop, Slack Enterprise, Webroot and Avid Media Composer."
  - q: "What malware do the fake GitHub repos install?"
    a: "BleepingComputer found a payload saved as cmmd.exe and labelled Nexxus System Utilities, which VirusTotal flags as an infostealer. It talks to a server with a Russian-language panel called Nox; BleepingComputer could not confirm a link to NOX Stealer."
  - q: "What is a ClickFix attack?"
    a: "ClickFix is a lure that convinces you to copy a command from a web page and paste it into the Windows Run dialog, a terminal or PowerShell yourself. Because you run it, no exploit or download prompt is needed."
  - q: "How can I tell if a GitHub repository is fake?"
    a: "Warning signs from this campaign: a famous product name on an account created days ago, a README with one big button and no code, hundreds of stars but no forks or watchers, and a github.io page that asks you to paste a command."
  - q: "What should I do if I ran the command from a fake GitHub page?"
    a: "Assume the device is compromised. Disconnect it, run a full scan or rebuild it, check for Defender exclusions, reset passwords from a different clean device and sign out all active sessions for important accounts."
  - q: "Which domains are linked to the fake GitHub repos campaign?"
    a: "The published indicators are file-installer[.]cc, which served the PowerShell script and received screenshots, and windows-installer[.]pro, which the researcher saw in other repos of the same network."
---

Someone created 214 GitHub accounts in 39 minutes, gave each one a repository named after a well-known Windows app, and bought those repositories a few hundred stars each. When GitHub deleted them, the operators came back twice more, and by 4 December the network had published 942 fake software repos.

In short: the fake GitHub repos campaign impersonates Windows software such as Zoom, ChatGPT, Docker Desktop and Bitdefender, sends visitors to a GitHub Pages site, and uses a ClickFix lure to make them paste a PowerShell command that installs an infostealer. Researcher MAT Armel, who runs the GitHub ranking site Upstar, first described it on 30 November 2026; this article covers the new development published on 7 December, when Armel reported two further waves and BleepingComputer published the first analysis of the payload.

This article walks through the timeline, the infection chain, the red flags, and what defenders should hunt for.

* TOC
{:toc}

## What is the fake GitHub repos campaign?

It is a malware distribution campaign that abuses GitHub's reputation rather than any GitHub vulnerability. The repos contain no software. Each one holds a README with a single download or "Open reference page" button, and that button leads to a page on the same account's GitHub Pages site (an address ending in github.io).

The page then runs a ClickFix lure. ClickFix is a social engineering trick in which a web page copies a command to your clipboard and tells you to paste it into the Windows Run dialog, Command Prompt or PowerShell. The victim executes the malware by hand, so there is no download warning and no exploit.

Two sources document the campaign:

| Source | Date | What it adds |
|---|---|---|
| MAT Armel, dev.to report | 30 Nov 2026, updated 7 Dec | Account and repo timeline, star patterns, detection method, second and third waves |
| BleepingComputer, Lawrence Abrams | 7 Dec 2026 | Analysis of the PowerShell script and the cmmd.exe payload, list of impersonated apps |

Armel read the lure pages as text and did not run the command, so his report says the payload was unknown. The payload details in this article come from BleepingComputer's analysis.

### Why this matters now

Developers and IT staff often treat a GitHub link as safer than a random download site. Many free tools really do ship through GitHub releases, so a repo named "Docker Desktop for Windows 10/11" with 300 stars does not look strange at a glance. The campaign also targets security products: people searching for Bitdefender, Kaspersky, Bitwarden or Proton VPN are trying to protect themselves.

## Timeline: from 214 accounts to 942 repos

The timeline below combines Armel's table (times in UTC) and BleepingComputer's account.

<figure>
  <img src="/assets/images/experimental/fake-github-repos-windows-apps-clickfix-timeline.svg" alt="Timeline of the fake GitHub repos campaign from 22 November to 7 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Each takedown was followed by a new batch of accounts within days. Data: MAT Armel (Upstar), BleepingComputer.</figcaption>
</figure>

### Wave 1: 22 to 28 November

- **22 November, 16:12 to 16:51 UTC:** 214 accounts were created in two bursts, one of 41 and one of 173.
- **24 November, 09:39 to 12:45 UTC:** those accounts published 215 repos, each named after a known product "for Windows 10/11".
- **24 to 26 November:** stars arrived in near-identical daily batches.
- **25 to 28 November:** Upstar's classifier blocked 57 of the 58 repos that reached its rankings.
- **28 November:** 213 of the 215 repos returned 404 on GitHub. BleepingComputer describes this as GitHub removing them within four days.
- **1 December:** GitHub Trust and Safety confirmed the violations on the last two accounts Armel reported.

### Waves 2 and 3: 27 November to 7 December

Armel's 7 December update describes a second wave: 267 repos created on 28 November from accounts registered on 27 and 28 November. BleepingComputer gives a slightly different framing, about 270 accounts created in two batches on those dates, with 267 repos still online when Armel checked.

A third batch of 460 repos appeared between 2 and 4 December, from accounts created on 1 December. Armel did not read those before GitHub removed them on 7 December. That evening, he counted 260 repos from the later waves still online.

<figure>
  <img src="/assets/images/experimental/fake-github-repos-windows-apps-clickfix-waves.svg" alt="Bar chart comparing the 215, 267 and 460 fake repos per wave and 260 still online" width="1200" height="675" loading="lazy">
  <figcaption>Each wave was larger than the last, and about 260 lure repos were still reachable on 7 December. Data: MAT Armel (Upstar).</figcaption>
</figure>

Added up, 215 + 267 + 460 gives 942 repos in 11 days, counting only what one researcher saw.

## Which apps do the fake GitHub repos impersonate?

The names are chosen for search traffic. BleepingComputer lists:

- **Everyday and creative tools:** ChatGPT, Zoom, WhatsApp Business, Adobe Premiere Pro, AutoCAD, Epic Games Launcher.
- **Developer and IT tools:** GitHub Desktop, Docker Desktop, VMware Workstation, OpenVPN Connect, ASUS Armoury Crate.
- **Security products:** Bitdefender, Avast, Kaspersky, Proton VPN, Bitwarden, LastPass.

Armel adds Rancher Desktop, Slack Enterprise, Webroot and Avid Media Composer. In the first wave, 143 repos carried the topic tag "windows", 134 "desktop-app" and 116 "software", and 33 used piracy-style tags such as "photoshop-crack-2026". That last group targets people looking for cracked software, who are already primed to run unusual installers.

## How does the infection chain work?

BleepingComputer examined two repos, one posing as ASUS Armoury Crate and one as OpenVPN Connect. Each had more than 300 stars but no forks or watchers. The fake download pages claimed the software came from a trusted publisher and was "verified by GitHub", which is not something GitHub does for downloads like this.

<figure>
  <img src="/assets/images/experimental/fake-github-repos-windows-apps-clickfix-infection-chain.svg" alt="Eight-step infection chain from a star-inflated GitHub repo to the cmmd.exe infostealer" width="1200" height="675" loading="lazy">
  <figcaption>The user runs every step themselves, which is why no browser download warning appears. Data: BleepingComputer.</figcaption>
</figure>

### Step by step, at a conceptual level

1. **The repo.** A star-inflated repository with a famous app name and a download button, but no code, no releases and no forks.
2. **The GitHub Pages site.** The button opens a page on the account's github.io site instead of a file.
3. **The ClickFix lure.** The page has already placed a command on the clipboard and tells the visitor to open Run (Win+R) or PowerShell, paste it and press Enter, claiming the latest version installs itself.
4. **The PowerShell script.** The command fetches a script from file-installer[.]cc.
5. **Cloaking.** If the request looks like it comes from Chrome, the server returns a harmless "Windows component check" that reports no issues. Only a request with a Windows PowerShell user agent gets the malicious script. A researcher who opens the URL in a browser sees nothing wrong.
6. **The payload.** The script downloads a Base64-encoded executable, decodes it, saves it as cmmd.exe and launches it. Base64 is a way of writing binary data as plain text, often used to slip files past simple filters.
7. **Defence evasion.** If it runs with administrator rights, the malware tries to disable SmartScreen and to exclude the entire C: drive from Microsoft Defender scanning.
8. **Collection and cleanup.** It takes a desktop screenshot, uploads it to file-installer[.]cc, shows a fake diagnostic scan, then tries to clear the clipboard and the PowerShell command history.

## What malware does it install?

The executable's file properties name it "Nexxus System Utilities", and VirusTotal detections classify it as an infostealer, malware that collects saved passwords, cookies and other data. BleepingComputer reports that it communicates with a command-and-control server whose panel is in Russian and named "Nox".

### Is it NOX Stealer?

Possibly, but not confirmed. BleepingComputer said it could not confirm a link to NOX Stealer, which VirusTotal described in an 8 October 2026 blog post. In that post, VirusTotal found a NOX Stealer operator panel whose own description called it a lightweight C++ infostealer with automated worm features, and watched the same panel rename itself to "BOMBAY Stealer" while the post was being written.

A panel name alone is weak evidence. Treat the Nox connection as a lead, not an attribution. No source names the group behind the campaign.

## Who is affected and how do you check exposure?

Anyone who searched for one of the impersonated apps, landed on a fake repo and ran the pasted command. The lure targets Windows users only. Developers, IT administrators and people looking for cracked software are the most likely visitors, given the app names and tags.

To check whether your organisation was exposed:

- **Proxy and DNS logs:** look for requests to file-installer[.]cc and windows-installer[.]pro, and for visits to unfamiliar github.io subdomains shortly before a PowerShell process started.
- **Endpoints:** search for a file named cmmd.exe, or any executable whose file description is Nexxus System Utilities.
- **Defender configuration:** list exclusions and look for a path exclusion covering C:\ or the whole system drive.
- **RunMRU registry key:** the Windows Run dialog keeps a history of typed commands. Entries containing PowerShell and a web address point to a ClickFix victim, unless the history was cleared.

## How do you detect the fake GitHub repos campaign?

Detection works best on behaviour, because the operators rotate accounts, repo names and probably domains.

### Behaviours to alert on

| Behaviour | Where to look | Why it matters |
|---|---|---|
| explorer.exe spawning powershell.exe or cmd.exe with a URL in the command line | EDR process telemetry, Sysmon event ID 1 | Classic sign of a command pasted into the Run dialog |
| PowerShell downloading content and writing an .exe to disk | PowerShell script block logging (event ID 4104), EDR file events | The dropper decodes Base64 into cmmd.exe |
| New Defender exclusion for a whole drive | Defender operational log (event ID 5007), registry changes | Blinds Defender to everything on C: |
| SmartScreen turned off | Registry and policy change logs | Removes warnings for later downloads |
| PowerShell history file deleted or emptied | File integrity monitoring on ConsoleHost_history.txt | Anti-forensics after execution |
| Screenshot upload to a new domain | Proxy logs, data loss prevention | Early collection step |

### MITRE ATT&CK mapping

The sources do not publish an ATT&CK mapping. The list below is this article's own mapping of the behaviour BleepingComputer describes:

- T1204.004, User Execution: Malicious Copy and Paste (the ClickFix lure)
- T1059.001, Command and Scripting Interpreter: PowerShell
- T1027, Obfuscated Files or Information (Base64 payload)
- T1562.001, Impair Defenses: Disable or Modify Tools (Defender exclusion, SmartScreen)
- T1113, Screen Capture
- T1070.003, Indicator Removal: Clear Command History

### How the researcher spotted it

Armel's method is useful for anyone who monitors GitHub. Each account alone looked like an empty new profile with a median of zero followers. What gave the network away was coordination: accounts created in tight bursts, repos published together, and stars arriving in near-identical batches of roughly 75 to 109 per repo on the first day.

<figure>
  <img src="/assets/images/experimental/fake-github-repos-windows-apps-clickfix-red-flags.svg" alt="Four headline figures showing the red flags of the first wave of fake repos" width="1200" height="675" loading="lazy">
  <figcaption>No single repo looked dangerous; the pattern across 214 accounts did. Data: MAT Armel (Upstar).</figcaption>
</figure>

Armel says a replay of his account-creation check would have flagged all 215 repos on the day they went up. Across Upstar's data, repos from burst-created accounts were approved 1% of the time, against 18% for accounts created on their own.

## What should defenders do?

1. **Treat anyone who ran the command as compromised.** BleepingComputer's advice is a full malware scan, password resets from a clean device and revoking active sessions. Where the malware had admin rights, rebuilding the machine is safer than cleaning it.
2. **Block the known indicators** file-installer[.]cc and windows-installer[.]pro at the proxy and DNS layer, and hunt for past connections to them.
3. **Alert on Defender exclusion changes.** A drive-wide exclusion is almost never legitimate.
4. **Restrict the Run dialog and PowerShell for regular users** where the business allows, for example with Group Policy and PowerShell Constrained Language Mode, and turn on script block logging.
5. **Publish an internal software catalogue** so staff do not search GitHub for installers of commercial products. Zoom, Bitdefender and ChatGPT do not distribute Windows installers through random GitHub accounts.
6. **Teach one rule:** no legitimate download page asks you to paste a command into Run or a terminal. Earlier coverage of [new ClickFix variants in 2026](/experimental/clickfix-attacks-2026-new-variants-detection/) shows how often this lure changes its story while the request stays the same.

## How does it compare with other GitHub malware campaigns?

GitHub has become a regular lure host in 2026. The cases below share the abuse of GitHub's trust but differ in method.

| Campaign | Scale reported | Lure | Payload |
|---|---|---|---|
| Fake Windows app repos (this article) | 942 repos in 11 days | Famous app names, GitHub Pages, ClickFix | cmmd.exe infostealer, Nox panel |
| [Fake GTA 6 PC port](/experimental/fake-gta-6-pc-port-github-kytyps5-cobalt-strike/) | 59 accounts, 124 repos | Fake emulator download | Cobalt Strike Beacon |
| [MIOU fake MCP servers](/experimental/miou-fake-mcp-servers-910-github-repos/) | 910 live repos | Fake AI assistant components | Credential theft, clipboard hijack |
| [PolinRider](/experimental/polinrider-github-repositories-poisoned-north-korea/) | 7,609 repos | Rewritten commits in real developers' repos | Blockchain-controlled loader |

The fake Windows app network is the crudest of the four: no code, no poisoned dependency, no compromised accounts. It relies on volume, bought stars and the speed of account creation, and it wins as long as new repos appear faster than old ones are removed.

## What it is not

It is not a GitHub breach. No GitHub systems were compromised and no legitimate projects were altered. GitHub removed reported repos within days, but takedowns are reactive and the operators simply registered new accounts.

It is also not a sophisticated operation. The payload does not use a zero-day; it depends entirely on the victim pasting a command, and on administrator rights for its most damaging step. Users who work without local admin rights limit the Defender and SmartScreen changes.

## Open questions

- **Who runs it?** No source names an actor. The Russian-language Nox panel is the only hint, and BleepingComputer could not tie it to NOX Stealer.
- **What exactly does cmmd.exe steal?** BleepingComputer describes the screenshot and evasion steps, but neither source lists the data types the stealer exfiltrates.
- **How many victims?** No one has published infection numbers.
- **How big is the network really?** The 942 figure counts only what Upstar saw. Armel's wider data shows 1,970 of the 6,023 repos Upstar had blocked were still online on 28 November, about one in three.
- **Who sold the stars?** The identical star batches suggest a paid service, but the sources do not identify one.

## The bottom line

The fake GitHub repos campaign turned 214 throwaway accounts and a few hundred bought stars per repo into a distribution network for an infostealer, and it survived takedowns by publishing 727 more repos in two new waves. The defence is simple to state: no real download page asks you to paste a command into Run, and a drive-wide Defender exclusion should always trigger an alert.

## Sources

- [214 GitHub accounts, 39 minutes, 215 fake Windows apps](https://dev.to/alone225/214-github-accounts-39-minutes-215-fake-windows-apps-2dl4) - MAT Armel, dev.to, 30 November 2026, updated 7 December 2026
- [Hackers flood GitHub with fake Windows apps to spread infostealers](https://www.bleepingcomputer.com/news/security/hackers-flood-github-with-fake-windows-apps-in-clickfix-attacks/) - BleepingComputer, 7 December 2026
- [Internet Scanning in VirusTotal: hunting infrastructure by what it exposes](http://blog.virustotal.com/2026/10/internet-scanning-in-vt.html) - VirusTotal blog, 8 October 2026
- [214 GitHub accounts published fake Windows apps for a ClickFix campaign](https://zerohour.day/item/675fa4e5dcbf47100742aec0b04d377de9ab1dd7) - ZeroHour summary of GBHackers coverage, 8 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
