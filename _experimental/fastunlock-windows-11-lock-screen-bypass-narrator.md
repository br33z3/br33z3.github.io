---
title: "FastUnlock Zero-Day: Narrator Unlocks Windows 11"
short_title: "FastUnlock Zero-Day"
description: "FastUnlock is an unpatched Windows 11 lock screen bypass that abuses Narrator to run code as WsiAccount. No CVE or fix yet. What it does and how to defend."
date: 2026-11-29
order: 59
image: /assets/images/experimental/fastunlock-windows-11-lock-screen-bypass-narrator.png
image_alt: "FastUnlock zero-day, an unpatched Windows 11 lock screen bypass through Narrator"
tags: [FastUnlock, Windows 11 lock screen bypass, Narrator, BitLocker, Nightmare Eclipse, zero-day, endpoint security]
tldr:
  - "FastUnlock is a Windows 11 lock screen bypass published on GitHub on 19 November 2026 by the researcher known as Nightmare Eclipse. It abuses Narrator from the Microsoft account recovery screen to run programs as the limited WsiAccount user."
  - "It needs physical access and at least one account on the PC linked to an online Microsoft account. ThreatLocker reproduced it the same day and found the resulting account is not an administrator."
  - "The researcher calls it a BitLocker bypass. Later analyses disagree: the drive is only exposed because TPM-only BitLocker already unlocked it at boot, so encryption itself is not broken."
  - "As of 21 November there was no CVE, Microsoft advisory or patch. A pre-boot BitLocker PIN, hibernation instead of sleep, disabling AutoPlay and physical custody are the practical defences."
faq:
  - q: "What is FastUnlock?"
    a: "FastUnlock is an unpatched Windows 11 lock screen bypass disclosed on 19 November 2026. It uses Narrator, the built-in screen reader, from the Microsoft account recovery screen to reach Windows Settings and run a program as the lock screen account WsiAccount."
  - q: "Does FastUnlock bypass BitLocker?"
    a: "Not in the cryptographic sense. The researcher calls it a BitLocker bypass, but analyses from Cybersecuritynews, ComputingForGeeks and The Hack Academy say it only works on a booted machine where TPM-only BitLocker has already unlocked the drive. It does not decrypt a powered-off disk."
  - q: "Which Windows versions are affected by FastUnlock?"
    a: "The only version confirmed in public reports is Windows 11 26H2 with the November 2026 updates. The researcher says he did not test other versions or Windows 10, and ComputingForGeeks could not reproduce it on Windows 11 24H2."
  - q: "Does FastUnlock give administrator access?"
    a: "ThreatLocker's reproduction gave access as WsiAccount, which it states is not an administrator account. A claim relayed from Tom's Hardware said an admin account could be created under the right conditions, but The Hack Academy describes the privilege question as unresolved."
  - q: "Is there a patch or CVE for FastUnlock?"
    a: "No. As of 21 November 2026 there was no CVE, Microsoft advisory or fix in the MSRC Security Update Guide. Two BitLocker CVEs circulating at the time, CVE-2026-97015 and CVE-2026-119832, are separate issues."
  - q: "Does a local account protect against FastUnlock?"
    a: "Public reports say the attack starts from the Microsoft account recovery flow and requires at least one account on the PC to be linked to an online Microsoft account. Reports describe local-only accounts as not affected, though no one has tested every configuration."
  - q: "How do I mitigate FastUnlock?"
    a: "Use BitLocker with a pre-boot PIN (TPM plus PIN), hibernate or shut down unattended laptops instead of sleeping them, disable AutoPlay for removable media, and keep physical custody of devices. Blocking Narrator with an App Control policy closes the entry point but removes an accessibility tool."
  - q: "Who is Nightmare Eclipse?"
    a: "Nightmare Eclipse, also reported as Chaotic Eclipse and MSNightmare, is the researcher BleepingComputer and The Hack Academy identify as Abdelhamid Naceri, who says he is a former Microsoft employee. Since April 2026 he has published a series of Windows zero-days without coordinating with Microsoft."
---

A locked Windows 11 laptop with a fully patched, BitLocker-encrypted drive is supposed to be a dead end for someone who picks it up off a desk. FastUnlock, published on 19 November 2026, says otherwise: its author claims it took him five minutes to go from finding the bug to breaching such a machine.

In short: FastUnlock is an unpatched Windows 11 lock screen bypass that uses Narrator, the built-in screen reader, from the Microsoft account recovery screen to run programs as the limited lock screen account WsiAccount. It needs physical access and a Microsoft-linked account on the PC. It does not break BitLocker encryption, but on a machine that is already booted it gets past the only gate left. There is no CVE or patch yet.

* TOC
{:toc}

## What is FastUnlock?

FastUnlock is a physical-access lock screen bypass for Windows 11, disclosed without coordination in a GitHub repository, MSNightmare/FastUnlock, on 19 November 2026. The README says it abuses the way Narrator handles its user interface when it runs in a locked account context.

A lock screen bypass is any technique that lets someone interact with a locked computer beyond what the sign-in screen is meant to allow. Here, the result is code running as WsiAccount, the account Windows uses to run the lock screen experience.

The repository is published under the MIT licence. By the GitHub API on 29 November it had 756 stars and 127 forks, with the last push on 21 November.

### Who is Nightmare Eclipse?

The researcher publishes as Nightmare Eclipse, also reported as Chaotic Eclipse and MSNightmare. BleepingComputer and The Hack Academy identify him as Abdelhamid Naceri, who says he is a former Microsoft employee.

According to BleepingComputer, he has released a string of Windows zero-days since April 2026 without first reporting them to Microsoft. A zero-day is a flaw that is public or exploited before the vendor has a fix.

## How does FastUnlock work?

The chain is simple to describe, and that is part of what makes it notable. The following is a conceptual summary from the researcher's README, ThreatLocker's reproduction and Security Affairs' report, not a set of instructions.

### Step by step, at a high level

1. The attacker has a locked Windows 11 PC in hand and at least one account on it is linked to an online Microsoft account.
2. On the lock screen they start the "I forgot my PIN" style recovery flow for that Microsoft account.
3. They turn on Narrator. According to the README, Narrator immediately puts focus on a hidden background window it owns.
4. Using Narrator's keyboard navigation, they follow a link in that window that opens the Windows Settings app.
5. From Settings, several paths lead to running a program. The researcher's preferred route goes through the removable drive AutoPlay settings to File Explorer, and a program on a USB stick then runs as WsiAccount.

<figure>
  <img src="/assets/images/experimental/fastunlock-windows-11-lock-screen-bypass-narrator-attack-chain.svg" alt="Five-stage flow from physical access through account recovery and Narrator to code running as WsiAccount." width="1200" height="675" loading="lazy">
  <figcaption>FastUnlock chains four normal Windows features into code execution from the lock screen. Data: researcher README, ThreatLocker, Security Affairs.</figcaption>
</figure>

### Why does it happen?

The researcher's explanation is that Microsoft gave Narrator a new interface and forgot to stop that interface appearing when Narrator runs as the lock screen user. He notes the older code that blocks the window when Narrator runs as SYSTEM is still present. That is his diagnosis; Microsoft has not commented publicly.

### Has anyone confirmed it?

Yes. ThreatLocker's threat intelligence team published a reproduction on 19 November, the same day as the disclosure. It reached the WsiAccount user and stated that this is not an administrator account. Its testers had to use the on-screen keyboard where typing was needed.

One gap closed later. The README originally said the researcher had no USB stick to demonstrate the final step. He later edited it to say he bought one and it works. ComputingForGeeks and The Hack Academy both note that no public video shows that last step.

## Does FastUnlock bypass BitLocker?

Not in the way the headline suggests. This is the most important nuance in the story, and the sources disagree on how to describe it.

BitLocker is Windows' full-disk encryption. In its most common TPM-only mode, the Trusted Platform Module chip releases the key automatically when the PC boots normally, so the drive is already unlocked by the time the lock screen appears.

### What each side says

The researcher's README calls FastUnlock a BitLocker bypass and says it breaks the promise that a properly secured BitLocker machine cannot be accessed even with physical access.

Cybersecuritynews, as cited by ComputingForGeeks, said on 20 November that the technique does not break BitLocker encryption or show that a powered-off drive can be decrypted. The Hack Academy calls the label misleading: with TPM-only protection, the lock screen is the remaining gate, and FastUnlock gets past that gate.

Aviatrix makes the same practical point from the other side: TPM-only auto-unlock does not mitigate the risk because the volume is already decrypted when the lock screen shows.

### The practical reading

Both readings agree on what matters to defenders. A powered-off laptop with a pre-boot PIN is not exposed by anything published so far. A laptop that is asleep or locked with TPM-only BitLocker is exposed to whatever WsiAccount can reach.

## How serious is WsiAccount access?

Less serious than SYSTEM, more serious than nothing. ThreatLocker found WsiAccount is not an administrator. The Hack Academy relays a claim from Tom's Hardware, via Hardware Busters, that the route could create a new admin account under the right conditions, and calls the privilege question unsettled.

What no source shows is a full chain from FastUnlock to SYSTEM. That said, this researcher released SignDrop, a CLFS privilege escalation to SYSTEM, one week earlier. Pairing a physical entry point with a public local privilege escalation is an obvious next step for an attacker; no source reports anyone doing so.

## Timeline: Nightmare Eclipse's Windows disclosures

FastUnlock did not arrive alone. It is the latest in a series of public drops that BleepingComputer lists as BigDiskBuster, ShieldCrash, ShieldBreak, LegacyHive, RoguePlanet, BlueHammer, RedSun, YellowKey, GreenPlasma, MiniPlasma and UnDefend, plus SignDrop.

| Date | Event | Source |
|---|---|---|
| April 2026 | Researcher begins publishing Windows zero-days | BleepingComputer |
| May 2026 | Microsoft ships mitigations for YellowKey, CVE-2026-45585 | SecurityWeek |
| 12 Nov 2026 | SignDrop: CLFS flaw that yields SYSTEM | BleepingComputer |
| 19 Nov 2026 | FastUnlock published; ThreatLocker reproduces it | ThreatLocker, Security Affairs |
| 20 Nov 2026 | Aviatrix: no patch, no CVE assigned | Aviatrix |
| 21 Nov 2026 | Still no CVE, advisory or fix in MSRC guide | ComputingForGeeks |

<figure>
  <img src="/assets/images/experimental/fastunlock-windows-11-lock-screen-bypass-narrator-timeline.svg" alt="Timeline of Nightmare Eclipse disclosures from April 2026 to FastUnlock in November 2026." width="1200" height="675" loading="lazy">
  <figcaption>FastUnlock landed one week after SignDrop, with no Microsoft fix in sight two days later. Data: BleepingComputer, SecurityWeek, ThreatLocker, ComputingForGeeks.</figcaption>
</figure>

BleepingComputer reports that Microsoft has fixed ShieldBreak, RoguePlanet, YellowKey, GreenPlasma and MiniPlasma, while the others lacked an official patch at the time. Security Affairs says some of the researcher's earlier releases, naming Undefend and RedSun, were later exploited in the wild.

The disclosures sit inside a public dispute. BleepingComputer describes a May 2026 MSRC blog post and post on X warning of legal action over malicious activity causing real harm, which many in the community read as aimed at this researcher. Security Affairs reports that he later admitted an earlier claim that Microsoft took legal action against him was fabricated.

## How does FastUnlock compare with YellowKey and SignDrop?

All three come from the same researcher, but they hit different layers of Windows and need different defences.

| | FastUnlock | YellowKey | SignDrop |
|---|---|---|---|
| Disclosed | 19 Nov 2026 | May 2026 | 12 Nov 2026 |
| Access needed | Physical, booted PC | Physical, USB and reboot to recovery | Local code execution |
| Component | Narrator at lock screen | WinRE, Transactional NTFS replay | CLFS driver |
| Result | Code as WsiAccount | Shell with access to BitLocker volume | SYSTEM |
| CVE | None yet | CVE-2026-45585 (CVSS 6.8) | None reported |
| Microsoft response | None public | Mitigation, then fix | Not reported |
| Does TPM plus PIN help? | Yes for cold or hibernated PCs | Microsoft recommends it; researcher disputes | Not relevant |

Sources: researcher README, SecurityWeek, BleepingComputer, ThreatLocker.

The YellowKey comparison matters because people are already confusing the two. ComputingForGeeks notes that the MSRC record says TPM plus PIN made YellowKey unexploitable, while SecurityWeek reports that the researcher claims YellowKey works with a PIN too. Nobody at Microsoft has said anything about FastUnlock and PINs.

FastUnlock is also not the researcher's first lock screen bug. The README itself points to an older one, tracked by the Zero Day Initiative as ZDI-21-1053, and calls FastUnlock far more convenient.

If you followed our coverage of [GodDamn, the EDR killer that loads 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/), SignDrop's claim to defeat antimalware self-protection will look familiar: disabling the defender first is now a standard step.

## Who is affected, and how do you check exposure?

Based on what has been tested publicly, a device is in scope when all of these are true:

- It runs Windows 11 26H2 with the November 2026 updates, the only version confirmed so far. The researcher did not test other builds or Windows 10, and ComputingForGeeks could not reproduce it on 24H2.
- At least one account on it is linked to an online Microsoft account. Reports describe local-only accounts as not affected.
- Someone untrusted can get their hands on it while it is booted: asleep, locked, or at the sign-in screen.

Laptops are the obvious concern: travel devices, shared kiosks, loaner pools and executive machines. Treat 26H2 devices as affected and earlier builds as unconfirmed rather than safe.

### Quick exposure questions for your fleet

1. Which devices run 26H2? Your endpoint management inventory answers this.
2. Which of them have Microsoft accounts linked? Corporate devices often use Entra ID accounts; consumer-style Microsoft accounts on BYOD and small-business PCs are the clearer match to the reports.
3. Which use TPM-only BitLocker rather than TPM plus PIN?
4. Which are set to sleep rather than hibernate on lid close?

## How do you detect FastUnlock use?

No source has published indicators, event IDs or detection rules for FastUnlock. Aviatrix says no confirmed exfiltration events have been reported. The ideas below are our own suggestions built from the publicly described chain, not vendor guidance.

### Where to look

- **Process creation logs.** Windows Security auditing (event 4688) or Sysmon (event 1) can show processes started under the WsiAccount user. Anything beyond the normal lock screen components, especially a program launched from a removable drive, deserves a look.
- **Narrator at odd times.** Narrator.exe starting while no user is signed in, on a device whose owner does not use it, is a weak but cheap signal.
- **Removable media events.** A USB storage device mounted while the machine is locked, followed by a new process, matches the researcher's route.
- **Account recovery activity.** A Microsoft account password or PIN reset flow started at a device and abandoned, close in time to the signals above.

### ATT&CK framing

The sources do not publish a MITRE ATT&CK mapping we could verify. In our reading the closest techniques are T1200 Hardware Additions for the USB step and the accessibility-feature abuse family under T1546.008, which normally describes replacing accessibility binaries rather than misusing them as shipped.

The physical precondition links this to the broader problem we covered in [Pass-the-Device, where trust leaves with the laptop](/experimental/pass-the-device-sase-vpn-trust-code-blue-2026/): once a device is in the wrong hands, every token and tunnel it holds is in play.

## How do you mitigate FastUnlock?

There is no patch, so the goal is to keep the attacker from ever facing a booted, unlocked-disk machine, and to narrow the route if they do.

1. **Keep physical custody.** Every source agrees physical access is required. Policy and habit matter: do not leave locked laptops unattended in public spaces, hotel rooms or vehicles.
2. **Add a pre-boot BitLocker PIN.** ThreatLocker says a preboot PIN helps if the device was just powered on, and protects powered-off or hibernated machines. ComputingForGeeks gives the Group Policy path: Require additional authentication at startup, under BitLocker Drive Encryption, Operating System Drives, with the TPM startup PIN set to Allow or Require.
3. **Hibernate instead of sleep.** A PIN only helps if the machine has to go through boot again. ComputingForGeeks suggests disabling standby and setting lid close to hibernate, noting this may not apply to Modern Standby hardware.
4. **Disable AutoPlay for removable media.** The Hack Academy says this narrows the USB path the researcher used, but does not close every route out of Settings.
5. **Consider blocking Narrator where nobody needs it.** A community repository, danrhodes/MSNightmare-FastUnlock-Mitigation, blocks Narrator.exe with an App Control (WDAC) deny policy. Its own README warns this stops Narrator for every user, must be rerun after each Narrator update because it matches the file hash, and is not a patch. The Hack Academy calls restricting Narrator an untested stopgap that needs accessibility review.
6. **Watch for Microsoft's fix.** The Hack Academy relays an expectation, attributed to 404 Founders, of an out-of-band update or a December 2026 fix. That is not a Microsoft commitment.

<figure>
  <img src="/assets/images/experimental/fastunlock-windows-11-lock-screen-bypass-narrator-mitigation-layers.svg" alt="Five mitigation layers for FastUnlock, from physical custody to blocking Narrator." width="1200" height="675" loading="lazy">
  <figcaption>The cheapest defences are custody and a boot PIN; blocking Narrator works but costs accessibility. Data: ThreatLocker, ComputingForGeeks, The Hack Academy.</figcaption>
</figure>

### What not to do

Do not disable BitLocker or switch protectors around blindly in response to headlines. Do not run the public proof of concept on production devices. And do not confuse FastUnlock with the two BitLocker CVEs circulating at the same time, CVE-2026-97015 and CVE-2026-119832, which Cybersecuritynews says are separate issues.

## What is still unknown?

- **Which builds are affected.** Only 26H2 with November updates is confirmed. Windows 10 and earlier Windows 11 releases are untested in public.
- **Whether admin is reachable.** ThreatLocker says WsiAccount is not an administrator; a relayed claim says an admin account can be created. Neither side has published proof.
- **Whether Entra ID-joined devices behave the same.** Every report describes a Microsoft account recovery flow. None tests corporate Entra ID sign-in screens.
- **Microsoft's position.** No advisory, CVE or statement had been published as of 21 November.
- **Real-world use.** No source reports in-the-wild use, but some of this researcher's earlier releases were exploited after publication, according to Security Affairs.

<figure>
  <img src="/assets/images/experimental/fastunlock-windows-11-lock-screen-bypass-narrator-key-numbers.svg" alt="Key FastUnlock figures: five minutes claimed, zero CVEs, eleven earlier drops, 756 GitHub stars." width="1200" height="675" loading="lazy">
  <figcaption>A public, popular exploit with no CVE leaves defenders relying on configuration alone. Data: GitHub API, BleepingComputer, researcher README.</figcaption>
</figure>

## The bottom line

FastUnlock does not break BitLocker, but it does break the assumption that a locked, booted Windows 11 laptop is safe in a stranger's hands. Until Microsoft ships a fix, the defence is configuration: a pre-boot PIN, hibernation instead of sleep, AutoPlay off, and the laptop in your bag. Treat it as the latest in a run of public Windows zero-days from the same researcher, and expect more.

## Sources

- [GitHub: MSNightmare/FastUnlock (researcher README)](https://github.com/MSNightmare/FastUnlock)
- [ThreatLocker: Proof of concept for FastUnlock Windows lock screen bypass from Nightmare Eclipse](https://www.threatlocker.com/blog/proof-of-concept-for-fastunlock-windows-lock-screen-bypass-from-nightmare-eclipse)
- [Security Affairs: Chaotic Eclipse releases FastUnlock, a new Windows zero-day](https://securityaffairs.com/203537/hacking/chaotic-eclipse-releases-fastunlock-a-new-windows-zero-day-vulnerability.html)
- [ComputingForGeeks: FastUnlock Windows 11 lock-screen flaw, what reduces exposure](https://computingforgeeks.com/fastunlock-windows-11-lock-screen-flaw/)
- [Aviatrix: FastUnlock Windows zero-day, lock screen bypass via Narrator](https://aviatrix.ai/threat-research-center/new-unpatched-windows-0day-fastunlock-lock-screen-bypass-2026/)
- [The Hack Academy: FastUnlock reports, lock-screen escape, not BitLocker break](https://thehackacademy.com/fastunlock-windows-11-lock-screen-escape.htm)
- [BleepingComputer: New Windows SignDrop zero-day gives hackers SYSTEM privileges](https://www.bleepingcomputer.com/news/security/new-windows-signdrop-zero-day-gives-hackers-system-privileges/)
- [SecurityWeek: Microsoft rolls out mitigations for YellowKey BitLocker bypass](https://www.securityweek.com/microsoft-rolls-out-mitigations-for-yellowkey-bitlocker-bypass/)
- [GitHub: danrhodes/MSNightmare-FastUnlock-Mitigation](https://github.com/danrhodes/MSNightmare-FastUnlock-Mitigation)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
