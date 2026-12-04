---
title: "Nokia Threat Intelligence Report 2026: 35 Telecom Attacks"
short_title: "Nokia Threat Report 2026"
description: "Nokia Threat Intelligence Report 2026 logs about 35 major telecom attacks and up to 32,000 DDoS events a month, with a median botnet attack of 60 seconds."
date: 2026-12-04
order: 267
image: /assets/images/experimental/nokia-threat-intelligence-report-2026-telecom-attacks.png
image_alt: "Nokia Threat Intelligence Report 2026 summary of telecom attacks, DDoS trends and survey results"
tags: [Nokia Threat Intelligence Report 2026, telecom security, DDoS, Salt Typhoon, ShinyHunters, residential proxies, threat intelligence]
tldr:
  - "Nokia published its 12th annual Threat Intelligence Report on 3 December 2026. It logs about 35 significant incidents against telecom operators and suppliers across five regions in 2026."
  - "Networks running Nokia Deepfield saw 24,000 to 32,000 DDoS events a month. The median attack a botnet orders lasts 60 seconds and about 98% end within five minutes, so speed of response now matters more than scrubbing capacity."
  - "In Nokia's survey of 104 telecom professionals, 96% were hit by ransomware, 95% by DDoS and 94% by phishing in the past year, and 58% needed a week or more to recover from their worst incident."
  - "The register names China-nexus groups such as Salt Typhoon, UNC3886 and UAT-8616 alongside extortion crews such as ShinyHunters, Qilin, Play and Akira, plus four 2026 Linux kernel root bugs that threaten telecom core systems."
faq:
  - q: "What is the Nokia Threat Intelligence Report 2026?"
    a: "It is the 12th annual telecom security report from Nokia, released on 3 December 2026. It combines data from Nokia's NetGuard and Deepfield products, managed security work, Bell Labs research, a survey of 104 telecom security professionals and 10 interviews held between June and August 2026."
  - q: "How many telecom cyberattacks did Nokia record in 2026?"
    a: "Nokia recorded approximately 35 significant incidents against telecom operators and suppliers across the Americas, Europe, Asia, Africa and Australia. Impacts ranged from nationwide service outages to theft of tens of millions of subscriber records."
  - q: "How many DDoS attacks do telecom networks see per month?"
    a: "Nokia observed 24,000 to 32,000 DDoS events a month on networks where its Deepfield product is deployed. Nokia notes that the number of deployments in its data grew from 10 to 31 since 2024, so part of the rise reflects wider coverage."
  - q: "How long does a typical DDoS attack last in 2026?"
    a: "The median attack duration ordered by botnet command servers was 60 seconds, and nearly 98% were ordered to finish within five minutes, based on 4.06 million intercepted attack commands. Most attacks are over before a human can read the alert."
  - q: "Which threat actors target telecom companies in 2026?"
    a: "Nokia lists China-nexus groups UNC3886, UAT-9244, Calypso (also called Red Lamassu) and Salt Typhoon for espionage, and criminal groups ShinyHunters, Qilin, Play and Akira for extortion and data theft. The use case section also covers LIMINAL PANDA and UAT-8616."
  - q: "What Linux vulnerabilities does the Nokia report warn about?"
    a: "It names four 2026 Linux kernel flaws that give local attackers root or root-only data: CopyFail (CVE-2026-31431), Dirty Frag (CVE-2026-43284 and CVE-2026-43500), CVE-2026-46300 in the XFRM ESP-in-TCP code, and CVE-2026-46333, a race that briefly exposes files such as /etc/shadow."
  - q: "Why are DDoS attacks coming from inside ISP networks?"
    a: "Compromised subscriber devices such as cheap TV boxes and routers launch attacks outward. In one access network Nokia studied, 95% of DDoS events were outbound attacks by the operator's own subscribers, and effectively none were mitigated."
  - q: "What should telecom operators do after reading the report?"
    a: "Nokia's priorities are automated DDoS mitigation at the network edge that covers outbound traffic, patching by exploitability rather than CVSS alone, removing phone-only identity resets at help desks, treating AI and CI/CD credentials as crown jewels, and starting a quantum-safe migration plan."
---

The biggest DDoS attacks against telecom networks stopped getting bigger in 2026, and that turned out to be bad news. Nokia now counts 24,000 to 32,000 attack events a month on the networks it watches, and the median attack a botnet orders is over in 60 seconds.

The Nokia Threat Intelligence Report 2026 is the 12th edition of Nokia's yearly study of attacks on telecom operators. Nokia published it on 3 December 2026 in Espoo, with a press release and a full report on its website, and Android Headlines covered it the next day. Its answer to "how bad was 2026 for telcos" is short: about 35 significant incidents across five regions, near-universal exposure to ransomware, DDoS and phishing, and recovery times that still run to weeks.

Below: what the report found, who it names, where its numbers need care and what to do next.

* TOC
{:toc}

## What is the Nokia Threat Intelligence Report 2026?

The Nokia Threat Intelligence Report 2026 is a 71-page telecom security study released on 3 December 2026. It mixes three kinds of evidence: telemetry from Nokia's NetGuard and Deepfield security products, case work from Nokia's managed security and consulting teams, and a survey of 104 telecom security and network professionals plus 10 in-depth interviews, run between June and August 2026.

Nokia frames the year around six findings: the network is a strategic target, AI speeds up attacks, DDoS is constant pressure, quantum-safe planning cannot wait, the readiness gap remains, and security must be built into the network.

<figure>
  <img src="/assets/images/experimental/nokia-threat-intelligence-report-2026-telecom-attacks-key-numbers.svg" alt="Four headline figures from Nokia's 2026 report on telecom incidents and DDoS attack volume and speed" width="1200" height="675" loading="lazy">
  <figcaption>Roughly 35 major incidents, up to 32,000 DDoS events a month and a 60-second median attack define Nokia's view of 2026. Data: Nokia Threat Intelligence Report 2026.</figcaption>
</figure>

### Why it matters now

Telecom networks carry banking, emergency calls and government services, so an outage at a carrier spreads far beyond its own customers. Nokia gives one example: in April 2026, a large DDoS attack on a European operator caused internet, banking and government outages in about 30 cities.

Vulnerability volume also exploded. From 1 January to 22 November 2026, the CVE Program published 102,479 records, 2.4 times the same period of 2025, while CISA's Known Exploited Vulnerabilities additions rose only 37%, to 306, according to Nokia.

## Who is attacking telecom operators in 2026?

Nokia describes two threat streams that now overlap inside the same networks. China-nexus state actors pursue long-term espionage and access, while criminal groups pursue extortion and mass data theft.

| Stream | Groups named by Nokia | Typical goal |
|---|---|---|
| Espionage | UNC3886, UAT-9244, Calypso (Red Lamassu), Salt Typhoon, plus UAT-8616 and LIMINAL PANDA in the case studies | Long-dwell access to routers, firewalls, SD-WAN and signalling |
| Organised crime | ShinyHunters, Qilin, Play, Akira, Everest, Coinbase Cartel, The Gentlemen | Extortion, leak-site pressure, subscriber data theft |
| DDoS ecosystem | More than two dozen competing botnets, including Mirai variants | Rentable floods and proxy bandwidth |

Salt Typhoon still appears in the 2026 register. Nokia's June entry describes continued covert access on carrier networks through living off the land techniques, edge exploitation and GRE or IPsec tunnels, with tooling named as GhostSpider, Demodex, SnappyBee and JumbledPath.

Living off the land (LOTL) means an intruder uses tools already on the system instead of dropping malware. In Nokia's 2026 survey, 64.4% of operators reported at least one LOTL attack in the past year.

### The 2026 attack register

The report's attack register lists dated incidents by region, attack type, actor and impact. A few entries show the range.

<figure>
  <img src="/assets/images/experimental/nokia-threat-intelligence-report-2026-telecom-attacks-incident-timeline.svg" alt="Timeline of six telecom incidents from January to October 2026 listed in Nokia's attack register" width="1200" height="675" loading="lazy">
  <figcaption>Extortion, help-desk social engineering, espionage and DDoS all hit telecom operators within the same year. Data: Nokia Threat Intelligence Report 2026.</figcaption>
</figure>

The chart shows six of them. Two are worth expanding: the June Salt Typhoon entry, covered above, and the February help-desk breach, covered below.

## How did the biggest 2026 telecom attacks work?

Nokia's use case section breaks five incidents into attack paths. Most entry points are ordinary.

### Help desk to CRM: the 6.5 million record breach

In case 04, an attacker posed as IT staff, persuaded a customer service employee at a European operator to log into a fake work portal, and took their credentials. With a valid single sign-on identity, the attacker reached the operator's Salesforce CRM and exported customer data in bulk.

Exposed data included names, addresses, dates of birth, IBANs and ID document metadata for more than 6.5 million people. The operator refused the ransom, the data was published, and the Dutch data protection authority opened investigations. Nokia's verdict is blunt: every operator with a customer service team, a SaaS CRM and phone-based MFA is in scope.

### Interconnect to signalling: LIMINAL PANDA

Case 01 covers LIMINAL PANDA, a signals intelligence actor that CrowdStrike named in November 2024. Instead of attacking an internet-facing system, it abused trusted links between operators, the GPRS roaming exchange (GRX) used for data roaming, to reach signalling systems in at least 13 operators, according to the CrowdStrike analysis Nokia cites.

Signalling is the control traffic that sets up calls, texts and roaming. Access to it can expose subscriber identity, call metadata, SMS content and location. Nokia's point is that IT-focused monitoring often misses activity that travels over legitimate interconnect paths, a theme we also saw in [SilentAir, an SS7 spying campaign in Taiwan](/experimental/silentair-ss7-telecom-espionage/).

### Edge devices: SD-WAN zero-days

Case 03 covers UAT-8616, a cyber espionage cluster tracked by Cisco Talos and independently found by the Australian Signals Directorate's ACSC, with activity traced back to at least 2023. Nokia notes an alleged China nexus based on infrastructure overlap. The group used two authentication bypass zero-days in Cisco Catalyst SD-WAN Controller and Manager, CVE-2026-20127 and CVE-2026-20182, both rated CVSS 10.0.

SD-WAN (software-defined wide area network) is the control layer that tells branch routers how to route traffic. According to Nokia, the attackers forced a software downgrade to re-expose an old flaw, CVE-2022-20775, used it to get root, restored the original version and then wiped log files to hide their tracks. Nokia advises treating any previously exposed box as suspect and hunting back to at least 2023.

### Linux kernel root bugs in the telecom core

Nokia calls Linux a systemic exposure because it runs telecom systems, container hosts and cloud-native network functions (CNFs), the software versions of core network boxes. It names four 2026 kernel flaws:

| Vulnerability | What it does, per Nokia |
|---|---|
| CopyFail (CVE-2026-31431) | Abuses the kernel crypto interface and splice() to corrupt setuid binaries in memory without touching files on disk, which evades file-integrity monitors |
| Dirty Frag (CVE-2026-43284, CVE-2026-43500) | Similar in-place page-cache corruption through the xfrm-ESP and RxRPC code, leading to root |
| CVE-2026-46300 | Unsafe in-place crypto in XFRM ESP-in-TCP lets a low-privileged user overwrite read-only files |
| CVE-2026-46333 | A race at process exit lets a local user briefly read root-only files such as /etc/shadow |

All four need a foothold first, which is why they matter after a phishing or edge-device compromise. We covered how CVE-2026-46300 reached network appliances in [Fragnesia on PAN-OS](/experimental/fragnesia-cve-2026-46300-pan-os-firewall-root/).

## What changed in DDoS attacks in 2026?

Nokia's DDoS data comes from its Deepfield Emergency Response Team. The headline is a paradox: records stopped growing, but everyday attacks multiplied.

- The largest attack seen in the first half of 2026 peaked at 8.5 Tbps, well below the 30 Tbps-class records set in October 2025.
- Attack events rose from 38,542 in the first quarter of 2025 to 83,981 in the first quarter of 2026.
- The median attack size is about 5 Gbps, which is still enough to knock out most targets.
- Botnet-sourced floods grew from 28% of events in January 2026 to 72% in June, while DNS reflection fell from 58% in early 2024 to single digits.

Nokia credits a March 2026 law enforcement action with removing the largest botnet controller. The result was fragmentation: 28 distinct botnets issued attack commands in the past year, fighting over a pool of infected devices that grows by about 48,000 a day.

### Why 60 seconds changes the defence

Nokia analysed 4.06 million attack commands intercepted from botnet servers. The median commanded duration was 60 seconds, and about 98% were set to end within five minutes. Waiting for an analyst to divert traffic to a distant scrubbing centre is too slow.

The October incident shows the point. An upstream scrubbing service absorbed most of each 1 Tbps wave, but the leftover traffic still overloaded the ISP's customer-facing routers. Adding automated filtering on the ISP's own edge routers cut router overload per wave from 5-10 minutes to about one minute, according to Nokia.

### The residential proxy economy

The report's most important structural finding is about money. Nokia says the residential proxy market has grown from about US$100 million a few years ago to an estimated US$2-3 billion, driven largely by AI companies scraping training data through home IP addresses that websites are less likely to block.

<figure>
  <img src="/assets/images/experimental/nokia-threat-intelligence-report-2026-telecom-attacks-proxy-to-ddos.svg" alt="Five-step flow from AI scraping demand to outbound DDoS traffic from subscriber devices" width="1200" height="675" loading="lazy">
  <figcaption>The same cheap device can earn money as a proxy exit and then be ordered to flood a target. Data: Nokia Deepfield ERT.</figcaption>
</figure>

A residential proxy is a home connection rented out so other people's traffic appears to come from it. Proxy software spreads through monetisation SDKs and preinstalled software on cheap devices, which are often rented as proxy exits before being used for DDoS. Nokia quotes a fresh US mobile address renting for about US$95 per two weeks. This is the same pattern we saw in the [GreedyRat botnet that rented out 450,000 TV boxes](/experimental/greedyrat-botnet-android-tv-box-bandwidth-sharing/).

The consequence lands on ISPs. In one access network Nokia studied, 95% of DDoS events were outbound attacks launched by the operator's own subscribers, and effectively none were mitigated.

## Who is affected, and how ready are operators?

Almost no operator escapes the common attack types. Recovery is the harder problem.

<figure>
  <img src="/assets/images/experimental/nokia-threat-intelligence-report-2026-telecom-attacks-survey-attack-types.svg" alt="Bar chart of the share of telecom operators hit by ransomware, DDoS, phishing, LOTL and supply-chain attacks" width="1200" height="675" loading="lazy">
  <figcaption>Ransomware, DDoS and phishing hit almost every operator surveyed; supply-chain breaches were rarer but among the costliest. Data: Nokia survey of 104 telecom professionals.</figcaption>
</figure>

- 58% needed a week or more to contain and recover from their most impactful incident, 22% took over two weeks, and fewer than one in five recovered within three days.
- Where costs were known, 83% of ransomware attacks and 75% of LOTL attacks cost US$500,000 or more, while only 6% of misconfiguration incidents crossed that mark.
- 49% named patch, configuration and firmware management for legacy and edge systems as their weakest control.
- Vendor and third-party risk (51%) and regulatory compliance (45%) now rank as bigger obstacles than talent shortages (28%).
- 73% are highly concerned about AI and quantum risks, but only 39% feel prepared.

## How does 2026 compare with Nokia's 2025 report?

Nokia's 11th report, released on 8 October 2025, already warned about stealthy intrusions and record DDoS. The comparison shows where things moved.

| Measure | 2025 report | 2026 report |
|---|---|---|
| Operators hit by LOTL attacks | 63% | 64.4% |
| DDoS peak picture | 5-10 Tbps peaks called the new normal | Records flat; 8.5 Tbps H1 peak, far more frequent smaller attacks |
| Short attacks | 78% of attacks ended within five minutes | About 98% of commanded attacks set to end within five minutes |
| Main espionage example | Salt Typhoon reaching lawful intercept systems | Salt Typhoon plus SD-WAN and Linux kernel exploitation |
| AI framing | Defenders prioritising AI analytics | AI systems themselves cited as a cause of incidents |

The short-attack figures are measured differently: 2025 counts observed attacks, 2026 counts durations ordered by botnet servers. Do not read 78% to 98% as like-for-like.

## How do you detect these telecom attacks?

The case studies point to signals defenders can act on today.

- **Help desk and identity logs:** alert on MFA resets approved by phone alone, new SSO sessions for customer service staff from unfamiliar devices, and bulk CRM exports.
- **Edge and SD-WAN appliances:** look for unexpected software downgrades, new SSH keys, NETCONF sessions on TCP port 830, unknown control-plane peers and log files truncated to a few bytes. Ship logs off the appliance in real time so they survive tampering.
- **Linux hosts and CNFs:** file-integrity monitoring will miss page-cache attacks like CopyFail, so watch process behaviour instead: unexpected setuid execution, use of AF_ALG sockets by unusual processes and sudden privilege changes in containers.
- **Network flow data:** measure outbound attack traffic from subscriber ranges, with per-minute granularity; hourly reports miss short floods.

The register maps the October DDoS waves to MITRE ATT&CK T1499 (Endpoint Denial of Service) and T1489 (Service Stop). Nokia publishes no indicator list; use the original advisories it cites.

## What should telecom defenders do first?

Nokia's recommendations, ordered here by how quickly they cut risk:

1. **Remove phone-only identity changes at the help desk.** Require out-of-band checks for MFA resets and FIDO2 keys for support and admin staff.
2. **Pull management planes off the internet.** Patch Cisco Catalyst SD-WAN to fixed releases, use jump hosts with MFA and rotate SD-WAN credentials, SSH keys and certificates on any box that was exposed.
3. **Patch by exploitability, not CVSS alone.** Put known-exploited and internet-facing flaws first, and use SBOM and VEX data to decide which Linux kernel bugs actually apply to your CNFs.
4. **Automate DDoS mitigation at your own edge, in both directions.** Sixty-second attacks end before manual workflows start; outbound filtering protects your network and everyone else's.
5. **Treat AI and CI/CD credentials as crown jewels.** Rotate cloud keys, Kubernetes tokens and model API keys after any supply-chain exposure.
6. **Start a quantum-safe roadmap.** Inventory where cryptography is used, identify data that must stay secret for years and build in crypto-agility.

## What the report does not tell you

It is a vendor document, with limits.

- **Coverage drives some trends.** Nokia notes that the number of Deepfield deployments in its data grew from 10 to 31, so part of the doubling in DDoS events reflects wider visibility, not only more attacks.
- **Peak figures are upper bounds.** Nokia says the same flow can be counted from more than one vantage point.
- **Small survey.** 104 respondents and 10 interviews give direction, not precise industry-wide rates.
- **Attribution is second-hand.** Many register entries rely on victim statements, leak-site claims and other vendors' reporting, and several actors and impacts are marked unknown or not disclosed.
- **AI claims are broad.** The report says AI systems caused incidents in 2026, citing publicly reported cases rather than new evidence. Examples include [Operation Snowball, a jailbroken AI agent that hacked a telecom](/experimental/operation-snowball-jailbroken-deepseek-agent-telecom/) and the [CyberStrikeAI ISP intrusion](/experimental/cyberstrikeai-isp-linux-intrusion-microsoft/).
- **Product context.** Several recommendations match products Nokia sells. The advice is sound but not neutral.

## The bottom line

Nokia's 2026 report shows telecom operators facing two pressures at once: patient state actors living inside edge devices, and a criminal economy that floods networks in 60-second bursts funded partly by proxy rentals. The weak points are not exotic. They are help desks that reset MFA over the phone, management interfaces on the internet and Linux hosts patched by severity score. Fix those, automate DDoS response at your own edge, and you remove most of the paths in the report.

## Sources

- [Nokia newsroom: Nokia study finds AI agents now instigating network attacks as threats broaden (3 December 2026)](https://www.nokia.com/newsroom/nokia-study-finds-ai-agents-now-instigating-network-attacks-as-threats-broaden/)
- [Nokia Threat Intelligence Report 2026 landing page and full report](https://www.nokia.com/cybersecurity/threat-intelligence-report/)
- [Android Headlines: Nokia says autonomous AI systems are now breaking into live networks alone (4 December 2026)](https://www.androidheadlines.com/2026/12/nokia-threat-intelligence-report-ai-telecom-attacks.html)
- [Nokia newsroom: 2025 Threat Intelligence Report press release (8 October 2025)](https://www.nokia.com/newsroom/critical-networks-face-stealthy-intrusions-record-breaking-ddos-attacks-and-rising-cryptographic-demands-according-to-nokia-study/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
