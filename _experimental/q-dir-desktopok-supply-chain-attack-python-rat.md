---
title: "Q-Dir and DesktopOK Hacked: Official Downloads Hid a RAT"
short_title: "Q-Dir Attack"
description: "The Q-Dir DesktopOK supply chain attack swapped installers on the official SoftwareOK site for ones that drop a Python RAT, even through updates."
date: 2026-11-29
order: 75
image: /assets/images/experimental/q-dir-desktopok-supply-chain-attack-python-rat.png
image_alt: "Q-Dir DesktopOK supply chain attack: tampered official installers that install a Python remote access trojan"
tags: [Q-Dir DesktopOK supply chain attack, SoftwareOK, Python RAT, supply chain attack, Windows security, incident response]
tldr:
  - "AhnLab ASEC reported on 26 November 2026 that some Q-Dir and DesktopOK installers on the official SoftwareOK website had been replaced with tampered versions."
  - "Confirmed tampered builds: Q-Dir 12.85.0.0, 12.84.0.0 and 12.83.0.0, and DesktopOK 12.85.0.0 and 12.82.0.0. ASEC warns other versions installed or updated in the same window may also be affected."
  - "The installer runs the real, validly signed app while it downloads a Python remote access trojan with its own Python runtime and keeps it alive with a scheduled task."
  - "Uninstalling the utility does not remove the RAT. Check for the scheduled task, the DeviceSync b2 folder and traffic to 8.210.69[.]51:9876."
faq:
  - q: "Is Q-Dir safe to download now?"
    a: "ASEC says the latest version is verified safe, but only after you compare the installer's SHA-256 hash with the value on the official download page. If the hashes differ, do not run the file."
  - q: "Which Q-Dir and DesktopOK versions were tampered with?"
    a: "ASEC confirmed malicious installers for Q-Dir 12.85.0.0, 12.84.0.0 and 12.83.0.0, and DesktopOK 12.85.0.0 and 12.82.0.0. It warns that other versions installed or updated while the bad files were live may also be affected."
  - q: "Were automatic updates affected in the Q-Dir DesktopOK attack?"
    a: "Yes. ASEC says logs show malicious files were created during the update process of previously installed, legitimate copies, so update users may be affected as well as people who downloaded fresh installers."
  - q: "What does the Python RAT in the tampered installers do?"
    a: "According to ASEC it runs shell commands and Python code, uploads and downloads files, takes screenshots and collects system information. It also checks running processes against 1,206 security product names and reports matches to its server."
  - q: "Does uninstalling Q-Dir or DesktopOK remove the malware?"
    a: "No. The RAT lives in its own folder with its own Python runtime and starts from a scheduled task, so removing the utility leaves it in place. You need to hunt for and remove the task and files, or rebuild the machine."
  - q: "Who was behind the SoftwareOK supply chain attack?"
    a: "Nobody has been publicly identified. ASEC notes Chinese-language comments in the Python code and its security product list, which suggests a Chinese-speaking developer, but it makes no attribution."
  - q: "How were the official SoftwareOK installers replaced?"
    a: "That is still unknown. ASEC says the cause and path of the replacement have not been identified, and no statement from SoftwareOK appeared in the sources reviewed for this article."
  - q: "How do I check if my PC is infected?"
    a: "Look for a scheduled task named \\UPnp\\MicrosoftEdge_dcntel, a folder at C:\\ProgramData\\Microsoft\\DeviceSync\\b2 or C:\\ProgramData\\DeviceSync\\b2 containing a py39 directory, and network connections to 8.210.69[.]51 on port 9876 or to mail.c1a2[.]top."
---

People who downloaded Q-Dir or DesktopOK from the developer's own website this month may have installed a remote access trojan, and the program they wanted opened normally the whole time. The app inside the installer was the real one, with a valid signature from its developer.

In short: the Q-Dir DesktopOK supply chain attack replaced some official installers on SoftwareOK's site with versions that also download a Python remote access trojan (RAT), and AhnLab's ASEC team says the bad files also reached users through the update process. If you run either utility, check the installer hash and hunt for the RAT's scheduled task, because uninstalling the app does not remove it.

* TOC
{:toc}

## What are Q-Dir and DesktopOK?

Q-Dir and DesktopOK are free Windows utilities from SoftwareOK, the site of developer Nenad Hrg. Q-Dir is a file manager that shows up to four folder panes at once. DesktopOK saves and restores the positions of desktop icons. The same developer also publishes tools such as WinScan2PDF, which ASEC mentions in its report.

These are small, long-running freeware tools. They tend to be installed by power users, IT staff and administrators, which is exactly the population whose machines are worth the most to an attacker.

## What happened in the Q-Dir DesktopOK supply chain attack?

A supply chain attack is one where the attacker compromises software at its source or distribution point, so victims receive malware from a channel they trust. Here the trusted channel was the official SoftwareOK download page.

ASEC published its analysis on 26 November 2026. It says it noticed that the SHA-256 hashes of some downloaded installers did not match the hashes printed on SoftwareOK's own download pages, and that the files contained code to download and run extra components that had nothing to do with the real program.

### Which versions were confirmed tampered?

| Product | Confirmed tampered versions |
|---------|-----------------------------|
| Q-Dir | 12.85.0.0, 12.84.0.0, 12.83.0.0 |
| DesktopOK | 12.85.0.0, 12.82.0.0 |

ASEC is explicit that this list may not be complete. Any version that was installed or updated while the malicious files were being distributed may also be affected. No source gives a start or end date for that window, or a count of downloads or victims.

### Were updates affected too?

Yes, according to ASEC. It says logs show malicious files being generated during the update process of copies of Q-Dir and DesktopOK that had originally been installed from clean files. Seoul Economic Daily reported the same point from AhnLab's disclosure.

The sources do not explain the update mechanism in detail. Cyber Press stresses that ASEC did not determine how the legitimate installers were replaced. So it is not yet clear whether an in-app updater was abused or whether users who chose to update simply fetched a tampered installer from the same compromised page.

<figure>
  <img src="/assets/images/experimental/q-dir-desktopok-supply-chain-attack-python-rat-key-numbers.svg" alt="Four headline numbers from ASEC's analysis of the tampered SoftwareOK installers." width="1200" height="675" loading="lazy">
  <figcaption>Five builds are confirmed, but ASEC warns the real exposure window may be wider. Data: AhnLab ASEC.</figcaption>
</figure>

## How does the tampered installer work?

The design goal is simple: give the user exactly what they expected, and do the real work in the background. ASEC's report lays out the chain in six steps.

### Step 1: a real, signed app as cover

The tampered installer carries the genuine Q-Dir or DesktopOK executable as an embedded resource. ASEC says that inner file matches the published hash and carries a valid digital signature from Nenad Hrg. The installer writes it to `C:\Users\Public\` and launches it, so the user sees the normal program open.

This is the detail that defeats a quick check. If you right-click the running program and look at its signature, it is genuine. The outer installer is what was modified, and its hash is what does not match.

### Step 2: two downloads

While the app runs, the installer fetches two files from `mail.c1a2[.]top`:

- `7zr.exe`, the legitimate command-line extractor from 7-Zip
- `dsv2_py39_agent.7z`, an archive holding a Python runtime and the RAT

Using a legitimate extraction tool is a common way to avoid shipping suspicious unpacking code in the first stage.

### Step 3: a self-contained Python RAT

The archive is unpacked to `C:\ProgramData\Microsoft\DeviceSync\b2`, or to `C:\ProgramData\DeviceSync\b2` if the first path is not available. Because the archive brings its own Python, the RAT runs on machines where Python was never installed. The folder name `py39` hints at Python 3.9, though ASEC does not state the version.

### Step 4: persistence through a scheduled task

Persistence means the malware's way of surviving a reboot. Here it is a Windows scheduled task named `\UPnp\MicrosoftEdge_dcntel`, which runs `pythonw.exe` from the `py39` folder against the script `py39\agent\py_client_dsv2.py`. `pythonw.exe` runs Python without a console window, so nothing visible appears.

### Step 5: command and control

The RAT then connects to its command and control (C2) server at `8.210.69[.]51` on port `9876` and waits for orders.

<figure>
  <img src="/assets/images/experimental/q-dir-desktopok-supply-chain-attack-python-rat-infection-chain.svg" alt="Six-step chain from a tampered SoftwareOK installer to a Python RAT talking to its server." width="1200" height="675" loading="lazy">
  <figcaption>The user only ever sees step two: the real app opening normally. Data: AhnLab ASEC.</figcaption>
</figure>

## What can the Python RAT do?

ASEC lists five confirmed capabilities:

1. Run shell commands
2. Run arbitrary Python code
3. Upload and download files
4. Capture screenshots
5. Collect operating system and system information

Running arbitrary Python means the operator can add any capability later, so the practical answer is "anything the logged-in user can do".

### The security product census

The RAT also collects the list of running processes and compares it with an internal list of 1,206 process names tied to security products, then sends any matches to the server. ASEC says the list covers Korean products such as AhnLab V3, ALYac, nProtect, ViRobot and VirusChaser, plus international names including CrowdStrike Falcon, SentinelOne, Symantec, McAfee, ESET, Kaspersky, Sophos, Elastic and others.

That census tells the operator which machines are well defended before they decide what to do next. It is reconnaissance, not an evasion technique by itself.

## Who is behind it?

Nobody has been named. ASEC observed Chinese-language comments in the Python code and in the security product list, which it says suggests a Chinese-speaking developer or actor. It does not attribute the campaign to any known group, and Cyber Press also notes that language clues are not attribution.

No source reviewed for this article quotes a statement from SoftwareOK or Nenad Hrg. When this article was written, the SoftwareOK homepage showed no incident notice and listed Q-Dir 12.85 (posted 21 November 2026) and DesktopOK 12.88 (posted 26 November 2026) as the latest releases.

<figure>
  <img src="/assets/images/experimental/q-dir-desktopok-supply-chain-attack-python-rat-timeline.svg" alt="Timeline from the Q-Dir 12.85 listing to ASEC's report and press coverage in November 2026." width="1200" height="675" loading="lazy">
  <figcaption>Q-Dir 12.85, one of the tampered builds, was listed only five days before ASEC's report. Data: SoftwareOK site, AhnLab ASEC, Cyber Press, Seoul Economic Daily.</figcaption>
</figure>

## Who is affected and how do you check exposure?

Anyone who downloaded, installed or updated Q-Dir or DesktopOK from SoftwareOK during the distribution window is potentially exposed. Because the window is not defined and updates were involved, version number alone does not prove a copy is clean. Cyber Press makes the same point.

### Quick exposure check

1. Search your software inventory or EDR for Q-Dir and DesktopOK installs, especially versions 12.82 to 12.85.
2. If you still have the installer, compute its SHA-256 (for example with `Get-FileHash` in PowerShell) and compare it with the hash on SoftwareOK's download page and with ASEC's indicator list.
3. On each machine with either tool, check for the scheduled task and folders listed below, whatever the version.

For an organisation, the more useful question is whether any Windows host has the RAT's artefacts at all. That query is cheap and does not depend on knowing which installer someone ran.

## How do you detect the Q-Dir and DesktopOK RAT?

ASEC's report does not publish MITRE ATT&CK mappings, so the techniques below are this article's own mapping of the behaviour ASEC describes. MITRE ATT&CK is a public catalogue of attacker techniques that defenders use to describe and search for behaviour.

| Behaviour (per ASEC) | Where to look | ATT&CK (author's mapping) |
|----------------------|---------------|----------------------------|
| Tampered official installer | Software inventory, hash checks | T1195.002 Compromise Software Supply Chain |
| Installer downloads 7zr.exe and a .7z archive | Proxy and DNS logs for mail.c1a2[.]top | T1105 Ingress Tool Transfer |
| Scheduled task \UPnp\MicrosoftEdge_dcntel | Event ID 4698, Task Scheduler logs, Sysmon | T1053.005 Scheduled Task |
| pythonw.exe running from ProgramData | EDR process telemetry, Sysmon Event ID 1 | T1059.006 Python |
| Process list compared with security tools | EDR process enumeration | T1518.001 Security Software Discovery |
| Outbound connection to 8.210.69[.]51:9876 | Firewall, NetFlow, Sysmon Event ID 3 | T1571 Non-Standard Port |

### High-signal hunts

- **Python where it does not belong.** A `pythonw.exe` under `C:\ProgramData\...\DeviceSync\b2\py39\` is not something a legitimate Microsoft component creates. Any Python interpreter running from ProgramData on an office PC is worth a look.
- **A task that hides behind a familiar name.** The task name borrows "MicrosoftEdge" and the "UPnp" folder to blend in. Hunt for scheduled tasks whose action points to a Python interpreter.
- **A non-standard port.** Outbound TCP to port 9876 from workstations is rare in most networks, so a simple firewall query will surface it.
- **7zr.exe from an unusual parent.** The 7-Zip command-line binary being downloaded and launched by a desktop utility's installer is odd behaviour.

ASEC's post lists the malicious installer hashes, including one MD5 and several SHA-256 values. Use the original report for the full list rather than copies.

## What should defenders do now?

<figure>
  <img src="/assets/images/experimental/q-dir-desktopok-supply-chain-attack-python-rat-response-steps.svg" alt="Five response steps for a PC that ran a tampered Q-Dir or DesktopOK installer." width="1200" height="675" loading="lazy">
  <figcaption>Removing the app is the last step, not the first, because the RAT outlives it. Based on AhnLab ASEC guidance.</figcaption>
</figure>

Prioritised actions, based on ASEC's guidance and the indicators above:

1. **Block the infrastructure.** Block `mail.c1a2[.]top` and `8.210.69[.]51` at the proxy, DNS and firewall layers, and alert on any past hits.
2. **Hunt across the fleet.** Search every Windows host for the scheduled task, the DeviceSync `b2` folders and `py_client_dsv2.py`, not only hosts with the utilities installed today.
3. **Isolate confirmed hosts.** ASEC advises isolating infected systems and checking whether other malware was run or data was taken. Treat the operator as having had full user-level access, including saved browser sessions and files.
4. **Clean or rebuild.** Remove the task and folders, update antivirus signatures and run a full scan. For machines with sensitive access, rebuilding is safer than cleaning.
5. **Reset credentials used on those hosts.** The RAT could take screenshots and files, so rotate passwords and tokens that were typed or stored there.
6. **Reinstall only verified builds.** Uninstall the utility, download the latest version and compare its SHA-256 with the official page before running it.
7. **Tighten freeware intake.** Route small utilities through an internal software repository where hashes are checked once, instead of letting each user download from vendor sites.

ASEC also has advice for developers and distributors: enforce code signing and hash verification from build to delivery, and monitor download files and requests for unexpected changes.

## How does this compare with earlier software supply chain attacks?

The SoftwareOK case fits a familiar pattern: trusted Windows software, a real signature somewhere in the chain, and a second stage that does the damage. The details differ in useful ways.

| Incident | What was compromised | Scale reported | Key lesson |
|----------|----------------------|----------------|------------|
| SoftwareOK, Nov 2026 | Official Q-Dir and DesktopOK installers, plus updates | 5 builds confirmed, no victim count | A signed inner app does not prove a clean installer |
| Notepad++, 2025 | Update traffic redirected via the former hosting provider | Selective, targeted users only | Updaters must verify signatures themselves |
| 3CX, 2023 | 3CXDesktopApp, via an earlier hack of a Trading Technologies app | Not given in the sources used | One supply chain attack can seed the next |
| CCleaner, 2017 | CCleaner 5.33 shipped with the Floxif trojan | About 2.27 million machines, 40 got a second stage | Mass delivery, narrow targeting |

### The closest parallel: Notepad++

The Notepad++ project said in February 2026 that update traffic for some users had been intercepted and redirected to attacker-controlled update manifests after its former shared hosting provider was compromised. It put the compromise between June and 2 December 2025, and said Notepad++ code itself was not hacked. Its fix was to make the WinGup updater verify the certificate and signature of downloaded installers and to sign the update XML.

That fix speaks directly to the SoftwareOK case. A hash printed on the same website that serves the file only helps if the attacker cannot change both, and if users actually check. Signature checks built into the updater and the installer remove the human step.

### Scale versus targeting

CCleaner showed that a supply chain compromise can reach millions of machines while the attacker only cares about a few dozen. Wikipedia reports that 40 infected machines received a second stage aimed at technology companies. We do not know yet whether the SoftwareOK operator was spraying or selecting, but the security product census suggests they were sorting victims.

For more on poisoned distribution channels, see how the [WPPConnect supply chain attack shipped a stealer with valid provenance](/experimental/wppconnect-supply-chain-attack-whatsapp-session-stealer/) and how the [Optimizely supply chain attack hit 178 brands in 19 hours](/experimental/optimjack-optimizely-supply-chain-attack/). The pattern of trojanised developer tooling also shows up in [TrojanPony's fake AI coding skills](/experimental/trojanpony-fake-ai-coding-skills-malware/).

## What is still unknown?

- **How the site was compromised.** ASEC says the cause and path of the replacement are unidentified. A hosting compromise, a stolen account and a build system breach would all lead to different fixes.
- **The distribution window.** No source gives start or end dates. Q-Dir 12.85 was listed on 21 November, which suggests the window reached at least that recent, but older builds were also hit.
- **The update mechanism.** Sources agree malicious files appeared during updates, but not on exactly how.
- **Victim numbers.** No download, install or infection counts have been published.
- **Who is responsible.** Only a language clue exists, and ASEC does not treat it as attribution.
- **The developer's response.** No public statement from SoftwareOK appeared in the sources reviewed, and the homepage showed no notice at the time of writing.
- **Disclosure date.** ASEC's post is dated 26 November. Seoul Economic Daily reported that AhnLab disclosed the case on 27 November, likely reflecting local press timing.

## The bottom line

The Q-Dir DesktopOK supply chain attack is a clean example of why "download from the official site" is not a complete security control: the official site served the trojan, and the app it launched carried a real signature. Anyone who installed or updated either tool recently should hunt for the `\UPnp\MicrosoftEdge_dcntel` task and the DeviceSync `b2` folder, because the RAT stays after the utility is gone.

## Sources

- [AhnLab ASEC: Software Supply Chain Attack via the Official SoftwareOK Website](https://asec.ahnlab.com/en/96827/)
- [Cyber Press: Malicious Q-Dir and DesktopOK Updates Could Give Hackers Remote Control of Windows PCs](https://cyberpress.org/q-dir-desktopok-updates-weaponized/)
- [Seoul Economic Daily: Malware Found in Downloads From Official Q-Dir, DesktopOK Site](https://en.sedaily.com/business/2026/11/28/malware-found-in-downloads-from-official-q-dir-desktopok)
- [Cryptika: Hackers Turn Trusted Windows Software Downloads Into Tools for Secretly Controlling PCs](https://www.cryptika.com/hackers-turn-trusted-windows-software-downloads-into-tools-for-secretly-controlling-pcs/)
- [SoftwareOK homepage](https://www.softwareok.com/)
- [Notepad++: Hijacked by State-Sponsored Hackers](https://notepad-plus-plus.org/news/hijacked-incident-info-update/)
- [Notepad++: Important Clarification on the Security Incident](https://notepad-plus-plus.org/news/clarification-security-incident/)
- [Wikipedia: CCleaner](https://en.wikipedia.org/wiki/CCleaner)
- [Wikipedia: 3CX](https://en.wikipedia.org/wiki/3CX)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
