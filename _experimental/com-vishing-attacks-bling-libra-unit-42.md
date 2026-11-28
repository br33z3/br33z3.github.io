---
title: "Com Vishing Attacks: 7 Groups, One Fake IT Help Desk Call"
short_title: "Com Vishing Attacks"
description: "Com vishing attacks: Unit 42 tracks Bling Libra and six clusters who phone staff as IT support, steal MFA in real time and enrol their own phone within minutes."
date: 2026-11-28
order: 38
image: /assets/images/experimental/com-vishing-attacks-bling-libra-unit-42.png
image_alt: "Com vishing attacks tracked by Unit 42, where callers pose as IT support to steal Microsoft 365 data"
tags: [Com vishing, Bling Libra, ShinyHunters, Unit 42, vishing, MFA bypass, threat intelligence]
tldr:
  - "Unit 42 published 'Dialing for Data' on 20 November 2026, tying a wave of vishing, cloud data theft and extortion to Bling Libra (ShinyHunters) and six other Com-affiliated clusters."
  - "Callers pose as IT staff fixing a login problem, send the employee to a company-branded phishing subdomain, and relay the password and MFA approval to the attacker in real time."
  - "Within minutes the attackers enrol their own MFA device, then pull Microsoft 365 mail, OneDrive and SharePoint data with native cloud tools and Python scripts before extorting the victim over Teams."
  - "Healthcare overtook financial services as the top target in September 2026, and Australia jumped from under 1% to about 13% of targeted subdomains in October."
faq:
  - q: "What are Com vishing attacks?"
    a: "They are voice phishing campaigns by groups Unit 42 links to the Com cybercrime community. Unit 42 says the callers pose as IT staff, steal credentials and MFA approvals through a phishing proxy, then steal cloud data and demand payment."
  - q: "Is ShinyHunters behind these vishing attacks?"
    a: "Unit 42 lists Bling Libra, which it says is also known as ShinyHunters, as one of seven actors and clusters behind the broad activity. The other six are tracked as separate CL-CRI clusters, so not every intrusion is attributed to ShinyHunters."
  - q: "Which industries are targeted by Com vishing?"
    a: "Unit 42 names financial services, healthcare and legal services as the main targets, with construction, high technology and transportation also hit often. Healthcare overtook financial services in September 2026."
  - q: "How do attackers bypass MFA in these vishing calls?"
    a: "The victim types their password and approves the MFA prompt on an adversary-in-the-middle page that passes both to the attacker live. In one cluster, Unit 42 also saw attackers replay a Duo 'keep me signed in' session token to avoid a new MFA prompt."
  - q: "How do you stop Com vishing attacks?"
    a: "Unit 42 recommends stricter help desk identity checks, phishing-resistant MFA such as FIDO2 passkeys, browser extension allowlists, visibility into identity changes, and alerts on unusual data exports."
---

Nobody in these intrusions needed malware to get in. They needed a phone, a convincing story about a broken login, and an employee willing to approve one MFA prompt.

In short: Com vishing attacks are voice phishing campaigns in which callers from Com-affiliated groups, including Bling Libra (ShinyHunters), pose as IT support, capture a password and MFA approval through a fake company login page, and use the access to steal Microsoft 365 data for extortion. Palo Alto Networks Unit 42 described the activity in its 20 November 2026 report "Dialing for Data".

## What is the Com, and who is behind these calls?

The Com is the cybercrime community Unit 42 links these actors to, and the report attributes this wave to seven named actors and clusters. Unit 42 says it has seen persistent Com-affiliated activity since August 2026, accelerating sharply that month.

| Name | Alias | First observed (per Unit 42) |
|---|---|---|
| Bling Libra | ShinyHunters | 2019 |
| CL-CRI-1116 | Redact (formerly BlackFile) | January 2026 |
| CL-CRI-1147 | Pink | May 2026 |
| CL-CRI-1192 | Helix | June 2026 |
| CL-CRI-1182 | Falcon | Mid-2026 |
| CL-CRI-1264 | Vortex | September 2026 |
| CL-CRI-1274 | Cinder | September 2026 |

Unit 42 calls Vortex and Cinder newly uncovered and says they overlap with activity Google tracks as UNC6671. The report does not give a confidence level for the cluster-level attribution, so treat the groupings as Unit 42's working model rather than proof that one crew is behind everything.

<figure>
  <img src="/assets/images/experimental/com-vishing-attacks-bling-libra-unit-42-timeline.svg" alt="Timeline of first-observed dates for Bling Libra and six newer Com-linked clusters." width="1200" height="675" loading="lazy">
  <figcaption>Most clusters appeared in 2026, with Vortex and Cinder the newest in September.</figcaption>
</figure>

## How does a Com vishing attack work?

The attack is a phone call followed by an adversary-in-the-middle (AiTM) login page. The caller says they are from IT and are fixing an authentication issue, then sends the employee to a subdomain built for that company.

1. **The call.** The attacker impersonates internal IT support. Unit 42 notes they target both work laptops and personal phones.
2. **The fake portal.** Short-lived subdomains such as `{company}.mfaregister[.]com` sit on domains themed around SSO, passkeys and help desks. Unit 42 lists keywords like sso, mfa, passkey, enroll, helpdesk and portal, and TLDs such as .com, .claims and .report.
3. **The relay.** The page proxies the password and MFA approval to the attacker live. In one financial services case, Unit 42 telemetry captured the full sequence from credential entry to a number-match prompt.
4. **The lock-in.** The attacker enrols their own MFA device within minutes. Vortex reused one device named Pixel 10a across several accounts; Unit 42 stresses that phone model names are not standalone indicators.

Some actors share an AiTM kit Unit 42 calls Doko's Panel. Login traffic is routed through residential proxies and commercial VPNs, which makes simple geo-blocking weak.

<figure>
  <img src="/assets/images/experimental/com-vishing-attacks-bling-libra-unit-42-attack-chain.svg" alt="Four-stage flow from the IT support call through a fake portal to MFA device enrolment." width="1200" height="675" loading="lazy">
  <figcaption>The chain breaks at two points: phishing-resistant MFA stops the relay, and alerts on new devices catch the lock-in.</figcaption>
</figure>

## What happens after the attackers get in?

They mostly use the victim's own cloud tooling. Unit 42 writes that, rather than custom tools, the actors primarily relied on native cloud utilities.

| Stage | What Unit 42 observed |
|---|---|
| Persistence | Extra MFA devices, new workstation objects, temporary cloud credentials, unapproved OAuth apps, staged secondary accounts |
| Evasion | Mailbox rule and calendar changes, cleared security alert events, rotating infrastructure |
| Collection | Microsoft 365 mail, OneDrive and SharePoint via Python scripts (python-httpx, python-requests with the Microsoft Graph SDK) |
| Exfiltration | SaaS and REST APIs, SaaS-to-SaaS transfers, Rclone |
| Extortion | Teams messages and internal email pointing to a Tor negotiation site, threats of regulatory reporting |

Cinder also replayed a persistent Duo "keep me signed in" token from proxy infrastructure, skipping a fresh MFA prompt entirely. Unit 42 says the actors occasionally took tens of millions of CRM and recruiting records, and sometimes came back weeks after a failed attempt.

## The fake "Google Chrome" extension

Helix (CL-CRI-1192) added a malicious browser extension named "Google Chrome", sideloaded in Developer Mode from oskeysetup[.]com rather than the Chrome Web Store. Unit 42 assesses with moderate confidence that Helix developed it.

Per Unit 42, it logs keystrokes, steals cookies for Microsoft and Google accounts and browser storage, scans QR codes for MFA, can stream the webcam, and uses the Chrome DevTools Protocol for hidden screenshots, clipboard theft and remote navigation. Some secondary coverage describes it as a data exfiltration tool; Unit 42's own description centres on credential theft and remote control.

## Who is being targeted?

Unit 42 names financial services, healthcare and legal services as the main sectors, with construction, high technology and transportation also hit often. Vortex focused on healthcare, pharmaceutical and medical organisations.

- In August 2026, financial services was targeted about twice as often as healthcare. Healthcare took the lead in September.
- Most targets are in the US and other English-speaking countries. Australia went from under 1% of targeted subdomains in August and September to about 13% in October.
- Legal firms were threatened with publication of client agreements and casework.

This is the same identity-first pattern seen in the [1Password breach via a stolen GitHub token](/experimental/1password-breach-stolen-github-token/): the attacker never fights the perimeter, they borrow a trusted identity.

<figure>
  <img src="/assets/images/experimental/com-vishing-attacks-bling-libra-unit-42-by-the-numbers.svg" alt="Three figures: seven named actors, Australia share rising to 13 percent, and about 60 indicators." width="1200" height="675" loading="lazy">
  <figcaption>Targeting is shifting by country as well as by sector, so geography alone is a weak filter.</figcaption>
</figure>

## What should defenders do?

Unit 42's five recommendations are short; here is how to turn them into work.

- **Harden the help desk.** Require call-back to a known number or manager verification before any MFA reset or device enrolment. Tell staff in writing that IT will never ask them to approve a prompt during a call.
- **Move to phishing-resistant MFA.** FIDO2 keys and passkeys are bound to the real domain, so an AiTM proxy on mfaregister[.]com cannot relay them. Push approvals and number matching are not enough here.
- **Alert on new MFA devices.** A device registered minutes after a sign-in from a residential proxy or VPN is the clearest signal in this campaign. Also watch new OAuth consents, mailbox rules and cleared alerts.
- **Allowlist browser extensions.** Block Developer Mode sideloading through Chrome enterprise policy.
- **Watch the export path.** Flag Graph API bulk downloads with python-requests, python-httpx or Rclone user agents, and unusual SaaS-to-SaaS transfers.
- **Block lookalike domains.** Unit 42 publishes around 60 domains, IPs, extension hashes and user agents in the report. Feed them in, but expect rotation.

AI is already rewriting phishing emails, as the [TheMailer phishing kit](/experimental/themailer-ai-phishing-kit-inbox-loop/) shows. A live human voice remains harder to filter, which is why process fixes matter more than another email gateway rule.

## What the report does not say

Unit 42 gives no victim count, no ransom amounts and no ATT&CK mapping. Technique IDs you may see attached to this story come from third-party write-ups, not Unit 42. The cluster-to-UNC overlaps are also stated without a confidence level, and one secondary source even dates the report 21 November instead of 20 November.

Nothing here is new technology. Help desk impersonation and AiTM kits have existed for years. What Unit 42 documents is scale, speed and a shift toward healthcare.

## The bottom line

Com vishing attacks win with a phone call and a relayed MFA prompt, then stay quiet by using Microsoft 365's own tools. Phishing-resistant MFA and alerts on new device enrolment break the chain at its two weakest points. If your help desk can reset MFA on a caller's word, fix that first.

## Sources

- Unit 42, [Dialing for Data: Inside the Com's High-Profile Heists](https://unit42.paloaltonetworks.com/com-affiliate-vishing-attacks/), 20 November 2026
- Aviatrix Threat Research Center, [Com Affiliate Vishing and Data Extortion Campaigns 2026](https://aviatrix.ai/threat-research-center/com-affiliate-vishing-attacks-bling-libra-2026-data-theft-extortion/), 21 November 2026
- ZeroHour, [Unit 42 tracks Com-linked vishing clusters behind data theft and extortion](https://zerohour.day/story/4a16eda10cea7abaee9efb8b001ddd3db30e15e2), 20 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
