---
title: "Nvidia Breach Claim: 1 in 12 Gentlemen Listings Verified"
short_title: "Nvidia Breach Claim"
description: "The Nvidia breach claim by The Gentlemen ransomware came with no samples and a 10-day countdown. Nvidia blames a partner. What is known, and how to check."
date: 2026-11-30
order: 126
image: /assets/images/experimental/nvidia-breach-claim-gentlemen-ransomware.png
image_alt: "Nvidia breach claim by The Gentlemen ransomware, with the leak-site countdown and no proof"
tags: [Nvidia breach claim, The Gentlemen ransomware, third-party risk, ransomware leak sites, supply chain security, incident response]
tldr:
  - "The Gentlemen ransomware group listed Nvidia on its leak site on 18 November 2026, less than 12 hours after Nvidia's Q3 results, with a countdown to 28 November and no samples, file list or data volume."
  - "Nvidia told BleepingComputer and SecurityWeek it is investigating an incident that may have affected a third-party partner and has found no sign its own systems or networks were affected."
  - "The group had already listed two Nvidia-linked suppliers in October: Jentech Precision Industrial, with a claim of more than 9 TB, and FPT Software."
  - "Ransomnews counts 1,107 Gentlemen listings in 2026 but only 91 verified attacks, roughly one in twelve, so a listing alone is a claim, not proof of a breach."
faq:
  - q: "Was Nvidia hacked by The Gentlemen ransomware?"
    a: "It is not confirmed. The Gentlemen listed Nvidia on its leak site on 18 November 2026 without publishing any samples, and Nvidia says it has found no indication that its own systems or networks were affected. It is investigating an incident that may have affected a third-party partner."
  - q: "What did Nvidia say about the ransomware claim?"
    a: "A spokesperson told BleepingComputer and SecurityWeek that Nvidia is investigating an incident that may have affected a third-party partner, and that it has found no indication that Nvidia systems or networks were affected. Nvidia has not named the partner."
  - q: "What is The Gentlemen ransomware group?"
    a: "The Gentlemen is a ransomware-as-a-service operation that appeared in mid-2025 and opened an affiliate programme around September 2025. Microsoft tracks the operators as Storm-2697 and Sophos as GOLD SHERWOOD. It steals data before encrypting it and has named more than 1,100 victims."
  - q: "When was the deadline for the Nvidia data leak?"
    a: "The leak-site countdown ended on 28 November 2026. Ransomnews measured just under 232 hours remaining when it captured the listing on 18 November. The sources reviewed for this article show no verified data release as of 30 November."
  - q: "Which Nvidia suppliers did The Gentlemen list?"
    a: "Ransomnews reports that the group listed Jentech Precision Industrial, which makes cooling parts for Nvidia AI chips, on 6 October 2026 with a claim of more than 9 TB, and FPT Software on 27 October 2026. Nvidia has not linked either company to its statement."
  - q: "How reliable are ransomware leak-site claims?"
    a: "Often not very. Ransomnews says The Gentlemen posted 1,107 listings in 2026 and it could verify 91 attacks, about one in twelve. Listings can be exaggerated, recycled from a supplier or simply false, so treat them as leads until data or the victim confirms them."
  - q: "How do Gentlemen affiliates usually break in?"
    a: "Sophos, Trend Micro and Check Point describe access through internet-facing FortiGate and VPN appliances, including CVE-2024-55591 and VPN accounts without multi-factor authentication. Affiliates then disable security tools with vulnerable drivers, steal data with tools such as Rclone, and push the encryptor through Group Policy."
  - q: "What should Nvidia customers and partners do?"
    a: "Nothing in the public record shows customer data was taken. Partners should check their own exposure to The Gentlemen's known techniques, review what Nvidia data they hold, and watch for phishing or extortion messages that use the Nvidia name. Organisations should also map which suppliers hold their data."
---

A ransomware gang put Nvidia, one of the most valuable companies in the world, on its leak site less than 12 hours after Nvidia reported quarterly results. It attached a ten-day countdown and not a single stolen file.

So was Nvidia breached? The short answer: not that anyone has shown. The Gentlemen ransomware group has published no samples, and Nvidia says it found no sign its own systems were affected, while it investigates an incident that may have hit a third-party partner. The Nvidia breach claim is better read as a supplier story and a lesson in how much a leak-site listing is worth.

This article sets out what is verified, what the group has done to Nvidia's suppliers, how its affiliates usually operate, and what defenders at Nvidia partners and elsewhere should check.

* TOC
{:toc}

## What happened with the Nvidia breach claim?

On 18 November 2026 The Gentlemen added Nvidia to its dark web leak site. A leak site is a website an extortion group runs to name victims and publish stolen data from those who do not pay. Ransomnews says its tracker recorded the listing at 08:48 UTC that day.

According to Ransomnews, the post held Nvidia's logo, its stock ticker, a revenue figure, a business-directory link and a short company description. It promised data "soon" and gave a Tox ID for negotiation. Tox is an encrypted messaging protocol that ransomware groups use to talk to victims.

What the post did not hold matters more. There were no sample files, no file tree and no stated data volume. SecurityWeek noted that the section for stolen information said details would come later.

### What did Nvidia say?

On 19 November a spokesperson gave BleepingComputer and SecurityWeek the same statement. Nvidia said it is investigating an incident that "may have affected a third-party partner" and has found no indication that Nvidia systems or networks were affected.

SecurityWeek pointed out what the statement leaves open. It does not name the partner, describe the incident, or say whether any Nvidia data held by that partner was exposed. Those are the questions that decide whether this is a non-event or a real supply chain loss.

## Timeline of the claim and the supplier listings

The Nvidia listing did not appear out of nowhere. The Gentlemen had already named two companies in Nvidia's orbit in October.

| Date (2026) | Event | Source |
|---|---|---|
| 6 Oct | Jentech Precision Industrial listed, more than 9 TB claimed | Ransomnews |
| 27 Oct | FPT Software listed, no volume stated | Ransomnews |
| 17 Nov | Nvidia Q3 results call, around 21:20 UTC | Ransomnews |
| 18 Nov | Nvidia listed at 08:48 UTC, no samples | Ransomnews |
| 19 Nov | Nvidia points to a possible third-party partner incident | BleepingComputer, SecurityWeek |
| 28 Nov | Leak-site countdown expires | BleepingComputer, Ransomnews |

<figure>
  <img src="/assets/images/experimental/nvidia-breach-claim-gentlemen-ransomware-timeline.svg" alt="Timeline from the Jentech and FPT Software listings in October to the Nvidia countdown expiring on 28 November." width="1200" height="675" loading="lazy">
  <figcaption>The Nvidia listing followed two supplier listings and landed hours after Nvidia's results. Data: Ransomnews, BleepingComputer.</figcaption>
</figure>

### Who are Jentech and FPT Software?

Ransomnews describes Jentech Precision Industrial as a maker of heat spreaders and liquid-cooling parts for Nvidia AI chips. FPT Software is the IT services arm of Vietnam's FPT group. Both listings showed a data button on the leak site, which usually means files were posted or offered.

Nvidia has not tied either company to its statement. It is possible the partner in Nvidia's statement is one of them, a different supplier, or none at all. No source reviewed for this article settles it.

### What happened when the countdown ran out?

BleepingComputer reported that the countdown would end on 28 November, and Ransomnews measured just under 232 hours left when it captured the post. None of the sources opened for this article report a verified release of Nvidia data as of 30 November. Treat any later "dump" with care until researchers have examined the files.

## Is Nvidia's supplier explanation credible?

The timing and the earlier listings make a supplier route plausible. It is also the pattern Check Point documented inside the group itself.

In its May 2026 analysis of leaked Gentlemen chats, Check Point described a case where data stolen from a UK software consultancy was reused against a Turkish company, with the UK firm presented as the "access broker". In other words, the group has already used one company's stolen files to pressure another. Listing a large customer on the strength of a supplier's data fits that habit.

There is also a simpler reading. Ransomnews says the Nvidia post appeared less than 12 hours after Nvidia's earnings, when attention on the company was at a peak. A listing costs the group nothing and buys headlines whether or not it holds Nvidia data.

### How often are Gentlemen listings real?

Ransomnews has tried to verify the group's claims. It counts 1,107 Gentlemen listings in 2026 and 91 attacks it could verify in the same period, about one in twelve.

<figure>
  <img src="/assets/images/experimental/nvidia-breach-claim-gentlemen-ransomware-claims-vs-verified.svg" alt="Bar chart comparing 1,107 Gentlemen leak-site listings in 2026 with 91 verified attacks." width="1200" height="675" loading="lazy">
  <figcaption>Only about one Gentlemen listing in twelve has been independently verified this year. Data: Ransomnews.</figcaption>
</figure>

Ransomnews adds that seven large companies the group listed between 9 and 11 October, including Deloitte, KFC, MoneyGram and Confluent, were not in its confirmed set as of 18 November. Unverified does not mean false: many victims never disclose. But it does mean a name on this site is a lead, not a fact.

## What is The Gentlemen ransomware group?

The Gentlemen is a ransomware-as-a-service (RaaS) operation. RaaS means a core team builds the encryptor and leak site, and affiliates carry out intrusions in return for a share of the ransom.

### Origins and size

- **First seen:** mid-2025, first as a closed group (SecurityWeek, Microsoft).
- **Affiliate programme:** from around September 2025, according to Microsoft. BleepingComputer and Sophos say affiliates keep up to 90% of each ransom, more than the usual 70% to 80%.
- **Names used by vendors:** Microsoft tracks the operators as Storm-2697. Sophos tracks them as GOLD SHERWOOD.
- **Scale:** more than 1,100 claimed victims across manufacturing, healthcare, transportation, energy, education and finance (BleepingComputer, SecurityWeek). Sophos counted 683 by the end of July 2026.
- **Model:** double extortion, meaning data is stolen before files are encrypted so the victim faces both an outage and a leak.

The group shared the top of the Q3 2026 rankings with Qilin, as covered in [our comparison of five Q3 2026 ransomware reports](/experimental/q3-2026-ransomware-reports-qilin-gentlemen/).

<figure>
  <img src="/assets/images/experimental/nvidia-breach-claim-gentlemen-ransomware-key-numbers.svg" alt="Four figures: no samples published, a 10-day countdown, 91 verified attacks and 1,107 listings in 2026." width="1200" height="675" loading="lazy">
  <figcaption>The Nvidia listing came with a countdown but no evidence. Data: Ransomnews, BleepingComputer, SecurityWeek.</figcaption>
</figure>

### What the May 2026 leak revealed

Check Point reports that on 4 May 2026 the group's admin acknowledged a leak of an internal backend database called "Rocket", and internal chats were posted. From that material Check Point identified eight distinct affiliate Tox IDs across 29 campaigns, with the admin, known as zeta88 or hastalamuerte, personally deploying the locker in at least one case. Ransomnews says the Tox ID on the Nvidia listing matches the one Check Point attributed to that admin.

## How do Gentlemen affiliates attack a network?

Nothing public describes how any Nvidia partner was entered. What vendors have published is how Gentlemen affiliates usually work, which is what a supplier should check for.

<figure>
  <img src="/assets/images/experimental/nvidia-breach-claim-gentlemen-ransomware-attack-chain.svg" alt="Six-stage Gentlemen ransomware attack chain from edge access through EDR killing and data theft to encryption." width="1200" height="675" loading="lazy">
  <figcaption>Affiliates follow a repeatable path from an edge device to encryption. Data: Sophos, Microsoft, Trend Micro, Check Point.</figcaption>
</figure>

### Initial access through the edge

Sophos analysed 15 intrusions by GOLD SHERWOOD affiliates. It says third-party reports point to exploitation of the FortiGate management interface flaw CVE-2024-55591 and abuse of VPN credentials, and it saw one February intrusion through a Fortinet SSL VPN login with stolen credentials and no multi-factor authentication (MFA). Check Point found CVE-2024-55591 discussed in the leaked chats. Trend Micro's first report, from September 2025, called the initial foothold unconfirmed but found an internet-exposed FortiGate with a compromised admin account.

### Disabling security tools

Affiliates use BYOVD, short for "bring your own vulnerable driver": they load a legitimate but flawed signed driver and use it to kill security processes from the kernel. Trend Micro saw ThrottleBlood.sys used this way. Sophos lists ESET's GentleKiller family among the tools. Microsoft adds that the encryptor disables Defender real-time monitoring, excludes the C: drive and clears event logs. Our article on the [GodDamn EDR killer and its 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/) explains why this technique keeps working.

### Data theft and encryption

Sophos says Rclone was the preferred exfiltration tool, used in five of its cases, followed by Restic, the MinIO client, MEGAsync and FileZilla. Microsoft describes a Go encryptor, obfuscated with the Garble tool, that uses Curve25519 and XChaCha20 and has a spread option that tries several remote execution methods, including PsExec, WMI, scheduled tasks and services. Trend Micro saw the payload launched from the NETLOGON share and pushed through Group Policy.

Speed is the point. CybelAngel, citing Sophos, gives a median of about two days from first activity to deployment, with the fastest under 24 hours.

## Who is affected and how do you check exposure?

There is no public evidence that Nvidia customers or end users are affected. The people who should act now are Nvidia's suppliers and service providers, and any organisation whose own vendors run the edge devices these affiliates target.

Ask three questions:

1. **Do we run internet-facing FortiGate or other VPN appliances?** Confirm CVE-2024-55591 is patched and management interfaces are not exposed.
2. **Can any remote access account log in without MFA?** That was the entry point in the one case Sophos could pin down.
3. **Which suppliers hold our data, and how much?** A supplier breach can put your name on a leak site even when your network was never touched.

## How do you detect The Gentlemen ransomware?

Detection works best on behaviour, because affiliates swap tools between intrusions.

| What to watch | Log source | Published by | ATT&CK |
|---|---|---|---|
| VPN logins from new locations or without MFA | VPN and firewall logs | Sophos | T1078, T1133 |
| Exploitation of FortiGate management interface | Firewall admin and system logs | Sophos, Check Point | T1190 |
| New kernel driver loads such as ThrottleBlood.sys | Sysmon event 6, EDR telemetry | Trend Micro, Sophos | T1562.001 |
| Defender exclusions or real-time monitoring turned off | Defender operational log, registry | Microsoft, Sophos | T1562.001 |
| Files staged in C:\PerfLogs, new Group Policy objects | File and AD change auditing | Sophos, Trend Micro | T1484.001 |
| Rclone, Restic or MEGAsync on servers | Process creation, proxy logs | Sophos | T1567.002 |
| Scheduled tasks UpdateSystem or UpdateUser, Run keys GupdateS or GupdateU | Task Scheduler, registry | Microsoft | T1053.005, T1547.001 |
| Shadow copies deleted, README-GENTLEMEN.txt notes | Process creation, file creation | Trend Micro, Microsoft | T1490, T1486 |

Microsoft publishes the Defender detection name Ransom:Win64/Gentlemen and file hashes. Trend Micro and Microsoft list further indicators; use their reports for the full set rather than a copied list.

## What should defenders do now?

In priority order:

1. **Patch and lock down edge devices.** Fix CVE-2024-55591 and similar appliance flaws, and remove management interfaces from the internet.
2. **Enforce MFA on every VPN and remote access account.** Remove or disable accounts that cannot use it.
3. **Block vulnerable drivers.** Turn on Microsoft's vulnerable driver blocklist and alert on unexpected driver loads.
4. **Alert on security tool tampering.** Treat a new Defender exclusion or disabled real-time monitoring on a server as an incident.
5. **Watch Group Policy and admin groups.** New GPOs that create scheduled tasks are a common deployment route.
6. **Detect bulk exfiltration.** Flag Rclone-style tools and large uploads to cloud storage.
7. **Map supplier data.** Know which vendors hold what, and require them to tell you fast when they are hit.
8. **Prepare for leak-site listings.** Decide in advance who verifies a claim, who talks to the press and what proof you need before you comment.

## How does this compare with earlier Nvidia incidents?

This is not the first time Nvidia's name has appeared in a breach story, and the earlier cases show the range of outcomes.

| Incident | Date | What happened | Nvidia systems affected? |
|---|---|---|---|
| Lapsus$ breach | March 2022 | Credentials of more than 71,000 employees exposed after network access | Yes |
| GeForce NOW Alliance partner | May 2026 | Armenian users' names, emails, phone numbers, birth dates and usernames exposed via a hacked regional partner | No, according to Nvidia |
| The Gentlemen listing | November 2026 | Leak-site claim with no samples; Nvidia points to a possible partner incident | No indication, according to Nvidia |

All three details come from BleepingComputer. The May 2026 case is the closest match: a partner was breached, users were exposed, and Nvidia's own network was not. For the same vendor-blame pattern at other large firms, see our article on [why Visa and Chase blamed vendors in the n0n extortion claims](/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach/).

## Open questions

- **Which partner?** Nvidia has not named it, and no source confirms whether it is Jentech, FPT Software or someone else.
- **Was Nvidia data taken?** The statement says Nvidia systems were not affected. It does not say Nvidia data held by the partner was safe.
- **What happened after 28 November?** The sources reviewed do not show a verified data release. If files appear, their contents will decide how serious this is.
- **How many Gentlemen claims are real?** Ransomnews verified about one in twelve. Other trackers count differently, and many real victims never disclose.

## The bottom line

The Nvidia breach claim is, so far, a leak-site post with a countdown and no proof, timed for maximum attention. Nvidia's own account points to a third-party partner, which matches both the group's earlier supplier listings and its known habit of reusing one company's data against another. For defenders, the useful lesson is not about Nvidia at all: patch the edge, enforce MFA, watch for driver-based EDR kills, and know which suppliers hold your data before a gang tells you.

## Sources

- BleepingComputer (Sergiu Gatlan), [NVIDIA investigating Gentlemen ransomware breach claims](https://www.bleepingcomputer.com/news/security/nvidia-investigating-gentlemen-ransomware-breach-claims/), 19 November 2026
- SecurityWeek (Eduard Kovacs), [Nvidia Responds to Gentlemen Ransomware Claim](https://www.securityweek.com/nvidia-responds-to-gentlemen-ransomware-claim/), 19 November 2026
- Ransomnews, [The Gentlemen list NVIDIA weeks after supplier Jentech](https://ransomnews.com/nvidia-the-gentlemen-ransomware-claim-2026/), 18 November 2026
- CybelAngel (Orlaith Traynor), [The Gentlemen Ransomware: TTPs, IOCs and NVIDIA Claim](https://cybelangel.com/blog/the-gentlemen-ransomware-attack-methods-and-2026-status/), 25 November 2026
- Check Point Research, [Thus Spoke the Gentlemen](https://research.checkpoint.com/2026/thus-spoke-the-gentlemen/), 13 May 2026
- Sophos, [Ungentlemanly behavior: insights into a ransomware operation](https://www.sophos.com/en-us/blog/ungentlemanly-behavior-insights-into-a-ransomware-operation)
- Microsoft Threat Intelligence, [The Gentlemen ransomware: Dissecting a self-propagating Go encryptor](https://www.microsoft.com/en-us/security/blog/2026/05/28/the-gentlemen-ransomware-dissecting-a-self-propagating-go-encryptor), 28 May 2026
- Trend Micro, [Unmasking The Gentlemen Ransomware](https://www.trendmicro.com/en_us/research/25/i/unmasking-the-gentlemen-ransomware.html), 9 September 2025

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
