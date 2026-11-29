---
title: "Booba Ransomware: Water Plant Hack, 45 of 48 PCs Saved"
short_title: "Booba Ransomware"
description: "Booba ransomware hit a US water plant, then crossed into the local government network behind it. 48 machines were isolated and 45 saved. What happened."
date: 2026-11-29
order: 68
image: /assets/images/experimental/booba-ransomware-water-plant.png
image_alt: "Booba ransomware spreading from a water treatment plant network into a local government network"
tags: [Booba ransomware, water sector security, ransomware, local government, MDR, IT OT security, incident response]
tldr:
  - "In November 2026, Booba ransomware hit an unnamed East Coast US water treatment plant and spread into the network of the local government that oversees it, according to a ThreatDown report published on 24 November."
  - "The attack was staged on plant machines run by a separate provider with no ThreatDown agent. ThreatDown isolated 40 workstations and 8 servers at once; 3 machines were already encrypted and 45 were saved."
  - "ThreatDown found no evidence that water treatment was disrupted. It never had forensic access to the plant side, so the entry point and any data theft are unknown."
  - "Booba emerged at the end of July 2026. SOCRadar counted 81 claimed attacks by 17 November, and Booba made up 44% of the ransomware compromises ThreatDown handled in the last 90 days."
faq:
  - q: "What is Booba ransomware?"
    a: "Booba is a criminal ransomware brand that emerged at the end of July 2026. It renames encrypted files with a .booba extension, appears to have Windows and Linux variants, and runs a leak site where it claims victims, according to The Record."
  - q: "Which water plant did Booba ransomware attack?"
    a: "ThreatDown does not name the plant, the town or the state. It says only that the victim is a water treatment plant on the US East Coast and that the attack spread to the local government network that oversees it."
  - q: "Was the water supply affected by the Booba attack?"
    a: "ThreatDown says it found no evidence that water treatment operations were disrupted. It also says it had no forensic access to the plant's own systems, so that assessment rests on what was visible from the government side."
  - q: "How many Booba ransomware attacks have there been?"
    a: "SOCRadar, which tracks the group as the Booba Project, had counted 81 claimed attacks by 17 November 2026, according to ThreatDown. The Record reported 49 claimed attacks on 5 October 2026. These are leak site claims, not confirmed incidents."
  - q: "Is Booba a rebrand of Frag ransomware?"
    a: "SentinelOne's Brett Williams told The Record the group appears to be a rebrand of Frag, based on the style of its leak site and its negotiation flow. No other source used for this article confirms that link."
  - q: "How was the Booba ransomware attack detected?"
    a: "ThreatDown's MDR team received two or three alerts in quick succession for ransomware and file encryption on the government network. One machine had nearly every file renamed to .booba, and the encryption came from a machine without the ThreatDown agent."
  - q: "How do I detect Booba ransomware?"
    a: "The only indicator ThreatDown publishes is the .booba file extension. Watch for mass file renames, encryption activity arriving over SMB from hosts with no EDR agent, and new devices on the network that your security tools do not cover."
  - q: "Who is behind Booba ransomware?"
    a: "ThreatDown calls Booba a criminal ransomware brand and says no indicators point to a nation-state actor. No source names the people who run it."
---

The ransomware did not start on the network that caught it. Booba was staged on a water treatment plant's machines, which nobody on the security team could see, and the first warning came when files on the local government's side began turning into `.booba`.

In short: Booba ransomware hit an East Coast US water treatment plant in November 2026 and spread into the network of the local government that oversees it. ThreatDown, whose managed detection and response (MDR) service covered only the government side, isolated 48 machines in one sweep and saved 45 of them. It found no sign that water treatment was disrupted.

This article explains what Booba ransomware is, how the attack crossed from plant to government, who is exposed, how to detect it and what water utilities and local governments should change now.

* TOC
{:toc}

## What is Booba ransomware?

Booba is a criminal ransomware brand that appeared in the summer of 2026. The Record dates its emergence to the end of July, and ThreatDown says it "only appeared this summer". Ransomware is malware that encrypts files and demands payment for the key; most modern groups also steal data first and threaten to leak it.

According to The Record, Booba renames encrypted files with a `.booba` extension and appears to have both Windows and Linux variants. It publishes claimed victims on a leak site, a website where ransomware groups name organisations and post stolen data to pressure them into paying.

### How fast has Booba grown?

Quickly. The Record reported on 5 October that Booba had claimed 49 attacks, citing SOCRadar. By 17 November, SOCRadar's count of claimed attacks had reached 81, according to ThreatDown. That is 32 new claims in about six weeks.

ThreatDown's own numbers are sharper. Booba accounted for 44% of the ransomware compromises its analysts handled over the previous 90 days. That is a share of one vendor's caseload, not of the whole market, but it explains why ThreatDown wrote this case up.

A ThreatDown analyst suggested Booba's ease of use may explain how fast it has spread. The report does not say what makes it easy, and no source describes an affiliate programme or a builder.

<figure>
  <img src="/assets/images/experimental/booba-ransomware-water-plant-timeline.svg" alt="Timeline of Booba ransomware from its July emergence to the November water plant report" width="1200" height="675" loading="lazy">
  <figcaption>Booba went from first sighting to 81 claimed attacks in under four months. Data: The Record, SOCRadar via ThreatDown, Security Affairs.</figcaption>
</figure>

### Who has Booba hit before?

The Record links Booba to an attack on the University of Illinois Chicago's College of Medicine, where the group claimed to have stolen 344 GB of data. UIC said some college systems were temporarily unavailable, were restored, and that patient care at UI Health was not affected.

The Record also reports that Booba has targeted several companies and small county governments, including Merrimack County, New Hampshire. The county told local media it had dealt with a cyberattack and recovered. ThreatDown adds that local governments are among the targets in SOCRadar's count.

## What happened at the water plant?

ThreatDown's report, written by Hiep Hinh and published on 24 November 2026, describes an attack in November on a water treatment plant on the US East Coast. It does not name the plant, the town or the state, and neither does any coverage of it.

The plant sits under a local government whose network holds records and personal data. ThreatDown's MDR service watched that government network. It did not watch the plant.

### The network split nobody mentioned

The network was divided between two providers. A separate provider managed the plant side, and ThreatDown's agent was not installed there. ThreatDown says it learned about this split only when it called the customer during the incident.

That matters because the two halves were connected well enough for ransomware to cross from one to the other. The attackers staged and launched the operation from the plant side, where no ThreatDown tool could see the preparation.

### How the attack crossed the coverage line

The first sign on the government side was the encryption itself. Two or three alerts arrived in quick succession, flagging ransomware and file encryption. On one computer, nearly every file had been renamed to `.booba`.

The encryption was coming from another computer on the same network that had never had the ThreatDown agent installed. In practice, this means the encrypting process ran on a machine nobody was monitoring, and it reached across the network to files on machines that were monitored. The agent on those machines could see files changing, but not the process doing it.

A ThreatDown analyst summed up the moment by saying the team was not "chasing smoke"; they were seeing flames.

<figure>
  <img src="/assets/images/experimental/booba-ransomware-water-plant-attack-path.svg" alt="Six-step flow showing Booba ransomware moving from the unmonitored plant network to government machines" width="1200" height="675" loading="lazy">
  <figcaption>Booba was staged where no agent could see it, so the first alert was the encryption itself. Data: ThreatDown.</figcaption>
</figure>

## How was the Booba attack contained?

With no machine to investigate at the source, ThreatDown's analysts made a blunt call. They isolated 40 workstations and 8 servers in one sweep from the console. Network isolation cuts a machine off from everything except the security platform, so it can no longer be reached by the encrypting host.

Three machines were already encrypted by then. The other 45 were saved, and no further alerts followed. ThreatDown then sent commands to try to roll back the three encrypted machines; its report does not say whether that worked.

On the plant side, the other provider took every computer offline for a time and cleaned them up on site.

<figure>
  <img src="/assets/images/experimental/booba-ransomware-water-plant-containment-stats.svg" alt="Four headline figures from the Booba ransomware containment at the local government network" width="1200" height="675" loading="lazy">
  <figcaption>Isolating everything at once cost some uptime but kept 45 of 48 machines unencrypted. Data: ThreatDown.</figcaption>
</figure>

### Why waiting to reconnect was the right call

When the customer asked to start reconnecting machines, ThreatDown advised waiting until someone confirmed the plant side was clean. Its reasoning was simple: it could not vouch for a part of the network it could not see.

ThreatDown's assessment is that without its service, every machine on the government side would have been encrypted. Recovery would then have meant reimaging every system, restoring from backups if usable ones existed, and running a full incident response.

## Was the water supply at risk?

ThreatDown says it found no evidence that water treatment operations were disrupted. It notes that some earlier attacks on US water systems led to boil-water notices and forced manual operation, and that there is no sign of that here.

That assessment comes with a caveat the report states openly: ThreatDown never had forensic access to the plant's systems. It cannot say how the attackers got in, what they touched on the plant side, or whether any operational technology (OT), the computers that run pumps, valves and treatment processes, was reached.

### How this compares to the July water sector attacks

The Booba case is ordinary criminal ransomware. That makes it different from the attacks CISA warned about in the summer.

| | Booba water plant attack | July 2026 US water sector attacks |
|---|---|---|
| Target | One plant and its local government IT network | More than 100 internet-exposed water and wastewater systems |
| What was hit | Windows IT machines, files encrypted | Mainly PLCs connected to cellular modems |
| Attacker actions | Staging on unmonitored hosts, mass encryption | Changed device IP addresses and passwords, in some cases disabled shutdowns and alarms |
| Motive | Criminal extortion, per ThreatDown | Iran suspected, no formal attribution, per Security Affairs |
| Effect on water | No evidence of disruption | CISA called the conditions unsafe |
| Source | ThreatDown | CISA, as reported by Security Affairs |

A PLC (programmable logic controller) is a small industrial computer that directly controls equipment. The July attacks went straight for those devices. Booba went for the office side, which is where most ransomware lands. But in a small utility, the office side and the plant side are often closer than anyone thinks, and this case proves the path runs in both directions.

ThreatDown also notes that state-backed actors have gone after water before, citing a multiagency advisory on an Iran-affiliated group that breached a small water authority in 2023. It is explicit that nothing in the Booba case points to a nation-state.

## Is Booba a rebrand of Frag ransomware?

Possibly. SentinelOne's Brett Williams told The Record that Booba appears to be a rebrand of Frag ransomware, based on the style of its leak site and its negotiation flow. No other source used here confirms that.

Frag is worth knowing about because of how it got in. Sophos documented it in late 2024 in cases it tracked as the cluster STAC 5881. Those attackers got in through compromised VPN appliances, then exploited CVE-2024-40711 in Veeam backup servers to create a local administrator account. Frag was run from the command line with a parameter setting how much of each file to encrypt, and it added a `.frag` extension.

| | Frag (Sophos, 2024) | Booba (2026) |
|---|---|---|
| File extension | .frag | .booba |
| Documented entry | Compromised VPN, then Veeam CVE-2024-40711 | Unknown in the water plant case |
| Related families | Tactics resembled Akira and Fog, per Sophos | Possible Frag rebrand, per SentinelOne's Williams |
| Platforms | Not stated by Sophos | Windows and Linux variants, per The Record |

If the rebrand claim holds, Booba's operators may favour edge devices and backup servers. That is a hypothesis, not a finding, and it is a good reason to check those systems anyway.

## Who is exposed to Booba ransomware?

Based on its reported victims, Booba hits small public bodies and mid-sized organisations: county governments, a university medical school, companies and now a water utility with its local government. Those are organisations that often share networks, outsource IT to more than one provider and run thin security teams.

You are most exposed if any of these are true:

- Part of your network is managed by a different provider or team, and your security tools do not cover it.
- Plant, OT or facilities machines can reach file shares or servers on the business network.
- You cannot list every Windows and Linux machine that can talk to your servers.
- Your VPN appliances or backup servers are behind on patches.

### How to check where your coverage line is

ThreatDown's closing advice is to know exactly where your coverage line falls. In practice, compare three lists: every device seen on the network (from DHCP, switch tables or a network scan), every device with an EDR agent, and every device managed by a third party. Anything in the first list but not the second is a place where ransomware can be staged without an alert.

## How do you detect Booba ransomware?

ThreatDown publishes one indicator: the `.booba` file extension. It does not publish hashes, IP addresses, domains, a ransom note name or MITRE ATT&CK technique IDs. The behaviour it describes maps at minimum to ATT&CK T1486, Data Encrypted for Impact.

That means detection has to focus on behaviour rather than signatures.

### Log sources and behaviours to watch

- **File activity:** sudden mass renames to `.booba`, or any single host renaming hundreds of files in minutes.
- **SMB traffic:** large volumes of file writes over SMB from one source host, especially a host with no EDR agent. This is how encryption from an unmonitored machine shows up on a monitored file server.
- **EDR coverage gaps:** alerts where the source of the activity is a remote machine your EDR does not know.
- **Asset inventory:** new or unknown devices appearing on the network, and agents that stop reporting.
- **Cross-zone traffic:** connections from plant, OT or facilities subnets to business servers that do not normally happen.
- **Edge and backup systems:** new local administrator accounts on backup servers and unusual VPN logins, given the possible Frag link.

For other ways ransomware crews blind security tools before encrypting, see our breakdown of the [GodDamn EDR killer and its 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/) and [how LostTrust ransomware ran 659 events with zero Defender alerts](/experimental/losttrust-ransomware-streamer-defender-evasion/).

## What should water utilities and local governments do now?

1. **Map your coverage line.** List every device that can reach your network and mark which ones run your EDR. Close the gap or segment the uncovered machines away from everything else.
2. **Segment plant and office networks.** Plant and OT machines should not be able to write to business file shares. Allow only the specific connections operations need, and log them.
3. **Agree on incident response across providers.** If two providers manage your network, make sure each knows the other exists, has a contact and can isolate machines quickly. ThreatDown found out about the split mid-incident.
4. **Pre-authorise mass isolation.** ThreatDown saved 45 machines by isolating 48 at once. Decide in advance who can approve that call, so it happens in minutes.
5. **Do not reconnect until the source is clean.** Follow ThreatDown's advice: wait until the uncovered side is confirmed clean before bringing machines back.
6. **Patch VPN appliances and backup servers.** Given the possible Frag link, check Veeam servers for CVE-2024-40711 and review new admin accounts.
7. **Test offline backups.** Without containment, recovery means reimaging and restoring. Make sure you have backups attackers cannot reach and that you can actually restore them.
8. **Reduce internet exposure of OT.** CISA's summer guidance, as reported by Security Affairs, is to find internet-facing devices, route remote access through a managed gateway or VPN with phishing-resistant MFA, and never expose PLCs directly.

Small providers face the same third-party problem in a different form; our article on the [SCKit worm that spread through ScreenConnect](/experimental/sckit-worm-screenconnect-msp-attack/) shows how a managed provider's own tooling became the attack path. For OT devices in the KEV catalogue, see [the Danfoss AK-SM 800A flaws](/experimental/danfoss-ak-sm-800a-vulnerabilities-kev/).

## What we still do not know

The sources leave major gaps:

- **Initial access.** No source says how Booba got into the plant network. ThreatDown had no forensic access there.
- **Data theft.** No source says whether data was stolen before encryption, even though the government network held personal data.
- **Rollback.** ThreatDown sent rollback commands for the three encrypted machines but does not report the result.
- **OT impact.** "No evidence of disruption" comes from a team that could not see the plant's systems.
- **Victim identity and date.** The plant, town, state and exact date are not public.
- **The Frag link.** The rebrand claim rests on one researcher's reading of leak site style and negotiation flow.
- **Claim counts.** SOCRadar's 81 attacks are claims on a leak site, not confirmed incidents.

## The bottom line

Booba ransomware did not need to break through the security that was watching the local government. It went around it, staging on plant machines that a different provider ran and nobody monitored. Fast mass isolation saved 45 of 48 machines, but the lesson is the coverage line: if you do not know where your monitoring stops, the next ransomware crew will find out for you.

## Sources

- [ThreatDown: Ransomware hit a US water plant, then spread to the local government behind it](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)
- [Security Affairs: Booba ransomware attack on water plant reveals monitoring blind spot](https://securityaffairs.com/204166/cyber-crime/booba-ransomware-attack-on-water-plant-reveals-monitoring-blind-spot.html)
- [The Record: University of Illinois Chicago affected by ransomware attack on medical school](https://therecord.media/ransomware-university-illinois-chicago)
- [Security Affairs: CISA warns water utilities, find your exposed PLCs before attackers do](https://securityaffairs.com/197891/ics-scada/cisa-warns-water-utilities-find-your-exposed-plcs-before-attackers-do.html)
- [Sophos: Veeam exploit seen used again with a new ransomware, Frag](https://www.sophos.com/en-us/blog/veeam-exploit-seen-used-again-with-a-new-ransomware-frag/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
