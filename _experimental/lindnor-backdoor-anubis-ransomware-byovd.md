---
title: "Lindnor Backdoor: 13 EDR Killers in an Hour, Then Anubis"
short_title: "Lindnor Backdoor"
description: "The Lindnor backdoor hid on two SQL Servers before Anubis ransomware operators dropped 13 EDR killers and 5 vulnerable drivers in about an hour. How to hunt it."
date: 2026-11-30
order: 127
image: /assets/images/experimental/lindnor-backdoor-anubis-ransomware-byovd.png
image_alt: "Lindnor backdoor and Anubis ransomware attack chain with EDR killers and vulnerable drivers"
tags: [Lindnor backdoor, Anubis ransomware, BYOVD, EDR killers, Symantec, threat intelligence, ransomware detection]
tldr:
  - "Symantec found a previously undocumented backdoor, Backdoor.Lindnor, on the only two Microsoft SQL Servers in an October 2026 ransomware attack on a US organisation."
  - "Within about an hour the attackers dropped at least 13 security-killing executables, 11 of them never published before, plus five signed but vulnerable drivers for kernel access."
  - "They also registered AnyDesk to run in Safe Mode with Networking, a window where most security software is not fully running. The Anubis payload was blocked and no files were encrypted."
  - "Lindnor also turned up at two unrelated organisations with no ransomware, so treat a Lindnor hit as an early warning rather than a finished incident."
faq:
  - q: "What is the Lindnor backdoor?"
    a: "Backdoor.Lindnor is a custom Windows backdoor that Symantec disclosed on 5 November 2026. It runs as a service, reports host details such as computer name, user, domain and logon server, and talks to a primary and a fallback command server over port 443."
  - q: "Which ransomware is linked to Lindnor?"
    a: "In the attack Symantec analysed, the final payload was Anubis ransomware, saved as iservice.exe. Symantec says Anubis is developed by a group it tracks as Hawkmoth, which runs an affiliate programme, so the people who deployed it may be an affiliate rather than the developers."
  - q: "What is Anubis ransomware?"
    a: "Anubis is a ransomware-as-a-service operation that appeared in December 2024 as a rebrand of the Sphinx ransomware. It encrypts files with the .anubis extension and also has an optional wipe mode that empties file contents so they cannot be recovered."
  - q: "Why did the attackers use Safe Mode?"
    a: "They added AnyDesk to the Windows SafeBoot Network registry key so remote access would still work if the machine rebooted into Safe Mode with Networking. Symantec notes that security software generally does not fully run in Safe Mode, which gives attackers room to load drivers and kill defences."
  - q: "What drivers were used in the Lindnor attack?"
    a: "Symantec lists five driver files: havoc.sys, monprocessex.sys, xhunter1.sys, bdapiutil64.sys and fly.sys. It describes them as signed, vulnerable and publicly known, which is the classic bring your own vulnerable driver (BYOVD) pattern."
  - q: "How do I detect Lindnor on my network?"
    a: "Search for the Symantec hashes and the two published domains, then hunt for new services whose binaries sit in fake Chrome or VMware folders on SQL Servers. Also alert on AnyDesk entries under the SafeBoot registry key and on new kernel driver services that match vulnerable driver lists."
  - q: "Were any files encrypted in the Lindnor attack?"
    a: "No. Symantec says the Anubis payload was blocked and found no evidence that any files were encrypted. Two of the 13 security killers, huntreagent.exe and s1.exe, were not blocked but were also not available for analysis."
  - q: "How does Anubis usually get in?"
    a: "Symantec could not identify the entry point in this case. Arctic Wolf reported in June 2026 that Anubis intrusions it handled started with valid VPN credentials or exploitation of CitrixBleed 2 (CVE-2025-5777), while Trend Micro's 2025 analysis described spear-phishing."
---

Most ransomware crews buy their access tools off the shelf. The Anubis affiliate behind an October 2026 attack on a US organisation brought its own backdoor, then dropped 13 security killers and five vulnerable drivers in roughly an hour.

In short: the Lindnor backdoor is a previously unknown Windows implant that Symantec found on two Microsoft SQL Servers ahead of an Anubis ransomware attempt, and the right response to finding it is to treat it as the first stage of a ransomware intrusion, not as a standalone malware alert.

The Symantec Threat Hunter Team published its analysis on 5 November 2026. The encryption stage was blocked. This article walks through what happened, why the Safe Mode trick matters, how this attack compares with other Anubis and BYOVD cases, and what defenders should hunt for.

* TOC
{:toc}

## What is the Lindnor backdoor?

Backdoor.Lindnor is a custom Windows backdoor that runs as a service and gives an operator a persistent foothold. Symantec named it after finding it on two machines in a ransomware intrusion, and they turned out to be the only two Microsoft SQL Servers among the affected systems.

On first contact, Lindnor sends its operator a profile of the host: process ID, operating system version, its own file path, computer name, user name, domain and logon server. That is the information an operator needs to decide whether a box is worth more effort.

It talks to a primary command and control (C2) server and a fallback, both over port 443. C2 is the infrastructure an attacker uses to send commands to implanted machines and receive data back.

### How it hides

Lindnor did not use one fixed name. On one SQL Server it ran as healthcontroller64.exe inside a folder made to look like a Chrome component unpacker directory. On the other it ran as svchelper.exe inside a VMware folder. Symantec's indicator list ties three file hashes to Lindnor under five names in total: healthcontroller64.exe, svchelper.exe, powerhost.exe, eventwatcher.exe and volumeproxy.exe.

The pattern is simple but effective: a service binary in a vendor-looking path, on a server that admins rarely inspect by hand.

### Why a custom backdoor is unusual

Symantec calls custom backdoors uncommon in ransomware attacks and says few operators build their own. Most affiliates lean on legitimate remote tools, commercial frameworks or open-source C2. A private implant suggests either a better-resourced affiliate or tooling shared across several operations.

## What happened in the October 2026 attack?

Symantec could not identify how the attackers got in. The first sign of trouble was Lindnor itself, already running on the two SQL Servers. From there, the intrusion moved fast.

<figure>
  <img src="/assets/images/experimental/lindnor-backdoor-anubis-ransomware-byovd-attack-chain.svg" alt="Seven-stage attack chain from Lindnor on SQL Servers to a blocked Anubis ransomware payload" width="1200" height="675" loading="lazy">
  <figcaption>Every stage before the ransomware itself was about keeping access and switching off defences. Data: Symantec Threat Hunter Team.</figcaption>
</figure>

### Step 1: remote access and a local account

The attackers installed AnyDesk, a legitimate remote desktop product, and created a new local user that they added to a local group. Using legitimate remote management tools gives attackers a second way back in that blends with normal IT activity.

### Step 2: preparing Safe Mode

A small tool named safemode.exe ran a reg.exe command that added AnyDesk under the Windows SafeBoot Network registry key. Software listed there is allowed to start when Windows boots into Safe Mode with Networking.

Symantec points out that security software generally does not fully run in Safe Mode. If the attackers reboot a machine into that mode, they keep remote access while most defences are asleep, which is an ideal moment to load drivers and tamper with security products.

### Step 3: the flood of security killers

In roughly one hour, the attackers dropped at least 13 executables designed to terminate security products. Symantec says 11 of the 13 had never been published before. Names in the indicator list include bdr.exe, hwaudioch.exe, gibformin.exe, gibfor.exe, g.exe, backup.exe, rustr.exe, test.exe and xs.scr.

Two of them, gbbsym.exe and symgooq.exe, pretend to be Symantec software. Both accept a flag that lists kernel callbacks through a loaded driver and another that lists and removes them; the observed command lines used the removal option. Kernel callbacks are hooks security products register with Windows so the kernel tells them when processes start, threads are created or images load. Removing them blinds the product without killing its process.

<figure>
  <img src="/assets/images/experimental/lindnor-backdoor-anubis-ransomware-byovd-stats.svg" alt="Four headline figures: 13 security killers, 11 previously unseen, 5 drivers, 0 files encrypted" width="1200" height="675" loading="lazy">
  <figcaption>The attackers brought a large, mostly new toolkit, yet the encryption stage still failed. Data: Symantec Threat Hunter Team.</figcaption>
</figure>

### Step 4: five vulnerable drivers

The killers relied on five signed but vulnerable drivers: havoc.sys, monprocessex.sys, xhunter1.sys, bdapiutil64.sys and fly.sys. Symantec describes them as publicly known. Symantec does not name the vendors that originally shipped them.

This is bring your own vulnerable driver (BYOVD): an attacker with administrator rights installs a legitimately signed driver that has a known flaw, then abuses it to run code or issue commands with kernel privileges. Windows trusts the signature, so the driver loads unless a blocklist or application control policy stops it.

### Step 5: the Anubis payload

The final payload was iservice.exe, an Anubis ransomware binary. When it succeeds, it appends .anubis to encrypted files and leaves ransom notes named restore files.txt and restore files.html. The note claims data was downloaded and threatens publication if talks fail.

Here it did not succeed. Symantec says all the dropped tools were blocked except huntreagent.exe and s1.exe, which were not available for analysis and may have been used to load the drivers. The ransomware was blocked and there was no evidence any files were encrypted.

## Who is behind Anubis ransomware?

Symantec says Anubis is developed by a group it tracks as Hawkmoth, which emerged in December 2024 as a rebrand of the Sphinx ransomware. Symantec adds that the payload looks largely unchanged from Sphinx apart from branding.

Trend Micro's June 2025 analysis lines up with that history. It found Sphinx samples that were highly similar to Anubis, differing mainly in the ransom note routine, and traced Anubis's public launch on the RAMP forum to February 2025.

<figure>
  <img src="/assets/images/experimental/lindnor-backdoor-anubis-ransomware-byovd-timeline.svg" alt="Timeline of Anubis ransomware from its Sphinx rebrand in 2024 to the Lindnor report in 2026" width="1200" height="675" loading="lazy">
  <figcaption>Anubis has added new tooling over two years without changing much of its encryptor. Data: Trend Micro, Arctic Wolf, Symantec.</figcaption>
</figure>

### Affiliates, not one crew

Anubis is ransomware as a service (RaaS): developers rent the encryptor and leak site to affiliates who carry out the intrusions. Symantec notes that, because of this model, Anubis attacks may be carried out by different groups of affiliates. It does not tie the Lindnor intrusion to a named affiliate, and neither should anyone else on current evidence.

### How active is it?

Symantec counts about 96 Anubis victims claimed in the past 12 months, with 52% in the United States, and says the US targeting fits the group's previous behaviour. Victim counts drawn from leak sites differ between trackers and over time, so treat that number as Symantec's snapshot.

### The wipe mode

Trend Micro documented an optional wipe mode, triggered by a command-line parameter, that empties file contents so files remain listed but shrink to zero bytes. Symantec also notes the wiper option. A wiper turns a ransom negotiation into a threat of permanent loss, which makes offline backups more important than usual.

## How does this compare with other Anubis attacks?

The Lindnor case adds a custom backdoor and a large BYOVD kit to an operation already known for heavy use of legitimate tools. The table sets the published Anubis cases side by side.

| Report | Entry point | Notable tooling | Outcome |
|---|---|---|---|
| Trend Micro, June 2025 | Spear-phishing (as described) | Encryptor with wipe mode, shadow copy deletion | Analysis of samples and seven early leak site victims |
| Arctic Wolf, 30 June 2026 | Valid VPN credentials; CitrixBleed 2 (CVE-2025-5777) | ScreenConnect, Zoho Assist, MeshAgent, cloudflared, rclone, Mimikatz | Incident response cases |
| Symantec, July 2026 attack | Not stated in the Lindnor report | Four exfiltration tools: MEGAsync, WinSCP, FileZilla, S3 Browser | Symantec calls four exfil tools in one attack unusual |
| Symantec, October 2026 (Lindnor) | Not identified | Lindnor backdoor, 13 security killers, 5 drivers, AnyDesk in Safe Mode | Payload blocked, no encryption |

The common thread is redundancy. Each report shows several remote tools, several exfiltration tools or several driver options in one intrusion. Anubis affiliates plan for some of their tools to be caught.

### Compared with the GodDamn EDR killer

The closest recent comparison is the [GodDamn EDR killer that carries 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/). GodDamn packs its drivers into one program that keeps trying until one loads. The Lindnor attackers did the opposite: many small, mostly unpublished executables and five drivers. Both approaches aim at the same weakness, a defence that relies on recognising one known file.

| | Lindnor / Anubis | GodDamn edr.exe |
|---|---|---|
| Driver count | 5 | 61 |
| Packaging | 13 separate executables | One Go binary |
| New tooling | 11 of 13 unpublished | Most drivers already in LOLDrivers |
| Extra trick | AnyDesk in Safe Mode, callback removal | Kill loop every 60 to 209 milliseconds |

## Who is affected and how do you check exposure?

Any Windows estate is a candidate, but this case points to a few specific places to look first.

- **SQL Servers.** Lindnor sat on the only two SQL Servers among the affected machines. Database servers often run broad service accounts, are patched cautiously and get less endpoint attention than workstations.
- **Organisations with Lindnor but no ransomware.** Symantec saw the backdoor at two other, unrelated organisations where no ransomware activity was identified. If you find Lindnor, assume someone may be planning the next step.
- **Estates without driver blocking.** If your machines will load any signed driver, the five drivers in this case, or the dozens in other kits, will load too.

<figure>
  <img src="/assets/images/experimental/lindnor-backdoor-anubis-ransomware-byovd-ioc-breakdown.svg" alt="Bar chart of Symantec's 24 file indicators split into tools, drivers, backdoor and ransomware" width="1200" height="675" loading="lazy">
  <figcaption>Most of the published indicators are the security killers and remote tools, not the backdoor itself. Data: Symantec.</figcaption>
</figure>

Start with Symantec's indicator list: 24 file hashes (3 Lindnor, 1 Anubis, 5 drivers and 15 other tools including the AnyDesk files) and two domains, one of them msrcontrib[.]com. Sweep EDR telemetry, proxy and DNS logs for them, but remember that 11 of the 13 killers were brand new, so the next intrusion will probably use different hashes.

## How do you detect the Lindnor backdoor?

Detection should focus on behaviour, because the file names and hashes are cheap for the attacker to change.

### Endpoint and Windows logs

- **New services from odd paths.** Alert on Windows event ID 7045 (System log) and 4697 (Security log) for services whose binary lives in a Chrome, VMware or other vendor-looking folder that the real vendor did not install. Daily CyberSecurity's write-up recommends exactly this audit for Chrome and VMware paths.
- **Server processes beaconing on 443.** A new service on a SQL Server making regular outbound HTTPS connections to an unfamiliar domain deserves a look, especially when it has a fallback destination.
- **SafeBoot changes.** Any write under the SafeBoot Network or Minimal registry keys outside a change window is suspicious. An AnyDesk entry there is a strong signal.
- **Remote tools on servers.** AnyDesk, or any remote desktop product your IT team does not use, appearing on a database server, together with a new local account added to a group.

### Driver and EDR tampering signals

- New kernel driver services that match the [LOLDrivers](https://www.loldrivers.io/) catalogue or Microsoft's vulnerable driver blocklist.
- Many short-lived executables launched in sequence by the same account, each followed by security agents stopping or losing telemetry.
- Processes that claim to be your security vendor's software but run from the wrong folder or are unsigned.
- A sudden drop in kernel telemetry from a host that is otherwise online. Removed callbacks look like silence, not a crash.

### ATT&CK mapping

Symantec's report does not publish ATT&CK IDs. Trend Micro's Anubis analysis maps the encryptor to phishing (T1566), access token manipulation (T1134.002), inhibit system recovery (T1490), service stop (T1489) and data encrypted for impact (T1486). Our own mapping of the Lindnor stages, based on Symantec's description, is: Windows service persistence (T1543.003), remote access software (T1219), local account creation (T1136.001), Safe Mode boot (T1562.009), disable or modify tools (T1562.001) and web protocols for C2 (T1071.001).

## How do you stop Lindnor-style ransomware attacks?

1. **Block vulnerable drivers.** Turn on Microsoft's vulnerable driver blocklist and, where you can, an App Control for Business policy that only allows drivers you need. Daily CyberSecurity also recommends the Microsoft blocklist for this case.
2. **Turn on tamper protection** in your endpoint product and alert when it is disabled. Make sure your EDR can report removed kernel callbacks.
3. **Watch the SafeBoot keys.** Alert on, or block through policy, changes to SafeBoot registry entries, and treat an unexpected reboot into Safe Mode as an incident.
4. **Control remote access software.** Allow one approved remote tool, block the rest by hash or publisher, and alert on any remote desktop product on servers.
5. **Harden SQL Servers.** Restrict outbound internet access from database servers, review their service accounts and give them full EDR coverage.
6. **Close the usual Anubis doors.** Enforce MFA on VPN, review logins from hosting providers and patch NetScaler for CitrixBleed 2, the entry points Arctic Wolf reported.
7. **Keep offline backups.** Because Anubis has a wipe mode, paying may not bring data back. Test restores from backups the attacker cannot reach.

If you do find Lindnor, isolate the host from the network rather than rebooting it. The attackers prepared Safe Mode for a reason, and a reboot could hand them the window they wanted.

For more on how attackers blind endpoint tools without drivers, see our piece on [process parameter poisoning and EDR evasion](/experimental/process-parameter-poisoning-p3-edr-evasion/), and for the wider ransomware picture, the [Q3 2026 ransomware reports compared](/experimental/q3-2026-ransomware-reports-qilin-gentlemen/).

## What is still unknown?

- **Initial access.** Symantec could not identify how the attackers got in, so there is no CVE or credential source to patch for this specific case.
- **Who runs Lindnor.** It is not clear whether Lindnor belongs to one Anubis affiliate, to Hawkmoth itself, or to someone who sells access. Its presence at two other organisations without ransomware leaves all three open.
- **The two unanalysed tools.** huntreagent.exe and s1.exe ran but were not available for analysis, so their exact role is a guess.
- **Driver origins.** Symantec does not name the vendors behind the five drivers, which makes it harder to check whether your blocklist version covers each one.
- **Victim counts.** Symantec counts about 96 Anubis victims in a year. Other trackers publish different figures, and leak site counts are claims, not confirmed incidents.

## The bottom line

The Lindnor backdoor shows an Anubis affiliate investing in private tooling: a custom implant on SQL Servers, 11 new security killers and a Safe Mode fallback. The attack still failed because the endpoint product blocked the payload. Defenders who block vulnerable drivers, watch the SafeBoot keys and treat a new service on a database server as a ransomware precursor can stop the same playbook before the encryption stage.

## Sources

- [Symantec Threat Hunter Team: New Lindnor Backdoor and Glut of Security Killers Used in Ransomware Attack on U.S. Org](https://www.security.com/threat-intelligence/lindnor-new-backdoor-anubis-ransomware)
- [Daily CyberSecurity: Lindnor backdoor, Anubis ransomware and BYOVD](https://securityonline.info/lindnor-backdoor-anubis-ransomware-byovd/)
- [Trend Micro: Anubis, a closer look at an emerging ransomware](https://www.trendmicro.com/en/research/25/f/anubis-a-closer-look-at-an-emerging-ransomware.html)
- [Arctic Wolf Labs: From CitrixBleed 2 to Cloudflared, the tools and techniques behind Anubis ransomware attacks](https://arcticwolf.com/?p=133342)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
