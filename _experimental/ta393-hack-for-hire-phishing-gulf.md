---
title: "TA393: The Hack-for-Hire Group That Phishes With Small Talk"
short_title: "TA393 Hack-for-Hire"
description: "TA393 is a hack-for-hire group phishing Gulf ministries and energy firms. Proofpoint says over a third of its emails were harmless small talk to build trust."
date: 2026-12-17
order: 467
image: /assets/images/experimental/ta393-hack-for-hire-phishing-gulf.png
image_alt: "TA393 hack-for-hire phishing social card: small talk first, EvilGinx login page later"
tags: [TA393, hack-for-hire, Bahamut, EvilGinx, credential phishing, Proofpoint, Middle East]
tldr:
  - "TA393 is a suspected hack-for-hire group that Proofpoint disclosed on 16 December 2026. It runs low-volume credential phishing against government, investment and energy organisations in the UAE and Saudi Arabia, plus the law firms and consultancies that advise them."
  - "More than a third of its observed campaigns were harmless conversation starters with no link or attachment. The phishing link only arrives after the target replies, and it ends on an EvilGinx page that proxies the real Microsoft login and MFA prompt."
  - "Proofpoint ties TA393 to Bahamut and to the hack-for-hire activity Lookout and Access Now reported in April 2026, which Lookout linked to Bitter (TA397). Proofpoint says that activity is distinct from TA397 and belongs to TA393."
  - "Operator mistakes, Google Translate leftovers and a Sunday-to-Thursday UTC+3 work pattern give defenders a profile, but Proofpoint names no country and no client."
faq:
  - q: "What is TA393?"
    a: "TA393 is Proofpoint's name for an espionage-motivated phishing cluster active since at least November 2025. It targets government, sovereign investment and energy organisations in the UAE and Saudi Arabia and the advisers who work with them, and Proofpoint suspects it is a hacker-for-hire group working for one or more unnamed clients."
  - q: "Is TA393 the same as Bahamut?"
    a: "Proofpoint says TA393 overlaps with Bahamut, the hacker-for-hire group Bellingcat first exposed in 2017, and that the activity has roots going back to at least 2016. It tracks the current cluster under its own name rather than declaring the two identical."
  - q: "Is TA393 the same as Bitter or TA397?"
    a: "No, according to Proofpoint. Lookout attributed an April 2026 hack-for-hire campaign against Middle East civil society to Bitter (TA397) with moderate confidence, but Proofpoint assesses that activity is distinct from TA397 and aligned with TA393 based on different tactics and infrastructure."
  - q: "How does TA393 steal Microsoft 365 accounts?"
    a: "It sends a link, often through an open redirect or a WeTransfer PDF, to a page built on the EvilGinx adversary-in-the-middle framework. The page relays the real Microsoft sign-in, including the MFA prompt, so the operator captures the session as the victim logs in."
  - q: "Does TA393 use malware?"
    a: "Proofpoint describes no malware in TA393's chains. The group goes after mailbox access, Apple accounts and Signal sessions, which gives it communications and attachments without having to keep an implant running on a managed device."
  - q: "Who is behind TA393?"
    a: "Proofpoint does not attribute TA393 to a country. Its operators likely work Sunday to Thursday at UTC+3 and are probably not native English or Arabic speakers, but Proofpoint says the schedule alone is not a basis for attribution."
  - q: "How can defenders detect TA393?"
    a: "Proofpoint published 27 actor domains, one sender address and three Emerging Threats rules (2066266, 2865359 and 2865360). Beyond that, look for sign-ins from unfamiliar infrastructure right after a user clicks an external link, new Signal linked devices, and external threads that turn from small talk to a document link."
  - q: "Can MFA stop TA393 phishing?"
    a: "Push, SMS and code-based MFA do not stop an EvilGinx proxy, because the victim completes the MFA step on the attacker's relay. Phishing-resistant methods such as FIDO2 security keys or passkeys bound to the real domain do stop this kind of relay."
---

The most dangerous email TA393 sends contains nothing at all: no link, no attachment, just a friendly note about a conference or a regional policy update. Proofpoint found that more than a third of this group's campaigns were exactly that, small talk sent to warm up a target before the real phishing link arrived days later.

TA393 is a suspected hack-for-hire group, disclosed by Proofpoint on 16 December 2026, that runs slow, hand-crafted credential phishing against ministries, sovereign investment funds and energy companies in the United Arab Emirates and Saudi Arabia, using benign conversation starters followed by an EvilGinx page that steals Microsoft 365 sessions. Proofpoint links it to the long-running Bahamut operation and to activity that Lookout had attributed to the Bitter group (TA397).

The research was first published on 16 December 2026 by Proofpoint researcher Konstantin Klinger and the Proofpoint Threat Research team, and reported by The Hacker News on 17 December 2026. This article explains how TA393 works, why its attribution is contested, and what defenders in the Gulf and beyond should change now.

* TOC
{:toc}

## What is TA393?

TA393 is Proofpoint's tracking name for a cluster of espionage-motivated phishing activity it has followed since November 2025. "TA" stands for threat actor; Proofpoint gives every cluster it tracks a numbered name like this until attribution is clearer.

The group is a suspected hacker-for-hire operation. Hack-for-hire means a team that runs intrusions as a paid service for clients, who choose the targets but do not do the hacking themselves. Proofpoint says TA393 likely works "on behalf of one or more unidentified clients."

Between November 2025 and September 2026, Proofpoint observed it running low-volume, highly targeted phishing against the government, energy and finance sectors in the UAE and Saudi Arabia. The consultancies, law firms and advisory institutions that work with those organisations were targeted too.

<figure>
  <img src="/assets/images/experimental/ta393-hack-for-hire-phishing-gulf-key-numbers.svg" alt="Four TA393 figures: 10 months tracked, over a third small talk, 27 domains, zero Friday emails" width="1200" height="675" loading="lazy">
  <figcaption>TA393 is patient and small-scale: ten months of activity, many emails with no payload at all, and a strict working week. Data: Proofpoint Threat Research.</figcaption>
</figure>

### Why target Gulf ministries and investment funds?

Proofpoint's reasoning is simple: these institutions decide regional foreign policy, energy export strategy and very large investments, and they do it through a small group of people. Reading those people's mail is often enough.

As Proofpoint puts it, mailbox access delivers communications, contacts and attachments "without the operational overhead" of keeping malware on a managed device. That explains why TA393 never needs an implant.

## How does a TA393 attack work?

A TA393 campaign is a conversation, not a blast. The technical pieces are ordinary; the patience around them is not.

<figure>
  <img src="/assets/images/experimental/ta393-hack-for-hire-phishing-gulf-attack-chain.svg" alt="Seven-stage TA393 attack chain from target research and small talk to EvilGinx and mailbox access" width="1200" height="675" loading="lazy">
  <figcaption>The phishing link is the fourth step, not the first: TA393 spends most of its effort before any malicious URL is sent. Data: Proofpoint Threat Research.</figcaption>
</figure>

### Step 1: research and fake identities

The operators send mail from domains they registered to impersonate regional services and media brands, or from freemail personas and fake newsletters on Outlook, Yahoo, Hotmail, Gmail and Proton Mail. Proofpoint saw impersonation of a national tourism board, the defence conference organiser SAE Media Group, a UK news organisation and a national digital identity service. Other sender domains invented think tanks on Gulf policy.

Lures fall into four groups, according to Proofpoint: geopolitical updates timed to real events, professional outreach (conference invitations, interview requests, business pitches), security and identity or telecom services, and culture and lifestyle content such as festival programmes and dining offers.

### Step 2: the benign conversation starter

Many first emails carry no link or attachment. They exist to check that the address is live, see whether the person engages and collect basic telemetry through tracking pixels. A tracking pixel is a tiny invisible image that tells the sender when, and from what mail client, a message was opened.

In one August 2026 example, the small-talk email reused text from public press releases issued by the very organisations being targeted. The operators also faked history by putting "Re:" in subject lines and writing as if a prior exchange had happened.

### Step 3: the link arrives later

The clearest full sequence Proofpoint saw ran over five days in April 2026 against a Saudi organisation: a message with a tracking URL first, then a phishing URL in the same thread five days later.

The group also works across channels. In December 2025, an email referenced an earlier WhatsApp conversation with the target. When the target asked for more information, the operator sent a link that displayed a genuine foreign ministry URL but redirected to the attacker's server.

### Step 4: EvilGinx and the Microsoft login

Campaigns with links end on a credential harvesting page built with EvilGinx. EvilGinx is an adversary-in-the-middle (AiTM) framework: instead of showing a fake login form, it relays the victim's traffic to the real Microsoft sign-in page in real time, including the MFA prompt, and keeps the resulting session for the attacker.

Proofpoint says the pages were protected by geofencing (only serving the phishing page to visitors from expected locations) and server-side browser fingerprinting, which keeps security scanners and researchers out. To make the first click look safe, TA393 varied the path:

- **January 2026:** the link went through an open redirect on a government digital identity platform, so the URL began on that trusted site. An open redirect is a flaw where a website forwards visitors to any address put in a parameter.
- **February 2026:** a WeTransfer-hosted PDF about a music festival carried the phishing link as a second stage.

## Does TA393 target phones and Signal?

Yes. Several campaigns went after personal devices rather than corporate mailboxes.

In March 2026, TA393 sent an SMS "device authentication" lure leading to a geofenced page that harvested Apple account credentials. Another page hosted a Signal device-pairing QR code. Signal lets you link extra devices to one account by scanning a QR code; if a target scanned this one, the attacker's device would be linked and could read their chats without ever capturing a password.

Proofpoint notes that the same Apple and Signal pages appear in earlier public reporting by Lookout and Access Now, which matters for the attribution question below.

## Who is behind TA393: Bahamut, Bitter or someone else?

This is the most contested part of the report. Three names come up, and they are not the same thing.

### TA393 and Bahamut

Proofpoint says TA393 overlaps with Bahamut, a hacker-for-hire group first disclosed by Bellingcat in 2017 and documented by BlackBerry in 2020 as targeting Gulf government ministries. Proofpoint dates the roots of the activity to at least 2016. It still tracks the current cluster as TA393 rather than simply calling it Bahamut.

### TA393 and Bitter (TA397)

On 8 April 2026, Lookout, Access Now and SMEX published coordinated research on a hack-for-hire campaign against journalists, opposition figures and other civil society members in the Middle East. Lookout said the operation had run since at least 2022, used hundreds of phishing domains since at least 2023, and pushed ProSpy, an Android spyware family disguised as Signal, ToTok and Botim. Lookout attributed it to Bitter, which Proofpoint tracks as TA397, with moderate confidence.

Proofpoint found TA393's indicators and techniques in that April reporting, but disagrees on the name. It says the activity is "distinct from TA397 and aligned with TA393" because the tactics and infrastructure differ. So two vendors now attach the same Apple and Signal phishing pages to different groups. Neither claim has been independently settled.

<figure>
  <img src="/assets/images/experimental/ta393-hack-for-hire-phishing-gulf-timeline.svg" alt="Timeline of TA393 activity from November 2025 to the Proofpoint report in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>TA393 went quiet for three months during the regional war and came back the day a US-Iran memorandum was signed. Data: Proofpoint Threat Research.</figcaption>
</figure>

### How TA393 compares with related operations

| | TA393 (Proofpoint, Dec 2026) | Bitter-linked campaign (Lookout, Apr 2026) | Bahamut (as summarised by Proofpoint) |
|---|---|---|---|
| Main targets | Gulf ministries, sovereign investment, energy, their advisers | Journalists, activists, opposition and possibly officials in MENA | Gulf government ministries |
| Main technique | Small talk, then EvilGinx Microsoft login proxy | Spearphishing via fake social and messaging personas | Hacker-for-hire phishing |
| Malware | None described | ProSpy Android spyware | Not covered in the TA393 report |
| Mobile angle | Apple ID pages, Signal QR device linking | iCloud phishing, fake Signal, ToTok and Botim apps | Not covered |
| Attribution | Hack-for-hire, no country named | Bitter (TA397), moderate confidence | Hacker-for-hire, first exposed 2017 |

## What gives the TA393 operators away?

Proofpoint describes TA393 as a manual, research-driven operation, not an automated or AI-driven one, and the evidence for that is unusually human.

### A recon report attached by mistake

A PDF attached to a July 2026 email, named like a discussion document, was really a browser printout from a commercial account-enumeration platform, generated 26 days before it was sent. It contained the target's research profile. Proofpoint believes the attackers attached it by accident, and reads it as a sign that someone else compiled the target research.

### Machine-translated Arabic and repeated typos

Arabic text in the lures still carried Google Translate's own page markup and tracking tokens, which suggests the operators translated in a browser and pasted the result. Long lures were polished English copied from real templates, while the operators' own follow-ups were informal and error-prone.

Proofpoint lists mistakes a text generator would be unlikely to make: a duplicated word mid-sentence, "CIFUS" instead of CFIUS in a subject line, "bloddywar" in a URL path, and target email addresses with stray keyboard-walk letters or a capital I typed for a lowercase l. That last error fits someone typing addresses by eye from a printed target package.

### A UTC+3, Sunday-to-Thursday work week

Proofpoint stacked four timing signals: send times, the timezone setting on the operators' paid Microsoft 365 mailbox, domain registration times and the timezone offset inside the accidental PDF.

<figure>
  <img src="/assets/images/experimental/ta393-hack-for-hire-phishing-gulf-working-hours.svg" alt="Bar chart of TA393 email and domain timing compared with the share expected by chance" width="1200" height="675" loading="lazy">
  <figcaption>Every timing signal points to office hours at UTC+3, far above what chance would produce. Data: Proofpoint Threat Research.</figcaption>
</figure>

Ninety-eight percent of messages fell inside one eleven-hour window (04:00 to 15:00 UTC), and none were seen on a Friday. Proofpoint is careful here: several UTC+3 countries use a Sunday-to-Thursday week, and the schedule "is not, on its own, a basis for attribution." The operators' English also includes phrasing Proofpoint associates with South Asian English, such as "X this side," but again it does not treat language as proof of location.

## Who is at risk from TA393?

The direct targets are senior staff at UAE and Saudi ministries, sovereign investment institutions, energy and finance companies. The indirect targets are just as important: law firms, consultancies, advisory bodies and conference organisers that hold the same sensitive documents with weaker defences.

Proofpoint also saw individuals targeted repeatedly, sometimes at two different organisational addresses in the same message, which shows the operators had already linked a person's identities. If you work with Gulf government or investment clients, assume your personal email, phone number and messaging apps are in scope too.

## How to detect TA393 activity

Proofpoint does not publish MITRE ATT&CK mappings. Based on its description, the activity maps to these techniques (this mapping is ours, not Proofpoint's):

| Behaviour | ATT&CK technique |
|---|---|
| Registering look-alike sender and phishing domains | T1583.001 Acquire Infrastructure: Domains |
| Freemail personas and fake newsletters | T1585.002 Establish Accounts: Email Accounts |
| Links sent after rapport is built | T1566.002 Phishing: Spearphishing Link |
| EvilGinx relay of Microsoft login and MFA | T1557 Adversary-in-the-Middle |
| Session theft through the relay | T1539 Steal Web Session Cookie |

### Indicators and rules Proofpoint published

- **Emerging Threats rules:** 2066266 (ET PHISHING TA393 Phishing Redirect), 2865359 and 2865360 (ETPRO TA393 Redirect Activity).
- **27 actor domains and one sender address**, first seen between November 2025 and September 2026. Examples: `idstatus[.]co`, `defaultsync[.]cloud`, `digitaleid[.]ae`, `web-signal[.]org`, `mfadata[.]cc`, `oauthsync[.]link`. Take the full list from the Proofpoint report linked below rather than from this summary.

### Behaviours to hunt for

1. **Sign-in logs:** Entra ID sign-ins that succeed from unfamiliar hosting infrastructure minutes after a user opened an external email link, especially when the session token is reused from a different location.
2. **Mail flow:** external threads that open with link-free small talk and gain a document or meeting link days later; subjects starting with "Re:" where no earlier message exists.
3. **URL telemetry:** clicks on trusted government or file-sharing domains that redirect onward to newly registered domains.
4. **Mobile:** unexpected Signal linked devices, and SMS messages about device authentication that lead to Apple sign-in pages outside apple.com.

Our guides to [DOM mirroring phishing and the DOMDIFFER AiTM kit](/experimental/dom-mirroring-phishing-domdiffer-aitm/) and [the Hostile Harbor Microsoft 365 takeover kit](/experimental/hostile-harbor-phishing-kit-microsoft-365-takeover/) cover AiTM detection in Entra ID in more depth.

## How to defend against TA393: priorities

1. **Move high-value staff to phishing-resistant MFA.** FIDO2 security keys or passkeys are bound to the real domain, so an EvilGinx relay cannot complete the login. Push, SMS and app codes can all be relayed.
2. **Enforce token protection and compliant-device rules** for executives and investment staff, so a stolen session cookie cannot be replayed from an attacker's machine.
3. **Block the published indicators** and deploy the three Emerging Threats rules at the network edge and in secure email gateways.
4. **Extend protection to advisers.** Require law firms and consultancies on sensitive deals to use phishing-resistant MFA, and include them in threat briefings.
5. **Brief targets on the pattern, not the payload.** Staff should know that a friendly, link-free email from a conference organiser or journalist can be step one, and that a link arriving days later in the same thread deserves a call to verify.
6. **Lock down messaging apps.** Tell staff to check Signal's linked devices regularly and never scan a pairing QR code sent by someone else.
7. **Fix your own open redirects.** TA393 abused one on a national identity platform; any trusted government or corporate site with an open redirect can become someone else's lure.

For a related identity takeover technique that also abuses legitimate Microsoft flows, see our analysis of [device code phishing and rogue Entra devices](/experimental/device-code-phishing-rogue-entra-devices-305-tenants/).

## What is still unknown about TA393?

- **The clients.** Proofpoint does not know, or does not say, who is paying for the operation.
- **The country.** No attribution is made, and the timing and language clues point in different directions.
- **The Bitter question.** Lookout says moderate-confidence Bitter; Proofpoint says distinct from Bitter. Until one side publishes more infrastructure detail, both labels will appear in coverage.
- **Success rate.** The report does not say how many accounts were actually compromised.
- **The pause.** Activity dropped to near zero from March to May 2026 and resumed on 17 June 2026, the day the US-Iran memorandum of understanding was signed. Proofpoint calls this consistent with an operation that follows the conflict but says it cannot establish a causal link.

## The bottom line

TA393 shows that a capable espionage operation does not need zero-days or malware: it needs research, patience and an off-the-shelf AiTM kit. The defence that actually breaks its chain is phishing-resistant MFA for the people who hold policy and investment secrets, and for the advisers who share them.

## Sources

- [Proofpoint: Killing Me Softly: TA393 Hackers-for-Hire Cultivate Gulf Targets for Credential Phishing (16 December 2026)](https://www.proofpoint.com/us/blog/threat-insight/killing-me-softly-ta393-hackers-hire-cultivate-gulf-targets-credential-phishing)
- [The Hacker News: Suspected Hack-for-Hire Group Targets Gulf Strategic Sectors With Targeted Credential Phishing (17 December 2026)](https://thehackernews.com/2026/12/suspected-hack-for-hire-group-targets.html)
- [Lookout: Beyond BITTER: MENA Civil Society Targeted in Hack-For-Hire Operation Linked to BITTER APT (8 April 2026)](https://security.lookout.com/threat-intelligence/article/bitter-hack-for-hire)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
