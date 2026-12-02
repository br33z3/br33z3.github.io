---
title: "PPLhost: Admin to PPL on Windows 11, No Driver Needed"
short_title: "PPLhost PPL Bypass"
description: "PPLhost is Unit 42's new proof of concept that turns Windows 11 admin rights into PPL access to dump LSASS and kill EDR, no driver needed. No patch is coming."
date: 2026-12-02
order: 221
image: /assets/images/experimental/pplhost-edr-tampering-ppl-bypass.png
image_alt: "PPLhost proof of concept turning Windows 11 admin rights into Protected Process Light access"
tags: [PPLhost, Protected Process Light, EDR tampering, LSASS, Unit 42, Windows security, credential dumping]
tldr:
  - "PPLhost is a proof of concept published by Palo Alto Networks Unit 42 on 1 December 2026 that turns local admin rights on Windows 11 into code running at Protected Process Light (PPL) level, without loading a kernel driver."
  - "It has two techniques: downgrading the Telephony service to an old, Microsoft-signed DLL with a known bug (CVE-2024-26230), and running an old svchost.exe that still accepts a custom service entry point."
  - "With PPL access the tool can dump LSASS memory and suspend or terminate protected security agents. Unit 42's screenshots show Windows Defender being terminated."
  - "Microsoft told Unit 42 the techniques do not cross a security servicing boundary because they need admin rights, so no patch is expected. Defenders must rely on detection, Credential Guard and removing standing admin rights."
faq:
  - q: "What is PPLhost?"
    a: "PPLhost is a proof-of-concept tool released by Palo Alto Networks Unit 42 on 1 December 2026. It shows two ways an attacker who already has local admin on Windows 11 can run code at Protected Process Light level and then dump LSASS or stop protected EDR processes, without a kernel driver."
  - q: "Where is the PPLhost code on GitHub?"
    a: "The code sits in the PPLhost folder of the PaloAltoNetworks/Unit42-Threat-Intelligence-Article-Information repository, which Unit 42 uses for article material. The repository is released under the Unlicense and had 124 stars on 2 December 2026."
  - q: "What is Protected Process Light (PPL) in Windows?"
    a: "PPL is a Windows protection level that stops other processes, even ones running as administrator, from opening dangerous handles to a protected process. Windows uses it for LSASS when LSA protection is on, and security vendors use the Anti-Malware PPL level for their agents."
  - q: "Does PPLhost need admin rights?"
    a: "Yes. Both techniques must run from an elevated prompt because they change service registry settings and install files. PPLhost does not give an attacker admin; it removes the extra barrier PPL puts between an admin and protected processes."
  - q: "Will Microsoft patch PPLhost?"
    a: "Microsoft told Unit 42 that because the techniques require admin rights, they do not cross a security servicing boundary. No CVE was issued for the new techniques, so defenders should not wait for a fix."
  - q: "Is PPLhost being used by attackers?"
    a: "Unit 42 presents PPLhost as its own research and does not report any use in the wild. The code is public, so defenders should assume the techniques can be copied."
  - q: "How do you detect PPLhost-style attacks?"
    a: "Unit 42 recommends watching for changes to ServiceDll and other critical service settings, svchost.exe starting from an unusual path, and handles being opened to sensitive processes such as LSASS. Dump files appearing in unexpected folders are another strong signal."
  - q: "Does Credential Guard stop PPLhost?"
    a: "Credential Guard does not stop the PPL bypass itself. It moves NTLM hashes and Kerberos TGTs into an isolated process, so an LSASS dump made with PPLhost should not contain those secrets. It does nothing for the EDR-killing side."
---

An attacker with admin rights on Windows 11 is supposed to hit a wall when they try to read LSASS or kill a protected EDR agent. Unit 42 just published code that walks around that wall twice, with no kernel driver, and Microsoft says it will not be patched.

PPLhost is a proof of concept from Palo Alto Networks Unit 42, first published on 1 December 2026 in a post by researchers Eli Birkan and Oriel Cochavi, with the code in the `PaloAltoNetworks/Unit42-Threat-Intelligence-Article-Information` repository on GitHub (folder `PPLhost`, pushed on 30 November). The PPLhost tool takes a local administrator to Protected Process Light (PPL) level on Windows 11 and uses that access to dump LSASS and suspend or terminate protected processes such as Windows Defender. It has no release version number; it is a research drop, not a maintained product.

* TOC
{:toc}

## What is PPLhost?

PPLhost is a set of two "Admin to PPL" primitives, which is how its own README describes them: ways to go from an elevated administrator to code running inside a process with PPL protection. The README calls them driverless, and that is the point. Most public ways past PPL today rely on loading a vulnerable kernel driver.

The tool does not give anyone admin rights. It removes the extra layer that is meant to protect the most sensitive processes after an admin account has already fallen.

<figure>
  <img src="/assets/images/experimental/pplhost-edr-tampering-ppl-bypass-key-numbers.svg" alt="Four headline figures for PPLhost: two techniques, zero drivers, four registry values, zero CVEs" width="1200" height="675" loading="lazy">
  <figcaption>PPLhost reaches PPL level with no kernel driver, and no new CVE covers it. Data: Unit 42, PaloAltoNetworks GitHub repo.</figcaption>
</figure>

As of 2 December 2026 we found no independent news coverage of the release. This article relies on the Unit 42 post, the published code and README, and Microsoft and third-party documentation on PPL for background.

## What is Protected Process Light and why does it matter?

Protected Process Light is a Windows mechanism that blocks other processes, even ones running as administrator with SeDebugPrivilege, from opening dangerous handles to a protected process. A handle is the reference a program needs before it can read memory, inject code or terminate another process.

Unit 42 describes two attributes that decide who can touch what. The Type says whether a process is a full Protected Process (PP) or PPL. The Signer category, taken from the binary's digital signature, sets a trust level. Unit 42 notes that WinSystem and WinTcb sit higher and can access lower tiers, while Antimalware and Lsa are kept apart from each other and from operating system groups.

### LSA protection

LSA protection runs LSASS, the process that holds logon secrets, as PPL. Microsoft's documentation says it is turned on with the `RunAsPPL` registry value under `HKLM\SYSTEM\CurrentControlSet\Control\Lsa`, or through Group Policy and Intune. On Windows 11 22H2 and later it is on by default for new installs that are joined to a domain or Entra ID and can run HVCI, but not for upgraded machines.

### Anti-Malware PPL

Security vendors protect their agents the same way. Microsoft's documentation explains that since Windows 8.1 an anti-malware service can run at the Anti-Malware PPL level if the vendor ships an Early Launch Anti-Malware (ELAM) driver listing its signing certificates. Once protected, other processes cannot inject threads, write to its memory or kill it.

That is why PPL matters to attackers. Unit 42 points out that before PPL, anyone who could call TerminateProcess could simply shut down an EDR agent.

## How does PPLhost work?

Both PPLhost techniques abuse the same fact: the Windows Service Control Manager can start `svchost.exe` as a PPL process. Unit 42 explains that a service's `LaunchProtected` registry value, set to 2, tells the Service Control Manager to launch it as PPL. Administrators can edit service configuration, so they can ask Windows to start a service of their choosing as protected.

The catch is that only properly signed code may load into a PPL process. Each technique solves that differently.

### Technique 1: bring your own vulnerable service DLL (BYOVSDLL)

Unit 42 calls the first technique Bring Your Own Vulnerable Service DLL. A service DLL is the library that `svchost.exe` loads to run a given Windows service.

The researchers picked the Telephony service, `tapisrv.dll`, because an old build of it has a public use-after-free bug, CVE-2024-26230, with exploit code by a researcher known as Wa1nut4. A use-after-free is a memory bug where a program keeps using memory after releasing it, which can let an attacker run code.

At a conceptual level the flow is:

1. Install the signed catalog file for an older `tapisrv.dll` (build 22621.1702 per the README). The old DLL carries no embedded signature, so the catalog is what makes Windows treat it as Microsoft-signed.
2. Change four service values: `ServiceDll` to the old DLL, `ObjectName` from NetworkService to SYSTEM, `RequiredPrivileges` to add SeDebugPrivilege, and `LaunchProtected` to PPL.
3. Restart the service, so the vulnerable DLL now runs inside a PPL `svchost.exe`.
4. Trigger CVE-2024-26230 over its local RPC endpoint to run shellcode inside that process. Unit 42 changed the public exploit to run shellcode rather than load a DLL, since an unsigned DLL cannot load into PPL.

<figure>
  <img src="/assets/images/experimental/pplhost-edr-tampering-ppl-bypass-byovsdll-flow.svg" alt="Six-step flow of the BYOVSDLL technique from admin foothold to LSASS dump and EDR tampering" width="1200" height="675" loading="lazy">
  <figcaption>The first technique reverses a patch by putting an old, still-signed DLL back behind a protected service. Data: Unit 42.</figcaption>
</figure>

From there, the README lists three actions: terminate a named process, suspend it, or write an LSASS dump to `System32\lsass.dmp`. Unit 42's figures show Windows Defender being terminated. The researchers note that any Microsoft-signed service DLL with a code execution bug could be used the same way, so Telephony is an example, not a requirement.

### Technique 2: custom service routine

The second technique avoids exploiting a bug at all. Normally `svchost.exe` calls a DLL export named `ServiceMain` to start a service. Windows lets a service name a different export, and Unit 42 found that some signed DLLs contain exports that do useful things when handed attacker-chosen arguments.

Their target is `WerUIReportSilentProcessExit` in the in-box `werui.dll`, a Windows Error Reporting function that writes a full memory dump of a process. Current `svchost.exe` builds refuse a custom `ServiceMain` when running as PPL. Unit 42 got around that by pointing the service at an older `svchost.exe` from Windows 11 22H2, which predates that check and carries an embedded signature, so no catalog install is needed.

<figure>
  <img src="/assets/images/experimental/pplhost-edr-tampering-ppl-bypass-werui-flow.svg" alt="Four-step flow of the custom service routine technique using an old svchost and werui.dll" width="1200" height="675" loading="lazy">
  <figcaption>The second technique turns a built-in crash-dump function into an LSASS dumper running at PPL level. Data: Unit 42 and PPLhost README.</figcaption>
</figure>

Started as PPL, the service dumps any chosen process, including LSASS. The README says these dumps land in `C:\WerSpeDump\`. Unit 42 calls this route more covert than the first, because it does not downgrade an existing Windows service. The post also says it "might also be possible" to find similar exports that give arbitrary code execution, which it has not shown.

## Who is affected?

The README describes the techniques as Windows 11 primitives, and the components it names come from Windows 11 builds: `tapisrv.dll` 22621.1702 and a 22H2 `svchost.exe`. The Unit 42 post does not list tested Windows builds, so exactly which current versions are affected is not stated.

The real exposure question is simpler than a version list. If an attacker can get local admin on a machine, any protection that relies only on PPL should be treated as bypassable there. That covers LSA protection and user-mode EDR agents running at Anti-Malware PPL.

Unit 42 does not say which third-party EDR products are affected. Its post shows its own Cortex XDR and XSIAM blocking PPLhost, which is a vendor's claim about its own product, not an independent test.

## Why will Microsoft not patch it?

Microsoft told Unit 42 that because the techniques require admin rights, they "do not cross a security servicing boundary." In Microsoft's servicing criteria, an admin reaching PPL is not treated as a security vulnerability, so no CVE was issued and no fix is promised.

Our article on the [.NET one-bit code integrity bypass](/experimental/net-code-integrity-bypass-single-bit/) looks at a similar admin-level protection gap on Windows. Even when Microsoft has changed behaviour, as with PPLFault, Elastic reports the fix arrived as a change in an Insider Canary build rather than as a security bulletin.

Unit 42's own technique 1 shows why that matters. The point of BYOVSDLL is that patching the vulnerable DLL does not help if an attacker can install the old, still-signed copy.

## How does PPLhost compare with earlier PPL bypasses?

PPLhost builds on a line of public research that Unit 42 cites.

<figure>
  <img src="/assets/images/experimental/pplhost-edr-tampering-ppl-bypass-timeline.svg" alt="Timeline of admin-to-PPL research from PPLFault in 2022 to the PPLhost release in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Each time Microsoft hardens one path, researchers move to an older signed component. Data: Elastic Security Labs, SCRT, Unit 42, GitHub.</figcaption>
</figure>

| Technique | Year | Needs a driver? | Core idea | Status |
|---|---|---|---|---|
| PPLFault (Gabriel Landau, Elastic) | 2023 | No | Swap page contents behind a signed DLL loaded in a PPL process | Fixed in Windows Canary build 25941, per Elastic |
| BYOVDLL (Clement Labro, SCRT) | 2024 | No | Load old, vulnerable signed DLLs into LSASS via the KeyIso service | Research, no arbitrary code shown in part 1 |
| BYOVD EDR killers | Ongoing | Yes | Load a vulnerable signed driver and kill protected processes from the kernel | Widely used; see our [GodDamn EDR killer analysis](/experimental/goddamn-edr-killer-61-vulnerable-drivers/) |
| PPLhost technique 1 | 2026 | No | Downgrade a service DLL and exploit CVE-2024-26230 inside PPL svchost | Public PoC, no patch planned |
| PPLhost technique 2 | 2026 | No | Old svchost runs a signed dump function as a custom ServiceMain | Public PoC, no patch planned |

### What changed with PPLhost?

PPLFault, by Elastic's account, was reported to Microsoft in September 2022, shown at Black Hat Asia in May 2023, and fixed in an Insider Canary build in September 2023. SCRT's BYOVDLL work in August 2024 showed the "bring back an old signed DLL" idea against LSASS itself.

PPLhost moves the target from LSASS to a service host that the attacker configures, and it adds a second route with no bug at all. Unlike BYOVD tools, it never touches the kernel, so defences focused on blocking vulnerable drivers do not see it. Unit 42 also contrasts its approach with EDR-silencing tools such as EDR-Redir and EDRChoker, which degrade an agent's telemetry rather than terminate it.

## How do you detect PPLhost?

Unit 42 gives three detection ideas: watch for changes to `ServiceDll` and other critical service settings, watch for `svchost.exe` starting from a suspicious path, and watch for handles being created to sensitive processes. The post adds that the service changes "could generate suspicious telemetry." It does not publish event IDs, Sigma rules or ATT&CK mappings.

### Concrete signals to build on

- **Service registry changes.** Alert on writes to `ServiceDll`, `ObjectName`, `RequiredPrivileges` or `LaunchProtected` for built-in services, especially Telephony. Sysmon registry events or registry auditing on the Services key are the usual log sources.
- **New services and odd binaries.** Alert on newly created services whose image path is a `svchost.exe` outside `C:\Windows\System32`, or whose `ServiceMain` value points to an unusual export such as `WerUIReportSilentProcessExit`. Windows logs new service installs in the System and Security logs.
- **Catalog installs.** An administrator installing an old Microsoft catalog file on a workstation is rare. Watch for new files in the system catalog store outside patch windows.
- **Dump files.** Files named `lsass.dmp` in `System32`, or anything under `C:\WerSpeDump\`, are strong indicators. Both paths come from the PPLhost README; a modified copy could change them.
- **Security agent health.** A protected EDR or Defender process stopping without an update or reboot should page someone. Many consoles flag lost heartbeats.

### ATT&CK mapping

Unit 42 publishes no ATT&CK techniques. Our own mapping for hunting purposes: OS Credential Dumping: LSASS Memory (T1003.001), Impair Defenses: Disable or Modify Tools (T1562.001), and Create or Modify System Process: Windows Service (T1543.003).

## How do you mitigate PPLhost?

Because there is no patch, mitigation is about limiting what an admin compromise can reach. In priority order:

1. **Remove standing local admin rights.** Every PPLhost step needs an elevated prompt. Unit 42 also recommends least privilege, citing endpoint privilege management products.
2. **Turn on Credential Guard.** Microsoft's documentation says it isolates NTLM hashes, Kerberos TGTs and stored domain credentials in a separate process (LSAIso) using virtualisation-based security. It is on by default on domain-joined Windows 11 22H2 and later machines that meet the hardware requirements, but only on Enterprise and Education editions. An LSASS dump then yields far less.
3. **Keep LSA protection on anyway.** It still blocks commodity dumping tools. Check that LSASS started protected: Microsoft documents System log event 12 from WinInit for this.
4. **Deploy the detections above** for service tampering, unusual svchost launches and dump files, as Unit 42 recommends.
5. **Monitor security agent health centrally**, so a killed or suspended agent is noticed from outside the machine.
6. **Test your own EDR.** In an authorised lab, check whether your agent notices the service changes and survives the published PoC, rather than relying on vendor claims.

## What is still unknown?

Several important points are not answered by the sources:

- **Affected builds.** The post does not list which Windows 11 or Windows Server builds were tested, or whether a future build blocks the old svchost or old catalog.
- **Third-party EDR.** No vendor other than Palo Alto Networks is named as blocking or missing the technique.
- **VBS and HVCI.** The post does not say whether virtualisation-based security or memory integrity changes the result.
- **Disclosure timeline.** Unit 42 gives Microsoft's position but no dates for when it reported the techniques.
- **Arbitrary code via technique 2.** Unit 42 says it may be possible but has not demonstrated it.

There is also no sign of PPLhost in real attacks so far. That can change quickly once code is public, as the history of red team tools moving into intrusions shows, for example [AdaptixC2](/experimental/adaptixc2-c2-framework-ransomware-detection/).

## The bottom line

PPLhost shows that on Windows 11 an administrator can still reach Protected Process Light, dump LSASS and kill protected security agents without a kernel driver, and Microsoft does not plan to treat that as a vulnerability. PPL is a speed bump against admins, not a wall. The defences that hold are removing admin rights, Credential Guard, and detecting the service changes these techniques cannot avoid.

## Sources

- [Unit 42: Pushing the Boundaries of PPL: EDR Tampering via PPLhost](https://unit42.paloaltonetworks.com/bypassing-windows-ppl-pplhost/)
- [GitHub: PaloAltoNetworks/Unit42-Threat-Intelligence-Article-Information, PPLhost folder](https://github.com/PaloAltoNetworks/Unit42-Threat-Intelligence-Article-Information/tree/main/PPLhost)
- [Microsoft Learn: Configure added LSA protection](https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection)
- [Microsoft Learn: Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/)
- [Microsoft Learn: Protecting anti-malware services](https://learn.microsoft.com/en-us/windows/win32/services/protecting-anti-malware-services-)
- [SCRT: Ghost in the PPL Part 1: BYOVDLL](https://blog.scrt.ch/2024/08/09/ghost-in-the-ppl-part-1-byovdll/)
- [Elastic Security Labs: Inside Microsoft's plan to kill PPLFault](https://www.elastic.co/security-labs/inside-microsofts-plan-to-kill-pplfault)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
