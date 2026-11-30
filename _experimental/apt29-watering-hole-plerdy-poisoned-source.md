---
title: "APT29 Watering Hole: 1 Analytics Script, 3 Exploit Chains"
short_title: "APT29 Watering Hole"
description: "The APT29 watering hole Sekoia calls Poisoned Source hijacked Plerdy's analytics script for a week and served 3 n-day exploit chains to iPhones and Android."
date: 2026-11-30
order: 152
image: /assets/images/experimental/apt29-watering-hole-plerdy-poisoned-source.png
image_alt: "APT29 watering hole chain from a hijacked analytics script to iOS and Android exploit chains"
tags: [APT29, watering hole attack, Plerdy, DarkSword, mobile exploits, supply chain attack, threat intelligence]
tldr:
  - "Sekoia published 'Poisoned Source' on 4 November 2026: a mobile watering hole campaign it attributes with moderate to high confidence to APT29 or one of its subgroups."
  - "Visitors were reached three ways: injected JavaScript on real websites, lookalike sites that proxied real ones, and Plerdy's analytics tracker, which was tampered with from 27 August to 3 September 2026."
  - "A phone that passed a simple screen and touch check received one of three exploit chains: two for iOS (one built from the DarkSword kit) and one for Android Chrome 139 to 145. All nine CVEs were already patched."
  - "Fully updated phones were safe. The payloads stole cookies, Wi-Fi passwords and, on iOS 18.5, nearly everything on the device, then left no persistence behind."
faq:
  - q: "What is the Poisoned Source campaign?"
    a: "Poisoned Source is the name Sekoia gave to a 2026 watering hole campaign that profiled visitors of compromised and cloned websites and served iOS and Android exploit chains to phones. Sekoia attributes it with moderate to high confidence to APT29 or one of its subgroups."
  - q: "What is a watering hole attack?"
    a: "A watering hole attack compromises websites that a target group already visits, so the victims come to the attacker instead of receiving a phishing message. In Poisoned Source, simply loading an affected page on an unpatched phone could start an exploit chain."
  - q: "Was Plerdy hacked?"
    a: "Sekoia says the Plerdy tracker file served from a.plerdy.com was modified between 27 August and 3 September 2026 so that it also loaded an attacker script. Sekoia does not say how the change was made, and its report does not describe a response from Plerdy."
  - q: "Which phones were vulnerable to Poisoned Source?"
    a: "Sekoia's exploit chains targeted iOS 16.7 (with code that works from 16.0 to 17.4), iOS 18.5, and Android devices running Chrome 139 to 145 except 143. Every CVE used was already patched, so fully updated devices were not affected."
  - q: "What did the Poisoned Source malware steal?"
    a: "On iOS 16.7 it took app cookies. On iOS 18.5 the DarkSword-based chain took messages, mail indexes, keychain items, Wi-Fi passwords, contacts, photos, health and location data. On Android, a payload Sekoia calls AndroSnitch took Chrome cookies, saved logins, history and Wi-Fi configuration files."
  - q: "Is APT29 really behind it?"
    a: "Sekoia says moderate to high confidence, based on infrastructure, tooling and victim overlaps with past APT29 activity, including a 2024 watering hole Google TAG linked to APT29 with moderate confidence. No government agency has publicly confirmed the attribution."
  - q: "How do I know if my website loaded the malicious Plerdy script?"
    a: "If your site embedded the Plerdy tracker during 27 August to 3 September 2026, visitors loaded the tampered file. Check Content Security Policy reports and proxy or CDN logs for the delivery domains Sekoia lists, and ask your national CERT for Sekoia's fuller indicator set."
  - q: "How do you protect phones against watering hole exploits like this?"
    a: "Keep iOS and Chrome on Android fully updated, enforce minimum OS versions through MDM, and turn on Lockdown Mode for high-risk staff. Google reported that Lockdown Mode users were not affected by the earlier APT29 iOS watering hole."
---

For one week this summer, a web analytics script used by Ukrainian army, special forces and drone-equipment websites quietly loaded a second script for an espionage crew. Any phone that loaded those pages could be profiled and, if it was out of date, handed an exploit chain built from commercial spyware.

In short: the APT29 watering hole that Sekoia calls Poisoned Source compromised websites, cloned others and hijacked the Plerdy analytics tracker to fingerprint mobile visitors, then served three patched (n-day) exploit chains that stole cookies, passwords and device data from iPhones and Android phones. Sekoia attributes it with moderate to high confidence to APT29 or one of its subgroups.

* TOC
{:toc}

## What is the Poisoned Source campaign?

Poisoned Source is a mobile espionage campaign documented by Sekoia's Threat Detection and Research (TDR) team on 4 November 2026. The authors, Amaury Garçon, Félix Aime and Robin Kwiatkowski, say they uncovered it in mid-October 2026 and thank CERT-UA and Google TAG for their help.

The investigation started small. Sekoia spotted a malicious JavaScript inclusion on the website of a Ukrainian gas production company, followed it to an exploit delivery server, and from there mapped a wider operation.

| Fact | Detail (per Sekoia) |
|---|---|
| Report published | 4 November 2026 |
| Campaign discovered | Mid-October 2026 |
| Attribution | APT29 or a subgroup, moderate to high confidence |
| Delivery routes | Hacked sites, lookalike proxy sites, Plerdy tracker |
| Plerdy tampering window | 27 August to 3 September 2026 |
| Exploit chains | 3 (two iOS, one Android) |
| CVEs used | 9 distinct, all already patched |
| Persistence | None observed |

The Hacker News covered the report the same day and reported the same delivery routes, exploit classes and exfiltration endpoint.

## What is a watering hole attack?

A watering hole attack compromises a website that a target group already trusts and visits, so the attacker waits for victims instead of sending them phishing messages. The name comes from predators waiting at a water source.

Poisoned Source used the mobile version of the idea. The victim did not click a link in an email or install an app. On an unpatched phone, opening an affected page in the browser was enough to start the chain.

## Who is APT29?

APT29, also tracked as Midnight Blizzard, Cozy Bear and The Dukes, is a Russia-nexus intrusion set that Sekoia notes is widely attributed to Russia's foreign intelligence service, the SVR. It is best known for espionage against governments, diplomats and political organisations.

Sekoia's attribution rests on overlaps in infrastructure (hosting providers matching past APT29 setups, including Cobalt Strike redirector tooling), operational patterns and victims. It also cites a separate lead: national CERTs told Sekoia that backend files on one compromised site held traces matching a private 2025 APT29 watering hole report. Sekoia offers two explanations, leftover artifacts or old components injected by mistake, and does not pick one.

## How did Poisoned Source reach its victims?

Sekoia describes three delivery routes that all fed the same fingerprinting script.

### Route 1: compromised legitimate websites

The attackers added a few lines of JavaScript to real sites. Once the page finished loading, the code created a new script element pointing to a file on static.flux-telemetry[.]com. On a Bulgarian military-related site, the code was appended to an existing JavaScript library instead of the page template, which makes it harder to spot in a quick review.

Sekoia names the types of victim sites: the Ukrainian gas production company, a major US trade association for the chemical industry, a far-right Czech political movement, the Bulgarian military-related site and an Australian medical clinic. Sekoia says the strategic value of some of these sites is unclear.

### Route 2: lookalike sites that proxied real ones

Sekoia found two domains that act as an adversary-in-the-middle (AiTM) proxy: they fetch the real website in the background, rewrite the HTML on the fly and add the malicious script at the bottom of every page. The visitor sees a page that looks and behaves like the original.

- america250[.]holiday proxied america250.org, the official site of the US 250th anniversary initiative. Sekoia suggests invitation-themed spear-phishing as the lure.
- theowo[.]club proxied the site of the Raffles London at The OWO hotel, near the UK Ministry of Defence and Downing Street. Sekoia suggests diplomatic delegations and hotel guests as the targets. The domain is now offline.

### Route 3: the hijacked Plerdy tracker

Plerdy is a Ukrainian SEO and web analytics service whose customers embed its tracking script on their pages. Between 27 August and 3 September 2026, Sekoia says, the file at a.plerdy[.]com/public/js/click/main.js carried extra code that loaded a second script from edge-ord.clouds-stacks[.]com. The real Plerdy code kept working, so site owners had no visible breakage.

That host was offline when Sekoia looked, so it could not retrieve the file. It assesses with moderate to high confidence that it was the same fingerprinting script, because the file name is identical. Sekoia says most sites using Plerdy are Ukrainian, including army, special forces and military equipment (ballistic and UAV) sites, and the defence and military recruitment sector.

Sekoia's report is inconsistent on scale: its introduction says hundreds of websites were exposed through Plerdy, while the body says thousands of websites use the tracker. It does not say how the file was modified, and it does not describe a response from Plerdy.

<figure>
  <img src="/assets/images/experimental/apt29-watering-hole-plerdy-poisoned-source-attack-chain.svg" alt="Five-stage APT29 watering hole chain from three entry routes to data theft on a phone." width="1200" height="675" loading="lazy">
  <figcaption>Three different entry routes all fed one fingerprinting script and one exploit server (data: Sekoia).</figcaption>
</figure>

## What does the fingerprinting script do?

The script, which Sekoia calls UltimateFingerprinter, collects an unusually rich profile of the browser and device and sends it home before anything else happens. It runs 61 collectors that fill 394 JSON fields, covering canvas, audio and WebGL rendering, fonts, screen, WebRTC, battery and sensors, network timing, Apple-specific features and newer browser APIs such as USB, NFC and Bluetooth.

The file is 2.3 MB, and about 98 percent of it is a minified AngularJS library that never runs. Sekoia suggests the padding is meant to make the file look legitimate or to overflow the context window of AI tools used to analyse it, a small sign that attackers now plan for machine-assisted review.

<figure>
  <img src="/assets/images/experimental/apt29-watering-hole-plerdy-poisoned-source-fingerprint.svg" alt="Four statistics describing the UltimateFingerprinter script: 61 collectors, 394 fields, 2.3MB, about 98 percent padding." width="1200" height="675" loading="lazy">
  <figcaption>Almost all of the 2.3 MB script is padding; the working part collects 394 data points per visitor (data: Sekoia).</figcaption>
</figure>

### The gate is surprisingly simple

Despite all that data, Sekoia found that only three values decide whether a visitor gets an exploit: screen width, screen height and the number of touch points the browser reports. A desktop-sized screen or no touch support gets an empty response. Sekoia saw no evidence that the rest of the profile was used later, which is one of the open questions below.

## Which exploits did APT29 use?

Phones that passed the gate received one of three exploit classes. Each chain links a browser bug for code execution with further bugs to escape the browser sandbox, which is the isolation layer that normally stops a web page from touching the rest of the phone. An n-day is a vulnerability that has already been disclosed and patched, as opposed to a zero-day.

| Class | Target | CVEs (per Sekoia) | What it stole |
|---|---|---|---|
| A | iOS 16.7 (code works on 16.0 to 17.4) | CVE-2025-43529, CVE-2024-27834 | App cookies |
| B | iOS 18.5 | CVE-2025-43529, CVE-2026-20700, CVE-2025-14174, CVE-2025-43510, CVE-2025-43520 | Nearly all device data |
| C | Android Chrome 139 to 145, not 143 | CVE-2026-3910, CVE-2025-27038 | Chrome data, Wi-Fi configs |

<figure>
  <img src="/assets/images/experimental/apt29-watering-hole-plerdy-poisoned-source-exploit-chains.svg" alt="Bar chart of patched CVEs per exploit chain: two for class A, five for class B, two for class C." width="1200" height="675" loading="lazy">
  <figcaption>The iOS 18.5 chain needed five bugs to reach the kernel; all nine were already patched (data: Sekoia).</figcaption>
</figure>

### Class A: cookie theft on older iPhones

This chain gains code execution in Safari's engine through CVE-2025-43529, which Sekoia says was reimplemented from the leaked DarkSword kit, then bypasses Apple's pointer authentication with CVE-2024-27834. It reads the cookie files of installed apps and posts them to the exfiltration server. A cookie set by the chain is meant to block repeat runs for a day, but Sekoia found a bug that makes it expire after about a minute.

### Class B: DarkSword on iOS 18.5

Sekoia identifies the second iOS chain as DarkSword, an iOS exploit kit it describes as suspected to come from a commercial surveillance vendor and uploaded to VirusTotal in September 2026. The chain runs in three stages: browser code execution, two sandbox escapes, then kernel read and write through CVE-2025-43520.

The collection list is close to total: SMS and iMessage, Mail indexes, voicemail, WhatsApp and Telegram databases, keychain passwords and tokens, Wi-Fi passwords, contacts, call history, calendar, notes, Safari history and cookies, location caches, Health data, photos and iCloud Drive files.

### Class C: AndroSnitch on Android

The Android chain uses CVE-2026-3910 in Chrome's V8 JavaScript engine for code execution and CVE-2025-27038 in the Qualcomm Adreno GPU driver to escape the sandbox. Google fixed CVE-2026-3910 in Chrome 146.0.7680.75 in March 2026, when it was already being exploited as a zero-day, according to The Hacker News; that matches the chain stopping at Chrome 145.

The final payload, which Sekoia names AndroSnitch, steals Chrome's cookies, saved logins and history plus Wi-Fi configuration files. The chain exits if it detects the Samsung Galaxy S25 Ultra model SM-S938B. Sekoia does not know why, nor why Chrome 143 is skipped.

All three classes send their loot to ad.starx-net[.]com on port 8881, and none of them installs persistence. A reboot ends the infection, but by then the data is gone.

## How does this compare with earlier APT29 watering holes?

Poisoned Source looks like a scaled-up sequel. In August 2024, Google TAG described watering holes on Mongolian government websites (cabinet.gov.mn and mfa.gov.mn) running from November 2023 to July 2024, which it linked to APT29 with moderate confidence. Those also used patched exploits and stole cookies.

| | Mongolia (Google TAG, 2024) | Poisoned Source (Sekoia, 2026) |
|---|---|---|
| Activity | Nov 2023 to Jul 2024 | Plerdy tampering Aug to Sep 2026; found Oct 2026 |
| Delivery | 2 government sites | Hacked sites, 2 lookalike proxies, Plerdy tracker |
| iOS exploit | CVE-2023-41993, iOS 16.6.1 and older | Two chains, iOS 16.x to 18.5 |
| Android exploit | Chrome 121 to 123 | Chrome 139 to 145 |
| Payload | Cookie stealer, Chrome data thief | Cookies, full iOS data, AndroSnitch |
| Exploit origin | Matched Intellexa and NSO exploits | DarkSword and other public n-days |
| Site filter | Hard-coded target list | None found |
| Attribution | APT29, moderate confidence | APT29 or subgroup, moderate to high |

Two links are worth noting. Sekoia named AndroSnitch after ANDROSNATCH, the Chrome data stealer from the 2024 campaign: both use libcurl, hardcoded tokens and the same compiler string, though AndroSnitch takes Wi-Fi configuration files where its predecessor took Trust Tokens. Sekoia says the sample is too small to prove a lineage.

The bigger pattern is exploit reuse. Google said in 2024 it did not know how APT29 obtained spyware-vendor exploits. Sekoia now sees the same actor using DarkSword, the same kit that a crypto-stealing ad operation was pushing at scale in [MoldyRoost](/experimental/moldyroost-iphone-malvertising-ios-exploits/) and that appeared in the [Optimizely supply chain attack](/experimental/optimjack-optimizely-supply-chain-attack/). Sekoia says packaged n-day chains lower the cost and skill needed for operations like this.

<figure>
  <img src="/assets/images/experimental/apt29-watering-hole-plerdy-poisoned-source-timeline.svg" alt="Timeline of APT29 watering holes from Mongolia in 2023 to the Poisoned Source report in November 2026." width="1200" height="675" loading="lazy">
  <figcaption>The Android chain only worked on Chrome builds older than the March 2026 fix, months before the Plerdy tampering (data: Google TAG, Sekoia, The Hacker News).</figcaption>
</figure>

## Who is affected and how do you check exposure?

Three groups should check, in this order.

- **People who browse from phones and are of interest to Russian intelligence**: Ukrainian military and defence staff, people connected to the named site types, diplomats, and visitors of the cloned sites. An iPhone on iOS 16.0 to 17.4 or iOS 18.5, or an Android phone running Chrome 139 to 145, was in range during August to October 2026.
- **Website owners who embed Plerdy**: if your pages loaded the tracker between 27 August and 3 September 2026, your visitors loaded the tampered file. You were the watering hole, not the target.
- **Any site owner relying on third-party JavaScript**: the same technique works with any analytics, chat or advertising tag.

To check, pull an OS and browser version report from your MDM for that window, and search DNS and proxy logs for the domains below.

## How do you detect the APT29 watering hole?

Sekoia publishes a small set of indicators in its report and keeps the rest (more delivery and exfiltration hosts, YARA rules and compromised site details) for its paid feed. National CERTs and law enforcement can request indicators and samples under TLP:AMBER.

Useful log sources and behaviours:

- **DNS and web proxy logs from mobile devices**: lookups of static.flux-telemetry[.]com, edge-ord.clouds-stacks[.]com, ad.starx-net[.]com, adsprism-stat[.]com, america250[.]holiday and theowo[.]club, and the load-balancer domains Sekoia lists (ads-it-assets[.]com, cdn.adv-static[.]com, wpvortex-mod[.]com, assets-int[.]com).
- **Unusual egress**: HTTPS traffic to port 8881, and POST requests to paths shaped like /api/random-value/v1 shortly after a page load.
- **Website integrity**: file integrity monitoring on templates and bundled JavaScript libraries, since one victim had the loader appended to a library file.
- **Content Security Policy reports**: a strict script-src policy with reporting would have flagged a new script host loaded by the Plerdy file.
- **Mobile forensics for high-risk users**: because there is no persistence, look for the data trail (proxy hits, account sessions from new locations) rather than a running implant.

Sekoia lists no MITRE ATT&CK mapping. Our own reading is that the activity fits Drive-by Compromise (T1189) for the website routes and Supply Chain Compromise (T1195) for the Plerdy route; treat that as an interpretation, not Sekoia's.

## How do you mitigate it?

In priority order:

1. **Patch phones now and enforce it.** Every chain used old bugs. Require current iOS and current Chrome on Android through MDM, and block or quarantine devices that cannot update.
2. **Turn on Lockdown Mode for high-risk staff.** Google reported that Lockdown Mode users were not affected by the 2024 APT29 iOS watering hole; it removes much of the browser attack surface these chains need.
3. **Treat exposed users as compromised accounts.** If a phone was in range and hit the domains, sign it out of everything, revoke sessions and tokens, reset passwords stored in the keychain or Chrome, and change Wi-Fi passwords, since both iOS and Android payloads took them.
4. **Control third-party scripts on your own sites.** Inventory every external tag, self-host or pin versions with Subresource Integrity where the vendor allows it, and use a strict Content Security Policy with reporting.
5. **Hunt historically.** Search DNS and proxy logs from August to October 2026 for the domains above.
6. **Get the full indicator set.** Ask your national CERT to request Sekoia's TLP:AMBER indicators, which include hosts not in the public report.

The same advice applies to other third-party vendor incidents covered here, from the [KARTE breach](/experimental/karte-breach-plaid-integration-keys-754-companies/) to other Russian espionage work such as [COLD RELIC](/experimental/cold-relic-russian-hackers-google-workspace/).

## What is still unknown?

- **How Plerdy was modified.** Sekoia does not say whether attackers held vendor credentials, compromised a server or abused the delivery network.
- **How many people were hit.** There is no victim count, only site counts, and those conflict (hundreds versus thousands).
- **Why the huge fingerprint.** 394 fields are collected, but only three seem to matter for delivery.
- **Odd exclusions.** Nobody has explained why Chrome 143 and the Galaxy S25 Ultra are skipped, or why the iOS 16.7 filter is narrower than the range where the exploit works.
- **Where the exploits came from.** Sekoia suspects third-party reuse; Google said in 2024 it did not know how APT29 got vendor exploits.
- **Attribution certainty.** Sekoia's confidence is moderate to high, and no government has publicly confirmed it.

## The bottom line

Poisoned Source shows a state espionage group getting spyware-grade results from exploits anyone can now buy or download, delivered through an analytics tag that site owners trusted. The fix on the phone side is simple: every chain failed against an up-to-date device. The harder fix is on the website side, where one tampered third-party script turned hundreds of websites, many of them defence-related, into traps.

## Sources

- Sekoia TDR, [Poisoned Source: APT29 watering holes target mobile devices with n-day exploits](https://www.sekoia.com/blog/poisoned-source-apt29-watering-holes-targets-mobile-devices-with-n-day-exploits), 4 November 2026
- The Hacker News, [APT29-Linked Hackers Hijack Web Analytics Script to Deliver iOS and Android Exploits](https://thehackernews.com/2026/11/apt29-linked-hackers-hijack-web.html), 4 November 2026
- Google Threat Analysis Group, [State-backed attackers and commercial surveillance vendors repeatedly use the same exploits](https://blog.google/threat-analysis-group/state-backed-attackers-and-commercial-surveillance-vendors-repeatedly-use-the-same-exploits/), 29 August 2024
- The Hacker News, [Google fixes two Chrome zero-days exploited in the wild](https://thehackernews.com/2026/03/google-fixes-two-chrome-zero-days.html), 13 March 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
