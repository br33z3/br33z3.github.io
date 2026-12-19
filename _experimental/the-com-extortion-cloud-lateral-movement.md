---
title: "The Com Extortion: From a Silver Ticket to SharePoint"
short_title: "The Com Extortion"
description: "The Com extortion crews now move through cloud identities: Unit 42 shows a Silver Ticket, rogue MFA and an admin role grant used to read an executive's files."
date: 2026-12-19
order: 511
image: /assets/images/experimental/the-com-extortion-cloud-lateral-movement.png
image_alt: "The Com extortion attack path from phishing to stolen SharePoint and OneDrive files"
tags: [The Com, The Com extortion, Unit 42, BlackFile, Helix, cloud lateral movement, Microsoft 365 security]
tldr:
  - "On 18 December 2026 Palo Alto Networks Unit 42 published a report on six Com-affiliated extortion clusters that hijack enterprise identities and move laterally through cloud services instead of through hosts."
  - "In one case, attributed with moderate confidence to CL-CRI-1116 (BlackFile, now Redact), attackers combined stolen OAuth tokens, a Kerberos Silver Ticket and a SharePoint admin role grant to read an executive's private files."
  - "In a second case, attributed with high confidence to CL-CRI-1192 (Helix), a malicious Chromium extension harvested session tokens at a North American healthcare organisation and spread to a second workstation through Microsoft Edge."
  - "Unit 42's detection advice is about context: flag sign-ins from VPNs and proxies, new MFA methods from unseen networks, and scripted bulk reads of SharePoint and OneDrive."
faq:
  - q: "What is The Com in cybersecurity?"
    a: "Unit 42 describes The Com as a loosely organised online community whose members commit cybercrime, including social engineering and extortion. Several extortion brands and clusters tracked in 2026 are assessed by Unit 42 to be affiliated with it."
  - q: "Which groups are part of The Com extortion activity in the December 2026 Unit 42 report?"
    a: "Unit 42 tracks six clusters: CL-CRI-1116 (BlackFile/Redact), CL-CRI-1147 (Pink), CL-CRI-1192 (Helix), CL-CRI-1182 (Falcon), CL-CRI-1264 (Vortex) and CL-CRI-1274 (Cinder). Google tracks some of the same activity as UNC6671."
  - q: "How does The Com move laterally in the cloud?"
    a: "Instead of hopping between servers, the attackers use stolen sessions and valid accounts to call cloud admin functions. In one case they gave a second identity Site Collection Administrator rights over an executive's OneDrive and SharePoint, then read the files with a Python script."
  - q: "Does The Com deploy ransomware?"
    a: "Not in the operations Unit 42 describes. The clusters steal data and extort the victim without encrypting anything, which Unit 42 says avoids the detection risk of deploying ransomware. Demands routinely reach into the millions."
  - q: "What is a Kerberos Silver Ticket attack?"
    a: "A Silver Ticket is a forged Kerberos service ticket made with a stolen computer or service account key. It lets an attacker access that one service as any user without contacting the domain controller. Unit 42 lists it as MITRE ATT&CK T1558.002."
  - q: "How do you detect The Com identity attacks in Microsoft 365?"
    a: "Unit 42 recommends enriching sign-in logs with IP intelligence to flag VPNs, residential proxies and hosting providers, alerting on MFA methods registered from new countries or ASNs, and flagging scripted clients such as python-requests reading large volumes of SharePoint or OneDrive files."
  - q: "Is BlackFile the same as Redact?"
    a: "Unit 42 labels the cluster CL-CRI-1116 as BlackFile/Redact. Google reported that the BlackFile brand announced its retirement in May 2026 and that a group calling itself Redact claimed in June 2026 to have split from it, while related activity continued."
---

The attackers in these intrusions never touched the executive's laptop. They gave a second, hijacked account administrator rights over the executive's OneDrive and SharePoint and read the files straight from the cloud.

In short: The Com extortion operations described by Palo Alto Networks Unit 42 on 18 December 2026 are data-theft campaigns by six criminal clusters linked to The Com, an online cybercrime community, that steal enterprise identities and then move laterally through Microsoft 365 and Active Directory using valid accounts, forged Kerberos tickets and admin role changes. They do not encrypt anything; they steal data and demand payment.

The report was first published on 18 December 2026 by Unit 42 under the title "The Com's Identity-Centric Extortion Operations Are Using Cloud-Enabled Lateral Movement". It follows Unit 42's 20 November report on the same ecosystem's phone-based attacks, which we covered in [Com vishing attacks: 7 groups, one fake IT help desk call](/experimental/com-vishing-attacks-bling-libra-unit-42/). This new report is about what happens after the call: how the access spreads.

* TOC
{:toc}

## What is The Com?

The Com is, in Unit 42's words, a loosely organised online community whose members engage in cybercrime and other illicit activity, including social engineering and extortion. It is not one company-like gang with a single leader. It is an ecosystem from which several extortion brands have emerged.

Unit 42 writes that it tracked a surge in identity-centric extortion across six Com-affiliated clusters throughout 2026, and states the link plainly: "We assess that these clusters are affiliated with The Com." The clusters are tracked separately because their infrastructure, tooling and operating patterns differ, even though their tradecraft and targets overlap.

### The six Com clusters Unit 42 tracks

| Unit 42 cluster | Name used | Case in this report |
|---|---|---|
| CL-CRI-1116 | BlackFile / Redact | Case 1 (moderate confidence) |
| CL-CRI-1147 | Pink | None |
| CL-CRI-1192 | Helix | Case 2 (high confidence) |
| CL-CRI-1182 | Falcon | None |
| CL-CRI-1264 | Vortex | None |
| CL-CRI-1274 | Cinder | None |

Unit 42 says Com-affiliated activity evolved from the original CL-CRI-1116 cluster into multiple offshoots across 2026, borrowing help desk social engineering and data extortion tactics from groups such as Bling Libra. It also notes that Google Threat Intelligence Group tracks some of the activity as UNC6671.

<figure>
  <img src="/assets/images/experimental/the-com-extortion-cloud-lateral-movement-key-numbers.svg" alt="Four figures: six Com clusters, nine ATT&amp;CK techniques, 89% and 65% identity-related IR cases" width="1200" height="675" loading="lazy">
  <figcaption>Six clusters and nine ATT&amp;CK techniques, set against Unit 42's finding that identity played a role in 89% of its 2025 cases. Data: Unit 42.</figcaption>
</figure>

## Why The Com extortion matters now

Identity is where these intrusions start and where they spread. Unit 42 cites its own earlier finding that identity weaknesses played a role in 89% of its 2025 incident response cases, and that 65% involved identity-based initial access.

The December report adds the next step. Earlier coverage focused on how the callers get in: a fake IT help desk call, a phishing page and a stolen MFA approval. This report shows the attackers using the resulting identities to expand access across Active Directory and cloud services, which Unit 42 summarises as identity itself becoming "the primary mechanism for expanding access".

### Who is being targeted?

Unit 42 lists financial services, healthcare, high technology, manufacturing, and professional and legal services as sectors hit in 2026. The two case studies are a multinational infrastructure services organisation and a North American healthcare organisation. Unit 42 does not name either victim.

### Why no ransomware?

Unit 42 says some attackers, The Com among them, run extortion-only operations to make money from stolen data without the extra detection risk of deploying ransomware. Ransom demands routinely reach into the millions, according to the report.

## Case 1: BlackFile and the Silver Ticket path to SharePoint

The first case study is attributed with moderate confidence to CL-CRI-1116, the cluster Unit 42 labels BlackFile/Redact. The intrusion took place in early 2026 and ran over several weeks. The goal was the victim's primary cloud content repository.

### Initial access: passkey phishing and stolen tokens

The attackers sent passkey-themed phishing lures that led to adversary-in-the-middle (AiTM) proxies. An AiTM proxy is a phishing site that sits between the victim and the real login page and relays everything, so it captures the session token issued after MFA succeeds. With those OAuth tokens, the attackers skipped the login screen and MFA entirely and took over several accounts, including an executive's (User 1 in the report).

### The on-premises path: Silver Ticket and Overpass-the-Hash

About three weeks after the token theft, the attackers forged a Kerberos Silver Ticket. A Silver Ticket is a fake Kerberos service ticket built from a stolen computer or service account key, which grants access to that service as any user. Unit 42 says the attackers added administrator SIDs to the ticket, targeted a workstation assigned to an outside contractor, impersonated that contractor (User 2) and used the ticket to unlock Active Directory accounts.

About a week later they ran Overpass-the-Hash against a primary domain controller. Overpass-the-Hash means requesting a full Kerberos ticket-granting ticket using only an account's NTLM password hash, so the plaintext password is never needed. Two weeks after that, they sent internal spearphishing emails from the executive's compromised mailbox.

<figure>
  <img src="/assets/images/experimental/the-com-extortion-cloud-lateral-movement-timeline.svg" alt="Timeline of the BlackFile intrusion from token theft to internal spearphishing over several weeks" width="1200" height="675" loading="lazy">
  <figcaption>The on-premises steps came weeks apart while the cloud abuse ran in parallel. Intervals are approximate. Data: Unit 42.</figcaption>
</figure>

### The cloud path: admin APIs, rogue MFA and a role grant

At the same time, the attackers used the contractor's valid cloud credentials to call Microsoft 365 administrative APIs. They automated the calls with python-requests and routed them through remote infrastructure and a proxy. Through that proxy they registered attacker-controlled Microsoft Authenticator devices, giving themselves a durable second factor.

Then came the step that defines the report. The attackers assigned Site Collection Administrator rights over the executive's OneDrive and SharePoint content to the contractor's synced identity. A Site Collection Administrator has full control over every file in a SharePoint site or OneDrive, regardless of the owner's sharing settings. That let the attackers read the executive's private files without ever touching the executive's endpoint. Unit 42 stresses this was abuse of native admin features, not a platform vulnerability.

### Exfiltration that looked routine

A python-requests script then read a large amount of one user's SharePoint and OneDrive content. Each individual FileAccessed event looked normal. What stood out was the volume and the scripted client.

<figure>
  <img src="/assets/images/experimental/the-com-extortion-cloud-lateral-movement-blackfile-attack-chain.svg" alt="Seven-stage BlackFile attack chain from passkey phishing to scripted OneDrive exfiltration" width="1200" height="675" loading="lazy">
  <figcaption>No malware was needed on the executive's machine: tokens, Kerberos forgery and one admin role did the work. Data: Unit 42.</figcaption>
</figure>

## Case 2: Helix and the malicious browser extension

The second case is attributed with high confidence to CL-CRI-1192 (Helix). It hit a North American healthcare organisation in mid-2026 and shows a different route from endpoint to cloud.

### How the Helix intrusion unfolded

The attackers first reached User A's workstation (Endpoint A) through a maliciously configured remote monitoring and management (RMM) tool. RMM tools are the legitimate remote administration agents IT teams use, which makes them useful cover. Through it they sideloaded a Chromium extension that harvested enterprise credentials, cookies and session tokens.

Several days later they moved to a second workstation (Endpoint B) with User A's credentials over Kerberos, in a session consistent with RDP. About 11 minutes after that logon, Microsoft Edge wrote a ZIP file containing the extension to the Downloads folder. Edge had launched from its per-user setup process during Windows Active Setup, the mechanism Windows uses to run per-user configuration at first logon. Unit 42 saw no RMM, SMB, RPC or admin share activity on Endpoint B.

Telemetry then showed Explorer opening the archive, an outbound HTTPS connection to the domain itkeyhelp[.]com, and about 10 seconds later an alert that msedge.exe had loaded the extension. Later the same day, hijacked cloud session tokens were used against the organisation's Microsoft 365 tenant from commercial VPN addresses in the United States and Canada.

<figure>
  <img src="/assets/images/experimental/the-com-extortion-cloud-lateral-movement-helix-extension-chain.svg" alt="Six-step Helix intrusion from an RMM foothold to Microsoft 365 sign-ins from VPNs" width="1200" height="675" loading="lazy">
  <figcaption>The extension, not the RMM tool, carried the attack from one workstation to the next and then to the cloud. Data: Unit 42.</figcaption>
</figure>

### Why the extension matters

The extension is the bridge. It turns a single compromised browser into a stream of session tokens that work in the cloud, and the spread to Endpoint B used nothing a classic lateral movement rule looks for. Our earlier Com coverage described a fake 'Google Chrome' extension in the vishing phase; this case shows the same idea used for lateral movement.

## Which MITRE ATT&CK techniques does Unit 42 list?

Unit 42 publishes nine technique IDs for this activity. They are useful as a checklist for detection coverage.

| ATT&CK ID | Technique | Where it appears |
|---|---|---|
| T1078 / T1078.004 | Valid Accounts / Cloud Accounts | Both cases |
| T1550.001 | Application Access Token | Stolen OAuth tokens |
| T1550.004 | Web Session Cookie | Session hijack, extension theft |
| T1558.002 | Silver Ticket | Case 1, forged ticket |
| T1550.002 | Pass the Hash (Overpass-the-Hash) | Case 1, domain controller |
| T1534 | Internal Spearphishing | Case 1, executive mailbox |
| T1556.006 | Multi-Factor Authentication | Rogue Authenticator devices |
| T1098.003 | Additional Cloud Roles | Site Collection Administrator grant |

The published indicators are short: three IP addresses from the BlackFile case, the user agent python-requests/2.28.1 and one Helix C2 domain. See the [Unit 42 report](https://unit42.paloaltonetworks.com/identity-extortion-cloud-lateral-movement/) for the full list.

## How do you detect The Com in your environment?

Unit 42's core point is that no single event is suspicious on its own. A sign-in, a file read or an MFA change becomes suspicious when compared with that identity's history, the rest of the tenant and the network it came from.

### Sign-in logs

Unit 42 notes that "the attackers never signed in from their own network". They used commercial VPNs, residential proxies and rented servers. Enrich Entra ID sign-in logs with IP intelligence that labels VPN, residential proxy and hosting provider addresses, and flag successful sign-ins from anonymising services rarely seen in your tenant. Baseline countries, ASNs and user agents per user, and flag automated HTTP clients where the user normally uses a browser.

### MFA registration events

Alert when an MFA method is registered from a country, ASN or user agent new to the user or the organisation. Unit 42 also suggests flagging any additional method added within 30 days of an existing one, and treating one IP that registers MFA for two unrelated employees as a strong signal.

### SharePoint and OneDrive audit logs

Watch the unified audit log for spikes in file access against each user's baseline, especially from scripted clients or on files the account has never opened. Google's August report on the same ecosystem makes a matching point: treat FileAccessed like FileDownloaded when the client is python-requests, PowerShell or a Go HTTP client.

### Role and admin changes

Alert on Site Collection Administrator grants and other cloud role assignments, particularly when the assignee is a contractor or synced account with no history of SharePoint administration.

### Endpoint and Active Directory

For the Helix pattern, alert on browsers loading unapproved extensions, ZIP files containing extensions written by the browser itself, and RMM tools that are not on your approved list. For the BlackFile pattern, hunt for Kerberos service tickets with anomalous PAC contents and ticket-granting ticket requests that use RC4 or NTLM-derived keys from unexpected hosts.

## How to defend against The Com: prioritised steps

1. **Move to phishing-resistant MFA.** AiTM proxies defeat push and code-based MFA. Google's UNC6671 report recommends FIDO2 keys, passkeys or platform authenticators across every identity provider.
2. **Bind and shorten sessions.** Use token protection, Continuous Access Evaluation and device-bound sessions where available, so a stolen token fails from a new device or network. Unit 42 recommends controls that detect and stop token reuse.
3. **Restrict sign-ins to managed devices and trusted networks.** Conditional access that requires a compliant device blocks most of the VPN-originated sign-ins described in both reports.
4. **Enforce browser extension allowlists.** Unit 42 names this directly. Block unapproved extension installs through policy for Chrome and Edge.
5. **Lock down MFA registration.** Require a trusted location or an existing strong factor to register a new method, and alert on every registration.
6. **Monitor admin role grants in Microsoft 365.** Review who can assign Site Collection Administrator and alert on every grant.
7. **Harden Kerberos.** Rotate computer and service account keys, disable RC4 where possible and watch domain controllers for Overpass-the-Hash patterns.
8. **Approve RMM tools explicitly.** Block any remote management agent your IT team did not deploy.

For a related identity attack that abuses device registration in Entra ID, see [device code phishing and rogue Entra devices across 305 tenants](/experimental/device-code-phishing-rogue-entra-devices-305-tenants/).

## How this compares with earlier Com reports

The December report is the third major public look at this ecosystem in 2026. Each one covers a different stage.

| Report | Date | Focus | Key detail |
|---|---|---|---|
| Google GTIG on UNC6671 | 7 August 2026 | Vishing and extortion brands | 18 BlackFile wallets received 141.65 BTC (about 10.69 million dollars) from 7 January to 12 May 2026 |
| Unit 42 'Dialing for Data' | 20 November 2026 | Help desk calls, AiTM, MFA enrolment | Seven actors and clusters, including Bling Libra |
| Unit 42 cloud lateral movement | 18 December 2026 | Spread after initial access | Silver Ticket, admin role grant, malicious extension |

Google's report assesses that a common group of actors is likely behind the BlackFile, Redact, Pink, Helix and Falcon brands, while noting that splintered affiliates or shared phishing-as-a-service infrastructure are also plausible. It reports typical demands from 1 million to more than 3 million dollars, often negotiated down by 50 to 75 percent. Google also says the BlackFile brand announced its retirement in May 2026, and that Redact claimed in a June 2026 post to have split from it.

Unit 42 tracks Pink, Helix and Falcon as separate clusters but ties all six to The Com. The two vendors therefore agree on the shared tradecraft and differ mainly in how they divide the actors.

For another extortion crew that pairs vishing with a leak site, see our piece on the [Inception leak site and ShinyHunters-style vishing](/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing/).

## Is this new? What it is not

This is not a new vulnerability. Every step in Case 1 uses documented Microsoft features or decades-old Kerberos weaknesses, and Unit 42 explicitly says the SharePoint step was misuse of native admin features.

It is also not proof that every Com cluster uses Silver Tickets. Only one case shows on-premises Kerberos abuse, and it is attributed with moderate, not high, confidence. What is new is the documented combination: identity theft in the cloud feeding attacks on Active Directory and back again, with lateral movement that never crosses a network share.

## Open questions

- **The numbers behind Figure 1.** Unit 42's "by the numbers" graphic is an image, and its figures are not repeated in the text, so we have not reported them.
- **The compliance search.** The indicator list mentions an attacker IP used in a compliance search targeting the executive, but the report does not say what was searched for or found.
- **"Malicious apps".** The indicators describe one proxy as used to register malicious apps and modify MFA; the body describes only Authenticator device registration. Whether OAuth applications were registered is unclear.
- **Case 2 outcome.** Unit 42 describes the hijacked tokens being used against the Microsoft 365 tenant but does not detail what data, if any, was taken.
- **How the Silver Ticket key was stolen.** The report does not say how the attackers obtained the computer account key used to forge the ticket.
- **One group or many.** Unit 42 and Google both see heavy overlap between brands but stop short of saying they are a single operation.

## The bottom line

The Com extortion crews no longer need to reach a file server to steal from it. With a stolen session, one rogue MFA device and one admin role grant, they read an executive's files straight from OneDrive. Defend the identity layer like the perimeter it has become: phishing-resistant MFA, bound sessions, extension allowlists and alerts on every MFA registration and role grant.

## Sources

- [Unit 42: The Com's Identity-Centric Extortion Operations Are Using Cloud-Enabled Lateral Movement (18 December 2026)](https://unit42.paloaltonetworks.com/identity-extortion-cloud-lateral-movement/)
- [Unit 42: Dialing for Data: Inside the Com's High-Profile Heists](https://unit42.paloaltonetworks.com/com-affiliate-vishing-attacks/)
- [Unit 42 timely threat intel: Vishing Campaigns Lead to Data Theft and Extortion (March 2026)](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-03-12-Vishing-Campaigns-Lead-to-Data-Theft-and-Extortion.txt)
- [Google Threat Intelligence Group: UNC6671 Rebrands: Multi-Brand Vishing Extortion (7 August 2026)](https://cloud.google.com/blog/topics/threat-intelligence/unc6671-targets-financial-services-and-enterprise-cloud-environments)
- [Brandefense: How Six Com Clusters Hijack OAuth Tokens and Browser Extensions for Cloud Extortion (19 December 2026)](https://brandefense.io/security-news/the-com-identity-extortion-oauth-cloud-lateral-movement/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
