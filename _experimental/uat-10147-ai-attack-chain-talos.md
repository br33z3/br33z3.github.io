---
title: "UAT-10147: 656,857 Targets and 209 AI-Built Attack Files"
short_title: "UAT-10147 Attack Chain"
description: "UAT-10147, a Chinese-speaking crime group, left 6,360 files on an open server. Cisco Talos found 209 AI-built tools, 656,857 targets and a Vietnam breach."
date: 2026-12-05
order: 299
image: /assets/images/experimental/uat-10147-ai-attack-chain-talos.png
image_alt: "UAT-10147 social card summarising the AI-assisted attack chain Cisco Talos rebuilt"
tags: [UAT-10147, Cisco Talos, AI-assisted attacks, threat intelligence, ArcGIS, cPanel, n-day exploitation]
tldr:
  - "UAT-10147 is a Chinese-speaking, financially motivated cybercrime group that Cisco Talos first described on 20 August 2026. On 3 December 2026 Talos published a reconstruction of its operations from 6,360 files (about 15 GB) found on an exposed server."
  - "The files list 656,857 network targets, mostly in Asia-Pacific, with 20,427 marked high interest. Talos found strong signs of AI creation in 209 files."
  - "Broad scanning produced few results. Focused, AI-adapted n-day campaigns worked better: 24 CyberPanel hosts, 18 PHP-CGI systems and 6 cPanel/WHM endpoints were confirmed."
  - "Against a Vietnamese government ArcGIS server, most attacks failed, but the group downloaded two Service Definition packages holding more than 150 files of usernames, workstation names and GIS details."
faq:
  - q: "What is UAT-10147?"
    a: "UAT-10147 is the name Cisco Talos uses for a Chinese-speaking, financially motivated cybercrime group. Talos assesses with moderate-to-high confidence that it belongs to an emerging class of intrusion operators that use agentic AI to scale their attacks."
  - q: "What did Cisco Talos find in the UAT-10147 open directory?"
    a: "Talos analysed 6,360 files, about 15 GB, from an exposed server used by the group: target lists, password dictionaries, attack scripts, execution logs, packet captures and web shells. 209 of the files showed strong signs of being created with AI."
  - q: "How many systems did UAT-10147 attack?"
    a: "The files list 656,857 network targets and 20,427 high-interest targets, mostly in Asia-Pacific. Those are systems listed or scanned, not confirmed breaches. Confirmed compromises number in the dozens, such as 24 CyberPanel hosts and 6 cPanel/WHM endpoints."
  - q: "Did AI hack the Vietnamese government server on its own?"
    a: "No evidence shows that. Talos says the operator directed the attempts through instructions to an LLM and assesses with medium confidence that AI automated parts of the chain. Most attempts failed; the group did download two ArcGIS Service Definition packages."
  - q: "Which vulnerabilities does UAT-10147 exploit?"
    a: "The December report names CVE-2023-21554 (MSMQ QueueJumper), CVE-2024-51567 (CyberPanel), CVE-2024-4577 (PHP-CGI), CVE-2026-41940 (cPanel/WHM authentication bypass) and WordPress plugin flaws including CVE-2024-28000, CVE-2024-10924, CVE-2023-6553, CVE-2020-25213 and CVE-2023-6063. All were already public."
  - q: "How can I detect UAT-10147 activity?"
    a: "Block and hunt for the IP 139.180.197.150 that Talos published, apply the Talos Snort rules, and watch internet-facing servers for bursts of exploit attempts against old CVEs, ArcGIS upload and admin endpoint probing, password spraying against OAuth token endpoints and new web shells."
  - q: "Is UAT-10147 a state-sponsored group?"
    a: "Talos describes it as a financially motivated cybercrime group, not a state actor. Its earlier activity included SEO fraud with the BadIIS malware and data theft. Talos does not name a nation-state sponsor or individuals."
---

UAT-10147 left its own workshop open. A Chinese-speaking cybercrime group exposed a server holding 6,360 files, and Cisco Talos used them to rebuild how the group uses AI to attack hundreds of thousands of systems, including a Vietnamese government server.

The short answer: UAT-10147 is a financially motivated, Chinese-speaking group that Talos first named on 20 August 2026. Talos's new report, first published on 3 December 2026 by Talos researcher Joey Chen, shows the group listing 656,857 network targets and using AI to adapt public exploits, with 209 files bearing strong signs of AI creation. AI made the group faster and wider. It did not make most of its attacks succeed.

* TOC
{:toc}

## What is UAT-10147?

UAT-10147 is a tracking name from Cisco Talos, the threat intelligence team of Cisco. "UAT" is the prefix Talos uses for activity clusters it has not tied to a known, named group.

In its first report, published on 20 August 2026, Talos called UAT-10147 a Chinese-speaking cybercrime group. Talos "assesses with moderate-to-high confidence" that it is one of a new class of financially motivated intrusion operators that build agentic AI into their work. Agentic AI means models that can plan and run multi-step tasks, such as scanning and exploiting, with limited human input.

The group's motive is money. The August report linked it to SEO fraud through BadIIS, malware that hijacks IIS web servers to push search-engine spam, and to data theft. Victims then sat in Brazil, Bolivia, China, Canada and Vietnam, across government, universities, media, technology and gaming.

## What is new in the December 2026 report?

The 3 December report, titled "Countering AI with AI: Reconstructing UAT-10147's observed operational attack chain," is a new development on an actor first made public in August. It is based on a much larger evidence set: an exposed server where the group kept its working files.

An open directory is a web server folder that lists its contents to anyone who browses to it. For defenders it is a gift: tools, logs and target lists in the attacker's own words. Talos published one indicator for it in its IOC repository on GitHub on 3 December 2026: the IP address `139.180.197.150`, which Cyber Press describes as the actor's download server.

<figure>
  <img src="/assets/images/experimental/uat-10147-ai-attack-chain-talos-by-the-numbers.svg" alt="Four headline figures from the UAT-10147 open directory: targets, high-interest targets, files and AI-built files" width="1200" height="675" loading="lazy">
  <figcaption>The scale is large, but these counts are targets and files, not confirmed victims. Data: Cisco Talos.</figcaption>
</figure>

### What the 15 GB contained

According to Talos and the Cyber Press summary of the report, the 6,360 files included:

- Target lists totalling 656,857 network targets, 20,427 of them marked high interest
- Password dictionaries and brute-force logs
- Exploit scripts, many adapted from public proof-of-concept (PoC) code
- Execution logs and packet captures
- Web shells, the small server-side scripts attackers plant to keep control of a web server

Targets were concentrated in the Asia-Pacific region: China, Vietnam, Malaysia, Taiwan, Japan, Pakistan, India, Australia and other parts of Southeast Asia.

## How did Talos decide which files were AI-made?

Talos judged 209 of the 6,360 files to show strong signs of AI creation. It did not rely on code style alone. Saved conversations and leftover model output carried the most weight, rapid script iteration counted as medium evidence, and boilerplate comments counted least.

Talos also says timing by itself cannot prove AI use. That caution matters, because a fast human with templates can look like a model.

### Countering AI with AI

The report's title describes Talos's own method. A deterministic preprocessing step, meaning fixed scripts rather than a model, cut about 15 GB down to roughly 1 MB of summaries. An LLM then helped link scripts to logs and describe what happened.

Talos re-ran generated analysis code and graded each output against the original evidence. It says the model was useful for descriptive work, but conclusions about intent, AI authorship and remediation priorities needed far more human review. That is a useful template for any security team trying to use AI on large incident datasets.

## How did UAT-10147 attack the Vietnamese government server?

The most detailed case in the report is a Vietnamese government server running Esri ArcGIS Server, software that publishes maps and geographic data over the web. Talos rebuilt the attack in phases from the group's own logs and scripts.

<figure>
  <img src="/assets/images/experimental/uat-10147-ai-attack-chain-talos-vietnam-arcgis-chain.svg" alt="Six-stage attack chain UAT-10147 ran against a Vietnamese government ArcGIS server" width="1200" height="675" loading="lazy">
  <figcaption>Most stages failed; the ArcGIS phase still leaked internal details through two downloaded packages. Data: Cisco Talos.</figcaption>
</figure>

### Phase 1: reconnaissance and network services

An Nmap scan showed IIS on ports 80 and 443, Microsoft Message Queuing (MSMQ) on 1801, RPC on 2103, 2105 and 2107, and RDP moved to port 33899.

The group cloned a public PoC for QueueJumper, CVE-2023-21554, a public MSMQ remote code execution bug, changed the target IP and sent three crafted packets to port 1801. Talos reports with high confidence that an LLM interpreted the PoC and helped write the Python.

RDP brute force with a custom password list followed, along with an attempt to capture NTLM hashes through an SMB server and a server-side request forgery (SSRF), a flaw that makes a server send requests on the attacker's behalf. The SMB path failed and was dropped.

### Phase 2: web applications

The group then turned to three web front ends:

- **An exam portal:** password guessing against an OAuth2 token endpoint with 22 organisation-themed passwords and four admin accounts. Talos says AI produced 13 strategies to get around rate limits and CAPTCHA.
- **A management API:** JSON Web Token (JWT) attacks with 800 candidate HS256 secrets and the "alg:none" trick, SMTP configuration hijacking, mass assignment of an Admin role, MSSQL `xp_cmdshell`, .NET deserialization and XML external entity (XXE) tests.
- **The main portal:** analysis of Angular bundles and source maps, then an attempt to upload an ASPX web shell through a file upload API.

### Phase 3: ArcGIS

Four Python scripts aimed at ArcGIS were created or deployed within 15 minutes. One mapped the service broadly, including an SSRF test and Zip Slip uploads (archives with paths that escape the target folder). A deeper Zip Slip script appeared 3 minutes 14 seconds later, with 15 path traversal variants and nine candidate web shell paths. A third script ran nine probes, including admin password guessing with names such as siteadmin, admin, arcgis and publisher.

That third script downloaded two Service Definition (SD) packages, the files ArcGIS uses to publish a map service. The larger one held more than 150 files exposing usernames, workstation names, Portal URLs, geodatabase and feature class names, and GIS content. A fourth script added GIS-specific accounts to password spraying lists.

### The RSA-512 detour

The logs also show a ten-day attempt to factor a 512-bit RSA public key, using a custom script, GMP-ECM, Msieve, YAFU and CADO-NFS. The final CADO-NFS sieving process died on 9 May 2026 with exit code -9, and the run crashed. Talos says no keys were recovered, though the leftover files would let someone resume.

## What did the wider n-day campaigns achieve?

An n-day is a vulnerability that is already public and usually patched, as opposed to a zero-day. This is where UAT-10147 got its clearest wins, and where AI helped most: adapting public exploits quickly and running them at scale.

<figure>
  <img src="/assets/images/experimental/uat-10147-ai-attack-chain-talos-nday-results.svg" alt="Bar chart of confirmed UAT-10147 hits on CyberPanel, PHP-CGI and cPanel systems" width="1200" height="675" loading="lazy">
  <figcaption>Thousands of attempts produced dozens of confirmed hits, all on vulnerabilities with patches available. Data: Cisco Talos.</figcaption>
</figure>

| Target | Vulnerability | Scale tested | Confirmed result |
|---|---|---|---|
| CyberPanel | CVE-2024-51567 | 13,028 IPs | Command execution on 24 hosts |
| PHP-CGI | CVE-2024-4577 | 200,000 of 486,677 Masscan records | 18 systems returned the test marker |
| cPanel/WHM | CVE-2026-41940 auth bypass | Runs of 31,639 and 24,527 endpoints | 6 endpoints confirmed for RCE or password change |
| WordPress plugins | 12 CVEs checked, 5 with follow-on exploits | Domains from RapidDNS | Not quantified in the report |

The cPanel chain is the clearest AI example: Talos says a four-stage exploit was adapted from a GitHub PoC with AI, then rerun in large batches, including a 50-run retry. The WordPress exploits named are CVE-2024-28000, CVE-2024-10924, CVE-2023-6553, CVE-2020-25213 and CVE-2023-6063.

Broad scanning for ThinkPHP, Drupal, Redis, RDP, Log4j, SMB, SMTP and other services produced few verified compromises.

## Who is affected and how do you check exposure?

You are in the group's sights if you run internet-facing servers in Asia-Pacific, especially government, hosting or web platforms. In practice the real filter is simpler: an unpatched, well-known flaw on a public server.

Check exposure in this order:

1. Search firewall, proxy and web logs for any traffic to or from `139.180.197.150`.
2. Confirm patch levels for CyberPanel, PHP-CGI, cPanel/WHM and WordPress plugins named above.
3. Check that MSMQ (TCP 1801) is not reachable from the internet and that the CVE-2023-21554 update is installed.
4. For ArcGIS Server, check whether admin, upload and publishing endpoints and Portal items are reachable without authentication, and whether SD packages can be downloaded anonymously.

## How do you detect UAT-10147?

Talos does not publish MITRE ATT&CK technique IDs for this report. The mapping below is our own reading of the behaviour Talos describes, to help with hunting.

| Behaviour from the report | ATT&CK technique (our mapping) | Where to look |
|---|---|---|
| Mass scanning of public services | T1595 Active Scanning | Edge firewall, IDS, NetFlow |
| Public PoC exploits against n-days | T1190 Exploit Public-Facing Application | WAF, web server logs, Snort |
| OAuth, RDP and ArcGIS password guessing | T1110 Brute Force | IdP logs, Windows 4625, ArcGIS logs |
| ASPX and other web shells | T1505.003 Web Shell | File integrity monitoring, EDR on IIS |
| Downloading SD packages | T1213 Data from Information Repositories | ArcGIS Portal and web access logs |

### Concrete signals

- Bursts of requests from one source trying several unrelated old CVEs in minutes, which fits script-driven, AI-adapted exploitation.
- Many failed calls to an OAuth2 `/token` endpoint with rotating user agents or timing, the kind of rate-limit evasion Talos describes.
- JWTs with `alg` set to `none`, or many signature failures in a short window.
- Requests with `../` sequences in ArcGIS upload or publishing parameters, and anonymous downloads of SD files.
- New `.aspx` or `.ashx` files in web roots, and the IIS worker process spawning `cmd.exe` or PowerShell.

### Talos coverage

The December post lists Snort 2 and Snort 3 rules, including SIDs 30790 to 30793 and 62834 to 62836, and Snort 3 SIDs 300055 to 300058. The August report added ClamAV signatures and Snort SIDs 66696 and 66697, and described Windows persistence through a scheduled task named "Google Chrome Start", certutil downloads, EfsPotato privilege escalation, Defender exclusions and a rogue admin account. For the full rule lists, read the Talos posts directly.

## How do you mitigate it?

1. **Patch the named n-days first.** Every confirmed compromise in the report used a public, patched flaw. CyberPanel, PHP-CGI, cPanel/WHM and WordPress plugins come first.
2. **Shrink exposed admin surfaces.** Put ArcGIS admin, publishing and upload endpoints, MSMQ and RDP behind a VPN or allow-list. Moving RDP to port 33899 did not hide it from Nmap.
3. **Lock down data packages.** Make Portal items and SD packages require authentication; they reveal internal names useful for the next attack.
4. **Harden authentication endpoints.** Enforce lockouts and MFA for admin accounts, and reject unsigned JWTs.
5. **Monitor web roots.** Alert on new script files in IIS and other web directories, and on web server processes starting shells.
6. **Protect .NET machine keys.** The August report shows the group exploiting ASP.NET ViewState with stolen keys; Talos called key confidentiality the most critical control there.

## How does the December report compare with the August one?

The two Talos reports describe the same actor from different angles.

<figure>
  <img src="/assets/images/experimental/uat-10147-ai-attack-chain-talos-timeline.svg" alt="Timeline of UAT-10147 events from the May 2026 RSA attempt to December 2026 coverage" width="1200" height="675" loading="lazy">
  <figcaption>The December report is a new development on an actor Talos first named in August. Data: Cisco Talos, Cyber Press.</figcaption>
</figure>

| | August 2026 report | December 2026 report |
|---|---|---|
| Evidence | Download and management servers | 6,360-file open directory |
| Targets | About 170,000 URLs in 17 files | 656,857 network targets |
| AI tools | PentestGPT, DeepAudit, AI-written exploit playbooks | 209 AI-made files, LLM-adapted PoCs |
| Main technique | ASP.NET ViewState RCE with stolen machine keys | n-day campaigns, ArcGIS and web app attacks |
| Malware | SPECTRE implant, QuasarRAT, Gh0stCringe, NoodleRAT, BadIIS | Web shells; implants not the focus |

For a different model of AI misuse, where the model sits inside the malware rather than beside the operator, see our analysis of the [Neural Override RAT that asks an LLM what to do](/experimental/neural-override-rat-ai-telegram-scada/). For another AI-assisted Linux campaign, read how [CyberStrikeAI was used against an ISP](/experimental/cyberstrikeai-isp-linux-intrusion-microsoft/).

## Is AI making UAT-10147 unstoppable?

No, and the report is clear about it. AI widened the group's reach and cut the time to adapt exploits, but the logs are full of failures: RDP brute force, SMB hash capture, web portal attacks and a ten-day RSA factoring run all came to nothing.

In the RSA section, Talos assesses with medium confidence that the actor used AI to automate the chain and says the attempts there were started by the operator through LLM instructions, with none succeeding in the observed data. Where the group did win, it was on old, patched bugs.

That fits what defenders keep seeing: AI lowers the cost of trying, not the cost of a patched, well-configured server. Our guide to [detecting AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers the operator-side signals in more depth.

## What is still unknown?

- **Who the victims are.** Apart from the Vietnamese government server, the report does not name organisations, and the 656,857 figure counts targets, not breaches.
- **What the SD data was used for.** Talos describes what the packages exposed, not any later use.
- **Which model the group used.** The reports do not name a specific commercial LLM for the December activity.
- **Whose RSA key it was.** The report describes the factoring attempt but not the key's owner.
- **Whether the server is still live.** Talos published one IP; the group may have moved.
- **ATT&CK coverage.** Talos does not provide official technique IDs, so the mapping above is ours.

## The bottom line

UAT-10147 shows what AI-assisted crime looks like at the end of 2026: one group, hundreds of thousands of targets and AI-adapted exploits, but confirmed wins only where old bugs went unpatched. Patch the public n-days, hide admin endpoints and watch your web roots, and most of this campaign has nothing to land on.

## Sources

- [Cisco Talos: Countering AI with AI, reconstructing UAT-10147's observed operational attack chain (3 December 2026)](https://blog.talosintelligence.com/countering-ai-with-ai-reconstructing-uat-10147s-observed-operational-attack-chain/)
- [Cisco Talos: UAT-10147, Chinese-speaking adversary integrates agentic AI into post-compromise operations (20 August 2026)](https://blog.talosintelligence.com/uat-10147-chinese-speaking-adversary-integrates-agentic-ai-into-post-compromise-operations/)
- [Cisco Talos IOCs repository, 2026/12](https://github.com/Cisco-Talos/IOCs/tree/main/2026/12)
- [Cyber Press: Hackers use AI to target 650,000 servers and extract sensitive government files (4 December 2026)](https://cyberpress.org/ai-assisted-hackers-steal-government-files/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
