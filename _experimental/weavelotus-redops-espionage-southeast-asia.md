---
title: "WeaveLotus: Old Web Bugs Opened 5 Government Networks"
short_title: "WeaveLotus RedOps"
description: "WeaveLotus breached five Thai and Philippine government bodies with old CVEs and a default password, taking 19 GB of files. How it worked and how to detect it."
date: 2026-11-29
order: 105
image: /assets/images/experimental/weavelotus-redops-espionage-southeast-asia.png
image_alt: "WeaveLotus RedOps espionage campaign against Southeast Asian governments"
tags: [WeaveLotus, RedOps, SOCRadar, cyber espionage, Southeast Asia, threat detection, threat intelligence]
tldr:
  - "SOCRadar's Threat Research Unit published research on 26 November 2026 about RedOps, an espionage campaign it attributes with moderate confidence to a Vietnam-sponsored actor it calls WeaveLotus."
  - "Between August and September 2026 the actor confirmed five intrusions at government, military and legislative bodies in Thailand and the Philippines, and only scanned more than 30 Indonesian organisations."
  - "Initial access came from a 2024 GeoServer flaw, a 2021 osTicket flaw, Laravel debug mode and the default jasperadmin password on JasperReports, not from zero-days or phishing."
  - "Defenders should patch and inventory internet-facing open-source apps, remove default credentials, and alert on outbound SSH over port 443, SOCKS proxies and ROPC token requests."
faq:
  - q: "What is WeaveLotus?"
    a: "WeaveLotus is the name SOCRadar gives to the threat actor behind the RedOps espionage campaign. SOCRadar assesses with moderate confidence that it is Vietnam-sponsored, and says the evidence does not conclusively establish state sponsorship."
  - q: "What is the RedOps campaign?"
    a: "RedOps is a cyber espionage campaign that ran from August to September 2026 against government, military and legislative organisations in Thailand and the Philippines, with reconnaissance against Indonesia. SOCRadar named it after the string 'redops', which appears repeatedly in the actor's tooling."
  - q: "Is WeaveLotus the same as OceanLotus or APT32?"
    a: "SOCRadar assesses a direct link to OceanLotus (APT32) with only low confidence. WeaveLotus used no spear-phishing lures, no known APT32 malware families and no cloud services for command and control, so SOCRadar treats it as a distinct team."
  - q: "Which vulnerabilities did WeaveLotus exploit?"
    a: "SOCRadar lists GeoServer CVE-2024-36401 and osTicket CVE-2021-42235, both rated CVSS 9.8, plus default jasperadmin:jasperadmin credentials on JasperReports and a Laravel application running with debug mode enabled."
  - q: "What data did WeaveLotus steal?"
    a: "SOCRadar confirmed 19 GB of documents from a Thai legislative organisation and its document system, about 31,418 files from a Thai military organisation, 349,782 records from a Thai government application, and staff usernames, emails and bcrypt hashes from a Philippine agency."
  - q: "How do I check whether my organisation was hit by WeaveLotus?"
    a: "Search network logs for the three IP addresses SOCRadar published, look for outbound SSH sessions on port 443, unexpected cron jobs that restart proxies, a stored procedure named xp_redops on SQL Server, and requests to the path ?b=JRS1. The full hash list is in SOCRadar's report."
  - q: "Did WeaveLotus use custom malware?"
    a: "SOCRadar describes scripts and small tools rather than a malware family: a Python C2 server called JRS C2, shell scripts such as watch.sh, a custom SQL Server stored procedure, a SOCKS5 proxy and the public GodPotato privilege escalation tool."
---

An espionage group stole 19 GB of documents from a Thai legislative body after logging in to a reporting server with its factory-default password. SOCRadar says the same actor used a 2024 GeoServer bug and a 2021 osTicket bug to reach four more government, military and legislative targets in Thailand and the Philippines.

In short: WeaveLotus is a suspected Vietnam-sponsored espionage actor that SOCRadar's Threat Research Unit (STRU) tracked through a campaign called RedOps in August and September 2026, and it got in through old, well-known weaknesses in exposed open-source web applications rather than zero-days or phishing. SOCRadar published the research on 26 November 2026 and rates the attribution as moderate confidence.

This article walks through the five intrusions, how one breach led to the next, what is still uncertain about who is behind it, and what defenders can hunt for today.

* TOC
{:toc}

## What is WeaveLotus?

WeaveLotus is a previously undocumented threat actor that SOCRadar named in its RedOps report. A threat actor, in this sense, is a tracked cluster of activity that analysts believe is run by one team, even when the team's real identity is unknown.

SOCRadar says WeaveLotus targeted only government, military and legislative institutions, and that it saw no targeting of private companies. The goal, according to SOCRadar, was intelligence on South China Sea defense and military agreements.

The campaign name comes from the string "redops", which SOCRadar says appears repeatedly in the actor's tooling. The actor even named a custom SQL Server stored procedure xp_redops.

### Who found it and when?

The SOCRadar Threat Research Unit published "RedOps: WeaveLotus Targets Southeast Asian Governments for South China Sea Intelligence" on 26 November 2026. The Hacker News covered it the next day. SOCRadar says a longer whitepaper with code excerpts and screenshots accompanies the blog post.

Much of the detail comes from the actor's own mistakes. SOCRadar says the operators wrote their reconnaissance output into GeoServer's public web directory, exposing it to the internet, and that STRU verified the 19 GB exfiltration total against transfer logs in the actor's open directory.

## Why does the South China Sea matter here?

SOCRadar reads the actor's open-source collection as the clearest statement of its goals. Before touching any network, WeaveLotus ran automated Bing search scripts that scraped news and documents on military agreements involving the Philippines, China and the United States.

SOCRadar says the queries tracked two things: how Manila is formalising foreign military access with the United States, Japan and Australia, and whether Beijing uses Hong Kong as a support hub for People's Liberation Army and China Coast Guard activity against the Philippines.

SOCRadar's reasoning is that Vietnam has overlapping maritime claims with China but avoids formal military alliances, so this kind of visibility would inform its own defense posture and diplomatic hedging. That is SOCRadar's analysis of motive, not a confirmed statement of who tasked the operation.

## How did the RedOps campaign work?

SOCRadar describes the same six-stage pattern across all targets: open-source research, reconnaissance, initial access through exposed applications, tunnelling, lateral movement into downstream systems, and exfiltration to a separate server.

<figure>
  <img src="/assets/images/experimental/weavelotus-redops-espionage-southeast-asia-attack-flow.svg" alt="Six-stage WeaveLotus RedOps attack flow from OSINT research to MinIO exfiltration" width="1200" height="675" loading="lazy">
  <figcaption>Every stage relied on exposed services and ordinary tools rather than a dedicated malware family. Data: SOCRadar STRU.</figcaption>
</figure>

Two terms recur throughout. A SOCKS5 proxy is a relay that lets an attacker send traffic through a compromised host as if it came from inside the network. A reverse SSH tunnel is an encrypted connection that the victim server opens outward to the attacker, so the attacker can reach internal services without any inbound firewall rule.

### Intrusion 1: a Thai military organisation

In late August 2026 WeaveLotus enumerated the subdomains of a Thai military-affiliated organisation and found an exposed GeoServer, an open-source server for sharing map data. SOCRadar says the actor likely exploited CVE-2024-36401, an unauthenticated remote code execution flaw rated CVSS 9.8.

A script then installed a SOCKS5 proxy and opened a reverse SSH tunnel. SOCRadar says that script contained Vietnamese-language comments. On 20 September the actor moved its command server and added a cron job, a scheduled Linux task, that ran a self-healing script called watch.sh every three minutes to keep the tunnel alive with 13 reverse port forwards.

From there the operators found a Directus content management system whose file API allowed anonymous reads. SOCRadar says they listed 95,000 records (about 52 GB) and downloaded about 31,418 files (about 575 MB), sorted them into five Vietnamese-named folders such as Military, Planning and Diplomacy, and ran optical character recognition with Thai and English language packs to make scanned pages searchable.

They also tried to log in to a Wowza platform hosting surveillance video feeds and to push a test stream into it. SOCRadar says the injected stream never appeared.

### Intrusion 2: a Thai legislative organisation

On 20 September 2026 the actor logged in to a JasperReports server with the default jasperadmin:jasperadmin credentials. It uploaded a malicious report that ran SQL on the backend Microsoft SQL Server, then deleted the report after each run.

The custom stored procedure xp_redops wrapped xp_cmdshell, the SQL Server feature that runs operating system commands, and used the public GodPotato tool to run PowerShell as SYSTEM. To avoid uploading reports by hand, the actor deployed a small Python command-and-control server SOCRadar calls JRS C2, which beaconed every five minutes over TLS.

SOCRadar says NTLM relay attempts to create a backdoor account and dump the Active Directory database failed, but an LDAP relay returned extensive domain information. Our article on the [LDAP signing bypass behind recent NTLM relay attacks](/experimental/ldap-signing-bypass-cve-2026-70229-ntlm-relay/) explains why relay into LDAP remains so useful to attackers.

### The document system was the real prize

The same JasperReports server rendered documents for a third-party document management system. SOCRadar says the operators ran four rounds of password spraying using employee names paired with National ID numbers, which suggests they already held a staff roster.

Once inside, they took the system configuration with several cleartext credentials, 1,502 user records, more than 90,000 audit log entries and folder data covering 88,575 documents. Bulk collection followed: more than 5,000 ZIP archives and more than 4,000 recent documents, including meeting agendas, government spending and asset disclosure results. The files went to a separate server through MinIO, an S3-compatible storage system.

<figure>
  <img src="/assets/images/experimental/weavelotus-redops-espionage-southeast-asia-by-the-numbers.svg" alt="Headline figures from the WeaveLotus campaign including 19 GB of stolen documents" width="1200" height="675" loading="lazy">
  <figcaption>The largest haul came from a third-party system reached through a reporting server, not from the first foothold. Data: SOCRadar STRU.</figcaption>
</figure>

### Intrusion 3: a Thai government organisation

A rogue LDAP listener on the legislative foothold captured administrator credentials for another domain in the same Active Directory trust chain, belonging to a separate Thai government organisation. That capture opened the third intrusion.

With those credentials WeaveLotus gained root SSH access to a server running Keycloak 3.4, an open-source identity platform, and dumped more than 40,000 user records. SOCRadar says the actor cracked the PBKDF2-SHA256 password hashes offline using wordlists built around Thai Buddhist Era years, then checked each cracked password live against Keycloak's token endpoint.

Two working accounts held all 18 administrative roles. A script then ran for over an hour and pulled 349,782 records (669 MB) from a downstream application covering national strategy, reform directives, five-year fiscal plans and budget allocations. A password spray against the organisation's Microsoft 365 tenant failed.

<figure>
  <img src="/assets/images/experimental/weavelotus-redops-espionage-southeast-asia-pivot-chain.svg" alt="Chain showing how one JasperReports default password led to two more Thai victims" width="1200" height="675" loading="lazy">
  <figcaption>A default password on one reporting server became the entry point to a document system and a second agency's identity platform. Data: SOCRadar STRU.</figcaption>
</figure>

### Intrusions 4 and 5: two Philippine agencies

On 30 August 2026 the actor turned to the Philippines. At one agency it exploited CVE-2021-42235, an unauthenticated blind SQL injection in osTicket's password reset handler, also rated CVSS 9.8. Over about three hours of scripted queries it pulled staff usernames, email addresses and bcrypt password hashes.

The same day it probed a second agency's Laravel application, which was running with debug mode on. Forced error pages leaked server paths and source code fragments, revealing directories for an internal project management and budgeting system.

### Reconnaissance against Indonesia

During the same period, SOCRadar says WeaveLotus harvested Certificate Transparency logs (public records of issued TLS certificates that reveal hostnames), ran port scans, fingerprinted Palo Alto GlobalProtect, Ivanti Connect Secure, Cisco ASA and Fortinet FortiGate VPNs, and grabbed mail server banners across more than 30 Indonesian government organisations. No intrusion followed.

## RedOps timeline

<figure>
  <img src="/assets/images/experimental/weavelotus-redops-espionage-southeast-asia-timeline.svg" alt="Timeline of the WeaveLotus RedOps campaign from August 2026 to public disclosure" width="1200" height="675" loading="lazy">
  <figcaption>The active intrusions ran for about two months; public disclosure came roughly two months later. Data: SOCRadar, The Hacker News.</figcaption>
</figure>

| Date | Event (per SOCRadar) |
|---|---|
| Late August 2026 | GeoServer foothold at a Thai military organisation |
| 30 August 2026 | osTicket and Laravel targeting at two Philippine agencies |
| 20 September 2026 | Command server moves to a new VPS; JasperReports access at the Thai legislature |
| After 20 September 2026 | Captured credentials lead to the Thai government Keycloak server |
| 26 November 2026 | SOCRadar publishes the RedOps report |

## Who is behind WeaveLotus?

SOCRadar attributes RedOps to WeaveLotus with moderate confidence and describes the actor as Vietnam-sponsored. Its evidence is native Vietnamese comments in operator scripts, activity aligned with UTC+7 working hours, OSINT focused on China-Philippines military cooperation, priority on defense and policy documents, and exclusive targeting of regional public bodies.

The same report is careful to add that the evidence supports tracking WeaveLotus as a distinct cluster without conclusively establishing state sponsorship. Some headlines dropped that caveat and called the group simply "Vietnam-sponsored". Readers should treat state backing as an assessment, not a fact.

## How does WeaveLotus compare with OceanLotus?

OceanLotus, also tracked as APT32, is the best-known Vietnam-linked espionage group. SOCRadar assessed a direct link between the two with low confidence and listed the differences below.

| | WeaveLotus (RedOps) | OceanLotus / APT32, per SOCRadar's comparison |
|---|---|---|
| Initial access | Exposed web apps, old CVEs, default logins | Spear-phishing lures |
| Malware | Scripts, small Python C2, public tools | Established APT32 malware families |
| Command and control | Linode VPS nodes, SSH tunnels | Includes cloud services |
| Targets | Government, military, legislative only | Overlapping regional victims |
| SOCRadar link assessment | Tracked as distinct team | Direct link: low confidence |

SOCRadar does note one possible overlap in intent: stolen documents can be reused as spear-phishing lures, a tactic it says has been documented among Vietnam-sponsored actors such as OceanLotus.

The "living on ordinary tools" approach is not unique. Our analysis of [Webworm's SoftEther VPN repack](/experimental/webworm-softether-vpn-ntmonitor-espionage/) shows another espionage group getting by with legitimate software and no added malicious code. And the [GeoServer WFS chain added to CISA KEV this month](/experimental/geoserver-cve-2026-129243-wfs-rce-chain/) shows the same product keeps drawing attackers.

## Who is affected, and how do you check exposure?

Directly, the five confirmed victims are three Thai and two Philippine public bodies, and SOCRadar does not name them. Indirectly, any organisation running the same exposed software is in the same position.

Check whether you expose any of these to the internet:

- GeoServer versions vulnerable to CVE-2024-36401
- osTicket versions vulnerable to CVE-2021-42235
- JasperReports Server with the jasperadmin account still on its default password
- Laravel applications with debug mode enabled in production
- Directus instances where the Public role can read directus_files
- Old identity platforms such as Keycloak 3.4 that hold large user databases

Then check what each exposed app can reach. The worst damage in RedOps came two or three hops away from the first foothold.

## How do you detect WeaveLotus activity?

Start with the indicators SOCRadar published, then hunt for the behaviours, which will outlast the infrastructure.

### Network indicators

SOCRadar lists two Akamai (Linode) VPS nodes, 172.235.255[.]195 and 172.235.245[.]49, used for tunnels and staging, and a RouterHosting VPS, 45.61.144[.]206, used for MinIO exfiltration. It also lists ports 4444 (reverse shells), 7779 (file staging), 443 (inbound SSH tunnels) and 80 (Chisel tunnels), and the C2 URL pattern ?b=JRS1. The report includes 16 SHA256 file hashes; take them from the [original report](https://socradar.io/blog/redops-weavelotus-southeast-asian-governments/) rather than a copy.

### Behaviours to hunt

- **SSH on port 443.** Outbound connections from servers that speak SSH, not TLS, on 443. Firewall and proxy logs with protocol detection will show this.
- **Persistent cron jobs.** New entries that run every few minutes and restart a proxy or tunnel, such as a script named watch.sh.
- **SQL Server command execution.** Use of xp_cmdshell, new stored procedures such as xp_redops, and SQL Server service accounts spawning PowerShell.
- **Report server abuse.** JasperReports uploads and deletions of reports in short succession, especially from unfamiliar IPs.
- **Credential attacks.** Password spraying with ID-number-style passwords, and Resource Owner Password Credentials (ROPC) token requests, an OAuth flow that accepts a username and password directly, at high volume.
- **Bulk API pulls.** Long-running scripted downloads from document or CMS APIs, and large outbound transfers to S3-compatible endpoints.

### ATT&CK techniques published by SOCRadar

| Tactic | Technique |
|---|---|
| Reconnaissance | T1596.003 Digital Certificates, T1595.002 Vulnerability Scanning |
| Initial Access | T1190 Exploit Public-Facing Application, T1078.001 Default Accounts |
| Execution | T1059.004 Unix Shell, T1059.001 PowerShell, T1059.006 Python |
| Persistence | T1053.003 Cron |
| Privilege Escalation | T1068 Exploitation for Privilege Escalation |
| Credential Access | T1110.003 Password Spraying, T1110.002 Password Cracking, T1187 Forced Authentication |
| Discovery | T1046 Network Service Discovery |
| Collection | T1005 Data from Local System, T1074 Data Staged |
| Command and Control | T1572 Protocol Tunneling, T1071.001 Web Protocols |
| Exfiltration | T1567.002 Exfiltration to Cloud Storage |

## How do you mitigate it?

In priority order, building on SOCRadar's recommendations:

1. **Patch exposed open-source apps now**, starting with GeoServer CVE-2024-36401 and osTicket CVE-2021-42235. Both fixes have been available for years.
2. **Remove default credentials** on every reporting, admin and database tool, beginning with jasperadmin on JasperReports.
3. **Turn off debug mode** on production Laravel applications and any framework that prints stack traces.
4. **Close anonymous API access**, including the Directus Public role on directus_files.
5. **Block or alert on outbound SSH over 443**, SOCKS proxies and unusually large uploads from servers.
6. **Monitor authentication** for password spraying and ROPC token requests, and disable ROPC where it is not needed.
7. **Review trust relationships** between domains and with third-party systems, since RedOps moved from one agency to another through them.
8. **Retire legacy identity platforms** such as Keycloak 3.4 and enforce MFA on administrative roles.

## What is still unknown?

- **Victim names.** SOCRadar does not identify the five organisations, and none has commented publicly in the sources reviewed.
- **How SOCRadar gained visibility.** The report refers to the actor's open directory and exposed recon output but does not fully explain its collection method.
- **State sponsorship.** SOCRadar's own wording stops short of confirming it, and no government has responded in the coverage reviewed.
- **Whether access persists.** The report describes activity through September 2026; it does not say whether the victims have been notified or have removed the actor.
- **Unreliable retellings.** At least one news site reported a malware name and target list that do not appear in SOCRadar's report. Stick to the primary source.

## The bottom line

WeaveLotus did not need zero-days. A default password, two CVEs from 2021 and 2024 and a debug page were enough to reach national strategy records in two countries. The defensive lesson is old but urgent: inventory what you expose, remove defaults, and watch what your exposed apps can reach.

## Sources

- [SOCRadar: RedOps: WeaveLotus Targets Southeast Asian Governments for South China Sea Intelligence](https://socradar.io/blog/redops-weavelotus-southeast-asian-governments/)
- [The Hacker News: Suspected Vietnam-Linked Hackers Target Southeast Asia in South China Sea Espionage Campaign](https://thehackernews.com/2026/11/suspected-vietnam-linked-hackers-target.html)
- [ZeroHour: Suspected Vietnam-linked hackers spy on Southeast Asian governments](https://zerohour.day/item/f01224df1f54e40bfb1d85ef3f9fcf72cc5fdc0b)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
