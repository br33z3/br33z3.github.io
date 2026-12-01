---
title: "iSCSI Target Server Attack: No CHAP, No Password Needed"
short_title: "iSCSI Target Attack"
description: "iSCSI Target Server attack explained: SpecterOps found the role in about half of tenants it checked, and without CHAP one guessed name reads whole disks."
date: 2026-12-01
order: 210
image: /assets/images/experimental/iscsi-target-server-attack-scuzzy.png
image_alt: "iSCSI Target Server attack where a guessed initiator name exposes a Windows virtual disk"
tags: [iSCSI Target Server, CHAP, Active Directory, red team tools, scuzzy, Windows Server, threat detection]
tldr:
  - "SpecterOps researcher Garrett Foster showed on 4 November 2026 that a Windows iSCSI Target Server without CHAP lets anyone who knows the right names log in and read whole virtual disks."
  - "The only gate is the initiator name, and Windows builds those names from computer DNS names, so a domain user can generate good guesses straight from Active Directory."
  - "In SpecterOps' BloodHound Enterprise data, about half of customer tenants had at least one host running the role, and one tenant had close to 700."
  - "Fix it with segmentation of TCP 3260, CHAP on every target, IPsec and disk encryption. Microsoft has issued no CVE because this is configuration, not a bug."
faq:
  - q: "What is the iSCSI Target Server attack?"
    a: "It is a technique published by SpecterOps in November 2026. When a Windows iSCSI Target Server has no CHAP configured, an attacker who knows the target host and one authorized initiator name can log in and read the virtual disk at block level, bypassing NTFS permissions."
  - q: "What is scuzzy?"
    a: "scuzzy is a GPL-3.0 Python script by Garrett Foster for testing iSCSI targets that gate access only by initiator name. Its README says it is read-only and that targets requiring CHAP are not supported."
  - q: "Is there a CVE for the iSCSI Target Server issue?"
    a: "No. The SpecterOps post names no CVE, MSRC case or vendor response. The weakness comes from deploying the role without CHAP, which a widely used setup guide tells administrators to skip."
  - q: "Is CHAP enabled by default on Windows iSCSI Target Server?"
    a: "Microsoft's cmdlet documentation does not state a default, but CHAP is set per target with Set-IscsiServerTarget and is not part of New-IscsiServerTarget. The SpecterOps author followed a guide that skipped CHAP, and Pentest Partners found unauthenticated targets in 2016."
  - q: "What port does iSCSI use?"
    a: "iSCSI uses TCP port 3260. Pentest Partners found its 2016 target through an open TCP 3260, and the scuzzy tool uses 3260 as its default port."
  - q: "How do I find iSCSI Target Servers in my domain?"
    a: "SpecterOps says the target service registers a service principal name on its computer account, so an LDAP search of computer SPNs lists them. On each server, Get-IscsiServerTarget lists targets and the initiator IDs allowed to use them."
  - q: "Does BitLocker stop the iSCSI disk attack?"
    a: "SpecterOps says encrypting the disks with BitLocker or similar would defeat the block-level read, because the attacker would get ciphertext instead of readable files."
  - q: "How do I fix an exposed iSCSI Target Server?"
    a: "Restrict TCP 3260 to the hosts that genuinely need storage access, enable CHAP on every target, add IPsec where traffic crosses shared networks, encrypt the virtual disks, and remove wildcard initiator entries such as IQN:*."
---

Half of the Active Directory environments one researcher looked at had a storage server that could hand its disks to anyone who guessed a computer name. That is the finding at the centre of SpecterOps' iSCSI Target Server research, published on 4 November 2026 with a small tool called scuzzy.

In short: the iSCSI Target Server attack works because a Windows iSCSI target without CHAP authentication checks only the initiator name, and those names are predictable from Active Directory. An attacker who guesses one can read the whole virtual disk at block level, NTFS permissions and all, and pull out things like virtual machine images and domain controller databases.

* TOC
{:toc}

## What is the iSCSI Target Server attack?

It is a configuration weakness in the Windows iSCSI Target Server role, described by SpecterOps senior security researcher Garrett Foster in a post titled "Mi Scusi, My SCSI: Abusing iSCSI Target Server". There is no software bug and no CVE. The problem is that a target deployed without CHAP trusts any client that presents a name on its access list.

iSCSI (Internet Small Computer Systems Interface) is a protocol that carries raw disk commands over TCP/IP, so a remote server can use network storage as if it were a local disk. The server sharing the storage is the target; the client using it is the initiator.

Foster's summary is that if you enumerate the right connection strings, you can impersonate an initiator and reach whatever sits on the shared virtual disk. He released scuzzy, a Python script, to test exactly that.

<figure>
  <img src="/assets/images/experimental/iscsi-target-server-attack-scuzzy-attack-chain.svg" alt="Six-stage flow from LDAP target discovery to reading VHDX files on an unauthenticated iSCSI target" width="1200" height="675" loading="lazy">
  <figcaption>Every step uses information Active Directory or the target itself gives out; no password is cracked. Data: SpecterOps.</figcaption>
</figure>

## Background: why Windows servers run iSCSI targets

Microsoft describes iSCSI Target Server as a Windows Server role service that offers block storage over the network to clients that cannot use SMB file shares. It is installed from Server Manager under File and Storage Services.

Microsoft's documentation lists several uses:

- network and diskless boot of many machines from one master image (Microsoft says up to 256 computers from one image)
- block storage for server applications, including branch office consolidation
- shared storage for guest clusters, where virtual machines in a failover cluster need a common disk
- lab and test setups that stand in for a hardware SAN

Foster's own research found the same pattern in the wild. He links the disks he found to clustered workloads such as Hyper-V, SQL Server and Exchange database availability groups, and to third-party backup products. His earlier SpecterOps post on Windows failover clusters, from July 2026, is what led him to look at the storage underneath.

That matters because the data on these disks is rarely trivial. Cluster storage holds virtual machines, databases and backups, which is close to the most sensitive data a domain has.

## How does the iSCSI Target Server attack work?

The chain has four conceptual stages. None needs an exploit; each relies on information the environment publishes by design.

### Finding the targets

When the iSCSI target service starts on a domain-joined server, it registers a service principal name (SPN) on the server's computer account. An SPN is an Active Directory attribute that advertises a service running on a host, normally for Kerberos. Any domain user can read SPNs over LDAP, so a single directory query lists the iSCSI target servers.

Foster says he does not know why the role registers an SPN at all. His reversing suggests it may be for DCOM, but he has not confirmed it.

### Guessing an initiator name

Targets decide who may connect with an access list of initiator IDs. Microsoft's cmdlets accept five ID types: DNS name, IPv4 address, IPv6 address, IQN and MAC address. An IQN (iSCSI Qualified Name) is the long identifier an initiator presents, and Foster describes IQN as the recommended identification method.

The catch is that Windows builds an initiator's IQN from the computer's DNS host name in a fixed format. So the list of every possible authorized initiator is, in practice, the list of computers in Active Directory. Foster reports he saw no rate limiting or brute-force protection on login attempts.

### Leaking the target name

iSCSI has a discovery session in which an initiator asks the portal which targets it may use. Foster found that a discovery session only needs an authorized initiator IQN, and the server then returns the target IQNs that initiator can access. Testing candidate names one by one therefore reveals both a working initiator name and the target name.

### Logging in and reading the disk

With CHAP off, a normal session needs only three things: the target host, the target IQN and an authorized initiator IQN. CHAP (Challenge-Handshake Authentication Protocol) is iSCSI's shared-secret login check, and without it no secret is asked for. Foster points to RFC 7143, the iSCSI standard, which lets the security negotiation stage of login be skipped.

Access is at block level, below the file system, so NTFS permissions never apply. In his demo, the volume held Hyper-V virtual machines, VHDX disk files and snapshots, and the `$RECYCLE.BIN` folder alone leaked the security identifiers of users who had logged on interactively to hosts that mounted the volume.

He then copied a VHDX, opened it offline with SkelSec's adiskreader library and extracted the registry hives and NTDS.dit, because that VM was a domain controller. From those he recovered credential material with Impacket's secretsdump. Foster calls this a worst-case scenario and says he has not tested the technique in production.

## What is scuzzy?

scuzzy is Foster's Python script for testing iSCSI targets that gate access by initiator IQN. The GitHub API shows the repository `garrettfoster13/scuzzy` was created on 2 November 2026, is licensed GPL-3.0, and had 8 stars and 1 fork on 1 December 2026.

Its README makes three points defenders should know:

| Property | What the README says |
|---|---|
| Write capability | Read-only; the only SCSI command it sends is READ(10) |
| Dependencies | None, Python 3 only |
| Functions | Discovery probe, initiator name testing, target login, file listing, file download |
| Default port | TCP 3260 |
| CHAP | Targets that require CHAP are not supported |

The last row is the most useful one for defenders: a target with CHAP enabled is out of the tool's reach. The disk reading side comes from adiskreader, a separate async Python library by SkelSec that parses local and remote disk images (94 stars on GitHub at the time of writing).

## How common are exposed iSCSI targets?

More common than most teams would guess. Foster queried BloodHound Enterprise customer tenants for computers carrying the iSCSI target SPN. About 50% of tenants had at least one, and the largest count in a single tenant was close to 700.

<figure>
  <img src="/assets/images/experimental/iscsi-target-server-attack-scuzzy-exposure-stats.svg" alt="Statistics showing about half of tenants run iSCSI Target Server and one tenant has 700" width="1200" height="675" loading="lazy">
  <figcaption>The role is widespread in real domains; how many of those targets lack CHAP is not published. Data: SpecterOps.</figcaption>
</figure>

Two caveats apply. The SPN shows the role is installed, not that a target is reachable or unauthenticated. And SpecterOps did not publish how many of those hosts lacked CHAP. The numbers describe the attack surface, not confirmed exposure.

Why would so many skip CHAP? Foster says the setup guide he followed, a Samba wiki page on building a Windows failover cluster, told him to skip it. Guides written to get a cluster working quickly tend to leave security to later, and later often never comes.

## Is this new? A comparison with earlier iSCSI attacks

No, and Foster says so. He credits Himanshu Dwivedi's iSCSI talk at Black Hat, which he dates to 2005, and a 2016 Pentest Partners post by Andrew Tierney as prior work.

<figure>
  <img src="/assets/images/experimental/iscsi-target-server-attack-scuzzy-timeline.svg" alt="Timeline of unauthenticated iSCSI research from a 2005 talk to the November 2026 scuzzy release" width="1200" height="675" loading="lazy">
  <figcaption>Unauthenticated iSCSI has been a known route for two decades; the 2026 work makes it a domain-wide check. Data: SpecterOps, Pentest Partners, GitHub API.</figcaption>
</figure>

Tierney's case shows the same weakness on non-Windows storage. On a client test where patching and passwords were solid, a port scan found TCP 3260 open on a StarWind SAN with several targets needing no authentication. The disk was a VMware VMFS volume holding a helpdesk server, and a monitoring product on that server stored a domain admin password in recoverable form.

| | Pentest Partners (2016) | SpecterOps (2026) |
|---|---|---|
| Storage platform | StarWind SAN | Windows iSCSI Target Server |
| How targets were found | Full port scan, open TCP 3260 | LDAP query for the target SPN |
| Authentication on target | None | None (CHAP off), initiator IQN only |
| Disk contents | VMware VMFS volume, helpdesk VM | Hyper-V VMs, VHDX files, snapshots |
| Route to domain | Monitoring tool's stored admin password | Offline NTDS.dit from a DC virtual disk |
| Tooling | Standard Linux iSCSI and VMFS tools | scuzzy plus adiskreader |

The difference is scale. Tierney found his target by luck during one test. Foster's method starts from Active Directory, so any domain user can list every target server and generate initiator guesses for all of them. That turns an occasional finding into a routine check, much as BloodHound did for Active Directory permissions (see our piece on [BloodHound 9.10's new ADCS attack paths](/experimental/bloodhound-9-10-adcs-esc11-esc16-attack-paths/)).

## Who is affected and how do you check exposure?

Any organisation running Windows Server with the iSCSI Target Server role where at least one target has CHAP disabled and TCP 3260 is reachable from ordinary networks. Clusters, backup systems and lab environments that grew into production are the likely places.

A practical audit:

1. **List the servers.** Search Active Directory for computer accounts with the iSCSI target SPN, or check your inventory for the File and iSCSI Services role.
2. **List the targets and their access lists.** On each server, `Get-IscsiServerTarget` returns the targets and the initiator IDs allowed to use them. Microsoft's documentation warns that the `IQN:*` wildcard performs no validation and is meant mainly for troubleshooting; treat any wildcard as critical.
3. **Check CHAP.** Confirm every target has CHAP enabled. Microsoft's documentation does not state a default, so check rather than assume.
4. **Check reachability.** From a normal user subnet, confirm TCP 3260 on those servers is blocked.
5. **Check what is on the disks.** Know which targets hold domain controller VMs, database files or backups, and treat those servers as Tier 0 assets.

## How do you detect iSCSI target abuse?

SpecterOps published no detection rules, and Microsoft's iSCSI documentation does not offer security monitoring guidance. The signals below follow from the technique itself.

### Network signals

- **New sources talking to TCP 3260.** Legitimate initiators are a short, stable list of cluster nodes, hypervisors and backup servers. Any workstation or unfamiliar server opening 3260 is worth an alert.
- **Many short iSCSI sessions from one source.** Testing a list of candidate initiator names produces a burst of discovery logins with little data transfer.
- **Large sequential reads by a new initiator.** Downloading a VHDX produces sustained read traffic out of the storage server to a host that has never mounted it before.

### Directory and host signals

- **SPN enumeration.** LDAP queries that sweep `servicePrincipalName` across all computer objects are a classic reconnaissance pattern. The sources publish no ATT&CK mapping; ours is Account Discovery (T1087) and Remote System Discovery (T1018).
- **Initiator name mismatches.** An initiator IQN that belongs to a cluster node arriving from an IP address that is not that node is a strong sign of impersonation.
- **Offline credential use.** Extracting NTDS.dit maps to OS Credential Dumping: NTDS (T1003.003). Detection then shifts to what happens with the stolen hashes; our guide to [detecting Impacket-RS and secretsdump-style activity](/experimental/impacket-rs-rust-impacket-detection/) covers that stage.

Reading the virtual disk itself maps to Data from Network Shared Drive (T1039) in spirit, though access is at block level rather than through a share.

## How do you mitigate it?

In priority order, combining the SpecterOps and Pentest Partners advice:

1. **Segment the storage network.** Foster calls segmentation and host firewall rules arguably the most effective step. Allow TCP 3260 only from the initiators that need it. Tierney noted his attack would have failed if 3260 had not been routable from his machine.
2. **Enable CHAP on every target.** `Set-IscsiServerTarget` has `-EnableChap` and `-Chap` parameters, and `-EnableReverseChap` for mutual authentication. Use long, unique secrets per target.
3. **Remove wildcard and stale initiator entries.** Replace `IQN:*` with explicit IDs and drop entries for decommissioned hosts.
4. **Use IPsec where storage traffic crosses shared networks.** Foster recommends it against sniffing, and Tierney lists it as an option where full separation is not possible.
5. **Encrypt the virtual disks.** Foster says BitLocker or similar would defeat the block-level read, because an attacker would only get ciphertext.
6. **Treat storage servers as Tier 0** when they hold domain controller VMs, and apply the same admin and monitoring controls as for the domain controllers themselves.

<figure>
  <img src="/assets/images/experimental/iscsi-target-server-attack-scuzzy-defense-layers.svg" alt="Four defensive layers for iSCSI Target Server: segmentation, CHAP, IPsec and disk encryption" width="1200" height="675" loading="lazy">
  <figcaption>Any one layer breaks the published chain; segmentation and CHAP together remove it entirely. Based on SpecterOps and Pentest Partners advice.</figcaption>
</figure>

## How does it compare with other Windows relay and trust attacks?

The iSCSI technique belongs to a family of attacks where a Windows service trusts something an attacker can supply. The recent [LDAP signing bypass through NTLM relay](/experimental/ldap-signing-bypass-cve-2026-70229-ntlm-relay/), also from SpecterOps, abused how a domain controller tracks identity within a signed session. [IPP coercion](/experimental/ipp-coercion-windows-ntlm-relay-wsd-port-monitor/) abused printer discovery to force authentication.

The key difference is that both of those were software flaws with patches. The iSCSI weakness is a deployment choice, so no update will ever close it. It only goes away when someone changes the configuration, which is why it is easy to miss in patch-driven programmes.

## What is still unknown?

- **How many targets lack CHAP.** SpecterOps counted hosts with the role, not unauthenticated targets.
- **Why the service registers an SPN.** Foster suspects DCOM but says he has not confirmed it.
- **Microsoft's position.** The post mentions no report to Microsoft, no MSRC case and no plan to change defaults or setup guidance.
- **Write access.** scuzzy is read-only by design, and the post does not discuss writing to a disk. Defenders should assume an unauthenticated session with write rights could alter data, but that is not demonstrated in the sources.
- **In-the-wild use.** Neither source reports attackers using this technique in a real intrusion.

## The bottom line

The iSCSI Target Server attack needs no exploit, only a missing CHAP secret and a computer name an attacker can read from Active Directory. SpecterOps found the role in about half the tenants it checked. If your clusters or backups use Windows iSCSI targets, block TCP 3260 from user networks and turn on CHAP this week; no patch will do it for you.

## Sources

- [SpecterOps: Mi Scusi, My SCSI: Abusing iSCSI Target Server (Garrett Foster, 4 November 2026)](https://specterops.io/blog/2026/11/04/unauthenticated-iscsi-target-server/)
- [Pentest Partners: An interesting route to domain admin, iSCSI (Andrew Tierney, May 2016)](https://www.pentestpartners.com/security-blog/an-interesting-route-to-domain-admin-iscsi/)
- [GitHub: garrettfoster13/scuzzy](https://github.com/garrettfoster13/scuzzy)
- [GitHub: skelsec/adiskreader](https://github.com/skelsec/adiskreader)
- [Microsoft Learn: iSCSI Target Server overview](https://learn.microsoft.com/en-us/windows-server/storage/iscsi/iscsi-target-server)
- [Microsoft Learn: iSCSI target boot overview](https://learn.microsoft.com/en-us/windows-server/storage/iscsi/iscsi-boot-overview)
- [Microsoft Learn: Set-IscsiServerTarget](https://learn.microsoft.com/en-us/powershell/module/iscsitarget/set-iscsiservertarget)
- [Microsoft Learn: Get-IscsiServerTarget](https://learn.microsoft.com/en-us/powershell/module/iscsitarget/get-iscsiservertarget)
- [SpecterOps Digest: November 2026](https://specterops.io/newsletters/november-2026/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
