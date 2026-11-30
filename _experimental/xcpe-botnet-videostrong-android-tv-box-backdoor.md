---
title: "XCPE Botnet: A TV Box Maker Backdoored 1.3M Devices"
short_title: "XCPE Botnet"
description: "The XCPE botnet ran on 1.3M+ Android TV boxes, and Google says the maker, Videostrong, built it. How the backdoor works, who is hit and how to detect it."
date: 2026-11-30
order: 156
image: /assets/images/experimental/xcpe-botnet-videostrong-android-tv-box-backdoor.png
image_alt: "XCPE botnet backdoor built into Videostrong Android TV box firmware, exposed by Google"
tags: [XCPE botnet, Videostrong, Android TV box malware, preinstalled malware, residential proxy, threat intelligence, Google Threat Intelligence Group]
tldr:
  - "Google Threat Intelligence Group says with high confidence that Android device maker Videostrong Technology built and ran the XCPE backdoor and botnet for profit, enrolling more than 1.3 million set-top boxes."
  - "The backdoor, x.cpe or com.oemservice, is preloaded in the firmware's /oem/ partition with system privileges and reinstalls itself on reboot if a user removes it."
  - "Videostrong sold access to criminal affiliates, who pushed residential proxy SDKs, ad fraud modules and further backdoors onto the boxes. Taking down affiliate C2 domains also cut off at least 10 million other devices."
  - "Google banned Videostrong from making certified Android devices. The takedown breaks the control channel but does not remove the firmware backdoor, so affected boxes should be replaced or reflashed with clean firmware."
faq:
  - q: "What is the XCPE botnet?"
    a: "XCPE is a backdoor and botnet documented by Google Threat Intelligence Group on 3 November 2026. It was preloaded in the firmware of more than 1.3 million Android set-top boxes and other devices, and its operators sold access to criminals who installed proxy, ad fraud and backdoor modules."
  - q: "Who is behind the XCPE botnet?"
    a: "Google assesses with high confidence that Videostrong Technology, an Android device maker that builds hardware for its own and other brands, intentionally developed, deployed and operated XCPE for financial gain."
  - q: "Which devices are affected by XCPE?"
    a: "Google says the overwhelming majority are Android TV set-top boxes, with the backdoor also found in telehealth devices, karaoke machines and digital signage. Google has not published a list of affected models."
  - q: "Does uninstalling the XCPE app remove it?"
    a: "No. The x.cpe package lives in the read-only /oem/ partition, and its boot receiver reinstalls it after a reboot. Removing it needs clean firmware from the vendor, a reflash, or replacing the device."
  - q: "Is XCPE the same as BadBox?"
    a: "No, but they are connected. Google says two of the backdoors loaded onto XCPE devices, Moyu and Bird, were previously part of the BadBox enterprise, and that Videostrong changed its malware after earlier BadBox enforcement."
  - q: "How can I tell if my Android TV box is part of XCPE?"
    a: "Check the installed package list for x.cpe, com.oemservice, com.abc.nexus or fake system apps such as com.android.system.ntp, and check network logs for MQTT traffic or lookups of szbboys.com and anyevonline.com domains."
  - q: "What did Google do about Videostrong?"
    a: "Google took legal action to take down XCPE and affiliate C2 domains, banned Videostrong and its future subsidiaries and affiliates from building or supplying certified Android devices, and tightened firmware integrity checks for certified Android TV hardware."
  - q: "Why would a TV box be used as a residential proxy?"
    a: "A residential proxy routes someone else's internet traffic through a home connection, so it looks like a normal household. Criminals rent this to dodge IP-based fraud controls, which can tie the box owner's IP address to abuse."
---

More than 1.3 million Android set-top boxes were quietly renting out their owners' internet connections, and according to Google the company that made them set it up. The backdoor sat in the firmware, so deleting it did nothing: it came back on the next reboot.

The XCPE botnet is a firmware backdoor that Google Threat Intelligence Group (GTIG) says Android device maker Videostrong Technology intentionally built, deployed and operated for financial gain, an assessment GTIG holds with high confidence. Videostrong sold access to criminal affiliates, who loaded residential proxy software, ad fraud modules and more backdoors onto the boxes.

GTIG published its report on 3 November 2026, after Google and partners took down the botnet's infrastructure the week before. This article explains how XCPE worked, how it compares with BadBox 2.0 and Keenadu, and what owners and network defenders should do now.

* TOC
{:toc}

## What is the XCPE botnet?

XCPE is a backdoor plus a botnet built around it. A backdoor is hidden code that gives someone remote control of a device; a botnet is a large set of such devices steered from one control system.

Google says XCPE enrolled more than 1.3 million set-top boxes. The overwhelming majority were Android TV boxes, but GTIG also found the backdoor in telehealth devices, karaoke machines and digital signage.

The business model is what sets it apart. GTIG describes Videostrong selling access to the infected boxes to criminal affiliates, who then installed their own modules. In Google's framing, the boxes were monetised long after the customer bought them.

<figure>
  <img src="/assets/images/experimental/xcpe-botnet-videostrong-android-tv-box-backdoor-key-numbers.svg" alt="Four headline figures on the XCPE botnet: 1.3 million boxes, 10 million affiliate devices, 3 stages" width="1200" height="675" loading="lazy">
  <figcaption>XCPE reached far beyond its own 1.3 million boxes because affiliates ran the same modules elsewhere. Data: Google Threat Intelligence Group.</figcaption>
</figure>

### Why it matters now

Cheap Android TV boxes have been a known malware risk for years, but most earlier cases blamed contractors or compromised supply chains. Here Google names the manufacturer itself, says the operation ran across many models and brands over multiple years, and calls it neither a rogue insider nor a development mistake.

## Who is Videostrong, and how confident is Google?

Videostrong Technology is an Android original equipment manufacturer and original design manufacturer (OEM and ODM), meaning it builds devices under its own name and for other brands. That second role is why a single maker's firmware can end up in boxes sold under many labels.

GTIG states its attribution with high confidence. The evidence it describes includes:

- Bootstrap and control domains on szbboys.com and anyevonline.com.
- A firmware check of a system property called ro.mecool.device that picks which control server to contact.
- Configuration shared with Videostrong's own YokaTV Player app.
- A GitHub operator account named yf-videostrong among the accounts hosting payloads.

Some secondary coverage, such as SecurityOnline, describes Videostrong as a Chinese company that makes Mecool hardware. Google's own report does not say either, so treat those details as unconfirmed. Videostrong has not been quoted publicly in the coverage reviewed for this article.

## How does the XCPE backdoor work?

GTIG says XCPE grew from single-stage droppers into a three-stage modular design from at least late 2024 onwards. A dropper is a small program whose only job is to install other malware.

<figure>
  <img src="/assets/images/experimental/xcpe-botnet-videostrong-android-tv-box-backdoor-infection-chain.svg" alt="Six-step chain from firmware backdoor to MQTT check-in, affiliate modules and operator remote access" width="1200" height="675" loading="lazy">
  <figcaption>The user never installs anything: every stage is pulled down by code that shipped in the firmware. Data: Google Threat Intelligence Group.</figcaption>
</figure>

### Stage 1: the firmware backdoor

The core package is called x.cpe in some builds and com.oemservice in others. It is preloaded in the /oem/ partition, a firmware area the user cannot modify, and runs with system-level privileges.

On boot, a stub checks /oem/ and installs the package to normal app storage. If the user uninstalls that copy, the boot receiver reinstalls it from /oem/ on the next restart.

Google says Videostrong used obfuscation and loaded the malicious code after first boot, which let it pass Google's compatibility and security tests for certified devices.

### Stage 2: the loader and the newer droppers

The second stage was a loader called com.abc.nexus, which took orders from x.cpe and ran the monetisation modules. GTIG says it has since been phased out.

Since August 2026, operators pushed smaller droppers disguised as system apps, named com.android.system.ntp and com.android.sso.auth.handler. GTIG says these used a native exploit library to gain root through the debugging service, copy themselves into the privileged system app folder and grant themselves the right to install packages.

The droppers also switch off Google Play Protect's app verification, so later installs happen without any prompt.

### Stage 3: affiliate modules

The final stage is whatever affiliates paid to run. Modules arrived as extra APKs, native Linux binaries or files hosted on GitHub releases and file-sharing services.

## What did XCPE do on infected devices?

Google groups the payloads into three businesses: residential proxies, ad fraud and further backdoors.

| Module type | Examples Google names | What it does |
|---|---|---|
| Residential proxy | Linkfog, Jaguar, AppSalt (Honeygain), IPWeb, GaGaNode, NetNut/Popanet, Traffmonetizer, EarnFM | Routes other people's traffic through the owner's connection |
| Ad fraud | Fission, HiddenView | Loads hidden ads and simulates clicks, scrolling and typing |
| Backdoors | Spirit, Moyu, Bird | Load more modules; Moyu also did click fraud and clipboard hijacking |

A residential proxy routes a stranger's traffic through a home internet connection so it looks like an ordinary household. GTIG says one device could run up to three proxy SDKs at once. Malwarebytes notes that proxy traffic can include password-guessing attempts, which ties the owner's IP address to someone else's attacks.

### Operator spying features

Beyond money-making modules, the backdoor's command set let operators:

- Install APKs silently and run shell commands with system rights.
- Capture the screen and inject key presses.
- Collect account details, device information, installed app lists and system logs.
- Run network reconnaissance such as ping and traceroute.

GTIG says it saw operators use these features, including running reverse shells, although most control traffic was routine module installs, removals and configuration changes.

## How did the command and control work?

Command and control (C2) is the system an attacker uses to send instructions to infected devices. XCPE used two steps.

First, the device sends an encrypted HTTP request with its serial number, MAC address, model and firmware version to a bootstrap host on anyevonline.com, which returns settings. Second, it opens a persistent MQTT connection to a broker at mqtt.szbboys.com on ports 3885 to 3887.

MQTT is a lightweight messaging protocol designed for IoT devices. It suits a botnet well: one broker can push tasks to a million devices over long-lived connections that look like normal smart-home chatter.

GTIG says current samples talk only over MQTT, while earlier versions used HTTP and then a mix. Devices were split into six pools by time zone, and pushed configuration even capped each module's CPU and memory use, presumably so the box stayed usable and the owner noticed nothing.

## Who is affected?

Anyone who bought an Android TV box, digital sign or similar device built on Videostrong firmware could be affected, whatever the brand on the box. Google published a global distribution map but no per-country counts, and no list of models.

That gap matters. Malwarebytes points out that without a model list, the brand name alone will not tell an owner whether a box is infected.

### Why businesses should care

Set-top boxes and digital signage often sit on office, hotel, clinic and retail networks with little monitoring. GTIG found XCPE in telehealth devices, which can share a network with patient systems. An infected box gives an outsider a shell inside that network and a proxy exit through it.

## How does XCPE compare with BadBox 2.0 and Keenadu?

XCPE is part of a family of preinstalled Android threats. The numbers below come from different vendors using different counting methods, so compare scale loosely.

<figure>
  <img src="/assets/images/experimental/xcpe-botnet-videostrong-android-tv-box-backdoor-botnet-comparison.svg" alt="Bar chart comparing reported sizes of BadBox 2.0, the XCPE botnet and Keenadu" width="1200" height="675" loading="lazy">
  <figcaption>XCPE is mid-sized among preinstalled Android botnets, but it is the one tied directly to a manufacturer. Data: Google, Kaspersky.</figcaption>
</figure>

| | XCPE | BadBox 2.0 | Keenadu |
|---|---|---|---|
| Reported by | Google GTIG, 3 Nov 2026 | Google, 17 Jul 2025 | Kaspersky, 25 Nov 2026 |
| Reported size | More than 1.3 million set-top boxes | Over 10 million uncertified devices | More than 220,000 devices, Jan to Oct 2026 |
| Main devices | Android TV boxes, signage, telehealth, karaoke | Connected TVs on AOSP | Phones, tablets and other Android devices |
| Who installed it | Google names the device maker | Preinstalled; Google sued unnamed operators | Supply chain; Kaspersky does not blame one maker |
| Google's response | Legal takedown, maker banned from certified Android | Lawsuit in New York, Play Protect blocks | Not a Google action |

The two Google cases are linked. GTIG says Moyu and Bird, backdoors loaded onto XCPE devices, were previously part of the BadBox enterprise, and that Videostrong pulled malicious modules out of x.cpe in late 2024, possibly in response to Google's earlier BadBox enforcement.

For the firmware-level detail on Keenadu, see our article on [Keenadu, the Android backdoor found preinstalled on 220,000 devices](/experimental/keenadu-malware-preinstalled-android-220000-devices/).

<figure>
  <img src="/assets/images/experimental/xcpe-botnet-videostrong-android-tv-box-backdoor-timeline.svg" alt="Timeline from late 2024 module changes to the October 2026 XCPE takedown and Google report" width="1200" height="675" loading="lazy">
  <figcaption>Videostrong adapted its malware after each round of enforcement until Google named it directly. Data: Google.</figcaption>
</figure>

## How do you detect the XCPE botnet?

Start with the device and then confirm on the network. Google's report lists around 35 hashes for x.cpe alone plus many more for modules; use the [full indicator list in the GTIG report](https://cloud.google.com/blog/topics/threat-intelligence/shutting-the-door-on-the-xcpe-botnet/) rather than a partial copy.

### On the device

Look for these package names in the installed app list or an MDM inventory:

- x.cpe or com.oemservice (the firmware backdoor)
- com.abc.nexus (the older loader)
- com.android.system.ntp and com.android.sso.auth.handler (droppers posing as system apps)
- com.ota.service (HiddenView ad fraud) and com.newtv.cboxtv (Fission host app)

Also check whether Play Protect app verification has been turned off, and whether any "bandwidth sharing" or proxy app is present that nobody installed.

### On the network

- DNS lookups of szbboys.com, ott.szbboys.com, mqtt.szbboys.com or any anyevonline.com host.
- Outbound connections on TCP 3885 to 3887, or MQTT traffic to brokers your organisation does not run.
- Traffic to the MQTT broker addresses 219.134.163.210 and 219.134.163.211, and the file servers 23.94.49.57 and 38.145.197.135.
- Unexpected volumes of outbound connections from a TV box or sign, which fits proxy use.

### Behaviours mapped to ATT&CK

Google's report does not publish MITRE ATT&CK mappings. If you track this in a detection library, the behaviours it describes fit categories such as supply chain compromise, impairing defences (disabling Play Protect), application-layer protocol C2 over MQTT, screen capture and proxy use. Treat any such mapping as your own analysis, not GTIG's.

## How do you fix or protect against XCPE?

The takedown cut the current control channel but left the backdoor in place. Malwarebytes warns that someone else could take it over. Act in this order:

1. **Disconnect suspect boxes.** Unplug any device that matches the packages or network indicators above.
2. **Get clean firmware or replace the device.** Uninstalling the app does not work. Ask the seller for verified clean firmware, or replace the box with one from a certified Android TV partner.
3. **Block the indicators.** Add the GTIG domains and IPs to DNS, proxy and firewall blocklists.
4. **Isolate IoT and media devices.** Put TV boxes, signage and similar gear on a separate VLAN with only the outbound access they need.
5. **Alert on unknown MQTT.** Flag MQTT connections to brokers you do not operate.
6. **Fix procurement.** Buy certified devices, require security audits of ODMs, and test a sample of every new batch before rollout.
7. **Avoid bandwidth-sharing apps.** Google advises consumers to be wary of any app that pays for "unused bandwidth".

The same lesson about stolen home IPs shows up in identity attacks: our breakdown of [Com vishing campaigns](/experimental/com-vishing-attacks-bling-libra-unit-42/) describes sign-ins arriving through residential proxies, which is the traffic boxes like these supply.

## What did Google do?

Google says it worked with Japan's National Police Agency, Lumen, HUMAN Security, Plume, Synthient and TrendAI. Its actions:

- Legal action to take down the domains and servers Videostrong used to control the botnet and install modules.
- Legal action against C2 domains for more than a dozen malware families loaded through the backdoor, which GTIG says severed access to at least 10 million additional devices.
- A ban on Videostrong and any future subsidiaries or affiliates building or selling certified Android devices or supplying software to certified vendors.
- Stronger firmware integrity checks for certified Android TV devices, aimed at code that loads after first boot.

GTIG itself says lasting disruption will need continued targeting, because backdoor makers, ad fraud rings and proxy providers form an interconnected supply chain.

## What is still unknown?

- **Models and brands.** Google has published no list, so owners cannot easily check by model name.
- **Takedown date.** Google says only that the botnet was dismantled the week before its 3 November post.
- **Count.** Google says more than 1.3 million; Malwarebytes reports 1.3 million. Neither says whether that is a peak or current figure.
- **Factory resets.** SecurityOnline says a factory reset cannot remove the infection. Google's report does not address resets directly, though the firmware reinstall mechanism makes a reset unlikely to help.
- **Company details.** Videostrong's country and its link to the Mecool brand appear in secondary coverage but not in Google's report.
- **Videostrong's response.** No public statement from the company appeared in the sources reviewed.

## The bottom line

XCPE is the clearest case yet of a device maker accused of backdooring its own products: Google says Videostrong built the botnet into more than 1.3 million boxes and sold access to criminals. The infrastructure is down, but the backdoor is still in the firmware. Any uncertified Android TV box or sign on your network should be treated as untrusted until proven otherwise.

## Sources

- [Google Threat Intelligence Group: Shutting the door on the XCPE botnet (3 November 2026)](https://cloud.google.com/blog/topics/threat-intelligence/shutting-the-door-on-the-xcpe-botnet/)
- [Malwarebytes: A hidden backdoor put 1.3 million set-top boxes to work for criminals, by Pieter Arntz (3 November 2026)](https://www.malwarebytes.com/blog/mobile/2026/11/a-hidden-backdoor-put-1-3-million-tv-boxes-to-work-for-criminals)
- [SecurityOnline: Videostrong XCPE botnet disruption](https://securityonline.info/videostrong-xcpe-botnet-disruption/)
- [Google: Taking legal action against the BadBox 2.0 botnet (17 July 2025)](https://blog.google/innovation-and-ai/technology/safety-security/google-taking-legal-action-against-the-badbox-20-botnet/)
- [Kaspersky: Rising Android preinstalled malware detections in 2026 (25 November 2026)](https://www.kaspersky.com/about/press-releases/kaspersky-warns-of-rising-android-preinstalled-malware-as-monthly-detections-in-2026-increase-more-than-twofold)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
