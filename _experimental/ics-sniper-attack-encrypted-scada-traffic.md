---
title: "ICS-Sniper Attack: 4.7% of Packets, 15 Minutes Lost"
short_title: "ICS-Sniper Attack"
description: "The ICS-Sniper attack reads only VPN metadata, drops under 5% of packets and delayed a test water plant by 15 minutes. How it works and how to defend."
date: 2026-11-30
order: 145
image: /assets/images/experimental/ics-sniper-attack-encrypted-scada-traffic.png
image_alt: "ICS-Sniper attack dropping encrypted packets between a water plant and its cloud SCADA"
tags: [ICS-Sniper, ICS security, SCADA, encrypted traffic analysis, OT security, water sector security, NDSS 2027]
tldr:
  - "ICS-Sniper is a research attack from the University of British Columbia and Cornell, accepted at NDSS 2027, that disrupts cloud-connected industrial plants without breaking encryption or entering the plant network."
  - "From a compromised ISP router, it reads only the size, direction and timing of VPN packets, predicts when sub-processes are about to change state, and drops a small set of packets in those windows."
  - "On two water treatment testbeds it dropped 2.5% to 4.7% of a cycle's packets, delayed clean-water pumping by about 15 minutes and left a backwash valve open 9 minutes 11 seconds too long."
  - "None of eight ICS anomaly detectors produced both a network and a process alert during any attack. The authors' proposed fixes, traffic shaping and redundant paths, are still open problems."
faq:
  - q: "What is the ICS-Sniper attack?"
    a: "ICS-Sniper is a targeted blackhole attack on industrial control systems whose SCADA is hosted in the cloud. An attacker on the internet path analyses encrypted VPN traffic metadata to find critical time windows, then drops a few packets in those windows to break coordination between parts of the plant."
  - q: "Does ICS-Sniper break VPN encryption?"
    a: "No. The attack never decrypts, reads or injects payloads. It works only from packet sizes, direction and timing, which VPN encryption does not hide."
  - q: "Who created ICS-Sniper?"
    a: "Gargi Mitra, Chanyuan Liu, Pritam Dash, Elaine Yao, Alain Zhiyanov, Aastha Mehta and Karthik Pattabiraman, from the University of British Columbia and Cornell University. The paper will be presented at the NDSS Symposium in Seoul in March 2027."
  - q: "Has ICS-Sniper been used in a real attack?"
    a: "No real-world use has been reported. All results come from two laboratory testbeds modelled on the SWaT water treatment plant, and the authors state the real SWaT plant's control network is not connected to the internet."
  - q: "What does an attacker need to run ICS-Sniper?"
    a: "Covert, persistent control of an ISP or provider-edge router on the path between the plant and its cloud SCADA. The paper names rogue ISP insiders and nation-state actors with ISP-level access as the realistic attackers."
  - q: "Which industrial systems are vulnerable to ICS-Sniper?"
    a: "Batch-processing plants that send regular, periodic updates to a cloud-hosted SCADA over the internet, such as many water, wastewater and discrete manufacturing sites. Continuous-processing plants without clear operational and idle phases may not be vulnerable."
  - q: "Can intrusion detection systems detect ICS-Sniper?"
    a: "Not reliably in the paper's tests. Network detectors trigger on packets that arrive, so they miss silence; in two of five scenarios no detector alerted during the attack, and in none did network and process detectors both alert."
  - q: "How do you defend against ICS-Sniper?"
    a: "The authors propose traffic shaping to hide periodic patterns and routing OT traffic over redundant internet paths. Practical steps today include monitoring for missing expected messages, using diverse carriers and making local control logic fail safe when remote messages stop."
---

A water plant's VPN can be perfectly encrypted and still give away exactly when to strike. In a new paper accepted at NDSS 2027, researchers dropped under 5% of a plant's encrypted packets, never read a single payload, and delayed clean-water pumping by about 15 minutes.

In short: the ICS-Sniper attack is a targeted blackhole attack in which an adversary controlling an internet router between a plant and its cloud-hosted SCADA uses only packet sizes, direction and timing to predict critical moments, then drops a small number of packets to knock the plant's sub-processes out of sync. It has only been shown on laboratory testbeds, but no tested detector caught it cleanly.

* TOC
{:toc}

## What is the ICS-Sniper attack?

ICS-Sniper is a denial of service technique against industrial control systems (ICS) that host their Supervisory Control and Data Acquisition (SCADA) software in the cloud. SCADA is the central software that collects data from a plant's controllers and sends them coordination commands.

The attack was developed by Gargi Mitra, Chanyuan Liu, Pritam Dash, Elaine Yao, Alain Zhiyanov, Aastha Mehta and Karthik Pattabiraman at the University of British Columbia (UBC) and Cornell University. Their paper, "ICS-Sniper: A Targeted Blackhole Attack on Encrypted ICS Traffic", will be presented at the Network and Distributed System Security (NDSS) Symposium in Seoul on 22 to 26 March 2027.

A blackhole attack is one where a network device silently discards traffic it should forward. Classic blackholes drop everything and are easy to notice. ICS-Sniper's twist is selectivity: it drops only the few packets that matter, at the moments they matter.

### Why does it matter now?

Plants are moving SCADA off-site. The paper cites industry surveys showing a rise in cloud-hosted SCADA, with water and wastewater utilities in the USA, Canada, Mexico, Australia and New Zealand among early adopters. That move puts plant-to-SCADA messages on the public internet, protected by a VPN.

NIST and AWS guidance for internet-connected OT, as summarised in the paper, covers authentication, firewalls and intrusion detection, VPN encryption, and early detection of volumetric denial of service. ICS-Sniper is designed to slip between all four.

<figure>
  <img src="/assets/images/experimental/ics-sniper-attack-encrypted-scada-traffic-timeline.svg" alt="Timeline of the ICS-Sniper research from the 2023 preprint to NDSS 2027" width="1200" height="675" loading="lazy">
  <figcaption>The idea has been public since 2023, but the testbeds, code and NDSS acceptance landed in autumn 2026. Data: arXiv, UBC, GitHub API.</figcaption>
</figure>

## How does the ICS-Sniper attack work?

The attack rests on two properties of industrial traffic. First, each sub-process of a plant moves through a sequence of states, such as "pump on, valve open", and some transitions depend on messages from other sub-processes via the SCADA. Second, each gateway controller talks to the SCADA on a fixed, repeating schedule, so its traffic comes in periodic bursts whose shape changes when its state changes.

A programmable logic controller (PLC) is the industrial computer that runs a machine's control logic. In large plants, one gateway PLC per sub-process aggregates data and talks to the SCADA.

### Step 1: get on the path

The paper assumes an adversary with covert, persistent control of one or more ISP or provider-edge routers between the plant gateway and the cloud SCADA. From there it can observe packet headers, lengths and timing, record traffic and drop or delay packets. It cannot decrypt, read or inject payloads, or touch any device inside the plant.

The authors point to past compromises of ISP routers through zero-days, unpatched flaws, misconfiguration and leaked credentials. Router bugs that give root are not rare; see our breakdown of [the Juniper router name that runs as root](/experimental/juniper-session-smart-conductor-cve-2026-103406/) for a recent example.

### Step 2: find the plant's VPN flow

Next the attacker isolates the tunnel carrying OT traffic. The paper notes that site-to-SCADA tunnels are long-lived and dedicated, and that OpenVPN control messages produce recognisable packet-size sequences. The OT flow then stands out by its balanced two-way traffic, stable timing and periodic bursts.

### Step 3: profile a full operational cycle

Batch plants alternate between busy operating phases and idle phases, which makes cycle boundaries visible in the gaps between packets. ICS-Sniper records a whole cycle, strips retransmissions and keep-alive packets, and keeps a sequence of (packet size, direction, time) tuples.

### Step 4: find the superperiod

When several PLCs share one tunnel, their bursts interleave. The combined pattern still repeats, with a period equal to the least common multiple of the individual PLC periods. The authors call this the superperiod.

To find it through network noise, ICS-Sniper borrows phase folding, a technique from astronomy for spotting hidden periodic signals. It applies it to three features: overlap-region durations, gaps between packets, and recurring packet sizes.

### Step 5: rank the critical windows

The attacker splits the cycle into superperiods and compares each with the one before. If the packet count or the number of distinct packet sizes changes, a state transition probably happened there. Those superperiods are ranked as critical.

### Step 6: drop packets in a later cycle

In a following cycle, ICS-Sniper drops payload-carrying packets in the critical superperiod and the one before it. That is 20% of packets in the window for "unconnected" protocol variants, where most packets are handshakes, and 100% for "connected" variants. Because retransmissions are dropped too, the state change never arrives.

<figure>
  <img src="/assets/images/experimental/ics-sniper-attack-encrypted-scada-traffic-attack-chain.svg" alt="Six-stage ICS-Sniper attack chain from router compromise to targeted packet drops" width="1200" height="675" loading="lazy">
  <figcaption>Every stage after the router compromise uses only metadata the VPN leaves visible. Data: Mitra et al., NDSS 2027.</figcaption>
</figure>

## What did ICS-Sniper do to the test water plants?

The team built two testbeds modelled on the six-stage Secure Water Treatment (SWaT) plant at the Singapore University of Technology and Design. Both run the SCADA on an Amazon EC2 virtual machine, connected over an OpenVPN tunnel, with a third VM acting as the compromised router.

| Testbed | Controllers | Protocols | Operational cycle |
|---|---|---|---|
| S-SWaT | Software-simulated PLCs | Unconnected Modbus/TCP and EtherNet/IP | 4 hours |
| H-SWaT | Real Allen-Bradley Micro800 PLCs | Connected Modbus/TCP | 2 hours |

### How accurate was the profiling?

ICS-Sniper identified the superperiod with 100% accuracy in all seven configurations, including ones with 1% random packet loss and one doubled to 12 gateway PLCs. In 71% of cases its top-ranked window was the most critical one; in the rest, it was ranked second, so the attacker would need one more cycle.

### What physical impact did it cause?

- **Process delay attack, S-SWaT:** dropping payload packets for 14 minutes, 4.7% of the cycle's packets, stalled five critical state transitions and pushed back the start of clean-water pumping by about 15 minutes.
- **UF-depletion attack, S-SWaT:** dropping 4.1% of packets over about 14 minutes broke coordination between the ultrafiltration and backwash stages. A backwash valve stayed open 9 minutes 11 seconds after the pump stopped.
- **Process delay attack, H-SWaT:** a one-minute drop, 2.5% of packets, delayed clean-water distribution by 2 minutes and needed 3 extra minutes of operation to meet targets.

The authors estimate that a small plant pumping 100 gallons per minute would fall 3,000 gallons and 300 gallons short in the two process delay cases.

<figure>
  <img src="/assets/images/experimental/ics-sniper-attack-encrypted-scada-traffic-packets-dropped.svg" alt="Bar chart of the share of packets ICS-Sniper dropped in three test attacks" width="1200" height="675" loading="lazy">
  <figcaption>Each attack touched less than 5% of a cycle's traffic, far below what volumetric DoS detectors look for. Data: Mitra et al., NDSS 2027.</figcaption>
</figure>

## Why do ICS detectors miss ICS-Sniper?

The team tested eight anomaly detectors from the IPAL ensemble. The network-based ones were Kitsune and two inter-arrival-time detectors. The process-based ones were InvariantRules, PASAD, Histogram, MinMax and SteadyTime. All were trained on two clean cycles and tuned to minimise false alarms.

Across five attack scenarios:

- At least one detector alerted at some point in every scenario.
- No scenario produced alerts from both network and process detectors during the attack.
- In two of five scenarios, no detector alerted during the attack at all.
- In every scenario, the process degraded before both detector types had fired.

In the first scenario, Kitsune's first alert came 854.7 seconds after an 840-second attack began, so after it had ended. The paper's explanation is structural: network detectors are event-driven and fire when packets arrive. A silent link gives them nothing to evaluate.

Process detectors did better on H-SWaT, where one alerted 0.4 seconds in, because that testbed logs sensors every second instead of every 10. But a process alert alone cannot tell an operator whether the cause is the network, a PLC or a sensor.

<figure>
  <img src="/assets/images/experimental/ics-sniper-attack-encrypted-scada-traffic-results.svg" alt="Four headline ICS-Sniper results on the water treatment testbeds" width="1200" height="675" loading="lazy">
  <figcaption>Perfect profiling plus a short, targeted drop was enough to cause measurable process damage. Data: Mitra et al., NDSS 2027.</figcaption>
</figure>

## How is ICS-Sniper different from other ICS denial of service attacks?

The paper places ICS-Sniper among attacks by vantage point. Attackers inside the plant network can modify or drop sensor readings directly, as in Krotofil and colleagues' 2014 timing attacks on sensor signals. Outside attackers have so far relied on flooding or full blackholes.

| Attack type | Position | Volume of traffic touched | Main weakness for the attacker |
|---|---|---|---|
| Volumetric DoS | Anywhere on the internet | Very high | Caught by flood detection and cloud DDoS protection |
| Full blackhole | On-path router | All traffic | Liveness checks notice a dead link quickly |
| In-network data tampering | Inside the plant | Low | Requires breaching the ICS perimeter |
| ICS-Sniper | On-path router | Under 5% of a cycle | Needs a router on the path and a full profiling cycle |

The paper's appendix calculates that, for unconnected protocols, ICS-Sniper drops at least 80% fewer packets than a naive attacker who starts dropping at the start of the cycle. It also skips liveness-check packets, which do not match OT packet sizes.

The technique itself is borrowed. Encrypted traffic analysis has long been used to infer which websites a user visits or what an IoT device is doing. ICS-Sniper's contribution is applying it to multiplexed industrial traffic with no public interface to probe.

## Who is exposed to ICS-Sniper?

The paper scopes the attack to batch-processing plants that exchange regular, periodic updates with a cloud-hosted SCADA over the internet. That includes much of water and wastewater treatment and discrete manufacturing.

You are closer to the threat model if all of these are true:

1. Your SCADA, or a SCADA relay, runs in a cloud or remote data centre.
2. Gateway PLCs or RTUs reach it over a VPN across the public internet.
3. Messages follow a fixed polling schedule.
4. Sub-processes depend on remote messages to change state safely.

Plants whose SCADA stays on-site, or that run continuous processes without distinct operating and idle phases, sit outside what the paper tested. Small utilities that outsource SCADA hosting should ask their provider these questions directly; the [Booba ransomware water plant case](/experimental/booba-ransomware-water-plant/) showed how little visibility a utility can have into a third party's side of the network.

## How do you detect an ICS-Sniper style attack?

There is no published signature, and the paper does not map the technique to MITRE ATT&CK. Detection has to look for absence, not presence.

- **SCADA-side message accounting.** Each gateway PLC sends a known number of messages per period. Alert when expected requests or responses fail to arrive within the configured period, per PLC, not just when the link drops.
- **TCP retransmission bursts.** Modbus/TCP and EtherNet/IP rely on TCP retransmission. Clusters of retransmissions on the VPN tunnel during otherwise healthy link conditions deserve a look.
- **Correlated process and network data.** Join sensor-value anomalies with tunnel statistics. ICS-Sniper's footprint is a process deviation that coincides with brief, partial packet loss.
- **Path telemetry.** Track latency and loss along the carrier path with synthetic traffic that mimics real OT packet sizes and timing, since the attack ignores probes that do not look like OT payloads.

The authors stress that polling the link in step with PLC periods is itself a non-trivial research problem. Treat the above as compensating controls, not a solved detection.

## How do you mitigate ICS-Sniper?

1. **Make control logic fail safe on silence.** Engineering note, not from the paper: where a local action depends on a remote state, such as stopping a pump when a downstream valve closes, add a local interlock or a timeout that moves to a safe state when expected messages stop.
2. **Use redundant, diverse network paths.** The paper proposes routing OT traffic over several internet paths, citing source-routing architectures such as SCION. Two carriers make a single compromised router far less useful.
3. **Shorten polling periods and raise logging rates.** In the tests, detectors performed best with short PLC periods and one-second process logging.
4. **Patch and monitor the edge you own.** You cannot secure your ISP's routers, but you can secure your own customer-edge devices and VPN gateways.
5. **Evaluate traffic shaping carefully.** Padding packet sizes and smoothing timing would hide burst patterns, but the authors call a shaping design that keeps industrial timing intact an open challenge.
6. **Test with the published artifacts.** The team released attack code, testbed reproduction instructions and traffic traces. The GitHub repositories were created on 10 September 2026 and the attack code is MIT-licensed, so detection teams can reproduce the scenarios in a lab.

## What are the limits of ICS-Sniper?

It is not magic, and the paper is candid about the catch.

- **The router is the hard part.** Everything depends on covert, persistent control of an ISP or provider-edge router on the right path. That is a nation-state or rogue-insider capability.
- **Batch processes only.** The method needs distinct operating and idle phases. The authors list continuous-processing plants as future work.
- **It does not know what it breaks.** ICS-Sniper is process-unaware. It disrupts transitions it can see, which may or may not be the dangerous ones.
- **Some transitions are invisible.** Purely local transitions, simultaneous changes that leave metadata unchanged, and very large superperiods can all defeat it.
- **Lab results only.** The testbeds had no physical machinery. No contaminated water, damaged equipment or real outage was demonstrated.

## What is still unknown?

- **Power grid applicability.** UBC's announcement says the traffic analysis was tested on several protocols including a power-grid dataset. The paper's own text mentions the EPIC power-grid dataset only as an argument for generalisability, so the extent of that testing is unclear.
- **Real-world prevalence.** No source reports this technique being used outside the lab.
- **Vendor response.** No ICS or SCADA vendor statement on mitigations was found for this article.
- **Commercial detectors.** The eight detectors are academic. How commercial OT monitoring products fare is untested.

For how real attackers have used routers and VPN gear to reach industrial targets, see our coverage of [tanker attacks through FortiGate devices](/experimental/tanker-cyberattacks-fortigate-50-ships/) and the [Danfoss AK-SM 800A flaws in KEV](/experimental/danfoss-ak-sm-800a-vulnerabilities-kev/).

## The bottom line

ICS-Sniper shows that a VPN protects what industrial messages say but not when they are sent, and timing alone can be enough to stall a plant. The attack needs a router most adversaries will never own, yet the defensive gap it exposes is real: detectors that wait for bad packets cannot see packets that never arrive. Operators moving SCADA to the cloud should design for silence on the link, not only for floods.

## Sources

- [ICS-Sniper: A Targeted Blackhole Attack on Encrypted ICS Traffic (arXiv 2312.06140, v5, NDSS 2027)](https://arxiv.org/abs/2312.06140)
- [UBC Science: UBC researchers uncover new cyber threat to water and energy networks](https://science.ubc.ca/news/2026-11/ubc-researchers-uncover-new-cyber-threat-water-and-energy-networks)
- [The Brighter Side: Researchers discover a new cyber threat to water and energy networks](https://www.thebrighterside.news/post/researchers-discover-a-new-cyber-threat-to-water-and-energy-networks/)
- [ICS-Sniper project site](https://ics-sniper.github.io/ics-sec-website/)
- [ICS-Sniper GitHub organisation (repository data via GitHub API)](https://github.com/ICS-Sniper)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
