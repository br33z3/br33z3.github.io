---
title: "Fake Adobe Update Emails: 5x Rise, ScreenConnect in 60%"
short_title: "Fake Adobe Update"
description: "Fake Adobe update phishing is up more than 5x in 2026, Cofense says, and 60% of these lures install ScreenConnect. How the scam works and how to stop it."
date: 2026-12-08
order: 333
image: /assets/images/experimental/fake-adobe-update-screenconnect-phishing.png
image_alt: "Fake Adobe update scam email leading to a signed ScreenConnect remote access installer"
tags: [fake Adobe update, ScreenConnect scam, RMM abuse, phishing, Cofense, Check Point, remote access tools]
tldr:
  - "On 2 December 2026 Cofense and Check Point each published research on phishing that tells victims to 'update Adobe' and instead installs genuine remote access software."
  - "Cofense says reporting on fake software update campaigns from January to October 2026 is more than five times the 2025 level, and Adobe is the spoofed brand in 57% of branded lures."
  - "ConnectWise ScreenConnect appears in 60% of these campaigns and is the only payload in 51%. Abused remote access tools are delivered in 99% of them."
  - "The installers are signed and legitimate, so hash blocking fails. Cofense and Check Point both recommend an allowlist of approved remote tools and alerts on any new one."
faq:
  - q: "What is the fake Adobe update scam?"
    a: "It is a phishing technique where an email links to a page claiming you must update Adobe Reader or Acrobat to view a document. The download is not an Adobe update but a remote access tool such as ScreenConnect, which gives the attacker control of the computer."
  - q: "Is the fake Adobe update malware?"
    a: "Usually not in the traditional sense. Cofense and Check Point found that most of these campaigns deliver genuine, digitally signed remote access software such as ConnectWise ScreenConnect, configured to connect to the attacker. The software is legitimate; the way it is used is not."
  - q: "What is a ScreenConnect scam?"
    a: "A ScreenConnect scam tricks someone into installing ConnectWise ScreenConnect, a legitimate remote support tool, with settings that point to the attacker's server. Once it runs, the attacker can see the screen, run commands and install further malware."
  - q: "How common is fake software update phishing in 2026?"
    a: "Cofense says its reporting on fake software update campaigns for January to October 2026 is more than five times the 2025 total. That figure counts published campaign reports, not confirmed infections."
  - q: "Which remote access tools do fake update emails install?"
    a: "Cofense lists ConnectWise ScreenConnect in 60% of campaigns, GoTo in 10%, Datto RMM in 8%, FleetDeck in 5%, Splashtop in 4% and Itarian in 3%. About 39% of reports delivered more than one tool or added credential phishing."
  - q: "How do I know if a ScreenConnect client on my PC is malicious?"
    a: "Check whether your IT team installed it. A ScreenConnect service you did not request, an installer run from the Downloads folder, or connections to a relay server your organisation does not use are all warning signs worth reporting."
  - q: "Why does antivirus not catch fake Adobe updates?"
    a: "The payload is a signed, legitimate installer, so signature and reputation checks often pass. CloudSEK also noted that each attacker tenant can generate different builds, so blocking installer hashes is unlikely to work."
  - q: "How do companies stop fake update phishing?"
    a: "Keep an allowlist of approved remote access tools and block everything else, or at least block the signing certificates of tools you do not use. Alert on newly installed remote access services and make sure staff only receive software updates through IT."
---

Half of a fast-growing phishing wave installs nothing but a signed remote support tool. On 2 December 2026, email security firm Cofense reported that fake software update lures, led by fake Adobe updates, are up more than five times on 2025, and that most of them simply install ScreenConnect, a signed remote support tool.

The fake Adobe update scam works like this: an email points to a page that says you must update Adobe Reader to see a document, and the "update" is a genuine remote access installer configured for the attacker. Cofense (Max Gannon, Cofense Intelligence) and Check Point (Yehonatan Wiesel, Exposure Management) both first published their findings on 2 December 2026. Neither vendor names a single actor behind it, and the activity spans many campaigns.

This article explains how the lure works, what the two reports found, why security tools miss it and what defenders should do.

* TOC
{:toc}

## What is the fake Adobe update scam?

The fake Adobe update scam is a phishing technique that uses a familiar software brand as the excuse to make the victim install something. The victim is told a document is blurred or locked until Adobe Reader or Acrobat is updated, and the button that promises the update downloads a remote access tool instead.

A remote access tool, or RMM (remote monitoring and management) tool, is software that IT teams use to support computers from a distance. ConnectWise ScreenConnect, GoTo, Datto RMM, Splashtop and similar products are legitimate and widely trusted. In these campaigns the attacker runs their own account on the vendor's service and ships an installer that connects the victim's machine to it.

That is why Check Point titled its research around the idea that a fake update gives attackers a genuine remote connection. Nothing in the payload is forged except the pretext.

### Who published the research?

Two independent reports appeared on the same day:

| Report | Publisher and author | Date | Focus |
|---|---|---|---|
| Fake Adobe Update Emails Are Handing Threat Actors Remote Control of Victims' Computers | Cofense Intelligence, Max Gannon | 2 Dec 2026 | Volume and trends across all fake update campaigns |
| A Fake Adobe Update Can Give Attackers a Genuine Remote Connection | Check Point, Yehonatan Wiesel | 2 Dec 2026 | Analysis of one family of Adobe-themed lure pages and a linked phishing kit |

An earlier, separate finding gives useful context. On 10 November 2026, Security Boulevard reported CloudSEK research on fake Adobe Acrobat document-signing pages that also delivered signed ScreenConnect installers. The December reports are new research with new data, not coverage of that earlier case.

## How does the fake Adobe update attack work?

Cofense describes a four-step chain that is consistent across most campaigns it tracked.

<figure>
  <img src="/assets/images/experimental/fake-adobe-update-screenconnect-phishing-attack-chain.svg" alt="Five-step chain from a branded email to a fake update page and a signed remote access installer." width="1200" height="675" loading="lazy">
  <figcaption>The victim does the installing; the attacker only has to wait for the connection. Data: Cofense, Check Point.</figcaption>
</figure>

### Step 1: the email

The message asks the reader to open a shared document, join a video meeting or deal with a tax matter. The sender name shows a familiar brand or a government agency. Cofense gives the example of a TurboTax-themed tax email that linked to an Adobe-themed page, so the brand in the email and the brand on the page do not have to match.

### Step 2: the lure page

The link opens a web page, often behind a CAPTCHA. Cofense found a CAPTCHA step in 55% of reports and advanced fingerprinting or access-denial techniques in 66% of campaigns. Fingerprinting means the page checks who is visiting, for example the IP address, browser and operating system, before deciding what to show.

### Step 3: the fake update

The page claims Adobe, Zoom, Docusign or another product must be updated before the file opens or the meeting starts. Check Point describes pages that show "blurred" documents, start a download in a hidden frame and display a fake progress bar so the download looks routine. A "View Files" button opens a simulated browser window with a second template and another download attempt, plus instructions to run the file to install Acrobat Reader.

### Step 4: the remote access tool

The downloaded file is a legitimate remote access installer, often an MSI package. Once the victim runs it, the tool registers with the attacker's account and gives them full control. Cofense notes that this access can then be used to load further malware.

## How big is the fake update phishing trend?

Cofense says its reporting on fake software update campaigns for January to October 2026 is more than five times the 2025 level. Monthly volume has eased recently but stays above 2025, and Cofense assesses the activity will very likely continue at or above current levels into 2027.

<figure>
  <img src="/assets/images/experimental/fake-adobe-update-screenconnect-phishing-key-numbers.svg" alt="Four headline figures from Cofense on fake update phishing campaigns in 2026." width="1200" height="675" loading="lazy">
  <figcaption>Almost every fake update campaign Cofense tracked ended in a remote access tool. Data: Cofense.</figcaption>
</figure>

One caveat matters: these numbers count Cofense's published campaign reports, not confirmed infections or breaches. They show what attackers are sending, not how often it works.

### Which brands do the lures spoof?

Adobe dominates. Cofense says Adobe is the spoofed brand in 31% of all software update campaigns and 57% of the campaigns that spoof any brand. Zoom comes next at about a fifth of Adobe's share.

<figure>
  <img src="/assets/images/experimental/fake-adobe-update-screenconnect-phishing-spoofed-brands.svg" alt="Bar chart showing Adobe spoofed in 57 percent of branded fake update lures, far ahead of Zoom and Microsoft." width="1200" height="675" loading="lazy">
  <figcaption>Adobe is spoofed more than five times as often as any other brand in branded update lures. Data: Cofense.</figcaption>
</figure>

Tax and benefit brands, including the IRS, Canada Revenue Agency, Australian Taxation Office, Social Security and TurboTax, make up 9% of branded campaigns combined, with each agency at about 1% or less. Adobe works well as a pretext because PDF readers are everywhere and "update to view this document" sounds plausible.

## Why ScreenConnect? The payloads explained

Cofense found abused remote access tools in 99% of fake update campaigns. ConnectWise ScreenConnect appears in 60% of all campaigns and is the only payload in 51%.

<figure>
  <img src="/assets/images/experimental/fake-adobe-update-screenconnect-phishing-rmm-tools.svg" alt="Bar chart of remote access tools in fake update campaigns, led by ScreenConnect at 60 percent." width="1200" height="675" loading="lazy">
  <figcaption>ScreenConnect appears six times as often as the next remote access tool. Data: Cofense.</figcaption>
</figure>

| Tool | Share of all update campaigns | Share where it is the only payload |
|---|---|---|
| ConnectWise ScreenConnect | 60% | 51% |
| GoTo | 10% | 8% |
| Datto RMM | 8% | 0% |
| FleetDeck | 5% | 6% |
| Splashtop | 4% | 0% |
| Itarian | 3% | 4% |

About 39% of reports delivered more than one remote access tool or added credential phishing. In 14% of those multi-delivery reports, Cofense saw credential phishing included, usually because the page serves different content by platform: Windows users get a remote access tool, Mac users a credential phishing page and Android users Android malware.

### Why attackers prefer legitimate tools

A signed remote support tool has three advantages over custom malware. It passes signature and reputation checks, its network traffic looks like normal IT support, and it already does everything an attacker needs: screen viewing, file transfer and command execution. CloudSEK, as reported by Security Boulevard, found that the ScreenConnect installers it analysed were not trojanised; the risk was in their preconfigured settings, which allowed guest access through attacker relays and installed an auto-start service running as LocalSystem.

## What did Check Point find?

Check Point looked at one family of Adobe-themed lure pages in detail and traced how they connect to other infrastructure.

### Genuine installers, attacker-controlled hosting

Check Point confirmed five genuine ScreenConnect installers among the payloads, hosted on vendor-provided instances and one public cloud storage object. Across 102 historical file hashes, 56 files contained direct ScreenConnect installer URLs and one more led to one through a secondary download. Together they referenced 38 distinct URLs on 30 hostnames.

Check Point stresses that a valid signature and a vendor hosting domain do not prove the installation was authorised.

### A link to a credential phishing kit

Shared code and configuration, including logo placeholders, anti-bot script references and a distinctive encoded hostname, tied the installer pages to a phishing kit with 25 email provider login templates. Several templates show a fake "incorrect password" message after the first attempt to collect the password a second time.

Both page sets report to Telegram. The phishing kit sends stolen credentials; the installer pages send visitor IP address, browser, location and platform, but no credentials. Check Point says the relationship between the two is not fully proven.

### Built to frustrate analysts

The kit checks for scanning services, selected IP ranges and browser automation, and sends flagged visitors to a maintenance page. In some paths it tries to exhaust the CPU and memory of the inspecting browser. That means a URL scanner can return a harmless result for a page that is live for real victims.

## How does it compare with earlier ScreenConnect lures?

The trick is not new, but the scale is. Several 2026 reports show the same pattern with different wrappers.

| Case | Reported | Lure | Payload | Distinctive detail |
|---|---|---|---|---|
| Cofense Zoom-themed campaign | 18 May 2026 | Fake Zoom meeting invite | VBS script that fetches a ScreenConnect MSI | Distorted audio to make the fake meeting look real |
| CloudSEK Acrobat signing pages | 10 Nov 2026 (Security Boulevard) | Fake Adobe Acrobat document signing | Two signed ScreenConnect installers for separate cloud tenants | Guest access through relays; LocalSystem service |
| Check Point Adobe update pages | 2 Dec 2026 | Fake Adobe Reader update for blurred files | Five confirmed genuine ScreenConnect installers | Linked to a 25-template phishing kit |
| Cofense trend report | 2 Dec 2026 | Adobe, Zoom, Microsoft, Docusign, tax brands | Remote access tools in 99% of campaigns | More than 5x rise over 2025 |

The same remote access abuse shows up after initial access too. Huntress reported in November that the SCKit worm installed rogue ScreenConnect clients across hundreds of endpoints; see [how the SCKit worm installed rogue ScreenConnect clients](/experimental/sckit-worm-screenconnect-msp-attack/). Fake update pages also share their "make the victim run it" logic with ClickFix lures, described in our [guide to new ClickFix variants and detection](/experimental/clickfix-attacks-2026-new-variants-detection/).

## Who is affected and how do you check exposure?

Any organisation whose users can install software is exposed. The lures are broad rather than targeted, and Cofense's tax-themed examples show consumers and small businesses are in scope as well as enterprises.

You are most exposed if:

- standard users have local administrator rights or can run MSI installers;
- your organisation uses no remote access tool, or uses one but does not block others;
- your email gateway or URL scanner is the main control, since the lure pages filter out scanners.

To check exposure quickly, inventory every remote access tool installed across endpoints and compare it with the tools your IT team actually uses. Any ScreenConnect, GoTo, Datto, FleetDeck, Splashtop or Itarian client you did not deploy deserves a closer look, especially one that connects to a cloud tenant you do not own.

## How do you detect fake Adobe update attacks?

Signature-based detection is weak here, so focus on behaviour and context.

### Endpoint signals

- **New remote access services.** A new Windows service for a remote access tool, particularly one running as LocalSystem and set to auto-start.
- **Installers run from Downloads.** An MSI or EXE for a remote access tool executed from a user's Downloads folder shortly after a browser download.
- **Unapproved tenants.** A remote access client whose configuration points to a relay or instance your organisation does not own.

### Network and web signals

- **Connections to unfamiliar remote access relays** from hosts that never used that product before.
- **Browser download followed by install and outbound connection.** Check Point recommends correlating these three events as one chain rather than judging each alone.
- **Telegram API traffic from web pages** is used by both page sets for reporting, though this is a weak signal on its own.

### ATT&CK techniques

CloudSEK, as reported by Security Boulevard, mapped the ScreenConnect lure behaviour to these MITRE ATT&CK techniques:

| Technique | ID |
|---|---|
| Remote Access Software | T1219 |
| Create or Modify System Process: Windows Service | T1543.003 |
| Ingress Tool Transfer | T1105 |
| Encrypted Channel | T1573 |
| Virtualization/Sandbox Evasion | T1497 |

Our own mapping adds Phishing: Spearphishing Link (T1566.002) and User Execution (T1204) for the email and the victim running the installer. Cofense publishes campaign indicators in its Active Threat Reports, and Check Point points to a full report titled "No Malware Required: RMM Abuse" for indicators and hunting strings; use those sources for the complete lists.

## How do you stop fake update phishing?

Ranked by impact, based on the recommendations in the Cofense, Check Point and CloudSEK research:

1. **Allowlist remote access tools.** Keep a list of the remote access products your organisation approves and block all others with application control. If you cannot do that yet, block the signing certificates of remote access tools you do not use.
2. **Remove local admin rights** and restrict who can run installers, so a user cannot complete step 4 of the chain.
3. **Alert on new remote access tools and services.** Treat any first-seen remote access service, installer run from Downloads or connection to an unknown relay as a priority alert.
4. **Audit tenants, not just products.** If you use ScreenConnect yourself, verify that every installed client points to your instance. CloudSEK warns that hash blocking is unlikely to work because each tenant can produce different builds.
5. **Route all updates through IT.** Tell staff that software updates never arrive through a document link, and give them a fast way to report a page that asks for one.
6. **Respond to submitted credentials.** Where the linked phishing kit may have captured passwords, Check Point advises resetting credentials and revoking sessions and tokens.
7. **Re-check "clean" URL verdicts.** Because the pages block scanners, revisit pages that came back harmless if users reported them as suspicious.

For a related case of phishing that slips past email filters through a trusted path, see our analysis of [re-sent email phishing and redirect rules](/experimental/resent-email-phishing-redirect-rules/).

## Is the fake Adobe update scam really new? The limits of the data

It is worth being precise about what the reports show and what they do not.

- **The numbers are report counts.** Cofense measures how many campaigns it reported, not how many people installed the tool or how many organisations were breached.
- **No single actor.** Neither report attributes the activity to a named group. The overlap Check Point found between installer pages and a phishing kit is shared code, and Check Point says the link is not fully proven.
- **No vendor compromise.** Adobe was impersonated, not breached, and the remote access vendors' software was used as designed. Their cloud services were used to host attacker accounts and installers.
- **The 51% and 60% figures differ on purpose.** Sixty percent of campaigns include ScreenConnect; 51% deliver nothing else.

## Open questions

The sources leave several things unanswered:

- **What happens after access?** Cofense says the access can load more malware, but neither report describes follow-on activity such as ransomware or data theft from real victims.
- **How many victims?** No report gives an infection count. CloudSEK said in November that it observed no confirmed victim compromise in its case.
- **Who runs the tenants?** It is not public whether the remote access vendors have suspended the attacker accounts behind the 38 installer URLs Check Point found.
- **Why the recent dip?** Cofense notes monthly volume has eased but does not explain why.

## The bottom line

The fake Adobe update scam is not clever malware; it is a convincing excuse to make people install real remote support software for the attacker. Cofense counts more than five times as many such campaigns in 2026 as in 2025, with ScreenConnect in 60% of them. The defence that works is equally plain: decide which remote access tools you allow, block the rest and alert the moment a new one appears.

## Sources

- [Cofense: Fake Adobe Update Emails Are Handing Threat Actors Remote Control of Victims' Computers (2 December 2026)](https://cofense.com/blog/fake-adobe-update-emails-are-handing-threat-actors-remote-control-of-victims-computers)
- [Check Point: A Fake Adobe Update Can Give Attackers a Genuine Remote Connection (2 December 2026)](https://blog.checkpoint.com/security/a-fake-adobe-update-can-give-attackers-a-genuine-remote-connection/)
- [Security Boulevard: Cybercriminals Lure Victims with Fake Adobe Acrobat Document-Signing Pages (10 November 2026)](https://securityboulevard.com/2026/11/cybercriminals-lure-victims-with-fake-adobe-acrobat-document-signing-pages/)
- [Cofense: Click, Install, Compromised: The New Wave of Zoom-Themed Attacks (18 May 2026)](https://cofense.com/blog/click-install-compromised-the-new-wave-of-zoom-themed-attacks)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
