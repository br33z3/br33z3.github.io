---
title: "IMSS Breach: KmeX Took 280M Records via 2019-Era Bugs"
short_title: "KmeX IMSS Breach"
description: "IMSS breach: SOCRadar says the KmeX actor took 280M+ Mexican records and hit 14 organisations using old WebLogic and ForgeRock bugs. What defenders should do."
date: 2026-12-07
order: 326
image: /assets/images/experimental/kmex-imss-breach-280-million-records.png
image_alt: "IMSS breach by the KmeX actor: 280 million Mexican records taken through old Java bugs"
tags: [IMSS breach, KmeX, threat intelligence, Mexico, Oracle WebLogic, ForgeRock, data breach]
tldr:
  - "SOCRadar's Threat Research Unit published a report on 3 December 2026 describing KmeX, an intrusion operation it says reached at least 14 Mexican organisations, including the Mexican Social Security Institute (IMSS)."
  - "According to SOCRadar, KmeX took more than 280 million records from IMSS-linked systems, including 260.6 million SIPARE contribution records, 11.8 million RFC/SAT tax records and 9.7 million RENAPO identity records."
  - "The way in was old: CVE-2021-35464 in ForgeRock Access Management at IMSS, CVE-2019-2729 in Oracle WebLogic at an insurer, and FortiGate VPN credentials SOCRadar ties to the January 2025 Belsen Group leak."
  - "As of 7 December 2026 we found no statement from IMSS or Mexican authorities confirming the breach, so the figures are SOCRadar's findings, not an official count."
faq:
  - q: "What is KmeX?"
    a: "KmeX is the name SOCRadar's Threat Research Unit gives to an intrusion actor and operation that targeted public and private organisations in Mexico from around September 2026. SOCRadar says the actor used a custom post-exploitation framework called kx and a data panel called Azazel."
  - q: "Was IMSS hacked in 2026?"
    a: "SOCRadar reported on 3 December 2026 that the KmeX actor compromised IMSS systems and exfiltrated more than 280 million records in mid-September 2026. We found no official confirmation from IMSS or the Mexican government as of 7 December 2026."
  - q: "What data was stolen in the IMSS breach?"
    a: "SOCRadar lists 260,608,734 SIPARE contribution records, 9,693,494 RENAPO identity records with CURP, NSS and RFC, 11,813,818 RFC/SAT tax records, a 737 MB National Health Card table and about 171 MB of SIARHE vaccination data."
  - q: "How did KmeX get into IMSS?"
    a: "SOCRadar says KmeX exploited CVE-2021-35464, a 2021 Java deserialization flaw in ForgeRock Access Management (formerly OpenAM), on the IMSS central authentication server, then tunnelled into the internal network with Chisel and dumped Oracle databases with SYSDBA privileges."
  - q: "Which other organisations did KmeX hit?"
    a: "SOCRadar names Quálitas, Auronix (Calixta), Santander OneTrade, CAGSA, Caja Gonzalo Vega, Seguritech, Cervantech, Billpocket and ABG Camiones in the private sector, and IMSS, RENAPO, INE, the Secretaría de Bienestar and the Secretaría de Salud in the public sector, with different levels of confirmed impact."
  - q: "Who is behind KmeX?"
    a: "SOCRadar does not know. It found signs of a Spanish-speaking developer, possibly in Mexico, but says those indicators are not enough to establish geographic attribution or a state link with reasonable confidence."
  - q: "Is my CURP or NSS exposed in the IMSS breach?"
    a: "There is no official lookup. If you are registered with IMSS, assume your CURP, NSS and RFC may be in circulation and be wary of calls, messages or emails that quote them to gain your trust."
  - q: "How can organisations detect KmeX activity?"
    a: "Look for traffic to the network indicators SOCRadar publishes, Chisel tunnels, PowerShell scripts named kx*, deploy31d or dump31d, SYSTEM scheduled tasks created by unknown scripts, and unusual bulk SELECT activity by SYSDBA accounts on Oracle."
---

Two Java bugs from 2019 and 2021 were enough, according to a new threat intelligence report, to reach the social security records of most of Mexico. SOCRadar says an actor it calls KmeX used them to pull more than 280 million records out of systems linked to the Mexican Social Security Institute (IMSS).

In short: the IMSS breach described by SOCRadar is an intrusion operation by a previously unknown actor, KmeX, that reached at least 14 Mexican organisations between September and October 2026 and exfiltrated identity, tax and social security data at national scale. The report was first published on 3 December 2026 by the SOCRadar Threat Research Unit (STRU); CiberLATAM covered it on 4 December. As of 7 December we found no statement from IMSS or Mexican authorities, so every figure below is SOCRadar's.

* TOC
{:toc}

## What is KmeX?

KmeX is the name SOCRadar gives to both an actor and its operation. STRU says it has tracked the activity since September 2026, against targets in insurance, telecommunications, public healthcare, government and enterprise messaging.

Three things set it apart in the report. The actor wrote its own tooling, a post-exploitation framework it called **kx**. It built a data platform, **Azazel**, to merge stolen records into single identities. And it ran the whole operation from a handful of servers, one of which exposed its files to the internet for two days.

That exposed directory is why the report is so detailed. Between 11 and 12 October 2026, SOCRadar says, the main server's file listing on port 8082 showed scripts, C2 logs, SSH keys and kx modules, which let researchers rebuild the operation from the attacker's own notes.

<figure>
  <img src="/assets/images/experimental/kmex-imss-breach-280-million-records-stats.svg" alt="Four headline figures from the KmeX operation: 14 organisations, 280 million records, 25 beacons" width="1200" height="675" loading="lazy">
  <figcaption>The scale SOCRadar describes is national, but the operation ran on a small set of servers. Data: SOCRadar Threat Research Unit.</figcaption>
</figure>

## IMSS breach: what SOCRadar says was taken

The headline number comes from a single phase in mid-September 2026. SOCRadar says the actor used an IMSS host and an Oracle account with SYSDBA privileges (the highest administrative role in an Oracle database) to stream table contents out over parallel TCP connections.

The report lists these datasets:

| Dataset | What it holds | Records or size | How SOCRadar counted it |
|---|---|---|---|
| SIPARE | Social security contributions: NSS, RFC, name, employment | 260,608,734 | Output of the dump script, seven periods |
| RENAPO (via IMSS) | CURP, NSS and RFC of Mexican citizens | 9,693,494 | Oracle data dictionary in a captured session |
| RFC/SAT | Tax records | 11,813,818 (743 MB) | Oracle data dictionary |
| National Health Card | PostgreSQL table dump | 737 MB | Dump file |
| SIARHE (vaccination) | Vaccination data | about 171 MB | 17 parallel streams, under one hour |
| Bienestar programme tables | Welfare beneficiaries | more than 65 million rows | Access confirmed through database links |
| INE AMGE2023 | Electoral mapping documents | 8,884 files | Taken from a public Firebase bucket |

Three terms recur. The **CURP** is Mexico's unique population registry code, the **NSS** is the social security number, and the **RFC** is the federal taxpayer code. Together they are enough to impersonate a person to most Mexican institutions.

<figure>
  <img src="/assets/images/experimental/kmex-imss-breach-280-million-records-datasets.svg" alt="Bar chart comparing SIPARE, Bienestar, RFC/SAT and RENAPO record counts in the KmeX operation" width="1200" height="675" loading="lazy">
  <figcaption>SIPARE alone accounts for most of the 280 million figure; Bienestar is access, not confirmed theft. Data: SOCRadar.</figcaption>
</figure>

Two details deserve care. The Bienestar figure describes tables the actor could reach through Oracle database links; SOCRadar labels it "access confirmed", not exfiltrated. And the INE electoral maps were in a bucket that was publicly readable at the time, so the theft says more about the actor's interest than about a hole in INE's defences.

SOCRadar also says the actor fed CURP and NSS pairs from the RENAPO dump into the public IMSS digital services portal, using OCR to beat its CAPTCHA, to enumerate National Health Card records one by one.

## Who else did KmeX hit?

SOCRadar names 14 organisations, five public and nine private, and grades each by what it could prove.

| Organisation | Sector | SOCRadar status |
|---|---|---|
| IMSS | Healthcare and social security | Data exfiltrated |
| RENAPO | Population registry | Data exfiltrated (via IMSS) |
| INE | Elections | Data exfiltrated (public bucket) |
| Secretaría de Bienestar | Federal government | Access confirmed |
| Secretaría de Salud | Health | Collateral victim |
| Quálitas | Car insurance | 1.65 GB of tokenised payment data exfiltrated |
| Auronix / Calixta | Enterprise messaging | 190 QVD files exfiltrated |
| Santander OneTrade | Online trading | Access confirmed |
| CAGSA | Retail and distribution | Access confirmed, most hosts infected |
| Caja Gonzalo Vega | Financial services | Access confirmed |
| Seguritech | Video surveillance | Access confirmed |
| Cervantech | Technology integration | Access confirmed |
| Billpocket | Payments | Scope unconfirmed |
| ABG Camiones | Transportation | Scope unconfirmed |

SOCRadar marks Quálitas, Auronix and Santander OneTrade as "reported". It does not say to whom, and we found no public statement from any of the named companies.

### Why Auronix matters most to other companies

The first of the two campaigns targeted Auronix, an enterprise messaging provider whose CalixtaSend and CalixtaChat platforms serve dozens of Mexican companies. SOCRadar says the actor got into a QlikView business intelligence server and took 190 QVD data files, 1.9 MB in total, logged on 29 September 2026 at 23:34 UTC.

The files describe Auronix's corporate customers: identifiers, tenant settings and account data. SOCRadar's concern is what comes next: tailored phishing against those customers' staff, built on real details from their messaging provider.

## How did the attack work?

SOCRadar describes two overlapping campaigns in September and October 2026 that sent stolen data to the same place. This is a conceptual walk-through; the report has the scripts.

### Initial access: old bugs and old passwords

The report documents four ways in:

- **CVE-2021-35464 in ForgeRock Access Management (formerly OpenAM).** A pre-authentication Java deserialization flaw. SOCRadar says KmeX used it against the IMSS central authentication server and got root. CISA warned about active exploitation of this bug in July 2021, and it is in CISA's Known Exploited Vulnerabilities catalog.
- **CVE-2019-2729 in Oracle WebLogic Server.** An XMLDecoder deserialization flaw rated CVSS 9.8 that Oracle fixed in an out-of-band update in June 2019; SANS ISC reported at the time that, according to Oracle, it was already being exploited. SOCRadar says it was still exposed at Quálitas in 2026.
- **A JMX MLet attack on a GlassFish server** at Caja Gonzalo Vega, which planted a JSP web shell. JMX is Java's remote management interface; MLet lets it load code from a URL.
- **FortiGate VPN credentials.** SOCRadar found a copy of the Belsen Group FortiGate dump on the actor's server. Belsen Group released it free in January 2025: credentials for 15,474 devices in 145 countries, 1,603 of them in Mexico. SOCRadar says these credentials "presumably" opened at least one insurer.

A deserialization flaw, for readers new to the term, is a bug where a server turns attacker-supplied data back into program objects and, in doing so, runs code the attacker chose.

### Inside IMSS: tunnel, recon, dump

<figure>
  <img src="/assets/images/experimental/kmex-imss-breach-280-million-records-attack-chain.svg" alt="Six-step chain from a ForgeRock bug at IMSS to bulk Oracle exfiltration and the Azazel panel" width="1200" height="675" loading="lazy">
  <figcaption>No new vulnerability was needed at any step of the IMSS intrusion SOCRadar describes. Data: SOCRadar Threat Research Unit.</figcaption>
</figure>

After the ForgeRock foothold, SOCRadar says, the actor started a **Chisel** reverse SOCKS5 tunnel from an IMSS host to its server on 29 September 2026. Chisel is a legitimate open-source tunnelling tool; here it gave the attacker a path into the whole internal network.

Through it the actor reached a network management server, escalated to root through a hidden binary, opened a second proxy, and logged into the server's iDRAC remote management card with default credentials.

On the Oracle side, the report shows SQL scripts that hunted for database links to other federal systems and for packages that can make outbound network connections. The actor built function names from character codes to slip past simple SQL audit rules. Exfiltration left through a SOCKS5 proxy in Mérida.

### kx: the custom framework

kx is written entirely in Python and PowerShell, with no Cobalt Strike, Sliver or Havoc code, according to SOCRadar. A listener on port 8880 takes small JSON beacons. Modules include kxstage (deployment), kxbt (heartbeat and command polling about every five minutes), kxkey (keylogger), kxh (credential harvesting), kxpb (clipboard and screenshots) and kxsniff (network sniffing).

On 12 October 2026 at 04:41 UTC the actor launched a mass deployment. Within minutes, SOCRadar says, kx was on at least 14 hosts across at least two organisations, and the C2's watchdog counted 25 live beacons at detection.

SOCRadar assesses, with low confidence, that AI may have helped write the scripts, based on their comments and structure.

### Azazel: turning dumps into identities

Everything ended at Azazel, a web panel titled "Normalización masiva de datos" (mass data normalisation). It sorts incoming files by content, then merges people across sources by CURP, RFC, email and phone, and pushes resolved identities to an external system the report calls AEB. Who runs that receiving system is unknown.

SOCRadar says the panel counters showed the SIPARE and RENAPO totals already processed, and that Azazel was still online in late November 2026.

<figure>
  <img src="/assets/images/experimental/kmex-imss-breach-280-million-records-timeline.svg" alt="Timeline of the KmeX operation from server setup in August to the SOCRadar report in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The IMSS data left in mid-September, almost three months before the report appeared. Data: SOCRadar Threat Research Unit.</figcaption>
</figure>

## Who is behind KmeX?

SOCRadar does not name anyone. It lists language clues: Spanish comments in scripts, a Spanish-language panel, a handle that appears in shell history, and operator machines that geolocate to Mexico. Its own conclusion is that these are insufficient to establish geography or a state nexus "with reasonable confidence".

The sector mix, it says, fits espionage, later criminal use, extortion or resale of access. It does not choose between them, and neither should anyone reading the report.

## How does this compare with earlier Mexican leaks?

This is not the first claimed mass leak of Mexican government data in 2026. In late January, Mexican media reported that a group called Chronus had leaked about 2.3 TB from at least 25 institutions, including a 1.8 TB IMSS Bienestar register; security firm Silikn put the number of people affected at about 36.5 million. Mexico's digital agency (ATDT) denied a mass breach, said much of the material had been published before and came from obsolete third-party systems, and acknowledged that valid credentials had been used.

| | Chronus leak (January 2026) | KmeX operation (Sep-Oct 2026) |
|---|---|---|
| Source of claim | Telegram leak; figures from firm Silikn | Third-party threat research (SOCRadar) |
| Headline figure | 36.5 million people, 2.3 TB | 280+ million records |
| How it happened | Valid credentials, per the government | Old CVEs, VPN credentials, custom framework |
| Official response | Denied a mass breach | None found as of 7 December |
| Evidence published | Leaked samples | Scripts, logs, IOCs, ATT&CK mapping |

The difference is the evidence type. KmeX comes from an outside researcher with the attacker's own files, not from the attacker's sales pitch. That makes it more credible, but it is still one vendor's analysis.

The pattern of old, known flaws doing the damage is familiar. The [WeaveLotus intrusions into five government networks](/experimental/weavelotus-redops-espionage-southeast-asia/) also ran on old web bugs, and the [Osaki Electric ransomware case](/experimental/osaki-electric-ransomware-vpn-mfa/) began with a VPN account without MFA, the same door the Belsen credentials open.

## How to detect KmeX activity

SOCRadar publishes network indicators, 40-plus script hashes and an ATT&CK table. Use [the report](https://socradar.io/blog/kmex-operation-imss-breach-280m-mexican-record/) for the full list rather than copies.

### Network

- Connections to the main C2 at 162.35.188.56 (ports 8880, 8443, 8445, 4444, 4646, 4690) and the Azazel node 162.35.188.166, both on InterServer AS26666.
- DNS lookups for oast.pro or other out-of-band testing domains from servers that should never make them.
- Long-lived outbound tunnels from internal hosts, especially Chisel, and HTTP PUT uploads to unfamiliar hosts on 8443.

### Hosts

- PowerShell scripts or files named kxstage, kxbt, deploy31d, dump31d, qvd_exfil or x.ps1; files matching the pattern kxdata_*.bin.
- New SYSTEM-level scheduled tasks or services created by scripts, and a PowerShell reverse shell that keeps reconnecting.
- JSP files appearing in GlassFish or WebLogic document roots.

### Databases and identity

- SYSDBA sessions running bulk SELECTs over many hours, many parallel client connections from one host, and queries on DBA_DB_LINKS or grants for UTL_HTTP and UTL_TCP.
- Default or unchanged credentials on iDRAC and other management cards.

### ATT&CK techniques SOCRadar maps

T1190 (exploit public-facing application), T1059.001 and T1059.006 (PowerShell, Python), T1505.003 (web shell), T1056.001 (keylogging), T1555 (credentials from password stores), T1046 (network service discovery), T1119 (automated collection), T1113 and T1115 (screen and clipboard capture), T1041 and T1048.002 (exfiltration), T1071.001 (web protocols), T1105 (ingress tool transfer), T1090.001 and T1090.003 (internal and multi-hop proxy).

## What defenders should do now

1. **Find and patch the named CVEs.** Search for internet-facing ForgeRock AM or OpenAM below the fixed versions for CVE-2021-35464, and WebLogic exposing /wls-wsat or /_async without the June 2019 fix for CVE-2019-2729. Remove those endpoints if the service is not needed.
2. **Rotate every FortiGate VPN credential that existed before January 2025**, and require MFA. If your devices appear in the Belsen dump, treat the accounts as known to attackers.
3. **Block and hunt the published indicators** across firewall, DNS and EDR logs back to August 2026.
4. **Lock down Oracle.** Restrict SYSDBA to named, monitored administrators; audit database links to other agencies; revoke PUBLIC grants on network packages.
5. **Close management doors.** Change default iDRAC and IPMI passwords and keep management interfaces off reachable networks.
6. **Expect follow-on fraud.** Mexican banks, insurers and telecoms should assume CURP, NSS and RFC data is in criminal hands and stop treating knowledge of them as proof of identity. Auronix customers should warn staff about phishing that cites real account details.

For individuals: be suspicious of calls and messages that quote your CURP or NSS to sound official. There is no official checker yet.

## What we still do not know

- **Confirmation.** We found no statement from IMSS, RENAPO, SAT or the named companies.
- **The buyer.** Azazel sends identities to an outside system SOCRadar calls AEB. Who runs it is not stated.
- **Belsen's role.** SOCRadar says the VPN credentials "presumably" came from the Belsen dump; it is an inference.
- **Remediation.** Whether the ForgeRock and WebLogic hosts are now patched, and whether kx beacons remain, is not public.
- **Independent review.** CiberLATAM's coverage repeats SOCRadar's findings and does not add independent verification.

For context on how often old flaws keep paying off for attackers, see our [Q3 2026 exploits report breakdown](/experimental/q3-2026-exploits-report-kaspersky-cobalt-strike/), and for another national-scale identity leak, the [eCitizen data breach in Kenya](/experimental/ecitizen-data-breach-32-million-kenyans-leak/).

## The bottom line

According to SOCRadar, one actor with a custom toolkit, a few rented servers and bugs from 2019 and 2021 reached the identity, tax and social security data of most of Mexico's population. The numbers are not officially confirmed, but the method is well documented and the fixes are years old. Patch the old Java middleware, retire leaked VPN credentials, and watch your database administrators' sessions as closely as your perimeter.

## Sources

- [SOCRadar: KmeX Operation: IMSS Breach Exposes 280M+ Mexican Records (3 December 2026)](https://socradar.io/blog/kmex-operation-imss-breach-280m-mexican-record/)
- [CiberLATAM: KmeX atacó al IMSS y 14 entidades de México (4 December 2026)](https://ciberlatam.com/noticias/kmex-ataco-imss-14-entidades)
- [CISA: Critical ForgeRock Access Management Vulnerability (CVE-2021-35464)](https://cisa.gov/news-events/alerts/2021/07/12/critical-forgerock-access-management-vulnerability)
- [NVD: CVE-2021-35464](https://nvd.nist.gov/vuln/detail/CVE-2021-35464)
- [SANS ISC: Critical, actively exploited WebLogic flaw patched (CVE-2019-2729)](https://isc.sans.edu/diary/25050)
- [Síntesis: Mega hackeo golpea al SAT, IMSS Bienestar y otras dependencias (February 2026)](https://www.sintesis.mx/2026/02/01/mega-hackeo-golpea-al-sat-imss-bienestar-otras-dependencias-mexico/)
- [Nota Tras Nota: Gobierno niega mega hackeo (January 2026)](https://notatrasnota.com.mx/2026/01/31/gobierno-niega-mega-hackeo-conflicto-por-filtracion-de-36-5-millones-de-datos/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
