---
title: "Contracon Ransomware: 238 FortiGate Firewalls Exposed"
short_title: "Contracon Ransomware"
description: "Contracon ransomware: an exposed affiliate server held admin sessions for 238 FortiGate firewalls and a forticloud-sync backdoor that rebuilds itself every day."
date: 2026-12-11
order: 381
image: /assets/images/experimental/contracon-ransomware-fortigate-forticloud-sync-backdoor.png
image_alt: "Contracon ransomware summary card showing 238 compromised FortiGate firewalls in 27 countries"
tags: [Contracon ransomware, FortiGate, The Gentlemen, Krybit, ransomware, threat intelligence, VMware ESXi]
tldr:
  - "SOCRadar reported on 10 December 2026 that a ransomware affiliate left its staging server open to the internet, exposing stolen admin sessions for 238 FortiGate firewalls in 27 countries."
  - "The encryptors on the server carry the previously unknown Contracon brand, but SOCRadar found they are rebuilt versions of The Gentlemen ransomware, and data theft used Krybit's exfiltration client."
  - "18 firewall configurations held an automation stitch called 'Automatically Syncing' that recreates a super_admin account named forticloud-sync every day, so a password reset alone does not remove the attacker."
  - "Nine organisations had their networks breached. FortiGate owners should hunt for the stitch and the account, rebuild affected devices and rotate every admin, VPN and LDAP credential."
faq:
  - q: "What is Contracon ransomware?"
    a: "Contracon is the brand on two previously unreported encryptors, one for VMware ESXi and one for Windows, found on an exposed attacker server. SOCRadar says both are rebranded builds of The Gentlemen ransomware and assesses Contracon as one affiliate's own label rather than a separate gang."
  - q: "Is Contracon related to The Gentlemen ransomware?"
    a: "Yes, at the code level. SOCRadar found the Contracon ESXi locker matches a known Gentlemen sample at all 39 function addresses, and the Windows locker is a newer build of the same Go codebase. That shows shared tooling, not proof that The Gentlemen ran the attacks."
  - q: "What is the forticloud-sync backdoor on FortiGate?"
    a: "It is a rogue super_admin account named forticloud-sync. An automation stitch called 'Automatically Syncing' runs daily at 15:30 and recreates the account with a fixed password, so deleting it or changing its password only works until the next day."
  - q: "How do I check my FortiGate for the Contracon backdoor?"
    a: "Review automation stitches, triggers and CLI scripts for the names 'Automatically Syncing' and 'Forticloud-Sync', list all super_admin accounts, look for webhook actions posting to outside hosts, and check logs for configuration exports from unknown IP addresses."
  - q: "How did the attackers get into the FortiGate firewalls?"
    a: "Nobody knows yet. SOCRadar found no exploit or brute-force tooling on the server. The backdoor account names match those seen in 2025 mass exploitation of CVE-2024-55591 and CVE-2025-24472, but that is a naming match, not evidence this operator used those flaws."
  - q: "Which organisations were hit by Contracon?"
    a: "SOCRadar names Main Place Mall in Malaysia and Excellentiam in Colombia, and describes a Chinese textile manufacturer, an Indonesian airport operator, a Malaysian agro-industrial company, a US discount retailer and companies in the UAE, the Philippines and France."
  - q: "Can files encrypted by Contracon be recovered?"
    a: "The encrypted parts cannot be decrypted without the attacker's key. SOCRadar notes the ESXi locker was run with an ultrafast mode that encrypts only about 1 percent of each large file, so much of a large VM disk may be recoverable with data recovery tools."
  - q: "What is Krybit?"
    a: "Krybit is a ransomware brand with a leak site and an affiliate programme. In this case the operator used Krybit's exfiltration client, kry.exe, to upload stolen files to Krybit's server, and Krybit later listed Main Place Mall on its leak portal."
---

A ransomware affiliate served its entire working folder from an unauthenticated Python web server, and anyone who found the port could download it. Inside were logged-in admin sessions for 238 FortiGate firewalls, a backdoor that rebuilds itself every day, and two encryptors carrying a brand no one had seen before: Contracon.

In short: Contracon ransomware is the private label of a single affiliate who used stolen FortiGate admin access to break into corporate networks, steal data with Krybit's tooling and encrypt VMware ESXi hosts with rebuilt versions of The Gentlemen ransomware. The findings were first reported on 10 December 2026 by the SOCRadar Threat Research Unit, and BleepingComputer covered them the same day with additional comments from SOCRadar researcher Faruk Sener.

This article explains what Contracon is, how the forticloud-sync backdoor works, how the attack moved from a firewall to a hypervisor, who was hit, and what FortiGate, VMware and Windows administrators should check today.

* TOC
{:toc}

## What is Contracon ransomware?

Contracon is the name on two encryptors, one for VMware ESXi and one for Windows, recovered from the exposed server. An encryptor, or locker, is the part of a ransomware operation that actually scrambles the victim's files. SOCRadar says neither sample had been reported publicly before.

Contracon has no leak site and no victim list that SOCRadar could find. The researchers therefore assess it as one affiliate's own branding rather than an independent group, while allowing that it could be a new brand whose leak site is not live yet. BleepingComputer describes it as possibly a side project by an affiliate or someone linked to The Gentlemen.

The real story is the supply chain behind the name. SOCRadar maps four brands to the server, with very different strength of evidence:

| Brand | Role in this campaign | Evidence | SOCRadar confidence |
|---|---|---|---|
| Contracon | Label on both encryptors and the ransom contact | Ransom note name, file marker, ESXi banner, Proton Mail and Tox contact | High |
| The Gentlemen | Source code of both encryptors and drivers for the EDR killer | Code comparison, six byte-identical drivers, one shared victim | High |
| Krybit | Exfiltration client and leak portal | Client prepared against a victim later listed by Krybit | High |
| Netrunner | Listed one of the same victims earlier | One shared victim, no Netrunner tools on the server | Low |

<figure>
  <img src="/assets/images/experimental/contracon-ransomware-fortigate-forticloud-sync-backdoor-key-figures.svg" alt="Four headline figures from the exposed Contracon ransomware server, led by 238 FortiGate sessions" width="1200" height="675" loading="lazy">
  <figcaption>The firewall access dwarfs the number of confirmed breaches, which is why remediated devices still matter. Data: SOCRadar Threat Research Unit.</figcaption>
</figure>

### Who is The Gentlemen?

The Gentlemen is a ransomware operation that SOCRadar's tracking shows listing 1,020 victims since 30 March 2026. It rents its tools to affiliates, and ESET has reported that the group supplies EDR killers to them. We covered an earlier Gentlemen claim in [NVIDIA's investigation into Gentlemen ransomware breach claims](/experimental/nvidia-breach-claim-gentlemen-ransomware/).

### Who is Krybit?

Krybit is a newer ransomware brand that SOCRadar counts at 202 leak site listings since 30 March 2026. Its leak site advertises an affiliate programme with an 80/20 revenue split. This operator used only Krybit's exfiltration client and leak portal, not its lockers.

## How was the Contracon server discovered?

The operator ran Python's built-in `http.server` on the folder `/tmp`, first on port 8888 and later on port 8080, with no login and directory listing switched on. Every file in that folder, including tools, victim configurations, credential dumps and the web server's own access log, could be read by anyone who reached the port.

SOCRadar describes two phases. From 3 to 6 October 2026 the server on port 8888 held credential harvesting tools and early reconnaissance. After a restart it ran on port 8080 from 6 to 7 October, holding exfiltration tools, ransomware deployment kits and internal files from a breached retailer.

The server, at 185.103.164[.]75, is a virtual machine hosted by AlexHost (AS200019). Passive DNS shows its reverse DNS record changing to cling[.]com between 14 and 18 September 2026, matching the operator's own hostname.

<figure>
  <img src="/assets/images/experimental/contracon-ransomware-fortigate-forticloud-sync-backdoor-timeline.svg" alt="Timeline from the 2025 Mora_001 backdoor accounts to the December 2026 SOCRadar report" width="1200" height="675" loading="lazy">
  <figcaption>The server was only open for about five days, but that was enough to expose months of firewall access. Data: SOCRadar, BleepingComputer.</figcaption>
</figure>

## How does the forticloud-sync backdoor work?

The backdoor abuses FortiOS Automation Stitches, a legitimate feature that pairs a trigger with an action so administrators can automate routine tasks. SOCRadar likens it to a cron job scheduler on the firewall.

In this campaign a stitch named "Automatically Syncing" uses a trigger called "Forticloud-Sync" that fires every day at 15:30. It runs a CLI script that creates an administrator account named forticloud-sync with the super_admin profile and a fixed password. If a defender deletes the account or changes its password, the stitch puts it back the next day.

The stitch hides behind a trigger description copied from an official Fortinet support document, so it reads like a normal cloud sync job. Of the 60 exported configurations, 18 had the stitch enabled.

### The aggressive variant

One device carried a harsher version. It fires one hour after any administrator changes the configuration, restores two super_admin accounts and re-enables WAN access to HTTPS, SSH, SNMP and FortiManager. In practice, the moment an admin touches the firewall to clean it up, the backdoor schedules its own return.

### Using the firewall itself to steal data

On a device in Mozambique the operator also tested stitches named exfil-config and add-admin-user that call the firewall's own API and post data to 109.104.134[.]209/exfil and a webhook[.]site endpoint. The same IP appears on another device as an unused address object named PENTEST_SRC. SOCRadar treats it as suspected attacker infrastructure.

### How passwords were pulled from the configurations

The server held `fg_decrypt_74.py`, a short Python script that decrypts the encrypted values in exported FortiGate configurations using FortiOS's publicly known static keys. Run against the 60 configurations, it recovers stored VPN user passwords and LDAP bind secrets. An LDAP bind secret is the password the firewall uses to query Active Directory, which makes it a direct route into the domain.

## How did the attackers get FortiGate admin access?

This is the biggest open question, and the sources are clear that it is unanswered. "There is no exploit or brute-force tooling present on the server," Sener told BleepingComputer.

What the server does show is how access was used. SOCRadar found 316 cookie jars holding FortiGate admin session tokens from successful logins to 238 devices. Sener said the configurations were exported between early September and 6 October 2026.

The two accounts of how many exports used the backdoor differ. SOCRadar's report says 17 of the 18 stitch configurations were exported by the forticloud-sync account itself. Sener told BleepingComputer that 34 of 59 configurations were exported with planted accounts using service-impersonating names such as forticloud-sync. The second figure appears to count all planted accounts, not only those with the stitch.

### The Mora_001 connection

The account name and the daily persistence cycle match a March 2025 Forescout report on a threat actor tracked as Mora_001, which deployed SuperBlack ransomware after exploiting FortiOS authentication bypass flaws CVE-2024-55591 and CVE-2025-24472. Fortinet patched both in early 2025.

Sener stressed that this is a naming match. It suggests the access may trace back to that exploitation wave, or that the technique was copied, but it is not evidence that the Contracon operator exploited those flaws itself. SOCRadar also notes that leaked Gentlemen data describes a large pool of compromised FortiGate devices, which points to access collected over time.

## How did the attack move from firewall to ESXi?

Once inside a FortiGate, the affiliate ran the whole intrusion itself. SOCRadar found no sign that access was handed between separate crews.

<figure>
  <img src="/assets/images/experimental/contracon-ransomware-fortigate-forticloud-sync-backdoor-attack-chain.svg" alt="Eight-stage Contracon ransomware attack chain from FortiGate admin login to ESXi encryption" width="1200" height="675" loading="lazy">
  <figcaption>Every stage after the firewall relied on credentials the firewall itself gave up. Data: SOCRadar Threat Research Unit.</figcaption>
</figure>

### Domain takeover

The operator connected over SSL-VPN or existing site-to-site IPsec tunnels with the recovered credentials. It then enumerated Active Directory, extracted DPAPI secrets, dumped LSASS memory and exported the NTDS database, the file that holds every domain password hash. In at least one victim it read mailboxes over IMAP.

### vCenter and the VM disk trick

At an Indonesian airport operator, a FortiGate rule forwarded the internal vCenter server to the internet. With vCenter admin credentials, the operator used vCenter's datastore file API to read and write virtual machine disk files directly, without logging in to the guest or powering it off.

SOCRadar describes scripts that overwrite the root password hash inside a running Linux VM's disk, and a Windows equivalent that reads NTFS over HTTPS. That one targeted a jump host running a Delinea Secret Server vault, the company's store of privileged passwords.

### Backup and storage targeting

Ransomware crews go after backups first so victims cannot restore. The server held tooling or proof-of-concept code for these flaws:

| CVE | Product | What SOCRadar found |
|---|---|---|
| CVE-2024-40711 | Veeam Backup and Replication | Toolkit staged against a victim's Veeam server |
| CVE-2023-27532 | Veeam Backup and Replication | Public proof of concept cloned |
| CVE-2025-36604 (assessed) | Dell Unity storage | Commands ran; CVE match is SOCRadar's assessment |
| CVE-2024-10441 | Synology DSM | Three attempts, no evidence of success |
| CVE-2023-20867 | VMware Tools | Scripts prepared, no sign they ran |
| CVE-2025-52691 | SmarterMail | Public checker present |

### EDR killer

On Windows, the operator delivered `edr.exe` in base64 chunks through four PowerShell stagers, each stealthier than the last. SOCRadar reads the progression as a sign earlier attempts may have been blocked, but labels that an assessment. An EDR killer is a tool that disables endpoint detection and response software before the main attack.

`edr.exe` is a bring-your-own-vulnerable-driver (BYOVD) tool written in Go. BYOVD means loading a legitimately signed but flawed kernel driver to gain kernel-level power. It carries 60 embedded signed drivers and a list of about 410 security process names. Six drivers are byte-identical to those ESET documented in The Gentlemen's EDR-killer suite, including the eb.sys rootkit.

### Exfiltration with Krybit

Krybit's client, `kry.exe`, uploads stolen files from inside the victim network straight to Krybit's server, so stolen data never needs to pass through the staging server. A recorded command shows it prepared against the D: drive of Main Place Mall's domain controller, using five parallel streams and small 5 MB batches. The server holds no output, so the upload itself is not confirmed.

### Encryption

The ESXi locker was staged against 14 hosts of a Chinese textile manufacturer, with scripts that skip vCenter and FortiManager to keep the operator's own access alive. A separate script pushes the ransom note to 29 hosts as the SSH banner, message of the day and ESXi login screen.

The Windows locker can spread through Group Policy or PsExec and wipes logs and execution history before encrypting. Both lockers append `.t3zkep` and drop `README-CONTRACON.txt`.

## Who was affected by Contracon?

SOCRadar graded every victim by the furthest stage of access the evidence shows. The funnel is steep: most of the 238 devices never led further than a stolen session.

<figure>
  <img src="/assets/images/experimental/contracon-ransomware-fortigate-forticloud-sync-backdoor-access-levels.svg" alt="Bar chart of SOCRadar access levels falling from 238 FortiGate sessions to 2 organisations with impact staged" width="1200" height="675" loading="lazy">
  <figcaption>Only two organisations reached the impact stage, but 18 devices carry a backdoor that survives a password reset. Data: SOCRadar.</figcaption>
</figure>

Of the accessed devices, 208 are in Asia, mainly Japan, China, Vietnam, Indonesia and Malaysia, and 15 are in the United States. SOCRadar identified 65 organisations from the configurations. Nine had their networks breached:

| Victim (as SOCRadar describes it) | Country | Furthest stage |
|---|---|---|
| Chinese textile manufacturer | China, Hong Kong, Vietnam | Domain compromise, ESXi encryption kit staged |
| Main Place Mall | Malaysia | Domain compromise, mailbox access, Krybit listing |
| Indonesian airport operator | Indonesia | Domain compromise, vCenter and vault targeting |
| Excellentiam | Colombia | Domain compromise; listed by The Gentlemen in March 2026 |
| Malaysian agro-industrial company | Malaysia | VPN access, domain credential dump |
| US discount retailer | United States | Kerberos material and credential files |
| UAE group, Philippine retailer, French company | UAE, Philippines, France | VPN access only |

Excellentiam is a useful warning. SOCRadar says its device was patched in May 2026 but still carried backdoor accounts added in August and September. Patching the firmware did not remove the attacker's account.

## How does Contracon compare with earlier FortiGate campaigns?

Contracon is not the first campaign to turn FortiGate admin access into ransomware. Here is how it lines up with two earlier cases referenced in the sources:

| | Mora_001 / SuperBlack | FortiBleed | Contracon |
|---|---|---|---|
| Reported | March 2025 (Forescout) | June 2026 (SOCRadar) | December 2026 (SOCRadar) |
| Scale | Not stated in our sources | Over 86,000 FortiGate endpoints | 238 devices, 9 breached organisations |
| Persistence | forticloud-sync style admin accounts, daily cycle | Rogue super_admin accounts | forticloud-sync account rebuilt daily by a stitch |
| Initial access | CVE-2024-55591, CVE-2025-24472 | Not covered here | Unknown |
| Payload | SuperBlack ransomware | Not covered here | Gentlemen-based Contracon lockers, Krybit exfiltration |

The lesson across all three is the same: on a FortiGate, the account list and the automation settings are part of the attack surface, not just the firmware version. For a recent exploited flaw in Fortinet's management layer, see [our FortiManager CVE-2026-147577 explainer](/experimental/fortimanager-cve-2026-147577-auth-bypass-exploited/), and for EDR killers built on the same driver tricks, see [Emperador's SystemKiller](/experimental/emperador-ransomware-systemkiller-edr-killer/) and [GoddAmn's 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/).

## How do you detect Contracon activity?

SOCRadar publishes detection guidance by platform, and the indicators below are drawn from it. The full list, including file hashes, is in the SOCRadar report linked in the sources.

### FortiGate

- Automation stitches, triggers or CLI scripts named "Automatically Syncing" or "Forticloud-Sync".
- Any super_admin account you did not create, especially forticloud-sync.
- Admin logins to `/logincheck` and configuration exports from unrecognised IP addresses.
- Webhook actions posting to outside hosts, stitches named exfil-* or add-admin-*, and address objects such as PENTEST_SRC.
- Virtual IPs that publish vCenter, ESXi or other management services to the internet.

### VMware vCenter and ESXi

- Root API logins followed by the TSM-SSH service starting.
- `tcpdump-uw` running, new cron entries with `@reboot sleep 60` or paths in `/tmp`, files at `/bin/.vmware-authd` and changes to `/etc/rc.local.d/local.sh`.
- Mass VM power-off or kill commands, `README-CONTRACON.txt`, and ransom text in `/etc/issue`, `/etc/motd` or the login screen.

### Windows and Active Directory

- New kernel services loading drivers from hidden `%TEMP%\<number>.tmp` files.
- Scheduled tasks named UpdateSystem, UpdateUser or contracon_system, and Run keys GupdateS or GupdateU.
- New Group Policy objects named "System Update", PsExec running from `C:\Temp\psexec.exe`, and bulk `takeown` and `icacls` permission changes.
- Event log clearing with `wevtutil cl` alongside mass process termination.

### Network

- HTTP POST requests to `/upload` or `/check` with `X-Client-UID` or `X-Token` headers, or bodies starting with the bytes YBRK.
- Connections to 65.108.233[.]211 on port 8443 or to a local Tor proxy on 127.0.0.1:9050 from servers.

### ATT&CK techniques published by SOCRadar

SOCRadar's mapping includes T1078 Valid Accounts, T1133 External Remote Services, T1098 Account Manipulation, T1552.001 Credentials in Files, T1003.003 NTDS, T1068 Exploitation for Privilege Escalation and T1562.001 Disable or Modify Tools.

## What should defenders do now?

1. **Audit every FortiGate today.** Export the configuration and search for automation stitches, triggers and scripts you did not write, and list all super_admin accounts.
2. **Treat a hit as a full compromise.** SOCRadar says removing the stitch is not enough: rebuild the device, rotate all admin, VPN and LDAP credentials, and reissue VPN certificates.
3. **Close the management plane.** Restrict FortiGate admin interfaces to trusted internal hosts, enforce MFA for admins and SSL-VPN users, and remove any virtual IP that exposes vCenter or ESXi.
4. **Rotate downstream secrets.** If a configuration was exported, assume every stored password in it is known, including the LDAP bind account, and check vCenter and backup logs for activity by those identities.
5. **Harden ESXi.** Enable lockdown mode, keep SSH off, turn on execInstalledOnly and rotate vpxuser, ESXi root and vCenter SSO admin credentials after any suspicious activity.
6. **Patch the backup layer.** Apply fixes for the Veeam, Dell Unity and Synology flaws in the table above, and keep backup and storage management on segmented networks.
7. **Block vulnerable drivers.** Turn on Microsoft's vulnerable driver blocklist, HVCI and tamper protection, and alert on new kernel services.
8. **Limit egress.** Domain controllers and file servers should not be able to reach arbitrary internet hosts or Tor.

## What is still unknown?

- **Initial access.** How the operator first obtained FortiGate admin rights is not established. BleepingComputer has asked Fortinet, and no answer was published at the time of writing.
- **Count of backdoored exports.** SOCRadar's report and Sener's quote give different numbers (17 of 18 versus 34 of 59), likely because they count different things.
- **Whether data was stolen.** The Krybit command against Main Place Mall was prepared, but the server holds no output. SOCRadar says the later Krybit listing most likely came from this attempt but calls the link unproven.
- **The ransom note's claims.** The note claims a four-country scope and 8 TB stolen from the textile manufacturer. SOCRadar could not verify either.
- **Who the affiliate is.** The evidence ties tools to The Gentlemen and services to Krybit, but not a person or group. SOCRadar warns against attributing the activity to either gang alone.

## The bottom line

Contracon is less a new ransomware gang than a clear picture of how one affiliate mixes and matches tools: The Gentlemen's lockers, Krybit's exfiltration, and firewall access that may date back to 2025 flaws. The part that matters most for defenders is the forticloud-sync stitch, because it survives password resets and firmware updates. If you run FortiGate, check your automation stitches and admin accounts before you trust a device you already "fixed".

## Sources

- [SOCRadar: Contracon Ransomware Exposed: Affiliate Server Reveals Ties to The Gentlemen and Krybit (10 December 2026)](https://socradar.io/blog/contracon-ransomware-the-gentlemen-krybit/)
- [BleepingComputer: Exposed ransomware server reveals 238 compromised FortiGate firewalls (10 December 2026)](https://www.bleepingcomputer.com/news/security/exposed-ransomware-server-reveals-238-compromised-fortigate-firewalls/)
- [ZeroHour: Exposed server shows Contracon ransomware hit 238 FortiGate firewalls (story aggregation, 10 December 2026)](https://zerohour.day/story/0aa3be27b6ced0a308d315d486a0d65900f1b45e)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
