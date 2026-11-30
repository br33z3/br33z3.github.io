---
title: "AOMEI Backupper Supply Chain Attack: 5-Minute Windows"
short_title: "AOMEI Backupper Attack"
description: "The AOMEI Backupper supply chain attack served a backdoor through official updates for 5 to 10 minutes at a time, then reverted. How it worked and how to check."
date: 2026-11-30
order: 163
image: /assets/images/experimental/aomei-backupper-supply-chain-attack.png
image_alt: "AOMEI Backupper supply chain attack delivering a backdoor through brief update server tampering"
tags: [AOMEI Backupper, supply chain attack, UNC7017, SHINYROAD, Google Threat Intelligence Group, threat intelligence, incident response]
tldr:
  - "Between April and July 2026 an attacker Google tracks as UNC7017 altered AOMEI's update configuration files for only five to ten minutes at a time, then put the clean files back."
  - "Three windows are confirmed, all in UTC: 28 May (10 minutes), 16 July (6 minutes) and 20 July (5 minutes). Google says more tampering probably happened outside its visibility."
  - "Machines that updated in a window got CROSSROAD, a dropper, then SHINYROAD, a backdoor hidden behind a signed Radmin binary, and later an Adaptix C2 client. The 20 July window also tried to steal NetNTLMv2 hashes."
  - "AOMEI shipped Backupper 8.5.1 on 19 October 2026 with signed configuration files. Updating does not remove a backdoor already installed, so hunt for the scheduled tasks and network indicators."
faq:
  - q: "What happened to AOMEI Backupper?"
    a: "Attackers changed the configuration files that AOMEI Backupper's updater downloads, for windows of five to ten minutes, so the updater fetched and ran a malicious package. Google Threat Intelligence Group disclosed the campaign on 15 October 2026."
  - q: "Which AOMEI versions were affected by the supply chain attack?"
    a: "ManageEngine's researchers observed the abuse on AOMEI Backupper 8.3.0 and later. Google and ManageEngine say AnyViewer, which uses the same update mechanism, was also targeted. AOMEI's fixed release is Backupper 8.5.1."
  - q: "Who is behind the AOMEI supply chain attack?"
    a: "Google attributes the activity to a threat cluster it tracks as UNC7017. Its report does not tie UNC7017 to a country or a known named group."
  - q: "What is SHINYROAD malware?"
    a: "SHINYROAD is a modular backdoor that Google named. A legitimate, signed Radmin program loads a malicious DLL, which decrypts a Python-based payload and connects to an attacker server for remote commands."
  - q: "Does updating AOMEI Backupper to 8.5.1 remove the malware?"
    a: "No. The update closes the delivery path but does not clean a machine that was already infected. Check for the RadminComponentRuntime and NitroRuntime scheduled tasks and the published network indicators."
  - q: "How do I check if my PC was infected through AOMEI?"
    a: "Look for the scheduled tasks RadminComponentRuntime and NitroRuntime, Radmin or Nitro Pro folders under the user's local AppData that you did not install, and connections to the IP addresses Google published. AOMEI also offers its own security scanner."
  - q: "Were Windows passwords stolen in the AOMEI attack?"
    a: "On 20 July the tampered popup tried to make Windows send NetNTLMv2 authentication hashes to an attacker server. AOMEI says it has not confirmed any exposure, but it advises users to change their Windows or domain password."
  - q: "Why did the AOMEI attack go undetected for so long?"
    a: "Each malicious window lasted minutes, so anyone checking the update server afterwards saw only clean files. Antivirus engines also rated an early dropper sample as benign, according to ManageEngine."
---

For a total of 21 confirmed minutes, the official update path of a popular Windows backup tool handed out a backdoor. The rest of the time it served clean files, which is why the vendor's first checks found nothing wrong.

The AOMEI Backupper supply chain attack was a campaign in which an attacker, tracked by Google as UNC7017, briefly replaced the configuration files that AOMEI Backupper and AnyViewer poll for updates, delivered malware during windows of five to ten minutes, and then restored the originals. Google Threat Intelligence Group (GTIG) published its analysis on 15 October 2026 and calls it the first supply chain compromise it has seen built on such short windows.

This article walks through how the tampering worked, what the three malware families do, where the researchers and the vendor disagree, and how to check whether a machine is still infected.

* TOC
{:toc}

## What is the AOMEI Backupper supply chain attack?

A software supply chain attack is one where the attacker compromises a trusted vendor so that the vendor's own channel delivers the malware. Here the channel was the update and notification system built into AOMEI Backupper, a Windows backup and disaster recovery tool, and AnyViewer, AOMEI's remote desktop product.

GTIG says the campaign ran from April to July 2026 and that malware samples appear from late April. Victims were in Australia, Brazil, India, Pakistan, Portugal, Singapore, South Africa, Spain, Switzerland, Turkiye and the United States, across IT services, telecommunications and higher education.

<figure>
  <img src="/assets/images/experimental/aomei-backupper-supply-chain-attack-key-numbers.svg" alt="Four headline figures: 3 tampering windows, 21 minutes, 11 countries, 3-hour backdoor relaunch" width="1200" height="675" loading="lazy">
  <figcaption>The confirmed malicious time adds up to 21 minutes, yet it reached victims in 11 countries. Data: Google GTIG, ManageEngine METAL, AOMEI.</figcaption>
</figure>

### Why the short windows matter

Most investigations of a suspected update compromise start by downloading the update and comparing it with a known-good copy. That check fails here by design. Outside a window, AOMEI's servers returned authentic files, so a defender, the vendor or a scanning service saw nothing.

GTIG draws the obvious conclusion: because the windows were so brief, it considers it probable that more tampering happened that nobody observed. The three confirmed windows are a floor, not a total.

## How was the attack discovered?

The first signal came from endpoint telemetry, not from AOMEI. ManageEngine's Threat Analysis Lab (METAL, part of Zoho) reports that on 28 May 2026 its EDR recorded AOMEI software installing Radmin, a remote administration tool, on two unrelated customer machines in different countries. Help Net Security notes the EDR was in audit mode there, so it logged the activity without blocking it.

One of those customers raised it on 7 June, and METAL notified AOMEI the same day. According to METAL, AOMEI first suggested the files were intercepted in transit. METAL rejected that explanation, arguing the content had already been altered before it reached either endpoint.

### Catching a moving target

METAL then watched the delivery URLs and kept getting clean content. Help Net Security reports that the researchers found a matching sample on VirusTotal that every engine rated benign, and confirmed it was malicious with their own sandbox. METAL caught a live window on 16 July, and GTIG and Mandiant captured the 20 July window while METAL's monitoring was down.

Mandiant notified AOMEI on 17 July. AOMEI replied on 29 July that it had taken corrective action, as reported by GTIG and BleepingComputer.

## How did the AOMEI update tampering work?

The attacker never shipped a modified Backupper installer. Instead, they edited two plain-text configuration files that the installed software trusts. Neither file was signed, according to METAL.

1. **down_html.ini**, polled from AOMEI's update host, tells Backupper which version of a notification package exists, its MD5 checksum and where to download it. During a window the attacker pointed the URL at their own copy of upgrade-now.zip, swapped in a matching MD5 and bumped the minor version number so the client would fetch it. GTIG notes the version counter went from 5 to 6 on 16 July and from 6 to 7 on 20 July.
2. **Notifycfg.ini**, polled from a second AOMEI host, tells the ABNotify.exe helper which popups to show and which local programs to run. METAL describes the popup opening upgrade-now.html in a 1x1 pixel window whose script launches upgrade-now.exe.

Because the checksum came from the same tampered file as the download URL, the integrity check passed. On 16 July, GTIG says, the attacker also padded Notifycfg.ini with more than 35,000 lines of dummy sections to force an update check.

<figure>
  <img src="/assets/images/experimental/aomei-backupper-supply-chain-attack-chain.svg" alt="Six-step chain from a swapped AOMEI config file to the SHINYROAD backdoor and reverted server files" width="1200" height="675" loading="lazy">
  <figcaption>No installer was modified: the attacker edited two unsigned config files and put them back minutes later. Data: Google GTIG, ManageEngine METAL.</figcaption>
</figure>

### Where the payloads were hosted

GTIG tracked the attacker moving infrastructure over time. In April and May the package sat on an Alibaba Cloud object storage bucket in Hong Kong. From 1 to 7 July the attacker set up a dedicated domain, storage-data.com, with lookalike subdomains such as aomei.storage-data.com. On 20 July they switched to a Google Cloud Storage bucket, which GTIG says helped bypass blocks on newly registered domains.

### The 20 July credential trap

The last window added a second goal. GTIG says the normal 400x380 promotional banner was replaced with an invisible 1x1 window set to the highest priority, pointing at a file path on a remote WebDAV server. Opening it makes Windows try to authenticate to that server, which leaks the user's NetNTLMv2 hash, a challenge-response value that can be cracked offline or relayed. This is the forced-authentication technique MITRE tracks as T1187.

## What malware did UNC7017 deploy?

GTIG names three families. All three are designed to look like legitimate software at a glance.

### CROSSROAD: the dropper

CROSSROAD is the upgrade-now.exe file, a 64-bit program with the product name "AOMEI Update Compent", typo included. Before doing anything it checks that it runs from an AOMEI folder and looks up its public IP address through several services such as OpenDNS, Google and Amazon. METAL says it stops if the machine geolocates to China, if geolocation fails, or if certain security products are present. GTIG adds that the China check only aborts the main path in some branches.

It then restores the original down_html.ini on disk, downloads a component archive, unpacks it under the user's local AppData folder and creates a scheduled task named RadminComponentRuntime that runs every three hours. Finally it deletes itself using an NTFS alternate data stream trick, so the dropper is gone from disk.

### SHINYROAD: the backdoor

SHINYROAD hides behind a real, Famatech-signed Radmin program, FamItrfc.exe. That program loads a DLL by name from its own folder, and the attacker supplies a malicious BlkScrDl.dll, a technique called DLL search-order hijacking (T1574.001). The DLL registers a second component as a COM server inside a signed Windows process, decrypts an encrypted file with ChaCha20 and runs the result as PocketPy bytecode, a small embedded Python interpreter.

The backdoor connects to a single hardcoded IP address and supports a reverse shell, command execution and delivery of new code at runtime. METAL found no privilege escalation code across 175 decompiled functions, so it runs with whatever rights the AOMEI process had.

### ADAPTAGENT: an Adaptix C2 client

From mid-July, GTIG saw the attacker push a third payload disguised as a Nitro PDF component. It sideloads a DLL, runs through a scheduled task called NitroRuntime and beacons every two minutes to an attacker server on port 6800. GTIG identifies it as a client for Adaptix C2, the open-source red team framework we covered in [AdaptixC2: the red team C2 now running real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/).

## Timeline of the AOMEI compromise

The dates below come from GTIG, METAL and AOMEI's own statement. All three agree on the three window times.

| Date (2026) | Event | Source |
|---|---|---|
| Late April | First malware samples seen | GTIG |
| 20 May | Early CROSSROAD sample submitted to VirusTotal | GTIG |
| 28 May, 05:40-05:50 UTC | First confirmed window (10 minutes) | AOMEI, GTIG |
| 7 June | Customer raises alert, METAL notifies AOMEI | METAL |
| 1-7 July | storage-data.com infrastructure set up | GTIG |
| 16 July, 08:33-08:39 UTC | Second window (6 minutes) | AOMEI, METAL |
| 17 July | Mandiant notifies AOMEI | GTIG |
| 20 July, 10:35-10:40 UTC | Third window (5 minutes), NTLM coercion | AOMEI, GTIG |
| 29 July | AOMEI reports corrective action | GTIG |
| 5 August | AOMEI migrates its update server | AOMEI |
| 15 October | GTIG publishes its report | GTIG |
| 19 October | AOMEI Backupper 8.5.1 released | AOMEI |

<figure>
  <img src="/assets/images/experimental/aomei-backupper-supply-chain-attack-timeline.svg" alt="Timeline from the first tampering window on 28 May to AOMEI Backupper 8.5.1 on 19 October 2026" width="1200" height="675" loading="lazy">
  <figcaption>Almost five months passed between the first confirmed window and a fixed client release. Data: Google GTIG, ManageEngine METAL, AOMEI.</figcaption>
</figure>

<figure>
  <img src="/assets/images/experimental/aomei-backupper-supply-chain-attack-window-lengths.svg" alt="Bar chart of the three AOMEI tampering windows lasting 10, 6 and 5 minutes" width="1200" height="675" loading="lazy">
  <figcaption>Each window was shorter than the last, leaving less for any monitor to catch. Data: AOMEI statement, Google GTIG.</figcaption>
</figure>

## Who is affected and how do you check exposure?

You are in scope if any Windows machine in your estate ran AOMEI Backupper or AnyViewer with automatic updates or promotional notifications enabled between April and July 2026. METAL observed the abuse on Backupper 8.3.0 and later. AOMEI's own statement covers only Backupper and does not mention AnyViewer, while GTIG and METAL both name AnyViewer.

Being in scope does not mean you were hit. A machine was only exposed if its updater polled during a window, and CROSSROAD then skipped hosts based on location and installed security tools.

### Quick exposure checks

- Inventory where AOMEI products are installed, including on admin workstations and servers where backup tools are common.
- Check for scheduled tasks named RadminComponentRuntime and NitroRuntime.
- Look for Radmin or Nitro Pro folders under a user's local AppData that nobody installed on purpose.
- Search proxy and firewall logs for the domains and IP addresses in the GTIG report, and for the user agent Anyviewer-loader/1.0.
- Preserve the cached files in AOMEI's Tmphtml folder under Program Files (x86). GTIG warns against relying on live vendor URLs, which now serve clean content.

## How do you detect the AOMEI backdoor?

Detection should focus on behaviour around the AOMEI processes, because the hashes only cover what researchers captured.

### Endpoint telemetry

- **Process creation (Sysmon event 1 or EDR):** ABNotify.exe or Backupper.exe launching an unsigned executable, especially from the html or tmphtml rendering folders. METAL published two Sigma rules for exactly these patterns.
- **Scheduled tasks (Windows event 4698):** creation of RadminComponentRuntime or NitroRuntime, and any task running FamItrfc.exe with the --runtimechk argument.
- **Image loads (Sysmon event 7):** a signed Radmin binary loading an unsigned BlkScrDl.dll, or a Nitro binary loading an unsigned Eztwain4.dll. GTIG specifically warns not to dismiss Radmin activity just because the binary is signed.
- **PowerShell:** hidden-window Start-Process launches from a scheduled task.

### Network telemetry

- Outbound SMB on TCP 445 or WebDAV to internet addresses, which is how the 20 July NTLM coercion worked.
- Beacons to the SHINYROAD and ADAPTAGENT servers on TCP 41397, 443 and 6800.
- Public-IP lookups from software that has no reason to make them, such as a backup agent querying several IP-echo services in a row.

### Indicators and ATT&CK techniques

GTIG published SHA-256 hashes for CROSSROAD, SHINYROAD and ADAPTAGENT, IP addresses, domains, host artifacts, four YARA rules and a 25-row MITRE ATT&CK table. Key techniques include supply chain compromise of software (T1195.002), scheduled task persistence (T1053.005), DLL search-order hijacking (T1574.001), execution guardrails (T1480), forced authentication (T1187) and NTFS file attribute abuse (T1564.004). METAL publishes its own 14-row table. Use the [GTIG report](https://cloud.google.com/blog/topics/threat-intelligence/investigating-ephemeral-supply-chain-tampering) for the full indicator list rather than a copy.

## How do you remove and mitigate it?

Work through these in order. The first three matter most if any check above came back positive.

1. **Treat any hit as an incident.** SHINYROAD is a remote shell. Isolate the host, collect the scheduled tasks, AppData folders and cached AOMEI files, and investigate what the attacker did next.
2. **Reset credentials.** AOMEI advises changing the Windows or domain password and notes that changing a Windows Hello PIN alone is not enough. Prioritise accounts that used affected machines around 20 July.
3. **Remove persistence and payloads** only after evidence is collected: both scheduled tasks, the planted DLLs and the Radmin or Nitro folders.
4. **Update to AOMEI Backupper 8.5.1 or later.** AOMEI says it now signs remote configuration files, rejects files that fail verification, separates software updates from marketing notifications and has disabled the affected promotional and auto-update paths.
5. **Block outbound SMB and WebDAV to the internet.** This defeats this kind of hash theft whatever the lure.
6. **Block the published infrastructure** at the proxy and firewall.
7. **Reduce update surfaces you do not need.** Disable in-app promotions and auto-update on utilities where central patching can do the job instead.

AOMEI also publishes its own security scanner. Running a vendor tool is reasonable as a first pass, but it should not replace a hunt with your own telemetry.

## How does this compare with other supply chain attacks?

The AOMEI case belongs to a growing group of attacks that abuse a vendor's delivery channel rather than a software bug. What sets it apart is how little it changed and for how short a time.

| Case | What was tampered | Exposure | Payload |
|---|---|---|---|
| AOMEI Backupper (UNC7017) | Two unsigned update config files | 5-10 minute windows, April-July 2026 | CROSSROAD, SHINYROAD, Adaptix C2 client |
| [Q-Dir and DesktopOK](/experimental/q-dir-desktopok-supply-chain-attack-python-rat/) | Installers on the official download site | Several builds of two utilities | Python remote access trojan |
| [Optimizely (OPTIMJACK)](/experimental/optimjack-optimizely-supply-chain-attack/) | Customer JavaScript snippets | 188 snippets of 178 brands on 16 November 2026 | Card skimmers, iOS exploit kit redirects |

The common thread is trust that nobody re-checks. In the AOMEI case, the updater verified a checksum that the attacker supplied alongside the file. That is integrity checking in name only, and it is why AOMEI's move to signed configuration files is the fix that matters.

### Lessons for software vendors

GTIG's guidance for vendors is direct: verify Authenticode signatures before running anything, sign remote configuration files, pin update destinations, block file and WebDAV paths inside embedded browsers, keep promotions out of the update path and run file integrity monitoring on origin servers.

## Where do the sources disagree?

The three primary sources agree on the windows and the core malware chain, but not on everything.

- **Radmin:** METAL describes the Radmin Server installer as genuine. GTIG says the 28 May wave installed a modified version.
- **Install path and ports:** METAL saw Radmin Server under Program Files (x86) and SHINYROAD talking only on port 41397. GTIG describes unpacking to local AppData and a 20 July variant using port 443.
- **Scope:** GTIG and METAL name AnyViewer as targeted. AOMEI's statement covers only Backupper.
- **Credential exposure:** GTIG and METAL describe the NetNTLMv2 coercion as deliberate. AOMEI says it has not confirmed any exposure.
- **Verification:** AOMEI has said the files on its infrastructure were verified as correct, according to BleepingComputer. METAL says it has not independently verified containment.

## What is still unknown?

- **How the servers were accessed.** None of the sources explains how UNC7017 got write access to AOMEI's configuration files. Help Net Security notes the access route is undisclosed.
- **How many machines were infected.** GTIG gives countries and sectors but no count, and says victimology probably extends beyond what it saw.
- **How many windows there were.** Three are confirmed. GTIG thinks more are probable.
- **Who UNC7017 is.** An UNC designation is Mandiant's label for an uncategorised cluster. GTIG does not link it to a country or a known group.

For a different angle on why NTLM hashes are still worth stealing, see our explainer on the [LDAP signing bypass that revived NTLM relay](/experimental/ldap-signing-bypass-cve-2026-70229-ntlm-relay/).

## The bottom line

The AOMEI Backupper supply chain attack shows that checking a vendor's server after the fact proves very little when an attacker only tampers with it for a few minutes at a time. The fix on the vendor side is signing what the updater trusts. The job on the defender side is hunting endpoints for the scheduled tasks and sideloaded DLLs, because an update to 8.5.1 does not remove a backdoor that is already there.

## Sources

- [Google Threat Intelligence Group: Investigating Ephemeral Supply Chain Tampering (15 October 2026)](https://cloud.google.com/blog/topics/threat-intelligence/investigating-ephemeral-supply-chain-tampering)
- [ManageEngine Threat Analysis Lab: AOMEI Backupper supply chain compromise (16 October 2026)](https://www.manageengine.com/threat-analysis-lab/aomei-backupper-supply-chain-compromise.html)
- [AOMEI: Statement on Ephemeral Tampering with the AOMEI Backupper Update Server (updated 30 October 2026)](https://www.aomeitech.com/company/investigating-ephemeral-tampering.html)
- [BleepingComputer: Hackers hijack AOMEI update servers to secretly spread malware (19 October 2026)](https://www.bleepingcomputer.com/news/security/hackers-hijack-aomei-update-servers-to-secretly-spread-malware/)
- [Help Net Security: AOMEI Backupper servers hijacked for minutes at a time to push backdoor (20 October 2026)](https://www.helpnetsecurity.com/2026/10/20/aomei-backupper-compromised-supply-chain/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
