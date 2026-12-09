---
title: "December 2026 Patch Tuesday: 4 Zero-Days, 17 Wormable"
short_title: "December Patch Tuesday"
description: "December 2026 Patch Tuesday: 1,323 to 1,541 flaws depending on who counts, 2 exploited and 2 public zero-days, 17 wormable bugs. What to patch first."
date: 2026-12-09
order: 350
image: /assets/images/experimental/december-2026-patch-tuesday-zero-days-wormable.png
image_alt: "Social card about the December 2026 Patch Tuesday zero-days and wormable bugs"
tags: [Patch Tuesday, Microsoft, zero-day, Exchange Server, Azure API Management, SharePoint, vulnerability management]
tldr:
  - "Microsoft's December 2026 Patch Tuesday, released on 8 December 2026, is the largest on record: Tenable counts 1,323 CVEs, Zero Day Initiative and Rapid7 count 1,329, and BleepingComputer counts 1,541 because it includes Mariner Linux fixes."
  - "Two flaws were exploited before the release: an Exchange Server Outlook on the web XSS (CVE-2026-145693, CVSS 9.3) and an Azure API Management Classic flaw (CVE-2026-139934, CVSS 9.8). Both are in CISA's KEV catalog."
  - "Two more were public before the fix: a Windows Narrator lock screen bypass (CVE-2026-135312) and the Entra Connect 'Syncjacking' privilege escalation (CVE-2026-20961)."
  - "ZDI counts 17 wormable bugs. Its priority order is Exchange mitigation, APIM secret rotation, Windows OLE, SharePoint and the .NET Framework fix for NemesIIS."
faq:
  - q: "How many vulnerabilities did Microsoft fix in December 2026 Patch Tuesday?"
    a: "It depends on who counts. Tenable counts 1,323 CVEs, Zero Day Initiative and Rapid7 count 1,329 Microsoft CVEs, and BleepingComputer counts 1,541 because it includes Azure Linux (Mariner) open-source fixes. All agree it is the largest Patch Tuesday Microsoft has shipped."
  - q: "Which zero-days were fixed in December 2026 Patch Tuesday?"
    a: "Two exploited flaws, CVE-2026-145693 in Exchange Server and CVE-2026-139934 in Azure API Management, and two publicly disclosed flaws, CVE-2026-135312 in Windows Narrator and CVE-2026-20961 in Microsoft Entra Connect Sync."
  - q: "Is there a patch for the Exchange zero-day CVE-2026-145693?"
    a: "Rapid7 and ZDI say no Exchange security update had shipped as of 8 December 2026, only a mitigation. Exchange Server Subscription Edition gets it automatically through the Exchange Emergency Mitigation Service; air-gapped servers can use the Exchange On-premises Mitigation Tool. Exchange 2016 and 2019 are out of support."
  - q: "Do I need to do anything for the Azure API Management vulnerability CVE-2026-139934?"
    a: "Microsoft fixed the service around 19 November 2026, but the fix does not invalidate secrets that may already have been stolen. Rotate APIM secrets and any Key Vault secrets APIM references, and review logs for activity during the exposure window. APIM v2 and Consumption tiers are not affected."
  - q: "What is Syncjacking (CVE-2026-20961)?"
    a: "Syncjacking is a privilege escalation in Microsoft Entra Connect Sync, credited to Tomer Nahum of Semperis. An attacker with write rights on a synced on-premises account can re-link a cloud administrator account to an account they control. The fix blocks hard matching to cloud accounts that hold an Entra role."
  - q: "What are the most dangerous non-exploited bugs in December 2026 Patch Tuesday?"
    a: "ZDI and Tenable highlight Windows OLE RCE CVE-2026-135353, two SharePoint RCEs (CVE-2026-130196 and CVE-2026-136562) and the .NET Framework NemesIIS RCE CVE-2026-142748. All are CVSS 9.8, unauthenticated and rated Exploitation More Likely."
  - q: "How many CVEs has Microsoft patched in 2026?"
    a: "ZDI puts the 2026 total just above 6,600 Microsoft CVEs, and Tenable's Satnam Narang told The Hacker News it is nearly 6,500, a 474% increase over 1,130 in 2025. ZDI says the previous yearly record was about 1,250 in 2020."
---

Microsoft shipped more security fixes on one Tuesday in December 2026 than it did in the whole of 2025. The release is so large that the four main trackers cannot even agree on its size: 1,323, 1,329 or 1,541 vulnerabilities, depending on who is counting.

The December 2026 Patch Tuesday, published by Microsoft on 8 December 2026, fixes about 1,329 Microsoft CVEs, including two vulnerabilities exploited before the release (Exchange Server CVE-2026-145693 and Azure API Management CVE-2026-139934) and two that were public before a fix (Windows Narrator CVE-2026-135312 and Entra Connect Sync CVE-2026-20961). The Exchange bug still had no security update on release day, only a mitigation. This guide covers what each zero-day does, why the counts differ, the 17 wormable bugs and a patch order you can use this week.

* TOC
{:toc}

## What is in the December 2026 Patch Tuesday?

The short answer: a record number of fixes, four zero-days and an unusual number of unauthenticated remote code execution (RCE) bugs. RCE means an attacker can run their own code on the target over the network.

Tenable's breakdown is the most complete one published so far. It counts 1,323 CVEs across 293 products and components, with 102 rated Critical and 1,221 Important. Elevation of privilege makes up 42.6% of the release and remote code execution 29.5%.

<figure>
  <img src="/assets/images/experimental/december-2026-patch-tuesday-zero-days-wormable-key-numbers.svg" alt="Four headline figures from the December 2026 Patch Tuesday: 1,329 CVEs, 2 exploited, 17 wormable, 102 Critical." width="1200" height="675" loading="lazy">
  <figcaption>The December release in four numbers: a record CVE count, two exploited bugs and 17 wormable flaws. Data: Tenable, Zero Day Initiative, Microsoft.</figcaption>
</figure>

The products with the most fixes, according to Tenable, are Excel (115), SQL Server (103), Word (54), Hyper-V (52), Visual Studio (43) and SharePoint (42). Rapid7 counts 811 of the fixes in Windows.

### December 2026 Patch Tuesday at a glance

| Item | Detail |
|---|---|
| Release date | 8 December 2026 |
| Total CVEs | 1,323 (Tenable), 1,329 (ZDI, Rapid7), 1,541 (BleepingComputer) |
| Critical | 102 (Tenable) |
| Exploited before release | CVE-2026-145693 (Exchange), CVE-2026-139934 (Azure APIM) |
| Publicly disclosed | CVE-2026-135312 (Narrator), CVE-2026-20961 (Entra Connect) |
| Wormable (ZDI) | 17, four rated Exploitation More Likely |
| Highest CVSS | 10.0, CVE-2026-133300 in Azure Center for SAP Solutions |

## Why do the CVE counts disagree?

Each tracker draws the line in a different place, and in a month this size the differences add up to hundreds of CVEs.

- **Tenable (1,323)** leaves out two CVEs that Microsoft had already fixed through servicing and that need no customer action.
- **ZDI and Rapid7 (1,329)** count Microsoft's own products. Dustin Childs of ZDI admits the count is "a bit confusing" this month.
- **BleepingComputer (1,541)** includes Azure Linux (Mariner) rows, which are Linux kernel and open-source fixes. It also says it left out 548 flaws Microsoft fixed earlier in December, 546 of them in Mariner.

The Hacker News report adds a third view: 197 non-Microsoft vulnerabilities on top of the Microsoft ones. Its own product subtotals do not add up to its headline, which is a sign of how messy the data is.

<figure>
  <img src="/assets/images/experimental/december-2026-patch-tuesday-zero-days-wormable-cve-counts.svg" alt="Bar chart comparing December 2026 Patch Tuesday CVE totals from Tenable, ZDI and Rapid7, and BleepingComputer." width="1200" height="675" loading="lazy">
  <figcaption>The same release counted three ways: the gap comes from Linux (Mariner) fixes and already-serviced CVEs. Data: Tenable, ZDI, Rapid7, BleepingComputer.</figcaption>
</figure>

The practical lesson is simple. Do not measure your patch progress against a headline number. Measure it against the KBs and product versions in your own estate.

## Which zero-days were fixed?

Four, but "fixed" means something different for each of them. Rapid7 even argues that nothing in the 8 December release itself was exploited, because both exploited bugs were published out of band in the days before. Tenable and ZDI count them as part of the release. The CVE IDs are the same either way.

| CVE | Product | CVSS | Status | Action |
|---|---|---|---|---|
| CVE-2026-145693 | Exchange Server (OWA) | 9.3 | Exploited | Mitigation only |
| CVE-2026-139934 | Azure API Management Classic | 9.8 | Exploited | Rotate secrets |
| CVE-2026-135312 | Windows Narrator | 6.8 | Public | Patch Windows 11 24H2+, Server 2025 |
| CVE-2026-20961 | Entra Connect Sync | 7.2 | Public | Update Entra Connect |

### CVE-2026-145693: Exchange Server Outlook on the web XSS

This is a cross-site scripting flaw (XSS), a bug that lets attacker-supplied script run inside someone else's browser session. A crafted email opened in Outlook on the web (OWA) runs script as the victim, which can read or send mail as that user. BleepingComputer credits Gregory Lesnewich of Proofpoint.

Microsoft published the CVE and a mitigation on Sunday 6 December. Rapid7 and ZDI say there was still no Exchange security update on Patch Tuesday, and Microsoft has promised a fix for Exchange Server Subscription Edition without a date. Exchange 2016 and 2019 are vulnerable but out of support, so Rapid7 says to treat them as permanently vulnerable. We covered the bug in detail in [Exchange Zero-Day CVE-2026-145693](/experimental/exchange-zero-day-cve-2026-145693-owa/).

### CVE-2026-139934: Azure API Management Classic

Microsoft says an unauthenticated network attacker could perform administrative operations on Azure API Management (APIM) Classic instances, including secrets management. It was exploited to steal customers' API credentials. Norway's National Security Authority linked it to attacks on energy companies, including Equinor and Skagerak Energi, according to BleepingComputer.

Microsoft fixed the service around 19 November, so there is nothing to install. The catch is that the fix does not invalidate secrets already taken. Our earlier piece on the [Azure API Management vulnerability](/experimental/azure-api-management-vulnerability-apim-classic/) explains which secrets to rotate.

<figure>
  <img src="/assets/images/experimental/december-2026-patch-tuesday-zero-days-wormable-timeline.svg" alt="Timeline from the Azure APIM fix on 19 November to the Exchange KEV deadline on 10 December 2026." width="1200" height="675" loading="lazy">
  <figcaption>Both exploited bugs were public before Patch Tuesday, which is why Rapid7 calls them out-of-band. Data: Microsoft, CISA, BleepingComputer, Rapid7.</figcaption>
</figure>

### CVE-2026-135312: Windows Narrator lock screen bypass

An attacker with physical access can bypass sign-in from the lock screen and run code in the sign-in context, if the device offers a Microsoft account sign-in option. BleepingComputer links it to the FastUnlock bypass that a researcher using the name Nightmare Eclipse published on GitHub, which we explained in [FastUnlock Zero-Day: Narrator Unlocks Windows 11](/experimental/fastunlock-windows-11-lock-screen-bypass-narrator/). Rapid7 says only Windows 11 24H2 or newer and Windows Server 2025 receive the fix, and older versions are likely not vulnerable.

### CVE-2026-20961: Entra Connect Sync "Syncjacking"

Microsoft Entra Connect Sync copies on-premises Active Directory accounts to the cloud. Syncjacking, credited to Tomer Nahum of Semperis, lets an attacker with write rights on a synced on-premises account re-link a cloud administrator account to an account they control, then take over the tenant. Microsoft's fix blocks hard matching (linking by a fixed identifier) when the target cloud account holds an Entra role or is already linked.

## What are the 17 wormable bugs?

A wormable bug is one that can spread from machine to machine with no human help: network attack, low complexity, no login and no user interaction. ZDI counts 17 such bugs this month, four of them rated Exploitation More Likely by Microsoft.

### The four most likely to be exploited

| CVE | Component | CVSS | Why it matters |
|---|---|---|---|
| CVE-2026-135353 | Windows OLE | 9.8 | Unauthenticated out-of-bounds write |
| CVE-2026-130196 | SharePoint | 9.8 | Unauthenticated deserialization |
| CVE-2026-136562 | SharePoint | 9.8 | Unauthenticated heap overflow |
| CVE-2026-142748 | .NET Framework | 9.8 | NemesIIS, one request to RCE on IIS |

CVE-2026-142748 is the bug Searchlight Cyber named NemesIIS, found by Adam Kues with help from OpenAI's Daybreak models. Our [NemesIIS explainer](/experimental/nemesiis-cve-2026-142748-iis-asp-net-rce/) covers it in depth. ZDI points out that installing the .NET Framework update on the server also covers the Exchange and SharePoint exposure to it.

### Other wormable and high-risk bugs

ZDI also lists Windows Kerberos (CVE-2026-132566), Windows Imaging Component (CVE-2026-141666), MS QUIC (CVE-2026-135352) and OpenSSH for Windows (CVE-2026-125570), all at CVSS 9.8. It adds 32 more RCEs at CVSS 8.1 that need high attack complexity, including five Windows DNS bugs, three Exchange bugs, three IIS bugs and two DHCP Server bugs.

Two others stand out. CVE-2026-133300 in Azure Center for SAP Solutions is the only CVSS 10.0 in the release, though ZDI notes its scope is narrower than the Windows bugs. The Hacker News reports CVE-2026-145705, nicknamed IIS2Bleed, a CVSS 7.5 out-of-bounds read in HTTP.sys that its researchers say can leak web.config secrets on Windows Server 2022, 2025 and Windows 11.

## Who is affected and how do you check exposure?

Almost every Windows estate is affected by something in this release. The question is which of the high-risk items you actually run.

1. **On-premises Exchange.** Check that the Exchange Emergency Mitigation Service (EEMS) is enabled and has applied the CVE-2026-145693 mitigation. List any Exchange 2016 or 2019 servers, which will not get a fix.
2. **Azure API Management.** List APIM instances on the Developer, Basic, Standard or Premium Classic tiers. Check whether you received Azure Service Health notice MZK9-GH0.
3. **IIS with classic ASP.NET.** Any server with the ASP.NET 4.x IIS feature is in scope for NemesIIS, including Exchange, SharePoint and WSUS hosts.
4. **Internet-facing SharePoint.** ZDI recommends auditing where SharePoint is reachable from outside.
5. **Entra Connect.** Find every server running Entra Connect Sync and its version.

## How do you detect exploitation?

None of the sources publish full indicator lists or MITRE ATT&CK mappings for these bugs. The checks below follow the vendors' own guidance, plus the standard ATT&CK techniques they map to.

### Exchange OWA (T1190, Exploit Public-Facing Application)

- Confirm the EEMS mitigation status on each server. BleepingComputer notes known side effects, such as OWA calendar printing and inline images failing, which can confirm the mitigation is active.
- The mitigation relies on a Content Security Policy, which Internet Explorer and Edge in IE mode ignore. Find users who still open OWA in those modes.
- Review mailbox audit logs for unexpected send-as activity from OWA sessions.

### Azure API Management (T1552, Unsecured Credentials)

- Review Azure Activity Logs and APIM management operations for unexpected administrative calls before about 19 November.
- Review Key Vault access logs for reads of secrets that APIM references.
- Treat any API backend that trusted APIM keys as possibly accessed with stolen credentials.

### Entra Connect Syncjacking (T1098, Account Manipulation)

- Microsoft advises watching for InvalidHardMatch sync errors after the update. Each one may be a blocked takeover attempt.
- Review Entra audit logs for privileged cloud accounts whose on-premises link changed.

### IIS, SharePoint and OLE

- Alert on IIS worker processes (w3wp.exe) spawning command shells or script hosts. This catches most web RCE follow-on activity, whichever bug was used.

## What should defenders patch first?

This order follows ZDI's ranking, Microsoft's exploitation ratings and CISA's deadlines. Adjust it to what you run.

1. **Exchange Server:** make sure the CVE-2026-145693 mitigation is applied. The Hacker News gives CISA's KEV deadline for federal agencies as 10 December.
2. **Azure APIM:** rotate APIM secrets and the Key Vault secrets it references if you have not already done so after the November notices.
3. **.NET Framework:** install the December update on every IIS server with classic ASP.NET, then restart.
4. **SharePoint:** patch internet-reachable SharePoint for CVE-2026-130196 and CVE-2026-136562.
5. **Windows OLE and the other wormable Windows bugs:** roll out the cumulative updates (KB5135566 and KB5131087 for Windows 11, KB5134642 for Windows 10 ESU).
6. **Entra Connect:** update Entra Connect Sync and start watching for InvalidHardMatch errors.
7. **Everything else:** Tenable lists ten more Important bugs at CVSS 7.8 rated Exploitation More Likely.

<figure>
  <img src="/assets/images/experimental/december-2026-patch-tuesday-zero-days-wormable-patch-order.svg" alt="Six-step patch order for December 2026 Patch Tuesday, from Exchange mitigation to Entra Connect." width="1200" height="675" loading="lazy">
  <figcaption>Exploited and pre-auth bugs first, then the wormable Windows fixes. Order based on ZDI and Microsoft ratings.</figcaption>
</figure>

### Other vendors that patched this week

Microsoft was not alone. ZDI reports 10 Adobe bulletins covering 116 CVEs, led by ColdFusion APSB26-192 at CVSS 10.0. BleepingComputer lists December fixes from SAP (eight critical), Cisco, HPE, JetBrains, Acronis, TeamViewer and vBulletin. Several of these we have already covered: the [TeamViewer CVE-2026-125690 RCE](/experimental/teamviewer-vulnerability-cve-2026-125690-rce/), the [TeamCity CVE-2026-136858 agent hijack](/experimental/teamcity-cve-2026-136858-build-agent-hijack/) and [vBulletin2Shell](/experimental/vbulletin2shell-cve-2026-137330-unauthenticated-rce/).

## How does December 2026 compare with earlier years?

It is not just a big month. It caps a year unlike any before it.

| Period | Microsoft CVEs | Source |
|---|---|---|
| Full year 2020 (previous record) | about 1,250 | ZDI |
| Full year 2025 | 1,130 | Tenable, via The Hacker News |
| December 2026 alone | 1,323 to 1,329 | Tenable, ZDI |
| Full year 2026 | about 6,500 to 6,600 | Tenable, ZDI |

Tenable's Satnam Narang told The Hacker News the 2026 total is a 474% increase over 2025. Childs writes that bug discovery "has skyrocketed", yet the number of in-the-wild zero-days in closed-source software has stayed roughly flat year over year. In other words, defenders are getting far more patches without a matching rise in attacks against unpatched Microsoft bugs.

AI is part of the story. NemesIIS was found with OpenAI's Daybreak models, and ZDI says it is moving from counting bugs to measuring "speed to protection" from January.

## What is still unknown?

- **The Exchange fix date.** Microsoft has not said when the CVE-2026-145693 security update will ship.
- **Who exploited the two bugs.** Neither Microsoft nor CISA has named an actor for the Exchange exploitation. For APIM, only the Norwegian victims are public.
- **The true total.** The counts may keep shifting as Microsoft revises CVE entries in the Security Update Guide.
- **NemesIIS exploitation.** None of the reviews report attacks yet, but Microsoft rates it Exploitation More Likely, so expect that to change.

## Lifecycle deadlines to plan for

Rapid7 notes that January 2027 is the last Patch Tuesday for Windows 10 Enterprise LTSC 2021 and Windows Server 2016 without Extended Security Updates, and the final update for .NET Framework 4.6.2. If you run either, the next release is your last free one.

## The bottom line

December 2026 Patch Tuesday is the biggest Microsoft has shipped, but the size is not the risk. The risk sits in a handful of items: an unpatched Exchange OWA bug, stolen APIM secrets that a cloud fix did not revoke, and four pre-auth 9.8 RCEs in OLE, SharePoint and .NET Framework. Handle those this week and roll out the rest on your normal cycle.

## Sources

- [BleepingComputer: Microsoft December 2026 Patch Tuesday fixes 1,541 flaws, four zero days](https://www.bleepingcomputer.com/news/microsoft/microsoft-december-2026-patch-tuesday-fixes-1-541-flaws-four-zero-days/)
- [Zero Day Initiative: The December 2026 Security Update Review](https://www.zerodayinitiative.com/blog/2026/12/8/the-december-2026-security-update-review)
- [Tenable: Microsoft's December 2026 Patch Tuesday addresses 1323 CVEs](https://www.tenable.com/blog/microsofts-december-2026-patch-tuesday-addresses-1323-cves-cve-2026-145693)
- [Rapid7: Patch Tuesday - December 2026](https://www.rapid7.com/blog/post/em-patch-tuesday-december-2026/)
- [The Hacker News: Microsoft Patches Record 1,329 Security Flaws](https://thehackernews.com/2026/12/microsoft-patches-record-1329-security.html)
- [BleepingComputer: Microsoft warns of Exchange Server zero-day exploited in attacks](https://www.bleepingcomputer.com/news/security/microsoft-warns-of-exchange-server-zero-day-exploited-in-attacks/)
- [BleepingComputer: CISA warns of Microsoft Azure vulnerability exploited in attacks](https://www.bleepingcomputer.com/news/security/cisa-warns-of-microsoft-azure-vulnerability-exploited-in-attacks/)
- [Microsoft Security Update Guide: December 2026 release notes](https://msrc.microsoft.com/update-guide/releaseNote/2026-Dec)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
