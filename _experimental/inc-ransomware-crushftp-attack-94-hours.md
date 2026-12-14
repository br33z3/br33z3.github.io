---
title: "INC Ransomware Attack: CrushFTP to Encryption in 94 Hours"
short_title: "INC via CrushFTP"
description: "An INC ransomware attack began with a CrushFTP exploit, stole 5 GB to Wasabi with renamed Restic, then encrypted again during recovery. Detection steps inside."
date: 2026-12-15
order: 404
image: /assets/images/experimental/inc-ransomware-crushftp-attack-94-hours.png
image_alt: "INC ransomware attack chain from a CrushFTP exploit to encryption in 94 hours"
tags: [INC ransomware, CrushFTP, CVE-2025-54309, SimpleHelp, Restic, threat intelligence, DFIR]
tldr:
  - "The DFIR Report published on 14 December 2026 a full case study of an INC ransomware attack that began when CrushFTP flaw CVE-2025-54309 handed the attacker a new admin account. The intrusion took place in September 2025."
  - "The attacker ran a renamed SimpleHelp installer through CrushFTP, stole credentials six different ways, moved by RDP with Pass-the-Hash, and sent about 5 GB to Wasabi S3 with Restic renamed to winupdate.exe."
  - "INC ransomware ran about 94 hours after the first activity. When the hypervisor crashed and the victim began recovery, the attacker came back in and encrypted more systems, including the Hyper-V host."
  - "CrushFTP 10 before 10.8.5 and 11 before 11.3.4_23 are affected. Check for unknown CrushFTP admin accounts, unapproved RMM services, Restic temp packs and DisableRestrictedAdmin set to 0."
faq:
  - q: "How did INC ransomware get in through CrushFTP?"
    a: "According to The DFIR Report, the attacker exploited CVE-2025-54309 on an internet-facing CrushFTP server with paired POST requests that created an admin account named crushicrush. They logged in with it, uploaded a renamed SimpleHelp installer and used CrushFTP to run it."
  - q: "What is CVE-2025-54309?"
    a: "CVE-2025-54309 is a critical CrushFTP flaw in which versions 10 before 10.8.5 and 11 before 11.3.4_23, when the DMZ proxy feature is not used, mishandle AS2 validation and let remote attackers get admin access over HTTPS. NVD scores it 9.8 and CISA added it to KEV on 22 July 2025."
  - q: "How long did the INC ransomware attack take?"
    a: "The DFIR Report says INC ransomware was deployed about 94 hours after the first activity. Data theft started on the fourth day, and encryption continued on days six and seven after the attacker regained access during recovery."
  - q: "How did the attacker steal data before encrypting?"
    a: "They used Restic, an open-source backup tool, renamed to winupdate.exe, to copy selected files into attacker-controlled Wasabi S3 repositories. Network telemetry showed about 4.98 GB leaving a file server over 28 connections."
  - q: "What is INC Ransom?"
    a: "INC Ransom is a ransomware and data extortion group that MITRE ATT&CK tracks as G1032, associated with Secureworks' name GOLD IONIC. MITRE says it has been active since at least July 2023 and mostly targets industrial, healthcare and education organisations in the US and Europe."
  - q: "How do I detect a renamed Restic exfiltration?"
    a: "Search file creation logs (Sysmon Event ID 11) for files named restic-temp-pack written by any process, then check which executable wrote them. The DFIR Report found 243 such records from winupdate.exe in this case."
  - q: "Why did the attacker enable Restricted Admin mode?"
    a: "Restricted Admin mode lets an RDP session authenticate with an NT hash instead of a password. Setting DisableRestrictedAdmin to 0 on a target let the attacker use stolen hashes for Pass-the-Hash over RDP. They did this on the beachhead and seven other hosts."
  - q: "Is this INC ransomware attack new?"
    a: "The report is new: The DFIR Report first made the case public on 14 December 2026. The intrusion itself happened in September 2025 and was first shared with the firm's private customers in November 2025."
---

The attacker created an admin account called crushicrush, and 94 hours later INC ransomware was encrypting the backup server. A case study published by The DFIR Report on 14 December 2026 shows how one unpatched CrushFTP server became a domain-wide ransomware incident, and how the attacker came back in while the victim was still recovering.

In short: an INC ransomware affiliate exploited CrushFTP flaw CVE-2025-54309 (CrushFTP 10 before 10.8.5 and 11 before 11.3.4_23), installed the SimpleHelp remote management tool, stole credentials, took about 5 GB of data to Wasabi cloud storage with a renamed copy of Restic, and then encrypted servers. The DFIR Report first published the case on 14 December 2026. The intrusion itself happened in September 2025 and had until now been shared only in a private threat brief in November 2025.

This article walks through each stage, explains the tools, and turns the report's hunting guidance into a checklist you can use this week.

* TOC
{:toc}

## What is the INC ransomware CrushFTP attack?

It is a real intrusion that The DFIR Report, a threat intelligence firm that publishes detailed reconstructions of observed attacks, investigated and wrote up. The report names no victim. It traces seven days of activity, from the first exploit requests to a second wave of encryption during recovery.

INC Ransom is the group behind the encryptor. MITRE ATT&CK tracks it as G1032 and lists GOLD IONIC, Secureworks' name for the same activity, as an associated group. MITRE says INC Ransom has been active since at least July 2023 and most often targets industrial, healthcare and education organisations in the US and Europe.

The DFIR Report does not name an affiliate or claim a nation-state link. It notes one infrastructure clue: the IP address that hosted the SimpleHelp server had earlier hosted phishing pages aimed mainly at US financial companies, a victim profile it says INC has shown before.

### Why does a report about a 2025 intrusion matter now?

Because the public detail is new and the techniques are still in use. Few ransomware cases are published with full logs, IDS alerts, Sigma rule IDs and hunting queries.

It also lands while INC Ransom is in the news for other reasons. This site has covered its claims against [Nvidia](/experimental/nvidia-hack-inc-ransom-650gb-claim/) and [Accenture](/experimental/accenture-breach-inc-ransom-foxconn-whitearmor/), neither of which came with a technical breakdown.

## How did the attack work, step by step?

The intrusion followed eight broad stages. Each one is described below at the level a defender needs to recognise it, without the exploit details.

<figure>
  <img src="/assets/images/experimental/inc-ransomware-crushftp-attack-94-hours-attack-chain.svg" alt="Eight-stage INC ransomware attack chain from a CrushFTP exploit to re-entry during recovery" width="1200" height="675" loading="lazy">
  <figcaption>Every stage after the exploit used either legitimate admin software or common offensive tools. Data: The DFIR Report.</figcaption>
</figure>

### Stage 1: the CrushFTP exploit

CrushFTP is a commercial file transfer server that many organisations expose to the internet so partners can upload and download files. The attacker sent pairs of crafted POST requests to the CrushFTP web interface on port 9090 in rapid succession. The DFIR Report says the pairs exploited a race condition: one request carried AS2-related headers and one did not, and the combination created a new user account.

That account, crushicrush, had administrator rights. HTTP logs then recorded a successful login with it.

### Stage 2: remote access with SimpleHelp and AnyDesk

SimpleHelp is a legitimate remote monitoring and management (RMM) product used by IT support teams. The attacker uploaded its installer to the CrushFTP server under a fake path, renamed as magick.exe inside an ImageMagick folder, and then used CrushFTP itself to execute it.

SimpleHelp installed as a Windows service and began talking to an attacker server at 146.70.41.131, on port 80 but with TLS configured. The attacker later added AnyDesk as a second remote access channel and used it to bring in more tools.

### Stage 3: discovery

About an hour after SimpleHelp was installed, hands-on-keyboard activity began. The attacker used built-in tools such as net, nltest and the Active Directory consoles, then ran SoftPerfect Network Scanner to find hosts, open services, SMB shares and writable folders. They ran the scanner five times in total, from different hosts as they gained new network positions.

### Stage 4: credential theft

This is where the intrusion became serious. The attacker collected credentials in six separate ways, covered in the next section.

### Stage 5: lateral movement over RDP

The attacker moved mostly with Remote Desktop, using a mix of stolen passwords and Pass-the-Hash. Pass-the-Hash means logging in with a password hash instead of the password itself. To make that work over RDP, they used PsExec to set the registry value DisableRestrictedAdmin to 0 on each target first, which turns on Restricted Admin mode. They did this on the beachhead and seven other hosts.

From the beachhead they reached workstations, file servers, domain controllers, a backup server and finally the Hyper-V hypervisor.

### Stage 6: data theft to Wasabi

On the fourth day, the attacker pinged Wasabi's storage domain to test connectivity, then dropped two files: winupdate.exe, which was the open-source backup tool Restic under a fake name, and new.txt, which the report believes listed the paths to steal. Base64-encoded PowerShell set up attacker-controlled Wasabi S3 repositories and started the backup.

A second run followed through a scheduled task named Recovery Diagnostics, which launched a PowerShell script as SYSTEM against user folders. In total, the report counts 28 connections to Wasabi carrying about 4.98 GB out of one file server.

### Stage 7: cleanup, return and encryption

At the end of day four, the attacker hid SimpleHelp from the Windows uninstall list, swapped its update URL for google.com and deleted AnyDesk, NetScan and DonPAPI output. It looked like they had left. They had not.

On day five they came back through SimpleHelp, created a local admin account named backup, and spread further. INC ransomware, dropped as win.exe, ran first on the backup server and about 25 minutes later on a file server. It left INC-README.txt notes and renamed files with an .INC extension.

### Stage 8: re-entry during recovery

Shortly after the second execution, the hypervisor that hosted many of the compromised servers crashed, cutting the attacker off. When the victim began restoring systems, the attacker got back in from the original beachhead, installed AnyDesk on the Hyper-V host and ran the ransomware again on day seven.

## Timeline of the INC ransomware intrusion

<figure>
  <img src="/assets/images/experimental/inc-ransomware-crushftp-attack-94-hours-timeline.svg" alt="Timeline of the INC ransomware intrusion from CrushFTP exploit on day 1 to Hyper-V encryption on day 7" width="1200" height="675" loading="lazy">
  <figcaption>The most damaging moment came after the first encryption, when recovery work reopened the door. Data: The DFIR Report.</figcaption>
</figure>

| Day | What happened | Key evidence |
|---|---|---|
| 1 to 2 | Exploit bursts from 185.196.8.195, crushicrush account created and used | Suricata alert fired more than 400 times over two days |
| 4 | SimpleHelp installed, discovery, credential theft, Zerologon, first and second Restic exfiltration | Service install, NetScan runs, restic-temp-pack files |
| 4 (late) | SimpleHelp hidden, tools and DonPAPI output deleted | Uninstall key edits, file deletion |
| 5 | Return via SimpleHelp, local admin backup created, INC runs on backup and file servers | Event IDs 4720 and 4732, INC-README.txt |
| 6 to 7 | Re-entry during recovery, AnyDesk on Hyper-V, encryption on Hyper-V | Later native Windows logs |

The DFIR Report also gives slightly different day labels in its summary and its hunting section for the first login and the SimpleHelp install. The table follows the hunting section, which ties each event to a day.

## How did the attacker steal credentials?

The report documents six credential sources. The overlap is the point: losing any one of them would not have stopped the attacker.

<figure>
  <img src="/assets/images/experimental/inc-ransomware-crushftp-attack-94-hours-credential-paths.svg" alt="Six credential theft methods in the INC ransomware attack, from Mimikatz to the Veeam database" width="1200" height="675" loading="lazy">
  <figcaption>Six independent routes to credentials meant that closing one would not have stopped the intrusion. Data: The DFIR Report.</figcaption>
</figure>

- **Mimikatz batch script.** A file named !start.cmd ran Mimikatz modules that dump logon passwords, elevate tokens and read the local SAM database, then wrote everything to Result.txt.
- **DonPAPI.** DonPAPI is a Python tool that remotely collects secrets protected by Windows DPAPI, browser passwords and SAM data. The attacker ran it with stolen hashes and collected SAM data from 45 hosts.
- **Browser databases.** WMI was used to make esentutl copy Chrome login databases on remote workstations.
- **NTDS.dit.** On a domain controller, the attacker made a volume shadow copy and copied out NTDS.dit, the Active Directory database, plus the SYSTEM hive, then archived them with 7-Zip.
- **Zerologon.** Despite already holding domain admin credentials, the attacker ran the 2020 Zerologon exploit (CVE-2020-1472) against a domain controller, resetting its machine account password.
- **Veeam.** On the backup server, encoded PowerShell ran a script built to pull credentials from the Veeam database.

## The numbers behind the intrusion

<figure>
  <img src="/assets/images/experimental/inc-ransomware-crushftp-attack-94-hours-key-numbers.svg" alt="Key figures from the INC ransomware intrusion: 94 hours, 5 GB, 45 hosts and 400 alerts" width="1200" height="675" loading="lazy">
  <figcaption>The exploit was noisy on the network, with more than 400 alerts, but noise is only useful if someone acts on it. Data: The DFIR Report.</figcaption>
</figure>

## What is CVE-2025-54309 and who is affected?

CVE-2025-54309 is a critical vulnerability in CrushFTP. NVD describes it this way: CrushFTP 10 before 10.8.5 and 11 before 11.3.4_23, when the DMZ proxy feature is not used, mishandle AS2 validation, which lets remote attackers get admin access over HTTPS. NVD scores it 9.8 and says it was exploited in the wild in July 2025.

CISA added it to the Known Exploited Vulnerabilities (KEV) catalog on 22 July 2025 with a due date of 12 August 2025. The DFIR Report describes the observed exploitation as a race condition triggered by paired requests, while NVD describes the root cause as AS2 validation. Both point to the same outcome: an outsider becomes a CrushFTP administrator.

### How do you check your exposure?

1. Find every CrushFTP instance, including test and partner-facing servers, and confirm the version is at least 10.8.5 or 11.3.4_23.
2. Note whether the DMZ proxy feature is in use. NVD's description says the flaw applies when it is not.
3. Review the CrushFTP user list for admin accounts nobody recognises, and compare their creation dates with first logins.
4. Review login-triggered jobs and recent uploads of executables.

If a server was unpatched at any time after July 2025, treat a clean version check as the start of the review, not the end.

## How do you detect this kind of attack?

The DFIR Report publishes a detailed Detection Engineering and Threat Hunting section. These are the checks with the best return, grouped by log source.

### CrushFTP and web logs

- Trace each new admin account to its first successful login, then to any uploads and job changes under that account.
- Look for a login-triggered job that runs a recently uploaded executable.
- On the network, the exploit bursts tripped Emerging Threats rule 2049265, which is labelled for an older CrushFTP bug, CVE-2023-43177. The label is wrong for this CVE, but the alert still caught the traffic. Do not dismiss it because the CVE number does not match.

### Windows endpoint logs

- **New RMM services:** pair service installation (System Event ID 7045) with the first outbound connection from that host. Any SimpleHelp or AnyDesk install you did not approve is an incident until proven otherwise.
- **Restricted Admin tampering:** Sysmon Event ID 13 setting DisableRestrictedAdmin to 0, followed by a type 10 RDP logon (Event ID 4624) with Restricted Admin enabled on the same host. In this case a ten-minute window caught eight of nine such pairs.
- **New local admins:** join Event ID 4720 (account created) with 4732 (added to Administrators).
- **Browser theft via WMI:** Sysmon Event ID 1 where WmiPrvSE.exe spawns a command line containing both esentutl.exe and Login Data.
- **Zerologon:** System Event ID 5805 and Security Event ID 4742 showing ANONYMOUS LOGON changing a domain controller's own computer account.

### Exfiltration and backup traffic

- Search Sysmon Event ID 11 for files named restic-temp-pack, whatever the writing executable is called. The report found 243 such records from winupdate.exe.
- Treat DNS lookups or TLS connections to wasabisys.com from file servers as a lead, then sum outbound bytes per host.
- Compare scheduled tasks that run PowerShell as SYSTEM with your approved backup jobs.

### MITRE ATT&CK techniques to map

The report maps the intrusion to more than 50 techniques. The most useful for coverage reviews are Exploit Public-Facing Application (T1190), Remote Access Software (T1219), Pass the Hash (T1550.002), OS Credential Dumping: NTDS (T1003.003), Exfiltration to Cloud Storage (T1567.002), Indicator Removal: File Deletion (T1070.004) and Data Encrypted for Impact (T1486).

Selected indicators from the report: exploit source 185.196.8.195, SimpleHelp C2 146.70.41.131, AnyDesk peer 45.227.254.134, and file names magick.exe, winupdate.exe, new.ps1, win.exe and INC-README.txt. Use [the full indicator list](https://thedfirreport.com/2026/12/14/crushftp-exploit-leads-to-data-exfiltration-and-inc-ransomware/) for blocking and retro-hunting.

## What should defenders do now?

1. **Patch or isolate CrushFTP.** Upgrade to 10.8.5 or 11.3.4_23 or later, and do not leave the admin web interface reachable from the internet.
2. **Audit CrushFTP accounts and jobs.** Remove unknown admins and check for login-triggered jobs that run binaries.
3. **Allowlist RMM tools.** Block SimpleHelp, AnyDesk and similar tools at the endpoint and proxy unless they are approved, and alert on new installs.
4. **Make Pass-the-Hash harder.** Alert on DisableRestrictedAdmin changes, use the Protected Users group and LAPS-style unique local admin passwords so one hash does not open many hosts.
5. **Patch domain controllers for Zerologon.** A 2020 fix still matters if any controller missed it.
6. **Protect backup credentials.** Isolate Veeam and other backup servers, and rotate the accounts stored in them after any intrusion.
7. **Watch for backup tools in the wrong place.** Restic, Rclone and similar tools running outside approved jobs, or talking to unapproved cloud storage, should page someone.
8. **Plan recovery as an active incident.** Before restoring, assume the attacker still has a way in. Revoke RMM access, reset privileged accounts and check for new local admins on every restored host.

The eighth point is the lesson most specific to this case. The attacker returned during recovery and caused a second round of damage.

## How does this compare with other INC ransomware cases?

INC's use of Restic was reported earlier. In January 2026, CSO Online covered research by Cyber Centaurs, which found Restic artifacts in INC intrusions and used them to locate S3-style storage holding stolen data from 12 unrelated US companies. Cyber Centaurs also said Restic binaries are often renamed, giving winupdate.exe as an example, the same name seen in this case.

| | DFIR Report case (Sept 2025) | Cyber Centaurs case (reported Jan 2026) |
|---|---|---|
| Entry point | CrushFTP CVE-2025-54309 | Not stated in the CSO summary |
| Remote access | SimpleHelp, then AnyDesk | AnyDesk listed in indicators |
| Exfiltration | Restic as winupdate.exe to Wasabi S3 | Restic to S3-style buckets, with traces on multiple hosts |
| Encryptor | INC ransomware (win.exe) | RainINC variant on a SQL Server |
| Notable outcome | Re-entry and re-encryption during recovery | Stolen data of 12 firms recovered from attacker storage |

The pattern is consistent: a legitimate backup tool, a renamed binary, and attacker-controlled cloud storage. That consistency is exactly what makes it huntable.

INC is not alone in leaning on admin tools. This site's coverage of [AdaptixC2 in real ransomware intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/) and the [SCKit worm that spread through ScreenConnect](/experimental/sckit-worm-screenconnect-msp-attack/) shows the same trend of legitimate remote access software doing the attacker's work.

## What it is not

This was not a sophisticated or novel attack. There was no custom malware apart from the encryptor, no zero-day at the time of the intrusion, and no evasion beyond renaming files and deleting tools.

That is the uncomfortable part: a KEV-listed CVE, a commercial RMM tool, Mimikatz, PsExec and a free backup utility were enough.

## Open questions

- **Who was the victim?** The report does not name the organisation, its sector or its size.
- **Was a ransom paid?** The report does not say, and it does not describe negotiations.
- **Which affiliate?** INC Ransom operates with affiliates, and the report does not attribute the intrusion to a named one.
- **Why the gap before day four?** The report records the first logins early and the SimpleHelp install later, but does not explain the pause.
- **Race condition or AS2 validation?** The DFIR Report and NVD describe the CrushFTP flaw differently. They agree on the result, not the mechanism.
- **Was the hypervisor crash caused by the ransomware?** The report records the crash after the second execution but does not state a cause.

## The bottom line

One internet-facing CrushFTP server, unpatched against a KEV-listed flaw, gave an INC ransomware affiliate a path to every domain controller, the backup server and the hypervisor in under four days. The tools were ordinary and the alerts were there. The case is a reminder to patch file transfer servers first, allowlist remote access tools, and treat recovery as part of the incident, because the attacker may still be inside.

## Sources

- [The DFIR Report: CrushFTP Exploit Leads to Data Exfiltration and INC Ransomware (14 December 2026)](https://thedfirreport.com/2026/12/14/crushftp-exploit-leads-to-data-exfiltration-and-inc-ransomware/)
- [All About Security: Über CrushFTP ins Netz, Angriff endet mit INC-Ransomware (14 December 2026)](https://www.all-about-security.de/ueber-crushftp-ins-netz-angriff-endet-mit-inc-ransomware/)
- [NVD: CVE-2025-54309](https://nvd.nist.gov/vuln/detail/CVE-2025-54309)
- [MITRE ATT&CK: INC Ransom, G1032](https://attack.mitre.org/groups/G1032/)
- [CSO Online: Ransomware gang's slip-up led to data recovery for 12 US firms (22 January 2026)](https://www.csoonline.com/article/4121134/ransomware-gangs-slip-up-led-to-data-recovery-for-12-us-firms.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
