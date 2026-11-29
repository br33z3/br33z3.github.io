---
title: "SignDrop Zero-Day: Microsoft's CLFS Fix Became the Bug"
short_title: "SignDrop Zero-Day"
description: "SignDrop is an unpatched Windows CLFS zero-day that turns a 2025 security fix into a path to SYSTEM. Who is exposed, how to check, and how to detect it."
date: 2026-11-29
order: 79
image: /assets/images/experimental/signdrop-windows-clfs-zero-day-detection.png
image_alt: "SignDrop zero-day, an unpatched Windows CLFS privilege escalation that abuses log file authentication"
tags: [SignDrop, Windows CLFS, privilege escalation, zero-day, Microsoft Defender, threat detection, vulnerability management]
tldr:
  - "SignDrop is a public, unpatched Windows local privilege escalation published on GitHub on 10 November 2026 by the researcher known as Nightmare Eclipse. It lets a standard user reach SYSTEM by abusing the CLFS log file authentication Microsoft added in October 2025."
  - "Systems are exposed when the CLFS authentication Mode registry value is 0 (enforced) or 1 (learning). Microsoft's mitigation applies to Windows 11 25H2 and 26H1 and Windows Server 2025, and the researcher tested 26H2."
  - "Microsoft told SecurityWeek it is investigating, that Defender detects and blocks the exploit, and that it has not seen exploitation in the wild. No CVE, patch or CISA KEV entry was reported by late November."
  - "Do not switch the mitigation off: it exists because CLFS parsing bugs were a favourite ransomware route. Hunt for the published behaviours and keep Defender and tamper protection on until Microsoft ships a fix."
faq:
  - q: "What is SignDrop?"
    a: "SignDrop is a Windows zero-day local privilege escalation in the Common Log File System driver, clfs.sys. A standard user can make a privileged process create a CLFS authentication file with SYSTEM rights, which the public proof of concept turns into a SYSTEM shell."
  - q: "Who discovered SignDrop?"
    a: "It was published on GitHub on 10 November 2026 under the account MSNightmare. SecurityWeek, Wccftech and IT-Connect identify the researcher as Abdelhamid Naceri, known as Nightmare Eclipse, who has released a series of Windows zero-days since April 2026."
  - q: "Is there a patch or CVE for SignDrop?"
    a: "Not as of late November 2026. ThreatDefence reported on 21 November that there was still no Microsoft advisory, CVE or patch, and the vulnerability was absent from CISA's KEV catalog version 2026.11.27."
  - q: "How do I check if my PC is vulnerable to SignDrop?"
    a: "Read the Mode value under HKLM\\SYSTEM\\CurrentControlSet\\Services\\CLFS\\Authentication. The researcher and several analyses say Mode 0 (enforced) and Mode 1 (learning) are vulnerable, while Mode 2 and 3, where the mitigation is disabled, are not affected by SignDrop."
  - q: "Should I disable CLFS authentication to stop SignDrop?"
    a: "No. Microsoft does not recommend disabling it, and the researcher warns that turning it off re-exposes systems to the CLFS memory corruption bugs the mitigation was built to stop. Ten CLFS flaws are already in CISA's KEV catalog."
  - q: "Is SignDrop exploited in the wild?"
    a: "Microsoft told SecurityWeek it had not observed exploitation in the wild, and Cyderes, which reproduced the exploit, found no evidence of attacks. The code has been public since 10 November, so that can change quickly."
  - q: "Does Microsoft Defender block SignDrop?"
    a: "Microsoft says Defender detects and blocks exploitation and alerts on the privilege escalation behaviour. Defensy reports that 42 of 71 VirusTotal engines flag the published binary, but a modified build may not be caught by signatures."
  - q: "Can SignDrop disable EDR or antivirus?"
    a: "The researcher claims the technique can be turned against any antimalware engine to bypass its self-protection. No source has independently verified that claim, and Wccftech explicitly calls it unverified."
---

Microsoft spent October 2025 closing one of Windows' busiest ransomware doors by making the CLFS driver check a signature on every log file. On 10 November 2026 a researcher published SignDrop, an exploit that uses that very signing step to jump from a standard user to SYSTEM.

In short: SignDrop is an unpatched Windows zero-day in the Common Log File System (CLFS) driver that abuses the log file authentication mitigation to create files as SYSTEM, which the public proof of concept turns into a SYSTEM shell. Machines with CLFS authentication in learning or enforcement mode are exposed. There is no CVE or patch yet, Microsoft says Defender blocks the published exploit, and no attacks have been reported.

* TOC
{:toc}

## What is SignDrop?

SignDrop is a local privilege escalation: a bug that lets someone who can already run code as a normal user gain higher rights, here SYSTEM, the most powerful account on a Windows machine. It was published on GitHub as MSNightmare/SignDrop on 10 November 2026, the same day as Microsoft's November Patch Tuesday.

The repository describes it as a "Common Log FileSystem Authentication 0day". According to the GitHub API, it had 515 stars and 137 forks by 29 November and carries the MIT licence. ThreatDefence reports that a C port appeared a day later, on 11 November.

### What is CLFS?

The Common Log File System is a general-purpose logging subsystem built into Windows. Its kernel driver, clfs.sys, parses log files with the .blf extension and their containers. Because that parsing happens in kernel mode, a malformed log file can corrupt kernel memory, and that has made CLFS a steady source of privilege escalation bugs.

### Who is Nightmare Eclipse?

SecurityWeek, Wccftech and IT-Connect identify the researcher as Abdelhamid Naceri, who publishes as Nightmare Eclipse and MSNightmare. The Hacker News reports a series of Windows and Defender exploits since April 2026, including RoguePlanet (CVE-2026-50656) and ShieldBreak (CVE-2026-69414), and says three earlier Defender flaws from the series were exploited in attacks. Nine days after SignDrop the same researcher released FastUnlock, covered in our piece on the [FastUnlock Windows 11 lock screen bypass](/experimental/fastunlock-windows-11-lock-screen-bypass-narrator/).

## Why did Microsoft add CLFS log authentication?

Because attackers kept using CLFS. CISA's Known Exploited Vulnerabilities (KEV) catalog, checked for this article at version 2026.11.27, lists 10 Windows CLFS flaws, and six of them are marked as used in ransomware campaigns.

The best known is CVE-2025-29824. Microsoft Threat Intelligence reported in April 2025 that the group it tracks as Storm-2460 exploited it as a zero-day, deployed the PipeMagic malware, and left ransom notes linked to RansomEXX against targets in the US, Venezuela, Spain and Saudi Arabia.

<figure>
  <img src="/assets/images/experimental/signdrop-windows-clfs-zero-day-detection-kev-by-year.svg" alt="Bar chart of Windows CLFS vulnerabilities added to CISA KEV each year from 2021 to 2026." width="1200" height="675" loading="lazy">
  <figcaption>Exploited CLFS bugs arrived every year until the authentication mitigation, then stopped; SignDrop targets that mitigation. Data: CISA KEV catalog 2026.11.27.</figcaption>
</figure>

### How the mitigation works

Microsoft's support article KB5056852, first published on 28 October 2025, describes the fix. Each CLFS log file gets an HMAC, a cryptographic code built from the file's data and a system-unique key that only Administrators and SYSTEM can read. If the code is missing or wrong, CLFS refuses to open the file. Next to each .blf file the driver keeps a companion file with the .cnpf extension, created with the same security settings as the file it protects.

The mitigation starts in learning mode, where CLFS still opens unsigned logs and adds codes to them. Microsoft says this adoption period lasts 90 days from the first boot with the new driver, after which the system switches to enforcement on its next start. The researcher points out that the last CLFS flaw entered KEV in May 2025 and argues the mitigation caused a sharp decline in exploited CLFS bugs. The KEV data fits that reading, though it does not prove cause.

## How does SignDrop work?

The flaw is a logic bug, not memory corruption. The researcher's write-up, SecurityWeek's summary and Defensy's analysis agree on the outline below. This is a conceptual description for defenders, not a recipe.

<figure>
  <img src="/assets/images/experimental/signdrop-windows-clfs-zero-day-detection-attack-chain.svg" alt="Five-stage diagram of the SignDrop chain from a user-created CLFS log to a SYSTEM shell." width="1200" height="675" loading="lazy">
  <figcaption>SignDrop gets a privileged process to do the file write for it, so CLFS's access checks pass. Data: researcher README, SecurityWeek, Defensy.</figcaption>
</figure>

### The chain at a high level

1. A standard user creates a CLFS log and attaches an extra container whose path the user chooses. At this point CLFS correctly checks access in the user's own context.
2. When a log is opened, CLFS also opens its associated containers. The researcher found that if a container is empty, CLFS signs it and creates the .cnpf file whether or not one already exists.
3. Opening a CLFS log needs no special flags, only the right path. The proof of concept uses object manager symbolic links to steer Microsoft Defender, through its signature update RPC interface, into opening the prepared log.
4. Defender runs as SYSTEM, so the new authentication file is created with SYSTEM's authority at a path the attacker picked, while keeping a file permission set the attacker controls.
5. The public code turns that file write into code execution as SYSTEM. Defensy and IT-Connect report that it drops a DLL that a Windows component loads with high privileges.

### Why the researcher says it can turn off security tools

Because the file write comes from the antimalware engine's own process, the researcher argues that an EDR's kernel driver would see a request from a trusted process and allow it, so the same trick could defeat tamper protection in any product. Wccftech notes this claim is unverified. No vendor has confirmed it, and Microsoft says Defender blocks the published exploit.

## Who is affected by SignDrop?

Exposure depends on one registry value, documented by Microsoft and repeated in every analysis: `HKLM\SYSTEM\CurrentControlSet\Services\CLFS\Authentication`, value `Mode`.

| Mode | Meaning (Microsoft KB5056852) | SignDrop exposure |
|---|---|---|
| 0 | Enforced | Vulnerable |
| 1 | Learning | Vulnerable |
| 2 | Disabled by an administrator | Not affected by SignDrop |
| 3 | Disabled automatically by the system | Not affected by SignDrop |

Sources: Microsoft KB5056852 for the meanings; researcher README, The Hacker News and FixLane for exposure.

### Which Windows versions?

Microsoft lists the mitigation for Windows 11 25H2, Windows 11 26H1 and Windows Server 2025. The researcher tested Windows 11 26H2, a 26H2 Experimental build and Windows Server 2025 Experimental. Defensy reports that Cyderes reproduced it on Windows 11 25H2, and that Sungyup Nam of 78researchlab confirmed it on 26H2.

The researcher estimates that 80 percent of the world's Windows installations are vulnerable. That is the researcher's own figure. SecurityWeek repeats it without verification and Wccftech calls it unverified; since the mitigation only ships on recent Windows 11 and Server 2025 builds, treat it as a guess.

### How to check exposure across a fleet

- Query the `Mode` value on every Windows 11 and Server 2025 host with your management or EDR tooling. FixLane suggests a read-only registry query plus `winver` and `Get-HotFix` to record build and updates.
- Note hosts where Microsoft Defender is not the active antivirus. The public chain uses Defender, and The Hacker News reports that Defender must be enabled for it to work, so other antimalware engines are an untested question, not a safe answer.
- Prioritise multi-user systems: terminal servers, VDI pools and shared workstations where a standard user account is easy to get.

<figure>
  <img src="/assets/images/experimental/signdrop-windows-clfs-zero-day-detection-key-numbers.svg" alt="Four headline figures about SignDrop, including the 90-day learning period and 10 CLFS KEV entries." width="1200" height="675" loading="lazy">
  <figcaption>A public exploit, a 90-day fuse on every new install and no CVE yet is why SignDrop matters despite needing local access. Data: GitHub API, Microsoft, CISA KEV, Defensy.</figcaption>
</figure>

## Is SignDrop exploited in the wild?

Not according to any source so far. Microsoft told SecurityWeek on 13 November that it is investigating, will update affected products, and has not observed exploitation in the wild. Cyderes, which compiled and ran the proof of concept, also found no evidence of attacks.

The catch is reliability, and the sources disagree. Cyderes and Defensy report a working SYSTEM shell. The Hacker News reports that Heewon Song of the PurpleHound team found it works but does not run reliably enough for operational use. Expect that gap to close: local privilege escalation is exactly what ransomware affiliates bolt onto an initial foothold.

## Timeline

<figure>
  <img src="/assets/images/experimental/signdrop-windows-clfs-zero-day-detection-timeline.svg" alt="Timeline from the CVE-2025-29824 ransomware attacks in 2025 to SignDrop in November 2026." width="1200" height="675" loading="lazy">
  <figcaption>The mitigation that stopped a run of exploited CLFS bugs is now the attack surface. Data: Microsoft, CISA KEV, SecurityWeek, ThreatDefence.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| 8 Apr 2025 | CVE-2025-29824 patched after ransomware use by Storm-2460 | Microsoft |
| 13 May 2025 | Last CLFS flaws added to KEV (CVE-2025-32701, CVE-2025-32706) | CISA KEV |
| 28 Oct 2025 | CLFS log authentication ships (KB5056852) | Microsoft |
| 10 Nov 2026 | SignDrop proof of concept published | GitHub API, Wccftech |
| 11 Nov 2026 | C port of the exploit appears | ThreatDefence |
| 13 Nov 2026 | Microsoft: investigating, Defender blocks it, no attacks seen | SecurityWeek |
| 21 Nov 2026 | Still no advisory, CVE or patch | ThreatDefence |

## How do you detect SignDrop?

Start with the behaviour Microsoft itself says it alerts on: a jump from a standard user to SYSTEM. The indicators below come from ThreatDefence and Defensy; both warn that file names in the public code are trivial to change, so weight behaviour over names.

### Log sources

- Microsoft Defender for Endpoint tables: DeviceProcessEvents, DeviceFileEvents, DeviceRegistryEvents, DeviceImageLoadEvents and DeviceEvents (ThreatDefence).
- The Microsoft Defender Operational event log, especially event 5001 (real-time protection disabled), 5013 (tamper protection blocked a change) and 2001 (definition update failed).
- Any EDR telemetry that records file creation, image loads and process integrity levels.

### Behaviours to hunt

- **.cnpf files in odd places.** Authentication files whose names do not match a .blf, that sit in system or program folders, or that are written by security software.
- **Defender update RPC from the wrong caller.** Defensy flags calls to Defender's signature update interface from any process other than MsMpEng.exe.
- **Symbolic link churn.** Several object manager links created and retargeted quickly under \BaseNamedObjects\Restricted.
- **Unexpected DLL loads.** Defensy lists hid.dll written to a Microsoft Shared ink folder with standard-user permissions and loaded by consent.exe as an indicator of the public chain.
- **Integrity jumps.** SYSTEM-level shells whose parent is a medium or low integrity user process.
- **Silenced sensors.** Hosts that stop reporting or lose real-time protection shortly after a user logon.
- **Public-code artefacts.** A temporary folder prefixed SigDrop_ under the user's temp directory, and the PoC binary, which Defensy says 42 of 71 VirusTotal engines detect. ThreatDefence publishes the SHA-256.

### ATT&CK techniques

Defensy maps the core of SignDrop to T1068 (Exploitation for Privilege Escalation), with DLL hijacking and side-loading (T1574.001, T1574.002) and UAC bypass (T1548.002) for the payload stage. Those mappings are Defensy's own; the other sources publish none.

## How do you mitigate SignDrop?

There is no fix, so the job is to limit who can run code locally and to make sure detection works.

1. **Do not disable CLFS authentication.** Microsoft does not recommend it, and the researcher warns it brings back the memory corruption bugs behind 10 KEV entries. Setting Mode to 2 trades a blocked-by-Defender exploit for a class of bugs ransomware groups already used.
2. **Keep Defender on, updated and tamper protected.** Microsoft says Defender detects and blocks exploitation. Confirm cloud-delivered protection and tamper protection are enabled and that definitions are current.
3. **Reduce local code execution.** Application control (App Control for Business or AppLocker) stops unknown binaries such as the compiled PoC from running in the first place.
4. **Remove standard-user footholds on shared systems.** Review who can log on to terminal servers, VDI and jump hosts, since SignDrop needs local execution.
5. **Deploy the hunts above** and alert on Defender events 5001 and 5013.
6. **Watch the MSRC Security Update Guide** for a CLFS fix and patch quickly when it lands; Microsoft has said it will update affected products.

Defensy also suggests restricting standard accounts' access to Defender's RPC endpoint. No source reports testing that, so treat it as an idea to evaluate in a lab, not a control.

## How does SignDrop compare with earlier CLFS bugs and FastUnlock?

| | SignDrop | CVE-2025-29824 | FastUnlock |
|---|---|---|---|
| Disclosed | 10 Nov 2026 | 8 Apr 2025 | 19 Nov 2026 |
| Bug type | Logic flaw in log authentication | Use-after-free in clfs.sys | Lock screen logic via Narrator |
| Access needed | Local code as standard user | Local code as standard user | Physical access to booted PC |
| Result | SYSTEM | SYSTEM | Limited WsiAccount |
| Exploited in the wild | Not reported | Yes, ransomware | Not reported |
| Patch | None yet | Fixed April 2025 | None at disclosure |

Sources: Microsoft, CISA KEV, SecurityWeek, our FastUnlock coverage.

The pattern matters. Older CLFS bugs were memory corruption in log parsing; SignDrop needs no corruption at all, which tends to make logic bugs more stable once refined. Like the [GodDamn EDR killer](/experimental/goddamn-edr-killer-61-vulnerable-drivers/), its pitch to attackers is less about the privilege gain than about switching off defences on the way.

## Open questions

- **When will Microsoft patch, and with what CVE?** Microsoft has only said it is investigating.
- **Does it really beat other EDRs?** The cross-vendor tamper protection claim is untested in public.
- **How reliable is it?** Cyderes and Defensy report success; PurpleHound found it unreliable.
- **How many machines are exposed?** The 80 percent figure is an estimate. Real exposure depends on build mix and Mode values, which only your own inventory can answer.
- **Which file is actually written?** ThreatDefence's update describes the dropped file in terms that do not fully match other descriptions of the .cnpf redirect, so hunt broadly.

## The bottom line

SignDrop shows that a mitigation can become attack surface: the HMAC check that ended a run of exploited CLFS bugs now gives a standard user a SYSTEM file write. It needs local access, has no reported attacks and Defender blocks the public build, but the code is open, a fix is not. Check your Mode values, keep the mitigation and Defender's tamper protection on, hunt for the published behaviours and patch the moment Microsoft ships.

## Sources

- [MSNightmare/SignDrop on GitHub (researcher write-up)](https://github.com/MSNightmare/SignDrop)
- [Microsoft Support: Common Log File System (CLFS) authentication mitigation, KB5056852](https://support.microsoft.com/en-us/servicing/os/windows/2025/03/common-log-file-system-clfs-authentication-mitigation)
- [SecurityWeek: Nightmare Eclipse drops Windows zero-day exploit SignDrop](https://www.securityweek.com/nightmare-eclipse-drops-windows-zero-day-exploit-signdrop/)
- [The Hacker News: New SignDrop zero-day exploit turns Windows CLFS security feature into SYSTEM access](https://thehackernews.com/2026/11/new-signdrop-zero-day-exploit-turns.html)
- [Wccftech: SignDrop turns Microsoft's own security fix against itself](https://wccftech.com/windows-11-signdrop-zero-day-exploit-turns-microsofts-own-security-fix-against-itself-grants-system-privileges/)
- [Defensy: SignDrop, privilege escalation via Windows CLFS](https://defensy.io/en/2026/11/13/signdrop-privilege-escalation-windows-clfs/)
- [ThreatDefence: Windows SignDrop CLFS zero-day, mitigation and hunting](https://threatdefence.com/article/windows-signdrop-clfs-zero-day-privilege-escalation-hunting)
- [IT-Connect: SignDrop zero-day hijacks Windows CLFS protection](https://www.it-connect.tech/signdrop-zero-day-flaw-hijacks-windows-clfs-protection-to-gain-system-rights/)
- [The Cyber Express: SignDrop zero-day exploit abuses CLFS](https://thecyberexpress.com/signdrop-zero-day-exploit-clfs-authentication/)
- [FixLane: Windows CLFS zero-day SignDrop, no patch](https://fixlane.poparecon.com/guides/windows-clfs-zero-day-signdrop)
- [Microsoft Security Blog: Exploitation of CLFS zero-day leads to ransomware activity (April 2025)](https://www.microsoft.com/en-us/security/blog/2025/04/08/exploitation-of-clfs-zero-day-leads-to-ransomware-activity/)
- [CISA Known Exploited Vulnerabilities catalog (JSON feed, version 2026.11.27)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
