---
title: "Hotd0g iOS Zero-Day: 140 Days Unpatched, Now on GitHub"
short_title: "Hotd0g iOS Zero-Day"
description: "Hotd0g is an unpatched iOS zero-day from lostfnm that lets one app read other apps' data on iOS 15.0 to 27.3 RC. What it reaches and how to protect iPhones."
date: 2026-12-15
order: 415
image: /assets/images/experimental/hotd0g-ios-zero-day-sandbox-escape.png
image_alt: "Social card about the Hotd0g iOS zero-day, a sandbox escape published on GitHub by lostfnm"
tags: [Hotd0g, iOS zero-day, iOS sandbox escape, Apple, siriactionsd, mobile security, vulnerability management]
tldr:
  - "Hotd0g is an iOS sandbox escape published as a zero-day on GitHub (lostfnm/hotd0g) on 11 December 2026. Its author says it works on iOS 15.0 through the iOS 27.3 release candidate."
  - "A malicious app already on the iPhone can read and write other apps' data containers, media and parts of the user Library. Keychain, the TCC privacy database and live Health data stay out of reach."
  - "The researcher says Apple got the report on 24 July 2026, 140 days before release. There is no CVE, no Apple statement and no confirmed patch as of 15 December, and no reported in-the-wild use."
  - "It is not remote or zero-click. The defence is controlling which apps reach your devices: block sideloaded and enterprise-signed apps you did not approve, and install iOS updates the day a fix ships."
faq:
  - q: "What is the Hotd0g iOS zero-day?"
    a: "Hotd0g is a sandbox escape for iOS published on GitHub by the researcher lostfnm on 11 December 2026. It lets an app on the device read and write files that belong to other apps, which the iOS sandbox is supposed to prevent."
  - q: "Which iOS versions does Hotd0g affect?"
    a: "The author says iOS 15.0 through the iOS 27.3 release candidate. Independent testing by the WQ Files maintainer covers iOS 15.8.8, 16, 17, 18 and iPadOS 27.0.1, which is narrower than the full claimed range."
  - q: "Does iOS 27.3 fix Hotd0g?"
    a: "Not confirmed. Apple released iOS 27.3 on 14 December 2026, but no source has confirmed that it fixes Hotd0g, and the researcher has not marked the bug as fixed. One WQ Files user on the final 27.3 build reported the route failing, which is not proof of a patch."
  - q: "Can Hotd0g hack my iPhone remotely?"
    a: "No. Hotd0g needs code already running on the device, so an attacker must first get a malicious app installed. It is not a remote or zero-click exploit on its own."
  - q: "What data can Hotd0g access?"
    a: "Files owned by the mobile user under /private/var/mobile/Containers, /private/var/mobile/Media and /private/var/mobile/Library, which covers other apps' data containers, photos and media, and parts of the user Library. The author says Keychain, TCC and live Health data are excluded."
  - q: "Does Hotd0g have a CVE number?"
    a: "Not as of 15 December 2026. None of the coverage reports a CVE identifier or an Apple advisory for Hotd0g."
  - q: "Is Hotd0g being exploited in the wild?"
    a: "There are no public reports of malicious use. CyberInsider found none, and Cyber Press notes that the disclosure does not identify any victim, operator or intrusion. The code is public, though, so that can change."
  - q: "What is WQ Files and how is it related to Hotd0g?"
    a: "WQ Files (kolbicz/WQFiles) is an open-source iOS file manager and cache cleaner that uses sandbox escapes instead of a jailbreak. It added Hotd0g on 12 December 2026 as a route for iOS 15 to 18 and for iOS 27.3 beta 2 and later, where Apple patched the earlier worse_query escape."
---

An iPhone app should never be able to open another app's database. Hotd0g, published on GitHub four days ago, does exactly that on every iOS version from 15.0 to the 27.3 release candidate, and its author says Apple sat on the report for five months.

Hotd0g is an unpatched iOS sandbox escape released on 11 December 2026 by the researcher who goes by lostfnm, in the repository `lostfnm/hotd0g`. It lets an app running on the device read and write other apps' data containers, media and parts of the user Library by abusing `siriactionsd`, the background service behind Apple Shortcuts. It has no CVE, it needs a malicious app on the phone, and there are no public reports of attacks yet.

The first public appearance was the GitHub repository itself, created on 11 December 2026 at 20:58 UTC, according to the GitHub API. It was posted to Hacker News on 12 December, and TheCyberSecGuru (13 December), CyberInsider and Cyber Press (both 14 December) followed.

* TOC
{:toc}

## What is the Hotd0g iOS zero-day?

Hotd0g is a sandbox escape. The iOS sandbox is the rule set that keeps each app inside its own folder, so a game cannot read your banking app's files. A sandbox escape is a bug that lets an app step outside that folder.

According to the author's write-up, Hotd0g can read and write anything owned by the `mobile` user under three roots: `/private/var/mobile/Containers`, `/private/var/mobile/Media` and `/private/var/mobile/Library`. The author lists three exclusions: the Keychain, the TCC database and live Health data. TCC (Transparency, Consent and Control) is the system that records which app may use the camera, microphone, contacts and so on.

### Hotd0g key facts

| Item | Detail |
|---|---|
| Name | Hotd0g (also written hotd0g or hotdog) |
| Repository | lostfnm/hotd0g on GitHub, GPL-3.0 licence |
| Author | lostfnm; Cyber Press names the researcher as Simon Münch |
| Released | 11 December 2026 |
| Affected (author's claim) | iOS 15.0 to iOS 27.3 RC |
| CVE | None assigned as of 15 December 2026 |
| Attacker needs | An app running on the device |
| Reaches | Other apps' data, media, parts of Library |
| Does not reach | Keychain, TCC, live Health data |
| Known exploitation | None reported |

<figure>
  <img src="/assets/images/experimental/hotd0g-ios-zero-day-sandbox-escape-key-numbers.svg" alt="Four headline numbers for Hotd0g: 140 days, 3 data roots, 205 forks and 0 CVEs" width="1200" height="675" loading="lazy">
  <figcaption>The report sat with Apple for 140 days, and the public code was forked 205 times in four days. Data: lostfnm/hotd0g, GitHub API.</figcaption>
</figure>

## Why was Hotd0g released as a zero-day?

A zero-day is a flaw that is public before the vendor has a fix. The author says this was not the plan. In the repository's "Notes to Apple", lostfnm writes that the bug was reported on 24 July 2026, that the report did not move, and that a "Fall 2026" fix estimate later vanished from it.

The author gives a second reason: at least two other people already had the exploit. Coverage words this differently. CyberInsider and Cyber Press say others "obtained" it, while TheCyberSecGuru says others found the same bug independently. The author's own concern was that Apple's bounty rules reward only unpublished reports, so a researcher who waits risks losing both the payout and the credit if someone else publishes first. TheCyberSecGuru notes that disclosing before a fix makes a report ineligible for a reward under Apple's guidelines.

From report to release took 140 days.

<figure>
  <img src="/assets/images/experimental/hotd0g-ios-zero-day-sandbox-escape-disclosure-timeline.svg" alt="Timeline from the July 2026 Apple report to the December 2026 GitHub release and iOS 27.3" width="1200" height="675" loading="lazy">
  <figcaption>Hotd0g went from private report to public exploit in 140 days, and iOS 27.3 shipped three days after release. Data: lostfnm/hotd0g, WQ Files, Apple.</figcaption>
</figure>

## How does Hotd0g work?

The chain has two bugs. This section explains them at a conceptual level, as the public write-up does; it is not a recipe.

### Bug 1: a missing permission check in siriactionsd

`siriactionsd` is the iOS daemon that runs and syncs Shortcuts. It runs as the `mobile` user, has extra sandbox exceptions, and exposes an XPC service called `com.apple.siri.VoiceShortcuts.xpc` with about 70 methods. XPC is the iOS mechanism apps and system services use to talk to each other.

One method resolves a file bookmark supplied by the caller and hands back a file URL with a sandbox extension attached. A sandbox extension is a token that grants access to one specific path that would otherwise be blocked. A file bookmark is a saved reference to a file that iOS can later turn back into a path.

According to the write-up, a sibling method checks whether the calling app is allowed to resolve file bookmarks and returns "Access was denied" when it is not. The vulnerable method skips that check. The author's summary: Apple "just forgot to add the check".

### Bug 2: an unchecked integrity value and a path traversal

Bookmarks that point into a File Provider contain an identifier with four parts: an integrity value (a per-app HMAC), the provider, the domain and the item. A File Provider is the iOS component that serves files from a source such as iCloud Drive or Photos.

The write-up says `siriactionsd` never verifies the integrity value on this code path. An app can keep a genuine value and change the provider and item freely.

The author then targets `PhotosFileProvider`, which has a path traversal: an item path made of `../` steps walks out of the Photos tree into other apps' data containers and `/private/var/mobile/Media`. A second provider, `LocalStorage`, resolves files by inode number, which extends reach to `/private/var/mobile/Library`.

<figure>
  <img src="/assets/images/experimental/hotd0g-ios-zero-day-sandbox-escape-attack-chain.svg" alt="Six-step diagram of the Hotd0g chain from a local app to other apps' files" width="1200" height="675" loading="lazy">
  <figcaption>Hotd0g needs a local app, then chains a missing check in siriactionsd with a Photos path traversal. Data: lostfnm/hotd0g write-up.</figcaption>
</figure>

### What Hotd0g cannot do

The limits matter as much as the reach:

- **No remote entry.** All three news sources say code must already run on the device. Hotd0g is a second stage, not a way in.
- **No Keychain.** Saved passwords and tokens in the Keychain are excluded.
- **No TCC or live Health.** It cannot grant itself camera or microphone permissions through TCC.
- **No kernel or root access.** TheCyberSecGuru notes there is no kernel exploit and no special entitlement beyond a normal sideloaded app.
- **Reach varies by version.** WQ Files documents that on iOS 15 to 18, Hotd0g's grant for some Library folders is refused, and that all of Library was refused on iOS 18.7.8.

That still leaves a lot: other apps' databases, message caches, documents and the photo library are all inside the reachable roots.

## Who is affected by Hotd0g?

Any iPhone or iPad on a version in the claimed range is exposed if a malicious app gets installed. The practical risk depends on how that app arrives.

### Claimed versus tested versions

The author claims iOS 15.0 to 27.3 RC. Testing by others is narrower. The WQ Files README says Hotd0g was tested with a free developer certificate on iOS 15.8.8, 16, 17, 18 and iPadOS 27.0.1, and that on iOS 18 and 27 it needs a FileProvider carrier, an extra component the app must ship. CyberInsider cites user reports of success on iOS 17.6.1 and on 27.3 RC.

### Does iOS 27.3 fix it?

That is the question most iPhone owners have, and nobody has answered it yet. Apple released iOS 27.3 and iOS 26.7.4 on 14 December 2026. Our reading of the iOS 27.3 security notes found no entry naming `siriactionsd`, the VoiceShortcuts service or a File Provider path traversal, and no credit to lostfnm. As of 15 December the repository still describes Hotd0g as a zero-day.

One WQ Files user on the final iOS 27.3 build (24C69) reported on 14 December that the Hotd0g route failed, with the Shortcuts service cutting every connection. A single failed run is not proof of a fix. Update to 27.3 anyway, and wait for Apple or the researcher to confirm.

### How to check your exposure

1. Which iOS versions are in your fleet? Anything from 15.0 up is in the claimed range.
2. Which devices allow apps from outside the App Store: enterprise-signed, developer-signed, TestFlight or third-party stores?
3. Which apps on those devices were not approved by you?
4. Do any apps hold data you would not want another app to read, such as health, finance or messaging data stored in their containers?

## Hotd0g vs worse_query and other iOS app threats

Hotd0g is not the first escape of this kind this year. WQ Files was originally built on an earlier escape called worse_query. Its README says Apple patched worse_query in iOS 27.3 beta 2 (build 24C5049d), and WQ Files now falls back to Hotd0g there and on iOS 15 to 18.

| | Hotd0g | worse_query | UltraMob (MySupport) |
|---|---|---|---|
| Type | Sandbox escape | Sandbox escape | Spyware app |
| Public since | 11 Dec 2026 | Used in WQ Files from November 2026 | See our article |
| Delivery | Any installed app | Any installed app | App Store |
| Fixed | Not confirmed | iOS 27.3 beta 2, per WQ Files | Not a code bug |
| Reaches | Containers, Media, Library | Containers on iOS 26 and 27 | What its permissions allow |

The comparison shows why Hotd0g matters. A spyware app such as [UltraMob, which sat in the App Store as MySupport for six months](/experimental/ultramob-spyware-mysupport-app-store/), is limited to the permissions it asks for. A sandbox escape removes that limit, so the same app could read other apps' files without asking. Web-delivered chains such as [MoldyRoost's malvertising exploits against iPhones](/experimental/moldyroost-iphone-malvertising-ios-exploits/) are a different, remote class of threat.

### Why the GitHub numbers matter

Public code spreads fast. A GitHub search on 15 December found more than 20 new repositories with hotd0g in the name or description created between 11 and 14 December, most of them builds and forks. The original has 727 stars and 205 forks.

<figure>
  <img src="/assets/images/experimental/hotd0g-ios-zero-day-sandbox-escape-github-stars.svg" alt="Bar chart of GitHub stars for WQFiles, lostfnm/hotd0g and a hotd0g-files fork" width="1200" height="675" loading="lazy">
  <figcaption>WQ Files, which bundles Hotd0g, is the most-starred project in this cluster. Data: GitHub API, 15 December 2026.</figcaption>
</figure>

Not all of that is malicious. WQ Files is a cache cleaner and file manager. But every one of these builds is an unreviewed app that asks to be sideloaded, and a trojanised copy would look the same to a user.

## How to detect Hotd0g abuse

Detection on iOS is hard, because defenders cannot run an EDR agent with full process visibility on an iPhone. None of the sources publish indicators of compromise or MITRE ATT&CK mappings for Hotd0g. Focus on what you can see.

### MDM app inventory

Your mobile device management (MDM) inventory is the best signal. Look for apps that are sideloaded, enterprise-signed, signed with a free developer certificate or installed through third-party stores. TheCyberSecGuru suggests reviewing sideloaded and enterprise-signed apps through MDM inventory.

### Known names

Look for app names and bundle identifiers tied to the public projects: WQ Files, and builds whose names contain hotd0g. A legitimate tool on a managed device is still a policy problem, because it gives a non-system app access to every other app's data.

### Behaviour

According to the write-up, the exploit talks to the `com.apple.siri.VoiceShortcuts.xpc` service and resolves File Provider bookmarks. TheCyberSecGuru proposes apps that talk to this service as a review heuristic. In practice this needs a sysdiagnose or a mobile threat defence product that can see XPC activity; ordinary MDM cannot.

## How to protect iPhones from Hotd0g

In order of impact:

1. **Update to iOS 27.3 or iOS 26.7.4 now.** A fix is not confirmed, but these releases close other bugs, including worse_query, and you will need to be current when the Hotd0g fix ships.
2. **Block unapproved app installs.** On supervised devices, restrict installs to the App Store and your own managed apps, and remove enterprise and developer certificates you do not recognise.
3. **Audit sideloaded and enterprise-signed apps.** Remove anything you cannot account for, starting with file managers and cleaners that claim to work without a jailbreak.
4. **Tell users not to sideload.** All three news sources give the same advice: install apps only from trusted sources.
5. **Watch Apple's security releases.** Look for an entry covering Shortcuts, `siriactionsd` or File Provider, and patch within days when it appears.
6. **Limit sensitive data stored locally.** For apps you build, keep secrets in the Keychain, which Hotd0g cannot reach, not in plain files inside the app container.

If you are a developer, point six is the durable lesson. Any data in your container is one sandbox escape away from another app.

## What is still unknown about Hotd0g

- **Whether iOS 27.3 fixes it.** No confirmation from Apple or the researcher.
- **Apple's position.** No source reports an Apple statement.
- **Who else has it.** The author says at least two others do; sources disagree on whether they found it or obtained it.
- **The researcher's name.** Cyber Press names Simon Münch; the other sources use only the handle lostfnm.
- **The exact version range.** Independent tests cover fewer versions than the 15.0 to 27.3 RC claim.
- **App Store review.** TheCyberSecGuru says it is unclear whether App Store review would catch an app calling this XPC method. Without that answer, treat App Store apps as lower risk, not zero risk.

For another case where an isolation boundary failed for an unexpected reason, see our breakdown of [the Claude Cowork sandbox escape](/experimental/claude-cowork-sandbox-escape-cyera-black-hat/).

## The bottom line

Hotd0g turns any app on an iPhone into one that can read other apps' data, and the code has been public since 11 December with no confirmed fix. It cannot get onto a phone by itself, so the defence is controlling which apps reach your devices. Update to iOS 27.3, block sideloading on managed devices, and patch within days when Apple ships a confirmed fix.

## Sources

- [lostfnm/hotd0g on GitHub (author's write-up)](https://github.com/lostfnm/hotd0g)
- [kolbicz/WQFiles on GitHub (README, releases and issues)](https://github.com/kolbicz/WQFiles)
- [CyberInsider: iOS zero-day lets apps escape sandbox and access private data](https://cyberinsider.com/hotd0g-ios-sandbox-escape-zero-day-exploit/)
- [TheCyberSecGuru: hotd0g iOS zero-day, unpatched sandbox escape](https://thecybersecguru.com/exploits/hotd0g-ios-sandbox-escape-zero-day/)
- [Cyber Press: new iOS zero-day sandbox escape exploit](https://cyberpress.org/ios-zero-day-sandbox/)
- [Apple security releases](https://support.apple.com/en-us/100100)
- [Apple: about the security content of iOS 27.3 and iPadOS 27.3](https://support.apple.com/en-us/150141)
- [Hacker News search: hotd0g](https://hn.algolia.com/?q=hotd0g)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
