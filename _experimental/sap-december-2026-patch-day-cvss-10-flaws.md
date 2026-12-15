---
title: "SAP December 2026 Patch Day: Two 10.0 Flaws, 61 CVEs"
short_title: "SAP December Patch Day"
description: "SAP December 2026 Patch Day fixes 61 flaws, with CVSS 10.0 bugs in Commerce Cloud 2211-JDK21 and Kyma API Gateway 3.12.1. What to patch first and why."
date: 2026-12-15
order: 412
image: /assets/images/experimental/sap-december-2026-patch-day-cvss-10-flaws.png
image_alt: "SAP December 2026 Patch Day summary card with two CVSS 10.0 vulnerabilities"
tags: [SAP December 2026 Patch Day, SAP security notes, SAP Commerce Cloud, Kyma API Gateway, CVE-2026-120171, CVE-2026-120164, patch management]
tldr:
  - "SAP's December 2026 Patch Day, published on 8 December, brought 32 new security notes, 4 updated notes and 2 GitHub advisories. SecurityWeek counts 61 vulnerabilities in total, eight of them Critical."
  - "Two flaws score the maximum CVSS 10.0: CVE-2026-120171, a missing authorization check in SAP Commerce Cloud yForms (COM_CLOUD 2211-JDK21), and CVE-2026-120164, an unauthenticated access bug in Kyma API Gateway 3.12.1 and earlier."
  - "No source reports any December flaw as exploited in the wild, and none is in the CISA KEV catalog. SAP made no mention of exploitation."
  - "The Kyma fix (3.12.2) and the Cloud SDK fix (v4.10.0) were published on GitHub weeks before the advisories, so anyone diffing releases had a head start. Patch those first."
faq:
  - q: "When was SAP's December 2026 Patch Day?"
    a: "SAP published its December 2026 Security Patch Day on Tuesday 8 December 2026, the second Tuesday of the month, with 32 new notes, 4 updates to earlier notes and 2 GitHub security advisories."
  - q: "What is CVE-2026-120171?"
    a: "CVE-2026-120171 is a missing authorization check in the yForms component of SAP Commerce Cloud version COM_CLOUD 2211-JDK21. It is rated CVSS 10.0, can be reached over the network without logging in, and is fixed by SAP Note 3847861."
  - q: "What is CVE-2026-120164 in Kyma API Gateway?"
    a: "CVE-2026-120164 is a CVSS 10.0 JWT authorization bypass in Kyma API Gateway 3.12.1 and earlier. Overlapping APIRule v2 rules can leave the root path open, letting an unauthenticated user read and change backend data. Version 3.12.2 fixes it."
  - q: "Are any SAP December 2026 vulnerabilities exploited?"
    a: "No. SecurityWeek, SQ Magazine and Rescana all report that SAP did not flag any December 2026 flaw as exploited, and none was in the CISA Known Exploited Vulnerabilities catalog when this article was written."
  - q: "Which SAP Cloud SDK version fixes CVE-2026-120166?"
    a: "SAP's advisory names 4.9.2 as the fixed version, but the SAP cloud-sdk-js GitHub repository has no 4.9.2 release; the next release after 4.9.1 is v4.10.0 from 5 November 2026. Upgrade to 4.10.0 or later."
  - q: "How many vulnerabilities did SAP fix in December 2026?"
    a: "Counts differ by source. SAP lists 38 notes and advisories, SecurityWeek counts 61 vulnerabilities, Onapsis counts 39 new and updated notes and SecurityBridge counts 41 items, because each counts CVEs, notes and updates differently."
  - q: "Which SAP December 2026 notes should be patched first?"
    a: "Start with internet-facing systems: Kyma API Gateway (Note 3850693), SAP Commerce Cloud (Notes 3847861 and 3846764) and any build pipeline using the Cloud SDK OpenAPI generator. Then HANA (3804938) and Web Dispatcher (3808549)."
  - q: "Is the December SAP Web Dispatcher flaw new?"
    a: "CVE-2026-120161 (CVSS 9.0, Note 3808549) is a memory corruption bug in Extended Passport processing. Onapsis, as reported by SecurityWeek, says it matches CVE-2026-44756, a CVSS 10.0 Web Dispatcher flaw patched in September 2026."
---

Two of the bugs SAP fixed on 8 December 2026 score a perfect CVSS 10.0, and one of them had its fix sitting on GitHub for 34 days before anyone was told it was a security issue. Neither is known to be exploited yet, which is exactly why this is the week to patch.

In short: SAP's December 2026 Patch Day contains 32 new security notes, 4 updated notes and 2 GitHub advisories, covering 61 vulnerabilities by SecurityWeek's count. The two maximum-severity flaws are CVE-2026-120171, a missing authorization check in SAP Commerce Cloud version COM_CLOUD 2211-JDK21, and CVE-2026-120164, an unauthenticated access bug in Kyma API Gateway 3.12.1 and earlier. The release was first published on 8 December 2026 on SAP's Security Patch Day page and reported the same morning by SecurityWeek. This article explains each Critical note, who is exposed, how to check, and what order to patch in.

* TOC
{:toc}

## What is SAP Patch Day?

SAP Security Patch Day is the monthly release of security notes for SAP products, published on the second Tuesday of each month. A security note is SAP's name for a fix bulletin: it describes the flaw, lists affected component versions and points to the correction or workaround.

Since SAP runs finance, supply chain, HR and customer systems for large enterprises, a Critical note often affects systems that hold the most sensitive data in a company. SAP labels its most severe notes "HotNews", which roughly maps to Critical in CVSS terms.

### December 2026 by the numbers

SAP's own page lists 32 new notes, 4 updates to earlier notes and 2 GitHub security advisories, so 38 items. Seven notes are Critical, 13 High and 16 Medium, and one of the GitHub advisories adds an eighth Critical item.

<figure>
  <img src="/assets/images/experimental/sap-december-2026-patch-day-by-the-numbers.svg" alt="Four headline figures: 38 SAP notes and advisories, 61 vulnerabilities, 8 Critical, 0 exploited" width="1200" height="675" loading="lazy">
  <figcaption>December 2026 is a large SAP release with no known exploitation, which leaves defenders a rare head start. Data: SAP, SecurityWeek.</figcaption>
</figure>

The vulnerability count depends on who is counting. Several notes bundle more than one CVE, and some third-party notes carry eight CVEs at once.

| Source | What it counts | December 2026 figure |
|---|---|---|
| SAP Security Patch Day page | New notes, updates, GitHub advisories | 32 + 4 + 2 = 38 |
| SecurityWeek | Distinct vulnerabilities | 61 (8 Critical) |
| Onapsis | New and updated notes | 39 (8 HotNews, 14 High, 17 Medium) |
| SecurityBridge (via ERP Today) | Items in its own tally | 41 |
| SQ Magazine | Critical entries | 8 |

None of these numbers is wrong; they measure different things. For planning, the note list on SAP's page is the one that maps to actual work.

## The two CVSS 10.0 flaws

### CVE-2026-120171: SAP Commerce Cloud yForms

CVE-2026-120171 is a missing authorization check in the yForms component of SAP Commerce Cloud, affecting COM_CLOUD 2211-JDK21. SAP fixes it in Note 3847861. The CVSS vector (AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H, as listed by Rescana) means it is reachable over the network, needs no login and no user action, and can affect confidentiality, integrity and availability beyond the vulnerable component.

yForms is the Commerce Cloud module used to build and process web forms on storefronts. Because storefronts are public by design, the attack surface here is the open internet. SecurityOnline describes the impact as unintended external access to a component.

A second Commerce Cloud note lands at the same time: CVE-2026-91403 (CVSS 9.1, Note 3846764), an improper certificate validation flaw. SAP's listing ties it to Commerce Cloud instances created before 29 October 2026. A third note, 3854530 (CVSS 8.1), bundles Node.js fixes for the Commerce Cloud JavaScript Storefront.

### CVE-2026-120164: Kyma API Gateway

Kyma is SAP's open-source, Kubernetes-based runtime on the SAP Business Technology Platform (BTP). Its API Gateway exposes services and enforces authentication rules, called APIRules, in front of them.

According to the GitHub advisory GHSA-5gqh-vj87-4rjh, a JWT authorization bypass in Kyma API Gateway 3.12.1 lets an unauthenticated user send GET, POST, PUT and DELETE requests to the root path. The cause is overlapping APIRule v2 rules that break the documented priority and exclusion guarantees. In plain terms: you thought the root path was protected by a JWT rule, and another rule quietly opened it.

The advisory, published on 8 December 2026 and credited to GitHub user CiwanOeztopal, scores it CVSS 10.0. Vulnerable versions are 3.12.1 and earlier; the fix is 3.12.2. SAP tracks it as Note 3850693.

<figure>
  <img src="/assets/images/experimental/sap-december-2026-patch-day-critical-cvss.svg" alt="Bar chart of CVSS scores for seven Critical SAP December 2026 Patch Day items" width="1200" height="675" loading="lazy">
  <figcaption>Every Critical item scores 9.0 or higher, and two sit at the 10.0 ceiling. Data: SAP Security Patch Day page.</figcaption>
</figure>

## The other Critical notes, explained

### S4CRM: an update with manual steps (CVE-2026-109795, 9.9)

Note 3834842 was first released in November 2026 and updated this month. It covers a missing authorization check combined with XSLT code injection in the S4CRM survey component (S4CRM 204 to 206, S4CEXT 107 to 109, BBPCRM 713 to 714). ERP Today notes that it involves manual pre-implementation steps, so teams that applied it in November should re-read the updated note.

### SEEBURGER BIS in SAP GTS (9.8)

Note 3848885 fixes server-side template injection in the SEEBURGER Business Integration Server bundled with SAP Global Trade Services, tracked as CVE-2026-40477, CVE-2026-40478 and CVE-2026-41901. Server-side template injection is a bug where user input is evaluated by a template engine on the server, which can lead to code execution. Pathlock and Onapsis point to BIS 6.7.190 as the fixed build.

### Cloud SDK OpenAPI generator (CVE-2026-120166, 9.6)

This one is a developer tool, not a running server. The SAP Cloud SDK for JavaScript can generate client code from an OpenAPI specification. Per SAP's advisory GHSA-8h93-fq5g-cghx, the operation path pattern is pasted into generated JavaScript without escaping, so a crafted specification can inject code. The advisory says this can lead to OS command execution and access to environment variables and credentials, and that no workaround exists.

It needs user interaction: someone has to generate a client from a malicious or tampered specification. That is a realistic risk in CI pipelines that pull specifications from partners or public sources.

### SAP HANA and Web Dispatcher (9.1 and 9.0)

CVE-2026-120172 (Note 3804938) is a memory corruption bug in the SAP HANA network protocol handler. Rescana describes it as unauthenticated for anyone who can reach the HANA SQL port. Fixed revisions are SPS07 revision 79.11 and SPS08 revision 89.05.

CVE-2026-120161 (Note 3808549) is a memory corruption bug in Extended Passport (EPP) processing in SAP Web Dispatcher, with high attack complexity. EPP is a tracing header SAP components pass between each other. Onapsis, as reported by SecurityWeek, says it matches CVE-2026-44756, a CVSS 10.0 Web Dispatcher flaw patched in September 2026.

## The fixes that arrived before the advisories

The most useful detail for defenders is not in SAP's bulletin. It is in the GitHub release history.

Kyma API Gateway 3.12.2, the fixed version, was published on GitHub on 4 November 2026. The advisory explaining why it matters came out on 8 December, 34 days later. Likewise, the SAP cloud-sdk-js repository has no 4.9.2 release at all: after v4.9.1 (25 August 2026) the next release is v4.10.0, published on 5 November 2026. Rescana reached the same conclusion from npm and recommends 4.10.0.

<figure>
  <img src="/assets/images/experimental/sap-december-2026-patch-day-fix-before-advisory.svg" alt="Timeline showing Kyma and Cloud SDK fixes released in November, a month before the December advisories" width="1200" height="675" loading="lazy">
  <figcaption>Both GitHub-hosted fixes were public about a month before SAP called them security fixes. Data: GitHub releases and advisories.</figcaption>
</figure>

Two consequences follow. First, anyone who upgraded in November is already safe without knowing it. Second, an attacker who diffs releases of popular open-source projects could have spotted the change before the advisory. Nobody has reported that this happened, but it removes the comfort of thinking the clock started on 8 December.

## Who is affected and how to check exposure

Use this as a quick inventory list:

- **SAP Commerce Cloud on COM_CLOUD 2211-JDK21:** check whether Notes 3847861, 3846764 and 3854530 are applied, and whether your instance predates 29 October 2026.
- **Kyma on SAP BTP:** check the installed API Gateway module version. Anything at 3.12.1 or below is vulnerable. Then list APIRule v2 objects whose paths overlap with the root path.
- **Build systems using SAP Cloud SDK for JavaScript:** search lock files for the OpenAPI generator at versions from 1.41.0 up to below the fix. Upgrade to v4.10.0 or later.
- **SAP HANA 2.0:** confirm the revision and whether the SQL port is reachable from anything other than application servers.
- **SAP kernel family (Web Dispatcher, Gateway, Message Server):** Notes 3808549, 3805394, 3809047 and 3830809 affect kernel and Web Dispatcher releases from 7.22 to 9.21, per SAP's listing.
- **CommonCryptoLib:** four denial-of-service CVEs (CVE-2026-66769, CVE-2026-89132, CVE-2026-109792, CVE-2026-89123) span the kernel, HANA, SQL Anywhere and SAP IQ, each with its own note. The fix is CommonCryptoLib 8.6.5 or later.

## How to detect exploitation attempts

None of the sources publishes indicators of compromise or MITRE ATT&CK mappings for these flaws, since none is known to be exploited. The closest general technique is T1190 (Exploit Public-Facing Application); that mapping is ours, not SAP's.

Practical log sources to watch:

1. **Kyma ingress and gateway logs.** Look for successful POST, PUT and DELETE requests to the root path that carry no Authorization header. On a properly configured API these should be rejected.
2. **Commerce Cloud access logs.** Watch for unauthenticated requests to yForms endpoints that are not meant to be public, especially bursts from a single source.
3. **HANA connection logs.** Any connection to the SQL port from an address that is not an application server or admin host deserves a look, as do unexplained indexserver crashes.
4. **Web Dispatcher and kernel traces.** Unusual or oversized EPP headers and process restarts can point to probing of the memory corruption bugs.
5. **CI pipelines.** Review which OpenAPI specifications your builds consume and from where. A specification file changed by someone outside your team is the warning sign.

Expect public proof-of-concept code to change this picture. In past months, SAP flaws have moved quickly from patch to attack once researchers published details.

## What to patch first

<figure>
  <img src="/assets/images/experimental/sap-december-2026-patch-day-triage-order.svg" alt="Six-step patch order for SAP December 2026 notes, from Kyma API Gateway to CommonCryptoLib" width="1200" height="675" loading="lazy">
  <figcaption>Internet-facing and pipeline exposures first, internal kernel fixes last. Prioritisation by the author from SAP and vendor data.</figcaption>
</figure>

A prioritised order for most organisations:

1. **Kyma API Gateway (Note 3850693).** Upgrade to 3.12.2 or later and audit APIRule v2 objects for overlapping rules on the root path. CVSS 10.0, no login needed, and the fix has been public since November.
2. **SAP Commerce Cloud (Notes 3847861, 3846764, 3854530).** Storefronts face the internet. If you cannot patch at once, put an edge rule in front of non-public yForms paths, as Sesame Disk suggests.
3. **Cloud SDK OpenAPI generator (CVE-2026-120166).** Upgrade to v4.10.0 or later in every repository and CI image, and only generate clients from specifications you control.
4. **SAP HANA (Note 3804938) and Web Dispatcher (Note 3808549).** Restrict the HANA SQL port to known hosts while you schedule the revision update.
5. **S4CRM (Note 3834842) and SEEBURGER BIS in GTS (Note 3848885).** Read the S4CRM manual steps carefully, even if you applied the November version.
6. **Kernel, Gateway, Message Server and CommonCryptoLib notes.** Mostly information disclosure and denial of service; bundle them into the next kernel update.

## How December compares with recent SAP and Microsoft releases

| Release | Top CVSS | Exploited at release? | Notable detail |
|---|---|---|---|
| SAP December 2026 | 10.0 (two flaws) | No, per SAP and press | Two fixes on GitHub weeks early |
| SAP September 2026 (Web Dispatcher CVE-2026-44756) | 10.0 | Not stated in our sources | December's CVE-2026-120161 matches it, per Onapsis |
| SAP CVE-2025-42884 (Enterprise Portal) | SAP 6.5, Onapsis 10.0 | Exploitation attempts from early November 2026; CISA KEV on 20 November | Patched in November 2025, attacked a year later |
| Microsoft December 2026 Patch Tuesday | Critical RCEs | Yes: CyberScoop counts two exploited, BleepingComputer four zero-days | Over 1,300 CVEs |

The lesson from CVE-2025-42884, which we covered in [SAP CVE-2025-42884: Scored 6.5, Exploited as a 10](/experimental/sap-netweaver-cve-2025-42884-jndi-injection-exploited/), is that SAP flaws stay useful to attackers long after the patch. December has no zero-days, unlike [December 2026 Patch Tuesday](/experimental/december-2026-patch-tuesday-zero-days-wormable/), so the risk here is slow patching, not an emergency.

## Open questions

- **Who found the Commerce Cloud flaw?** SAP keeps researcher credits on a separate page. Onapsis says it helped SAP with 32 vulnerabilities in 19 notes, three of them with XBOW, but the per-CVE credits for the 10.0 flaws are not in the sources we read.
- **Which Cloud SDK version is "fixed"?** The advisory says 4.9.2; GitHub and, per Rescana, npm only offer 4.10.0. SAP has not explained the gap.
- **How many Kyma customers had overlapping rules?** The bug needs a specific rule layout. Nobody has said how common it is.
- **The SAP GitHub incident.** ERP Today notes that December's patch day arrived while SAP's separate GitHub security incident was still unresolved. SAP says it found no evidence of access to customer business data, but has not confirmed the impact on software integrity. Our earlier piece on [SAP Project Granite and the stolen GitHub tokens](/experimental/sap-project-granite-github-token-breach/) covers that story.

## The bottom line

SAP's December 2026 Patch Day has no zero-days but two CVSS 10.0 flaws in internet-facing cloud products, Commerce Cloud yForms and Kyma API Gateway. The Kyma and Cloud SDK fixes were public on GitHub a month before the advisories, so treat them as already known to attackers and patch them this week. Everything else can follow your normal SAP maintenance cycle, as long as the HANA SQL port is not reachable from where it should not be.

## Sources

- [SAP Security Patch Day, December 2026 (SAP Support)](https://support.sap.com/en/my-support/knowledge-base/security-notes-news/december-2026.html)
- [SAP Patches Critical Flaws on December 2026 Patch Day (SecurityWeek)](https://www.securityweek.com/sap-patches-critical-flaws-on-december-2026-patch-day/)
- [SAP Security Patch Day December 2026 (Onapsis)](https://onapsis.com/blog/sap-security-patch-day-december-2026/)
- [SAP Patch Tuesday December 2026 (Pathlock)](https://pathlock.com/blog/security-alerts/sap-patch-tuesday-december-2026-critical-vulnerabilities/)
- [SAP's December Patch Day Arrives With the GitHub Incident Unresolved (ERP Today)](https://erp.today/sap-december-2026-patch-day-github-incident/)
- [SAP December 2026 Patch Day fixes unauthenticated Commerce Cloud and HANA flaws (Rescana)](https://rescana.com/post/sap-december-2026-patch-day-fixes-unauthenticated-commerce-cloud-and-hana-flaws-patch-now)
- [SAP patches CVSS 10 flaws in Commerce Cloud (SQ Magazine)](https://sqmagazine.co.uk/sap-patches-cvss-10-flaws-commerce-cloud/)
- [SAP Dec 2026 Patch Day: Four Critical Flaws (Sesame Disk)](https://sesamedisk.com/sap-dec-2026-patch-day-critical-flaws/)
- [SAP December 2026 patches (SecurityOnline)](https://securityonline.info/sap-december-2026-patches-cve-2026-120171/)
- [GHSA-5gqh-vj87-4rjh: Unauthenticated Access in Kyma API Gateway (GitHub)](https://github.com/kyma-project/api-gateway/security/advisories/GHSA-5gqh-vj87-4rjh)
- [GHSA-8h93-fq5g-cghx: Code Injection in SAP Cloud SDK OpenAPI Generator (GitHub)](https://github.com/SAP/cloud-sdk-js/security/advisories/GHSA-8h93-fq5g-cghx)
- [Microsoft December Patch Tuesday (CyberScoop)](https://cyberscoop.com/microsoft-december-2026-patch-tuesday-1329-vulnerabilities/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
