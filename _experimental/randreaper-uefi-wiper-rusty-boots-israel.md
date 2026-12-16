---
title: "RandReaper Wiper: A Buggy UEFI Attack on an Israeli Firm"
short_title: "RandReaper Wiper"
description: "RandReaper wiper: ESET details a Rust UEFI wiper that suspected Iran-aligned group Rusty Boots used on an Israeli firm, and the bug that blunted it."
date: 2026-12-16
order: 435
image: /assets/images/experimental/randreaper-uefi-wiper-rusty-boots-israel.png
image_alt: "RandReaper wiper, a Rust UEFI wiper that ESET says Rusty Boots used against an Israeli company"
tags: [RandReaper, Rusty Boots, UEFI wiper, ESET, Iran-aligned threat actor, Secure Boot, threat intelligence]
tldr:
  - "RandReaper is a Rust-based UEFI wiper that ESET Research disclosed on 16 December 2026. It runs before Windows loads and overwrites every disk it can reach with random data from the CPU's RDRAND instruction."
  - "ESET says a group it calls Rusty Boots used it in March 2026 against an Israeli construction and device manufacturing company with indirect defence ties. ESET suspects Rusty Boots is Iran-aligned but could not link it to any known APT group."
  - "A handle bug in the installer stopped it from finding the EFI System Partition, so the automatic UEFI deployment failed. ESET found the wiper file sitting in odd folders and believes the operators tried to place it by hand."
  - "The wiper is unsigned, so UEFI Secure Boot blocks it. ESET saw no Secure Boot bypass. Keep Secure Boot on, update firmware and watch the EFI System Partition for changes."
faq:
  - q: "What is RandReaper?"
    a: "RandReaper is a destructive UEFI wiper written in Rust and documented by ESET Research on 16 December 2026. When it runs at boot, before the operating system, it overwrites every block device, including removable drives, with random data from the RDRAND CPU instruction."
  - q: "Who is behind the RandReaper wiper?"
    a: "ESET attributes it to a group it named Rusty Boots, which it describes as a suspected Iran-aligned threat actor. ESET says it could not attribute the activity to any known APT group; the Iran link rests on targeting and on malware traits ESET usually sees from Iran-aligned groups that deploy wipers."
  - q: "Who was attacked with RandReaper?"
    a: "An Israeli construction and device manufacturing company. ESET says it is neither a major defence contractor nor a critical supplier but appears to provide indirect support to Israeli military operations, which likely made it a target. The company has not been named."
  - q: "Does Secure Boot stop RandReaper?"
    a: "Yes, according to ESET. The RandReaper binary is unsigned, so UEFI Secure Boot denies its execution. Secure Boot should be on by default on most Windows 10 and 11 devices, and ESET saw no evidence of a Secure Boot bypass in this attack."
  - q: "Did the RandReaper attack succeed?"
    a: "Only partly, as far as is known. The installer mishandled Windows handles, failed to find the EFI System Partition and skipped the UEFI deployment. ESET found the wiper in unusual folders and thinks the operators copied it by hand. It has not said how many machines were actually wiped."
  - q: "What happens on older BIOS computers?"
    a: "On legacy BIOS systems the installer overwrites PhysicalDrive0 with zeros and replaces the Master Boot Record with a stub that, after reboot, shows an English message saying the system has been destroyed and must be reinstalled."
  - q: "How do I detect RandReaper?"
    a: "ESET detects the wiper as EFI/Diskcoder.RandReaper.A and the installer as Win64/Diskcoder.RandReaper.A. Hunt for Outlook_Installer.exe on user desktops, uefi_eraser.efi anywhere on disk, %TEMP%\\received_file.png set as wallpaper, and unexpected writes to bootx64.efi or bootmgfw.efi on the EFI System Partition."
  - q: "Where are the RandReaper IoCs?"
    a: "ESET publishes them in the randreaper folder of its public eset/malware-ioc repository on GitHub, with MD5, SHA-1 and SHA-256 hash lists. The report lists two SHA-1 hashes: one for uefi_eraser.efi and one for Outlook_Installer.exe."
---

A wiper that runs before Windows even starts sounds like the work of a top-tier state team. RandReaper is that kind of malware, and its operators still shipped an installer that could not find the partition it was built to infect.

RandReaper is a Rust-based UEFI wiper that ESET Research first detailed on 16 December 2026, in a report by researcher Martin Smolár. ESET says a previously undocumented group it calls Rusty Boots, a suspected Iran-aligned threat actor, used the RandReaper wiper in March 2026 against an Israeli construction and device manufacturing company with indirect defence ties. The RandReaper wiper erases every disk it can reach at boot, but it is unsigned, so Secure Boot stops it.

ESET had flagged the activity once before: its APT Activity Report of 28 May 2026 mentioned Rusty Boots and a "bootkit-style wiper" in one sentence, without naming the malware or the victim. The 16 December report is the first public analysis of RandReaper itself.

* TOC
{:toc}

## What is the RandReaper wiper?

RandReaper is destructive malware for the UEFI boot stage. UEFI (Unified Extensible Firmware Interface) is the firmware that starts a modern PC and hands control to the operating system's boot loader. Malware that runs at that stage executes before Windows, so Windows security tools are not yet running.

The RandReaper wiper is written in Rust and is delivered by a separate Rust installer. ESET's detection names are EFI/Diskcoder.RandReaper.A for the wiper and Win64/Diskcoder.RandReaper.A for the installer.

When the wiper runs, it looks for every device that exposes the UEFI block input/output interface, which includes fixed disks and removable drives, and overwrites them with random data. That random data comes from RDRAND, an instruction built into modern Intel and AMD processors that returns hardware-generated random numbers.

### What the victim sees

While the wipe runs, RandReaper shows a fake CHKDSK screen, imitating the Windows disk check, so a user may think the machine is repairing itself. When it finishes, it shows a second message that ESET translates as "We Trust You", next to an ASCII-art pig.

ESET notes typos and word choices in the Hebrew text that suggest the author was not a native Hebrew speaker.

## Who is Rusty Boots?

Rusty Boots is ESET's name for the group behind the attack. ESET says it first noticed the actor in mid-March 2026 and could not attribute the activity to any known APT group, so it created a new name.

ESET's assessment is cautious. It calls Rusty Boots a "suspected" Iran-aligned actor. The suspicion rests on two things: the choice of an Israeli defence-linked target, and malware traits that ESET says resemble those it usually sees from Iran-aligned groups that deploy destructive tools.

ESET also points out a mismatch. Iran-aligned groups do not usually target the pre-OS boot stage, according to Smolár, quoted by The Hacker News. He adds that the malware's form and function still fit the development skills of those groups.

### Why ESET thinks ideology played a part

The installer sets a desktop wallpaper with a Hebrew message that, per ESET's translation, tells the victim nobody intends to kill them and that entry to the site is forbidden until further notice. Smolár told The Record that the imagery and wording suggest the operation was driven at least in part by ideological hostility, not only by a wish to disrupt.

ESET places the attack in the context of what it calls Operation Epic Fury and says Iran-aligned actors probably treated even secondary defence-linked suppliers as legitimate targets. ESET's May report describes a war in Iran that began in late February 2026 as the defining event for Iran-aligned activity in that period.

<figure>
  <img src="/assets/images/experimental/randreaper-uefi-wiper-rusty-boots-israel-timeline.svg" alt="Timeline from the start of the Iran war in February 2026 to ESET's full RandReaper report in December" width="1200" height="675" loading="lazy">
  <figcaption>The attack happened in March 2026, but RandReaper was only named and analysed on 16 December. Data: ESET Research.</figcaption>
</figure>

## Who was attacked?

The victim is an Israeli company that does construction and device manufacturing. ESET has not named it.

According to ESET, the company is neither a major defence contractor nor a critical supplier. It appears to provide indirect support for Israeli military operations, and ESET believes that link is likely why it was chosen. The Record reports that the wiper was deployed across multiple computers on the company's network.

### How did the attackers get in?

Nobody has said. ESET does not know the initial access vector, and it does not describe how the attackers spread the installer across the network: there is no mention of Group Policy, scheduled tasks or remote execution tools in the report. The Record adds that researchers have not determined whether the wiper was successfully executed.

## How does RandReaper work, step by step?

The attack has two parts: the installer that prepares the machine, and the wiper that runs at the next boot. This section stays at the level defenders need; ESET's report has the full technical detail.

<figure>
  <img src="/assets/images/experimental/randreaper-uefi-wiper-rusty-boots-israel-attack-chain.svg" alt="Five-step RandReaper attack chain from a fake Outlook installer to a pre-boot disk wipe" width="1200" height="675" loading="lazy">
  <figcaption>The intended chain replaces two Windows boot files so the wiper runs before the operating system. Data: ESET Research.</figcaption>
</figure>

### Step 1: the fake Outlook installer

In every case ESET saw, the installer sat on the user's desktop as Outlook_Installer.exe. The name borrows Microsoft Outlook's credibility, but the file is the RandReaper installer, written in Rust.

### Step 2: UEFI or legacy BIOS?

The installer calls GetFirmwareType, a standard Windows function that reports whether the machine booted with UEFI or with an older BIOS. It then takes one of two paths.

On a legacy BIOS machine, it fills the first physical disk with zeros and rewrites the Master Boot Record (MBR), the small piece of code at the start of a disk that older systems run first. After a reboot, the new MBR prints an English message saying the system has been destroyed and can only be fixed by reinstalling.

### Step 3: replacing the Windows boot files

On a UEFI machine, the installer is meant to copy the embedded wiper onto the EFI System Partition (ESP), the small hidden partition that holds boot loaders. It targets two fixed paths:

- /EFI/Boot/bootx64.efi, the fallback boot loader the firmware uses when nothing else is configured
- /EFI/Microsoft/Boot/bootmgfw.efi, the Windows Boot Manager

ESET says overwriting both gives the wiper a high chance of running at the next boot on a default Windows setup, provided Secure Boot is disabled.

### Step 4: the wipe

At boot, the firmware loads what it thinks is the Windows Boot Manager and instead runs RandReaper. The wiper first checks whether the processor supports RDRAND. If it does not, the wiper stops and wipes nothing. If it does, it overwrites every block device with random data while showing the fake CHKDSK screen.

### Step 5: the messages

Whatever happens with the wipe, the installer drops an image to %TEMP%\received_file.png and sets it as the desktop wallpaper. This is the Hebrew message described above.

## Where it went wrong: the installer bug

The most interesting detail in ESET's report is a failure. The installer mishandles Windows handles, which ESET calls "incorrect manipulation", and as a result it cannot locate the ESP. It then skips the UEFI deployment entirely.

ESET's telemetry backs this up. Instead of the boot files, the wiper turned up in four unusual places:

| Path where uefi_eraser.efi was found | What it suggests |
|---|---|
| C:\test\uefi_eraser.efi | A working folder, likely manual |
| %userprofile%\Desktop\uefi_eraser.efi | Copied next to the failed installer |
| C:\uefi_eraser.efi | Dropped at the drive root |
| %userprofile%\Documents\___\uefi_eraser.efi | A hidden-looking subfolder |

ESET's plausible explanation is that the operators saw the installer fail, extracted the UEFI component and tried to put it on the ESP by hand. ESET presents this as plausible, not confirmed.

Smolár's verdict, as quoted by The Hacker News, is that the operators did not even test the installer properly, which points to a relatively unsophisticated operation. He also warns that it could still have achieved its destructive goal under the right conditions.

<figure>
  <img src="/assets/images/experimental/randreaper-uefi-wiper-rusty-boots-israel-key-facts.svg" alt="Key RandReaper figures: two boot files targeted, four odd wiper paths, five ATT&amp;CK techniques, no Secure Boot bypass" width="1200" height="675" loading="lazy">
  <figcaption>The wiper was built to hit two boot files, but ESET found it in four odd folders instead. Data: ESET Research.</figcaption>
</figure>

## Does Secure Boot stop RandReaper?

Yes. UEFI Secure Boot is a firmware feature that only runs boot code signed by a trusted key. RandReaper is unsigned, so Secure Boot denies its execution.

ESET says Secure Boot should be on by default on most Windows 10 and 11 devices, and it saw no telemetry suggesting a Secure Boot bypass. For RandReaper to run, the victim machines would have needed Secure Boot turned off, or the attackers would have needed a bypass that nobody has seen them use.

That is a real limit, not a footnote. Bypasses do exist: we covered [PXEcute, an 18-year-old Secure Boot bypass in UEFI network boot code](/experimental/pxecute-cve-2026-97631-uefi-pxe-secure-boot-bypass/), which shows why firmware patching matters even when Secure Boot is on.

## How does RandReaper compare with other recent wipers?

RandReaper is not the first destructive tool aimed at Israeli organisations in 2026, but it works at a lower layer than most. The comparison below uses ESET's report and our earlier coverage of other cases.

| | RandReaper | destroy_v6 (TSGA case) | FLASHHILL |
|---|---|---|---|
| Purpose | Destroy all disk data | Destroy files on ESXi | Persistent espionage |
| Layer | UEFI, before the OS | VMware ESXi host | NetScaler bootloader |
| Target | Israeli defence-linked firm | Israeli victim of Check Point gateway hack | Telecom and other sectors |
| Message | Hebrew wallpaper, Hebrew boot note | Hebrew political note | None, stays hidden |
| Attribution | Rusty Boots, suspected Iran-aligned | No high-confidence attribution | PLUME CASTLE, suspected China-nexus |
| Main defence | Secure Boot | Patching gateways, ESXi access control | Rebuild from trusted media |

The destroy_v6 case, from our article on the [TSGA backdoor and the ESXi wiper on Check Point gateways](/experimental/tsga-backdoor-check-point-gateways-php2shell-wiper/), is the closest match in tone: a Hebrew political message and an Israeli victim. The [FLASHHILL NetScaler bootkit](/experimental/flashhill-netscaler-bootkit-plume-castle/) shares RandReaper's boot-level position but uses it to hide, not to destroy.

ESET's own May report also mentions a second unattributed Iran-related cluster, MoKhargosh, which together with Rusty Boots showed both espionage capability and destructive potential, and a December 2025 Sandworm wiper incident at a Polish energy company. ESET gives no technical link between these and RandReaper.

## How to detect RandReaper

Detection works best at three points: the installer on Windows, the ESP, and the boot itself.

<figure>
  <img src="/assets/images/experimental/randreaper-uefi-wiper-rusty-boots-israel-detection.svg" alt="Four places defenders can catch the RandReaper wiper, from Secure Boot status to the fake installer" width="1200" height="675" loading="lazy">
  <figcaption>Most of the RandReaper chain leaves traces on Windows before the wipe ever starts. Data: ESET Research.</figcaption>
</figure>

### Indicators ESET publishes

- **Files:** Outlook_Installer.exe on user desktops; uefi_eraser.efi in any of the four paths in the table above; %TEMP%\received_file.png.
- **Hashes:** two SHA-1 values in the report, one for each file. The full MD5, SHA-1 and SHA-256 lists are in the randreaper folder of ESET's malware-ioc repository on GitHub; use those rather than copies.
- **Detection names:** EFI/Diskcoder.RandReaper.A and Win64/Diskcoder.RandReaper.A.

### MITRE ATT&CK techniques listed by ESET

| ID | Technique | How RandReaper uses it |
|---|---|---|
| T1542.003 | Pre-OS Boot: Bootkit | Replaces UEFI boot files on the ESP |
| T1082 | System Information Discovery | Checks firmware type and RDRAND support |
| T1120 | Peripheral Device Discovery | Finds every block device to wipe |
| T1491.001 | Internal Defacement | Hebrew wallpaper and boot messages |
| T1561.001 | Disk Content Wipe | Overwrites disks with random data |

### Log sources and behaviours to watch

- **EDR file events:** any process writing to bootx64.efi or bootmgfw.efi outside a Windows update or a known boot-loader change.
- **ESP mounting:** user-space processes mounting or opening the EFI System Partition, which normal software rarely does.
- **Wallpaper changes:** a policy-managed fleet should not see an unknown process set a wallpaper from %TEMP%.
- **Fleet inventory:** a report of machines with Secure Boot off. That list is your RandReaper exposure.

## How to mitigate RandReaper

ESET's guidance is short, and it maps well to a priority list:

1. **Turn Secure Boot on everywhere you can.** It is the control that stops this wiper outright. Audit for machines where it was turned off for old hardware, Linux dual boot or troubleshooting.
2. **Apply firmware updates promptly.** Secure Boot only helps if the firmware enforcing it has no known bypasses.
3. **Retire unsupported hardware.** Devices that no longer get vendor firmware patches cannot be fixed when a bypass appears.
4. **Monitor the boot chain and the ESP.** Alert on changes to boot files and on unexpected ESP access.
5. **Keep offline backups and a rebuild plan.** A pre-boot wipe destroys data on every attached disk, including removable drives, so backups must live elsewhere. This is general practice, not part of ESET's list.

## What is still unknown

- **How the attackers got in.** ESET does not know the initial access vector.
- **How the installer spread.** ESET says only that it was deployed across multiple machines.
- **How much was destroyed.** The Record reports that researchers have not determined whether the wiper ran successfully, and ESET gives no count of wiped machines.
- **Exact dates.** ESET's report says both mid-March and late March 2026; the attack sits in that window.
- **Attribution.** ESET's Iran link is a suspicion, not a firm attribution, and the group's sponsor is not identified.
- **Operation Epic Fury.** ESET uses the name for context but does not define it in the report.
- **Small differences in coverage.** The Record describes the wallpaper as the attackers' doing; The Hacker News and ESET specify that the installer sets it whether or not the wipe works.

## The bottom line

RandReaper shows that pre-boot wipers are no longer limited to elite teams: a group ESET calls unsophisticated built one in Rust and pointed it at a secondary defence supplier. Its own installer bug and Secure Boot both stood in the way. The practical lesson is plain: find every machine with Secure Boot off, because that list is exactly where a wiper like this would work.

## Sources

- [ESET Research: RandReaper: UEFI wiper targets an Israeli company](https://www.eset.com/blog/en/research/randreaper-uefi-wiper-targets-israeli-company/)
- [ESET: APT Activity Report Q4 2025 to Q1 2026](https://www.eset.com/blog/en/research/eset-apt-activity-report-q4-2025-q1-2026)
- [ESET malware-ioc repository: randreaper](https://github.com/eset/malware-ioc/tree/master/randreaper)
- [The Record: Hackers target Israeli company with military ties in destructive cyberattack](https://therecord.media/hackers-target-israeli-company-with-military-ties-iran)
- [The Hacker News: New RandReaper UEFI Wiper Targets Israeli Defense-Linked Firm to Destroy Disk Data](https://thehackernews.com/2026/12/new-randreaper-uefi-wiper-targets.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
