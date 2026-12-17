---
title: "Keenadu BSI Warning: Germany Uses the Backdoor to Warn You"
short_title: "Keenadu BSI Warning"
description: "Since 16 December 2026 the Keenadu BSI warning pops up on infected Android tablets in Germany, sent through the malware itself. How it works and what to do."
date: 2026-12-17
order: 454
image: /assets/images/experimental/keenadu-bsi-warning-germany-android-tablets.png
image_alt: "Keenadu BSI warning banner delivered through the backdoor on infected Android tablets in Germany"
tags: [Keenadu, BSI, sinkholing, Android malware, preinstalled malware, threat intelligence]
tldr:
  - "From 16 December 2026, Germany's federal cyber agency BSI shows a red warning banner on Android tablets infected with the Keenadu backdoor, delivered through the malware's own plugin system."
  - "Since May 2026, German internet providers have redirected Keenadu's command traffic to BSI servers on the agency's order under Section 16 of the BSI Act, so the BSI now answers the bots instead of the attackers."
  - "The banner does not clean anything. Keenadu sits in firmware, so a factory reset or antivirus scan cannot remove it; owners need clean firmware from the manufacturer or a new device."
  - "The BSI has published the warning plugin's source code on GitHub as BSI-Bund/keenadu-notification, but has not said how many devices have received the warning."
faq:
  - q: "What is the BSI Keenadu warning?"
    a: "It is a red pop-up banner that Germany's Federal Office for Information Security (BSI) has shown on Keenadu-infected Android devices since 16 December 2026. It tells the owner the device is infected and points to the BSI page bsi.bund.de/dok/keenadu for next steps."
  - q: "Is the BSI Keenadu pop-up real or a scam?"
    a: "The real banner asks for nothing: no link, no password, no bank details, and it cannot be interacted with beyond closing it after 15 seconds. Any pop-up that asks for data or wants you to install something is not from the BSI, and you can check the official advice at bsi.bund.de/dok/keenadu."
  - q: "How does the BSI get the warning onto infected tablets?"
    a: "German internet providers redirect traffic from infected devices to BSI servers instead of the attackers' command servers. The BSI then offers the malware a warning plugin through Keenadu's own plugin mechanism, and the malware loads it and draws the banner."
  - q: "Does the BSI warning remove Keenadu?"
    a: "No. The BSI's own code documentation says the plugin does not remove the malware, scan the device or read data from it. Removal needs a clean firmware update from the manufacturer or a replacement device."
  - q: "What should I do if my tablet shows the Keenadu warning?"
    a: "Turn off Wi-Fi and mobile data, stop entering passwords or bank details on the device, ask the manufacturer for a clean firmware update for your exact model, and change important passwords from a different, trusted device. If no clean firmware exists, the BSI advises replacing the tablet."
  - q: "Which tablets have Keenadu?"
    a: "The BSI says mainly cheap Android tablets from lesser-known manufacturers, infected before sale. Kaspersky publicly named Alldocube iPlay 50 mini Pro firmware, and Sophos, as reported by The Hacker News, found the backdoor in launcher apps on models from brands such as BLU and Ulefone."
  - q: "If my tablet shows no warning, is it clean?"
    a: "Not necessarily. The banner only reaches devices whose malware contacts one of the redirected command servers through a German provider, so a device outside Germany, offline, or talking to other servers will not see it."
  - q: "Is it legal for the BSI to send code to infected devices?"
    a: "The BSI cites Section 16 of the BSI Act, which lets it order providers to redirect malware traffic and notify affected users, and says the measure was agreed with Germany's federal data protection commissioner. Sinkhole records are deleted after at most three months."
---

A German government agency is now running code on infected Android tablets, and it is using the attackers' own backdoor to do it. Since 16 December 2026, owners of tablets carrying the Keenadu malware have seen a red banner from Germany's Federal Office for Information Security (BSI) telling them the device is compromised.

The Keenadu BSI warning is an on-screen alert that the BSI delivers through Keenadu's own plugin system, after ordering German internet providers to redirect the malware's command traffic to BSI servers. The BSI announced it in a press release dated 16 December 2026, first reported in English the same day by The Hacker News. Keenadu itself is an older story: Kaspersky disclosed the firmware backdoor in February 2026, and this site covered [Kaspersky's November count of 220,000 infected devices](/experimental/keenadu-malware-preinstalled-android-220000-devices/). What is new is the warning, and it raises questions about how it works, whether it is safe, and what an owner should actually do.

* TOC
{:toc}

## What is the Keenadu BSI warning?

It is a one-shot warning plugin that the BSI serves to Keenadu-infected devices in place of the attackers' real plugins. The BSI is Germany's federal cyber security agency, the Bundesamt fuer Sicherheit in der Informationstechnik.

According to the BSI press release, the pop-up appears on affected devices from 16 December 2026. It says the device is infected with Keenadu and sends the owner to the agency's information page at bsi.bund.de/dok/keenadu.

The banner is in German if the device's main language is German and in English otherwise, according to the README of the BSI's public code repository. The English version opens with the line "Potential malware has been detected on this device!", as quoted by The Hacker News.

### What does the banner look like and how does it behave?

The BSI's repository describes a system overlay across the top of the screen: a white header with the BSI logo and a red body with the warning text and a countdown. It cannot be closed for 15 seconds. After it is closed, a status-bar notification repeats the core advice; tapping it does nothing and the user can swipe it away.

If the device stays infected, the BSI warns again on the next contact from the malware, at the earliest 8 hours after the previous warning, per the BSI's Keenadu FAQ page.

<figure>
  <img src="/assets/images/experimental/keenadu-bsi-warning-germany-android-tablets-key-numbers.svg" alt="Four figures on the BSI Keenadu warning: 15 seconds, 8 hours, 48 hours, 3 months" width="1200" height="675" loading="lazy">
  <figcaption>The warning is short, repeats, and keeps network records for at most three months. Data: BSI.</figcaption>
</figure>

## What is Keenadu, in short?

Keenadu is an Android backdoor that Kaspersky researcher Dmitry Kalinin documented on Securelist on 17 February 2026. A backdoor is malware that gives an outsider hidden remote control of a device.

Its most serious form is built into the firmware, the base operating system image a manufacturer installs. Kaspersky found that a malicious static library was linked into a core Android system library during the firmware build, and that in several cases infected firmware arrived as an over-the-air (OTA) update. Kaspersky also noted the infected firmware images carried valid digital signatures.

### Why is a firmware backdoor so hard to remove?

Because it lives below the apps. Kaspersky says the backdoor injects itself into Zygote, the Android process that starts every app, so a copy loads into every app the user opens. A factory reset restores the same infected system image, which is why the BSI says neither a normal virus scan nor a reset is enough.

### What does Keenadu do on a device?

Kaspersky described a component running in the core system process that can grant or revoke any app permission, read the device location and send device details to the operators. The downloaded modules Kaspersky analysed mainly commit ad fraud, hijack Chrome searches and target shopping apps. The BSI's page adds that Keenadu can load further malware and may give attackers full control.

## How does the BSI warning reach infected devices?

It works in two stages: sinkholing, which has run since May 2026, and the warning plugin, which went live on 16 December.

Sinkholing means redirecting traffic meant for a malicious server to a server controlled by defenders. The BSI's Keenadu FAQ says it obliged German internet service providers in May 2026, under Section 16 of the BSI Act (BSIG), to redirect Keenadu traffic to BSI servers. The press release says the attackers have lost access to those devices as a result. Deutsche Telekom Security GmbH supports the operation, and the BSI names Fraunhofer FKIE as a project partner.

### How does the plugin get onto the tablet?

The BSI's GitHub README explains that Keenadu runs inside system_server and loads whatever plugins its command server announces. Each plugin is a signed container holding an encrypted Android code file and instructions on which class to start. Because infected tablets now talk to the BSI instead of the attackers, the BSI can announce its own plugin, and the malware loads it like any other.

That detail matters: the BSI is not exploiting a new flaw on the device. It is using a delivery channel the malware already built and trusts.

<figure>
  <img src="/assets/images/experimental/keenadu-bsi-warning-germany-android-tablets-how-it-works.svg" alt="Six-step diagram showing how a sinkholed Keenadu tablet loads the BSI warning plugin" width="1200" height="675" loading="lazy">
  <figcaption>The BSI takes the attackers' place in Keenadu's plugin channel, then uses it to deliver a warning. Data: BSI, BSI-Bund/keenadu-notification.</figcaption>
</figure>

### What does the plugin not do?

The repository states plainly that the plugin does not remove the malware or repair the device, does not scan it, read data or send anything back, and does not ask for input, open links or install anything. It only reaches devices whose malware contacts a redirected server.

The BSI published the plugin source as BSI-Bund/keenadu-notification under the EUPL 1.2 licence. The GitHub API shows the repository was created on 2 October 2026 and had 3 stars when checked for this article. The BSI deliberately did not publish how the plugin is packaged for delivery to infected devices.

## Who is affected and how do you know if your tablet is infected?

The BSI says Keenadu mainly appears on cheap Android tablets from lesser-known manufacturers, infected at the factory in a supply-chain attack. It rates the impact as high.

Publicly named devices are few:

| Source | Named devices or brands | Note |
|---|---|---|
| Kaspersky, Feb 2026 | Alldocube iPlay 50 mini Pro (T811M) and NFE variant | Firmware infected from August 2023 builds onward |
| Sophos, as reported by The Hacker News | Launcher apps on BLU and Ulefone models | 500+ devices, nearly 50 low-cost models, 40 countries, as of 4 March 2026 |
| BSI, Dec 2026 | No models named | "Cheap tablets from lesser-known manufacturers" |

Kaspersky reported that Alldocube released new firmware and that the versions the maker shared with Kaspersky were not infected.

### The simplest check: did you see the banner?

If a German tablet shows the BSI banner, it is infected. German providers also pass connection data to their customers so they can notify them, so an owner may hear from the provider as well as from the screen.

### Why no banner does not mean no infection

The BSI and The Hacker News both point out that the warning only reaches devices whose malware contacts one of the redirected servers. A tablet used outside Germany, a variant using different servers, or a device that is rarely online may never see it. Kaspersky's 220,000 figure for the first ten months of 2026 is its own detection count worldwide, not the number of devices the German operation reached, and the BSI has not published any device count.

<figure>
  <img src="/assets/images/experimental/keenadu-bsi-warning-germany-android-tablets-timeline.svg" alt="Timeline of Keenadu in 2026 from Kaspersky disclosure to BSI warnings on tablets" width="1200" height="675" loading="lazy">
  <figcaption>The sinkhole ran for seven months before the BSI switched on the warnings. Data: Kaspersky, BSI, GitHub API.</figcaption>
</figure>

## What should you do if the Keenadu warning appears?

Follow the BSI's own steps, in this order:

1. Disconnect the tablet from the internet by turning off Wi-Fi and mobile data.
2. Do not enter passwords, bank details or other sensitive data on it.
3. Contact the manufacturer, ask whether your exact model is affected and whether a clean firmware update exists.
4. From a different, trusted device, change passwords for important accounts used on the tablet, especially email, Google and banking.
5. Install the clean firmware. If none exists, take the device out of service and replace it.
6. Treat the device as clean only after at least two days with no new BSI warning following the clean firmware install.

The BSI also lists a free hotline for affected users through its cyber security network, on 0800 274 1000.

### What not to do

Kaspersky warns that manually flashing firmware can brick a device. Do not download firmware images from forums or file-sharing sites; ask the manufacturer for an official image for your model.

## How can organisations detect Keenadu?

Consumer tablets end up in schools, clinics, shops and warehouses. Defenders who manage Android fleets can look in several places.

### Network and DNS logs

Kaspersky's write-up names command domains including keepgo123[.]com and gsonx[.]com, along with further domains and IP addresses in its indicator list. Search DNS and proxy logs for them and link to [Kaspersky's report](https://securelist.com/keenadu-android-backdoor/118913/) for the full list rather than copying it. Since May 2026, German traffic to the sinkholed servers reaches the BSI instead, but the lookups themselves still show which devices are infected.

### Device inventory

Use your mobile device management (MDM) tool to list device models and firmware builds, and compare them with the Alldocube builds Kaspersky named and with vendor advisories. A mobile security product that detects Keenadu helps; Kaspersky's detection names start with HEUR:Backdoor.AndroidOS.Keenadu and related Trojan names.

### User reports

Kaspersky lists visible signs: intrusive ads, unexplained sounds, and items appearing in shopping carts without user action. From December, a BSI banner reported by staff is the clearest sign of all.

### Indicators and ATT&CK

Neither the BSI nor Kaspersky's Keenadu report publishes MITRE ATT&CK technique IDs, so this article does not invent a mapping. Kaspersky provides full indicators and YARA rules to its threat intelligence customers.

## How do you prevent preinstalled malware?

1. Buy Android devices from vendors that publish security updates and firmware for each model.
2. Pilot a sample of any new batch on a monitored network before rolling it out.
3. Keep consumer-grade tablets off networks that carry sensitive data, using a separate segment or guest network.
4. Block known Keenadu domains at DNS level across the estate.
5. Keep an inventory of firmware builds so you can act quickly when a vendor or researcher names an infected build.
6. Plan for replacement: for firmware malware with no vendor fix, the device itself is the problem.

## How does this compare with BADBOX and other takedowns?

The BSI has used sinkholing against a preinstalled-malware botnet before. The Hacker News recalls that in December 2024 the BSI cut at least 30,000 BADBOX-infected devices in Germany off from their operators.

| | BADBOX, Germany | Keenadu, Germany |
|---|---|---|
| Announced | December 2024 | 16 December 2026 |
| Method | Sinkholing C2 traffic | Sinkholing since May 2026, plus on-device warning |
| Devices | At least 30,000 cut off | Not disclosed |
| How owners learned | Public advice, provider notices | Red banner on the device, provider notices |
| Device cleaned? | No | No |

The difference is the last step. In 2024 owners had to read the news or hear from their provider. In 2026 the warning appears on the infected device, using the malware's own capabilities.

Kaspersky links the two families: Keenadu payloads share code with BADBOX, and BADBOX was seen downloading a Keenadu loader, though Kaspersky treats them as separate botnets. Similar factory-infected hardware shows up in other cases, such as the [XCPE botnet on VideoStrong Android TV boxes](/experimental/xcpe-botnet-videostrong-android-tv-box-backdoor/).

This is also part of a wider pattern of authorities disrupting criminal infrastructure directly, as in the recent [Akira ransomware takedown, Operation Dystopia](/experimental/akira-ransomware-takedown-operation-dystopia/). The Keenadu case is different because the end point is a victim's own device, not an attacker's server.

## Is it safe and legal for a government to push code through malware?

The BSI says the measure rests on Section 16 of the BSI Act, which allows it to order providers to redirect malware traffic and, under Section 16(2), to warn affected users. Its privacy notice cites the GDPR's public-interest basis together with BSI Act provisions.

The press release says the measure was carried out in agreement with Germany's federal data protection commissioner (BfDI). The Hacker News reports that the BfDI's approval notice says the malware can steal data and secretly switch on cameras and microphones. That BfDI notice could not be opened for this article, so its exact conditions are not confirmed here.

### What data does the sinkhole keep?

The BSI FAQ lists what it records per connection: the malware's encrypted payload with device details such as manufacturer, MAC address, IP address and OS version, plus HTTP headers, timestamps and source and destination details. Providers receive timestamp, source IP and port, destination, malware name and User-Agent to identify customers. Everything is deleted after at most three months, the BSI says, and it states it cannot see photos, messages or stored data.

### The honest limits

This is not a cure, and the BSI says so. It cannot reach devices outside the sinkhole, and it reveals nothing about who built Keenadu. BSI President Claudia Plattner framed the goal narrowly, saying the measure lets the agency protect those affected immediately.

## What is still unknown?

- **How many devices saw the warning.** The BSI has not published a number for warnings shown or devices sinkholed.
- **Which manufacturers.** The BSI names no models; only Kaspersky and Sophos have named brands publicly.
- **Which providers.** The BSI says German providers were ordered to redirect traffic but does not list them.
- **The BfDI's conditions.** Only second-hand reporting of the data protection approval was available for this article.
- **Who is behind Keenadu.** No source attributes it to a named actor, and Kaspersky says the links between Keenadu, BADBOX, Triada and Vo1d are not necessarily transitive.
- **Attacker response.** Nothing published yet says whether the operators have moved to new servers outside the sinkhole.

## The bottom line

Germany's BSI is using Keenadu's own plugin channel to put a warning on infected tablets, which turns a firmware backdoor's strength into a way to reach its victims. The banner tells owners they are infected, but it fixes nothing: clean firmware or a new device is the only real cure, and a tablet without a banner is not proven clean.

## Sources

- [BSI press release: BSI informiert Betroffene ueber Keenadu (16 December 2026)](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/260316_BSI_informiert_Betroffene_Keenadu.html)
- [BSI Keenadu information page and FAQ](https://www.bsi.bund.de/dok/keenadu)
- [BSI-Bund/keenadu-notification on GitHub](https://github.com/BSI-Bund/keenadu-notification)
- [The Hacker News: Germany sends security alerts to Keenadu-infected Android devices using the backdoor itself (16 December 2026)](https://thehackernews.com/2026/12/germany-sends-security-alerts-to.html)
- [Kaspersky Securelist: Keenadu Android backdoor analysis (17 February 2026)](https://securelist.com/keenadu-android-backdoor/118913/)
- [Atlabyte: Germany's BSI warns owners of Keenadu-infected Android devices (16 December 2026)](https://atlabyte.com/en/news/germany-s-bsi-warns-owners-of-keenadu-infected-android-devices-via-the-backdoor-itself)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
