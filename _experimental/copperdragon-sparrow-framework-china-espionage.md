---
title: "CopperDragon: One Malware Supplier, Three Spy Campaigns"
short_title: "CopperDragon"
description: "CopperDragon may supply the Sparrow malware framework to several China-nexus spy groups. Check Point tied it to 3 clusters in 21 countries. How to detect it."
date: 2026-11-29
order: 102
image: /assets/images/experimental/copperdragon-sparrow-framework-china-espionage.png
image_alt: "CopperDragon Sparrow framework linking three China-nexus espionage clusters across 21 countries"
tags: [CopperDragon, Sparrow framework, FamousSparrow, Check Point Research, cyber espionage, threat detection, threat intelligence]
tldr:
  - "Check Point Research published a year-long investigation on 10 November 2026 that links three China-nexus espionage clusters, SilentDelivery, OceanGate and DarkWire, through a shared toolset it calls the Sparrow framework."
  - "Check Point tracks the entity behind Sparrow as CopperDragon and describes it as a potential 'digital quartermaster' that may develop and supply malware to groups such as FamousSparrow, Earth Estries, TropicTrooper and UAT-9244."
  - "Activity was seen in 21 countries across Europe, Asia and Latin America, hitting government, military, research, critical infrastructure and at least three major Latin American telecom providers."
  - "Defenders should hunt for fake Chrome certificate-error pages, DLL sideloading from unusual folders, a Run key named WindowsUpdateAssist, unexpected WinDivert drivers, tampered SSH binaries and DNS tunnelling over MX queries."
faq:
  - q: "What is CopperDragon?"
    a: "CopperDragon is the name Check Point Research uses for the entity it believes develops and maintains the Sparrow malware framework. Check Point describes it as a possible supplier, or 'digital quartermaster', that equips several China-nexus espionage groups rather than as a group that breaks into networks itself."
  - q: "What is the Sparrow framework?"
    a: "The Sparrow framework is Check Point's name for a family of related backdoors and post-exploitation tools. It includes SparrowDoor and SparrowShell, the newer SquadC, AnnobinDoor and CopperDoor backdoors, and helper tools for credential theft, keylogging, proxying and DNS tunnelling."
  - q: "Which threat groups use the Sparrow framework?"
    a: "Check Point names FamousSparrow, Earth Estries, TropicTrooper and UAT-9244 among the China-nexus actors connected to the Sparrow toolset. It warns that shared malware does not prove that the same operators ran every intrusion."
  - q: "Is CopperDragon the same as Salt Typhoon?"
    a: "No such link is claimed. FamousSparrow, one Sparrow user, was previously linked to Salt Typhoon in Wall Street Journal reporting, but Check Point says the details of that relationship remain unclear."
  - q: "Which countries did CopperDragon's Sparrow clusters target?"
    a: "Check Point saw activity in 21 countries. Watering-hole operations mainly hit organisations in the Czech Republic, Germany, France, Taiwan, Nepal, Hong Kong and Indonesia, OceanGate focused on Asia, and DarkWire focused on Latin American telecoms and government bodies."
  - q: "How does the SilentDelivery watering-hole attack work?"
    a: "Attackers alter legitimate websites so that selected Windows visitors see a fake Chrome certificate error in their own language. The page urges them to install a 'certificate fix', which is a trojanized MSI installer that loads the SquadC backdoor."
  - q: "How can I detect Sparrow framework malware?"
    a: "Look for DLL sideloading by programs such as vlc.exe or fsptool.exe from folders like ProgramData\\USOShared or 7-Zip\\Lang, a Run key named WindowsUpdateAssist, unexpected WinDivert driver loads, new LSA security packages, modified SSH binaries on Linux and heavy DNS MX query traffic. Check Point publishes hashes, domains and IPs in its report."
  - q: "Did Check Point publish indicators of compromise for CopperDragon?"
    a: "Yes. The research report ends with indicator tables of file hashes, domains and IP addresses for each of the three clusters, plus TLS certificate details. Use the original report for the full list."
---

Three espionage campaigns on three continents looked unrelated. Check Point Research says they were all running malware from the same workshop.

In short: CopperDragon is the name Check Point gives to a suspected supplier that builds and maintains the Sparrow malware framework and may hand it to several China-nexus spy groups. Its report, published on 10 November 2026, links three clusters called SilentDelivery, OceanGate and DarkWire, with activity in 21 countries across Europe, Asia and Latin America.

This article explains what the "digital quartermaster" idea means, how each cluster got in, what the Sparrow tools do, how to detect them, and where the evidence is thinner than the headlines suggest.

* TOC
{:toc}

## What is CopperDragon?

CopperDragon is a tracking name for a possible malware developer and supplier, not for an intrusion team. Check Point describes it as "a potential digital quartermaster" for China-nexus actors.

A quartermaster, in military terms, is the unit that equips troops rather than fighting itself. Applied to cyber espionage, the idea is that one entity writes and maintains tools, and several separate operator groups use them against their own targets.

Check Point arrived at this view because public reporting kept describing the same malware in the hands of groups that other vendors track separately. The research names FamousSparrow, Earth Estries, TropicTrooper and UAT-9244 among the actors tied to the toolset.

<figure>
  <img src="/assets/images/experimental/copperdragon-sparrow-framework-china-espionage-by-the-numbers.svg" alt="Four headline figures from Check Point's CopperDragon report, including 21 countries and three clusters" width="1200" height="675" loading="lazy">
  <figcaption>One toolset, three clusters, 21 countries: the scale Check Point attributes to the Sparrow framework. Data: Check Point Research.</figcaption>
</figure>

### Why the supplier model matters

If Check Point is right, defenders should stop treating each Sparrow sighting as a separate actor with separate tooling. Detections written for one cluster may catch the others, and a new Sparrow variant seen in one region may appear elsewhere soon after.

It also explains why attribution has been messy. When several teams share a backdoor and even infrastructure patterns, a single hash or certificate tells you which supplier you are facing, not which operator.

## What is the Sparrow framework?

The Sparrow framework is Check Point's umbrella name for a family of related backdoors and helper tools for Windows and Linux. The oldest member, SparrowDoor, is the main backdoor of FamousSparrow, a group ESET first identified in 2021.

The report adds several new members. The table below lists the main ones and what Check Point says each does.

| Tool | Platform | What it does, per Check Point |
|---|---|---|
| SparrowDoor | Windows | Original backdoor; some versions run in a passive mode using WinDivert drivers |
| SparrowShell | Linux | Modular, plugin-based backdoor; can load a modified Reptile rootkit |
| SquadC | Windows | New C/C++ backdoor with anti-sandbox checks; file, command and screenshot functions |
| AnnobinDoor | Linux | UPX-packed Go backdoor; WebSocket, HTTP or TCP; shell, SOCKS and tunnels |
| CopperDoor | Windows | DarkWire's in-memory modular implant with EDR evasion; ESET calls it SparroWocky |
| CopperDNS | Windows | Command channel tunnelled through DNS MX queries |
| CopperLsa / CopperLsass | Windows | Credential theft through LSASS and a custom security package |
| CopperLogger, CopperList, CopperAdu | Windows | Keylogging, file inventory, hidden local admin account |

Alongside custom code, the operators used public tools such as FRPC, Chisel, wmiexec and SoftEther VPN, the last renamed to look like vmtoolsd.exe or csrss.exe. SoftEther abuse is a pattern we also covered in [Webworm's espionage campaign built on SoftEther VPN](/experimental/webworm-softether-vpn-ntmonitor-espionage/).

### What is a passive backdoor?

A passive backdoor does not call home on a schedule. It waits for a specially marked incoming connection, which makes it much harder to spot in outbound traffic logs.

Some SparrowDoor builds do this with WinDivert, a legitimate packet-capture driver. Per the report, the backdoor watches traffic arriving on a real service port such as 443, picks out packets from one operator IP carrying a magic value, and diverts them to a hidden internal port. Everything else reaches the real service as normal. Turla used a different route to the same goal in [Cereal, the Exchange malware with no external C2](/experimental/turla-cereal-malware-exchange-server-detection/).

## Who did CopperDragon's clusters target?

Check Point says the three clusters compromised "several dozens" of high-profile organisations. Targets included telecom providers, government bodies, military entities, research institutions and critical infrastructure.

| Cluster | Region | Active | Main targets | Way in |
|---|---|---|---|---|
| SilentDelivery | Europe and Asia | Tracked from early 2026 | Visitors to government, shipping, IT and research sites | Watering holes, phishing |
| OceanGate | Asia | 2025 to 2026 | Government and critical infrastructure | Exploited Linux server, RDP brute force |
| DarkWire | Latin America | From mid-2025 | Telecoms, foreign affairs and justice bodies | Not described in the report |

For SilentDelivery, Check Point telemetry points mainly to organisations in the Czech Republic, Germany, France, Taiwan, Nepal, Hong Kong and Indonesia. Check Point's blog summary says OceanGate had a particular focus on India. DarkWire hit at least three major telecom providers in Latin America, and the blog notes more recent activity outside the region.

## How does the SilentDelivery watering-hole attack work?

A watering-hole attack compromises a website the targets already trust and visit, instead of sending them a link. SilentDelivery used government, shipping and IT and research sites.

### Step by step, at a conceptual level

The attackers injected heavily obfuscated JavaScript into the legitimate pages. The script checks whether the visitor runs Windows and then asks the attacker's server whether this visitor should be attacked. Most visitors see nothing.

For chosen visitors, the page is replaced with a convincing fake Chrome certificate error, translated into the site's language. It tells the user to install a "Certificate Fix" utility. That download, hosted in attacker-controlled Amazon S3 buckets, is a trojanized MSI installer.

The installer starts a three-stage loader that uses DLL sideloading, meaning a legitimate signed program is tricked into loading a malicious DLL placed next to it. The final payload is SquadC.

<figure>
  <img src="/assets/images/experimental/copperdragon-sparrow-framework-china-espionage-watering-hole-chain.svg" alt="Six-step SilentDelivery chain from compromised website to fake certificate error to SquadC backdoor" width="1200" height="675" loading="lazy">
  <figcaption>SilentDelivery only attacks visitors its server approves, which keeps the compromised sites looking clean to most scanners. Data: Check Point Research.</figcaption>
</figure>

### What SquadC does

SquadC is a new C/C++ backdoor. Before running, it checks for virtual machine artefacts, blacklisted MAC addresses, small screens and small disks, and it only runs if a browser such as Chrome, Edge, Firefox or Brave is open.

Its commands cover directory listing, file deletion and writing, command execution, system information and screenshots. It persists through a Run registry value named WindowsUpdateAssist.

### The phishing variant

Check Point also found a RAR archive with an Indonesian file name dated April 2026. It held a shortcut file that abuses ftp.exe, a batch script, a CAB with the SquadC loader and an empty decoy PDF. It shared a command server IP with the watering-hole chain.

## How did OceanGate get from Linux to domain admin?

OceanGate started on a vulnerable internet-facing Linux server. Check Point does not name the vulnerability or product.

From there the operators deployed AnnobinDoor and SparrowShell, trojanized the SSH client and server to harvest credentials, and optionally loaded a modified version of Reptile, an open-source Linux rootkit, to hide their activity.

They then brute-forced RDP into Windows machines until they reached an administrator account. On Windows they used CopperAdu to create a hidden local admin account and open SMB, CopperLsa to capture passwords and Kerberos and NTLM material inside LSASS, CopperLogger for keystrokes and clipboard data, and CopperList to inventory files for theft.

<figure>
  <img src="/assets/images/experimental/copperdragon-sparrow-framework-china-espionage-oceangate-attack-chain.svg" alt="OceanGate attack chain from an exploited Linux server through RDP brute force to domain admin" width="1200" height="675" loading="lazy">
  <figcaption>OceanGate's entry point was Linux, so Windows-only monitoring would have missed the first stage. Data: Check Point Research.</figcaption>
</figure>

### The Melofee connection

Melofee is a Linux backdoor first reported by ExaTrack in 2023. Check Point found that SparrowShell shares Reptile-based rootkit code, the same hide and show arguments, and the same style of self-signed certificates with Melofee. Some vendors had already classified SparrowShell samples as Melofee.

Check Point therefore assesses that CopperDragon is also involved in maintaining and supplying Melofee variants. That widens the supplier picture beyond the Windows tools.

## What makes DarkWire different?

DarkWire targeted Latin American telecoms and government ministries from mid-2025. Its primary implant is CopperDoor, which runs in memory and uses call-stack spoofing and gadget-based execution to evade endpoint detection.

It is loaded by CopperLoader through DLL sideloading, with encrypted modules stored in .dat files. Commands can travel over CopperDNS, which hides traffic inside DNS MX queries, a technique called DNS tunnelling. CopperProxy and a Python relay called PyProxy move traffic inside the network.

DarkWire is also the weakest link in the attribution chain. Check Point says it did not find direct code similarities with other CopperDragon tools beyond design patterns. The tie rests on infrastructure: a domain previously reported as a SparrowDoor command server also appeared in CopperDNS infrastructure, and ESET reported SparrowDoor being replaced by CopperDoor on compromised hosts.

<figure>
  <img src="/assets/images/experimental/copperdragon-sparrow-framework-china-espionage-timeline.svg" alt="Timeline from FamousSparrow in 2021 to the CopperDragon report on 10 November 2026" width="1200" height="675" loading="lazy">
  <figcaption>The Sparrow picture was assembled over five years of separate vendor reports before Check Point joined the dots. Data: Check Point Research, ESET, ExaTrack.</figcaption>
</figure>

## How does CopperDragon compare with other shared-tool cases?

Shared tooling across China-nexus groups is not new, and this site has covered a related case. In [AdaptixC2's move from red team tool to real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/), an open-source framework was picked up by many actors, including TropicTrooper. CopperDragon is the opposite model: private tools that appear to flow from one source.

| | CopperDragon Sparrow framework | AdaptixC2 |
|---|---|---|
| Origin | Private, attributed to one suspected supplier | Public open-source project |
| Who uses it | China-nexus espionage clusters, per Check Point | Red teams, ransomware crews and state actors |
| Detection value of a hit | Points to the Sparrow ecosystem, not a specific operator | Points to the tool, says little about the actor |
| Update path | Supplier ships new backdoors such as SquadC and CopperDoor | Public releases anyone can see |

The practical lesson is the same for both. A tool match is a strong lead, but it is not attribution.

## How do you detect the Sparrow framework?

Start with endpoints and DNS, because the passive backdoors and in-memory implants leave little in normal outbound logs. Check Point's report includes indicator tables of hashes, domains, IPs and TLS certificates for each cluster; use the original for the full list.

### Windows behaviours and log sources

- **DLL sideloading:** in EDR or Sysmon image-load events, look for vlc.exe, fsptool.exe, ncptrcw.exe, gethwid.exe or zCrashReport64.exe loading a DLL from folders such as ProgramData\USOShared, Program Files\7-Zip\Lang, ProgramData\vmware\logs or C:\Windows\debug.
- **Persistence:** a Run value named WindowsUpdateAssist.
- **Drivers:** WinDivert drivers loaded on a server that has no reason to capture packets.
- **Accounts:** new hidden local admin accounts, LocalAccountTokenFilterPolicy set to 1, and a firewall rule named ss1 tied to CopperProxy.
- **Credentials:** new entries in the LSA security packages registry value, and LSASS access that writes an output file renamed to look like an image (Check Point cites 1.png).
- **Renamed tools:** SoftEther VPN running as vmtoolsd.exe or csrss.exe from an unexpected path.

### Linux and network signals

- File integrity checks on ssh and sshd binaries, compared against package manager hashes.
- Short-lived shared objects loaded from /tmp and deleted, and unexpected kernel module loads.
- Unusual volumes of DNS MX queries from Windows hosts, and TLS certificates whose common names mimic your own domains or use values such as Internet Widgits Pty Ltd.
- On the web side, fake certificate-error pages and MSI downloads from S3 buckets in proxy logs.

### ATT&CK mapping

Check Point did not publish an ATT&CK table. The mapping below is this article's own, based on the behaviours the report describes.

| Behaviour | ATT&CK technique |
|---|---|
| Watering-hole sites | T1189 Drive-by Compromise |
| Signed program loads malicious DLL | T1574.002 DLL Side-Loading |
| WindowsUpdateAssist Run key | T1547.001 Registry Run Keys |
| Custom LSA package, LSASS dump | T1547.005, T1003.001 |
| RDP brute force | T1110 Brute Force |
| DNS MX tunnelling | T1071.004 DNS |
| Reptile rootkit | T1014 Rootkit |

## How do you mitigate it?

1. **Patch and inventory internet-facing Linux systems.** OceanGate began there, and many teams monitor Linux far less than Windows.
2. **Verify SSH binaries** on exposed servers and reinstall from trusted packages if they differ.
3. **Block MSI installs from browsers** for standard users, and tell staff that no real website asks them to install a certificate fix.
4. **Restrict RDP** to VPN or jump hosts, enforce lockout, and alert on brute-force patterns.
5. **Protect LSASS** with Credential Guard or RunAsPPL where possible, and alert on new LSA packages.
6. **Hunt sideloading pairs** listed above and block execution from the named folders.
7. **Monitor DNS** for tunnelling patterns and send endpoint DNS only through resolvers you log.
8. **Sweep the report's indicators** across proxy, DNS, EDR and firewall logs back to mid-2025.

## What is still unknown?

- **Who CopperDragon is.** Check Point says the technical evidence does not establish geopolitical motivation for individual attacks, and that shared malware "does not necessarily mean" a shared actor.
- **Confidence level.** The primary report and blog use cautious words such as "potential" and "may". One trade outlet described the attribution as high confidence; we could not find that wording in Check Point's own text.
- **Initial access.** The OceanGate Linux flaw is not named, and DarkWire's entry method is not described.
- **DarkWire's place.** Its link to the rest rests on infrastructure overlap, not code.
- **Salt Typhoon.** FamousSparrow has been linked to Salt Typhoon in press reporting, but Check Point says the relationship remains unclear.
- **Victim count.** No total is given beyond "several dozens" of organisations.

## The bottom line

CopperDragon is best read as a strong hypothesis: one supplier may be arming several China-nexus spy teams with the same evolving Sparrow toolset. For defenders, the useful part is concrete. Hunt Linux edge servers, sideloading pairs, hidden admin accounts and DNS tunnels, and treat any Sparrow hit as a sign that a well-equipped espionage operator, whoever it is, may already be inside.

## Sources

- Check Point Research, [Not All That Glitters Is Gold: Tracking CopperDragon's Sparrow Framework Around the Globe](https://research.checkpoint.com/2026/not-all-that-glitters-is-gold-tracking-copperdragons-sparrow-framework-around-the-globe/), 10 November 2026
- Check Point blog, [CopperDragon: Uncovering a Global China-Nexus Cyber Espionage Framework](https://blog.checkpoint.com/security/copperdragon-uncovering-a-global-china-nexus-cyber-espionage-framework/), 10 November 2026
- Cyber Insider, [China-linked espionage framework spans 21 countries](https://cyberinsider.co.uk/china-linked-espionage-framework-spans-21-countries/), 11 November 2026
- Daily CyberSecurity, [CopperDragon Supplies Sparrow Framework to China-Nexus Espionage Clusters](https://securityonline.info/copperdragon-sparrow-framework-malware/), 12 November 2026
- Check Point Research, [16th November Threat Intelligence Report](https://research.checkpoint.com/2026/16th-november-threat-intelligence-report/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
