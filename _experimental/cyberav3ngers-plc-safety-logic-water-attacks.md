---
title: "CyberAv3ngers Now Rewrite Safety Logic, Not Just Screens"
short_title: "CyberAv3ngers PLC Attacks"
description: "CyberAv3ngers moved from defacing PLC screens to rewriting safety logic at US water sites. What Unit 42 and CISA found, and how to detect and stop it."
date: 2026-12-01
order: 186
image: /assets/images/experimental/cyberav3ngers-plc-safety-logic-water-attacks.png
image_alt: "CyberAv3ngers attacks on internet-exposed PLCs at water and wastewater utilities"
tags: [CyberAv3ngers, ICS security, OT security, PLC attacks, water and wastewater, Iran, threat intelligence]
tldr:
  - "On 30 November 2026 Unit 42 published an 18-month map of infrastructure used by TGR-STA-1128, the group also tracked as CyberAv3ngers and Storm-0784, against internet-exposed industrial control systems."
  - "CISA advisory AA26-097A says Iranian-affiliated actors rewrote PLC control and safety logic at US victims, disabling shutdown and alarm logic so systems could reach unsafe states without operators being told."
  - "No vulnerability or custom malware was needed: the actors reached PLCs that were directly on the internet and used the vendors' own engineering software, on ports such as 44818, 102, 502 and 2222."
  - "The fix is mostly architecture: take PLCs off the internet, put the Rockwell mode switch in RUN, enable programming protection, compare running logic with known-good backups and watch for the indicators Unit 42 and CISA publish."
faq:
  - q: "Who are CyberAv3ngers?"
    a: "CyberAv3ngers, also called Shahid Kaveh Group, is a group that US agencies describe as affiliated with the Cyber Electronic Command of Iran's Islamic Revolutionary Guard Corps. Unit 42 tracks the activity as TGR-STA-1128 and Microsoft as Storm-0784."
  - q: "What did CyberAv3ngers do to water utilities in 2026?"
    a: "According to CISA advisory AA26-097A, the actors modified and deleted PLC project logic, manipulated data shown on HMI and SCADA screens, and disabled shutdown and alarm logic. CISA says this caused loss of view and control, and some victims suffered operational disruption and financial loss."
  - q: "Did CyberAv3ngers exploit a vulnerability?"
    a: "No. Both CISA and Unit 42 say the attacks relied on PLCs being reachable from the internet. The actors connected with the manufacturers' own programming software, and Siemens says it has seen no unknown vulnerabilities in its products."
  - q: "Which PLCs were targeted by CyberAv3ngers?"
    a: "CISA names Rockwell Automation CompactLogix and Micro850, Schneider Electric Modicon M340 (BMX P34) and Siemens S7-1200 PLCs, and warns that potentially any internet-exposed PLC is at risk. The 2023 wave hit Unitronics Vision Series PLCs."
  - q: "How is the 2026 campaign different from the 2023 Unitronics attacks?"
    a: "In 2023 the group mostly replaced ladder logic and posted defacement screens on at least 75 Unitronics devices. In 2026 it copied project files and altered control and safety logic while keeping normal functions running, which is harder to notice and more dangerous."
  - q: "How do I detect CyberAv3ngers activity?"
    a: "Query firewall and flow logs for the IP addresses in AA26-097A and the Unit 42 report, look for inbound connections to ports 44818, 2222, 102 and 502 from hosting providers, and compare the logic running on each PLC with an offline known-good copy."
  - q: "What is the fastest way to protect a PLC from these attacks?"
    a: "Remove direct internet exposure. CISA's first mitigation is to put PLCs behind a secure gateway or jump host with MFA and close inbound ports, because every intrusion described in the advisory started with a PLC reachable from the internet."
  - q: "What MITRE ATT&CK techniques do CyberAv3ngers use?"
    a: "CISA lists T0883 Internet Accessible Device and T0885 Commonly Used Port from ATT&CK for ICS, plus T1219 Remote Access Tools, T1041 Exfiltration Over C2 Channel and T1565 Data Manipulation. Unit 42 cites T0883."
---

In late 2023 CyberAv3ngers broke into water utility controllers and left a defacement message on the screen. In 2026, according to US agencies, the same group quietly rewrote the safety logic inside those controllers and turned off the alarms that would have told operators something was wrong.

In short: CyberAv3ngers, an Iranian-affiliated group that Unit 42 tracks as TGR-STA-1128, now copies and edits the control and safety logic of internet-exposed PLCs at US water, wastewater and energy sites, using ordinary vendor software rather than malware or exploits. Unit 42's report of 30 November 2026 maps 18 months of the infrastructure behind it, and the defence is to take PLCs off the internet and verify the logic they run.

* TOC
{:toc}

## Who are CyberAv3ngers?

CyberAv3ngers is a persona that US agencies link to Iran's Islamic Revolutionary Guard Corps. CISA's April 2026 advisory AA26-097A describes the group, also called Shahid Kaveh Group, as affiliated with the IRGC Cyber Electronic Command, and lists other names used by vendors: Hydro Kitten, Storm-0784, Bauxite, Mr. Soul, Soldiers of Solomon and UNC5691.

Palo Alto Networks Unit 42 tracks the activity as TGR-STA-1128, also known as CyberAv3ngers and Storm-0784. Its new report does not state a confidence level for the link to Iran. It points readers to CISA's 2023 advisory for the group's "geopolitical associations" instead of making the attribution itself.

### What is a PLC, and why does it matter here?

A programmable logic controller (PLC) is a small industrial computer that runs the logic for pumps, valves and dosing systems. The program it runs is called a project file, and part of that program usually exists to keep the process safe, for example by shutting a pump down or raising an alarm when a value leaves its normal range.

A human-machine interface (HMI) is the screen operators use to watch and control the process. SCADA, short for supervisory control and data acquisition, is the wider system that collects readings from many controllers. If an attacker changes what the PLC does and what the HMI shows, operators can lose both view and control.

## What did Unit 42 publish on 30 November?

Unit 42's report, produced in its OT Threat Research Lab in partnership with Siemens ProductCERT, is mainly an infrastructure study. It follows the servers TGR-STA-1128 used from early 2025 to August 2026, an 18-month window, and shows how the group built, rebuilt and retired them.

The report adds detail that CISA's advisory does not have: scanning waves, certificate names, odd port choices and the operator mistakes that let Unit 42 tie separate servers together. Unit 42 gives the start date as January 2025 in one place and February 2025 in another.

<figure>
  <img src="/assets/images/experimental/cyberav3ngers-plc-safety-logic-water-attacks-key-numbers.svg" alt="Four headline figures: 75 devices in 2023, 18 months tracked, 16 organisations scanned, 65 hosts" width="1200" height="675" loading="lazy">
  <figcaption>The group's footprint grew from a defacement spree into a long-running, rebuilt infrastructure. Data: CISA AA23-335A, Unit 42.</figcaption>
</figure>

### The two server clusters

Unit 42 splits the infrastructure into two clusters. Cluster 1 came online in four waves in the Netherlands between January and June 2025, ran for about 13 months on at least nine addresses in one /24 range, and focused early on EtherNet/IP on port 44818.

Cluster 2 followed in March 2026, first in the Netherlands and then, in July 2026, at the Bulgarian provider BelCloud. It included eight identical cloned servers and four disposable Windows Server 2022 nodes in Germany, Romania and Moldova. Across both clusters Unit 42 counts more than 65 hosts on 11 distinct ports, spread over six autonomous systems.

### The engineering workstation that grew month by month

One server, which Unit 42 treats as an attacker-controlled engineering workstation, added industrial capability step by step through 2026. It gained an OPC UA discovery service on port 4840 in March, administrator services and ISO-TSAP on port 102 in April, EtherNet/IP and licensing software in May, and a SCADA gateway on port 8088 in June.

That is four vendor software ecosystems added at roughly one-month intervals. On 24 July 2026 the host closed its administration ports and went dark, which Unit 42 calls "likely decommissioning". Another host in the report was still live when it was published.

## How did the CyberAv3ngers PLC attacks work?

The attacks did not need a vulnerability. Unit 42 says they relied only on PLCs being internet-facing, and CISA calls the targeting opportunistic, with no new flaw in the affected products.

At a conceptual level the sequence in AA26-097A and the Unit 42 report has six steps.

<figure>
  <img src="/assets/images/experimental/cyberav3ngers-plc-safety-logic-water-attacks-attack-chain.svg" alt="Six-step chain from finding an internet-exposed PLC to silencing alarms and losing control" width="1200" height="675" loading="lazy">
  <figcaption>Every step uses legitimate access paths and vendor tools; only the first step depends on a configuration mistake. Data: CISA AA26-097A, Unit 42.</figcaption>
</figure>

### Step 1: find exposed controllers

The actors scanned for PLCs and other OT endpoints reachable from the internet. CISA saw malicious inbound traffic on TCP ports 44818, 2222, 102 and 502, ports normally used by industrial protocols such as EtherNet/IP, S7 and Modbus. On 24 November 2025, Unit 42 recorded nine source addresses sending 4,423 probes across 2,268 ports at 16 organisations in a single synchronised scan.

### Step 2: connect with the vendor's own software

CISA says the actors used leased, third-party hosted servers running the manufacturers' programming software: Studio 5000 Logix Designer for Rockwell, EcoStruxure Control Expert for Schneider and TIA Portal for Siemens. Unit 42 notes that this use of legitimate software helps the activity avoid endpoint security, because nothing malicious runs on the victim side.

Unit 42 confirmed SendRRData CIP transactions, a normal EtherNet/IP message type, against US state government and academic OT networks between 8 and 17 March 2026.

### Step 3: copy the project file

According to CISA's July 2026 update, the actors exfiltrated device project files to their own infrastructure. A copied project file tells an attacker exactly how a process is built, which makes later changes far more precise.

### Step 4 and 5: rewrite logic and silence alarms

The actors modified and deleted project logic, including Add-On Instructions (AOIs), which are reusable code blocks in Rockwell PLC programs. At one US victim they downloaded a malicious project file that kept the normal downstream functions but added logic overriding the instructions responsible for keeping the process within safe limits.

CISA's summary of the effect is blunt: the changes disabled shutdown and alarm logic, letting systems enter unsafe conditions without notifying operators. The actors also manipulated values shown on HMI and SCADA displays. In one case they installed Dropbear SSH on a victim's cellular modem for remote access on port 22.

## What changed since the 2023 Unitronics attacks?

The 2023 campaign was loud. The 2026 campaign is quiet, targeted and potentially physical. The table compares what the two CISA advisories describe.

| | 2023 (AA23-335A) | 2026 (AA26-097A and Unit 42) |
|---|---|---|
| Devices | Unitronics Vision Series PLCs with HMIs | Rockwell CompactLogix and Micro850, Schneider Modicon M340, Siemens S7-1200, potentially any exposed PLC |
| Access | Default port 20256 with default or no password | Internet-exposed PLCs reached with vendor programming software |
| Scale | At least 75 devices, at least 34 in US water | No victim count published |
| Actions | Erased ladder logic, renamed devices, blocked uploads, posted defacement | Copied project files, edited AOIs and safety logic, altered HMI values |
| Visibility | Obvious splash screen | Normal functions kept running, alarms disabled |
| Impact | Loss of view on affected HMIs | Loss of view and control, operational disruption and financial loss |

<figure>
  <img src="/assets/images/experimental/cyberav3ngers-plc-safety-logic-water-attacks-timeline.svg" alt="Timeline of CyberAv3ngers activity from the 2023 Unitronics defacements to Unit 42's 2026 report" width="1200" height="675" loading="lazy">
  <figcaption>Three years separate the first defacements from documented safety-logic tampering. Data: CISA AA23-335A, CISA AA26-097A, Unit 42.</figcaption>
</figure>

The shift matters because a defaced screen gets reported the same day. A controller that still runs its normal process but no longer trips its alarms can go unnoticed until something physical goes wrong. This is a different threat from ransomware on IT systems, such as the [Booba ransomware attack on a water plant](/experimental/booba-ransomware-water-plant/), where the damage is encryption rather than altered control logic.

## Who is affected, and how do you check exposure?

CISA names three sectors: water and wastewater systems, energy, and government services and facilities, including local municipalities. Unit 42 adds that scans also reached state and local government, healthcare and higher education networks in North America, Europe and Asia-Pacific. News coverage linked from Unit 42 mentions UK energy targets.

You are exposed if any PLC, HMI or engineering workstation answers on the public internet. Three checks answer that quickly:

1. Search your public address ranges in an internet scanning service for ports 44818, 2222, 102, 502 and 4840.
2. Ask integrators and remote maintenance providers to list every remote access path to your controllers, including cellular modems.
3. Review firewall rules for any inbound permit to an OT segment that does not go through a gateway or jump host.

## How to detect CyberAv3ngers activity

Neither source offers a single signature, because the actors use legitimate tools. Detection comes from network logs, PLC integrity checks and the published indicators.

### Network and log sources

- Firewall and flow logs: inbound connections to ports 44818, 2222, 102 and 502, and to port 22 on modems, especially from foreign hosting providers.
- Modem, HMI and workstation logs: unusual logins and signs of lateral movement. CISA says to reimage devices the actors reached.
- OT network monitoring: ICS management functions that change a PLC's operating mode or download a program, and unexpected protocols crossing the internet boundary.
- Asset management systems: configuration changes nobody scheduled.

### PLC integrity checks

Compare the project running on each PLC with a known-good offline copy using the vendor's integrity tools. CISA specifically asks Rockwell users to inspect AOIs, and to confirm that a backup is clean before restoring it, because a backup taken after the intrusion may already contain the malicious logic.

### Indicators and ATT&CK techniques

CISA's advisory lists 21 IP addresses in two tables, with STIX files, and asks defenders to vet them before blocking. Unit 42 publishes about 25 addresses grouped by cluster, RDP certificate hashes, Windows computer names and certificate subjects. Use the source pages for the full lists rather than copying them by hand.

Unit 42 also describes behavioural fingerprints that defenders can hunt for in internet scan data and certificate transparency logs.

<figure>
  <img src="/assets/images/experimental/cyberav3ngers-plc-safety-logic-water-attacks-infrastructure-fingerprints.svg" alt="Bar chart of how many CyberAv3ngers actor hosts shared each service or certificate fingerprint" width="1200" height="675" loading="lazy">
  <figcaption>Reused services, certificate names and computer names let Unit 42 tie dozens of servers to one operator. Data: Unit 42.</figcaption>
</figure>

| Signal | What Unit 42 or CISA reports |
|---|---|
| Certificate subjects | CN=WIN-UIFT12B70G4 on 11 internet-facing hosts; CN=DESKTOP-BOE5MUC on 8 hosts |
| Non-standard RDP | RDP moved from 3389 to 43589 on eight hosts at once in August 2025 |
| Unusual services | MSMQ on 1801 (17 hosts), .NET Remoting on 8082 (15 hosts) with Russian-language ASP.NET error pages |
| ATT&CK for ICS | T0883 Internet Accessible Device, T0885 Commonly Used Port |
| ATT&CK Enterprise | T1219 Remote Access Tools, T1041 Exfiltration Over C2 Channel, T1565 Data Manipulation |

Unit 42 recommends certificate transparency alerts for the two certificate subjects above, so that new servers built from the same images surface quickly.

## How to stop CyberAv3ngers: prioritised mitigations

CISA's list is long, but the order matters. These steps follow the advisory's own priorities.

1. **Take PLCs off the internet.** Put them behind a secure gateway or jump host and remove inbound port exposure. This single step removes the precondition for every intrusion both sources describe.
2. **Lock down cellular modems.** Use strong authentication, keep firmware current, enable logging, and consider private APNs, ZTNA or site-to-site VPNs.
3. **Restrict who can talk to a PLC.** Use firewall rules or ACLs and block hosting-provider address space that has no business reaching OT.
4. **Use the hardware protections.** Keep the Rockwell physical mode switch in RUN except during planned changes, and enable programming protection where the PLC supports it, for example in TIA Portal.
5. **Verify logic and backups.** Review project files and AOIs for unauthorised changes, keep tested offline backups, and confirm a backup is clean before restoring.
6. **Require MFA for external OT access** and throttle repeated login attempts at the gateway.
7. **Change default passwords, disable unused services** such as Telnet, FTP, RDP and VNC, and patch PLCs in maintenance windows.
8. **Brief your service providers,** especially remote monitoring and maintenance firms, since their access paths are part of your exposure.

Vendor guidance is available from Rockwell PSIRT, Schneider CPCERT and Siemens ProductCERT, whose security bulletin SSB-104599 covers the insecure configurations involved. Teams that want to test their own OT estates safely can look at our article on [Bishop Fox's icsScanner](/experimental/icsscanner-bishop-fox-ics-ot-vulnerability-scanner/), which was built to avoid disrupting controllers.

## What do the sources not say?

Several gaps are worth stating plainly before anyone repeats this story.

- **Victims and scale.** Neither CISA nor Unit 42 names a victim or gives a count of disrupted sites for 2026. The 75-device figure belongs to the 2023 campaign.
- **Physical outcome.** CISA describes unsafe conditions and loss of control, and Unit 42 calls it a serious physical safety consequence, but neither describes an actual physical incident.
- **Vendors in the Unit 42 report.** Unit 42 does not name a PLC model, referring only to major manufacturers. The vendor list comes from CISA.
- **Advisory numbering.** Unit 42 cites AA26-097A in its body text, while a Siemens statement in the same report cites AA26-231A. This article relies on AA26-097A, which was the advisory available to read.
- **Attribution.** CISA assesses that Iranian-affiliated actors are responsible. Unit 42 gives no confidence level of its own, and Siemens says it has not seen increased attack levels or unknown vulnerabilities in its ICS products.
- **Language clues.** Unit 42 notes Russian-language error pages and lock-screen text on actor servers. It does not draw conclusions from them, and neither should readers.

Iranian state-linked activity in 2026 is not limited to OT. Our article on [KuboShell and Volant Manticore](/experimental/kuboshell-volant-manticore-ipfs-backdoor/) covers a separate Iranian espionage backdoor, and the [ICS-Sniper research](/experimental/ics-sniper-attack-encrypted-scada-traffic/) shows how SCADA traffic can be disrupted even when it is encrypted.

## The bottom line

CyberAv3ngers did not get better at hacking; it got better at using the access that exposed PLCs already give away. A controller reachable from the internet can be read, copied and quietly reprogrammed with the vendor's own software, and in 2026 that included the safety logic. Take PLCs off the internet first, then prove the logic they run is the logic you wrote.

## Sources

- [Unit 42: The Evolution of CyberAv3ngers Water and Wastewater Systems Targeting](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)
- [CISA AA26-097A: Iranian-Affiliated Cyber Actors Exploit Programmable Logic Controllers Across US Critical Infrastructure](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-097a)
- [CISA AA23-335A: IRGC-Affiliated Cyber Actors Exploit PLCs in Multiple Sectors, Including US Water and Wastewater Systems Facilities](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-335a)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
