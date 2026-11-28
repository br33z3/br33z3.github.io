---
title: "KUKURAT: The HTTP/3 RAT That Hides C2 in QUIC Traffic"
short_title: "KUKURAT HTTP/3 RAT"
description: "KUKURAT and PerfectPioneer RATs use HTTP/3 over UDP 443 to slip past TCP inspection at Southeast Asian governments. How they work and how to detect them."
date: 2026-11-28
order: 22
image: /assets/images/experimental/kukurat-http3-rat-quic-c2-southeast-asia.png
image_alt: "KUKURAT, the modular HTTP/3 RAT that Unit 42 linked to TGR-STA-0049 attacks on Southeast Asian governments"
tags: [KUKURAT, PerfectPioneer, HTTP/3, QUIC, Unit 42, threat intelligence, TGR-STA-0049]
tldr:
  - "Unit 42 published research on 16 November 2026 about two custom RATs, PerfectPioneer (Go) and KUKURAT (C++), that use HTTP/3 over QUIC for command and control against Southeast Asian government targets."
  - "Unit 42 tracks the activity as TGR-STA-0049 and lists REF7707, Earth Alux and Ink Dragon as related names. The campaign has run since at least July 2025."
  - "QUIC runs over UDP port 443, which many TCP-focused inspection tools do not decrypt or analyse. Both RATs fall back to HTTP/2 when HTTP/3 fails."
  - "Defenders should log or restrict outbound QUIC, audit domain log-on scripts, alert on rundll32 loading comsvcs.dll, and review Exchange ApplicationImpersonation holders."
faq:
  - q: "What is KUKURAT malware?"
    a: "KUKURAT is a modular remote access trojan written in C++ that Unit 42 linked to the TGR-STA-0049 espionage cluster. It loads at least 12 DLL modules from its command server, including a keylogger, port scanner, SOCKS proxy and BOF loader, and has an HTTP/3 variant."
  - q: "What is the PerfectPioneer RAT?"
    a: "PerfectPioneer is a Go-based RAT that Unit 42 first saw in July 2025. Unit 42 found six variants, the HTTP/3 one supports 32 commands, and it falls back to HTTP/2 if the HTTP/3 connection fails."
  - q: "Why do attackers use HTTP/3 for C2?"
    a: "HTTP/3 runs on QUIC over UDP port 443. Unit 42 says this traffic may bypass deep packet inspection tuned for TCP and is harder to intercept passively, so it can pass through firewalls with less scrutiny."
  - q: "Who is TGR-STA-0049?"
    a: "TGR-STA-0049 is Unit 42's name for a cluster active since at least March 2023 that targets governments in Southeast Asia, South America and Europe. Unit 42 links it to the names REF7707, Earth Alux and Ink Dragon, and to the Squidoor (FINALDRAFT) backdoor."
  - q: "How do I detect KUKURAT or PerfectPioneer?"
    a: "Look for unexpected outbound UDP 443 from servers and workstations, web shells on Exchange and IIS servers, changes to SYSVOL log-on scripts, rundll32 loading comsvcs.dll by ordinal, and loops of Add-MailboxPermission in Exchange logs. Unit 42 publishes hashes and domains in its report."
---

Many firewalls still treat web traffic as TCP. An espionage cluster targeting Southeast Asian governments has been betting on that gap since at least July 2025, running its remote access trojans over HTTP/3, which travels on UDP.

In short: KUKURAT and its older sibling PerfectPioneer are custom RATs that Palo Alto Networks Unit 42 tied to the TGR-STA-0049 cluster, and they use QUIC on UDP port 443 so their command traffic is less likely to be inspected. If your network does not log or control QUIC, you would probably not see it.

## What is KUKURAT?

KUKURAT is a modular C++ remote access trojan that pulls its capabilities from the command server as DLL modules. Unit 42 described it on 16 November 2026 in a report by researcher Tom Fakterman, and says it has been in the wild since March 2026.

Unit 42 names at least 12 modules, including a screenshot tool, port and host scanners, a keylogger, a file manager, a shell, a SOCKS proxy, a module for running Beacon Object Files, an SMB brute-forcer, and a PsExec clone. Operators load and unload them on demand, so a sample on disk shows only part of what the operator can do.

KUKURAT also tries to blend in. Unit 42 describes three kinds of camouflage that the operator can toggle: decoy web requests to ordinary sites, registry writes that imitate Chrome and Google Update keys, and random temporary files that are created and deleted. Its URL paths are hashed, so a heartbeat goes to a meaningless string rather than a readable path.

A separate watchdog restarts KUKURAT if its heartbeat stops for 15 seconds. Unit 42 found it in a folder named after Cortex XDR components, a deliberate attempt to look like security software.

## What is PerfectPioneer?

PerfectPioneer is the earlier Go-based RAT, first seen in July 2025. Unit 42 identified six variants, two using HTTP/2 and four using HTTP/3, and traced how the developer moved from one protocol to the other.

| | PerfectPioneer | KUKURAT |
|---|---|---|
| Language | Go | C++ |
| First seen | July 2025 | March 2026 |
| Variants found | 6 | 2 (HTTP/2 and HTTP/3) |
| Capabilities | 32 built-in commands in the main HTTP/3 sample | At least 12 loadable DLL modules |
| Transport | HTTP/3, falls back to HTTP/2 | HTTP/2 or HTTP/3 variant |
| Notable extra | Built-in blocklist of destructive commands | Network, registry and file camouflage, watchdog |

<figure>
  <img src="/assets/images/experimental/kukurat-http3-rat-quic-c2-southeast-asia-by-the-numbers.svg" alt="Four headline numbers: six PerfectPioneer variants, 32 commands, 12 plus KUKURAT modules and 41 blocked keywords." width="1200" height="675" loading="lazy">
  <figcaption>PerfectPioneer ships with fixed commands while KUKURAT grows through loadable modules, per Unit 42.</figcaption>
</figure>

One odd detail stands out. Later variants include a function Unit 42 calls isDangerousCommand, which blocks the operator from running 41 keywords and 16 patterns, such as format, shutdown and piped download-and-run commands, and from deleting 12 protected system paths. In plain terms, the authors built a safety switch to stop their own operators from breaking victim machines and drawing attention.

## Why HTTP/3 makes C2 harder to see

HTTP/3 runs on QUIC, which uses UDP instead of TCP. Unit 42 says this traffic may bypass deep packet inspection designed around TCP and that passive TLS interception is harder.

Many networks allow outbound UDP 443 because browsers use QUIC to reach large web services. That makes it a convenient lane for malware: it looks like normal browser traffic and often gets less scrutiny than HTTPS over TCP. The fallback to HTTP/2 means the malware keeps working even where UDP is blocked, so blocking QUIC does not stop it. It moves it back to a channel your tools can read.

## Who is TGR-STA-0049?

TGR-STA-0049 is Unit 42's name for the cluster behind both RATs. Unit 42 says the group has been active since at least March 2023 against government organisations in Southeast Asia, South America and Europe, and links it to the names REF7707, Earth Alux and Ink Dragon. It also ties the cluster to Squidoor, a backdoor also known as FINALDRAFT.

<figure>
  <img src="/assets/images/experimental/kukurat-http3-rat-quic-c2-southeast-asia-timeline.svg" alt="Timeline from the cluster's activity in March 2023 to Unit 42's November 2026 report." width="1200" height="675" loading="lazy">
  <figcaption>The cluster has been active for years, and the HTTP/3 RATs only reached public reporting in November 2026.</figcaption>
</figure>

Unit 42's report does not name a country. Check Point, in a December 2025 report on Ink Dragon, calls it a Chinese threat actor and says several vendors assess the cluster as PRC-aligned. Check Point also lists CL-STA-0049 among its aliases but does not say whether that matches Unit 42's TGR label.

The data the attackers wanted was political. Unit 42 says they collected documents and images about international relations and internal political affairs, and used a decoy PDF themed on a Myanmar election notice. For another state-linked campaign against government targets, see our breakdown of [VAPOR PANDA's ARTEX operation](/experimental/vapor-panda-artex-ai-agents-200-organisations/).

## How did the attackers get in?

Mostly through unpatched servers. Unit 42 says the main entry point was exploitation of vulnerable Microsoft Exchange and web servers to plant web shells, including variants of ASPXSpy, Godzilla and Suo5. Phishing with executables disguised as PDFs was a second track. Unit 42 does not name specific CVEs.

After that, the playbook was standard but thorough:

- **Spreading:** malicious log-on scripts on a compromised domain controller downloaded KUKURAT when users signed in. PsExec, WMI and WinRM were also used.
- **Credentials:** LSASS dumps through rundll32 and comsvcs.dll called by ordinal to dodge string matching, plus DCSync, Mimikatz, ProcDump, SharpDPAPI and registry hive dumps.
- **Email:** enumeration of accounts holding the Exchange ApplicationImpersonation role, then a loop granting FullAccess to every mailbox.
- **Execution:** DLL sideloading with XOR-encrypted shellcode, and a decoy installer wrapped around a GlobalProtect installer.

SOC Prime's summary of the report, published on 19 November, frames the entry the same way, as web shell exploitation combined with phishing.

<figure>
  <img src="/assets/images/experimental/kukurat-http3-rat-quic-c2-southeast-asia-attack-chain.svg" alt="Four-stage attack chain from web shell exploitation to log-on script spread, credential theft and mailbox access." width="1200" height="675" loading="lazy">
  <figcaption>The intrusions started with unpatched Exchange and web servers, not with anything unique to HTTP/3, per Unit 42.</figcaption>
</figure>

## How to detect KUKURAT and PerfectPioneer

1. **Get visibility of QUIC.** Log outbound UDP 443, and where browsers do not need it, block it so traffic falls back to TCP that your proxy can inspect. Unit 42 recommends this directly. Treat UDP 443 from servers as suspicious by default.
2. **Audit log-on scripts.** Review SYSVOL and Group Policy log-on scripts, and alert on unusual processes started under domain user accounts at sign-in.
3. **Catch the LSASS dump.** Alert on rundll32.exe loading comsvcs.dll, including calls by ordinal number rather than the export name.
4. **Lock down Exchange.** List who holds ApplicationImpersonation and watch Exchange logs for bursts of Add-MailboxPermission.
5. **Hunt web shells.** Check Exchange and IIS directories for unfamiliar .aspx files. Patch internet-facing servers fast; our piece on [Drupal Fail2Install](/experimental/drupal-fail2install-cve-2026-132165-explained/) shows how quickly exposed servers get hit after a fix lands.
6. **Use the indicators.** Unit 42 publishes roughly 70 file hashes, C2 domains and two IP addresses in the report. Sweep for them, but expect new infrastructure.

## What the report does not tell us

Unit 42 does not say how many organisations were hit, which countries beyond the Myanmar-themed lure, or which Exchange and web server flaws were used. The HTTP/3 trick is also not new on its own: it works because many defenders never turned on QUIC logging. Behaviour-based detection, like the approach in our guide to [detecting automated intrusions](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/), matters more than any hash list.

## The bottom line

KUKURAT shows a patient espionage crew moving its command traffic to the protocol many defenders do not inspect. HTTP/3 is not magic, and the intrusions still started with unpatched Exchange and web servers. Log QUIC, patch the edge, and watch your domain log-on scripts.

## Sources

- Palo Alto Networks Unit 42, [QUIC and Covert: Novel HTTP/3-Powered RATs Target Southeast Asian Governments](https://unit42.paloaltonetworks.com/custom-rats-target-southeast-asia-governments/), 16 November 2026
- SOC Prime, [HTTP/3-Powered RATs Target Southeast Asian Governments](https://socprime.com/?p=58447), 19 November 2026
- Check Point Research, [Inside Ink Dragon: Revealing the Relay Network and Inner Workings of a Stealthy Offensive Operation](https://research.checkpoint.com/2025/ink-dragons-relay-network-and-offensive-operation/), 16 December 2025

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
