---
title: "Trend Micro Data Breach: 50,000 Assets, One Leak"
short_title: "Trend Micro Breach"
description: "Trend Micro data breach: NemesIIS hit one IIS server and leaked partner portal names, emails and passwords, after 50,000+ assets were defended. What to do."
date: 2026-12-16
order: 433
image: /assets/images/experimental/trend-micro-data-breach-nemesiis-partner-portal.png
image_alt: "Summary card on the Trend Micro data breach caused by the NemesIIS flaw on one IIS server"
tags: [Trend Micro data breach, NemesIIS, CVE-2026-142748, Microsoft IIS, partner portal, credential exposure, incident response]
tldr:
  - "Trend Micro disclosed on 15 December 2026 that attackers exploiting NemesIIS (CVE-2026-142748), the critical Microsoft IIS and ASP.NET flaw patched on 8 December, made one of its IIS servers leak partner portal data."
  - "The leaked fields were first and last name, company name, email address, username and the partner portal password. Trend Micro reset every affected password and says no unauthorised logins with the data have been confirmed."
  - "Trend Micro says it found more than 50,000 assets across the group that could be affected and put defences in place, yet one server still leaked. It says its products, services and contracts are not affected."
  - "Partners should change any reused password, expect phishing that impersonates Trend Micro, and anyone running classic ASP.NET on IIS should patch, reboot and hunt for compromise."
faq:
  - q: "Was Trend Micro hacked?"
    a: "Yes, in a limited way. Trend Micro said on 15 December 2026 that one of its Microsoft IIS servers affected by the NemesIIS vulnerability leaked information related to its partner portal. It says its products, services and contracts were not affected."
  - q: "What data was exposed in the Trend Micro data breach?"
    a: "According to Trend Micro's Japanese notice, the leaked partner portal data was last and first name, company name, email address, username and the password used to log in to the partner portal."
  - q: "How did attackers get into Trend Micro?"
    a: "Trend Micro says the leak came from one of its IIS servers affected by NemesIIS (CVE-2026-142748), a pre-authentication remote code execution flaw in classic ASP.NET on .NET Framework that Microsoft fixed on 8 December 2026."
  - q: "Are Trend Micro products safe after the breach?"
    a: "Trend Micro says there is no impact on its products, services or contracts, and its support article says none of its SaaS customer protection infrastructure has been impacted as of 15 December 2026. Its check of products that use classic ASP.NET was still in progress."
  - q: "How many people were affected by the Trend Micro breach?"
    a: "Trend Micro has not published a number. Its notice says only that some customers were affected and that it contacted them individually."
  - q: "Were the stolen Trend Micro partner passwords hashed?"
    a: "Trend Micro has not said. Cyberpress noted that the company did not specify whether the passwords were stored in plain text, encrypted or hashed, so assume the password is known to the attacker."
  - q: "What should Trend Micro partners do now?"
    a: "Change the password anywhere you reused your Trend Micro partner portal password, treat emails claiming to come from Trend Micro with care, and contact the partner programme office through the partner portal if you were notified."
  - q: "Who is behind the Trend Micro breach?"
    a: "No one has been named. Trend Micro has not attributed the attack, and Cyberpress says no public evidence links any known NemesIIS operator to it."
---

A security company that found more than 50,000 of its own assets exposed to a fresh Microsoft bug, and moved to defend them, still lost data from one server. That is the short version of the Trend Micro data breach disclosed on 15 December 2026.

In short: Trend Micro says attackers exploiting NemesIIS, the critical Microsoft IIS and ASP.NET flaw tracked as CVE-2026-142748, caused one of its IIS servers to leak partner portal data: names, company names, email addresses, usernames and portal passwords. The incident was first reported on 15 December 2026 in a Japanese-language notice on Trend Micro's own website, updated at 16:50 that day, and covered by Security Affairs the same day and by The Register, ITdaily and Cyberpress on 16 December. Trend Micro reset every affected password and says its products, services and contracts were not affected.

* TOC
{:toc}

## What happened in the Trend Micro data breach?

One Trend Micro server running Microsoft Internet Information Services (IIS), Microsoft's web server, was hit through NemesIIS and leaked information related to the company's partner portal. A partner portal is the website resellers and service providers use to log in, order, register deals and open support cases with a vendor.

Trend Micro's notice, titled in Japanese as an important notice about the leakage of customer information, gives a short sequence of events:

- The vulnerability was published on 8 December and attacks began worldwide right after.
- Trend Micro identified more than 50,000 assets across the group that could be affected by the published attack methods and immediately applied defences.
- It says it detected attack attempts at an early stage and contained them.
- One of the affected IIS servers nonetheless leaked information.

The notice does not say when the server was compromised, when Trend Micro found out, or what the server's role was beyond its link to the partner portal. The Register summed up the story in its subhead: Trend Micro fixed 50,000 vulnerable servers and attackers found one it missed. That is the newspaper's framing; Trend Micro itself says it implemented defensive measures, not that it patched every asset.

<figure>
  <img src="/assets/images/experimental/trend-micro-data-breach-nemesiis-partner-portal-how-it-happened.svg" alt="Six stage flow from the NemesIIS patch to the Trend Micro partner portal leak and password resets" width="1200" height="675" loading="lazy">
  <figcaption>Trend Micro defended a large estate quickly, but one IIS server was enough to lose partner data. Data: Trend Micro notice of 15 December 2026.</figcaption>
</figure>

### Is this the first update to the notice?

No. The notice already carries one revision, timed 15 December 2026 at 16:50. That update added three things: that the leak affected some customers, that there is no impact on Trend Micro products, services or contracts, and that affected customers had been contacted individually. Early reports written before the update may describe the scope differently.

## What data was exposed?

Trend Micro lists five fields from the partner portal:

| Field | Exposed | Why it matters |
|---|---|---|
| Last and first name | Yes | Makes phishing personal and believable |
| Company name | Yes | Tells an attacker which reseller or MSP to target |
| Email address | Yes | The delivery address for that phishing |
| Username | Yes | Half of a portal login |
| Partner portal password | Yes | The other half; dangerous wherever it was reused |
| Payment or card data | Not mentioned | No source lists it |
| Product or customer telemetry | No, per Trend Micro | The company says products and services are not affected |

Coverage differs slightly. CryptoBriefing lists only contact names, email addresses and passwords, while Security Affairs, ITdaily and Cyberpress match the full five-field list in Trend Micro's notice. The notice is the primary source, so the five-field list is the one to plan around.

### Were the passwords hashed?

Nobody knows. Cyberpress pointed out that Trend Micro has not said whether the passwords were stored in plain text, encrypted or hashed. Trend Micro's decision to reset every affected password, and its advice to change reused passwords elsewhere, only makes sense if it treats them as exposed. Partners should do the same.

## How many people are affected?

Trend Micro has not published a number. The notice says the leak affected some customers, and Cyberpress describes them as a subset of customers. ITdaily notes that the mention of customer data was added later on the day of disclosure.

Because the data came from a partner portal, the people most likely to be in it are staff at resellers, distributors and managed service providers (MSPs), the companies that sell and run Trend Micro products for others. Trend Micro says it has contacted affected customers individually, so a partner who has received no message is less likely to be in the leaked set, though not certain to be clear of it.

<figure>
  <img src="/assets/images/experimental/trend-micro-data-breach-nemesiis-partner-portal-key-numbers.svg" alt="Four figures from the Trend Micro breach: over 50,000 assets, one server, five fields, zero confirmed logins" width="1200" height="675" loading="lazy">
  <figcaption>The scale of the defence was large; the gap that mattered was a single server. Data: Trend Micro notice, The Register.</figcaption>
</figure>

## What is NemesIIS (CVE-2026-142748)?

NemesIIS is a pre-authentication remote code execution flaw in classic ASP.NET on .NET Framework running on IIS. Remote code execution means an attacker can run their own commands on the server; pre-authentication means they do not need to log in first.

Trend Micro's own security alert, knowledge base article KA-0025508, gives the key details:

- Microsoft fixed it on 8 December 2026, December Patch Tuesday.
- Microsoft rates it CVSS 9.8, critical.
- It sits in ASP.NET runtime compilation (System.Web) and gives code execution as the IIS application pool worker process.
- It was reported by Adam Kues of Searchlight Cyber together with OpenAI.
- .NET 5 and later, and ASP.NET Core, are not affected.

Cyberpress describes the chain as abusing cookieless session-token rewriting and path traversal to get the server to compile attacker code. We covered the flaw itself in our [NemesIIS CVE-2026-142748 explainer](/experimental/nemesiis-cve-2026-142748-iis-asp-net-rce/) and the first wave of attacks in [NemesIIS exploitation: 3,247 IIS servers hit in 2 days](/experimental/nemesiis-exploitation-cve-2026-142748-attacks/).

### A second IIS flaw in the same alert

Trend Micro's alert also covers CVE-2026-105519, a separate IIS flaw rated CVSS 8.1. The alert says Microsoft is aware of active exploitation, that CISA added it to its Known Exploited Vulnerabilities catalogue on 10 December 2026, and that the fix is the 10 December out-of-band Windows update, which needs a restart. Trend Micro has not said which of the two flaws, if either alone, was used against its server; its notice names only a vulnerability in Microsoft IIS published on 8 December.

## Timeline: from patch to disclosure

Seven days separate Microsoft's fix from Trend Micro's notice.

<figure>
  <img src="/assets/images/experimental/trend-micro-data-breach-nemesiis-partner-portal-timeline.svg" alt="Timeline of the Trend Micro data breach from the NemesIIS patch on 8 December to coverage on 16 December" width="1200" height="675" loading="lazy">
  <figcaption>Exploitation started within a day of the patch, and Trend Micro disclosed its leak a week later. Data: Trend Micro, CryptoBriefing, The Register.</figcaption>
</figure>

| Date (2026) | Event | Source |
|---|---|---|
| 8 December | Microsoft fixes NemesIIS on Patch Tuesday | Trend Micro KB KA-0025508 |
| 9 December | Exploitation begins, a day after the patch | ITdaily |
| 9 December, 21:30 US CST | Trend Micro protection filters listed as available | Trend Micro KB KA-0025508 |
| 10 December | Out-of-band Windows update for CVE-2026-105519 | Trend Micro KB KA-0025508 |
| 12 December | Huntress counts more than 3,395 attacked servers | CryptoBriefing |
| 15 December | Trend Micro publishes its notice; updated at 16:50 | Trend Micro notice |
| 15 December, 13:15 US CST | KB updated with a statement on product impact | Trend Micro KB KA-0025508 |
| 16 December | The Register, ITdaily and Cyberpress cover the breach | Press |

## Are Trend Micro products and customers safe?

Trend Micro's answer has two parts. The Japanese notice says there is no impact on its products, services or contracts. Its English security alert, last updated on 15 December, says that to date none of its SaaS customer protection infrastructure has been impacted.

The alert is more careful about products. Its status line reads that affected products are under investigation, and it says product-level status will be added as the investigation completes. Its scope covers Trend Micro products and services that use IIS with classic ASP.NET on .NET Framework. ITdaily also reports that Trend Micro is still checking which of its own products use that stack.

So the honest summary is: no evidence of product impact has been published, and the product review is not finished. Watch KA-0025508 for the product table.

## Who is behind the attack?

Nobody has been named. Trend Micro does not attribute the attack, ITdaily calls the attacker unknown, and Cyberpress says no public evidence links any known NemesIIS operator to the Trend Micro breach. Cyberpress also notes that Trend Micro has not reported any of the artifacts seen in other NemesIIS campaigns, such as ASPX web shells, NukeRAT or GodPotato.

That matters because many different groups are using the flaw. Our reports on the [NemesIIS Autohunt worm](/experimental/nemesiis-worm-autohunt-eset/) and the [ARTEX-driven attacks on US government servers](/experimental/nemesiis-artex-us-government-servers-infrawatch/) show how varied the operators are. Do not assume the Trend Micro attacker is any of them.

## How does this compare with other NemesIIS victims?

Most public NemesIIS figures are counts from telemetry, not named victims. Trend Micro is a named company that has confirmed data loss, which makes its case unusually concrete.

| Victim or count | What happened | Reported by |
|---|---|---|
| Trend Micro | One IIS server leaked partner portal data | Trend Micro notice, 15 December |
| Huntress customer base | 2,945 organisations fell victim | Huntress via The Register |
| Huntress customer base | More than 3,395 servers attacked by 12 December | Huntress via CryptoBriefing |
| SOCRadar data | 96 organisations, including US government | Security Affairs |
| NASA and US Department of Energy | Targeted by exploitation attempts | The Register |

The counts measure different things and cannot be added together. What stands out about Trend Micro is not scale but candour: a security vendor publishing a notice a week after the patch, with a field-by-field data list, while the investigation is still running.

### The lesson for everyone else

The difficult part of NemesIIS response is not the patch but the inventory. Trend Micro had to find more than 50,000 potentially affected assets inside one group. If a company that sells vulnerability and exposure management missed one, most organisations should assume they have missed some too.

## Who should check their exposure?

Three groups:

1. **Trend Micro partners.** Anyone with a Trend Micro partner portal account, especially if they received an individual notice.
2. **Anyone who reused a partner portal password.** The username and password pair is the most dangerous field in the leak.
3. **Any organisation running classic ASP.NET on IIS.** If a server was internet-facing without the 8 December .NET Framework update and a reboot, treat it as possibly compromised, as Trend Micro's experience shows.

Trend Micro's KB lists example builds: .NET Framework 4.8 is affected before build 4.8.4813.0 and 4.8.1 before 4.8.9366.0. Use the vendor tables for the full list.

## How to detect related activity

### For partners: credential and phishing signals

- **Login alerts.** Watch for sign-ins to any service where the old portal password was reused, especially from new locations or devices.
- **Lookalike email.** Trend Micro warns about suspicious emails pretending to come from the company. Expect messages that use your real name, company name and portal username, because the attacker has all three.
- **Unexpected portal requests.** Requests to re-enter credentials or approve a deal registration you did not start deserve a call to your Trend Micro contact through a known number.

### For IIS owners: host and log signals

Trend Micro's alert advises monitoring for child processes of w3wp.exe, the IIS worker process. Cyberpress adds IIS log hunting for cookieless URLs and for web shells.

- **Process creation.** w3wp.exe spawning cmd.exe, powershell.exe, compilers or unknown binaries.
- **IIS logs.** Unusual cookieless session tokens and path traversal patterns in requested URLs.
- **New files.** New .aspx files in web roots and unexpected DLLs in ASP.NET temporary folders.
- **Network.** Outbound connections from web servers that normally only answer requests.

Trend Micro's own protection IDs, for its customers: TippingPoint filter 48462, network detection rule 6163 and endpoint IPS rule 1012861 for CVE-2026-142748; filter 48498, rule 6181 and IPS rule 1012872 for CVE-2026-105519. The relevant MITRE ATT&CK techniques are Exploit Public-Facing Application (T1190) for the entry, and for the partner side, Phishing (T1566) and Valid Accounts (T1078) if leaked credentials are reused.

## What should defenders do now?

In priority order:

1. **Partners: change reused passwords.** Do it first anywhere the Trend Micro portal password was used, and turn on multi-factor authentication where available.
2. **Partners: brief your staff.** Tell anyone whose details sit in the portal to expect targeted phishing that uses their real name and company.
3. **Patch and reboot classic ASP.NET servers.** Trend Micro's KB is blunt: a server is not protected until the restart completes. Apply the December .NET Framework update and the 10 December out-of-band Windows update.
4. **Inventory before you trust the patch report.** Search for every IIS host with classic ASP.NET, including ones outside central management. The Trend Micro case shows that one missed server is enough.
5. **Restrict and virtually patch what you cannot reboot yet.** Trend Micro recommends limiting access to unpatched servers and using virtual patching in the meantime.
6. **Hunt on anything that was exposed.** Patching does not remove an attacker who is already in. Look for the signals above and rotate credentials and keys if you suspect compromise, as Trend Micro advises.
7. **Retarget old applications.** Trend Micro suggests moving applications to .NET Framework 4.6.2 or later where compatible.

Our [IIS2Bleed article](/experimental/iis2bleed-cve-2026-145705-http-sys-machinekey-leak/) explains why ASP.NET machine keys deserve rotation after any suspected IIS compromise.

## Open questions

The sources leave several gaps:

- **When.** No source gives the date of the intrusion or the date Trend Micro detected it.
- **How many.** No count of affected partners or customers has been published.
- **Password storage.** Whether passwords were hashed is unknown.
- **Which server.** Only CryptoBriefing says the server was in Japan; Trend Micro's notice and the other reports do not give a location, so treat that detail as unconfirmed.
- **Which flaw.** Trend Micro refers to an IIS vulnerability published on 8 December, which points to NemesIIS, but it has not ruled CVE-2026-105519 in or out.
- **Products.** The product-by-product table in KA-0025508 was still empty on 15 December.
- **Who.** No attribution exists, and none should be assumed.

## The bottom line

The Trend Micro data breach is small in data terms, five partner portal fields with every password reset, but large as a warning. A security vendor that found and defended more than 50,000 exposed assets in a week still lost data through one IIS server. If you run classic ASP.NET, assume your inventory has gaps too: patch, reboot, and hunt.

## Sources

- [Trend Micro: notice regarding leakage of customer information (Japanese, 15 December 2026)](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html)
- [Trend Micro KB KA-0025508: security alert for NemesIIS (CVE-2026-142748) and CVE-2026-105519](https://success.trendmicro.com/en-US/solution/KA-0025508)
- [The Register: Security vendor Trend Micro's Japanese operation succumbs to NemesIIS attack](https://www.theregister.com/security/2026/12/16/security-vendor-trend-micros-japanese-operation-succumbs-to-nemesiis-attack/5316920)
- [Security Affairs: Trend Micro confirms partner portal leak after NemesIIS attack](https://securityaffairs.com/205642/cyber-crime/trend-micro-confirms-partner-portal-leak-after-nemesiis-attack.html)
- [ITdaily: Attacker steals partner data at Trend Micro via NemesIIS vulnerability](https://itdaily.com/news/security/trend-micro-nemesiis-partner-portal-data-breach/)
- [Cyberpress: Trend Micro data breach exposes partner portal passwords](https://cyberpress.org/trend-micro-data-breach/)
- [CryptoBriefing: Trend Micro says NemesIIS attack exposed partner data](https://cryptobriefing.com/trend-micro-nemesiis-attack-partner-data/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
