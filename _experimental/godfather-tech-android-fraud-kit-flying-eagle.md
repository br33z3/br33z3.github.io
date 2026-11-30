---
title: "Godfather Tech: One Android Kit, Fake Screens for 182 Banks"
short_title: "Godfather Tech Kit"
description: "Godfather Tech is an Android fraud kit sold on Telegram with fake login screens for 182 banks in 56 countries. How it works and how to detect it."
date: 2026-11-30
order: 118
image: /assets/images/experimental/godfather-tech-android-fraud-kit-flying-eagle.png
image_alt: "Godfather Tech Android fraud kit with fake screens for 182 banks and 38 crypto apps"
tags: [Godfather Tech, Android malware, banking trojan, Flying Eagle RAT, mobile fraud, threat intelligence, CloudSEK]
tldr:
  - "Godfather Tech is a Chinese-speaking Telegram seller of an Android fraud kit whose catalogues hold fake screens for 182 banks in 56 countries and territories and 38 crypto, wallet and payment apps, according to CloudSEK research published on 26 November 2026."
  - "CloudSEK found the kit in an exposed development workspace of more than 149,000 files. Much of it is built on Flying Eagle, an Android RAT codebase whose source leaked on Telegram earlier in 2026 and is resold under several brand names."
  - "The kit does not hack banks. It tricks a phone owner into installing an app, grabs Accessibility, SMS and device admin rights, draws fake login and PIN screens over real apps, then lets an operator move money remotely behind a black screen."
  - "CloudSEK says Godfather Tech is not the Godfather banking trojan Group-IB documented in 2022, and that a bank appearing in the catalogue means intended impersonation, not a confirmed breach."
faq:
  - q: "What is Godfather Tech?"
    a: "Godfather Tech is the name of a Chinese-speaking seller on Telegram who offers a customisable Android fraud toolkit, source code, installation and after-sales support. CloudSEK exposed the operation in research published on 26 November 2026."
  - q: "Is Godfather Tech the same as the Godfather banking trojan?"
    a: "No. CloudSEK says the Godfather Tech seller is separate from the Godfather Android banking trojan that Group-IB documented in December 2022, which was built on leaked Anubis source code. The kits share a name, not a codebase."
  - q: "Which banks does Godfather Tech target?"
    a: "As reported from CloudSEK's findings, the catalogues include fake screens for 182 banks in 56 countries and territories, including JPMorgan Chase, Bank of America, Wells Fargo, HSBC, Barclays and Deutsche Bank, plus crypto platforms such as Binance, Coinbase, MetaMask and Trust Wallet. CloudSEK says inclusion shows intended impersonation, not successful attacks."
  - q: "What is the Flying Eagle RAT?"
    a: "Flying Eagle is an Android app builder and remote control framework whose source code circulated in criminal Telegram channels in 2026. Hunt.io traced about 170 servers running its control panel, and CloudSEK says much of the Godfather Tech kit is built on it."
  - q: "How does Godfather Tech steal money?"
    a: "The victim installs a fake app from a lure page and grants it Accessibility, SMS, notification and device admin rights. The malware overlays fake login or PIN screens on real banking apps, reads one-time codes, captures the lock screen PIN, and lets the operator control the phone remotely to make transfers."
  - q: "How do I know if my Android phone is infected?"
    a: "Warning signs include an app you installed from a website rather than Google Play that holds Accessibility or device admin rights, an app you cannot uninstall, an unexpected black screen or 'system update' while the phone seems busy, and bank or wallet login prompts that appear at odd moments."
  - q: "Does Google Play Protect stop Godfather Tech?"
    a: "The sources do not report detection rates. The kit spreads through sideloaded APKs from lure pages, some of which tell users to ignore security warnings or install in airplane mode, which suggests the operators expect warnings and try to talk victims past them."
  - q: "Did Godfather Tech use AI?"
    a: "According to reports on CloudSEK's research, a related control panel includes an AI-based feature that analyses stolen SMS to estimate a victim's finances, and development records show AI coding assistants were used to maintain the malware. CloudSEK treats other AI claims made by the seller as unverified."
---

One Telegram seller's catalogue holds fake login screens for 182 banks in 56 countries, from JPMorgan Chase to HSBC, plus 38 crypto and payment apps. Nobody had to breach a single bank to build it.

Godfather Tech is an Android fraud toolkit sold by a Chinese-speaking seller on Telegram, exposed by CloudSEK on 26 November 2026, that steals banking logins and one-time codes by drawing fake screens over real apps and then lets an operator take over the phone. Much of it is built on Flying Eagle, an Android remote access trojan (RAT) whose source code leaked earlier in 2026.

CloudSEK's original report could not be retrieved for this article, so the CloudSEK figures below are as reported by AndroidPure, Pokde and the Threadlinqs threat feed, which agree on the headline numbers. The Flying Eagle background comes from Hunt.io's own research and The Hacker News.

* TOC
{:toc}

## What is Godfather Tech?

Godfather Tech (教父科技) is the brand of a Telegram seller offering customised Android malware, source code, installation services and after-sales support, according to Pokde's summary of CloudSEK's findings. It is not a single malware family. It is a commercial kit plus a reseller business.

CloudSEK found it through an exposed development folder. Threadlinqs reports the folder was mirrored across two IP addresses and held more than 149,000 files, of which 11,856 related to the Android RAT.

### Why the name is confusing

CloudSEK says Godfather Tech is separate from the Android banking malware commonly called Godfather, as AndroidPure reports. That older Godfather was documented by Group-IB in December 2022 as a fork of the leaked Anubis trojan. The two share a name and a business model, not a codebase. Keep them apart in your threat intel and detection notes.

### Who runs it?

The sources describe a Chinese-speaking seller and do not attribute the kit to a named threat group. Threadlinqs reports the seller's Telegram export covered 1,443 messages between 3 September 2025 and 9 November 2026, and that subscribers grew from 998 to 1,037 between late October and November 2026. That is a small but active customer base, and each customer can run their own campaigns.

<figure>
  <img src="/assets/images/experimental/godfather-tech-android-fraud-kit-flying-eagle-key-numbers.svg" alt="Godfather Tech key figures: 182 banks, 56 countries, 38 crypto apps and 149,000 files" width="1200" height="675" loading="lazy">
  <figcaption>The scale is in the catalogue, not in confirmed victims: CloudSEK gives no victim count. Data: CloudSEK, as reported by Pokde, AndroidPure and Threadlinqs.</figcaption>
</figure>

## Where does Flying Eagle come from?

Flying Eagle (飞鹰) is an Android app builder and device control framework. Hunt.io, working with independent researcher NetAskari, published research on it in July 2026 after NetAskari found a malicious APK posing as a Chinese Provincial Public Security Bureau service app.

According to Hunt.io, the Telegram channel Yx Technology (Yx科技) distributed Flying Eagle's leaked source as a 388 MB archive named 中国龙.zip ("Chinese Dragon"). It was a complete Docker deployment: nginx, PHP, MySQL, a Node.js WebSocket server, APK build tools, phishing templates and a default TLS certificate.

### A leak that keeps being resold

Hunt.io's timeline shows the leak was monetised quickly. The SQLRCE0 channel was created on 4 February 2026 and, a day later, offered a "fixed" version of the leaked Flying Eagle source for 2,000 USDT. Yx Technology was created in April and distributed the Docker build on 26 April.

CloudSEK's work adds the next chapter. Threadlinqs reports CloudSEK found the Flying Eagle codebase resold under brand names including Octopus Goes Overseas, Galaxy V6 (in seven language builds), Fisher (a Node.js variant), PandaV7, Mighty Eagle 2.0 and Ink Shadow v2. Pokde's list of the related brands differs slightly and is introduced with "including", so treat the exact list as incomplete.

### What a builder does

A builder is a tool that turns a framework into a ready-to-install app for each customer. Hunt.io describes Flying Eagle's builder letting an operator choose the app name, icon, lure text and C2 address, then output a signed APK. It randomises package and class names, encrypts embedded C2 URLs with AES-128-CBC, and pads each APK with 2.8 to 3.5 MB of low-entropy JSON so it looks like a normal app with SDK caches.

The result for defenders: every customer's build looks different on the surface, so a single hash or package name blocklist will not hold.

<figure>
  <img src="/assets/images/experimental/godfather-tech-android-fraud-kit-flying-eagle-timeline.svg" alt="Timeline from the 2022 Godfather trojan to the Flying Eagle leak and CloudSEK's Godfather Tech report" width="1200" height="675" loading="lazy">
  <figcaption>A leaked codebase turned into a resale market within months. Data: Group-IB, Hunt.io, The Hacker News, CloudSEK via AndroidPure.</figcaption>
</figure>

## How does the Godfather Tech kit work?

The kit is an overlay and remote control tool. An overlay attack means the malware draws its own fake window on top of a genuine app, so the victim types their password into the attacker's screen while believing they are in their bank's app. AndroidPure stresses the bank app itself is not modified.

### Step by step, at a conceptual level

AndroidPure summarises CloudSEK's reconstruction of the attack chain:

1. The victim installs an app from a lure download page.
2. The app asks for Accessibility, SMS, notification and device admin access.
3. The list of installed apps goes to the operator.
4. A fake page matching the victim's bank or wallet app is overlaid on the real one.
5. What the victim types goes to the operator.
6. The operator reads SMS codes, unlocks the phone with the captured PIN and moves money remotely, often behind a black screen.

<figure>
  <img src="/assets/images/experimental/godfather-tech-android-fraud-kit-flying-eagle-attack-chain.svg" alt="Seven-stage Godfather Tech attack chain from lure page to remote account takeover on Android" width="1200" height="675" loading="lazy">
  <figcaption>Every stage depends on the victim installing a sideloaded app and granting powerful permissions. Data: CloudSEK, as reported by AndroidPure and Threadlinqs.</figcaption>
</figure>

### The permissions it abuses

Android Accessibility Services exist to help people with disabilities use their phones; malware abuses them to read the screen and tap buttons on the user's behalf. AndroidPure's summary of CloudSEK's permission table:

| Permission | What the kit uses it for |
|---|---|
| Accessibility | Screen reading, remote input, keylogging |
| Overlay (draw over other apps) | Fake pages capturing logins, card numbers, PINs and wallet recovery words |
| SMS and notification access | One-time passwords and payment alerts |
| Device admin | Blocking uninstallation |
| Battery and auto-start exemptions | Staying alive in the background |

### Capabilities beyond overlays

Threadlinqs lists live screen streaming and input injection over FRP reverse tunnels, lock screen PIN and pattern capture, fake PIN pads for 14 payment providers, scanning the photo gallery for bank cards and ID documents, capturing face-liveness video, and camera, microphone and file access. That last group matters: banks that rely on selfie or video checks for high-risk actions are a stated target.

Persistence, per Threadlinqs, includes a boot receiver, foreground services, a native keep-alive library, Device Admin binding with anti-uninstall, icon hiding and a self-destruct command. Auto-start guidance is tailored to Xiaomi, Huawei, Honor, OPPO, vivo, Samsung and Transsion phones.

### The AI angle, kept in proportion

Pokde reports that a related control panel has an AI feature that reads stolen SMS to estimate a victim's finances, so operators can prioritise wealthier targets, and that development records show AI coding assistants were used to maintain the code. Threadlinqs notes the seller also advertises AI-generated fake pages and screen-reading automation, which CloudSEK did not verify. The AI is a helper for triage, not the attack itself. For a similar pattern in phishing, see our analysis of the [TheMailer AI phishing kit](/experimental/themailer-ai-phishing-kit-inbox-loop/).

## Who is targeted?

The catalogue covers 182 banks in 56 countries and territories and 38 crypto, wallet and payment apps. AndroidPure reports the crypto and payment split as 19 exchanges, 17 hot wallets and 2 payment apps (Cash App and Strike), and per-country bank counts from CloudSEK's chart.

<figure>
  <img src="/assets/images/experimental/godfather-tech-android-fraud-kit-flying-eagle-banks-by-country.svg" alt="Bar chart of impersonated banks: China 13, United States 10, United Kingdom 8, India 4" width="1200" height="675" loading="lazy">
  <figcaption>China and the US lead the catalogue, but the kit reaches 56 countries and territories. Data: CloudSEK chart, as reported by AndroidPure.</figcaption>
</figure>

Named brands in the reporting include JPMorgan Chase, Bank of America, Wells Fargo, Citi, Capital One, HSBC, Barclays and Deutsche Bank, plus Binance, Coinbase, MetaMask and Trust Wallet. Pokde also mentions fake payment PIN screens branded PhonePe and Google Pay.

CloudSEK's caveat is important: a bank in the catalogue means someone built a fake screen for it, not that its customers were defrauded or its systems breached.

### How victims are lured

There are 102 lure page templates, copied from other sites, with adult, dating, streaming and gambling themes, according to AndroidPure. Some borrow Chrome, Google Play, UnionPay and TradingView branding. Some told visitors to ignore security warnings and install with the phone in airplane mode, a trick to dodge online checks during install.

## How does it compare with other Android banking malware?

Godfather Tech fits a pattern: leaked source becomes a commercial kit. The table compares it with the 2022 Godfather trojan and the Flying Eagle kit Hunt.io studied.

| | Godfather (2022) | Flying Eagle (mid 2026) | Godfather Tech (Nov 2026) |
|---|---|---|---|
| Documented by | Group-IB | Hunt.io and NetAskari | CloudSEK |
| Code base | Leaked Anubis source | Leaked builder, Docker panel | Largely Flying Eagle |
| Targets | 400+ financial apps, 16 countries | Users in China, per Hunt.io | 182 banks, 38 crypto apps, 56 countries |
| Sold via | Telegram, malware as a service | Telegram channels | Telegram seller with support |
| Lure | Decoy apps, fake Google Protect | Fake public security app | 102 adult, dating, gambling pages |
| C2 trick | C2 address in Telegram channel text | Encrypted C2 URLs in APK | WebSocket, MQTT, FRP tunnels |

Group-IB found the 2022 Godfather shut down on devices set to several post-Soviet languages. None of the 2026 sources describe a similar exclusion for Godfather Tech.

Leaked crimeware and leaked red team tools follow the same economics. We saw the same reuse with [AdaptixC2 moving from red teams into real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/), and with [Overlord RAT](/experimental/overlord-rat-solana-blockchain-c2-uat-12643/) on Windows.

## How do you detect Godfather Tech?

Detection splits into three places: the phone, the network and the bank's fraud systems.

### On managed Android devices

- Flag any sideloaded app holding Accessibility, device admin, notification listener and SMS permissions at the same time. Threadlinqs lists exactly this combination as a detection rule theme.
- Alert on apps that hide their launcher icon or block uninstall.
- Watch for apps requesting auto-start or battery exemptions shortly after install.

### On the network

- Hunt.io's Flying Eagle panel fingerprints are a starting point for threat intel teams: an "AdminPro" HTML title that appears briefly before operator branding loads, a 302 redirect to HTTPS with HSTS and Location headers, and a default packaged Let's Encrypt certificate. The exact certificate values are in Hunt.io's report.
- Hunt.io counted 158 servers by panel fingerprint and 12 more by default certificate, about 170 in total over 30 days, mostly hosted in Hong Kong. It says that count does not equal victims or operators.
- Threadlinqs publishes a DNS and web proxy rule for the kit's C2 and panel domains, mapped to T1437.001 and T1663. Its full indicator list of 29 IOCs is partly behind a paid account, so use the vendor sources for IOCs.

### In bank fraud monitoring

- Sessions where the device shows remote control signals, such as input injection or screen streaming, during a transfer.
- A new payee and a large transfer immediately after an OTP is sent, from a device whose screen interaction looks automated.
- Liveness checks that pass on a device with a recently granted Accessibility service.

### MITRE ATT&CK techniques

Threadlinqs maps the kit to these ATT&CK for Mobile techniques, among others:

| ID | Technique |
|---|---|
| T1660 | Phishing |
| T1417.001 / T1417.002 | Input capture: keylogging and GUI input capture |
| T1516 | Input injection |
| T1517 | Access notifications |
| T1636.004 | Protected user data: SMS messages |
| T1626.001 | Abuse elevation control: device administrator permissions |
| T1629.001 | Impair defenses: prevent application removal |
| T1628.001 | Hide artifacts: suppress application icon |
| T1663 | Remote access software |

## How do you protect users and organisations?

1. Block sideloading on corporate and BYOD Android devices through your mobile device management policy. This removes the entry point for the whole chain.
2. Restrict which apps can hold Accessibility and device admin rights on managed devices, and review any that do.
3. Move high-value approvals away from SMS one-time codes toward app-bound or hardware-backed authentication, since the kit reads SMS and notifications.
4. For banks and wallets: detect overlays and active Accessibility services from inside your app, and step up checks or block transfers when they are present.
5. Add remote control and black-screen signals to fraud scoring, and delay first-time payee transfers.
6. Tell customers plainly: no bank asks you to install an app from a dating, streaming or gambling site, and no legitimate install asks you to turn on airplane mode or ignore warnings.
7. Hunt for the Flying Eagle panel fingerprints in your threat intel platform and block confirmed infrastructure at DNS.

## What is still unknown?

- **Victims.** CloudSEK gives no victim count, as AndroidPure notes. The catalogue shows intent, not success.
- **The developer.** Hunt.io says neither Telegram channel it tracked appears to be Flying Eagle's original developer.
- **The full brand list.** Pokde and Threadlinqs list the related brands differently.
- **A backdoor in the kit.** Pokde reports CloudSEK found signs of a suspected backdoor that could give the seller access to customers' systems. How it works was not described in the coverage we read.
- **Reach outside China.** Hunt.io's Flying Eagle work centred on Chinese users and said wider targeting was possible. CloudSEK's catalogue suggests that has happened, but the sources do not link specific Hunt.io servers to Godfather Tech campaigns.

## The bottom line

Godfather Tech shows how a leaked Android RAT becomes a product: a builder, a panel, 102 lure pages and fake screens for 182 banks, sold with support on Telegram. It defeats people, not banks, by getting a sideloaded app the right permissions. Block sideloading, stop trusting SMS codes for high-value actions, and treat Accessibility abuse as the signal that matters.

## Sources

- [AndroidPure: Android Fraud Kit Lists Fake Screens for 182 Banks (27 November 2026)](https://www.androidpure.com/godfather-tech-android-fraud-kit/)
- [Pokde: Android Fraud Toolkit Found Impersonating 182 Banks Across 56 Countries](https://pokde.net/system/security/android-fraud-toolkit-cloudsek)
- [Threadlinqs: Godfather Tech Android Fraud Toolkit, TL-2026-6937 (26 November 2026)](https://intel.threadlinqs.com/threat/TL-2026-6937)
- [CloudSEK: 182 Banks, 38 Crypto Platforms, One Toolkit (original report, not retrieved for this article)](https://www.cloudsek.com/blog/182-banks-38-crypto-platforms-one-toolkit-the-godfather-tech-android-fraud-arsenal)
- [Hunt.io: Flying Eagle Android RAT, 170 servers and Night Dragon](https://hunt.io/blog/flying-eagle-android-rat-170-servers-night-dragon)
- [The Hacker News: Flying Eagle Android RAT Traces Found on 170 Servers (29 July 2026)](https://thehackernews.com/2026/07/flying-eagle-android-rat-traces-found.html)
- [Group-IB: Godfather banking trojan (21 December 2022)](https://www.group-ib.com/blog/godfather-trojan/)
- [Cyware Weekly Threat Intelligence, 21 to 27 November 2026](https://www.cyware.com/resources/threat-briefings/weekly-threat-briefing/cyware-weekly-threat-intelligence-november-27-2026)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
