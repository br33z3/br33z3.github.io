---
title: "GhostFrame ESXi Implant: Undoing Your Fix Every 5 Seconds"
short_title: "GhostFrame ESXi"
description: "GhostFrame is an ESXi implant tied to Settra ransomware. It turns off the host firewall every five seconds and steals Windows credentials from VM disks."
date: 2026-11-29
order: 69
image: /assets/images/experimental/ghostframe-esxi-implant-settra-ransomware.png
image_alt: "GhostFrame ESXi implant taking control of a VMware hypervisor and the virtual machines on it"
tags: [GhostFrame ESXi implant, VMware ESXi, Settra ransomware, TAG-218, Recorded Future, ransomware, threat intelligence]
tldr:
  - "GhostFrame is a previously undocumented post-exploitation framework for VMware ESXi, found by Recorded Future's Insikt Group while it tracked infrastructure of a group it calls TAG-218, whose operations overlap with Settra ransomware."
  - "The implant poses as a VMware daemon called vmhostd, persists through the ESXi boot script and turns the host firewall and the execInstalledOnly control back off roughly every five seconds."
  - "It lets operators power VMs on and off, take snapshots, open VNC sessions, pivot through a SOCKS5 proxy and pull NTLM hashes, Kerberos tickets and NTDS.dit data out of guest memory and disks with the open-source VMkatz tool."
  - "GhostFrame needs root on the hypervisor first. Insikt saw TAG-218 targeting SonicWall, Palo Alto Networks and Fortinet VPN appliances from late August to October 2026, and four targets later appeared on the Settra leak site."
faq:
  - q: "What is GhostFrame?"
    a: "GhostFrame is a command and control and post-exploitation framework for compromised VMware ESXi hosts, documented by Recorded Future's Insikt Group in November 2026. It combines an ESXi implant, a web operator panel with a builder, a SOCKS5 proxy, a login credential interceptor and the VMkatz credential tool."
  - q: "Is GhostFrame Settra ransomware?"
    a: "No. GhostFrame is a separate implant. Insikt observed it in activity associated with Settra ransomware through a group it tracks as TAG-218, but says the evidence does not show the framework is exclusive to Settra or how it is distributed."
  - q: "How does GhostFrame get onto an ESXi host?"
    a: "It does not exploit anything itself. Operators need root on the ESXi host first; the builder then tells them to disable the ESXi firewall and run the implant from a datastore. Insikt saw TAG-218 targeting VPN appliances beforehand, but names no confirmed entry point for these victims."
  - q: "How do I detect GhostFrame on ESXi?"
    a: "Look for changes to /etc/rc.local.d/local.sh, a file at /opt/vmhostd-core or a process named vmhostd, repeated attempts to disable the ESXi firewall or set execInstalledOnly to 0, and six near-simultaneous outbound TCP SYNs from the host to ports 53, 2222, 3389, 4444, 8443 and 9443."
  - q: "What is execInstalledOnly on ESXi?"
    a: "execInstalledOnly is an ESXi setting that only allows binaries installed through signed packages to run. GhostFrame's boot script turns it off about every five seconds so the unsigned implant keeps running even if an admin re-enables it."
  - q: "What is VMkatz?"
    a: "VMkatz is an open-source credential-harvesting tool that GhostFrame integrates. According to Recorded Future, it extracts Windows secrets such as NTLM hashes, WDigest credentials, Kerberos tickets, SAM and LSA secrets and NTDS.dit data from VM memory snapshots and virtual disk images."
  - q: "Which CVE is linked to GhostFrame attacks?"
    a: "Recorded Future says TAG-218's VPN targeting aligns with reporting on CVE-2026-0257, a Palo Alto Networks GlobalProtect authentication bypass that CISA added to KEV on 13 May 2026. It does not say TAG-218 was confirmed to use that bug."
  - q: "What are the GhostFrame indicators of compromise?"
    a: "Recorded Future publishes one SHA-256 hash for the implant and three IP addresses: two GhostFrame C2 servers and one MeshCentral server. One of those IPs, 193.5.65.114, also appears in a Huntress report as MeshAgent C2 in a September 2026 Settra intrusion."
---

You can switch the ESXi firewall back on, and five seconds later it is off again. That is how GhostFrame, a newly documented implant for VMware hypervisors, holds its ground: a loop in the boot script keeps undoing the two controls that would stop it.

In short: the GhostFrame ESXi implant is a post-exploitation framework that gives an attacker with root on a VMware ESXi host full control of every virtual machine on it, including the ability to lift domain credentials straight out of VM memory and disks. Recorded Future's Insikt Group found it on infrastructure of a group it tracks as TAG-218, whose operations overlap with Settra ransomware.

This article explains what GhostFrame does, how it fits into the TAG-218 intrusion chain, who is exposed, how to detect it and what to fix first.

* TOC
{:toc}

## What is GhostFrame?

GhostFrame is a command and control (C2) and post-exploitation framework for compromised VMware ESXi hosts. ESXi is VMware's bare-metal hypervisor: the thin operating system that runs many virtual machines on one physical server. Whoever controls it controls every guest on it.

Insikt Group calls GhostFrame "a previously undocumented post-exploitation framework". Public coverage appeared around 10 November 2026, when Daily CyberSecurity reported it; SOC Prime published detection rules dated 11 November. The Recorded Future page itself carries no date or author names.

### What are its parts?

Recorded Future names these components:

| Component | What it does |
|---|---|
| `vmhostd-core` | The ESXi implant, an ELF binary |
| Operator panel | Web interface with "Sessions" and "Builder" sections |
| Builder | Generates the implant and shows deployment steps |
| `gfsox` | SOCKS5 proxy for pivoting into internal networks |
| `sdkmon` | Changes ESXi service config to capture later login usernames and passwords |
| VMkatz | Open-source tool that extracts Windows credentials from VMs |

Insikt rebuilt the panel from recovered frontend source code, so its picture of the interface is a reconstruction, not a screenshot of a live panel.

## How does the GhostFrame ESXi implant work?

The implant is mainly an in-memory shellcode loader. Shellcode is raw machine code; GhostFrame receives it from the C2 server, allocates executable memory and runs it without writing it to disk. If it cannot allocate executable memory, it falls back to an ordinary `/bin/sh` reverse shell, a shell session that connects outward to the attacker.

<figure>
  <img src="/assets/images/experimental/ghostframe-esxi-implant-settra-ransomware-attack-chain.svg" alt="Eight-stage attack chain from VPN appliance access to the Settra leak site" width="1200" height="675" loading="lazy">
  <figcaption>GhostFrame sits in the middle of the chain: it needs root first and delivers the credentials that make ransomware possible. Data: Recorded Future Insikt Group, Unit 42, Huntress.</figcaption>
</figure>

### How does it persist?

From a recovered sample, Insikt describes four steps:

1. The implant copies itself to `/opt/vmhostd-core`.
2. It edits the ESXi boot script `/etc/rc.local.d/local.sh` so the implant starts on boot.
3. The edited script disables the ESXi firewall and the `execInstalledOnly` setting, then repeats those commands roughly every five seconds.
4. The implant runs `/sbin/auto-backup.sh`, ESXi's own config backup script, so the changes survive a reboot.

`execInstalledOnly` is an ESXi control that blocks binaries not installed from signed packages. Turning it off is what lets an unsigned implant run at all. Because of the five-second loop, an administrator who simply flips the setting back has achieved nothing.

### How does it hide?

The implant changes its process name and command line so it appears as `vmhostd`. That is close to `vmware-hostd`, the real VMware management daemon, and easy to miss in a process list.

### How does it call home?

GhostFrame opens TCP connections to six ports at the same moment: 53, 2222, 3389, 4444, 8443 and 9443. It keeps the first connection that succeeds and closes the rest. If none connects within 30 seconds, it waits a random five to twelve seconds and tries again.

The ports are chosen to blend in or slip through: 53 is DNS, 3389 is RDP, 8443 and 9443 are common HTTPS alternatives. The side effect is a very unusual burst of six SYN packets from a hypervisor to one address.

<figure>
  <img src="/assets/images/experimental/ghostframe-esxi-implant-settra-ransomware-c2-stats.svg" alt="Four headline numbers describing GhostFrame persistence and command and control behaviour" width="1200" height="675" loading="lazy">
  <figcaption>The same timings that make GhostFrame resilient also make it noisy to anyone watching hypervisor traffic. Data: Recorded Future Insikt Group.</figcaption>
</figure>

## What can attackers do with GhostFrame?

Once connected, the panel gives operators one place to run the hypervisor. According to Recorded Future, they can:

- list every registered VM with its name and power state;
- power VMs on and off;
- create and delete snapshots;
- enable VNC on a single VM and relay its screen through the C2 to the panel;
- expose the ESXi HTML Host Client through an operator-controlled tunnel;
- pivot into internal networks through the `gfsox` SOCKS5 proxy;
- capture ESXi login credentials with `sdkmon`;
- run commands on the host.

### Why is VMkatz the dangerous part?

VMkatz lets the operator read Windows secrets out of guests without ever touching them from the inside. Recorded Future lists four modes: VM memory snapshots, virtual disk images, combined memory and disk analysis, and a recursive scan of every VM on a datastore.

The credential types it associates with these modes are NTLM hashes, WDigest credentials, Kerberos tickets, SAM and LSA secrets, and `NTDS.dit` data. NTDS.dit is the Active Directory database on a domain controller, which holds password hashes for every account in the domain.

<figure>
  <img src="/assets/images/experimental/ghostframe-esxi-implant-settra-ransomware-vmkatz-credentials.svg" alt="Four ways VMkatz extracts guest Windows credentials from an ESXi host" width="1200" height="675" loading="lazy">
  <figcaption>Every mode works from outside the guest, so EDR inside the VM never sees the credential theft happen. Data: Recorded Future Insikt Group.</figcaption>
</figure>

If a domain controller runs as a VM on a compromised host, its disk file is enough. The endpoint agent inside that domain controller has no view of a hypervisor reading its virtual disk.

## Who is TAG-218 and how is it linked to Settra?

TAG-218 is Recorded Future's label for a threat activity group whose operations overlap with Settra ransomware. Insikt found GhostFrame while watching TAG-218's operator infrastructure, which included two GhostFrame C2 servers and a MeshCentral server used for persistence. MeshCentral is an open-source remote management tool; its agent is called MeshAgent.

### What did Insikt observe?

- From late August to October 2026, TAG-218 victim-facing servers targeted VPN appliances in the US and Europe, mainly SonicWall, Palo Alto Networks and Fortinet devices.
- On 12 October 2026, a victim's Fortinet VPN appliance beaconed to both GhostFrame and MeshCentral infrastructure in the same period.
- Four of the targeted organisations were later published on the Settra leak site.

Insikt describes GhostFrame as observed "in association with Settra ransomware". It also states that the evidence does not establish the framework is exclusive to Settra or identify its distribution model. That is a careful claim, and this article keeps it that way.

### What is Settra ransomware?

Huntress, in a 17 September 2026 report, says Settra was first seen in June 2026 based on public reporting. It found no published evidence of a ransomware-as-a-service model. In two Windows incidents it handled, in July and September, the attackers:

- installed MeshAgent, once renamed to `mvtcs.exe`;
- ran the ransomware from `C:\Perflogs` or a user's Documents folder, named after the victim's domain plus `_win64.exe`;
- encrypted files to `.locked` or `.locked_wip` and left a `RESTORE_FILES.txt` note;
- cleared event logs, and in September loaded the vulnerable `gdrv.sys` driver, a bring-your-own-vulnerable-driver (BYOVD) technique.

### The IP address that ties the reports together

One address appears in both reports. Recorded Future lists `193.5.65.114` as TAG-218's MeshCentral C2. Huntress lists the same IP as the MeshAgent C2 in its September Settra intrusion. That shared infrastructure is the most concrete public link between GhostFrame's operators and Settra activity.

<figure>
  <img src="/assets/images/experimental/ghostframe-esxi-implant-settra-ransomware-timeline.svg" alt="Timeline of 2026 events from the GlobalProtect KEV listing to the GhostFrame disclosure" width="1200" height="675" loading="lazy">
  <figcaption>Settra, TAG-218 and GhostFrame surfaced in separate reports over six months before the pieces lined up. Data: Unit 42, Huntress, Recorded Future, Daily CyberSecurity.</figcaption>
</figure>

## How did the attackers reach the hypervisor?

Recorded Future does not name a confirmed entry point for the TAG-218 victims. It says the VPN targeting aligns with recent reporting on CVE-2026-0257, an authentication bypass in the GlobalProtect portal and gateway of Palo Alto Networks PAN-OS.

Unit 42's write-up on CVE-2026-0257 says fixes have been available since May 2026 and that CISA added it to the Known Exploited Vulnerabilities (KEV) catalog on 13 May. In an October update, Unit 42 said ransomware operators including Spikey Scorpius (Qilin) and Tarnished Scorpius (Inc) had attempted exploitation. It mentions Settra only as public reporting by another firm, not as its own finding.

The October update also describes the pattern GhostFrame fits: attackers moved from a VPN gateway to a vCenter appliance, disabled `execInstalledOnly` on ESXi hosts, and used a custom tool to dump credentials offline from a domain controller's virtual disk. Unit 42 does not name that tool, and no source says it is GhostFrame.

## How does GhostFrame compare with related cases?

Hypervisor attacks are not new, and the site has covered related tooling, from the [GodDamn EDR killer that abuses 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/) to the [ARMORY CASTLE vCenter zero-day](/experimental/vcenter-zero-day-armory-castle-bonesaw-cve-2026-123890/). The closest comparisons from this run's sources are these:

| | GhostFrame (Insikt) | Unit 42 ESXi case | Settra on Windows (Huntress) |
|---|---|---|---|
| Layer attacked | ESXi hypervisor | vCenter, then ESXi | Windows endpoints |
| Entry | Root needed; VPN targeting seen | CVE-2026-0257, MFA bypass | Not confirmed; VPN and stolen credentials reported |
| Defence evasion | Firewall and execInstalledOnly off every 5s | execInstalledOnly disabled | Log clearing, BYOVD (`gdrv.sys`) |
| Credential theft | VMkatz on VM memory and disks | Custom tool on DC disk file | Not detailed |
| Remote access | Own C2, SOCKS5, VNC relay | Dual-use RMM tools | MeshAgent |
| Tool named | Yes | No | MeshAgent only |

The common thread is that the attack moves below the endpoint. A different kind of hidden channel, built from cloud services, is described in the [NotC2 analysis](/experimental/notc2-aws-bedrock-c2-detection/); GhostFrame instead hides in a layer most teams do not log at all.

## Who is exposed to GhostFrame?

Any organisation that runs VMware ESXi and lets an attacker reach root on it. The practical risk is highest where:

- internet-facing VPN appliances from SonicWall, Palo Alto Networks or Fortinet are unpatched or lack strong MFA;
- ESXi management is reachable from ordinary user or server networks;
- domain controllers run as VMs on the same hosts as everything else;
- `execInstalledOnly` was never enforced, or nobody monitors whether it stays on.

### How to check your exposure quickly

Check whether any ESXi host can open outbound connections to the internet, whether ESXi syslog reaches your SIEM, and whether the GlobalProtect version on your firewalls includes the May 2026 fix for CVE-2026-0257.

## How do you detect GhostFrame?

Recorded Future publishes host and network behaviours rather than signatures. Watch for:

### On the ESXi host

- any change to `/etc/rc.local.d/local.sh`;
- a file at `/opt/vmhostd-core`;
- a process named `vmhostd` that is not the real `vmware-hostd`;
- repeated commands disabling the ESXi firewall or setting `execInstalledOnly` to `0`; a burst every few seconds is a strong signal;
- unexpected execution of `/sbin/auto-backup.sh`.

### On the network

- six near-simultaneous TCP SYNs from an ESXi host to one destination on ports 53, 2222, 3389, 4444, 8443 and 9443;
- any outbound connection from a hypervisor to the internet;
- the published IPs: `45.158.196.81` and `45.158.196.141` (GhostFrame C2) and `193.5.65.114` (MeshCentral). See the Recorded Future report for the implant hash.

### On VPN and Windows logs

Unit 42 recommends searching GlobalProtect logs for successful gateway connections from its listed IPs or with suspicious host IDs. Huntress's Settra cases point to MeshAgent installs, binaries in `C:\Perflogs`, `gdrv.sys` loads and mass event log clearing.

### ATT&CK mapping

None of the sources publish MITRE ATT&CK IDs. This article's own mapping of the described behaviour, for use in detection planning: T1133 External Remote Services, T1037.004 RC Scripts, T1562.004 Disable or Modify System Firewall, T1036.005 Match Legitimate Name or Location, T1090 Proxy, T1003 OS Credential Dumping and T1219 Remote Access Software.

## What should defenders do now?

1. **Patch and harden VPN appliances.** Apply the May 2026 fix for CVE-2026-0257 and check SonicWall and Fortinet devices too. Unit 42 also advises a dedicated certificate for Authentication Override cookies, or disabling Authentication Override.
2. **Cut ESXi off from everything it does not need.** Restrict management to a dedicated admin network and block hypervisor outbound internet traffic.
3. **Enforce and monitor `execInstalledOnly`.** Alert on every change to it and to the ESXi firewall state.
4. **Forward ESXi logs.** Without syslog from the host, none of the detections above work.
5. **If you find the loop, treat the host as compromised.** Recorded Future warns against just re-enabling settings; find how root was gained and assume every VM's credentials are exposed.
6. **Rotate domain credentials after a hypervisor compromise.** If a domain controller VM lived on the host, plan for a full Active Directory credential reset, including the krbtgt account.
7. **Hunt for MeshAgent.** Unexpected MeshCentral agents were present in both the Huntress and Recorded Future findings.

## What we still do not know

- **Initial access.** No source confirms how TAG-218 got root on these ESXi hosts.
- **Who else uses it.** Insikt cannot say whether GhostFrame is exclusive to TAG-218 or sold or shared, though it judges it highly likely that other financially motivated actors will adopt similar ESXi tooling.
- **Scale.** Only four victims are tied to the leak site. Sectors are not named.
- **One sample.** The technical analysis rests on a single recovered ELF; the language, wire protocol and encryption are not described.
- **The Unit 42 tool.** Whether Unit 42's unnamed ESXi credential tool is GhostFrame, VMkatz or something else is unknown.

## The bottom line

GhostFrame does not break into ESXi; it makes sure that once someone has, they keep the hypervisor and every credential on it. Its five-second loop and six-port beacon are loud on a host that is being watched. The problem is that most ESXi hosts are not, and that blind spot is what this kind of tooling is built for.

## Sources

- [Recorded Future: GhostFrame, a new ESXi implant linked to Settra ransomware](https://www.recordedfuture.com/blog/ghostframe-esxi-implant-settra-ransomware)
- [Daily CyberSecurity: GhostFrame ESXi implant powers Settra ransomware attacks](https://securityonline.info/ghostframe-esxi-implant-settra-ransomware/)
- [SOC Prime: GhostFrame ESXi implant linked to Settra ransomware](https://socprime.com/?p=57959)
- [Unit 42: Active exploitation of PAN-OS CVE-2026-0257](https://unit42.paloaltonetworks.com/active-exploitation-of-pan-os-cve-2026-0257/)
- [Huntress: New Settra ransomware variant deploys MeshAgent RMM](https://www.huntress.com/blog/new-settra-ransomware-variant)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
