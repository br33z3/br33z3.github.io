---
title: "Tanker Cyberattacks: Up to 50 Ships Hacked via FortiGate"
short_title: "Tanker Cyberattacks"
description: "Tanker cyberattacks: US officials believe up to 50 ships carrying oil, gas and chemicals were hacked through Fortinet FortiGate devices. What is confirmed."
date: 2026-11-29
order: 104
image: /assets/images/experimental/tanker-cyberattacks-fortigate-50-ships.png
image_alt: "Tanker cyberattacks through FortiGate firewalls on up to 50 commercial ships"
tags: [tanker cyberattacks, maritime cybersecurity, Fortinet FortiGate, OT security, US Coast Guard, incident response, Iran]
tldr:
  - "US officials believe up to 50 commercial ships carrying oil, liquefied gas and chemicals were hacked in recent weeks, the Wall Street Journal reported on 23 November 2026. The figure is an unofficial estimate."
  - "A US official told NPR the attackers used known vulnerabilities in Fortinet FortiGate devices, then pivoted from ship IT networks into operational technology. No manipulation of propulsion or steering has been shown."
  - "Only two compromised vessels are confirmed on the record: the FBI and Coast Guard boarded them in the Gulf in August. Coast Guard teams have met at least four more ships approaching US ports."
  - "Iran is the main suspect in press reports, but a Trump administration official told the WSJ there is no evidence of Iranian involvement. No government has publicly attributed the attacks."
faq:
  - q: "How many ships were hacked in the 2026 tanker cyberattacks?"
    a: "As many as 50, according to US officials quoted by the Wall Street Journal and NPR. That number is an intelligence estimate, not a confirmed count. Only two compromised vessels, boarded by the FBI and Coast Guard in August 2026, are confirmed on the record."
  - q: "How did hackers get into the ships?"
    a: "A US official told NPR the attackers used known vulnerabilities in Fortinet FortiGate devices, the firewalls and VPN gateways common on ships. A September 2026 Coast Guard and FBI alert also lists compromised credentials and brute force as entry methods."
  - q: "Is Iran behind the tanker cyberattacks?"
    a: "Iran is the primary suspect according to the Wall Street Journal, and Russia is also being considered. A Trump administration official told the paper the US has found no evidence of Iranian involvement, and no government has publicly attributed the attacks."
  - q: "Could hackers take control of a tanker's engines or steering?"
    a: "A US official told NPR the attackers could have affected propulsion, steering, navigation and cargo systems, but gave no example of that happening. The FBI and Coast Guard say there are no reports of operational disruption, and ships keep manual overrides."
  - q: "Which FortiGate vulnerability was used against the ships?"
    a: "No official source has named a single CVE for the ship intrusions. IT-Connect reports that the September alert cites CVE-2026-24858 and CVE-2025-25252, and links the issue to the FortiBleed credential leak. That link to specific vessels is unconfirmed."
  - q: "What is the Coast Guard Maritime Cyber Alert about FortiGate?"
    a: "It is a joint Coast Guard Cyber Command and FBI alert issued on 4 September 2026, numbered 02-26, warning that nation-state actors were exploiting FortiGate devices used aboard ships and at maritime facilities."
  - q: "What should ship operators do now?"
    a: "Patch every FortiGate device, reset VPN and admin credentials, end active sessions, remove management interfaces from the internet, enforce MFA, review firewall and VPN logs, replace unsupported equipment and confirm that IT and OT networks are separated."
  - q: "Was the VL Prosperity tanker hacked?"
    a: "The Cloud Security Alliance reports that the manager of the VL Prosperity confirmed a US boarding, and that the ship reportedly lost communications for over 30 hours in August. Iranian state media claims that hackers took over its systems are unverified."
---

US officials now believe as many as 50 commercial ships, many carrying oil, liquefied gas and chemicals, were hacked in recent weeks. One of them was an LNG carrier, a ship where cargo temperature is a safety system. The way in, according to a US official, was not a clever exploit but a known weakness in a firewall found on thousands of ships.

In short: the 2026 tanker cyberattacks are a wave of intrusions into merchant ships through Fortinet FortiGate firewalls and VPN gateways, first reported by the Wall Street Journal on 23 November 2026. Only two compromised ships are confirmed on the record, Iran is a suspect but not publicly blamed, and no ship is known to have lost control of its engines or steering.

This article explains what is known about the tanker cyberattacks, how the reported attack path works, who is exposed, how to detect it and what ship operators should do first.

* TOC
{:toc}

## What happened in the tanker cyberattacks?

The Wall Street Journal reported on Monday 23 November that as many as 50 ships carrying oil, liquefied petroleum, chemical products and other hazardous cargoes are believed to have been attacked. It cited US officials and others familiar with the matter. The ships were sailing in Asian and European waters, according to the Journal as relayed by IT-Connect.

NPR confirmed the core of the story the next day. Its reporter spoke to a US official not authorised to speak on the record, a former military cyber operator and an industry executive briefed on the attacks. The official said the government has intelligence suggesting up to 50 vessels were recently compromised.

### Is the number 50 confirmed?

No. The Cloud Security Alliance (CSA) calls it an unofficial intelligence estimate from an unnamed official. The US official told NPR they would not say how the government knows the extent of the breaches.

What is on the record is smaller. In a statement to NPR, the FBI and Coast Guard confirmed that they sent a specialised team to board two foreign commercial vessels heading for US ports in August. Both agencies also said there are no current reports of operational disruptions, vessel instability, danger to crews or environmental impact.

<figure>
  <img src="/assets/images/experimental/tanker-cyberattacks-fortigate-50-ships-key-numbers.svg" alt="Four figures separating confirmed boardings from the estimated 50 hacked ships" width="1200" height="675" loading="lazy">
  <figcaption>Two boardings are confirmed; the figure of 50 ships is an estimate from unnamed officials. Data: WSJ via Yahoo, NPR, Maritime Executive, CSA.</figcaption>
</figure>

### What did the attacks look like on board?

Mostly like IT trouble. The US official told NPR that crews on some ships noticed email disruptions or could not log in to their accounts. In at least one case there was an extended communications blackout.

On other ships nobody noticed at all. Officials told the Journal that some crews were unaware their vessel had been compromised. Some ships received warnings and bomb threats, according to people familiar with the matter quoted in the same report, and posts about the attacks appeared on Iranian and Russian websites and Telegram channels.

## Background: why ships are now a target

Ships used to be islands. Today a tanker carries business PCs, crew Wi-Fi, satellite and cellular links, and an operational technology (OT) network. OT is the set of computers and controllers that run physical processes, here the engines, steering, navigation and cargo handling.

"It's a totally new paradigm that these tankers are networked in this way," the US official told NPR. A former Navy official told the same outlet that the government had tracked the possibility of exploiting OT on naval and merchant ships for a long time.

### The August boardings

The Maritime Executive reports that on 21 August 2026 a multi-agency team boarded the first of two inbound foreign-flagged vessels after indications that their networks had been compromised. A second team boarded the other vessel three days later. The teams included a Coast Guard Cyber Protection Team and the FBI Cyber Action Team.

The CSA names one ship as the VL Prosperity, a Liberian-flagged crude carrier bound for Galveston, and says its manager confirmed the boarding. The vessel reportedly lost communications for more than 30 hours after an intrusion near the Strait of Gibraltar in early August. Iranian state media claimed attackers took over its propulsion, navigation and cargo systems; the CSA calls that unverified and notes that satellite navigation interference could explain part of the outage.

### The September alert

On 4 September 2026, Coast Guard Cyber Command and the FBI issued a joint Maritime Cyber Alert, numbered 02-26. According to the Maritime Executive, it said they had observed nation-state threat actors exploiting vulnerabilities in Fortinet FortiGate devices on ships and at maritime facilities.

NPR quotes the bulletin warning that threat actors "routinely scan for specific, unpatched vulnerabilities to gain a foothold".

<figure>
  <img src="/assets/images/experimental/tanker-cyberattacks-fortigate-50-ships-timeline.svg" alt="Timeline of the tanker cyberattacks from the August boardings to the November reports" width="1200" height="675" loading="lazy">
  <figcaption>The warning came in September; the scale became public only in late November. Data: Maritime Executive, IT-Connect, WSJ via Yahoo, NPR.</figcaption>
</figure>

## How did the hackers get in? The FortiGate attack path

FortiGate is Fortinet's line of firewalls, which on a ship often double as the VPN gateway that lets shore staff and vendors connect remotely. A VPN gateway is the device that terminates encrypted remote-access connections into a network. Because it faces the internet and holds the keys to the inside, it is the most valuable box on the network edge.

The US official told NPR the attackers used known FortiGate vulnerabilities, then pivoted from the ships' IT systems into their OT network. "These are not sophisticated attacks," the official said, adding that basic cyber hygiene could have mitigated them.

### Step by step, at a conceptual level

The sources describe the chain in broad terms only. Put together, it looks like this:

1. Find an exposed FortiGate device on a ship's satellite or cellular link.
2. Get in with a known vulnerability, leaked credentials or brute force, the three methods the September alert lists according to the Maritime Executive.
3. Move laterally through the ship's IT network, escalate privileges and set up persistence.
4. Cross into the OT network where IT and OT are not properly separated.
5. Use that position to disrupt communications, or to threaten the crew and the shipping company.

<figure>
  <img src="/assets/images/experimental/tanker-cyberattacks-fortigate-50-ships-attack-path.svg" alt="Six-step flow from an exposed FortiGate device to the operational technology network of a tanker" width="1200" height="675" loading="lazy">
  <figcaption>The reported path runs through ordinary IT weaknesses before it reaches the ship's control systems. Data: US official via NPR; Coast Guard and FBI alert via Maritime Executive.</figcaption>
</figure>

### Which FortiGate flaw was used?

No official source has named one. IT-Connect reports that the September alert cites two flaws: CVE-2026-24858, an authentication bypass through FortiCloud single sign-on, and CVE-2025-25252, which lets a captured SSL VPN session be replayed through SAML. The Journal, as relayed by Yahoo, speaks of a single vulnerability in Fortinet routers.

The alert also points to FortiBleed, a leak of VPN credentials. Citing CISA, it says credentials tied to about 74,000 Fortinet firewalls and VPN gateways were compromised and leaked, according to the Maritime Executive. The CSA dates the CISA bulletin to 18 June 2026. The CSA stresses that no public source confirms FortiBleed credentials were the entry point on any specific ship.

### Could they have steered the ship?

The official told NPR the attackers could have affected systems that control propulsion, steering, navigation and cargo management, but shared no example of that happening. Maritime analyst Lars Jensen told the Journal that hacking a ship into a bridge is a Hollywood scenario, because vessels have manual overrides. He added that attackers could still disable parts of a ship's systems, issue threats or demand ransom.

## Who is behind the tanker cyberattacks?

Nobody has said so publicly. The Journal reports that Iran is a primary suspect and that US authorities are also considering Russia. In the same report, a Trump administration official said the US has not found any evidence indicating Iranian involvement.

NPR frames the investigation as potentially linked to Iran during the ongoing war with the United States, and notes that experts and officials have blamed Iranian hackers for August attacks on US water systems and on refrigeration systems. Iran and Russia did not respond to the Journal. Fortinet did not respond, the FBI declined to comment and the Coast Guard declined to discuss specific attacks.

This article does not assign responsibility. Treat any attribution you read as unconfirmed until a government or vendor publishes evidence.

## Who is affected and how to check your exposure

Any ship or port facility that runs an internet-reachable FortiGate is in scope, and the Journal's sources say Fortinet devices are widely used across the maritime industry. Tankers carrying oil, gas and chemicals are the reported targets, but the weakness is not specific to tankers.

### Questions to answer this week

- Which vessels in your fleet run FortiGate, on which FortiOS version, and who patches them: you, the ship manager or an IT vendor?
- Is the management interface or SSL VPN reachable from the internet over the satellite or cellular link?
- Were any of your devices' credentials in the FortiBleed leak, and have they been reset since June?
- Can a machine on the business or crew network reach anything on the engine, cargo or navigation networks?

### The wider trend

Coast Guard Cyber Command's own figures, reported by the Maritime Executive, show OT was involved in 62% of its 2025 cyber missions, up from 46%. Phishing gave initial access in 53% of its assessment attempts. CyberOwl, a DNV company, says remote-access malware is over 60% of what it detects aboard ships, and it has found up to 20 unexpected connected devices on one vessel.

<figure>
  <img src="/assets/images/experimental/tanker-cyberattacks-fortigate-50-ships-maritime-trends.svg" alt="Bar chart of Coast Guard and CyberOwl figures on OT involvement and remote-access malware on ships" width="1200" height="675" loading="lazy">
  <figcaption>OT is now part of most Coast Guard cyber missions, and remote-access malware dominates what is found aboard. Data: Coast Guard Cyber Command, CyberOwl, via Maritime Executive.</figcaption>
</figure>

## How do you detect a FortiGate compromise on a ship?

Start at the firewall, because that is where every source places the entry. The September alert, as summarised by the Maritime Executive, tells operators to inspect firewall and VPN logs.

### Log sources and behaviours to check

- **FortiGate admin and VPN logs:** logins from unfamiliar countries or hosting providers, logins at odd hours for the vessel's time zone, and successful logins after bursts of failures (brute force).
- **New or changed admin accounts:** the CSA advises removing unknown accounts and treating any device with unexpected admin logins as compromised.
- **SSO and SAML activity:** given the two CVEs IT-Connect cites, look for FortiCloud SSO logins you did not configure and SSL VPN sessions reused from a new address.
- **East-west traffic:** connections from the business or crew network into engine-room, cargo or navigation systems. CyberOwl reports dual-homed engine-room PCs, meaning machines with one network card on each side, as a common segmentation gap.
- **Crew reports:** email failures, account lockouts and unexplained satellite outages were the first signs on some ships, according to NPR. Make sure crews know to report them.

### ATT&CK mapping

None of the sources publish MITRE ATT&CK IDs. Based only on the behaviours they describe, our own mapping is: Exploit Public-Facing Application (T1190), External Remote Services (T1133), Valid Accounts (T1078), Brute Force (T1110), and for the OT step, Remote Services (T1021). Use the Coast Guard alert itself for any indicators it publishes.

## What should ship operators do now?

These steps combine the FBI and Coast Guard recommendations reported by the Maritime Executive and the CSA's guidance. Do them in this order:

1. **Patch every FortiGate.** Bring all shipboard and shore devices to a fixed FortiOS release, and replace equipment that no longer gets updates.
2. **Kill sessions and reset credentials.** End active SSL VPN and admin sessions, then reset all VPN and admin passwords, starting with any device whose credentials may be in the FortiBleed leak.
3. **Take management off the internet.** Admin interfaces should only be reachable from a management network, never from the open satellite link.
4. **Enforce MFA.** Use phishing-resistant multi-factor authentication for VPN and admin access.
5. **Review logs and accounts.** Remove unknown admin accounts and investigate any unexpected login as a compromise.
6. **Prove IT and OT separation per vessel.** Test it on board; do not trust the network diagram. The CSA also recommends checking coverage under the IACS UR E26 and E27 ship cyber rules, which apply to ships contracted from 1 July 2024.
7. **Broker vendor access.** Move remote vendor connections to brokered, logged sessions instead of standing VPN accounts.

## How does this compare with earlier ship and edge-device attacks?

The tanker cyberattacks fit two patterns: attacks on ships and attacks on network edge devices.

| Case | Target | Entry point | Confirmed impact |
|---|---|---|---|
| 2026 tanker cyberattacks | Up to 50 merchant ships | FortiGate flaws or credentials, per a US official | Comms and email disruption; no OT manipulation shown |
| 2025 Lab Dookhtegan campaign | Iranian NITC and IRISL ships | Satellite comms provider Fannava, per the CSA | 60 vessels claimed by the attackers |
| [GT13 Check Point campaign](/experimental/gt13-check-point-management-servers-campaign/) | Check Point firewall management servers | CVE-2026-16232, already patched | 24 servers at 22+ organisations hijacked |
| [Webworm SoftEther espionage](/experimental/webworm-softether-vpn-ntmonitor-espionage/) | Espionage victims | Modified SoftEther VPN Bridge (NtMonitor) | Hidden tunnel; one antivirus engine flagged it |

The ship cases share one lesson: the remote-access path is the weak point, whether it is a satellite provider or a firewall. The edge-device cases show why: a firewall or VPN gateway sits in front of everything else, so whoever controls it starts with a view of the whole network.

For another case where an attack crossed from IT into operational systems, see how [Booba ransomware moved from a water plant into a local government network](/experimental/booba-ransomware-water-plant/). NPR's mention of attacks on refrigeration systems connects to our coverage of the [Danfoss AK-SM 800A refrigeration controller flaws](/experimental/danfoss-ak-sm-800a-vulnerabilities-kev/).

## What is still unknown?

A lot, and the sources disagree on several points.

- **The real count.** Fifty is an estimate; two compromises are confirmed. Coast Guard teams met at least four ships approaching US ports, but the CSA notes that counts team deployments, not confirmed compromises.
- **The flaw.** The Journal speaks of one vulnerability in Fortinet routers. IT-Connect names two CVEs from the alert. The official told NPR "known vulnerabilities". No one has tied a CVE to a specific ship.
- **Attribution.** Iran is a suspect; an administration official says there is no evidence. Russia is also under consideration.
- **OT impact.** Officials say attackers reached OT and could have affected critical systems. No example has been published, and the Iranian state media claims about the VL Prosperity are unverified.
- **How the US knows.** The official declined to say how the government measured the scope.

## The bottom line

The tanker cyberattacks are not a story about exotic ship hacking. They are about an internet-facing firewall, known flaws and leaked passwords, on networks where IT and OT were never fully separated. Patch the FortiGate, reset the credentials and prove the segmentation on each ship before the winter shipping peak, when the Coast Guard says it expects to examine any potentially compromised ship entering US ports.

## Sources

- [NPR: The U.S. government is investigating Iranian ties to as many as 50 hacked commercial vessels (24 November 2026)](https://www.npr.org/2026/11/24/nx-s1-6052994/)
- [Yahoo News / Newsmax: US Suspects Iran in Dozens of Tanker Cyberattacks, citing the Wall Street Journal (24 November 2026)](https://www.yahoo.com/news/us/articles/us-suspects-iran-dozens-tanker-023047382.html)
- [Security Affairs: Maritime industry faces growing cyber threats as 50 ships targeted (25 November 2026)](https://securityaffairs.com/203918/intelligence/maritime-industry-faces-growing-cyber-threats-as-50-ships-targeted.html)
- [IT-Connect: Up to 50 ships hacked through FortiGate flaws (26 November 2026)](https://www.it-connect.tech/up-to-50-ships-hacked-through-fortigate-flaws-us-suspects-iran/)
- [The Maritime Executive: When the Hacker Comes Aboard](https://maritime-executive.com/magazine/when-the-hacker-comes-aboard)
- [Cloud Security Alliance: Up to Fifty Ships, Maritime Cyber Campaigns and Edge-Device Concentration (28 November 2026)](https://labs.cloudsecurityalliance.org/research/csa-research-note-maritime-vessel-cyber-campaign-systemic-ri/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
