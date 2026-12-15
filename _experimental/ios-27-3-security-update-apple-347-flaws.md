---
title: "iOS 27.3 Security Update: 347 Flaws and the One to Rush"
short_title: "iOS 27.3 Security"
description: "The iOS 27.3 security update fixes 137 flaws, part of 347 Apple patched on 14 December 2026, including a libxslt bug exploited in Chrome. What to patch first."
date: 2026-12-15
order: 419
image: /assets/images/experimental/ios-27-3-security-update-apple-347-flaws.png
image_alt: "Social card for the iOS 27.3 security update, part of Apple's 347-flaw December 2026 release"
tags: [iOS 27.3 security update, macOS 27.3, Apple security update, CVE-2026-125350, CVE-2026-132473, patch management, vulnerability management]
tldr:
  - "On 14 December 2026 Apple published 10 security advisories covering 347 unique CVEs. iOS and iPadOS 27.3 fix 137 of them, macOS Golden Gate 27.3 fixes 268."
  - "Apple does not mark any of the 347 as exploited. One of them, the libxslt bug CVE-2026-125350, was already exploited against Chrome users and fixed there on 9 November, 35 days earlier."
  - "The most serious Mac-only fixes are remote: an OpenSSH flaw (CVE-2026-132473) that can lead to code execution and a Remote Management login bypass (CVE-2026-132477), both fixed only in macOS Golden Gate 27.3."
  - "Patch iPhones to iOS 27.3 or 26.7.4 and Macs to Golden Gate 27.3, Tahoe 26.7.4 or Sequoia 15.8.4. Until Macs are patched, turn off Remote Login and Remote Management where they are not needed."
faq:
  - q: "What does the iOS 27.3 security update fix?"
    a: "Apple's advisory for iOS 27.3 and iPadOS 27.3 lists 137 CVEs. The largest groups are WebKit (24 entries), Model I/O (12) and the kernel (9). They include a kernel use-after-free that can give an app root privileges and a flaw that let an app log keystrokes in other apps."
  - q: "Is the iOS 27.3 update urgent?"
    a: "Yes, but not for a confirmed attack on iPhones. Apple does not say any of the fixes were exploited. The reason to move quickly is CVE-2026-125350 in libxslt, which Google said was exploited against Chrome users in November, and the large number of kernel and WebKit fixes."
  - q: "Has Apple said any 27.3 flaw is being exploited?"
    a: "No. None of the 10 advisories published on 14 December 2026 contains Apple's usual wording about possible exploitation, and Help Net Security and Daily CyberSecurity both report no confirmed exploitation."
  - q: "Does iOS 27.3 fix the Hotd0g zero-day?"
    a: "Not that anyone has confirmed. The iOS 27.3 advisory has no entry for siriactionsd, the service Hotd0g abuses, and neither Apple nor the researcher has said it is fixed."
  - q: "Which iPhones get iOS 27.3?"
    a: "iPhone 11 and later. iOS 26.7.4 also covers iPhone 11 and later plus some older iPads. iPhone XS, XS Max and XR, which run iOS 18, got no update on 14 December; their last fix was iOS 18.7.12 on 9 November."
  - q: "What is CVE-2026-132473 in macOS 27.3?"
    a: "It is an OpenSSH path handling flaw in macOS Golden Gate that Apple says may let a remote attacker cause arbitrary code execution. It is fixed in macOS Golden Gate 27.3 and is credited to a researcher called lokerxx."
  - q: "How many vulnerabilities did Apple fix in December 2026?"
    a: "347 unique CVEs across 10 advisories: iOS and iPadOS 27.3 and 26.7.4, macOS Golden Gate 27.3, Tahoe 26.7.4 and Sequoia 15.8.4, tvOS, watchOS and visionOS 27.3, Safari 27.3 and Xcode 27.3."
  - q: "How do I check if my iPhone has the update?"
    a: "Open Settings, then General, then About, and check the iOS version. It should read 27.3, or 26.7.4 if you stay on iOS 26. Organisations can read the OS version from their MDM inventory."
---

Apple fixed 347 security flaws in a single day, and one of them was already a known weapon. CVE-2026-125350, a libxslt bug that Google said was exploited against Chrome users in November, reached iPhones, Macs and Safari only on 14 December, 35 days later.

The iOS 27.3 security update is Apple's December 2026 patch for iPhone and iPad: it fixes 137 vulnerabilities, including that libxslt bug, a kernel flaw that can give an app root and a bug that let one app log keystrokes typed into others. It shipped on 14 December 2026 alongside nine other advisories, including macOS Golden Gate 27.3 with 268 fixes. Apple does not say any of them were exploited, but the libxslt fix alone is reason to install it this week.

The figures in this article come from Apple's machine-readable advisories (the CSAF JSON files behind each security notes page), counted on 15 December 2026, and from news coverage published the same day.

* TOC
{:toc}

## What is in the iOS 27.3 security update?

The iOS 27.3 security update is a set of 137 CVE fixes for iPhone 11 and later and current iPads, published by Apple on 14 December 2026 in advisory 150141. A CVE (Common Vulnerabilities and Exposures) identifier is the public reference number given to one specific flaw.

The fixes are spread across dozens of system components. The biggest groups in the iOS advisory are:

| Component | CVEs in iOS 27.3 | What it does |
|---|---|---|
| WebKit | 24 | The engine behind Safari and every in-app browser |
| Model I/O | 12 | Parses 3D model files |
| Kernel | 9 | The core of the operating system |
| CoreUI, ImageIO, SceneKit | 4 each | Interface assets, image decoding, 3D scenes |
| Secure Exclaves | 3 | Isolated areas that protect sensitive data even from the kernel |

### The iOS fixes that matter most

Most entries describe crashes or privacy leaks that need an app already on the device. A handful stand out:

- **CVE-2026-125350, libxslt.** Processing crafted web content may lead to memory corruption. Apple describes a double free; Google described the same CVE in Chrome as a use-after-free. This is the bug with a known exploit in another product.
- **CVE-2026-132409, Kernel.** An app may be able to gain root privileges through a use-after-free. Credited to Paweł Płatek of Trail of Bits. Root on a phone means the app escapes every normal restriction.
- **CVE-2026-145401, BackBoardServices.** An unprivileged app may be able to log keystrokes in other apps, including secure input fields such as password boxes. Apple found this one itself.
- **CVE-2026-113926, Kernel.** An app that already has kernel read and write access may bypass Pointer Authentication, a hardware check that blocks tampered code pointers. This is the kind of fix that breaks exploit chains rather than single bugs.
- **CVE-2026-145399, Always-On Processor.** A remote attacker may cause app termination or heap corruption. It is listed only for iOS 27.3.
- **CVE-2026-132526, Wi-Fi.** An attacker in physical proximity may be able to corrupt process memory.

<figure>
  <img src="/assets/images/experimental/ios-27-3-security-update-apple-347-flaws-key-numbers.svg" alt="Headline figures from Apple's 14 December 2026 release: 347 CVEs, 10 advisories, 137 in iOS 27.3" width="1200" height="675" loading="lazy">
  <figcaption>Apple shipped 347 unique fixes in one day and labelled none of them as exploited. Data: Apple security advisories.</figcaption>
</figure>

## How big was Apple's December 2026 release?

Apple published 10 advisories on 14 December 2026 that together fix 347 unique CVEs. The same CVE often appears in several advisories, so the per-product counts add up to far more than 347.

| Release | CVEs | Runs on |
|---|---|---|
| macOS Golden Gate 27.3 | 268 | Apple silicon Macs |
| macOS Sequoia 15.8.4 | 211 | Older supported Macs |
| macOS Tahoe 26.7.4 | 205 | Macs that stay on Tahoe |
| iOS and iPadOS 27.3 | 137 | iPhone 11 and later, current iPads |
| visionOS 27.3 | 117 | Apple Vision Pro |
| iOS and iPadOS 26.7.4 | 97 | iPhone 11 and later, older iPads |
| tvOS 27.3 | 74 | Apple TV 4K 2nd generation and later |
| watchOS 27.3 | 61 | Apple Watch Series 9 and later |
| Safari 27.3 | 31 | Safari on Sequoia and Tahoe |
| Xcode 27.3 | 3 | Developer tools on Tahoe 26.6 and later |

Daily CyberSecurity also reported 347 unique flaws across 10 advisories, which matches our count from Apple's files. Its own summary box gives smaller totals, so use Apple's advisories as the reference.

<figure>
  <img src="/assets/images/experimental/ios-27-3-security-update-apple-347-flaws-cves-per-release.svg" alt="Bar chart of CVEs fixed per Apple release on 14 December 2026, led by macOS Golden Gate 27.3" width="1200" height="675" loading="lazy">
  <figcaption>Macs carry the most fixes: every macOS line gets more than 200, against 137 for iOS 27.3. Data: Apple security advisories.</figcaption>
</figure>

### iOS 27.3 versus iOS 26.7.4

The two iPhone updates are not the same patch. iOS 27.3 has 137 CVEs and iOS 26.7.4 has 97. Only 75 appear in both; 62 are only in 27.3 and 22 are only in 26.7.4.

Two of the most important fixes, the libxslt bug and the keystroke logging flaw, are listed for iOS 27.3 but not for iOS 26.7.4. Apple does not say whether iOS 26 was ever affected by them. If you can move a device to iOS 27.3, that is the more complete fix.

## Why does CVE-2026-125350 make this update urgent?

CVE-2026-125350 is the one fix in this release with a public exploitation history. Google said in November that an exploit for it existed in the wild and fixed it in Chrome 157.0.8103.50 and .51 on 9 November 2026, according to BleepingComputer. CISA added it to its Known Exploited Vulnerabilities (KEV) catalog, the US government list of flaws seen in real attacks, on 10 November.

The bug sits in libxslt, an old open-source library that transforms XML documents with XSLT stylesheets. Chrome and Apple's WebKit both use it, which is why a Chrome zero-day turned into an Apple fix. We covered the Chrome side in our breakdown of [the 27-year-old Chrome XSLT zero-day](/experimental/chrome-cve-2026-125350-libxslt-xslt-zero-day/).

<figure>
  <img src="/assets/images/experimental/ios-27-3-security-update-apple-347-flaws-libxslt-timeline.svg" alt="Timeline of CVE-2026-125350 from the Chrome fix on 9 November to Apple's fix on 14 December" width="1200" height="675" loading="lazy">
  <figcaption>Apple users waited 35 days for a fix Chrome users got in November. Data: Google, CISA, Apple, BleepingComputer.</figcaption>
</figure>

### What Apple does and does not say

Apple's entry says only that crafted web content may lead to memory corruption, and it credits Luc from Noventiq RedTeam, Ben Sparks and an anonymous researcher. It does not say the bug was exploited on Apple devices.

That gap matters. Google's warning covered Chrome, and no source we read reports an attack against Safari or iOS with this bug. But a working exploit for the shared library existed for at least five weeks before Apple's patch, and adapting browser exploits between engines is routine work for well-funded attackers. Treat it as a known-exploited class of bug, not a theoretical one.

## Which macOS 27.3 flaws are the most serious?

macOS Golden Gate 27.3 fixes 268 CVEs, and a few of them can be reached over the network without an app on the machine. These are the ones to look at first on Macs:

| CVE | Component | Apple's impact statement (paraphrased) | Fixed in |
|---|---|---|---|
| CVE-2026-132473 | OpenSSH | A remote attacker may cause arbitrary code execution | Golden Gate 27.3 only |
| CVE-2026-132477 | Remote Management | A network attacker may log in to Remote Management without valid credentials | Golden Gate 27.3 only |
| CVE-2026-145393 | CUPS | A remote user may cause a crash or arbitrary code execution | All three macOS lines |
| CVE-2026-112579 | CUPS | Adding a malicious printer on the local network may lead to code execution | All three macOS lines |
| CVE-2026-132453 | rsync | A remote attacker may overwrite existing files | All three macOS lines |
| CVE-2026-132463 | Kernel | A remote attacker may cause a system crash or corrupt kernel memory | 27.3 releases |

### OpenSSH and Remote Management

CVE-2026-132473 is a path handling flaw in the OpenSSH component of macOS Golden Gate, credited to a researcher called lokerxx. Daily CyberSecurity lists it at CVSS 9.8 and classifies it as a path traversal weakness (CWE-22); Apple publishes no score. OpenSSH is the software behind the Mac's Remote Login setting, so the flaw matters most on Macs where Remote Login is switched on.

CVE-2026-132477 is an authentication flaw in Remote Management, the Apple Remote Desktop service many IT teams use to manage Mac fleets. Apple says an attacker on the network may be able to authenticate without valid credentials. Both fixes are listed only for Golden Gate 27.3, which suggests the bugs are specific to that release, although Apple does not say so.

### CUPS, the printing system

CUPS is the printing system macOS shares with Linux. CVE-2026-145393 is an input validation flaw that a remote user may use to crash it or run code; Apple credits OpenAI Codex Security (Khai Tran) and Tristan Madani of Talence Security. A second CUPS fix, CVE-2026-112579, covers code execution after a malicious printer is added from the local network.

<figure>
  <img src="/assets/images/experimental/ios-27-3-security-update-apple-347-flaws-macos-components.svg" alt="Bar chart of the macOS Golden Gate 27.3 components with the most fixes, led by WebKit and the kernel" width="1200" height="675" loading="lazy">
  <figcaption>WebKit, the kernel and file parsers account for most of the Mac fixes. Data: Apple advisory 150143.</figcaption>
</figure>

### Local privilege escalation on the Mac

Several fixes let a local app become root: CVE-2026-132409 in the kernel, CVE-2026-132464 in Bluetooth and CVE-2026-114017 in LoginWindow. Others let an app escape its sandbox, such as CVE-2026-114013 in SMB and CVE-2026-132466 in FaceTime, or skip Gatekeeper checks, such as CVE-2026-132288 in SMB. Gatekeeper is the macOS check that blocks unsigned or unapproved downloaded apps.

These do not let an attacker in by themselves. They are what an attacker uses after a phishing payload or a malicious download runs, to turn one compromised user session into full control of the machine.

## Who is affected and how do you check?

Every supported Apple device is affected by part of this release. The question is which version each device needs.

1. **iPhone and iPad:** check Settings, General, About. You want iOS or iPadOS 27.3, or 26.7.4 if you stay on iOS 26. Both cover iPhone 11 and later.
2. **Older iPhones:** iPhone XS, XS Max and XR run iOS 18 and got no update on 14 December. Their last security release was iOS 18.7.12 on 9 November 2026. Track whether Apple ships an iOS 18 fix for these flaws.
3. **Mac:** Apple menu, About This Mac. You want Golden Gate 27.3, Tahoe 26.7.4 or Sequoia 15.8.4. Macs on Sequoia or Tahoe also need Safari 27.3.
4. **Watch, TV and Vision Pro:** watchOS 27.3 (Series 9 and later), tvOS 27.3 (Apple TV 4K 2nd generation and later) and visionOS 27.3.
5. **Developers:** Xcode 27.3 fixes CVE-2026-132383, where cloning a crafted repository may lead to remote code execution.

For fleets, pull the OS build from your MDM (mobile device management) inventory and list devices below the fixed versions. Then check which Macs have Remote Login, Remote Management or printer sharing turned on, because those carry the network-reachable fixes.

## How to detect exploitation attempts

Apple publishes no indicators of compromise and no MITRE ATT&CK mapping for these fixes, and no source reports active exploitation. Detection here is about watching the exposed services until every device is patched.

### Log sources to watch on Macs

- **SSH:** inbound connections to TCP port 22 from outside your management network, and unexpected sshd crashes in the macOS unified log or crash reports.
- **Remote Management:** successful Apple Remote Desktop or Screen Sharing sessions that do not match a ticket or a known admin, especially from new source addresses.
- **CUPS:** new printers added without a change request, and cupsd crashes.
- **EDR telemetry:** child processes of sshd, cupsd or the Remote Management agent that you do not normally see, and any process that gains root without an admin login.

### ATT&CK techniques to map to

These mappings are ours, not Apple's: Remote Services: SSH (T1021.004) and VNC (T1021.005) for the network flaws, Exploitation for Client Execution (T1203) for the libxslt and WebKit bugs, and Exploitation for Privilege Escalation (T1068) for the kernel, Bluetooth and LoginWindow fixes.

## What should defenders do now?

1. **Patch iPhones and iPads this week.** iOS 27.3 closes the libxslt bug with known exploitation in Chrome and the keystroke logging flaw. Use MDM to enforce a deadline rather than waiting for users.
2. **Patch Macs on Golden Gate first.** They carry the OpenSSH and Remote Management fixes that no other macOS line needs.
3. **Turn off Remote Login and Remote Management where they are not used.** Daily CyberSecurity gives the same advice for Macs that cannot be patched quickly. Where you need them, restrict them to your management network.
4. **Block untrusted network printers.** Do not let users add printers discovered on guest or public networks until CUPS is patched.
5. **Update Safari on Sequoia and Tahoe.** Safari 27.3 ships separately on those versions and carries the WebKit and libxslt fixes.
6. **Update Xcode** on developer machines before anyone clones an unfamiliar repository.
7. **List iOS 18 devices.** They received no fix on 14 December; plan replacement or extra controls for them.

The December patch cycle was heavy across vendors. See our notes on [December 2026 Patch Tuesday](/experimental/december-2026-patch-tuesday-zero-days-wormable/) and the [Android December 2026 update](/experimental/android-december-2026-security-update-cve-2026-59024/) to schedule all three together.

## How does iOS 27.3 compare with earlier Apple updates?

iOS 27.3 is a large update, but not Apple's largest of the autumn. Counting from Apple's advisories:

| Release | Date | iOS CVEs | macOS Golden Gate CVEs | Marked exploited by Apple |
|---|---|---|---|---|
| 27.2 | 26 Oct 2026 | 206 | 323 | None |
| 27.2.1 | 9 Nov 2026 | 9 | Not counted | None |
| 27.3 | 14 Dec 2026 | 137 | 268 | None |

### The Hotd0g question

The most common question about iOS 27.3 this week is whether it fixes Hotd0g, the iOS sandbox escape published on GitHub on 11 December. The 27.3 advisory has no entry for siriactionsd, the service Hotd0g abuses, and neither Help Net Security nor Daily CyberSecurity mentions it. Our [Hotd0g iOS zero-day analysis](/experimental/hotd0g-ios-zero-day-sandbox-escape/) covers what it reaches and how to limit it. Install 27.3 anyway; it closes many other paths.

## What is still unknown?

- **Whether CVE-2026-125350 was used against Apple users.** Google confirmed exploitation in Chrome; Apple says nothing about its own platforms.
- **Why some fixes are missing from iOS 26.7.4.** Apple does not say whether iOS 26 was affected by the libxslt and keystroke logging flaws.
- **Severity scores.** Apple publishes no CVSS scores. The 9.8 scores for the OpenSSH and CUPS flaws come from Daily CyberSecurity, not Apple.
- **Whether CVE-2026-132473 is an upstream OpenSSH bug.** Apple's entry does not say whether the flaw is in Apple's changes or in OpenSSH itself, so other systems may or may not be affected.
- **iOS 18 devices.** There is no word on a fix for iPhone XS and XR.

## The bottom line

The iOS 27.3 security update fixes 137 flaws on iPhone, and the whole release fixes 347 across Apple's platforms. Apple marks none as exploited, but one of them was already exploited in Chrome five weeks earlier, so patch iPhones this week. On Macs, update Golden Gate first and switch off Remote Login and Remote Management wherever nobody uses them.

## Sources

- [Apple security releases index](https://support.apple.com/en-us/100100)
- [Apple: security content of iOS 27.3 and iPadOS 27.3](https://support.apple.com/en-us/150141)
- [Apple: security content of iOS 26.7.4 and iPadOS 26.7.4](https://support.apple.com/en-us/150142)
- [Apple: security content of macOS Golden Gate 27.3](https://support.apple.com/en-us/150143)
- [Apple: security content of macOS Tahoe 26.7.4](https://support.apple.com/en-us/150144)
- [Apple: security content of macOS Sequoia 15.8.4](https://support.apple.com/en-us/150145)
- [Apple: security content of Xcode 27.3](https://support.apple.com/en-us/150150)
- [Apple: security content of iOS 27.2 and iPadOS 27.2](https://support.apple.com/en-us/149230)
- [Help Net Security: Apple 27.3 software updates](https://www.helpnetsecurity.com/2026/12/15/apple-27-3-software-updates/)
- [Daily CyberSecurity: Apple December 2026 update fixes 347 flaws](https://securityonline.info/apple-december-2026-update-cve-2026-132473/)
- [BleepingComputer: Google patches eighth Chrome zero-day exploited this year](https://www.bleepingcomputer.com/news/security/google-patches-eighth-chrome-zero-day-exploited-in-attacks-this-year/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
