---
title: "GreedyRat Botnet: 450,000 TV Boxes Rented Out for Cash"
short_title: "GreedyRat Botnet"
description: "The GreedyRat botnet hijacks Android TV boxes and runs up to 8 bandwidth-sharing SDKs on each. XLab counted 450,000+ nodes on one account. How to detect it."
date: 2026-12-01
order: 197
image: /assets/images/experimental/greedyrat-botnet-android-tv-box-bandwidth-sharing.png
image_alt: "GreedyRat botnet turning hijacked Android TV boxes into paid bandwidth-sharing nodes"
tags: [GreedyRat botnet, Android TV box malware, residential proxy, bandwidth sharing, QiAnXin XLab, threat intelligence]
tldr:
  - "QiAnXin XLab published its GreedyRat report on 30 November 2026: a Go-based Android TV box botnet that secretly installs 6 to 8 legitimate bandwidth-sharing SDKs on each device and collects the payouts."
  - "One operator account alone showed more than 450,000 active nodes on 28 September 2026, 97.9% of them on residential IP addresses. XLab conservatively calls it a botnet with over 100,000 daily active nodes."
  - "Infected models named by XLab include T95MAX, T95N, MXQ PRO, A95X F3 and HK1 RBOX boxes plus hy320 projectors. Infection came through a firmware upgrade channel and boxes sold pre-infected."
  - "XLab and unnamed partners took over the core domain aibigdatausa[.]com on 9 November 2026, but XLab warns the operator can regain control through the firmware upgrade channel."
faq:
  - q: "What is the GreedyRat botnet?"
    a: "GreedyRat is a botnet of hijacked Android TV boxes documented by QiAnXin XLab on 30 November 2026. Its Go-based core installs hidden bandwidth-sharing SDKs, proxy services and cloud phone containers on each box so the operator can earn money from the owners' internet connections."
  - q: "How many devices does GreedyRat control?"
    a: "The exact number is unknown. XLab saw more than 450,000 active nodes on a single operator account on 28 September 2026 and collected over 660,000 MAC addresses, and it conservatively classifies GreedyRat as having over 100,000 daily active nodes."
  - q: "Which TV boxes are infected with GreedyRat?"
    a: "XLab names T95MAX, T95N, MXQ PRO, A95X F3 and HK1 RBOX Android TV boxes, plus hy320 projectors running TXCZ firmware. It also lists four MAC address prefixes that cover 83.4% of the collected addresses: c4:2a:fe, cc:f3:05, 00:1a:79 and 68:1d:ef."
  - q: "How much money does GreedyRat make?"
    a: "XLab measured about 1.15 BTC earned by one Pawns.app account between January and September 2026 and estimates total income could reach roughly 500,000 RMB a month. The monthly figure is an extrapolation, not a measured total."
  - q: "Is a bandwidth-sharing app like Honeygain or Pawns malware?"
    a: "No. These are legitimate services that pay users who choose to share their connection. GreedyRat abuses them by installing their SDKs on hijacked boxes without the owner's consent and sending the payouts to the operator."
  - q: "How do I know if my Android TV box is part of GreedyRat?"
    a: "Check whether the box's MAC address starts with one of the four prefixes XLab lists, look for processes named systemServer followed by a number, and watch for MQTT traffic to ports 1883 or 1884 or lookups of aibigdatausa[.]com and pansy[.]pw domains."
  - q: "Does a factory reset remove GreedyRat?"
    a: "Neither XLab nor The Hacker News says a reset removes it. Because infection can arrive through the firmware upgrade channel, a reset may simply reinstall it, so replacing the box is the safer option."
  - q: "Is GreedyRat the same as Kimwolf or XCPE?"
    a: "No. Kimwolf, also reported by XLab, was mainly a proxy and DDoS botnet, and Google tied XCPE to the box maker Videostrong. GreedyRat is a separate operation whose main business is reselling bandwidth through legitimate sharing platforms."
---

A cheap Android TV box sitting under a television in Brazil or Colombia may be earning someone else around 20 US cents for every gigabyte it pushes. That is the business model QiAnXin XLab exposed on 30 November 2026, and one operator account alone was steering more than 450,000 boxes.

The GreedyRat botnet is a Go-based malware family that hijacks Android TV boxes and quietly installs 6 to 8 legitimate bandwidth-sharing SDKs on each one, so the operator collects the payouts that should go to a consenting user. XLab says the operation has run for at least four years and estimates its income could reach about 500,000 RMB a month.

This article explains what GreedyRat is, how it gets onto boxes, how it hides, how it compares with Kimwolf and XCPE, and what owners and network defenders should check.

* TOC
{:toc}

## What is the GreedyRat botnet?

GreedyRat is a botnet built from hijacked Android TV boxes and projectors, documented by QiAnXin's XLab research team in a report by Alex.Turing and Acey9. A botnet is a set of compromised devices controlled from one command system; here the control channel uses MQTT, a lightweight messaging protocol common in smart devices.

Unlike most TV box botnets, GreedyRat's main product is not DDoS. It monetises bandwidth. XLab found the malware installing software development kits (SDKs) from 15 bandwidth-sharing services, the kind of platforms that pay people a small fee to share spare internet capacity.

<figure>
  <img src="/assets/images/experimental/greedyrat-botnet-android-tv-box-bandwidth-sharing-key-numbers.svg" alt="Four headline figures on the GreedyRat botnet: 450K nodes, 97.9% residential, 15 SDKs, 24 commands" width="1200" height="675" loading="lazy">
  <figcaption>Even a single operator account showed a botnet of residential-scale size. Data: QiAnXin XLab.</figcaption>
</figure>

### Why it matters now

Android TV box malware is not new. Google disrupted the XCPE botnet in late October 2026, and XLab's own Kimwolf report from December 2025 described more than 1.8 million infected boxes. GreedyRat shows the same cheap hardware being monetised through a different route: legitimate commercial platforms that pay per gigabyte, which makes the traffic look like ordinary consumer activity.

## How was GreedyRat discovered?

XLab says its telemetry flagged a sample named daemon12138 on 14 July 2026. The investigation pivoted on the domain aibigdatausa[.]com, which had tens of millions of DNS queries and a place in Cloudflare's global top-20K popularity ranking.

XLab then tracked the operation for about four months, including eight email addresses the operator used to register on bandwidth-sharing platforms. It recorded the first command on 21 August 2026 and the last on 20 October 2026.

<figure>
  <img src="/assets/images/experimental/greedyrat-botnet-android-tv-box-bandwidth-sharing-timeline.svg" alt="Timeline of the GreedyRat botnet from its first C2 domain in 2022 to the November 2026 takeover" width="1200" height="675" loading="lazy">
  <figcaption>Passive DNS suggests GreedyRat ran for about four years before anyone named it. Data: QiAnXin XLab.</figcaption>
</figure>

### How old is the operation?

The earliest samples XLab found in the wild date to August 2023. The C2 domain iot.pansy[.]pw has resolved in passive DNS since November 2022. On that basis XLab estimates at least four years of activity.

## How does GreedyRat infect TV boxes?

XLab describes two main infection routes, and neither involves an exploit:

- **The firmware upgrade channel.** In 2025 a user on the XDA Forums reported that an A95X F3 Air box automatically downloaded a firmware package that contained the daemon12138 sample. XLab did not reproduce this and says it cannot tell whether the vendor's update server was compromised or the vendor itself runs GreedyRat.
- **Boxes sold already infected.** XLab found a storefront at nas-lh[.]com selling pre-infected boxes with a slogan that, translated, says other people's boxes only spend money while these earn it.

An OTA (over-the-air) update is how a device downloads new firmware from its maker. When that channel is tainted, the owner never installs anything; the malware arrives as part of a normal update.

### Which devices are affected?

XLab and The Hacker News name the same hardware:

| Device type | Models named |
| --- | --- |
| Android TV boxes | T95MAX, T95N, MXQ PRO, A95X F3, HK1 RBOX |
| Projectors | hy320 running TXCZ firmware |

XLab also counted MAC address prefixes (OUIs) across the 660,000+ addresses it collected. Four prefixes cover 83.4% of them:

| MAC prefix (OUI) | Addresses seen |
| --- | --- |
| c4:2a:fe | 204,044 |
| cc:f3:05 | 172,043 |
| 00:1a:79 | 126,259 |
| 68:1d:ef | 48,408 |

An OUI is the first half of a MAC address, assigned to whoever registered that address block. XLab stresses that an OUI does not prove which brand made a box or that any vendor took part. It could not identify the registrant of the largest prefix at all.

## How does GreedyRat work?

GreedyRat runs in stages. A small downloader fetches the core, and the core then pulls down and runs the money-making SDKs.

<figure>
  <img src="/assets/images/experimental/greedyrat-botnet-android-tv-box-bandwidth-sharing-infection-chain.svg" alt="Six-stage GreedyRat chain from tainted firmware to hidden SDK slots and sold bandwidth" width="1200" height="675" loading="lazy">
  <figcaption>The owner never installs anything: every stage is fetched by code that arrived with the firmware or the box. Data: QiAnXin XLab.</figcaption>
</figure>

### The downloader

XLab found three downloader channels (david_v1, huang15T_v1 and huang15T_v2) that work the same way. Each builds a download URL, fetches a JSON manifest, checks an ECDSA signature against a hard-coded public key, and only then downloads and runs GreedyRat. The signature check means nobody else can easily hijack the botnet by serving their own payload.

### The GreedyRat core

The core is a Go program compiled for ARM, stripped and in newer builds obfuscated. It can run in several modes, including client, cell and three cloud phone modes. It opens local SOCKS5 and HTTP proxies, reports a device fingerprint and network location, and keeps an MQTT connection to its controllers.

It saves itself under /data/adb/prebuilt/binary. XLab notes the /data/adb path suggests the malware runs with root privileges. XLab lists eleven separate update channels, which suggests several distributors or resellers feed the same botnet.

### The 24 commands

XLab documents 24 C2 commands. They include opening and closing ADB (Android Debug Bridge, the developer remote-access service), installing and removing APKs, running shell commands, starting virtual phones, resetting ZeroTier networking and a command named cc that launches DDoS attacks. In practice, XLab says the commands it saw were repetitive maintenance, such as killing one SDK slot and reloading scripts, not advanced operations.

## How does GreedyRat make money?

Bandwidth-sharing platforms pay roughly $0.20 per gigabyte, according to XLab. GreedyRat multiplies that by installing several SDKs on every box. XLab lists 15 targeted services, with 6 to 8 typically on one device:

| Category | SDKs named by XLab |
| --- | --- |
| Already targeted by industry action | Honeygain, EarnFM, Packetsdk, castarsdk |
| Flagged as a likely next target | onlinesdk |
| Others | Bitping, Pawns.app, Repocket, traffmonetizer, speedshare, Infatica SDK, Geonode SDK, Antgain, mystnoeds, bridge-edge |

These are legitimate services. The abuse is that the box owner never agreed to share their connection, and the payouts go to the operator.

### The measured figures

XLab separates what it measured from what it estimated:

- **Measured:** one Pawns.app account earned about 1.15 BTC (about 560,000 RMB) between 23 January and 7 September 2026. A Pawns pool of 100,000 nodes earned about $4,500 in July 2026. Repocket earnings passed $20,000 from July to October 2026. Seven wallets hold about 3 BTC.
- **Estimated:** total income could reach about 500,000 RMB a month once ad-click fraud, residential proxy resale and cloud phone rental are added.

The Hacker News reports the 500,000 RMB figure as if it were measured. XLab's wording makes clear it is an extrapolation, so treat it as an upper estimate.

### Cloud phones built from real boxes

A cloud phone is a virtual Android device rented out over the internet, often for app farming or account creation. GreedyRat can run them on hijacked boxes using Docker with Redroid images or a container manager called cellc. Each instance gets spoofed identifiers such as MAC, IMEI, Android ID, Wi-Fi SSID and GPS. XLab calls this the first cloud phone farm it has seen built from real hijacked devices.

## Where are GreedyRat victims?

XLab's DNS data shows the botnet is concentrated in Latin America, with Brazil far ahead.

<figure>
  <img src="/assets/images/experimental/greedyrat-botnet-android-tv-box-bandwidth-sharing-countries.svg" alt="Bar chart of GreedyRat DNS request share, led by Brazil at 19.4 percent" width="1200" height="675" loading="lazy">
  <figcaption>Brazil alone produces almost a fifth of GreedyRat DNS traffic, but US nodes earn the most per gigabyte. Data: QiAnXin XLab.</figcaption>
</figure>

The United States is only seventh by share, but both XLab and The Hacker News say US nodes generate the most bandwidth revenue, because US residential IP addresses fetch premium prices.

## How does GreedyRat hide?

XLab says detection rates for the samples are very low. The evasion it describes is careful rather than exotic:

- Each SDK runs in a slot named systemServer plus a number, which looks like a system process.
- SDKs run inside a chroot with a separate mount namespace, so their files do not show in the normal file system view.
- Decrypted payloads are written to tmpfs (memory-backed storage) and run from there; the SDK binaries are AES-encrypted at rest.
- If an SDK dies, it restarts after a random 10 to 20 minute delay rather than instantly, which makes the restart pattern harder to spot.

## How does GreedyRat compare with Kimwolf and XCPE?

Three large Android TV box operations have been documented in the past year. They share hardware and victims but differ in who runs them and how they earn.

| | GreedyRat | Kimwolf | XCPE |
| --- | --- | --- | --- |
| Reported by | QiAnXin XLab, 30 Nov 2026 | QiAnXin XLab, 17 Dec 2025 | Google, early Nov 2026 |
| Scale | 450,000+ on one account; 100,000+ daily active | Over 1.8 million estimated | 1.3 million+ |
| Main business | Bandwidth-sharing SDK payouts | Proxying (96.5% of commands), plus DDoS | Proxy, bandwidth resale, ad fraud |
| C2 | MQTT | TLS with mutual authentication | Domains taken down by Google |
| Who runs it | Not attributed | Linked by XLab to the Aisuru botnet | Google attributes it to box maker Videostrong |

We covered XCPE in detail in [our breakdown of the Videostrong XCPE backdoor](/experimental/xcpe-botnet-videostrong-android-tv-box-backdoor/), and another preinstalled Android threat in [our article on the Keenadu backdoor](/experimental/keenadu-malware-preinstalled-android-220000-devices/). The pattern across all three is the same: the cheapest boxes carry the highest risk, and the owner often has no way to know.

## How do you detect GreedyRat?

Neither XLab nor The Hacker News maps GreedyRat to MITRE ATT&CK technique IDs, so the checks below come straight from the indicators XLab publishes.

### On the network

- **MQTT traffic** from TV boxes to ports 1883 or 1884, especially to 38.46.222.130:1884 (the primary C2), 38.147.107.119:1883, iot.pansy[.]pw or emqx.supbox[.]net.
- **DNS lookups** of aibigdatausa[.]com and its subdomains, pansy[.]pw subdomains, supbox domains, nas-lh[.]com and daem12138[.]com (XLab ties the last one to GreedyRat with 80% confidence).
- **Bandwidth-sharing traffic** from a device that nobody enrolled in such a service. Several SDK platforms on one box at once is a strong signal.
- **Steady upstream traffic** from a TV box when nobody is watching anything.

### On the device

- MAC address starting with c4:2a:fe, cc:f3:05, 00:1a:79 or 68:1d:ef. This is a reason to look closer, not proof of infection.
- Processes named systemServer1, systemServer2 and so on.
- A binary at /data/adb/prebuilt/binary.
- Unexplained freezing or slowdowns, which The Hacker News passes on as a warning sign.

XLab publishes file hashes for the downloaders, GreedyRat builds, APKs and SDK packages. Use [the XLab report](https://blog.xlab.qianxin.com/greedyrat-large-scale-malicious-resource-monetization-through-the-abuse-of-legitimate-commercial-ecosystems/) for the full indicator list rather than copying partial lists.

## What should defenders and owners do?

1. **Block the published C2 domains and IP addresses** at DNS and the firewall. XLab's 9 November takeover of aibigdatausa[.]com only cut control temporarily.
2. **Find TV boxes and projectors on your networks.** Search DHCP and ARP data for the four MAC prefixes and the models named above, including in staff home networks used for remote work.
3. **Isolate unmanaged media devices** on their own VLAN or guest network with no route to business systems.
4. **Replace boxes that show indicators.** Neither source says a factory reset removes GreedyRat, and an infected upgrade channel could reinstall it.
5. **Buy from certified vendors.** Prefer Android TV devices certified by Google over no-name boxes with unknown firmware sources.
6. **For bandwidth-sharing platforms:** XLab and The Hacker News both recommend device-side abuse detection so payouts stop flowing to hijacked hardware.
7. **For ISPs and hosting providers:** XLab asks providers to shut down and preserve the C2, IP and cloud endpoints, and invites CERTs and police to contact it.

## What is still unknown?

- **The real size.** The 450,000 figure comes from one account. XLab says the total number of infections is unknown.
- **Who runs it.** XLab does not attribute GreedyRat to a named group or company.
- **The firmware vendor's role.** XLab cannot say whether the A95X F3 Air update server was hacked or the vendor is involved, and it did not reproduce that forum report.
- **Total income.** The 500,000 RMB a month figure is an estimate; the two sources describe it differently.
- **Whether control is really cut.** XLab says the operator can regain control through the firmware upgrade channel, and it lists a newer domain registered in October 2026.

## The bottom line

GreedyRat turns hundreds of thousands of cheap Android TV boxes into paid bandwidth nodes on legitimate sharing platforms, with the payouts going to an unnamed operator. The core domain is down, but the upgrade channel that installed it is not. Treat any no-name TV box on your network as untrusted, look for MQTT traffic and the published MAC prefixes, and replace devices that show signs of infection.

## Sources

- [QiAnXin XLab: GreedyRat, large-scale malicious resource monetisation through the abuse of legitimate commercial ecosystems, by Alex.Turing and Acey9 (30 November 2026, in Chinese)](https://blog.xlab.qianxin.com/greedyrat-large-scale-malicious-resource-monetization-through-the-abuse-of-legitimate-commercial-ecosystems/)
- [The Hacker News: GreedyRat Botnet Turns Hijacked Android TV Boxes Into Cash via Legitimate Bandwidth-Sharing Apps (30 November 2026)](https://thehackernews.com/2026/11/greedyrat-botnet-turns-hijacked-android.html)
- [QiAnXin XLab: Kimwolf Exposed, the massive Android botnet (17 December 2025)](https://blog.xlab.qianxin.com/kimwolf-botnet-en/)
- [The Hacker News: Google disrupts 1.3 million-device Android botnet (2 November 2026)](https://thehackernews.com/2026/11/google-disrupts-13-million-device.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
