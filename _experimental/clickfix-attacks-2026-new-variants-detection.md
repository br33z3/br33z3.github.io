---
title: "ClickFix Attacks in 2026: 1.1M Devices, 6 New Tricks"
short_title: "ClickFix Attacks 2026"
description: "ClickFix attacks hit 1.1 million devices in three months of 2026, Microsoft says. The six new tricks attackers added, and how to detect and stop them."
date: 2026-12-01
order: 176
image: /assets/images/experimental/clickfix-attacks-2026-new-variants-detection.png
image_alt: "ClickFix attacks in 2026: fake CAPTCHA lures, new variants and how defenders detect them"
tags: [ClickFix attacks, social engineering, initial access, FileFix, threat detection, Windows security, red team tradecraft]
tldr:
  - "Microsoft's 2026 Digital Defense Report says Defender saw ClickFix-style pasted commands run on more than 1.1 million unique devices between February and early May 2026, roughly an 8x rise."
  - "ClickFix has moved past the clipboard-and-Run-box trick: 2026 variants use File Explorer (FileFix), rundll32 over WebDAV, browser crashes, cached payloads and fake progress bars."
  - "Huntress documented ClickFix intrusions that reached domain controllers through PsExec, SMBExec and native Windows admin tools, so a single paste can become a network incident."
  - "Defenders should watch for shells spawned by browsers or Explorer, RunMRU entries, rundll32 loading over WebDAV and new Defender exclusions, and restrict the Run dialog for standard users."
faq:
  - q: "What is a ClickFix attack?"
    a: "ClickFix is a social engineering technique in which a web page shows a fake CAPTCHA, error or verification step and tells the visitor to paste and run a command. The user runs the attacker's code themselves, which sidesteps many file and exploit based defences."
  - q: "How common are ClickFix attacks in 2026?"
    a: "Microsoft says Defender observed ClickFix-style pasted command execution on more than 1.1 million unique devices between February and early May 2026, and that malicious copy and paste accounted for 12.8% of intrusions in its Defender Experts data this year."
  - q: "What is the MITRE ATT&CK technique for ClickFix?"
    a: "MITRE tracks it as T1204.004, User Execution: Malicious Copy and Paste. The pasted commands usually also map to T1059.001 PowerShell or, in some variants, T1218.011 Rundll32."
  - q: "What is FileFix?"
    a: "FileFix is a ClickFix variant that tells the user to paste the command into the Windows File Explorer address bar instead of the Run dialog or a terminal. Microsoft says it reaches less cautious users and bypasses controls that only watch PowerShell and the Run box."
  - q: "What is CrashFix?"
    a: "CrashFix is a variant Microsoft described in February 2026. A malicious browser extension posing as an ad blocker crashes the browser, then shows a fake warning that tells the user to run a command, which led to a Python remote access trojan Microsoft calls ModeloRAT."
  - q: "How do I detect ClickFix attacks?"
    a: "Alert when a browser or explorer.exe spawns cmd, PowerShell, mshta or rundll32, review new RunMRU registry entries, and watch for rundll32 making HTTP connections through the WebDAV client. Also alert on Microsoft Defender exclusions your management tools did not create."
  - q: "Does disabling the Windows Run dialog stop ClickFix?"
    a: "It helps and Flare recommends it for standard users, but it is not enough on its own. FileFix uses File Explorer and other variants use Windows Terminal, so application control and behavioural detection are still needed."
  - q: "Which malware is delivered through ClickFix?"
    a: "Reported payloads in 2026 include NetSupport RAT, Matanbuchus, AstarionRAT, EtherRAT, a Node.js RAT called DuskDesk, ModeloRAT and remote management tools. Microsoft says the follow-on in ClickFix intrusions was malware in 96.3% of cases."
---

More than 1.1 million Windows devices ran a command that a stranger's web page told their user to paste, in just three months of 2026. That is Microsoft's count of ClickFix attacks between February and early May, and the trick has kept changing since.

The short answer: ClickFix attacks are fake CAPTCHAs, error pages and "verify you are human" prompts that get people to run attacker commands themselves, and in 2026 they grew roughly 8x and picked up at least six new tricks, from File Explorer pastes to Stripe-based command channels. This guide covers how they work now, who is affected and what to detect.

* TOC
{:toc}

## What is a ClickFix attack?

A ClickFix attack is social engineering that turns the victim into the installer. A web page shows a problem, such as a failed human check or a broken browser, then gives "fix" steps: press Windows+R, press Ctrl+V, press Enter.

The page has already put a command on the clipboard. When the user pastes and runs it, a built-in Windows tool downloads and starts the attacker's payload. No exploit is used and no file is opened, which is why the technique slips past controls built around malicious attachments.

MITRE ATT&CK tracks it as T1204.004, User Execution: Malicious Copy and Paste. MITRE's description names ClickFix directly and describes fake errors and CAPTCHA prompts that send users to a terminal or the Run dialog.

### Why it works so well

Users have been trained for years to click through CAPTCHAs and follow troubleshooting steps. ClickFix borrows both habits. Microsoft's 2026 report also notes the technique is reusable: operators can swap the payload behind the lure without changing the social engineering at all.

## How big is ClickFix in 2026?

ClickFix is one of the most common ways intrusions start this year. Microsoft's 2026 Digital Defense Report gives the clearest numbers published so far.

<figure>
  <img src="/assets/images/experimental/clickfix-attacks-2026-new-variants-detection-weekly-devices.svg" alt="Bar chart of devices per week running a ClickFix command, rising from 38,000 to 310,000 in 2026." width="1200" height="675" loading="lazy">
  <figcaption>Weekly devices running an attacker-supplied ClickFix command rose about eightfold between early February and early May 2026. Data: Microsoft Digital Defense Report 2026.</figcaption>
</figure>

According to the report, Microsoft Defender saw ClickFix-style pasted command execution on more than 1.1 million unique devices between February and early May 2026. The weekly count climbed from 38,000 devices in the first week of February to 310,000 in the first week of May.

Microsoft says ClickFix waned in late 2025, then grew roughly 23x between December and May. It links the surge to ClickFix builders sold as malware-as-a-service, meaning ready-made kits that let operators with little skill run campaigns.

<figure>
  <img src="/assets/images/experimental/clickfix-attacks-2026-new-variants-detection-key-numbers.svg" alt="Four headline ClickFix figures from Microsoft: 1.1 million devices, 23x growth, 96.3% malware, 12.8% of intrusions." width="1200" height="675" loading="lazy">
  <figcaption>When a ClickFix paste succeeds, Microsoft says the follow-on is malware in 96.3% of cases. Data: Microsoft Digital Defense Report 2026.</figcaption>
</figure>

### A smaller share, not a smaller threat

The same report says ClickFix-style attacks made up 47% of observed initial access activity last year, but malicious copy and paste accounted for 12.8% of observed intrusions this year. Microsoft reads this as a more diversified landscape, not a decline. Its Defender Experts chart puts malicious copy and paste third among initial access techniques at 13%, behind user execution (30%) and valid accounts (20%) and ahead of phishing (11%).

Microsoft also calls ClickFix one of the most conversion-efficient access techniques it sees, because the follow-on was malware in 96.3% of cases.

## How does a ClickFix attack work, step by step?

Every ClickFix chain follows the same broad shape, even as the details change. The walk-through below is conceptual and drawn from the vendor reports cited here.

<figure>
  <img src="/assets/images/experimental/clickfix-attacks-2026-new-variants-detection-attack-chain.svg" alt="Six-stage ClickFix attack chain from lure page to hands-on-keyboard lateral movement." width="1200" height="675" loading="lazy">
  <figcaption>The user performs stage three themselves, which is why controls focused on files and exploits miss it. Based on Huntress, Microsoft, Sekoia and Flare reporting.</figcaption>
</figure>

### Stage 1: getting the victim to the lure

Huntress lists the 2026 delivery routes: malicious search ads, typosquatted domains, SEO poisoning and compromised legitimate sites. In one case a Bing ad for the legal research service Westlaw led through a lookalike domain to a fake sign-in page. In another, a compromised dental practice website showed a fake cookie consent pop-up, then a fake Cloudflare Turnstile check.

Sekoia's IClickFix research shows the scale of the compromised-site route. Its January 2026 report found a JavaScript framework injected into more than 3,800 WordPress sites in 82 countries, active since at least December 2024. Sekoia assesses with high confidence that the attackers abused YOURLS, an open-source URL shortener, as a traffic distribution system: a filter that decides which visitors see the lure and which get a dead link.

### Stage 2: the paste and the first download

The pasted command calls a trusted Windows binary, a technique often called living off the land. PowerShell is the most common, but Microsoft's CrashFix report describes the old finger.exe utility copied and renamed, and CyberProof describes rundll32 loading a DLL from a remote server.

### Stage 3: payload, persistence and spread

Sekoia's IClickFix chain wrote 15 files, including NetSupport RAT components, into ProgramData, added a Run key and cleared the RunMRU history, the registry list of commands typed into the Run box. Huntress saw a Node.js remote access trojan named DuskDesk, designed to look like a remote support tool, persist through a user Run key.

## What are the new ClickFix variants in 2026?

The biggest change in 2026 is that ClickFix no longer depends on the clipboard and the Run dialog. Six developments stand out in the reporting.

<figure>
  <img src="/assets/images/experimental/clickfix-attacks-2026-new-variants-detection-variant-timeline.svg" alt="Timeline of ClickFix variants reported in 2026, from CrashFix in January to Flare's November findings." width="1200" height="675" loading="lazy">
  <figcaption>New ClickFix delivery and payload tricks were reported throughout 2026. Sources: Microsoft, Sekoia, CyberProof, Aviatrix, Huntress, Flare.</figcaption>
</figure>

### 1. FileFix: the File Explorer address bar

Microsoft reports a FileFix variant gaining traction. The user is told to paste the command into the File Explorer address bar instead of Run or Terminal. Microsoft says this reaches less cautious targets and bypasses controls that focus only on PowerShell and Run telemetry.

### 2. CrashFix: break the browser first

Microsoft Defender Experts found CrashFix in January 2026. A malicious extension posing as uBlock Origin Lite was reached through an ad for an ad blocker. After a delay it crashed the browser, then showed a fake security warning that told the user to run a command. The chain ended in a Python remote access trojan Microsoft calls ModeloRAT, deployed further on domain-joined machines.

### 3. rundll32 over WebDAV instead of PowerShell

CyberProof described a variant in March 2026 where the pasted command runs rundll32 against a remote path. The Windows WebDAV client fetches a DLL over HTTP and rundll32 calls its first export by number rather than name. No PowerShell appears in the initial command.

### 4. Browser cache smuggling

Aviatrix, summarising October 2026 reporting, describes compromised sites that pre-load a script disguised as an image into the browser cache. The pasted command then finds and runs the cached file, which Aviatrix says helps avoid the Run dialog's 260-character limit.

### 5. Fake verification progress

Huntress saw pasted PowerShell that drew coloured "verification" messages and even a full fake Cloudflare security window with progress bars while the payload ran. Some commands printed an error when the download failed, nudging the user to try again.

### 6. Unusual command channels

Flare, analysing live ClickFix pages collected over two days in August 2026, found a .NET trojan that used the Stripe payments API as a two-way command channel, and a script that read a Telegram invite description to find its payload host. Huntress separately reported executables rebuilt from data hidden in PNG images.

## How do ClickFix variants compare?

The table below compares the main 2026 variants by where the paste lands and what tool runs first. It shows why blocking one entry point is not enough.

| Variant | Reported by | Where the user pastes | First binary | Example payload |
|---|---|---|---|---|
| Classic fake CAPTCHA | Sekoia, Huntress | Run dialog | PowerShell | NetSupport RAT |
| FileFix | Microsoft | File Explorer address bar | Varies | Not specified |
| CrashFix | Microsoft | Run dialog | finger.exe (renamed) | ModeloRAT |
| WebDAV variant | CyberProof | Run dialog | rundll32 | SkimokKeep loader |
| Cache smuggling | Aviatrix | Run dialog | Script from browser cache | Credential stealing chain |
| Fake gaming marketplace | Flare | Run dialog | PowerShell | CrashHandler RAT |

### Compared with 2025

Microsoft's report also describes a 2025 campaign that spread ClickFix through AI-made TikTok tutorial videos, some topping about 500,000 views, which ended in Vidar or StealC infostealers. That campaign changed the lure. The 2026 variants mostly change the execution path, which matters more to defenders whose detections key on PowerShell.

For other lures that abuse trust in familiar brands, see our breakdown of [Microsoft 365 outage phishing](/experimental/microsoft-365-outage-phishing-held-messages-lure/) and the [fake Google Sheets extension behind Remus Stealer](/experimental/remus-stealer-gmail-zero-day-fake-google-sheets/).

## When does ClickFix become a network-wide incident?

A ClickFix paste becomes a network incident when the operator moves from the first machine to servers. Huntress documented three such cases in 2026.

| When | Chain after the paste | How it spread |
|---|---|---|
| February | Matanbuchus 3.0 loader, then AstarionRAT | PsExec to a Windows server and two domain controllers |
| May | Potemkin loader, RMMProject, EtherRAT | SMBExec over admin shares, 11 hosts before containment |
| Early September | Sideloaded DLL in a legitimate binary, no dedicated RAT | Native Windows admin tools, then a reverse SSH tunnel |

The September case stands out because it used almost no malware. Huntress describes a lightweight chain built on native Windows administration protocols: a DLL sideloaded into a renamed certificate enrolment tool, reconnaissance with nltest, net and whoami, then an outbound SSH tunnel. Microsoft's report makes a related point: ClickFix-themed campaigns often install a remote management tool, and follow-on activity concentrates on domain controllers.

We covered a similar remote management path in the [SCKit worm and ScreenConnect](/experimental/sckit-worm-screenconnect-msp-attack/) story.

## Who is affected, and how do I check exposure?

Anyone who browses the web on Windows is a target. Sekoia assesses the IClickFix campaign as opportunistic, with no regional or sector targeting. Lures have imitated Cloudflare, Google reCAPTCHA, Microsoft, Westlaw, DMarket and the UK firm Howdens, and Microsoft says ClickFix is cross-platform.

To check exposure:

- **Search Run dialog history.** RunMRU entries under each user's registry hive that contain PowerShell, mshta, curl, rundll32 with a UNC path, or encoded strings are a strong lead.
- **Review endpoint telemetry** for shells or scripting hosts whose parent is a browser or explorer.exe.
- **Check for persistence** named after support or update tools, such as unexpected Run keys or scheduled tasks pointing into AppData or ProgramData.
- **If you run WordPress**, scan your pages for injected script tags; Sekoia publishes YARA rules and indicators in its community GitHub repository.

## How to detect ClickFix attacks

ClickFix detection works best on behaviour sequences, not static indicators, because operators rotate domains and payloads constantly. Huntress makes this point directly.

### Log sources

- Process creation with full command lines (Sysmon Event ID 1 or Windows Event ID 4688) and EDR process trees.
- Registry changes to RunMRU, Run keys and Microsoft Defender exclusion settings.
- PowerShell script block logging.
- DNS, proxy and firewall logs, including outbound connections from unusual binaries.

### Behaviours worth alerting on

- explorer.exe or a browser spawning cmd.exe, powershell.exe, mshta.exe or Windows Terminal (Flare, Huntress).
- rundll32.exe loading davclnt.dll or making outbound HTTP, and command lines with the @80 WebDAV syntax (CyberProof).
- node.exe running from AppData or making network connections (SOC Prime, Huntress).
- finger.exe or any renamed copy making TCP port 79 connections (Microsoft).
- Defender exclusions not created by your management platform (Flare).
- Workstations with no billing role talking to api.stripe.com (Flare).
- New reverse SSH tunnels from user workstations (SOC Prime).

### MITRE ATT&CK mapping

T1204.004 Malicious Copy and Paste (MITRE). CyberProof maps its variant to T1218.011 Rundll32, T1105 Ingress Tool Transfer, T1204 User Execution, T1027 Obfuscated Files or Information and T1059.001 PowerShell. Full indicator lists are in the [Huntress](https://www.huntress.com/blog/the-evolving-tradecraft-of-clickfix), [Sekoia](https://www.sekoia.com/blog/meet-iclickfix-a-widespread-wordpress-targeting-framework-using-the-clickfix-tactic) and [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/02/05/clickfix-variant-crashfix-deploying-python-rat-trojan/) reports.

## How to stop ClickFix attacks

Prioritise controls that remove the execution path, then the ones that catch what gets through.

1. **Restrict the Run dialog for standard users** and block mshta.exe where it is not needed, as Flare recommends. Remember FileFix and Terminal still exist.
2. **Use application control** and block execution from Temp and other user-writable folders (Huntress).
3. **Remove local administrator rights** from everyday accounts, which limits persistence and credential theft (Huntress).
4. **Enable attack surface reduction**, including the rule that blocks executables unless they meet prevalence, age or trusted list criteria, and run EDR in block mode (Microsoft).
5. **Filter egress**, including TCP port 79 for finger, and restrict WebDAV where it is not used (Microsoft, CyberProof).
6. **Train on the technique, not the brand**, as Flare puts it: no real website asks you to paste a command into Windows.
7. **Prepare containment** so one infected workstation cannot reach domain controllers through PsExec, SMB or WinRM.

## The catch: what blocking ClickFix does not solve

There is no single switch that ends ClickFix. Disabling the Run dialog pushes attackers to File Explorer or Terminal. Blocking PowerShell pushes them to rundll32 or finger. Microsoft's own conclusion is that no single control layer is enough.

User training also has limits. The fake progress bars and error retries Huntress describes are designed to make a cautious user feel the step is normal. Technical controls have to assume someone will paste.

## Open questions

- **Why the share fell while volume rose.** Microsoft gives 47% for last year and 12.8% this year, but its device counts rose sharply. The figures come from different datasets (Defender Experts notifications and Defender telemetry), and the report does not reconcile them.
- **What happened after May.** Microsoft's weekly chart stops in early May 2026; no later public counts were found.
- **Who runs the kits.** Huntress names no actor and says the techniques appear to be adopted by independent operators. Sekoia assesses IClickFix and the similar ClearFake framework are run by different criminals.
- **How the WordPress sites were breached.** Sekoia says IClickFix's initial access vector was not identified.
- **Naming.** Flare calls one sample RATHandler in its findings and CrashHandler RAT in its appendix, and treats a link to AsyncRAT as a hypothesis.

## The bottom line

ClickFix attacks are no longer a single fake CAPTCHA trick; in 2026 they became a kit-driven access method that reached over 1.1 million devices in three months and now arrives through File Explorer, rundll32, browser crashes and cached files. Defenders who only watch the Run box and PowerShell will miss most of it. Detect the behaviour, a browser or Explorer launching a shell that downloads code, and contain fast so one paste cannot reach your domain controllers.

## Sources

- [Microsoft Digital Defense Report 2026 (PDF)](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf)
- [Huntress: Beyond the clipboard, the evolving tradecraft of ClickFix](https://www.huntress.com/blog/the-evolving-tradecraft-of-clickfix)
- [Sekoia: Meet IClickFix, a widespread WordPress-targeting framework using the ClickFix tactic](https://www.sekoia.com/blog/meet-iclickfix-a-widespread-wordpress-targeting-framework-using-the-clickfix-tactic)
- [Microsoft Security Blog: New ClickFix variant CrashFix deploying Python RAT](https://www.microsoft.com/en-us/security/blog/2026/02/05/clickfix-variant-crashfix-deploying-python-rat-trojan/)
- [CyberProof: New variant replaces PowerShell with rundll32 and WebDAV](https://www.cyberproof.com/blog/the-clickfix-evolution-new-variant-replaces-powershell-with-rundll32-and-webdav/)
- [Flare: Hunting ClickFix attacks, one trick across four payloads](https://flare.io/learn/resources/blog/hunting-clickfix-attacks-deep-dive)
- [Aviatrix: ClickFix browser cache smuggling](https://aviatrix.ai/threat-research-center/clickfix-browser-cache-smuggling-payload-bypass-windows-run-limits-2026/)
- [SOC Prime: ClickFix tradecraft evolves beyond clipboard-based attacks](https://socprime.com/active-threats/clickfix-tradecraft-evolves-beyond-clipboard-based-attacks/)
- [MITRE ATT&CK: T1204.004 Malicious Copy and Paste](https://attack.mitre.org/techniques/T1204/004/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
