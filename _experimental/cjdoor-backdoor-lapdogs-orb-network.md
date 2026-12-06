---
title: "CJDoor Backdoor: LapDogs Routers Hide in a cjdns Mesh"
short_title: "CJDoor Backdoor"
description: "CJDoor backdoor: JPCERT/CC found a MIPS implant that joins hacked routers to an encrypted cjdns mesh for China-nexus ORB network UAT-7810 (LapDogs)."
date: 2026-12-07
order: 316
image: /assets/images/experimental/cjdoor-backdoor-lapdogs-orb-network.png
image_alt: "CJDoor backdoor turns hacked routers into nodes of an encrypted cjdns mesh for the LapDogs ORB network"
tags: [CJDoor backdoor, CJDoor, LapDogs, UAT-7810, ORB network, JPCERT/CC, router malware]
tldr:
  - "CJDoor is a passive Linux backdoor for 64-bit MIPS devices that JPCERT/CC disclosed on 4 December 2026. It joins a hacked device to an attacker-run, encrypted IPv6 mesh built on the open-source cjdns project."
  - "JPCERT/CC found it on two open-directory servers that Cisco Talos had named as malware distribution servers for UAT-7810, the China-nexus actor that runs the LapDogs operational relay box (ORB) network."
  - "CJDoor never beacons. It listens on a random UDP port, adds 14 new commands (including a shell and a reverse shell) plus 24 more inside existing cjdns modules, and deletes its own files after setup."
  - "The same week, a Dakota State University paper (arXiv, 29 November 2026) showed LapDogs rebuilt on new servers after its 2025 and 2026 exposures. Patch or replace Ruckus and other SOHO routers, and hunt for unexpected TUN interfaces and UDP listeners on edge devices."
faq:
  - q: "What is the CJDoor backdoor?"
    a: "CJDoor is a Linux backdoor compiled for 64-bit MIPS devices such as routers. JPCERT/CC named it on 4 December 2026. It turns an infected device into a member of an attacker-controlled encrypted IPv6 mesh built on cjdns, and lets the operator run commands on it."
  - q: "Who is behind CJDoor?"
    a: "JPCERT/CC does not attribute CJDoor itself. It found the malware on two servers that Cisco Talos had named as distribution servers for UAT-7810, which Talos assesses with high confidence to be a China-nexus actor that builds and maintains the LapDogs ORB network."
  - q: "What is the LapDogs ORB network?"
    a: "LapDogs is an operational relay box network: a mesh of hacked routers, IoT devices and rented servers used to relay attack traffic so the real operator is hidden. SecurityScorecard exposed it in June 2025 with more than 1,000 infected nodes, and Talos tied it to UAT-7810 in July 2026."
  - q: "What is an ORB network?"
    a: "An operational relay box (ORB) network is a proxy network of compromised home and office devices and leased servers. Espionage groups route their traffic through it so that their connections appear to come from ordinary local IP addresses."
  - q: "What is cjdns and why would attackers use it?"
    a: "cjdns is an open-source project that builds an encrypted IPv6 overlay network between peers. CJDoor reuses it so that infected devices can talk to each other and to the operator over encrypted links on random UDP ports, which JPCERT/CC says makes traffic-only detection difficult."
  - q: "How do I detect CJDoor on a router?"
    a: "Look for a TUN network interface named pp1000, a tun device node created in the working directory, an unexpected process listening on a random UDP port, and the hashes JPCERT/CC published. On the network, JPCERT/CC lists custom cjdns protocol markers that a parser can match."
  - q: "Which devices does UAT-7810 hack?"
    a: "Talos says UAT-7810 mainly exploits unpatched Ruckus wireless routers using CVE-2020-22653, CVE-2020-22658 and CVE-2023-25717, and that one of its servers was used against ASUS AiCloud routers in early 2026 via CVE-2025-2492. CJDoor itself is built for 64-bit MIPS."
  - q: "Is the LapDogs network linked to the Chinese Ministry of State Security?"
    a: "A Dakota State University paper assesses that UAT-7810 is likely a private contractor working for the Jiangsu State Security Department, possibly also serving a PLA Cyberspace Force unit, based largely on where new servers were hosted. Cisco Talos only says the actor is China-nexus, and the authors themselves note possible analyst bias."
---

Most router implants phone home. CJDoor does the opposite: it waits silently on a random UDP port until its operator connects to it over an encrypted IPv6 mesh that the attackers built themselves from an open-source networking project. That design is why JPCERT/CC warns that spotting it from network traffic alone may be difficult.

In short: the CJDoor backdoor is a passive Linux implant for 64-bit MIPS devices, disclosed and named by JPCERT/CC (Japan's national CERT) on 4 December 2026 in a write-up by analyst Yuma Masubuchi. It joins a hacked device to an attacker-run network based on cjdns and gives the operator shell access. JPCERT/CC found it on two servers that Cisco Talos had linked to UAT-7810, the China-nexus group behind the LapDogs operational relay box (ORB) network. I found no earlier public reporting of CJDoor before that post. The disclosure landed days after a Dakota State University paper, posted to arXiv on 29 November 2026 and covered by Help Net Security on 3 December, showed that LapDogs had been rebuilt on fresh servers after being exposed twice.

* TOC
{:toc}

## What is the CJDoor backdoor?

CJDoor is a backdoor that turns a compromised router or similar embedded device into a node of a private, encrypted overlay network. JPCERT/CC gave it the name, and the post does not claim any other vendor tracked it first.

An overlay network is a virtual network that runs on top of the normal internet, so traffic between members travels inside encrypted tunnels rather than as ordinary connections. CJDoor builds its overlay with cjdns, an open-source project that creates an encrypted IPv6 network between peers. The attackers modified it and added their own command module.

Key facts from the JPCERT/CC analysis:

| Property | CJDoor |
|---|---|
| Platform | Linux, 64-bit MIPS ELF (related 32-bit MIPS and ARM builds were also listed on the servers) |
| Disclosed by | JPCERT/CC, 4 December 2026 |
| Network | Attacker-built cjdns overlay, encrypted IPv6 |
| Encryption | cjdns CryptoAuth (Curve25519, XSalsa20-Poly1305) |
| C2 style | Passive: listens on a random UDP port, no beaconing |
| Commands | 14 in a new LinkCommandSender module, plus 24 added to existing cjdns modules |
| Persistence | None described by JPCERT/CC |
| Companions found | Rekoobe Linux backdoor (MIPS64) and a tun.ko kernel module |

The scale of infections is unknown. JPCERT/CC says plainly that the extent of attacks using CJDoor is unclear.

## Who is behind CJDoor and the LapDogs network?

JPCERT/CC does not attribute CJDoor to anyone. What it does say is where it found the malware: in open directories on two servers that Cisco Talos had named as malware distribution servers for UAT-7810.

UAT-7810 is the name Cisco Talos uses for the actor that maintains and expands the LapDogs ORB network. In its July 2026 report, Talos assesses with high confidence that UAT-7810 is a China-nexus threat actor, and describes it as most likely tasked with building relay networks that other groups then use against high-value targets.

The names can be confusing, so here they are side by side:

- **LapDogs** is the relay network itself. SecurityScorecard named it in June 2025 after finding self-signed TLS certificates that impersonated "LAPD", a possible spoof of the Los Angeles Police Department.
- **UAT-7810** is the operator Talos says builds and runs LapDogs.
- **UAT-5918** is a separate China-nexus espionage group. SecurityScorecard assessed that UAT-5918 used LapDogs at least once, and Talos treats the two as distinct actors with overlapping tooling.
- **CJDoor** is the newest implant tied to UAT-7810 infrastructure, named by JPCERT/CC.

### What is an ORB network?

An operational relay box (ORB) network is a proxy mesh made of compromised home and office devices, leased virtual private servers, or both. Espionage teams route their traffic through it so a victim sees a connection from a local, residential-looking IP address instead of a server in another country.

<figure>
  <img src="/assets/images/experimental/cjdoor-backdoor-lapdogs-orb-network-relay-path.svg" alt="Diagram of traffic passing from an operator through rented servers and hacked routers to a target" width="1200" height="675" loading="lazy">
  <figcaption>An ORB network puts layers of rented servers and hacked routers between the operator and the target. Data: Cisco Talos, Dakota State University, JPCERT/CC.</figcaption>
</figure>

## How does CJDoor work?

JPCERT/CC describes a setup that happens in two runs of the binary, followed by the operator connecting in. The description below is conceptual; it is meant to help defenders recognise the behaviour, not to reproduce it.

### Step 1: initialise and profile the device

On its first run the operator passes an initialisation option and a URL. CJDoor generates a cjdns key pair, picks a random UDP port to listen on, and collects details about the device: system information, interface names, IP and MAC addresses, and whether iptables and a TUN device are available.

A TUN device is a virtual network interface that lets a program send and receive raw IP packets as if it were a network card. CJDoor needs one to carry mesh traffic.

### Step 2: report home once, over plain HTTP

The profile is written to two encrypted files and sent as query parameters in a single HTTP GET request to an IP address. JPCERT/CC notes that CJDoor does not support domain names or HTTPS for this step, which makes it one of the few moments the implant is visible as plain web traffic.

### Step 3: clean up and listen

On the second run CJDoor loads its configuration, deletes the two data files and its own executable, and starts listening on the random UDP port. From this point the only copy is in memory and nothing is written for persistence that JPCERT/CC could describe.

### Step 4: the operator joins the device to the mesh

The attacker fetches the stored profile from their server, then peers with the device using its public key, password and port. The device becomes a member of the attackers' cjdns network. CJDoor uses an existing TUN device if one exists, creates one if not, brings up an interface named pp1000, and re-enables IPv6 on the host.

<figure>
  <img src="/assets/images/experimental/cjdoor-backdoor-lapdogs-orb-network-how-it-works.svg" alt="Seven-stage flow of how the CJDoor backdoor profiles a device and joins it to a cjdns mesh" width="1200" height="675" loading="lazy">
  <figcaption>CJDoor talks to its server once over plain HTTP, then goes quiet and waits for the operator to peer in. Data: JPCERT/CC.</figcaption>
</figure>

### What can the operator do once connected?

JPCERT/CC counted 14 commands in a new module the attackers called LinkCommandSender, including arbitrary shell execution and a reverse shell, with parameters encoded in Bencode (the compact format cjdns already uses). Another 24 commands were added to existing cjdns modules.

CJDoor can also launch two external tools from the same toolkit: one JPCERT/CC describes as a port forwarder and one as a tunnel with a SOCKS-like mapping. Those binaries were not recovered, so their full behaviour is unknown.

### What else was on the servers?

The same open directories held a Rekoobe Linux backdoor built for 64-bit MIPS, which binds to TCP port 7896 and offers file transfer, a PTY shell and command execution, plus a 64-bit MIPS TUN/TAP kernel module. JPCERT/CC lists roughly 50 ELF file paths in total, covering 32-bit MIPS and ARM builds as well.

## How did LapDogs come back after being exposed twice?

LapDogs has now been publicly exposed three times, and each time it kept running. The timeline below shows how the picture built up.

<figure>
  <img src="/assets/images/experimental/cjdoor-backdoor-lapdogs-orb-network-timeline.svg" alt="Timeline of LapDogs ORB network disclosures from 2023 to the CJDoor report in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Each public exposure of LapDogs was followed by new infrastructure rather than a shutdown. Data: SecurityScorecard, Cisco Talos, Dakota State University, JPCERT/CC.</figcaption>
</figure>

### The 2025 SecurityScorecard exposure

SecurityScorecard's STRIKE team reported more than 1,000 actively infected nodes in June 2025, mostly small office and home office (SOHO) devices, with activity dating to September 2023 at the latest. Targets clustered in the United States and Southeast Asia, particularly Japan, South Korea, Hong Kong and Taiwan, across real estate, IT, networking and media. The backdoor was called ShortLeash.

### The July 2026 Talos report

Talos published four VPS addresses used by UAT-7810 and documented a family of implants. Its main finding was that UAT-7810 primarily exploits unpatched Ruckus wireless routers through known flaws: CVE-2020-22653, CVE-2020-22658 and CVE-2023-25717. Talos also saw one of the servers used against ASUS AiCloud routers in early 2026 through CVE-2025-2492.

### The November 2026 Dakota State University paper

Researchers Adam Dorian Wong and Cody Welu noticed that the four Talos servers went dark over the summer. Using Hunt.io, a service that archives exposed open directories, they searched for the same file naming scheme and found one exact match on a server first logged in late September 2026. Pivoting on IP addresses hard-coded in files on that server led to more machines, ten hop-points in total, spread across hosting providers in Hong Kong, Singapore, Germany, mainland China and elsewhere.

The new servers ran services on unusual ports such as 93, 99, 2222, 18095 and others, and held renamed Mimikatz, Cobalt Strike and Meterpreter, MS17-010 exploitation scripts, Chisel and Clash tunnelling tools, and an AdaptixC2 payload. If AdaptixC2 is new to you, our [AdaptixC2 detection guide](/experimental/adaptixc2-c2-framework-ransomware-detection/) covers what it is and how to spot it. The authors paused the research and referred the hop-points to the FBI's IC3 because they judged them an imminent danger to civilian infrastructure.

<figure>
  <img src="/assets/images/experimental/cjdoor-backdoor-lapdogs-orb-network-key-numbers.svg" alt="Headline figures for the LapDogs ORB network: infected nodes, CJDoor commands and hop-points" width="1200" height="675" loading="lazy">
  <figcaption>LapDogs is large, layered and actively maintained, which is why blocking a few IPs did not stop it. Data: SecurityScorecard, JPCERT/CC, Dakota State University.</figcaption>
</figure>

## How does CJDoor compare with other LapDogs tools?

CJDoor is the latest of several implants tied to the same operator. The table compares what the sources describe.

| Implant | Named by | Language / platform | How it talks | Notable trait |
|---|---|---|---|---|
| ShortLeash | SecurityScorecard (2025) | Linux, SOHO devices | TLS, fake "LAPD" certificate | C2 server and client in one |
| LONGLEASH | Cisco Talos (2026) | Linux, MIPS build | Protobuf, many proxy types | Newer ShortLeash; can relay C2 to peers |
| DOGLEASH | Cisco Talos (2026) | C, Linux | Passive TCP listener | Script opens an iptables port first |
| JARLEASH | Cisco Talos (2026) | Java | Web file manager, FTP, SFTP | Config comments in Simplified Chinese |
| CJDoor | JPCERT/CC (2026) | 64-bit MIPS | Passive, cjdns overlay on random UDP | Self-deletes; 38 commands added to cjdns |

The trend is clear: from implants that connect out to servers defenders can block, towards passive listeners inside encrypted peer-to-peer meshes. The [GL.iNet router hack](/experimental/gl-inet-goodcloud-hack-router-kvm-malware/) and the [gsocket backdoor](/experimental/gsocket-backdoor-gs-netcat-c2-detection/) show the same appetite for edge devices and relay-style command channels in other campaigns.

## Who is affected and how do you check exposure?

Anyone running internet-facing SOHO and embedded network gear is in scope, but the sources point to specific risk factors.

- **Ruckus wireless routers** that are not patched against CVE-2020-22653, CVE-2020-22658 or CVE-2023-25717 are the primary entry point Talos reports.
- **ASUS routers with AiCloud** exposed to the internet and unpatched for CVE-2025-2492.
- **Any MIPS or ARM Linux device** with an exposed management interface. CJDoor is built for 64-bit MIPS, and the toolkit includes 32-bit MIPS and ARM builds.
- **Organisations in the United States, Japan, South Korea, Hong Kong and Taiwan**, where SecurityScorecard found LapDogs infections clustered in 2025.

To check exposure, inventory every router and access point with a public IP, confirm firmware versions against the CVEs above, and check whether web management or AiCloud-style remote features are reachable from the internet.

## How to detect CJDoor and LapDogs activity

JPCERT/CC says traffic-based detection may be difficult because the port is random and the traffic is encrypted. Host artefacts and a few protocol quirks are the better bet.

### Host indicators on routers and Linux devices

- A network interface named **pp1000** that you did not create.
- A TUN device node created in a working directory rather than under /dev, and a TUN/TAP kernel module (tun.ko) loaded on a device that should not need one.
- IPv6 being switched back on for a device where you disabled it.
- A process listening on an unexpected high UDP port, or on TCP 7896 (the Rekoobe bind port).
- Files associated with the helper tools in /tmp, and executables that have deleted themselves but still run (a process whose binary path shows as deleted).
- SHA-256 hashes for CJDoor, Rekoobe and tun.ko from JPCERT/CC, and the hashes, ClamAV signatures and Snort SIDs 66430 to 66433 and 301493 from Talos.

### Network indicators

- A one-off HTTP GET from a router to a bare IP address with long encoded query parameters, which matches CJDoor's single registration request.
- Sessions to the VPS addresses Talos published, and TLS certificates with the common name "exploit", which Talos, SecurityScorecard and the Dakota State paper all reported.
- For teams that can parse cjdns traffic, JPCERT/CC lists a non-standard control header type, custom query and response fields, and a 16-byte prefix on responses.

### ATT&CK mapping

None of the four sources publishes a MITRE ATT&CK mapping for CJDoor. The following is our own mapping of the behaviour they describe, for use in detection planning: T1584.008 (Compromise Infrastructure: Network Devices), T1190 (Exploit Public-Facing Application), T1090.003 (Proxy: Multi-hop Proxy), T1573 (Encrypted Channel), T1070.004 (Indicator Removal: File Deletion) and T1059.004 (Unix Shell).

## How to mitigate the risk

1. **Patch or replace exposed routers now.** Prioritise Ruckus devices for CVE-2020-22653, CVE-2020-22658 and CVE-2023-25717, and ASUS AiCloud devices for CVE-2025-2492. Retire end-of-life hardware that no longer gets firmware.
2. **Remove management interfaces from the internet.** Web admin, remote cloud features and SSH on edge devices should be reachable only from a management network or VPN.
3. **Reflash suspected devices from known-good firmware.** CJDoor runs from memory after deleting itself, so a reboot may clear it but leaves the original hole open; a clean reflash plus patching and new credentials is safer.
4. **Monitor edge devices like servers.** Send router logs and, where possible, process and interface lists to your SIEM, and alert on new TUN interfaces, new UDP listeners and outbound requests to bare IPs.
5. **Load the published indicators.** Import the JPCERT/CC and Talos hashes and the Talos Snort and ClamAV coverage, while accepting that IP indicators go stale quickly.
6. **Treat inbound traffic from residential IPs with care.** ORB networks exist to make hostile traffic look local, so geo-blocking and IP reputation alone are weak controls; strong authentication on exposed services matters more.
7. **For threat-intelligence teams: pivot on artefact reuse.** The Dakota State authors found the rebuilt network by searching for reused file names in open directories, and argue that blocking IPs is not enough.

## What we still do not know

- **How many devices run CJDoor.** JPCERT/CC says the scale is unclear, and no victim count or first-seen date is given for the implant.
- **How CJDoor devices were first compromised.** JPCERT/CC describes what the implant does after it runs, not the initial exploit. The Ruckus and ASUS CVEs come from Talos's earlier work on the same operator.
- **Who actually uses the network.** Talos says UAT-7810 builds relays for other groups. Which espionage teams route through CJDoor nodes is not stated.
- **The attribution behind UAT-7810.** The Dakota State paper says UAT-7810 is likely a private contractor for the Jiangsu State Security Department of China's Ministry of State Security, and also names a PLA Cyberspace Force Eastern Theater Command reconnaissance base, largely because two new servers sat on a Nanjing hosting company's network that the paper places within 5 km of the Jiangsu office and 18 km from the PLA base. Talos only goes as far as China-nexus. The paper itself calls its file-name pivot a brittle indicator, is inconsistent on whether the two clients are alternatives or both, and acknowledges possible bias from analysts working during heightened geopolitical tension.
- **How CJDoor relates to LONGLEASH.** They share infrastructure, but no source explains whether CJDoor replaces the LEASH family or runs alongside it.

## The bottom line

CJDoor shows a China-nexus ORB operator moving its router implants from outbound beacons to passive listeners inside a private, encrypted cjdns mesh. LapDogs has survived three public exposures by simply moving servers, so the durable defence is patched, closed-off edge devices and host-level monitoring of routers, not IP blocklists. If you run Ruckus, ASUS or other internet-facing SOHO gear, check it this week.

## Sources

- [JPCERT/CC: CJDoor, a backdoor abusing cjdns (4 December 2026)](https://blogs.jpcert.or.jp/en/2026/12/cjdoor.html)
- [Cisco Talos: UAT-7810 continues building ORB networks using new malware (7 July 2026)](https://blog.talosintelligence.com/uat-7810/)
- [Wong and Welu, Dakota State University: Confetti Magic, a case study of a China-nexus ORB network (arXiv, 29 November 2026)](https://arxiv.org/abs/2611.39226)
- [Help Net Security: Twice-exposed Chinese proxy network resurfaces (3 December 2026)](https://www.helpnetsecurity.com/2026/12/03/chinese-orb-proxy-network-rebuilt/)
- [Cyberpress: China-linked hackers rebuild hidden proxy network (3 December 2026)](https://cyberpress.org/china-linked-proxy-network/)
- [SecurityScorecard: Inside the LapDogs campaign (23 June 2025)](https://securityscorecard.com/blog/unmasking-a-new-china-linked-covert-orb-network-inside-the-lapdogs-campaign/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
