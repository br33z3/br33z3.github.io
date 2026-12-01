---
title: "SilentAir: SS7 Spies Inside Taiwan's Calls and 2FA Codes"
short_title: "SilentAir SS7 Espionage"
description: "SilentAir is a state-level actor that Enea found abusing SS7 and Diameter from inside Asian mobile operators to intercept Taiwan's calls, SMS and 2FA codes."
date: 2026-12-01
order: 194
image: /assets/images/experimental/silentair-ss7-telecom-espionage.png
image_alt: "SilentAir SS7 and Diameter espionage against mobile operators, as reported by Enea"
tags: [SilentAir, SS7 attacks, LIMINAL PANDA, GTPDoor, telecom security, SMS 2FA, threat intelligence]
tldr:
  - "Enea says SilentAir is a new state-level actor, assessed with high confidence, that sends SS7 and Diameter attacks from compromised nodes inside mobile operators in at least six Asian countries."
  - "Taiwan is the main target, including political and government figures. For some targets, two-factor codes arrived right after their calls and SMS were rerouted."
  - "Enea separately caught LIMINAL PANDA's GTPDoor implant at several operators from Q1 2026, and found a new version that hides in GTP-U user traffic."
  - "Any link between SilentAir and China, or between SilentAir and LIMINAL PANDA, is rated low confidence or unconfirmed. Enea could not analyse SilentAir's malware."
faq:
  - q: "What is SilentAir?"
    a: "SilentAir is the name the telecom security firm Enea gave in November 2026 to a newly identified espionage actor. It abuses SS7 and Diameter signalling from compromised nodes inside mobile operators to track, harvest data on and intercept the calls and SMS of chosen subscribers."
  - q: "Who is behind SilentAir?"
    a: "Enea assesses with high confidence that SilentAir is a state-level actor rather than a commercial surveillance company. It assesses only with low confidence that the group aligns with China-nexus operations, and calls that a lead rather than a verdict."
  - q: "Is SilentAir the same as LIMINAL PANDA?"
    a: "Enea says a link is possible but unconfirmed. The two overlap in time and in some operators, but SilentAir behaves differently from LIMINAL PANDA's known SCTPE tool and keeps tighter operational security, so Enea treats them as separate actors."
  - q: "Who did SilentAir target?"
    a: "Enea says Taiwan is the primary target, including political and government VIPs. Attacks came from nodes in at least six Asian countries and reached subscribers in about a dozen more countries and territories. Chinese networks and subscribers were not targeted."
  - q: "Can SilentAir intercept SMS two-factor codes?"
    a: "Enea saw two-factor codes arrive for some targets immediately after their SMS was rerouted to attacker-controlled nodes, which suggests account takeover attempts. Enea also says it found no confirmed account takeover."
  - q: "What is GTPDoor?"
    a: "GTPDoor is a Unix backdoor tied to LIMINAL PANDA that receives hidden commands inside GTP traffic between mobile operators. Enea found a third version that uses GTP-U user-plane packets and libpcap, which makes it harder to spot with standard tools."
  - q: "How can mobile operators detect SS7 and Diameter abuse like SilentAir?"
    a: "Enea recommends signalling firewalls for SS7, Diameter, GTP-C and GTP-U that share data with each other, monitoring internal signalling as well as roaming traffic, and treating the IPX roaming exchange as untrusted."
  - q: "Should I stop using SMS for two-factor authentication?"
    a: "For high-value accounts, yes where you can. SilentAir shows that a capable actor can reroute SMS inside the phone network without touching the handset, so app-based codes or passkeys remove that path."
---

Somewhere inside mobile operators in at least six Asian countries, a state-level actor has been quietly re-registering Taiwanese phones to network nodes it controls. When it does, their calls and text messages flow to the attacker, and for some targets the next thing to arrive was a two-factor login code.

In short: SilentAir is a newly named espionage group that, according to telecom security firm Enea, abuses the SS7 and Diameter signalling protocols from compromised equipment inside mobile operators to locate, profile and intercept chosen subscribers, with Taiwan as its main target. Enea rates it a state-level actor with high confidence and any China link with only low confidence.

* TOC
{:toc}

## What is SilentAir?

SilentAir is the name Enea gave to an actor it describes as newly identified, in a report published on 11 November 2026 and updated a day later. Enea assesses with high confidence that it is a new state-level actor and not a commercial surveillance company.

The group does not attack phones. It attacks the signalling layer that mobile networks use to talk to each other. Enea says SilentAir generates SS7 and Diameter attacks and injects them into the roaming exchange from network nodes it has compromised inside infected operators.

Enea first observed its activity in early 2025, and follow-up work found signs of earlier activity. The attacks are sporadic and targeted: bursts that range from a handful of subscribers to several thousand over a month, then months of silence.

### The protocols in plain words

**SS7** (Signalling System No. 7) is the signalling protocol 2G and 3G networks use to route calls and texts and to track where a subscriber is roaming. **Diameter** does the same job for 4G LTE. **GTP** (GPRS Tunnelling Protocol) carries mobile data sessions; GTP-C is its control half and GTP-U carries user traffic.

**IPX** is the private exchange that operators use to pass roaming traffic between each other. A **Global Title** is the address of a network node on SS7. Enea notes that SS7 abuse became public in 2014, and that attacks later moved to Diameter and GTP.

## How does SilentAir intercept calls and SMS?

SilentAir sends a malicious UpdateLocation message, Enea says. That message tells a subscriber's home network that the phone is now registered with a node the attacker controls, so later calls and SMS are routed to the attacker's Global Titles.

<figure>
  <img src="/assets/images/experimental/silentair-ss7-telecom-espionage-interception-chain.svg" alt="Five-stage flow showing how SilentAir reroutes a subscriber's calls and SMS through SS7 signalling" width="1200" height="675" loading="lazy">
  <figcaption>SilentAir turns one forged location update into a stream of the target's calls and texts. Data: Enea.</figcaption>
</figure>

Enea lists four command types: location tracking, information harvesting, call interception and SMS interception. When later messages for an intercepted subscriber arrived at the attacker's nodes, Enea saw three outcomes: the attacker ignored them, aborted them, or acknowledged them.

### Why it is hard to spot

SilentAir reuses Global Titles that resemble legitimate operator nodes. It also answers the transactions it starts correctly. Enea contrasts this with HiddenArt, an actor it describes as Russian-linked, which does not behave like a real network node.

### The midnight silent SMS

A **silent SMS** is a text message the phone receives but does not show to its user. Enea says most of SilentAir's silent SMS go to Taiwanese subscribers around midnight, sent through intermediary SMS centres with spam-like text.

Enea believes these are checks that interception is still working, since phones are least likely to re-register with the real network at that hour. It presents this as a belief, not a confirmed purpose.

## Why does the attack mix matter?

The mix of message types is the clearest sign SilentAir is not a typical surveillance vendor. Enea compared SilentAir's traffic with that of a surveillance company it tracks, and the profiles look almost opposite.

| Activity | SilentAir | Surveillance company |
|---|---|---|
| Interception | 18.30% | 2.07% |
| Information harvesting | 7.21% | 61.89% |
| Location tracking | 0.22% | 30.90% |
| Other | 74.27% | 5.13% |

<figure>
  <img src="/assets/images/experimental/silentair-ss7-telecom-espionage-attack-mix.svg" alt="Bar chart comparing interception, harvesting and location tracking shares for SilentAir and a surveillance vendor" width="1200" height="675" loading="lazy">
  <figcaption>SilentAir intercepts nearly nine times as often as a commercial surveillance vendor and barely tracks location. Data: Enea.</figcaption>
</figure>

A commercial surveillance vendor mostly asks where a phone is. SilentAir mostly takes the traffic itself. Interception is noisier and riskier, which fits an actor that wants content, such as messages and one-time codes, from a small set of people.

## Who did SilentAir target?

Taiwan is the primary target, Enea says, including political figures and government officials. Attacks came from nodes in at least six Asian countries and reached subscribers in about a dozen more countries and territories.

Enea expects the real footprint to be larger, potentially dozens of countries and mobile operators. Chinese networks and subscribers were not targeted.

### The 2FA signal

For some targets, two-factor authentication codes arrived immediately after interception began. Enea reads this as a sign of attempts to take over other accounts, such as email or messaging. It also says it has no confirmed account takeovers, so the real impact is unknown.

### Can an individual check whether they were affected?

Not from the handset. The attack happens between operators, not on the device. Only the operator's signalling logs can show a forged location update. People in Enea's target profile should assume SMS is not private.

## What is LIMINAL PANDA, and how is it connected?

LIMINAL PANDA is a separate, better-known actor that CrowdStrike named in November 2024. CrowdStrike assessed with low confidence that it aligns with China-nexus operations, and Brandefense assessed with moderate confidence that parts of it operate for a regional bureau of China's Ministry of State Security, as Enea summarises.

Its signature tool is **GTPDoor**, a Unix backdoor that takes hidden commands inside GTP-C traffic. The researcher HaxRob first described two versions in February 2024, and Palo Alto Networks tied it to a cluster it calls CL-STA-0969, which largely overlaps LIMINAL PANDA.

<figure>
  <img src="/assets/images/experimental/silentair-ss7-telecom-espionage-timeline.svg" alt="Timeline from the first GTPDoor analysis in 2024 to Enea's SilentAir report in November 2026" width="1200" height="675" loading="lazy">
  <figcaption>Public reporting on telecom-core espionage built up over almost three years before SilentAir was named. Data: Enea, Security Affairs.</figcaption>
</figure>

### What Enea saw of GTPDoor in 2026

Enea's GTP firewall caught GTPDoor and related activity at several customer operators from Q1 2026 onwards and blocked it. POST Luxembourg had reported GTPDoor on GTP-C in July 2026, the first public report of that.

The commands Enea saw start and stop exfiltration tunnels, move to other machines, launch SSH, check that the malware is healthy, and delete files or change timestamps. Tunnels usually ran from one infected operator back to a node in another infected operator.

Exactly half of the GTP-U tunnels lasted under 21 minutes, and a very small number ran 24 hours or more. Enea did not see the daily scheduled script CrowdStrike had described.

### GTPDoor version 3

Enea found a third version on VirusTotal that receives commands in GTP-U, the user-data plane, instead of GTP-C. It captures packets with libpcap, keeps the same XOR key as earlier versions, and drops the access-control feature of version 2. Enea believes it is a backup channel.

This matters because GTP-U is also used in 5G and carries huge volumes of ordinary subscriber traffic. A command hidden there is a needle in a very large haystack.

<figure>
  <img src="/assets/images/experimental/silentair-ss7-telecom-espionage-scale.svg" alt="Four headline figures on SilentAir and LIMINAL PANDA activity inside mobile operators" width="1200" height="675" loading="lazy">
  <figcaption>Enea counts 5 to 10 operators infected by LIMINAL PANDA and SilentAir sources in at least six countries. Data: Enea.</figcaption>
</figure>

### Is SilentAir the same group?

Enea says links between the two are possible but unconfirmed. For a link: they overlap in time and in the same operators, their targeting matches, and LIMINAL PANDA's SCTPE tool can send SS7 and Diameter traffic. Against: SilentAir answers transactions SCTPE cannot handle, keeps better operational security, and works slightly different hours.

Enea treats two China-nexus actors sharing access, or two actors breaking into the same operators, as equally possible.

## How does SilentAir compare with other telecom threats?

SilentAir is not the first actor to abuse signalling, but it combines inside access with active interception. The table compares it with the actors Enea discusses.

| | SilentAir | LIMINAL PANDA | Surveillance vendor | HiddenArt |
|---|---|---|---|---|
| Channels named by Enea | SS7, Diameter | GTP-C, GTP-U, SSH | Signalling | Signalling |
| Main activity | Interception | Covert tunnels, lateral movement | Harvesting, location | Not detailed |
| Where it attacks from | Compromised operator nodes | Implants in operators | Not detailed | Not detailed |
| Answers its own transactions | Yes | Not stated | Not stated | No |
| Attribution | State-level (high); China (low) | China-nexus (low, CrowdStrike) | Commercial | Russian-linked |

For broader context on China-linked espionage tooling, see our analysis of [CopperDragon's shared malware supplier](/experimental/copperdragon-sparrow-framework-china-espionage/) and of [WeaveLotus breaking into Southeast Asian governments](/experimental/weavelotus-redops-espionage-southeast-asia/).

## How do you detect SS7 and Diameter abuse like SilentAir?

Detection belongs to mobile operators and their signalling security teams, because the attack is invisible from the handset. Enea's core point is that operators need coordinated visibility across roaming protocols and internal systems, not one firewall per protocol.

### Signalling signals to watch

- **Location updates that do not make sense.** An UpdateLocation that moves a home subscriber to a foreign node with no plausible travel, especially for VIP numbers.
- **Global Titles that look almost right.** Addresses close to a legitimate partner's range but not on the operator's allow list.
- **Silent SMS bursts at night.** Repeated hidden SMS to the same subscribers around midnight local time, through unusual intermediary SMS centres.
- **Traffic from your own nodes.** SilentAir sends attacks from inside infected operators, so outbound signalling from your own network is as important as inbound.

### Host and GTP signals

- **GTP-C or GTP-U packets that carry commands**, especially to or from nodes that face the IPX.
- **Processes using libpcap on core network hosts** where packet capture is not expected. GTPDoor version 3 relies on it to stay out of netstat and lsof output.
- **Unexpected SSH sessions and timestamp changes** on core nodes, which match the GTPDoor commands Enea observed.

Enea does not map its findings to MITRE ATT&CK or FiGHT. It publishes hashes for a GTPDoor version 3 sample and an SCTPE sample; use the [original report](https://www.enea.com/insights/the-enemy-within-tracking-liminal-panda-and-silentair-through-mobile-networks/) for those rather than a copy.

## How do operators and organisations defend against it?

Enea's recommendations, in priority order for an operator:

1. **Deploy GTP-C and GTP-U security**, not only SS7 and Diameter firewalls, and make all of them share data so a single actor can be followed across protocols.
2. **Treat the IPX as untrusted.** Enea is blunt that roaming partners can be compromised, and access to one operator can open a path to others.
3. **Monitor internal signalling**, where tools such as SIGTRANslator and Cordscan have gone unnoticed in the past.
4. **Go beyond industry-baseline signalling checks**, since SilentAir behaves like a valid node and passes simple screening.
5. **Join telecom security to IT security**, so a backdoor on a Linux core server and a forged location update are seen as one incident.
6. **Keep control of outsourced core networks.** Enea notes managed services can slow investigations.

For organisations whose staff use mobile phones, the practical step is to stop relying on SMS for sensitive logins. Move high-value accounts to app-based codes or, better, passkeys. Our piece on [DOM mirroring phishing](/experimental/dom-mirroring-phishing-domdiffer-aitm/) explains why enforced passkeys hold up where other second factors do not.

## What is still unknown about SilentAir?

The report leaves several important gaps, and Enea is open about most of them:

- **The malware.** Enea could not analyse SilentAir's binary because of the group's operational security.
- **Who it is.** The China link rests on Taiwan focus, no targeting of Chinese networks, and a UTC+8 working pattern with pauses around Chinese holidays. Enea rates that low confidence.
- **The impact.** Two-factor codes arrived after interception, but no account takeover is confirmed.
- **The scale.** Six countries is a minimum. Enea expects dozens of operators but lacks visibility into many networks.
- **Whether it is over.** Coverage says both groups have been stopped for now, but Enea warns the conditions that allowed the activity remain.

## The bottom line

SilentAir shows that phone-network espionage no longer needs leased SS7 access: a state-level actor can operate from inside the operators themselves and look like a legitimate node. For operators, that means one view across SS7, Diameter and GTP, and treating roaming partners as untrusted. For everyone else, it is one more reason to retire SMS as a second factor for anything that matters.

## Sources

- [Enea: The Enemy Within. Tracking LIMINAL PANDA and SilentAir through Mobile Networks](https://www.enea.com/insights/the-enemy-within-tracking-liminal-panda-and-silentair-through-mobile-networks/)
- [Security Affairs: SilentAir and LIMINAL PANDA Target Telecom Networks to Spy on Subscribers](https://securityaffairs.com/203099/apt/silentair-and-liminal-panda-target-telecom-networks-to-spy-on-subscribers.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
