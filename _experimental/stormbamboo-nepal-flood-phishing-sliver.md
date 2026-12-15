---
title: "StormBamboo Flood Phishing: 200+ Targets, Sliver Implant"
short_title: "StormBamboo Phishing"
description: "StormBamboo used Nepal flood casualty emails to hit 200+ Tibetan and Nepalese targets with the Sliver implant. What Volexity found and how to detect it."
date: 2026-12-15
order: 413
image: /assets/images/experimental/stormbamboo-nepal-flood-phishing-sliver.png
image_alt: "StormBamboo flood phishing campaign delivering the Sliver implant to Tibetan and Nepalese targets"
tags: [StormBamboo, Evasive Panda, Sliver, HEADACHE loader, spear phishing, Volexity, cyber espionage]
tldr:
  - "On 10 December 2026 Volexity reported that StormBamboo, a Chinese espionage group, sent spear-phishing emails about the 26 August 2026 Nepal-Tibet floods to more than 200 targets in early September."
  - "The emails came from a compromised Bagmati Province government account in Nepal and linked to a tar.gz archive on a hijacked Indian hospital website, which ran the HEADACHE loader and then the open-source Sliver implant in memory."
  - "Volexity says 2026 is the first year it has seen StormBamboo use Sliver, and documents at least five other 2026 campaigns, a fake Lantern VPN site and a compromised Tibetan news website."
  - "Volexity published IOCs and YARA rules on GitHub. It recommends YARA scanning of email attachments; the strongest extra controls are blocking archive downloads from email links and hunting for Sliver beacons."
faq:
  - q: "What is StormBamboo?"
    a: "StormBamboo is the name Volexity uses for a Chinese espionage threat actor active for more than a decade. It targets groups the Chinese government calls the Five Poisons, including Tibetan organisations. Secondary reports say it was previously called StormCloud and overlaps with Evasive Panda, Daggerfly and Bronze Highland."
  - q: "Is StormBamboo the same as Evasive Panda?"
    a: "News coverage of the December 2026 report says StormBamboo overlaps with the groups other vendors call Evasive Panda, Daggerfly and Bronze Highland. Volexity's own December 2026 post uses only the StormBamboo name, so treat the overlap as a cross-vendor mapping, not an exact equivalence."
  - q: "What was the StormBamboo Nepal flood phishing campaign?"
    a: "In early September 2026, about a week after the 26 August Nepal-Tibet floods, StormBamboo emailed more than 200 targets asking for help verifying casualties and missing people. The link downloaded an archive that installed the HEADACHE loader and then the Sliver implant."
  - q: "What is the HEADACHE loader?"
    a: "HEADACHE is a Windows loader that downloads shellcode and runs the final payload in memory. Volexity says it was previously described as RoxWrapper by TrendAI in 2023 and assesses with medium confidence that it is shared by multiple Chinese operators."
  - q: "What is Sliver and why do attackers use it?"
    a: "Sliver is an open-source command-and-control framework built for red teams. Espionage groups use it because it is free, capable and shared with legitimate testers, which makes attribution and blanket blocking harder. Volexity says 2026 is the first year it has seen StormBamboo use it."
  - q: "Who was targeted by StormBamboo in 2026?"
    a: "Volexity says the flood campaign targeted primarily Tibetan and Nepalese organisations plus some international entities. Earlier 2026 waves focused on Tibetan political and advocacy groups, with one lure aimed at a Taipei City Hospital employee."
  - q: "Where are the StormBamboo IOCs and YARA rules?"
    a: "Volexity published indicators and YARA signatures in its threat-intel GitHub repository, in the folder 2026/2026-12-10 StormBamboo. The article links to it in the Sources section."
  - q: "How can I detect StormBamboo Sliver infections?"
    a: "Look for executables launched from freshly extracted archives in user download folders, large HTTPS downloads followed by in-memory execution, and regular HTTPS beacons to rare domains at about a 60-second interval. Load Volexity's YARA rules into email and endpoint scanning."
---

A week after floods killed more than 5,000 people in Nepal and Tibet, an email from a real Nepali provincial government account asked Tibetan organisations to help verify the dead and missing. The attached link did not lead to a casualty list. It installed Sliver, an open-source red team implant, on the reader's computer.

StormBamboo, a Chinese espionage group tracked by Volexity, ran this campaign in early September 2026 against more than 200 targets, mostly Tibetan and Nepalese organisations. Volexity first disclosed it on 10 December 2026 in a report by Charlie Gardner and Paul Rascagneres. The short answer to what happened: StormBamboo hijacked trusted government and hospital infrastructure in Nepal and India to deliver its HEADACHE loader, which then ran Sliver in memory.

This article walks through the flood lure, StormBamboo's other 2026 campaigns, what is new about its tooling, and what defenders should hunt for.

* TOC
{:toc}

## What is StormBamboo?

StormBamboo is the name Volexity gives to a Chinese espionage threat actor that it says has been active for more than a decade. Its focus is people and groups the Chinese government labels the Five Poisons, a term for movements Beijing treats as threats, including Tibetans. Volexity describes this as transnational repression.

News coverage of the report, by Crypto Briefing on 13 December and Tech Times on 14 December, adds that StormBamboo was previously called StormCloud and overlaps with the groups other vendors track as Evasive Panda, Daggerfly and Bronze Highland. Volexity's December post itself uses only the StormBamboo name, so readers should treat those aliases as a cross-vendor mapping from secondary sources.

### What has Volexity reported on StormBamboo before?

Volexity's post links to two earlier reports. In March 2022 it described GIMMICK, a cross-platform backdoor for Windows and macOS. In August 2024 it reported that StormBamboo compromised an internet service provider to abuse insecure software update mechanisms of that provider's customers.

The December report lists a long tail of families Volexity associates with the actor, including MACMA, NIGHTDOOR, POCOSTICK (also known as MGBot), DROIDMAIN for Android and DARKDROP for Linux. The 2026 activity adds three tools that are not custom at all: Sliver, VSHELL and NIMPLANT.

## How did the Nepal flood phishing campaign work?

On 26 August 2026 a glacier collapse caused floods across the Nepal-Tibet border. Volexity cites reporting that more than 5,000 people died. By 2 September, StormBamboo was sending emails that asked Tibetan organisations to help verify casualties and missing persons.

### The lure and the sender

The emails came from a compromised account belonging to the Bagmati Province government in Nepal. Volexity lists four subject lines, all urgent requests to verify Tibetan casualties or missing people in the floods. The campaign reached more than 200 targets, "primarily Tibetan and Nepalese organizations", in Volexity's words, plus some international entities.

A disaster lure sent from a genuine government mailbox is hard to dismiss. The sender passes authentication checks, the topic is real, and the request matches what aid groups were doing that week.

### The download

The email linked to a file named "Information on the deceased.tar.gz" on hr.aiimsraipur.edu.in, a compromised subdomain of AIIMS Raipur, an Indian public hospital and medical school. Volexity says the domain had been used to host malware since at least 27 March 2026.

The 124.8 KB tar.gz archive held a ZIP file, and the ZIP held "Information on the deceased.exe", a 353 KB 64-bit Windows program. Volexity believes the nesting is deliberate: extracting archives this way in Windows Explorer drops the Mark-of-the-Web, the tag Windows adds to downloaded files, so SmartScreen shows no warning when the program runs.

<figure>
  <img src="/assets/images/experimental/stormbamboo-nepal-flood-phishing-sliver-infection-chain.svg" alt="Six-step infection chain from the flood email to the Sliver beacon running in memory" width="1200" height="675" loading="lazy">
  <figcaption>Every step before the final payload rode on someone else's trusted infrastructure. Data: Volexity.</figcaption>
</figure>

### From HEADACHE to Sliver

The executable is HEADACHE, a loader. When run, it downloaded 35 MB of shellcode from blog.tibetanmonasteries.com, a domain Volexity says StormBamboo has used since at least early August 2026. The shellcode was packed with Donut, an open-source tool that turns programs into position-independent shellcode.

The shellcode unpacked Sliver and ran it in memory, so the implant itself never landed on disk as a normal file. Volexity extracted the configuration: beacon mode, HTTPS transport, the same tibetanmonasteries domain on port 443 as the command-and-control (C2) server, a 60-second beacon interval and 30 seconds of jitter.

## What is the HEADACHE loader?

HEADACHE is the loader StormBamboo used in every Sliver campaign Volexity documents this year. Volexity says it was previously described as RoxWrapper by TrendAI in 2023, and it assesses with medium confidence that HEADACHE is a shared tool used by multiple Chinese operators.

Volexity found several variants:

- A 32-bit build delivered from a ZIP on doca.gov.in, an Indian government consumer affairs site, under names such as Application Form.exe, Itinerary.exe and Reimbursement Plan.exe.
- A 64-bit build named AIIMS_Raipur.exe that uses the Windows WinHTTP library instead of a statically linked copy of OpenSSL.
- Samples outside the flood campaign that pulled their shellcode from cdn.cloudshare.sbs, with a separate Sliver sample using the same domain for C2.

Tech Times, citing other research, says RoxWrapper was earlier attributed to Earth Longzhi, a subgroup linked to APT41. That link does not appear in Volexity's post, which is one more sign that HEADACHE is a shared tool rather than a StormBamboo fingerprint.

## Why does StormBamboo now use Sliver?

Sliver is an open-source C2 framework from Bishop Fox, built for red teams. Volexity says 2026 is the first year it has observed StormBamboo using it, which is a notable shift for a group with a long catalogue of custom malware.

The report does not explain the motive. The general pattern across the industry is clear, though: free, well-maintained offensive frameworks give operators reliable features and blend their traffic and artefacts with those of legitimate testers. We have seen the same move with [AdaptixC2 showing up in real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/), and with Cobalt Strike, whose licensing changes we covered in [Fortra's 4.13.1 release](/experimental/cobalt-strike-license-revoked-fortra-4-13-1/).

For defenders, this cuts both ways. Public tools have public detections, but an alert for Sliver no longer tells you whether you face a pentester or a state actor.

## What other campaigns did StormBamboo run in 2026?

The flood lure was the latest of several waves. Volexity's text says it saw five additional phishing campaigns between March and May 2026, while its table of campaigns runs into September. The dates below follow the table.

<figure>
  <img src="/assets/images/experimental/stormbamboo-nepal-flood-phishing-sliver-2026-timeline.svg" alt="Timeline of StormBamboo campaigns in 2026 from the March phishing wave to the December report" width="1200" height="675" loading="lazy">
  <figcaption>StormBamboo ran a new wave roughly every month or two in 2026. Data: Volexity.</figcaption>
</figure>

| Dates (2026) | Lure or delivery | Sender or host | Scale or target |
|---|---|---|---|
| 26 Mar - 1 Apr | Impersonated AirJaldi and BSNL | Compromised Echelon Edge mailbox (Indian IT firm) | 8 emails, 500+ targets, mainly Tibetan advocacy groups |
| 2 Apr | Impersonated the Office of the Dalai Lama | Proton Mail account, payload on a compromised site | Not stated |
| 6 - 8 May | Similar to 2 April | Compromised Indian government hosting | Not stated |
| 9 - 19 May | High-volume wave | Compromised Taiwanese government sender | Volexity says it suggests a preplanned campaign |
| 24 Jul - 2 Sep | Impersonated the Office of the Dalai Lama | Compromised Indian telecom accounts, file.tibetanmonasteries.com | Not stated |
| Early Sep | Nepal flood casualties | Compromised Bagmati Province account | 200+ targets |

Volexity also describes a Word document posing as a CV, written in Chinese, aimed at an employee of Taipei City Hospital. An embedded 1.74 MB object extracted a ZIP and ran HEADACHE when clicked.

### The fake Lantern VPN site

In June 2026, StormBamboo ran a copy of the Lantern VPN website at lantern.it.com, in English, Chinese and Tibetan. Offering a Tibetan-language VPN download makes the audience clear.

<figure>
  <img src="/assets/images/experimental/stormbamboo-nepal-flood-phishing-sliver-fake-lantern-vpn.svg" alt="Six-step flow of the fake Lantern VPN installer side-loading a loader that fetches VSHELL" width="1200" height="675" loading="lazy">
  <figcaption>The fake VPN chain used a signed program to load a malicious DLL, then still installed a working VPN. Data: Volexity.</figcaption>
</figure>

Only the Windows download was malicious; links for other systems pointed to GitHub. The archive contained a legitimate signed program, labelled as a Fengyun upgrade utility, that side-loaded a malicious DuiLib.dll. DLL side-loading means placing a malicious library next to a trusted program so the program loads it. The loader copied files to a folder under C:\ProgramData, set a Run registry value named MgsRegRoot for persistence, installed the real Lantern client from an encoded file, and decoded a stager for VSHELL. VSHELL is a remote access framework Volexity says StormBamboo adopted in 2026.

The loader also dropped a Bitdefender GravityZone agent. Volexity says, with low confidence, that this may have been a mistake.

### The Tibetan news site compromise

In July 2026, a Tibetan news website pushed visitors to download two archives from tibet-library.shop, a domain Volexity first linked to StormBamboo in December 2025. A script on the page also fingerprinted visitors, including through WebRTC.

One archive used a shortcut disguised as a video to side-load a VSHELL stager behind a renamed legitimate program. The other used a shortcut disguised as a PDF to side-load a Rust build of NIMPLANT, another implant, behind a signed NVIDIA program. Volexity says it could not confirm how the news site was compromised or exactly how payloads were delivered.

## Who is affected and how do you check exposure?

The direct targets are Tibetan political, advocacy and community organisations, Nepalese organisations and some international bodies that work with them. If your organisation works on Tibet, Chinese civil society, human rights or disaster relief in the Himalayan region, assume you are in scope.

There is a second group of victims: the owners of the infrastructure StormBamboo borrowed. Volexity names compromised mailboxes or websites at the Bagmati Province Public Service Commission in Nepal, AIIMS Raipur, India's Department of Consumer Affairs, the National Institute of Rural Development, the Accountant General of Andhra Pradesh, Vizag City Police, Taipei City Hospital and several telecom and IT firms. Volexity says it notified them directly or through national CERTs. Its post describes abuse of hosting and email; it does not say their internal networks were breached.

To check exposure:

- Search mail logs for messages from the senders and subject lines in Volexity's IOC set, and for links to the hosting domains listed below.
- Search proxy and DNS logs for blog.tibetanmonasteries.com, file.tibetanmonasteries.com, cdn.cloudshare.sbs, hr.aiimsraipur.edu.in, lantern.it.com and tibet-library.shop.
- Run Volexity's YARA rules across mail archives and endpoint download folders.

<figure>
  <img src="/assets/images/experimental/stormbamboo-nepal-flood-phishing-sliver-by-the-numbers.svg" alt="Four headline numbers from the StormBamboo flood phishing campaign and the March phishing wave" width="1200" height="675" loading="lazy">
  <figcaption>The flood lure went out within a week of the disaster, which is the operational tempo defenders should plan for. Data: Volexity.</figcaption>
</figure>

## How do you detect StormBamboo and Sliver activity?

Volexity's own recommendation is email monitoring with YARA scanning of attachments, and it publishes the indicators and rules in its threat-intel GitHub repository. The behaviours below follow from the chains it describes.

### Email and web

- Archives nested inside archives (tar.gz holding a ZIP holding an EXE) delivered by link rather than attachment.
- Emails from genuine government or partner domains that carry download links to unrelated third-party sites, such as a hospital subdomain.
- Disaster or humanitarian lures arriving within days of a real event.

### Endpoint

- An executable started from a just-extracted folder under the user's Downloads or temp directories, especially one named like a document.
- A process that downloads tens of megabytes over HTTPS and then executes code in memory, typical of Donut-packed shellcode.
- Signed third-party programs running from C:\ProgramData or user folders and loading DLLs from the same directory, as in the Lantern and NIMPLANT chains.
- New HKCU Run values, such as MgsRegRoot, pointing into ProgramData.
- Shortcut files with double extensions such as .mp4.lnk or .pdf.lnk.

### Network

- Regular HTTPS beacons to a rare domain at about one-minute intervals with variable jitter, matching the Sliver configuration Volexity extracted.
- Connections to raw IP addresses on high ports, as with the VSHELL stager and its WebSocket C2.

### ATT&CK mapping

Volexity's post does not include an ATT&CK table. The following mapping is ours, based on the behaviours Volexity describes:

| Behaviour | ATT&CK technique |
|---|---|
| Links to malicious archives in email | T1566.002 Spearphishing Link |
| Hijacked government and telecom mailboxes | T1586.002 Compromise Email Accounts |
| Nested archives that drop Mark-of-the-Web | T1553.005 Mark-of-the-Web Bypass |
| User runs the disguised EXE or LNK | T1204.002 Malicious File |
| Signed programs loading malicious DLLs | T1574 Hijack Execution Flow (DLL side-loading) |
| Run key persistence | T1547.001 Registry Run Keys |
| Sliver over HTTPS | T1071.001 Web Protocols |
| Compromised Tibetan news site | T1189 Drive-by Compromise |

## How do you mitigate it?

1. **Load Volexity's YARA rules and IOCs now.** Add them to email security, endpoint scanning and proxy blocklists, and search back to March 2026.
2. **Block or sandbox archive downloads from email links.** Nested tar.gz and ZIP files containing executables have almost no legitimate use in email for most organisations.
3. **Keep Mark-of-the-Web protections working.** Use an archive tool that propagates the tag, and enforce SmartScreen and attack surface reduction rules that block executables from untrusted locations.
4. **Restrict where programs can run.** Application control that blocks execution from Downloads, temp and ProgramData folders stops both the HEADACHE and side-loading chains.
5. **Hunt for Sliver and VSHELL beacons.** Use public Sliver detections, and alert on regular HTTPS beaconing to newly seen domains.
6. **Verify urgent requests out of band.** For civil society groups, a short phone or Signal check with a known contact defeats a lure sent from a genuine but compromised account.
7. **If you run a public website or mailbox in the region, check it.** StormBamboo depends on borrowed infrastructure; audit hosting accounts and mail rules for misuse.

## How does this compare with other espionage campaigns?

The flood campaign follows a pattern seen across state actors this year: real infrastructure, real events and off-the-shelf tooling.

| Campaign | Initial access | Main implant | Infrastructure trick |
|---|---|---|---|
| StormBamboo flood lure (Volexity, Dec 2026) | Spear-phishing link | Sliver via HEADACHE | Hijacked Nepali mailbox and Indian hospital site |
| StormBamboo fake Lantern VPN (Volexity, Jun 2026) | Fake download site | VSHELL | Signed program side-loading a DLL |
| StormBamboo Tibetan news site (Volexity, Jul 2026) | Compromised news website | VSHELL and NIMPLANT | Fingerprinting script and LNK lures |
| StormBamboo ISP compromise (Volexity, Aug 2024) | Compromised ISP | Malicious software updates | Abused insecure update mechanisms |

For comparison with other actors, see our analysis of [APT29's watering hole through one analytics script](/experimental/apt29-watering-hole-plerdy-poisoned-source/) and [WeaveLotus using old web bugs against Southeast Asian governments](/experimental/weavelotus-redops-espionage-southeast-asia/).

## What is still unknown?

- **How many targets were compromised.** Volexity gives target counts, not infection counts.
- **How the infrastructure was hijacked.** Volexity does not say how the Bagmati, AIIMS or Tibetan news site accounts were taken over.
- **Why Sliver, and why now.** The report documents the switch but not the reason.
- **Naming.** Secondary outlets equate StormBamboo with Evasive Panda, Daggerfly and Bronze Highland and give a 2012 start date; Volexity's December post does not.
- **Campaign count.** Volexity's text places five extra campaigns between March and May, while its table runs to September.

Volexity's medium-confidence view is that StormBamboo is part of a larger organisation with several working groups and aims to run many campaigns at once. That would explain the steady cadence in the timeline above.

## The bottom line

StormBamboo turned a real disaster and a real government mailbox into a delivery channel for Sliver within a week. The tooling is now open-source and shared, so the signal is no longer the malware family but the pattern: borrowed trusted infrastructure, nested archives and in-memory payloads. Organisations working on Tibet and the Himalayan region should load Volexity's YARA rules today and block executable archives from email links.

## Sources

- [Volexity: StormBamboo Exploits a Disaster in Nepal for Targeted Spear Phishing (10 December 2026)](https://www.volexity.com/blog/2026/12/10/stormbamboo-exploits-a-disaster-in-nepal-for-targeted-spear-phishing/)
- [Volexity threat-intel repository: 2026-12-10 StormBamboo IOCs and YARA rules](https://github.com/volexity/threat-intel/tree/main/2026/2026-12-10%20StormBamboo)
- [Crypto Briefing: China-linked StormBamboo used flood lures to target Tibetan groups, Volexity says (13 December 2026)](https://cryptobriefing.com/stormbamboo-flood-phishing-tibetan-organizations/)
- [Tech Times: China-linked hackers turn Nepal flood tragedy into phishing trap (14 December 2026)](https://www.techtimes.co.uk/stormbamboo-nepal-tibet-flood-phishing-campaign-1811091)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
