---
title: "Hostile Harbor Phishing Kit: 18 Seconds to Own an Account"
short_title: "Hostile Harbor Kit"
description: "Hostile Harbor phishing kit: Huntress tied it to 2,890 Microsoft 365 logins at 265 firms. It adds its own authenticator in 18 seconds, so a reset fails."
date: 2026-12-16
order: 432
image: /assets/images/experimental/hostile-harbor-phishing-kit-microsoft-365-takeover.png
image_alt: "Hostile Harbor phishing kit summary card: 2,890 Microsoft 365 logins, rogue authenticator in 18 seconds"
tags: [Hostile Harbor phishing kit, AitM phishing, Microsoft 365 security, MFA, RedLogin, account takeover, Huntress]
tldr:
  - "Hostile Harbor is Huntress's name for an adversary-in-the-middle phishing kit aimed at Microsoft 365. Huntress published its research on 14 December 2026 and ties the kit to more than 2,890 successful logins across 286 identities in 265 partner organisations."
  - "The kit relays the victim's password and MFA approval to Microsoft, then a script registers its own code-only authenticator, named NO_DEVICE, as fast as 18 seconds after the first sign-in."
  - "Because the attacker now owns a second factor, Huntress warns that resetting the password is not enough. Revoke sessions, delete unknown authentication methods, reset the password and remove hidden inbox rules."
  - "Huntress assesses Hostile Harbor as a new or customised version of RedLogin, a kit Push Security profiled in August 2026, but tracks it separately because of new tradecraft."
faq:
  - q: "What is the Hostile Harbor phishing kit?"
    a: "Hostile Harbor is an adversary-in-the-middle phishing kit that targets Microsoft 365 accounts. Huntress named it on 14 December 2026. It relays the victim's password and MFA approval to Microsoft and then automatically registers an attacker-controlled authenticator on the account."
  - q: "How many accounts has Hostile Harbor compromised?"
    a: "Huntress ties the kit to more than 2,890 successful logins across 286 identities in 265 of its partner organisations. These are Huntress's own observations, so the real total across all Microsoft 365 tenants is unknown."
  - q: "Does MFA stop Hostile Harbor?"
    a: "Push-notification and code-based MFA do not, because the kit relays the prompt to the victim and the victim approves it. Huntress says phishing-resistant MFA, such as passkeys or FIDO2 security keys, stops the relay."
  - q: "Why is resetting the password not enough after a Hostile Harbor compromise?"
    a: "The kit adds its own authenticator, usually named NO_DEVICE, to the victim's account. That second factor survives a password reset, so you must also revoke sessions and delete every authentication method the user does not recognise."
  - q: "What is NO_DEVICE in Microsoft Entra sign-in logs?"
    a: "In Huntress's cases, NO_DEVICE is the name of the software OATH authenticator the kit registers on a compromised account. Huntress describes it as a code-only method with no phone behind it."
  - q: "Is Hostile Harbor the same as RedLogin?"
    a: "Not exactly. Huntress assesses that Hostile Harbor is a new variant or customised version of RedLogin and found shared infrastructure, including the manlivep.org server, but tracks it under a new name because its tradecraft changed."
  - q: "How do I detect Hostile Harbor in my tenant?"
    a: "Look for a new authentication method registered within seconds or minutes of a sign-in, an authenticator named NO_DEVICE, sign-ins to My Sign-Ins and Account Controls right after a new login, and inbox rules named with dots."
  - q: "Who is behind the Hostile Harbor phishing kit?"
    a: "Huntress has not named an operator. It links the kit to RedLogin through infrastructure overlaps only, and says the residential proxy service used for relaying may be separate from the kit itself."
---

A password reset is the first thing most teams do after a phished Microsoft 365 account, and against this kit it does nothing. Within as little as 18 seconds of a victim approving an MFA prompt, the Hostile Harbor phishing kit has already added its own authenticator to the account.

In short: Hostile Harbor is an adversary-in-the-middle phishing kit for Microsoft 365, named by the security company Huntress in research published on 14 December 2026. Huntress ties it to more than 2,890 successful logins across 286 identities in 265 organisations. It relays the victim's password and MFA approval, then a script registers a code-only authenticator called NO_DEVICE so the attacker keeps access after a password reset. TechRadar and BleepingComputer covered the research on 15 December.

* TOC
{:toc}

## What is the Hostile Harbor phishing kit?

Hostile Harbor is Huntress's name for a fast-changing phishing kit that steals Microsoft 365 accounts by sitting between the victim and Microsoft's real sign-in service. The research was written by Andrea Hatcher and Grant Wilsey of Huntress and published on 14 December 2026.

An adversary-in-the-middle (AitM) kit is a phishing page that passes everything the victim types to the genuine service in real time, so the attacker receives a valid, MFA-approved session. Many kits stop at stealing that session cookie. Huntress's point is that Hostile Harbor goes further. In its words, the kit "launches a scripted account takeover", as quoted by TechRadar.

That script adds a new multi-factor authentication method that the attacker controls. Huntress puts the consequence plainly: "Resetting the password is not enough."

<figure>
  <img src="/assets/images/experimental/hostile-harbor-phishing-kit-microsoft-365-takeover-key-figures.svg" alt="Four figures: 2,890 kit logins, 286 identities, 265 organisations and 18 seconds to a rogue authenticator" width="1200" height="675" loading="lazy">
  <figcaption>Huntress counts thousands of successful logins, and the fastest rogue authenticator appeared 18 seconds after the first kit sign-in. Data: Huntress.</figcaption>
</figure>

### Why it matters now

The figures come from one vendor's customer base, yet they are large. Huntress ties the kit to more than 2,890 successful logins, 286 identities and 265 partner organisations. Between 15 and 23 November 2026, one attacker IP address alone hosted more than 800 successful logins across more than 90 organisations, according to Huntress and TechRadar.

Google Trends shows the search term "hostile harbor phishing" rising from nothing to its peak in the two days after publication, so admins are already looking for answers.

## Who found Hostile Harbor, and when?

Huntress's identity threat detection team found it. Huntress says it first captured the kit in September 2026, although the kit's main server shows up in its detections as early as February 2026. The public name and write-up date from 14 December 2026.

A spike in identity threat reports on 23 November drew the company's security operations centre to one hosting address. That address was the Hostinger IPv6 host 2a02:4780:75:359a::1, which the campaign had moved to after using a Namecheap server, 159.198.75[.]197, until mid-November.

<figure>
  <img src="/assets/images/experimental/hostile-harbor-phishing-kit-microsoft-365-takeover-timeline.svg" alt="Timeline from the RedLogin profile in August 2026 to Huntress naming Hostile Harbor on 14 December" width="1200" height="675" loading="lazy">
  <figcaption>The kit was active for months before it had a public name. Data: Huntress, Push Security, TechRadar.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| Feb 2026 | Main kit server first appears in Huntress detections | Huntress |
| 22 Aug 2026 | Push Security first publishes its RedLogin profile | Push Security |
| Sep 2026 | Huntress first captures the kit | Huntress |
| 15-23 Nov 2026 | One IP hosts 800+ logins across 90+ organisations | Huntress via TechRadar |
| 2 Dec 2026 | Replay page moves from manlivep[.]org to deck-luck[.]com overnight | Huntress |
| 14 Dec 2026 | Huntress publishes and names Hostile Harbor | Huntress |
| 15 Dec 2026 | TechRadar and BleepingComputer report it | TechRadar, BleepingComputer |

## How does the Hostile Harbor attack work?

The attack runs in seven stages. Huntress analysed 256 incidents in detail, and 206 of them followed the full takeover path described here, as TechRadar also reports.

<figure>
  <img src="/assets/images/experimental/hostile-harbor-phishing-kit-microsoft-365-takeover-attack-chain.svg" alt="Seven-stage Hostile Harbor attack chain from trusted-sender lure to hidden inbox rules" width="1200" height="675" loading="lazy">
  <figcaption>The human part ends at stage five; everything after the MFA approval is scripted. Data: Huntress.</figcaption>
</figure>

### Stage 1: a lure from someone you know

Most lures arrive from business contacts whose mailboxes were already compromised. Themes include employee handbook updates, e-signature requests, invoices and shared files. Huntress lists SendGrid as the most common first hop, with others including Google Apps Script, Smartsheet, OneDrive and Oracle Cloud.

### Stage 2: a bounce through Microsoft itself

This is the clever part. The link often points at a genuine Microsoft sign-in address carrying the ID of a lure application. A lure application is a free multitenant app registration in a tenant the operator controls. It asks for no permissions and shows no consent screen.

The silent sign-in fails, and Microsoft then redirects the browser to the app's registered redirect address, which is on operator-controlled infrastructure. To an email filter or a wary user, the first hop is login.microsoftonline.com. Huntress counted 11 lure apps tied to incidents, each used for up to about two weeks, and says Microsoft disabled at least one during the investigation.

### Stage 3: a sign-in page that hides from analysts

The landing pages sit on random subdomains of disposable domains behind Cloudflare. Huntress says visitors from data centres see a fake 404 or an error, while residential visitors get a Turnstile check. The page also runs anti-analysis checks, such as detecting developer tools, before it shows a faithful copy of the Microsoft sign-in page.

### Stage 4 and 5: password and MFA relay

The kit sends the password to Microsoft through a residential proxy located, where possible, in the victim's city. This is meant to make the sign-in look normal to location-based Conditional Access rules. If MFA is on, the kit shows the victim the real prompt and passes the approval back. "MFA is relayed, not bypassed," Huntress writes.

The resulting token goes to the kit's server, not the victim's browser.

### Stage 6: the scripted takeover

The kit opens the My Sign-Ins portal, then the Account Controls page, and registers a software authenticator named NO_DEVICE. Huntress describes it as a code-only method with no phone behind it. The fastest registration came 18 seconds after the first kit sign-in, and roughly two thirds of accounts in the sample had a new authenticator within two hours. Some accounts later received extra methods named iPhone or iPad.

### Stage 7: the mailbox becomes the next lure

Replay sessions come from separate hosting, including Hyonix virtual desktops, according to Huntress. The attacker opens Outlook on the web and creates inbox rules, often named with one to three dots, that hide mail from a chosen sender or subject. The mailbox is then used to phish the victim's contacts, which feeds stage 1 again.

<figure>
  <img src="/assets/images/experimental/hostile-harbor-phishing-kit-microsoft-365-takeover-incident-sample.svg" alt="Bar chart showing 206 of 256 analysed Hostile Harbor incidents followed the full takeover chain" width="1200" height="675" loading="lazy">
  <figcaption>About four in five incidents Huntress analysed went all the way to a rogue authenticator. Data: Huntress.</figcaption>
</figure>

## Is Hostile Harbor the same as RedLogin?

Not quite. Huntress says Hostile Harbor shares infrastructure with RedLogin, a kit documented by Push Security, but that the attack chain shows significant developments in tradecraft, so it tracks it under its own name. Huntress assesses with moderate-to-high confidence that it is a new variant or customised version of RedLogin.

Push Security first published its RedLogin profile on 22 August 2026 and updated it on 5 November. Push describes RedLogin as an MFA bypass kit aimed at Microsoft 365 that may be a resurgence of a tool first seen in 2023. Push rated the kit's ability to get past defences as high from May to September 2026 and as extreme in October.

The shared fingerprints include the command server manlivep[.]org, which Push names as RedLogin's server, the same Socket.IO event names, the same credential relay path and random ten-letter subdomains, per Huntress.

| Feature | RedLogin (Push Security) | Hostile Harbor (Huntress) |
|---|---|---|
| Target | Microsoft 365 | Microsoft 365 |
| First public profile | 22 Aug 2026 | 14 Dec 2026 |
| Technique | AitM credential relay | AitM relay plus scripted MFA registration |
| Lure entry | Email passed in the URL | Bounce through a real Microsoft sign-in with a lure app |
| Location evasion | Not described | Residential proxy in the victim's city |
| Persistence | Not described | NO_DEVICE authenticator, hidden inbox rules |
| Command server | manlivep[.]org | manlivep[.]org, then deck-luck[.]com |

The idea of abusing a sign-in flow to gain lasting access is not new either. Device code phishing reached a similar result through a different door, as covered in our breakdown of [device code phishing and 468 rogue Entra devices](/experimental/device-code-phishing-rogue-entra-devices-305-tenants/). For another AitM approach that copies the page live, see [DOM mirroring phishing and DOMDIFFER](/experimental/dom-mirroring-phishing-domdiffer-aitm/).

## Who is affected and how do you check exposure?

Any Microsoft 365 user whose MFA can be approved by tapping a prompt or typing a code is in scope. Huntress's victims are spread across 265 of its partner organisations, and the sources describe no sector focus.

To check exposure, an admin can review three things for the last few months:

- **Authentication methods**: list every software OATH token, and any method named NO_DEVICE, iPhone or iPad that was added shortly after a sign-in from an unfamiliar address.
- **Inbox rules**: search for rules named ".", ".." or "..." and rules that move or delete mail from one outside domain.
- **App registrations and sign-ins**: check sign-in logs for the indicators below and for redirects through unknown multitenant apps.

## How do you detect Hostile Harbor?

Detection works best on the takeover step, because the relay itself looks like a real sign-in. Huntress's research points to these signals in Microsoft Entra ID and Exchange Online logs.

### Sign-in and audit signals

- A sign-in to the My Sign-Ins app, followed seconds later by Account Controls V2, right after a new interactive login.
- A new software OATH method registered within seconds or minutes of that login. Huntress records NO_DEVICE as type 2, SoftwareTokenActivated.
- Failed silent sign-ins with error codes AADSTS7000229 or AADSTS50058 tied to an unfamiliar app ID, which match the Microsoft bounce stage.
- MFA failures 50074, 500121 or 50203 after a pending prompt of a few minutes.
- A residential IP in the user's own city for the first sign-in, followed quickly by data centre IPs for office.com and Outlook on the web.

### Mailbox signals

- New inbox rules with dot-only names, or rules that hide a single sender or subject.
- A burst of outbound mail to the user's contacts with handbook, invoice or e-signature themes.

### Indicators and ATT&CK techniques

Huntress publishes domains and IPs including manlivep[.]org, deck-luck[.]com, marutizeolite[.]com, 159.198.75[.]197, 2a02:4780:75:359a::1 and 128.254.195[.]93. The infrastructure rotates, so use the [Huntress report](https://www.huntress.com/blog/hostile-harbor-phishing-kit) for the full list rather than relying on these.

Huntress maps the activity to MITRE ATT&CK techniques including T1566.002 (spearphishing link), T1557 (adversary-in-the-middle), T1078.004 (valid cloud accounts), T1098.005 (device registration) and T1564.008 (email hiding rules).

## How do you stop Hostile Harbor? Mitigation steps

Huntress's core advice is short: phishing-resistant MFA stops the relay. Here is a prioritised list.

1. **Move to phishing-resistant MFA.** Passkeys and FIDO2 security keys are bound to the real Microsoft domain, so a relay page cannot use them. Start with admins and finance staff.
2. **Restrict who can register security info.** Use Conditional Access to require a trusted location or compliant device for registering new authentication methods, so a token from a phishing server cannot add NO_DEVICE.
3. **Alert on new authentication methods.** Any method added within minutes of a risky sign-in should page someone.
4. **Respond in the right order after a compromise.** Revoke all sessions and refresh tokens, remove every authentication method the user does not recognise, reset the password, then check inbox rules and forwarding.
5. **Review app registrations and consent.** Look for unfamiliar multitenant apps and redirect addresses in sign-in logs. The lure apps need no consent, so the sign-in log is where they show up.
6. **Warn users about trusted-sender lures.** The email comes from a real contact, so the useful lesson is to verify unexpected handbook, invoice or signature requests by another channel.

A related trick that abuses mailbox rules after a takeover is covered in our article on [re-sent email phishing and redirect rules](/experimental/resent-email-phishing-redirect-rules/).

## What it is not: the limits of the Hostile Harbor story

Hostile Harbor is not a Microsoft vulnerability. Every step uses normal features: app redirects, MFA prompts and self-service security info. That is why patching will not end it and why configuration matters.

It also does not defeat all MFA. It relays prompts a person can approve. Huntress is explicit that phishing-resistant methods stop it.

Finally, the numbers are Huntress's own telemetry. The 2,890 logins and 265 organisations describe what one vendor saw among its partners, not the total across Microsoft 365.

## Open questions

- **Who runs it?** Huntress names no operator. The RedLogin link rests on shared infrastructure and code traits.
- **Is it sold as a service?** The sources do not say whether Hostile Harbor is rented to many crews or run by one group.
- **How separate is the proxy layer?** Huntress says the residential proxy service may be infrastructure separate from the kit itself.
- **What happens to the stolen access next?** Huntress mostly saw email activity and onward phishing. Less often it saw SharePoint access and device joins, but it does not describe data theft or ransomware tied to the kit.
- **Coverage differences.** BleepingComputer's headline uses about 2,800 accounts, while Huntress reports more than 2,890 logins across 286 identities. The difference is between logins and accounts, not a dispute.

## The bottom line

Hostile Harbor shows where Microsoft 365 phishing has gone: the attacker no longer needs to keep a stolen cookie alive when a script can add a second factor in 18 seconds. If your incident playbook for a phished account starts and ends with a password reset, it fails against this kit. Revoke sessions, delete unknown authenticators and move the people who matter most to phishing-resistant MFA.

## Sources

- [Huntress: Hostile Harbor Phishing Kit Launches a Scripted Account Takeover in Seconds](https://www.huntress.com/blog/hostile-harbor-phishing-kit)
- [TechRadar: This new phishing kit can hijack Microsoft accounts in as little as 18 seconds](https://www.techradar.com/pro/security/resetting-the-password-is-not-enough-this-new-phishing-kit-can-hijack-microsoft-accounts-in-as-little-as-18-seconds)
- [BleepingComputer: Phishing kit hijacks 2,800 Microsoft 365 accounts in automated attacks](https://www.bleepingcomputer.com/news/security/hostile-harbor-phishing-kit-hijacks-microsoft-365-accounts-in-seconds)
- [Push Security: RedLogin threat intelligence profile](https://pushsecurity.com/threat-intelligence/redlogin)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
