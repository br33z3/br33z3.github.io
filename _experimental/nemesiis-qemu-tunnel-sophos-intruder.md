---
title: "NemesIIS QEMU Tunnel: The Intruder Behind the Exploiters"
short_title: "NemesIIS QEMU Tunnel"
description: "Sophos found a hands-on intruder inside the NemesIIS wave: SQL injection to Domain Admin, then a hidden QEMU tunnel that stayed live for 34 minutes."
date: 2026-12-19
order: 508
image: /assets/images/experimental/nemesiis-qemu-tunnel-sophos-intruder.png
image_alt: "NemesIIS QEMU tunnel case: a hands-on intruder hid among opportunistic IIS exploiters"
tags: [NemesIIS, CVE-2026-142748, QEMU, SQL injection, Sophos MDR, GOLD ENCOUNTER, incident response]
tldr:
  - "Sophos MDR published a case on 18 December 2026 in which an IIS server that looked like a NemesIIS (CVE-2026-142748) victim was really the target of a separate, hands-on intruder."
  - "The intruder's 360 NemesIIS attempts all failed. It got in with a valid domain account and SQL injection in a custom web page, then reached Domain Admin and Enterprise Admin within a week."
  - "On Day 7 it hid a sing-box tunnel inside a portable QEMU virtual machine started by a SYSTEM task named Chrome. The tunnel was live for 34 minutes before the server was isolated."
  - "Sophos says the QEMU kit appeared in at least four other intrusions since October and that GOLD ENCOUNTER, the group behind PayoutsKing ransomware, may have returned to this technique. It does not name the December intruder."
faq:
  - q: "What is the NemesIIS case that wasn't?"
    a: "It is a Sophos MDR incident report published on 18 December 2026. An organisation's IIS servers showed NemesIIS exploitation, but the serious intrusion came from a different actor who used a stolen domain account and SQL injection, not the NemesIIS flaw."
  - q: "What is NemesIIS?"
    a: "NemesIIS is CVE-2026-142748, an unauthenticated remote code execution flaw in ASP.NET on .NET Framework hosted by Microsoft IIS. Microsoft fixed it in the 8 December 2026 .NET Framework updates. Exploitation makes the w3wp.exe worker compile and run attacker code."
  - q: "How did the attacker use QEMU to hide a tunnel?"
    a: "The attacker ran a portable QEMU build with a 1 GB Alpine Linux disk named dwglo.db, started by a SYSTEM scheduled task called Chrome. Inside the VM, sing-box opened a VLESS over TLS connection and ssh -R created a reverse SOCKS proxy, so the host only showed qemu-system-x86_64.exe."
  - q: "Is GOLD ENCOUNTER behind the NemesIIS QEMU intrusion?"
    a: "Sophos does not say so. It links an earlier QEMU campaign, STAC4713, to PayoutsKing ransomware and GOLD ENCOUNTER, and says newer intrusions suggest the group may have returned to that approach. The December intruder is not named."
  - q: "How do I detect a hidden QEMU virtual machine on Windows?"
    a: "Hunt for qemu-system-x86_64.exe running from a user profile, ProgramData or temp folder, especially as SYSTEM, command lines containing hostfwd= or -netdev user, and scheduled tasks named after browsers or updaters whose action is not the real program."
  - q: "How did the intruder get from SQL injection to domain admin?"
    a: "The web page built SQL from user input, the server allowed SQL logins, and a years-old sysadmin login gave xp_cmdshell under a domain service account. From there the intruder dumped a domain controller's registry hives and later created a Domain Admin account."
  - q: "Does patching NemesIIS stop this kind of intrusion?"
    a: "No. In this case the intruder never needed NemesIIS. Patching closes the IIS flaw, but stolen credentials, an injectable page and enabled xp_cmdshell must be fixed separately, and every credential must be reset after a domain compromise."
  - q: "Why do several attackers end up on the same NemesIIS server?"
    a: "Unpatched IIS servers are found by many scanners at once. Sophos clustered NemesIIS cases from 9 to 17 December into 45 behaviour sets, and 46% of hosts with clustered activity showed more than one set, mostly unrelated actors hitting the same exposed servers."
---

An IIS server lit up with NemesIIS alerts, which during December 2026 usually means a quick exploit, some reconnaissance and maybe a cryptominer. This time the exploit was a decoy: the attacker who mattered had failed with NemesIIS 360 times and walked in through a customer lookup page instead.

In short: Sophos Managed Detection and Response (MDR) reported on 18 December 2026 that a hands-on intruder hid among opportunistic exploiters of NemesIIS (CVE-2026-142748), the ASP.NET flaw in Microsoft IIS. The intruder used a valid domain account and SQL injection, reached Domain Admin, and on Day 7 ran a covert NemesIIS QEMU tunnel inside a hidden Linux virtual machine. The report, by Anthony Bradshaw and Morgan Demboski, was first published on the Sophos blog on 18 December.

The lesson for anyone triaging a mass-exploitation wave: the loud attacker may not be the one that owns your domain.

* TOC
{:toc}

## What is the NemesIIS case that wasn't?

It is a Sophos MDR incident write-up titled "The NemesIIS case that wasn't". Sophos found two independent sets of activity on the same IIS servers in the same week. Opportunistic attackers exploited NemesIIS, ran a few discovery commands and stopped. A separate, persistent intruder never got NemesIIS to work, entered through stolen credentials and SQL injection, and returned twice after defenders cleaned up.

Sophos does not name the victim. It describes internet-facing IIS servers hosting custom applications backed by SQL Server, and the organisation's ConnectWise PSA, a service management platform.

### Background: what is NemesIIS?

NemesIIS is the name for CVE-2026-142748, an unauthenticated remote code execution flaw in ASP.NET on .NET Framework hosted by IIS. Microsoft fixed it in the 8 December 2026 .NET Framework updates. Exploitation makes the IIS worker process, w3wp.exe, compile and run attacker code, so the first sign is usually a burst of vbc.exe (the VB.NET compiler) processes under w3wp.exe.

We covered the flaw itself in our [NemesIIS CVE-2026-142748 explainer](/experimental/nemesiis-cve-2026-142748-iis-asp-net-rce/) and the first days of [mass NemesIIS exploitation](/experimental/nemesiis-exploitation-cve-2026-142748-attacks/). By the time of this report, Sophos says it had seen mass NemesIIS exploitation on more than 1,800 servers.

### Why this report matters now

Most NemesIIS reporting has counted exploited servers. This case shows how that noise can cover a quieter intrusion, and ties it to QEMU tradecraft Sophos associates with a ransomware group.

## How the two attacks overlapped, day by day

<figure>
  <img src="/assets/images/experimental/nemesiis-qemu-tunnel-sophos-intruder-timeline.svg" alt="Timeline of the seven-day intrusion, from failed NemesIIS attempts to the Day 7 QEMU tunnel" width="1200" height="675" loading="lazy">
  <figcaption>The intruder and the NemesIIS exploiters worked the same servers in the same week but never crossed paths (data: Sophos MDR).</figcaption>
</figure>

### Day 1: scan, sign in, fail, switch

At 15:16 UTC the intruder ran a vulnerability scan of about 14,000 requests in 18 minutes against one web server. At 16:13 UTC it used curl to sign in to a custom quote-request application with a valid domain account.

Between 17:51 and 18:06 UTC it sent 360 NemesIIS exploit requests to that application. None succeeded. At 20:51 UTC it switched to thousands of authenticated POST requests against a lookup page, which turned out to be injectable.

### Day 2: the database

On Day 2 at 16:24 UTC the SQL Server's xp_cmdshell feature was switched on, and commands began running nine minutes later. xp_cmdshell is a SQL Server stored procedure that runs operating system commands from inside the database.

### Days 2 and 3: the exploiters arrive

Meanwhile IIS logs show NemesIIS requests from at least 25 IP addresses using at least four tools, with user agents such as nemesiis-cve-2026-142748-poc and nemesiis-go. Seven of those sources made the ConnectWise PSA server compile and run code as SYSTEM, starting at 07:22 UTC on Day 2.

Only three ran commands, and one discovery script accounted for 168 of the server's 188 exploit compiles. After patching, every attempt got an HTTP 400.

### How Sophos told them apart

Sophos matched the timestamp of every exploit compile and command against the IIS requests in flight at that moment. Every compile traced back to the opportunistic exploiters, and none of their IP addresses appeared in the intruder's activity. Sophos cannot rule out that an exploiter passed on stolen secrets, but sees no evidence of it, and the intruder had valid credentials before any NemesIIS exploit succeeded.

## How the SQL injection worked

SQL injection is an attack where input sent to a web page is pasted into a database query, letting the attacker change what the query does. Here the lookup page placed a customer ID from the request inside a quoted string in its query, unescaped.

IIS does not log request bodies by default, so Sophos only saw payloads on Day 6, when the attacker switched to GET requests. They show it going from first test to operating system commands in under two minutes, via a second connection with a privileged SQL login.

<figure>
  <img src="/assets/images/experimental/nemesiis-qemu-tunnel-sophos-intruder-sql-injection-chain.svg" alt="Six-step chain from a valid domain login and an injectable page to Domain Admin" width="1200" height="675" loading="lazy">
  <figcaption>No SQL Server vulnerability was needed: each step was a configuration or coding weakness (data: Sophos MDR).</figcaption>
</figure>

### Five weaknesses, no SQL Server bug

The database ran SQL Server 2016, patched to its last update, but it reached end of support on 14 July 2026. Sophos lists the chain that made the injection work:

- **An unparameterised query** built from user input.
- **Mixed-mode authentication**, so a SQL login name and password were enough to connect.
- **A sysadmin SQL login whose password the attacker knew.** It was years old and never changed. Sophos has not confirmed how it leaked, but five other applications on the same web server stored SQL passwords in plain text in web.config files.
- **xp_cmdshell and ad hoc distributed queries enabled.** Both stayed on from Day 2 to Day 7.
- **A domain service account** running SQL Server, so every command inherited its network access.

## What the intruder did with the SQL Server

Over Days 2 to 4 the intruder ran more than 2,700 commands on one server through xp_cmdshell, moving scripts in as Base64 chunks and reading output back in slices.

### The toolset

Sophos describes three main tools, stored in folders made to look like Microsoft Teams, Mozilla and OneDrive data:

| Component | What it did | Sophos detection |
|---|---|---|
| Python remote access tool (pythonw.exe) | System details, remote commands, file transfer, interactive terminal | Troj/PyRAT-AN |
| JavaScript loader in a modified Deno runtime | Opened a local file service on TCP 39695 | JS/Agent-BMLZ |
| Java process manager (javaw.exe) | Kept the other components running | Java/Agent-BMLY |
| VBScript and PowerShell helpers | Payload checks, port probes, credential tests, hive dumping | VBS/DwnLdr-ADVZ, VBS/Agent-BMLL, Troj/PS-AAY |

The archive carried its own Java runtime and Python 3.14. The intruder also tried GodPotato and PrintSpoofer, and checked for security tools and logging.

### Reaching the domain controller

Through a SYSTEM scheduled task, the intruder dumped a domain controller's SAM and SECURITY registry hives, which hold account hashes and machine secrets, including the controller's own computer account hash. Sophos then isolated servers, reset credentials, rotated KRBTGT twice and blocked infrastructure.

### Day 6: back in as the domain controller

Two days later, after about 35 failed sign-ins, a new IP address authenticated as the domain controller's computer account, using the hash from the stolen hive. Within five hours the intruder created a Domain Admin and Enterprise Admin account, moved to four more servers and pulled fresh tooling from Amazon S3.

## How the NemesIIS QEMU tunnel worked

QEMU is a legitimate open-source machine emulator that can run a full virtual computer as an ordinary Windows process. On Day 7 the intruder used a different existing admin account, changed its password within four minutes of first logging on, and signed in over Remote Desktop to a web server that had been released from isolation at 08:57 UTC less than two hours earlier.

<figure>
  <img src="/assets/images/experimental/nemesiis-qemu-tunnel-sophos-intruder-qemu-tunnel.svg" alt="Six stages of the hidden QEMU virtual machine tunnel built on the web server on Day 7" width="1200" height="675" loading="lazy">
  <figcaption>To the host, the whole tunnel looked like one legitimate QEMU process (data: Sophos MDR).</figcaption>
</figure>

### Four minutes to persistence

In about four minutes the attacker downloaded gloss2.zip (about 147 MB) with Microsoft Edge, extracted a portable QEMU build and a 1 GB virtual disk called dwglo.db into the Administrator profile, created a scheduled task named Chrome that runs as SYSTEM at every startup, and ran it to boot the VM.

### Inside the virtual machine

The disk held a minimal Alpine Linux system with two startup scripts disguised as logging tools. One ran sing-box, an open-source proxy, to open a VLESS connection over TLS to 172.171.121[.]230 on port 443 with a TLS fingerprint imitating Google Chrome. The other ran a reverse SSH session through that link, creating a SOCKS proxy into the internal network. QEMU forwarded the web server's port 32147 to the VM's SSH server.

Twenty-five minutes later the attacker used the VM to open Remote Desktop to the SQL Server. It also installed NeoRouter, a commercial mesh VPN, as a service on another server as a second way back in.

### Why attackers like this setup

The host only shows qemu-system-x86_64.exe, a legitimate binary, the VM restarts after every reboot, and all tooling stays in one disk file. The kit was also ready in advance: guest logs show it was built in November 2025, tested in February 2026 and reconfigured on Day 1.

## How the tunnel was caught

The QEMU detection raised a case at 10:47 UTC on Day 7. ARCH-NemesIIS, an AI investigation agent used by Sophos MDR, picked it up at 10:49 UTC, reconstructed the VM deployment, flagged the credential abuse, and isolated the server and notified the organisation at 11:22 UTC. That cut off the tunnel ten minutes after the attacker had used it to reach the SQL Server.

<figure>
  <img src="/assets/images/experimental/nemesiis-qemu-tunnel-sophos-intruder-by-the-numbers.svg" alt="Four headline figures from the Sophos case: 360 failed attempts, 2,700 commands, 9 unmonitored devices, 34 minutes" width="1200" height="675" loading="lazy">
  <figcaption>The tunnel was live for 34 minutes; most of the damage came from gaps in coverage, not from the exploit (data: Sophos MDR).</figcaption>
</figure>

### What the agent got wrong

Analysts corrected two of the agent's findings: it dated the VM staging several days too early, and it called the Remote Desktop source a monitored device although the Sophos agent had been removed six months earlier. It also routed the case to the NemesIIS queue. Speed came from automation; accuracy still needed people.

## The real problem: nine unmonitored devices

By Day 7 Sophos had found nine devices outside its monitoring: two remote desktop servers, another internal server, two SQL Servers for the ConnectWise applications, three more domain controllers, and one device the organisation still had not identified. That last device used the compromised admin account until two minutes after it was disabled.

The intruder kept returning through those blind spots, and the first endpoint alert on Day 7 came only when the VM started on a protected server.

## Who is behind it? GOLD ENCOUNTER, STAC4713 and PayoutsKing

Sophos does not name the December intruder. It does connect the QEMU kit to earlier work, and the names it uses refer to related things:

- **STAC4713** is Sophos's name for a QEMU-based intrusion campaign first observed in November 2025.
- **PayoutsKing** is a ransomware and extortion operation that Sophos says is highly likely linked to STAC4713.
- **GOLD ENCOUNTER** is the threat group Sophos Counter Threat Unit researchers attribute PayoutsKing to.

Sophos says the group dropped QEMU tunnels by February 2026 and similar tradecraft resurfaced in October. Sophos writes that the newer intrusions "suggest that GOLD ENCOUNTER may have returned" to its earlier approach. It has seen this kit in at least four other intrusions since October, with the same folder and disk naming, startup task and port forwarding, and the same attacker workstation name, WIN-GF98SCDHG6I, in several of them. That is a hedged link, not an attribution of this case.

### How this compares with earlier QEMU cases and other NemesIIS victims

| | STAC4713 (Sophos, April 2026) | December NemesIIS-era intrusion | Weaxor NemesIIS case (Sophos, 13 Dec) |
|---|---|---|---|
| Entry | SonicWall VPN without MFA, SolarWinds Web Help Desk flaw | Valid domain account plus SQL injection | NemesIIS exploit |
| QEMU task name | TPMProfiler | Chrome | None |
| Disk disguise | vault.db, later bisrv.dll | dwglo.db | None |
| Tunnel | Reverse SSH | sing-box VLESS over TLS plus reverse SSH | None |
| Outcome | Highly likely linked to data theft and PayoutsKing ransomware | Domain Admin, contained on Day 7 | Encryption about 22 hours after the first exploit |

Sophos's 13 December ransomware report showed the typical NemesIIS path: exploit, miner, encryptor. This intruder was slow and credential-driven. For the government-focused side of the same wave, see our analysis of [NemesIIS and ARTEX against US government servers](/experimental/nemesiis-artex-us-government-servers-infrawatch/).

## How to detect a hidden QEMU tunnel and this intrusion

Sophos lists no MITRE ATT&CK IDs, but gives concrete hunting leads.

### Endpoint and process telemetry

- qemu-system-x86_64.exe, or any QEMU binary, running from a user profile, ProgramData or a temp folder, especially as SYSTEM.
- Command lines containing hostfwd= or -netdev user.
- Scheduled tasks named after browsers or updaters whose action is not the real program path.
- pythonw.exe, javaw.exe or a Deno runtime running from C:\Users\Public or the system profile, and anything listening on localhost TCP 39695.
- NeoRouter or other mesh VPN software newly installed as a service on a server.

### SQL Server and IIS logs

- The SQL Server error log entry showing xp_cmdshell changed from 0 to 1, and cmd.exe or powershell.exe as children of sqlservr.exe.
- IIS query strings containing UNION ALL SELECT, OPENROWSET, xp_cmdshell or IS_SRVROLEMEMBER.

### Identity and network

- Logons where the workstation name does not match the source IP's real hostname.
- Remote Desktop and Kerberos logons from IP addresses that are not monitored endpoints.
- Outbound TLS from web servers to IP addresses with no matching DNS name.

Sophos's report lists IPs, payload URLs, C2 domains and SHA-256 hashes; use it for the full indicator list.

## How to protect against it: a prioritised list

1. **Patch NemesIIS and restart**, then rotate ASP.NET machine keys and every secret in web.config and appsettings.json on exploited servers. In this case the application pool ran as LocalSystem, so exploitation meant SYSTEM.
2. **Assume every credential is gone after domain admin compromise**, including computer accounts, service accounts and KRBTGT, and reset again after any re-entry. One stolen domain controller hash was enough to get back in.
3. **Close coverage gaps.** Compare asset inventory, DHCP leases and Active Directory computer objects with the endpoints reporting to your console, and treat any device silent for more than 30 days as unmonitored.
4. **Harden SQL Server.** Use Windows authentication, keep passwords out of web.config, give each application a least-privilege login, disable xp_cmdshell and ad hoc distributed queries and alert when they are enabled, and plan the move off SQL Server 2016.
5. **Fix custom web applications.** Use parameterised queries and log enough of each request to investigate it.
6. **Rotate API credentials stored on web servers**; the intruder used them against ConnectWise PSA.
7. **Keep servers isolated until all credentials are reset**, and sweep each one before release. The attacker re-entered a cleaned server within two hours of its release.

## What we still do not know

- **How the SQL password leaked.** Sophos has not confirmed it; plain-text passwords in other web.config files are a likely candidate but unproven.
- **Who the intruder is.** The GOLD ENCOUNTER link is phrased as "may have returned", and no ransomware was deployed in this case.
- **What happened on the unmonitored devices.** Several are still under review, and one device has not been identified.

## The bottom line

During a mass-exploitation wave, the exploit you can see is not necessarily the one that hurt you. In this Sophos case the NemesIIS hits were noise; the damage came from a stolen account, one injectable page, a forgotten sysadmin login and nine unmonitored machines. Patch NemesIIS, but then hunt for QEMU on your servers and check who else has your credentials.

## Sources

- [Sophos: The NemesIIS case that wasn't: how a hands-on intruder hid among the exploiters (18 December 2026)](https://www.sophos.com/en-us/blog/the-nemesiis-case-that-wasnt)
- [Sophos: NemesIIS leads to multiple strains of ransomware (13 December 2026)](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)
- [Sophos: QEMU abused to evade detection and enable ransomware delivery (16 April 2026)](https://www.sophos.com/en-us/blog/qemu-abused-to-evade-detection-and-enable-ransomware-delivery)
- [Threadlinqs: TL-2026-8803 summary of the Sophos report (18 December 2026)](https://intel.threadlinqs.com/threat/TL-2026-8803)
- [Mallory: story tracking the Sophos findings (18 December 2026)](https://mallory.ai/stories/01a28954-699d-7b61-92c5-c2004b25e081)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
