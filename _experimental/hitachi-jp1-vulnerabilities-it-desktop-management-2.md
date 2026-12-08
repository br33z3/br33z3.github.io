---
title: "Hitachi JP1 Vulnerabilities: 49 CVEs, Four Rated 10.0"
short_title: "Hitachi JP1 CVEs"
description: "Hitachi JP1 vulnerabilities: 49 CVEs in JP1/IT Desktop Management 2 went public on 8 December 2026, four rated CVSS 10.0. Fixed in 13-50-07 and 12-60-14."
date: 2026-12-08
order: 340
image: /assets/images/experimental/hitachi-jp1-vulnerabilities-it-desktop-management-2.png
image_alt: "Hitachi JP1 vulnerabilities social card: 49 CVEs in JP1/IT Desktop Management 2, four rated CVSS 10.0"
tags: [Hitachi JP1 vulnerabilities, JP1/IT Desktop Management 2, CVE-2026-129561, CVE-2026-129608, IT asset management, patch management]
tldr:
  - "Hitachi published six advisories on 8 December 2026 covering 49 CVEs, CVE-2026-129558 to CVE-2026-129605 plus CVE-2026-129608, all in JP1/IT Desktop Management 2."
  - "17 of the 49 are rated critical and four score CVSS 3.1 10.0. 31 can be triggered over the network with no login and no user action, according to the published vectors."
  - "The fixed builds are 13-50-07 and 12-60-14 for the Manager and Operations Director components. Hitachi lists no fixed build for the older JP1/IT Desktop Management - Manager line."
  - "Hitachi does not report exploitation and none of the CVEs is in CISA's KEV catalog yet. Restrict network access to the management server until it is upgraded."
faq:
  - q: "What are the Hitachi JP1 vulnerabilities disclosed in December 2026?"
    a: "On 8 December 2026 Hitachi disclosed 49 vulnerabilities in JP1/IT Desktop Management 2, its IT asset and PC management product. They include stack buffer overflows, SQL injection, path traversal and missing authentication flaws, and are tracked as CVE-2026-129558 to CVE-2026-129605 and CVE-2026-129608."
  - q: "Which JP1/IT Desktop Management 2 versions are affected?"
    a: "The Manager component is affected from 10-50 up to 13-50-06, across every branch in between, and Operations Director from 11-01 up to 13-50-06. Job Management Partner 1/IT Desktop Management 2 - Manager 10-50 to 10-50-11 and some older JP1/IT Desktop Management - Manager 10-x builds are also listed for part of the CVEs."
  - q: "Which version fixes the JP1/IT Desktop Management 2 vulnerabilities?"
    a: "Hitachi lists 13-50-07 and 12-60-14 as the fixed versions for both JP1/IT Desktop Management 2 - Manager and Operations Director on Windows. Hitachi says to contact its support service for details on obtaining them."
  - q: "What is CVE-2026-129561?"
    a: "CVE-2026-129561 is a SQL injection vulnerability in JP1/IT Desktop Management 2 rated CVSS 3.1 10.0. Its vector says it is reachable over the network with no privileges or user interaction and that it can affect components beyond the vulnerable one."
  - q: "Are the Hitachi JP1 vulnerabilities being exploited?"
    a: "Hitachi's advisories do not mention exploitation, and as of the CISA KEV catalog released on 7 December 2026 none of these CVEs is listed. No public proof of concept had been reported when this article was written."
  - q: "Who found CVE-2026-129608?"
    a: "Hitachi credits Ruslan Sayfiev and Denis Faiustov of Fujitsu Limited for CVE-2026-129608, a CVSS 9.8 missing authentication flaw. The other five advisories in the batch name no reporter."
  - q: "Does the older JP1/IT Desktop Management (version 1) have a fix?"
    a: "Two of the advisories list JP1/IT Desktop Management - Manager 10-x builds as affected, but the fixed-products tables name only JP1/IT Desktop Management 2 builds 13-50-07 and 12-60-14. Owners of the older line should ask Hitachi support and plan a move to a fixed release."
  - q: "Were other JP1 products patched on 8 December 2026?"
    a: "Yes. The same day Hitachi published CVEs for JP1/Automatic Job Management System 3 (CVE-2026-115659, CVSS 9.4) and for JP1/Integrated Management 3 and 2 - Manager (CVE-2026-107473, CVE-2026-107475 and CVE-2026-109865, scored 9.9, 9.6 and 9.3)."
---

Hitachi has published 49 CVEs for a single product in a single morning, and four of them carry the maximum CVSS score of 10.0. The product is JP1/IT Desktop Management 2, the server many Japanese organisations use to inventory and manage every PC, server and smart device they own.

In short: the Hitachi JP1 vulnerabilities disclosed on 8 December 2026 are 49 flaws in JP1/IT Desktop Management 2 - Manager and Operations Director, tracked as CVE-2026-129558 to CVE-2026-129605 plus CVE-2026-129608. They were first made public by Hitachi in six security advisories and the matching CVE records, published at 05:03 UTC that day. Versions up to 13-50-06 are affected, and Hitachi's fixed builds are 13-50-07 and 12-60-14. There is no report of exploitation yet, and at the time of writing the only sources are Hitachi's own advisories and the CVE, NVD and GitHub advisory records built from them; no independent technical write-up exists.

* TOC
{:toc}

## What is JP1/IT Desktop Management 2?

JP1 is Hitachi's integrated operations management suite. Within it, JP1/IT Desktop Management 2 is the IT asset management product. Hitachi's product list says it automatically collects information about the software and hardware in use, from PCs and servers to virtual desktops, thin clients and smart devices, along with security information and operation logs.

That description explains why these bugs matter. An asset management server is, by design, a system that knows about every endpoint and talks to all of them. The vulnerable components are the central ones:

- **Manager**: the main management server, affected in every advisory.
- **Operations Director**: a related edition that Hitachi lists alongside Manager in all six advisories.
- **Job Management Partner 1/IT Desktop Management 2 - Manager**: the older product name used for the 10-50 releases.
- **JP1/IT Desktop Management - Manager**: the previous product generation, listed as affected in two of the advisories.

## What did Hitachi disclose on 8 December 2026?

Hitachi released six advisories on its global vulnerability information site, each with a revision history that reads "This page is released" on 8 December 2026. All 49 CVE identifiers were reserved by Hitachi on 16 November 2026 and published on 8 December.

<figure>
  <img src="/assets/images/experimental/hitachi-jp1-vulnerabilities-it-desktop-management-2-key-figures.svg" alt="Four headline figures: 49 CVEs, 17 critical, four rated CVSS 10.0 and 31 needing no login" width="1200" height="675" loading="lazy">
  <figcaption>Most of the batch is reachable without a password, which is what makes it urgent. Data: Hitachi advisories, CVE.org records.</figcaption>
</figure>

| Advisory ID | CVEs | Highest score | Notes |
|---|---|---|---|
| hitachi-sec-2026-1138 | 26 | 10.0 | Includes all four 10.0 flaws |
| hitachi-sec-2026-1112 | 18 | 9.8 | Also lists older JP1/IT Desktop Management - Manager builds |
| hitachi-sec-2026-1140 | 2 | 8.1 | Race condition and out-of-bounds write |
| hitachi-sec-2026-1139 | 1 | 9.8 | Path traversal, CVE-2026-129563 |
| hitachi-sec-2026-1141 | 1 | 9.8 | Missing authentication, CVE-2026-129564 |
| hitachi-sec-2026-192 | 1 | 9.8 | Missing authentication, CVE-2026-129608, credited to Fujitsu |

### How severe are the 49 CVEs?

By the scores Hitachi assigned, 17 are critical (9.0 or higher) and 32 are high (7.0 to 8.9). None is medium or low. The CVSS vectors also tell you how an attacker would reach each bug:

- 39 of the 49 require no privileges (PR:N).
- 31 combine network access, no privileges and no user interaction, the most dangerous profile.
- 7 require the attacker to be on an adjacent network (AV:A), and one needs local access.

CVSS, the Common Vulnerability Scoring System, rates a flaw from 0 to 10 based on how it is reached and what it lets an attacker do. A 10.0 also has a "scope changed" flag, meaning the impact reaches beyond the vulnerable component itself.

## Which flaws are the most dangerous?

The four CVSS 10.0 flaws are all in advisory hitachi-sec-2026-1138, and all four are reachable over the network without a login.

| CVE | Weakness | CVSS 3.1 |
|---|---|---|
| CVE-2026-129558 | Stack-based buffer overflow (CWE-121) | 10.0 |
| CVE-2026-129559 | Stack-based buffer overflow (CWE-121) | 10.0 |
| CVE-2026-129560 | External control of file name or path (CWE-73) | 10.0 |
| CVE-2026-129561 | SQL injection (CWE-89) | 10.0 |
| CVE-2026-129562 | Stack-based buffer overflow | 9.8 |
| CVE-2026-129563 | Path traversal (CWE-22) | 9.8 |
| CVE-2026-129564 | Missing authentication (CWE-306) | 9.8 |
| CVE-2026-129565 | Out-of-bounds write (CWE-787) | 9.8 |
| CVE-2026-129566 | SQL injection | 9.8 |
| CVE-2026-129572 | SQL injection | 9.8 |
| CVE-2026-129608 | Missing authentication | 9.8 |

A stack-based buffer overflow happens when a program copies more data into a fixed-size memory area than it can hold, which can let an attacker overwrite control data and run code. SQL injection is when input is pasted into a database query so an attacker can change what the query does. Missing authentication means a function that should require a login does not check for one.

Hitachi's advisories give only the CWE category, the score and the vector for each flaw. They do not name the affected endpoints, ports or services, so the practical impact of each bug cannot be confirmed from the public material.

### What kinds of bugs are in the batch?

The mix is dominated by memory-safety and input-handling flaws, the classic weakness categories of server software that parses network input.

<figure>
  <img src="/assets/images/experimental/hitachi-jp1-vulnerabilities-it-desktop-management-2-weakness-types.svg" alt="Bar chart of the 49 JP1/IT Desktop Management 2 CVEs grouped by CWE weakness type" width="1200" height="675" loading="lazy">
  <figcaption>Buffer overflows and path traversal account for 20 of the 49 CVEs. Data: CWE IDs in Hitachi's CVE records.</figcaption>
</figure>

The "other" group covers two heap-based buffer overflows (CWE-122), two classic buffer overflows (CWE-120), one integer overflow (CWE-190) and one race condition (CWE-362).

## Who is affected and how do you check your version?

You are affected if you run JP1/IT Desktop Management 2 - Manager or Operations Director at any version below the fixed builds. Hitachi lists these ranges on Windows in the largest advisory:

| Component | Affected versions | Fixed versions |
|---|---|---|
| JP1/IT Desktop Management 2 - Manager | 10-50 to 13-50-06, all branches between | 13-50-07, 12-60-14 |
| JP1/IT Desktop Management 2 - Operations Director | 11-01 to 13-50-06, all branches between | 13-50-07, 12-60-14 |
| Job Management Partner 1/IT Desktop Management 2 - Manager | 10-50 to 10-50-11 | Not listed |
| JP1/IT Desktop Management - Manager (older line) | 10-00 to 10-10-16, in advisories 1112 and 192 | Not listed |

The exact ranges differ slightly per advisory. For example, hitachi-sec-2026-1141 lists only branches from 12-10 upward. Two practical points follow:

- Fixes exist only on the 13-50 and 12-60 branches. If you run 13-11, 13-10, 12-50, 11-x or earlier, the fix means moving to a different branch, not applying a small update.
- 19 of the 49 CVEs also list the previous product generation, JP1/IT Desktop Management - Manager. Hitachi's fixed-products tables name no build for it.

To find your version, check the installed program list on the management server or the version information in the product. Hitachi says to contact its support service for details on obtaining the fixed products.

## How do the Hitachi JP1 vulnerabilities compare with earlier bulletins?

Hitachi's previous JP1/IT Desktop Management 2 advisory, hitachi-sec-2026-152, was updated on 27 October 2026 and listed 16 CVEs, with identifiers going back to 2022. Hitachi rated most of them with its own environmental score, and the highest was 7.3. The December batch is different in size, in severity and in its fresh 2026 identifiers assigned by Hitachi itself.

<figure>
  <img src="/assets/images/experimental/hitachi-jp1-vulnerabilities-it-desktop-management-2-timeline.svg" alt="Timeline from the October JP1 advisory to the 8 December 2026 release of 49 CVEs" width="1200" height="675" loading="lazy">
  <figcaption>Six weeks after a modest advisory, Hitachi published its biggest JP1 batch yet. Data: Hitachi, CVE.org, NVD, CISA KEV.</figcaption>
</figure>

| | October 2026 (hitachi-sec-2026-152) | December 2026 (six advisories) |
|---|---|---|
| CVEs | 16 | 49 |
| Highest score | 7.3 (Hitachi environmental score) | 10.0 (CVSS 3.1 base) |
| Identifier years | 2022 to 2026 | All 2026, assigned by Hitachi |
| Components | Manager | Manager, Operations Director, older Manager line |
| Exploitation reported | No | No |

The pattern is also familiar from other management software disclosed this month. Progress published 15 CVEs for its network monitor, covered in our article on the [WhatsUp Gold vulnerability CVE-2026-124048](/experimental/whatsup-gold-vulnerability-cve-2026-124048/), and remote management servers have been a target in the [N-able N-central 4everable2shell attacks](/experimental/n-central-4everable2shell-hotfix-2-exploited/). Tools that push software and commands to every endpoint are valuable to attackers because one compromise reaches the whole fleet.

### Other JP1 products patched the same day

Hitachi's 8 December release was not limited to IT Desktop Management. The CVE records published that day also include:

- **JP1/Automatic Job Management System 3**: CVE-2026-115659, a stack-based buffer overflow scored 9.4, affecting Manager, Agent and Agent Minimal Edition (advisory hitachi-sec-2026-1114).
- **JP1/Integrated Management 3 and 2 - Manager**: CVE-2026-107473 (server-side request forgery, 9.9), CVE-2026-107475 (URL redirection, 9.6) and CVE-2026-109865 (cross-site request forgery, 9.3).

If your organisation runs JP1, check all of them together, not only IT Desktop Management.

## Is anyone exploiting these flaws?

No exploitation has been reported. None of the six advisories mentions attacks, and the CISA Known Exploited Vulnerabilities catalog released on 7 December 2026, which holds 1,815 entries, does not list any of the 49 CVEs. No public proof of concept had been reported when this article was written.

That can change quickly. The records went live only on 8 December, and a batch of 49 flaws with 31 pre-authentication network bugs gives researchers a lot to compare against the patched build. Treat the absence of exploitation as a head start, not as a reason to wait.

## How do you detect attacks on JP1/IT Desktop Management 2?

Hitachi has published no indicators of compromise, so detection has to rely on behaviour. The following are standard checks for a management server, not guidance from Hitachi.

### Log sources to review

- **Network logs and firewall records** for connections to the Manager from hosts that are neither administrator workstations nor managed agents.
- **Windows event logs** on the Manager: new services, new local accounts, and processes started by the product's service accounts.
- **The product database** for administrator accounts, settings or distribution jobs nobody created.
- **The installation directory** for new or modified files, especially scripts or executables that appeared after the advisory date.

### Behaviours worth an alert

- Command shells or PowerShell started as children of JP1 service processes.
- Software distribution or remote-control jobs sent outside normal change windows.
- Outbound connections from the Manager to unfamiliar internet hosts.

For teams that map coverage to MITRE ATT&CK, the relevant techniques are T1190 (Exploit Public-Facing Application) for the initial bug, and T1072 (Software Deployment Tools) for the follow-on risk of an attacker using the management server to push code to endpoints. This mapping is ours; Hitachi does not publish one.

## How do you fix the Hitachi JP1 vulnerabilities?

<figure>
  <img src="/assets/images/experimental/hitachi-jp1-vulnerabilities-it-desktop-management-2-response-steps.svg" alt="Five response steps for JP1 administrators, from finding Manager servers to hunting for signs of compromise" width="1200" height="675" loading="lazy">
  <figcaption>Upgrade is the only fix; restricting network access buys time until it is done. Based on Hitachi's guidance plus standard hardening.</figcaption>
</figure>

Work through these in order:

1. **Inventory.** Find every JP1/IT Desktop Management 2 - Manager and Operations Director server, including test and branch-office instances.
2. **Check versions.** Anything below 13-50-07 on the 13 line or 12-60-14 on the 12 line is affected.
3. **Restrict access now.** Limit inbound connections to the Manager to administrator hosts and the agents it manages. Never expose it to the internet.
4. **Upgrade.** Move to 13-50-07 or 12-60-14, contacting Hitachi support for the media. Plan a branch change if you are on 13-11, 12-50 or older.
5. **Retire the old line.** If you still run JP1/IT Desktop Management - Manager 10-x, ask Hitachi for its position and plan a migration, since no fixed build is listed.
6. **Hunt.** Before and after upgrading, run the checks in the detection section, because an upgrade does not remove anything an attacker already left behind.
7. **Check the rest of JP1.** Review the Automatic Job Management System 3 and Integrated Management advisories released the same day.

## What is still unknown?

Several important details are missing from the public record:

- **Technical detail.** Hitachi publishes only a title, CWE and CVSS vector per CVE. Which service, port or request triggers each flaw is not stated.
- **Discovery.** Only one advisory credits reporters, Ruslan Sayfiev and Denis Faiustov of Fujitsu Limited. Who found the other 48 flaws, and how, is not said.
- **Fix availability.** The pages say to contact Hitachi support for fixed products. Whether the builds are already downloadable for every customer is not stated.
- **Older product.** The status of a fix for JP1/IT Desktop Management - Manager 10-x is not addressed.
- **Independent analysis.** As of 8 December no researcher or vendor outside Hitachi had published analysis, so all figures here come from Hitachi's own scoring.

## The bottom line

Hitachi has disclosed 49 vulnerabilities in JP1/IT Desktop Management 2, four of them rated 10.0 and 31 reachable without a login. Nobody is known to be exploiting them yet, but a server that manages every endpoint is a high-value target. Restrict access to it today and upgrade to 13-50-07 or 12-60-14 as soon as you can.

## Sources

- [Hitachi: Multiple Vulnerabilities in JP1/IT Desktop Management 2 (hitachi-sec-2026-1138)](https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-1138/index.html)
- [Hitachi: Multiple Vulnerabilities in JP1/IT Desktop Management 2 (hitachi-sec-2026-1112)](https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-1112/index.html)
- [Hitachi: Vulnerability in JP1/IT Desktop Management 2 (hitachi-sec-2026-1139)](https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-1139/index.html)
- [Hitachi: Multiple Vulnerabilities in JP1/IT Desktop Management 2 (hitachi-sec-2026-1140)](https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-1140/index.html)
- [Hitachi: Vulnerability in JP1/IT Desktop Management 2 (hitachi-sec-2026-1141)](https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-1141/index.html)
- [Hitachi: Vulnerability in JP1/IT Desktop Management 2 (hitachi-sec-2026-192)](https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-192/index.html)
- [Hitachi: JP1/IT Desktop Management 2 - Manager advisory hitachi-sec-2026-152 (Japanese, October 2026)](https://www.hitachi.co.jp/Prod/comp/soft1/security/info/vuls/hitachi-sec-2026-152/index.html)
- [Hitachi: JP1 product list](https://www.hitachi.com/products/it/software/prod/jp1/product/jp1/list/index.html)
- [CVE.org record for CVE-2026-129561](https://www.cve.org/CVERecord?id=CVE-2026-129561)
- [NVD entry for CVE-2026-129561](https://nvd.nist.gov/vuln/detail/CVE-2026-129561)
- [GitHub Advisory Database: critical advisories published December 2026](https://github.com/advisories?query=JP1)
- [CISA Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
