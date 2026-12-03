---
title: "Chrome 158 Security Update: 229 Flaws, 21 Critical"
short_title: "Chrome 158 Update"
description: "The Chrome 158 security update (158.0.8127.107) fixes 229 flaws, 21 Critical. AI researchers at Anthropic and OpenAI are credited with 68 of them."
date: 2026-12-03
order: 242
image: /assets/images/experimental/chrome-158-security-update-229-vulnerabilities.png
image_alt: "Chrome 158 security update 158.0.8127.107 fixing 229 vulnerabilities, 21 rated Critical"
tags: [Google Chrome, Chrome 158, browser security, patch management, V8, ANGLE, AI vulnerability research]
tldr:
  - "Google released Chrome 158.0.8127.107/.108 for Windows and Mac and 158.0.8127.107 for Linux on 1 December 2026. It fixes 229 security bugs: 21 Critical, 182 High, 21 Medium and 5 Low."
  - "Google says nothing about exploitation in the wild, and no source reports any. The bug details stay restricted until most users have updated."
  - "Anthropic researchers are named on 40 entries and OpenAI Codex Security on 28. One Anthropic researcher, Xinyang Ge, is named on 10 of the 21 Critical bugs."
  - "Two weeks earlier the first Chrome 158 release fixed 204 bugs, but only 6 were Critical. The second release has more than three times as many Critical fixes."
faq:
  - q: "What is the latest Chrome 158 security update?"
    a: "It is Chrome 158.0.8127.107/.108 for Windows and Mac and 158.0.8127.107 for Linux, released to the Stable channel on 1 December 2026. It fixes 229 security vulnerabilities, 21 of them rated Critical. Android received 158.0.8127.107 the same day with the same security fixes."
  - q: "Are any of the Chrome 158 vulnerabilities exploited in the wild?"
    a: "Google's release notes do not say that any of the 229 bugs is exploited, and SecurityWeek and Techzine both report that Google has not mentioned active exploitation. That can change, so watch the Chrome Releases blog and CISA's KEV catalog."
  - q: "How do I check if Chrome is updated to 158.0.8127.107?"
    a: "Open the Chrome menu, then Help, then About Google Chrome. The page shows the version and downloads any pending update. Restart the browser after the download, because the fix is not active until Chrome relaunches."
  - q: "How many Chrome 158 bugs did AI find?"
    a: "The release notes do not say which bugs were found by AI. They credit Anthropic researchers on 40 entries and OpenAI Codex Security on 28, and five Anthropic entries say the researcher was assisted by Claude. SecurityWeek rounds the AI-lab total to nearly 80, a figure that matches only if 10 entries crediting Xinyang Ge without an Anthropic tag are included."
  - q: "What is CVE-2026-141751?"
    a: "CVE-2026-141751 is a Critical use-after-free in Chrome's Writing Assistance feature, reported by Team Allied on 6 October 2026. It earned one of the three highest rewards in the release, 10,000 dollars, and is fixed in Chrome 158.0.8127.107."
  - q: "Which Chrome components had the most vulnerabilities in this update?"
    a: "The V8 JavaScript engine had 46 of the 229 fixes, the Skia graphics library 18 and the ANGLE graphics layer 13. ANGLE had the most Critical bugs, with 5 of the 21."
  - q: "Does the Chrome 158 update affect Microsoft Edge and other Chromium browsers?"
    a: "The fixes are in Chromium code that browsers such as Edge, Brave, Opera and Vivaldi also use, so those browsers need their own updates. Google's notes cover only Chrome, so check each vendor's release notes for the build that includes these fixes."
  - q: "Is Chrome 159 out yet?"
    a: "Only partly. On 2 December 2026 Google began an early Stable rollout of Chrome 159.0.8154.58/.59 for Windows and Mac to a small percentage of users. Most users are on Chrome 158, and 158.0.8127.107 is the build that carries the 229 fixes."
---

Twenty-one Critical bugs in one browser update is a lot. Google's first Chrome 158 release on 17 November fixed 6. The follow-up two weeks later fixed 21, and an Anthropic researcher is credited with 10 of them.

In short: the Chrome 158 security update is version 158.0.8127.107/.108 for Windows and Mac and 158.0.8127.107 for Linux, released by Google on 1 December 2026. It fixes 229 vulnerabilities: 21 Critical, 182 High, 21 Medium and 5 Low. Google has not said any of them is being exploited. Update and restart Chrome now.

Google published the fixes on its Chrome Releases blog on 1 December 2026, and SecurityWeek and Techzine covered them the next day. This article goes through the release line by line: what was fixed, who found it, how it compares with the first Chrome 158 release, and what to do if you manage browsers for other people.

* TOC
{:toc}

## What is the Chrome 158 security update?

The Chrome 158 security update is a Stable channel release that moves desktop Chrome to 158.0.8127.107/.108 on Windows and Mac and 158.0.8127.107 on Linux. Google says it will roll out over the coming days and weeks. The Stable channel is the version most people run, as opposed to the Beta, Dev and Canary test channels.

It is the second big security release for Chrome 158. Version 158 first reached Stable on 17 November 2026 as 158.0.8127.36/.37, with 204 security fixes. The 1 December build adds 229 more.

Android got Chrome 158.0.8127.107 the same day. Google says Android releases contain the same security fixes as the matching desktop release unless it says otherwise. ChromeOS followed on 2 December with browser version 158.0.8127.123.

<figure>
  <img src="/assets/images/experimental/chrome-158-security-update-229-vulnerabilities-key-numbers.svg" alt="Four headline figures: 229 security fixes, 21 Critical, 101 use-after-free bugs, none reported exploited" width="1200" height="675" loading="lazy">
  <figcaption>The release is large and severe, but no bug in it is reported as exploited so far. Data: Chrome Releases.</figcaption>
</figure>

## What does Chrome 158.0.8127.107 fix?

The release notes list 229 CVEs. The severity split, which SecurityWeek also reports, is 21 Critical, 182 High, 21 Medium and 5 Low.

Techzine describes a Critical Chrome bug as one that can lead to code running on the victim's system, sometimes from nothing more than a hacked website or a malicious ad. Chrome renders pages inside a sandbox, a restricted process meant to stop a single bug from reaching the rest of the computer, which is why serious attacks usually chain several bugs together.

### Bug types

A use-after-free is a bug where a program keeps using memory after releasing it. An attacker who controls what fills that memory can sometimes steer the program. It is the most common class in this release by far.

| Bug type | Count |
|---|---|
| Use after free | 101 |
| Type confusion | 20 |
| Out of bounds read | 17 |
| Buffer overflow | 15 |
| Uninitialized resource | 14 |
| Out of bounds write | 13 |
| Incorrect or missing authorization | 14 |
| Race condition | 7 |
| Integer overflow | 5 |

*Counts are from the author's tally of Google's release notes. SecurityWeek counts 30 out-of-bounds read and write bugs together, which matches the 17 plus 13 above.*

Type confusion means code treats a piece of data as the wrong kind of object. In a JavaScript engine that is a classic route to memory corruption.

### Components

The V8 JavaScript engine has the most fixes, 46 of 229. Skia, the 2D graphics library, has 18, and ANGLE, which translates WebGL calls to the system's graphics API, has 13. SecurityWeek names the same three as the most affected.

Critical bugs follow a different pattern. ANGLE has 5 of the 21, and none of the Critical bugs is in V8.

<figure>
  <img src="/assets/images/experimental/chrome-158-security-update-229-vulnerabilities-critical-by-component.svg" alt="Bar chart of the 21 Critical Chrome 158 bugs by component, led by five in ANGLE" width="1200" height="675" loading="lazy">
  <figcaption>The graphics layers, not the JavaScript engine, hold most of the Critical bugs in this release. Data: Chrome Releases, author count.</figcaption>
</figure>

### The rewarded bugs

Google paid 44,000 dollars across eight reports, as SecurityWeek also notes. Three Critical bugs got the top payout of 10,000 dollars each. The table lists six of the eight; the other two, in Network and FileSystem, earned 2,000 dollars each.

| CVE | Component | Type | Reward |
|---|---|---|---|
| CVE-2026-141751 | Writing Assistance | Use after free | $10,000 |
| CVE-2026-141729 | ANGLE | Buffer overflow | $10,000 |
| CVE-2026-141885 | ANGLE | Buffer overflow | $10,000 |
| CVE-2026-141848 | WebXR | Use after free | $4,000 |
| CVE-2026-141872 | V8 | Buffer overflow | $4,000 |
| CVE-2026-141809 | GPU | Improper input validation | $2,000 |

Other Critical fixes include CVE-2026-141857, a use-after-free in Web Authentication, the code behind passkeys and security keys, reported by James Burton. Its reward is still listed as TBD.

## Who found the Chrome 158 vulnerabilities?

Google's own teams are credited with 107 of the 229 bugs, matching SecurityWeek's figure. The next-largest group is AI-lab researchers.

| Credit in the release notes | Entries | Critical |
|---|---|---|
| Google | 107 | 4 |
| Anthropic researchers (tagged) | 40 | 10 |
| OpenAI Codex Security | 28 | 1 |
| Xinyang Ge, no affiliation tag | 10 | 1 |
| Other outside researchers | 44 | 5 |

*Author's count of the credit lines. SecurityWeek counts 42 outside researchers and says nearly 80 bugs came from Anthropic and OpenAI researchers.*

<figure>
  <img src="/assets/images/experimental/chrome-158-security-update-229-vulnerabilities-who-found-bugs.svg" alt="Bar chart of who reported the 229 Chrome 158 bugs: Google 107, outside researchers 44, Anthropic 40, OpenAI 28" width="1200" height="675" loading="lazy">
  <figcaption>AI-lab researchers are credited with more of this release than all other outside researchers combined. Data: Chrome Releases credits.</figcaption>
</figure>

### The Anthropic credits

Most Anthropic entries name Xinyang Ge. Nine of the Critical bugs carry the credit "Xinyang Ge (Anthropic)" and one more names Xinyang Ge without the tag, which is how Techzine arrives at 10 Critical bugs. Techzine assumes a Claude model helped and says so. The notes do not confirm that for those entries.

Five entries do say it directly. Three are credited to Vlad Stolyarov (Anthropic), "assisted by Claude", including the Critical CVE-2026-141687, a use-after-free in SVG. The other two are High-rated bugs in Layout (CVE-2026-141875) and WebGPU (CVE-2026-141743), credited to Xinyang Ge (Anthropic), assisted by Claude.

### The OpenAI credits

OpenAI Codex Security appears on 28 entries under two handles, kylebot and amyb. Twenty-five of them are in V8. The one Critical is CVE-2026-141764, an out-of-bounds read in Blink reported on 24 November.

The site has covered OpenAI's security work before, in [how Vidoc researchers used OpenAI Codex to find bugs](/experimental/vidoc-openai-codex-ai-security-model/).

### What the credits do not tell you

A credit names who reported a bug, not how it was found. "OpenAI Codex Security" reads like a tool, but the notes give no detail about how it was used. The only explicit AI-assistance statements are the five "assisted by Claude" lines. Any figure for "bugs found by AI" goes beyond what Google published.

## How does this compare with the first Chrome 158 release?

The two releases are close in size. They are not close in severity.

| | 17 Nov (158.0.8127.36) | 1 Dec (158.0.8127.107) |
|---|---|---|
| Security fixes | 204 | 229 |
| Critical | 6 | 21 |
| High | 62 | 182 |
| Medium | 82 | 21 |
| Low | 54 | 5 |
| Use after free | 51 | 101 |
| Credited to Google | 145 | 107 |
| Anthropic-tagged credits | 12 | 40 |
| OpenAI credits | 0 | 28 |

*Author's count from both sets of release notes.*

The November release was mostly Medium and Low bugs found inside Google. The December release is mostly High and Critical, with a much larger share from outside. Techzine says only one release this year, in June, patched more Critical bugs at once. This article has not checked that against the June notes.

<figure>
  <img src="/assets/images/experimental/chrome-158-security-update-229-vulnerabilities-timeline.svg" alt="Timeline of Chrome 158 from beta on 28 October to the 229-fix update on 1 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The last bugs in the December batch were reported only six days before the fix shipped. Data: Chrome Releases blog.</figcaption>
</figure>

### How fast were the bugs fixed?

The reported dates in the notes run from 21 May 2026 to 25 November 2026. The oldest is CVE-2026-141762, an authorization bug in Input. Several Anthropic and OpenAI reports came in between 22 and 25 November and were fixed by 1 December.

Short gaps like that leave little time for anyone to find the same bug before the fix ships. They also mean fixes that reach the public source tree before most users have updated. The site's article on [exploit_agent and AI that turns patches into exploits](/experimental/exploit-agent-ai-turns-patches-into-exploits/) explains why that window matters.

### Compared with a real Chrome zero-day

Last month this site covered [CVE-2026-125350, a Chrome XSLT zero-day](/experimental/chrome-cve-2026-125350-libxslt-xslt-zero-day/), which attackers had already used. The 1 December update is different. It is a large batch of bugs found by defenders and researchers, with no known attack. Treat it as urgent, but not as an emergency response.

## Who is affected and how do you check?

Anyone running desktop Chrome below 158.0.8127.107 on Windows, Mac or Linux, or Chrome for Android below 158.0.8127.107, is missing these fixes.

To check one machine, open the Chrome menu, then Help, then About Google Chrome. The page shows the version and downloads the update. Chrome has to restart before the fix takes effect, and Techzine notes that automatic rollout can take a few days.

For a fleet, the version string is the indicator. Pull browser versions from your endpoint management, software inventory or EDR. Flag anything on the 158 branch below .107, and anything older than 158.

### Other Chromium browsers

Edge, Brave, Opera, Vivaldi and other Chromium-based browsers share much of the code that was fixed. Google's notes cover only Chrome. Check each vendor's release notes for the build that includes the Chromium 158.0.8127.107 fixes, and treat those browsers as exposed until they ship it.

Electron desktop apps also embed Chromium, but each app updates on its own schedule. The release notes do not say which fixed components are reachable in a given app, so check your vendors.

## How to detect exploitation attempts

No indicators of compromise are published, because no exploitation is reported. Detection here means watching for the patterns that browser exploits leave, while the patch rolls out.

Useful signals, by log source:

- **Software inventory:** Chrome versions below 158.0.8127.107 that stay that way after a few days, often because the browser is never restarted.
- **EDR process telemetry:** Chrome processes starting shells, script hosts or unexpected binaries. A browser rarely needs to start cmd.exe, powershell.exe, bash or osascript.
- **EDR file telemetry:** new executables or scripts written to user-writable folders right after a browsing session.
- **Crash reporting:** repeated renderer or GPU process crashes on one site. With ANGLE bugs, a GPU process crash is the place to look.
- **Web proxy and DNS logs:** visits to newly registered domains or ad redirect chains just before any of the above.

In MITRE ATT&CK terms, the risk is Drive-by Compromise (T1189), followed by Exploitation for Client Execution (T1203). That mapping is this article's, not Google's.

## What should defenders do?

1. **Update and restart now.** Get every managed Chrome to 158.0.8127.107 or later, and force a relaunch after a short grace period. An update that is downloaded but not applied does not protect anyone.
2. **Measure, do not assume.** Report the share of endpoints on the fixed build each day until it reaches your target. Chase the long tail by name.
3. **Cover other Chromium browsers.** Track Edge, Brave, Opera and Vivaldi for their matching releases, and apply them on the same schedule.
4. **Update Android devices.** Push Chrome 158.0.8127.107 through your mobile management, since Google says Android shares the desktop fixes.
5. **Reduce what an exploit can do.** Keep users off local admin rights and keep attack surface reduction or application control rules on. This limits what a browser exploit can do even if it escapes the sandbox.
6. **Watch for Chrome 159.** The early Stable rollout of 159 began on 2 December. Expect another security release soon, and plan for the next restart.

## Open questions

- **Exploitation status.** No source reports exploitation, and the notes restrict bug details until most users have updated. If that changes, the fix will move into CISA's KEV catalog and the advice above becomes an emergency.
- **How many were found by AI.** The notes name AI assistance on only five entries. SecurityWeek's nearly 80 and Techzine's assumptions about Claude go further than the credits do.
- **Exploitability.** A Critical rating is Google's view of the worst case. Without details, nobody outside Google can say which bugs are practical to exploit.
- **Other browsers.** None of the sources used here says when Edge or other Chromium browsers shipped these fixes.
- **Why the jump.** Techzine links the 21 Critical bugs to AI-driven bug finding. That is a plausible reading of the credits, but neither Google nor the AI labs has explained the numbers.

## The bottom line

Chrome 158.0.8127.107 fixes 229 bugs, 21 of them Critical, and none is known to be exploited yet. AI-lab researchers are credited with 68 of the bugs and 11 of the Critical ones. More bugs are being found, and fixes are shipping within days of the reports. The job for defenders is the same as always: make sure the update is installed and Chrome has restarted, then confirm it on every endpoint.

## Sources

- [Google Chrome Releases: Stable Channel Update for Desktop, 1 December 2026](https://chromereleases.googleblog.com/search?q=158.0.8127.107)
- [Google Chrome Releases: Chrome 158 promoted to Stable, 17 November 2026](https://chromereleases.googleblog.com/search?q=promotion+of+Chrome+158)
- [Google Chrome Releases: blog home, ChromeOS and Chrome 159 early Stable updates, 2 December 2026](https://chromereleases.googleblog.com/)
- [SecurityWeek: Chrome 158 Update Patches 229 Vulnerabilities](https://www.securityweek.com/chrome-158-update-patches-229-vulnerabilities/)
- [Techzine: Chrome patches 21 critical vulnerabilities, Claude found 10](https://www.techzine.eu/news/security/146229/chrome-patches-21-critical-vulnerabilities-claude-found-10/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
