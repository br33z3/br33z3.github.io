---
title: "OutsideIn: Windows 11 Locks Admins Out, One Right Gets In"
short_title: "OutsideIn Bypass"
description: "OutsideIn is an undocumented Windows 11 anti-tamper feature that locks even admins out of a process, no driver needed. A researcher bypassed it with one right."
date: 2026-12-02
order: 218
image: /assets/images/experimental/outsidein-windows-11-anti-tamper-bypass.png
image_alt: "OutsideIn Windows 11 anti-tamper feature locking administrators out of a protected process"
tags: [OutsideIn, Windows 11, anti-tamper, process protection, anti-cheat, EDR, Windows internals]
tldr:
  - "OutsideIn is an undocumented Windows 11 feature, first described in public detail by researcher Samuel Vespalec on 1 December 2026, that lets an ordinary process lock other user-mode software, including admin tools, out of its memory."
  - "It needs no driver, no admin rights and no code signing: one extra attribute at process creation turns it on. Microsoft's September 2026 Windows SDK added the matching structures without explaining them."
  - "Vespalec bypassed it without admin: the owner keeps the suspend/resume right, which is enough to attach as a debugger, and the kernel then hands the debugger a full-access handle. A stricter DACL closes that path."
  - "Defenders should care because malware can opt in too. Vespalec warns it can hide its memory from most user-mode tools, so EDR and forensic teams should learn to spot protected processes now."
faq:
  - q: "What is OutsideIn in Windows 11?"
    a: "OutsideIn is the name of an undocumented Windows 11 anti-tamper feature found in Microsoft's public kernel symbols. A process started with a special creation attribute refuses memory, thread and handle access to other user-mode processes, including ones running as administrator."
  - q: "Which Windows versions have OutsideIn?"
    a: "According to researcher Samuel Vespalec, it is present on Windows 11 24H2 or newer when updated to September 2026 or later. He reverse engineered it on kernel build 10.0.26100.9974. Microsoft's Windows SDK build 10.0.28000.2957, released in September 2026, added the related structures."
  - q: "Does OutsideIn need admin rights or a driver?"
    a: "No. Vespalec reports that any ordinary process can turn it on for a child process with one creation attribute, with no driver, no elevation and no code signing check on the caller. Turning it on for every launch of an executable through the registry does need admin."
  - q: "Can an administrator still read a process protected by OutsideIn?"
    a: "Not from user mode in Vespalec's tests. Administrators could only terminate, suspend and query the process. SYSTEM could still read memory and duplicate handles, and kernel drivers are exempt from the check entirely."
  - q: "How was OutsideIn bypassed?"
    a: "Vespalec found that the owning user and administrators keep the suspend and resume right, which is the only right a debugger attach needs. The kernel then opens the process for the debugger without applying the new check, so the debugger receives a handle with full memory access."
  - q: "How do you fix the OutsideIn debugger bypass?"
    a: "Vespalec's fix is to start the protected process with a restrictive DACL that removes the suspend and resume right from the owning user. With OutsideIn active, the user can no longer rewrite that DACL, which closes the debugger path."
  - q: "Can malware use OutsideIn to hide from security tools?"
    a: "Vespalec says yes in principle: malware can pass the same attribute and hide its memory from most user-mode tools, even ones running as admin. No in-the-wild abuse has been reported in the sources reviewed for this article."
  - q: "How can defenders detect a process protected by OutsideIn?"
    a: "Query the process token for the new tamper protection information class, which any user can do on Vespalec's account. Also watch for an AntiTamperOptions value under any Image File Execution Options key and for process opens failing with status 0xC00001C0."
---

Windows 11 now ships a switch that lets any ordinary program lock administrators out of its memory, and it needs no driver to do it. A researcher found the undocumented feature, called OutsideIn, and on 1 December 2026 published a way back in that needs no admin rights at all.

In short: OutsideIn is a Windows 11 anti-tamper feature that refuses memory, thread and handle access to other user-mode processes, but Samuel Vespalec showed that the process owner keeps one right, suspend and resume, that is enough to attach as a debugger and receive a full-access handle from the kernel. Microsoft has not documented the feature beyond a list of new structures in its September 2026 SDK.

* TOC
{:toc}

## What is OutsideIn in Windows 11?

OutsideIn is the internal name of a process protection feature that Vespalec found in Microsoft's public symbols for the Windows kernel. A process started with one extra creation attribute becomes off limits to other user-mode software: they cannot read or write its memory, create threads in it, duplicate its handles or touch its thread contexts.

Vespalec, who says he works in game security, described it in a long write-up titled "Windows 11 Quietly Added a Way to Lock Admins Out of Your Process, and I Broke It", and released a proof-of-concept tool on GitHub under the MIT licence. The GitHub repository was created on 26 November 2026 and had 7 stars at the time of writing.

A user-mode process is any normal program, as opposed to code running inside the Windows kernel. Until now, an administrator with the debug privilege could open almost any user-mode process. OutsideIn changes that default.

<figure>
  <img src="/assets/images/experimental/outsidein-windows-11-anti-tamper-bypass-key-numbers.svg" alt="Four figures: attribute 36, no driver needed, one right to bypass, SDK support added in 2026" width="1200" height="675" loading="lazy">
  <figcaption>One creation attribute turns the protection on, and one leftover access right turns it off. Data: Samuel Vespalec, Microsoft Windows SDK release notes.</figcaption>
</figure>

### Is OutsideIn an official Microsoft feature?

Partly. Microsoft's Windows SDK release notes for build 10.0.28000.2957, released in September 2026, list new "anti-tamper and process isolation support". That entry names an isolation configuration structure passed at process creation, anti-tamper policy definitions, a new anti-tamper SID authority, new token information classes such as TokenHasTamperProtection, and a new process attribute called PROC_THREAD_ATTRIBUTE_ISOLATION_CONFIGURATION.

The release notes stop at a list of names. Microsoft's documentation page for the process attribute API does not describe the new attribute, and the word OutsideIn does not appear in the release notes at all. We found no Microsoft statement about what the feature is for.

### Who found it first?

Vespalec credits researcher Connor McGarr with spotting the feature in an August 2026 Insider Preview build. The open-source header project phnt, used by System Informer, added the raw values in the following weeks; its copy of the security header now lists TokenHasTamperProtection, TokenAppIdentitySid and TokenAppInstanceSid. Vespalec's contribution is the full reverse engineering, the access rules and the bypass.

<figure>
  <img src="/assets/images/experimental/outsidein-windows-11-anti-tamper-bypass-timeline.svg" alt="Timeline from the August 2026 Insider build sighting to the December 2026 write-up and bypass" width="1200" height="675" loading="lazy">
  <figcaption>The structures were public in the SDK for about three months before anyone explained what they do. Data: Samuel Vespalec, Microsoft, GitHub.</figcaption>
</figure>

## How does OutsideIn work?

According to Vespalec, the protection is switched on by passing attribute number 36 when a process is created. The kernel copies the requested policy into its own anti-tamper structure and stamps the new process with two new security identifiers under a new authority, S-1-20.

A security identifier (SID) is the ID Windows uses to decide who may access an object. The first new SID is an app identity, derived from a SHA-256 hash of the executable plus its volume serial and file ID. The second is a per-instance SID from a global counter. Vespalec reports that the image hash is cached in an NTFS extended attribute.

### What can the policy control?

The policy has several groups of bits, named in Microsoft's public symbols: whether protection is enabled, whether debugging is allowed, user interface rules, inheritance rules for child processes, and signing requirements for the process and its libraries.

Vespalec notes the limits of his own testing. The debugging bit and the user interface bits changed nothing he could observe, and he did not test the signing bits at all. In his Hacker News post he asked others to report what those bits do.

### How is it turned on?

There are two ways, per Vespalec:

- **At process creation.** Any process can start a child with the attribute. No admin rights, no driver and no code signing check on the caller are required.
- **Through the registry.** A value named AntiTamperOptions under an Image File Execution Options key protects every launch of that executable name. Writing that key needs admin.

### What does it block?

Access is decided by an allow-list built from mandatory access entries. If a caller asks for even one right that its row does not grant, the whole open fails with a new status code, 0xC00001C0, rather than the usual access denied error.

Beyond memory and handles, Vespalec found that window messages sent with PostMessage and SendMessage fail, simulated keyboard and mouse input reports success but never arrives, and hook libraries are never loaded. Finding the window and reading its title still work. He expects hardware input devices to get through, since they do not go through these software paths.

## Who can still access a protected process?

Not everyone is locked out equally. Vespalec published the access mask each kind of caller receives, and tested them with System Informer and WinDbg.

<figure>
  <img src="/assets/images/experimental/outsidein-windows-11-anti-tamper-bypass-access-tiers.svg" alt="Access tiers from kernel drivers down to ordinary users for an OutsideIn protected process" width="1200" height="675" loading="lazy">
  <figcaption>Administrators drop to terminate, suspend and query, while SYSTEM and antimalware services keep memory reads. Data: Samuel Vespalec, tests on build 26100.9974.</figcaption>
</figure>

| Caller | What it keeps, per Vespalec |
|---|---|
| Same user, same instance | Full access |
| WinTcb protected process | Memory read and write, no thread creation |
| Antimalware protected process light | Memory read, terminate, suspend, query, change DACL and owner |
| SYSTEM | Memory read, duplicate handles, terminate, suspend, query |
| Administrators and the owning user | Terminate, suspend, query |
| Everyone | Limited query |
| Kernel-mode drivers | Not checked at all |

Two rows matter most for defenders. The debug privilege no longer helps an administrator reach a protected target. And security products that run as antimalware protected services keep memory read access, so a well-built EDR is not blinded by default.

## How was OutsideIn bypassed?

The flaw is a missing check on one old code path. The owning user and administrators keep the suspend and resume right, and Vespalec found that this is the only right the kernel's debugger attach routine needs on the target.

That attach path only checks the older protected process rules, which know nothing about OutsideIn. The kernel then opens the process and its first thread for the debugger in kernel mode, which skips the new mandatory check. The result, per Vespalec, is that the debugger receives a handle with memory read and write, thread creation, handle duplication and thread context rights.

<figure>
  <img src="/assets/images/experimental/outsidein-windows-11-anti-tamper-bypass-debugger-path.svg" alt="Five-step diagram of how a debugger attach turns a suspend right into full access" width="1200" height="675" loading="lazy">
  <figcaption>The new check guards the front door, but the debugger attach path opens a side door in kernel mode. Data: Samuel Vespalec.</figcaption>
</figure>

### Why do normal debuggers still fail?

Vespalec explains that common debuggers ask for memory rights before they attach, so they are refused at that first step. His tool goes straight to the attach, and it works without elevation.

### Is the bypass a vulnerability?

The write-up does not say whether Vespalec reported it to Microsoft, and we found no CVE or Microsoft response. Whether Microsoft treats it as a security boundary is unknown. For a related case, our article on the [.NET one-bit code integrity bypass](/experimental/net-code-integrity-bypass-single-bit/) covers how Project Zero reported that Microsoft treats protected process light bypasses as out of scope for security fixes.

## How do you harden OutsideIn against the bypass?

Vespalec's fix is to give the protected process a restrictive DACL at creation. A DACL is the list of who may do what to an object. His version grants the owning user only query, terminate and wait rights, and gives SYSTEM full access.

On its own, a DACL is weak, because the owner can rewrite it. Combined with OutsideIn, the attempt to change the DACL or the owner is refused, so the debugger path stays closed. His tool calls this the harden option. Two exceptions remain: the launching process still gets a suspend and resume handle back from process creation, and SYSTEM keeps its access.

## Who is affected and why does it matter?

### Game anti-cheat developers

Vespalec frames OutsideIn mostly as a tool for anti-cheat. Today, anti-cheat products often load kernel drivers to filter handle requests with ObRegisterCallbacks, a kernel routine that Microsoft documents as requiring a signed kernel binary. OutsideIn offers part of that protection from user mode. He is also clear about its limits: a cheater can start the game without the attribute or under a debugger, and any DLL the game loads has full access.

### Defenders and EDR teams

The bigger concern for defenders is the reverse case. Vespalec writes that malware can pass the exact same attribute and hide its memory from most user-mode tools, including ones running as admin. That affects incident responders who dump process memory, analysts using user-mode tools, and any security product that does not run as a protected antimalware service.

### What about attackers with admin?

OutsideIn is a user-mode control. Vespalec notes that kernel-mode callers skip the check entirely, so an attacker with admin and a vulnerable driver gets around it. That is the same playbook covered in our piece on the [GodDamn EDR killer and its 61 drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/).

## How does OutsideIn compare with other process protections?

| | OutsideIn | Protected process light (antimalware) | Kernel handle callbacks |
|---|---|---|---|
| Who can use it | Any process, per Vespalec | Vendors with an ELAM driver and signed binaries | Signed kernel drivers |
| Driver needed | No | Yes, an ELAM driver | Yes |
| Admin locked out of memory | Yes, in user mode | Yes, writes and thread injection | Depends on the driver |
| Documented | Names only, in the SDK | Yes, since Windows 8.1 | Yes, since Vista SP1 |
| Known bypass | Debugger attach, per Vespalec | Kernel access | Kernel access |

Microsoft's documentation says antimalware protected services need an Early Launch Anti-Malware (ELAM) driver that lists the signing certificates, and that non-protected processes cannot inject threads or write to their memory. OutsideIn gives a weaker but far cheaper version of that to any program.

It is also a different kind of trick from techniques like [Process Parameter Poisoning](/experimental/process-parameter-poisoning-p3-edr-evasion/), which hides code from EDR inspection. OutsideIn does not hide anything from the kernel; it hides memory from other user-mode tools.

## How do you detect OutsideIn?

Vespalec's post gives three checks. None of the sources publish ETW events, Sigma rules or a MITRE ATT&CK mapping for this feature.

### Check whether a process is protected

Open the process with limited query rights, open its token, and ask for token information class 53, TokenHasTamperProtection. A non-zero value means the process is protected. Vespalec says limited query is open to everyone, so a low-privilege inventory script can sweep a whole host. On builds without the feature, classes 53 to 55 return an invalid class error, which also tells you whether a machine supports it.

### Watch the registry

Alert on any AntiTamperOptions value created under an Image File Execution Options key. Writing it needs admin, and legitimate use should be rare. Use your EDR's registry telemetry or object access auditing on that key.

### Watch for the new error code

Process opens failing with status 0xC00001C0 instead of the usual access denied are a sign that a target is protected. Tools that call the native API see the raw status. A memory dump or scan that suddenly fails on one process is worth a second look.

### Hunting ideas

- Inventory protected processes across the fleet and compare against known software such as games with anti-cheat.
- Flag protected processes running from user-writable paths, unsigned binaries, or with unusual parents.
- Flag debugger attach activity from non-debugger tools against protected processes, since that is the bypass path.

## What should defenders do now?

1. **Inventory first.** Run a token query sweep on Windows 11 24H2 hosts patched to September 2026 or later and record which processes are protected.
2. **Treat unknown protected processes as suspicious.** A protected process that is not a game, a security tool or a known vendor product deserves triage.
3. **Monitor the IFEO key.** Add an alert for AntiTamperOptions under any Image File Execution Options key.
4. **Check your tooling.** Confirm your EDR runs as a protected antimalware service and can still read protected processes, and test your memory acquisition tools against a protected process in a lab.
5. **Plan for kernel or SYSTEM collection.** Per Vespalec's table, SYSTEM can still read memory, so collection that runs as SYSTEM or through a kernel driver keeps working.
6. **Keep blocking vulnerable drivers.** The easiest route around OutsideIn for an admin-level attacker is the kernel, so the vulnerable driver blocklist matters even more.

## What is still unknown?

- **Microsoft's intent.** Microsoft has not documented the feature or said who it is for. Anti-cheat is Vespalec's reading, not Microsoft's.
- **The untested bits.** The signing bits were not tested, and the debugging and user interface bits had no visible effect in Vespalec's tests. They may do more on later builds.
- **Disclosure.** The write-up does not mention a report to Microsoft, and there is no CVE or patch for the debugger path.
- **Real-world abuse.** No source reviewed reports malware using OutsideIn yet. The risk is stated as a possibility.
- **Independent replication.** All behaviour details come from one researcher on one kernel build, 10.0.26100.9974. Microsoft's SDK confirms the feature exists, not how it behaves.

## The bottom line

OutsideIn lets any Windows 11 program shut administrators out of its memory without a driver, and the first public analysis found that one leftover right, suspend and resume, reopens the door through a debugger attach. For defenders the practical point is simple: start counting protected processes on your fleet now, because the same switch that protects a game can hide malware from your user-mode tools.

## Sources

- [Samuel Vespalec: Windows 11 Quietly Added a Way to Lock Admins Out of Your Process, and I Broke It](https://vespalec.com/blog/outside-in/)
- [GitHub: svespalec/OutsideIn proof of concept](https://github.com/svespalec/OutsideIn)
- [Microsoft Learn: Windows SDK release notes](https://learn.microsoft.com/en-us/windows/apps/windows-sdk/release-notes)
- [Microsoft Learn: UpdateProcThreadAttribute function](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-updateprocthreadattribute)
- [Microsoft Learn: Protecting anti-malware services](https://learn.microsoft.com/en-us/windows/win32/services/protecting-anti-malware-services-)
- [Microsoft Learn: ObRegisterCallbacks function](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/wdm/nf-wdm-obregistercallbacks)
- [System Informer phnt: ntseapi.h](https://github.com/winsiderss/systeminformer/blob/master/phnt/include/ntseapi.h)
- [Hacker News discussion](https://news.ycombinator.com/item?id=50715768)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
