---
title: "Microsoft 365 Outage Phishing: The Real Incident ID Trick"
short_title: "M365 Outage Phishing"
description: "Microsoft 365 outage phishing reused the real incident ID EX1550543 to push fake 'held messages' alerts within hours of the 12 November Exchange outage."
date: 2026-11-30
order: 148
image: /assets/images/experimental/microsoft-365-outage-phishing-held-messages-lure.png
image_alt: "Microsoft 365 outage phishing card showing a fake held messages alert with a 24-hour deadline"
tags: [Microsoft 365 outage phishing, phishing, Exchange Online, credential theft, business email compromise, threat intelligence, Microsoft Defender]
tldr:
  - "Within hours of the 12 November 2026 Exchange Online outage, attackers sent fake Microsoft 365 service-health emails claiming four messages were held and would be deleted in 24 hours."
  - "The lures quoted the real incident ID, EX1550543, and hid their destination behind SendGrid click tracking. Microsoft, Mimecast and Field Effect all documented the campaign."
  - "Microsoft assesses the campaign as likely credential phishing but says it has not confirmed credential capture or malware, and it has not attributed the activity to a named actor."
  - "Defenders should search mail for the published indicators, check anyone who clicked for new inbox rules, OAuth grants and MFA methods, and verify any payment change made during the outage week."
faq:
  - q: "Is the Microsoft 365 outage email about held messages real?"
    a: "No. Emails claiming that messages were held during the November 2026 outage and will be deleted unless you click 'Restore messages' are phishing. Microsoft posts outage updates in the Microsoft 365 admin center, not in emails that send you to outside websites."
  - q: "What was the Microsoft 365 outage in November 2026?"
    a: "Exchange Online incident EX1550543 began on 12 November 2026 and, according to Microsoft's preliminary post-incident report, lasted 23 hours and 50 minutes. Microsoft says it was caused by a latent Windows defect in its networking gateways, not by a cyberattack."
  - q: "What does the Microsoft 365 outage phishing email look like?"
    a: "Subjects start with 'Outage -' followed by a random token, and the sender name looks like 'Service Health' or a three-letter prefix plus 'Outage Notification'. The body cites a real incident ID, says four messages are held, sets a 24-hour deadline and offers one button."
  - q: "Who is behind the Microsoft 365 outage phishing campaign?"
    a: "No one has been named. Microsoft says it has not attributed the campaign to a named threat actor or malware family, and Mimecast found no infrastructure shared between the English lures and a later French-language variant."
  - q: "I clicked the Restore messages link. What should I do?"
    a: "Tell your IT or security team. If you entered a password, it should be reset, all sessions and refresh tokens revoked, and your account checked for new inbox rules, forwarding, OAuth app consents and MFA methods you did not add."
  - q: "Why do attackers use outages as phishing lures?"
    a: "Because users are already waiting for a message about the problem. A real event, a real incident number and a believable request such as restoring mail make a fake notice look expected rather than suspicious."
  - q: "How can admins detect the Microsoft 365 outage phishing emails?"
    a: "Search message trace or Defender advanced hunting for the published sender domains, the 'Outage -' subject pattern and the destination domains, then check URL click events to find who clicked. Microsoft published sample KQL queries for this."
  - q: "What do real Microsoft quarantine notifications look like?"
    a: "According to Field Effect, genuine quarantine digests come from quarantine@messaging.microsoft.com with the subject 'Microsoft 365 security: You have messages in quarantine'. A 'Service Health' sender pointing to a non-Microsoft site is not one."
---

The phishing email that followed the biggest Exchange Online outage in years did not invent a story. It quoted Microsoft's own incident number, EX1550543, told users four of their messages were stuck, and gave them 24 hours to click before the mail was deleted.

In short: Microsoft 365 outage phishing is a credential phishing campaign that started within hours of the 12 November 2026 Exchange Online outage, sending fake service-health notices with a "Restore messages" button that leads to a non-Microsoft site. Microsoft, Mimecast and Field Effect have each published analysis, and none of them has tied it to a named group.

* TOC
{:toc}

## What happened during the Microsoft 365 outage?

Exchange Online incident EX1550543 began at 16:20 GMT on 12 November 2026, according to the service history quoted by Office 365 for IT Pros. Microsoft's preliminary post-incident report, issued on 16 November, puts its length at 23 hours and 50 minutes. A second incident, MO1550821, covered the knock-on effects on other Microsoft 365 services.

Sources disagree slightly on the start. Field Effect says Microsoft reported a suite-wide degradation from 18:26 UTC, and within about an hour Downdetector had reports from 74 countries and territories.

### Was the outage a cyberattack?

No. Microsoft said repeatedly that it was not. Office 365 for IT Pros summarises the preliminary report as three conditions meeting at once: a latent Windows defect deployed from July that caused lock contention on gateway servers, extra traffic after Teams failed over to the gateway Exchange Online also uses, and about 14% of gateway capacity already offline for an unrelated reason. Isolation boundaries between regions then failed to contain the cascade.

That matters for this story. A real, global, day-long email outage gave attackers a reason to send a "your mail is stuck" message that millions of people were half expecting.

## What is Microsoft 365 outage phishing?

Microsoft 365 outage phishing is the name for lures that borrow the November outage as their pretext. Phishing, in plain terms, is a fake message designed to make someone click, sign in or hand over a code.

Field Effect documented several forms within a day: fake Outlook password-reset emails and texts, account recovery and MFA-change requests, fake support calls offering refunds, and texts from someone posing as a manager or supplier asking for a payment to a new account because "email is down". Australia's National Cyber Security Coordinator and the Royal Dutch Pharmacists Association both issued warnings.

The best-documented strand is a high-volume email campaign that Microsoft Threat Intelligence observed on 13 November and described in a report on 16 November. Microsoft says it targeted organisations across multiple sectors worldwide.

<figure>
  <img src="/assets/images/experimental/microsoft-365-outage-phishing-held-messages-lure-timeline.svg" alt="Timeline from the 12 November Exchange Online incident to the 17 November French-language lure." width="1200" height="675" loading="lazy">
  <figcaption>The first outage lures arrived while the real incident was still running. Data: Microsoft, Mimecast, Field Effect, Office 365 for IT Pros.</figcaption>
</figure>

## How does the "held messages" email work?

The email copies the shape of a Microsoft quarantine digest, the real notice that lists messages Microsoft has held and lets a user release them. That familiarity does most of the work.

### The sender and subject

Microsoft describes subjects in the pattern "Outage - " plus a random token, and display names built from a three-character, organisation-style prefix followed by "Outage Notification" or "Service Health". Its examples are "MSF Outage Notification" and "AMZ Service Health". Mimecast saw other display names, including "Health Status" and "Mail-Restore-Auth", and subjects beginning "Restore -" and "Strengthen-Security".

The random token defeats rules that match an exact subject line. Microsoft and Field Effect describe a six-character token, while Mimecast's two examples carried 20 and 16 characters, which suggests the sending tool used more than one format.

### The body

One sample Microsoft analysed referenced an Exchange Online incident on 12 November and claimed four messages were held after the outage, to be deleted within 24 hours. The call to action read "RESTORE MESSAGES" or "TAKE ACTION". The body named Exchange Online, Outlook, Teams, SharePoint and Copilot.

Field Effect points out the detail that made it convincing: the quoted ID, EX1550543, matches the real Exchange Online incident. A user who had seen that number in an admin notice or a news story would recognise it.

Microsoft also found a fake email conversation placed in the body so the recipient would not see it. It reads this as an attempt to evade mail filtering, by padding the message with harmless-looking text that a scanner reads but a human does not.

### The link

Every sample was link-based. Microsoft saw no QR codes, no attachments beyond the email itself and no malware payloads. The button pointed to a recipient-specific tracking URL that then redirected to reallifeaccounting[.]com, sometimes to the path /themelist0.html. Some messages led instead to outagefixed[.]sbs or outagerestored[.]sbs.

Click tracking is a feature of bulk email platforms that wraps each link in a redirect so the sender can count clicks. Mimecast found the buttons used SendGrid click tracking, with the real destination encoded in an opaque token about 300 characters long. A filter that only reads the visible link sees a tracking domain, not the phishing page.

<figure>
  <img src="/assets/images/experimental/microsoft-365-outage-phishing-held-messages-lure-attack-chain.svg" alt="Five-stage chain of the held messages lure from fake notice to off-brand landing page." width="1200" height="675" loading="lazy">
  <figcaption>Each stage borrows something real: the outage, the incident ID and a mainstream email platform. Data: Microsoft Threat Intelligence, Mimecast.</figcaption>
</figure>

## What did Mimecast find that Microsoft did not?

Mimecast published first, on 14 November, and added three details defenders can use.

- **An unfilled template variable.** Its "security issue" variant shows the literal word "DOMAIN" where a company name should appear, a sign of a mass-mailing template whose substitution failed.
- **Two kinds of tracking host.** One sample used a branded host on a domain the sender controls (url7489[.]newbooker[.]com). The other used SendGrid's default domain, which exposes the sender's SendGrid account ID. Mimecast notes that ID is a pivot for finding other mail from the same sender.
- **A Resent-From header** on the held-messages sample, which can mean the message was relayed through another mailbox.

On 17 November, Mimecast found a French-language lure aimed at Europe, telling recipients their Outlook, Exchange Online and SharePoint services had been disconnected. It came through Salesforce Marketing Cloud from an authenticated third-party domain that passed SPF, DKIM and DMARC. The button led through a Cloudflare CAPTCHA to a fake Microsoft sign-in page asking for an email address. Mimecast found no infrastructure shared with the English campaign.

SPF, DKIM and DMARC are the email authentication checks that confirm a message really came from the domain it claims. A pass only proves the sending domain is genuine, not that the message is honest.

## Who is behind it, and what did they want?

Nobody knows yet. Microsoft says it has not attributed the campaign to a named threat actor or malware family.

Microsoft assesses that the activity was likely credential phishing, based on the Microsoft 365 impersonation and the off-brand destination. It is careful to add that its evidence did not include the final page source, any credential fields, credential-submission telemetry or post-compromise activity. Treat "credential theft" as the most likely goal, not a proven one.

### Who is at risk?

Every Microsoft 365 tenant was a plausible target, because the outage was global. Field Effect judges that finance staff, executives and help desk teams carry the most risk, since their accounts control payments, sensitive data and password resets.

Field Effect also cites a figure that explains why Microsoft is the default disguise: it was the most impersonated brand, at 33% of brand phishing attempts in the third quarter of 2026.

<figure>
  <img src="/assets/images/experimental/microsoft-365-outage-phishing-held-messages-lure-key-numbers.svg" alt="Four figures: a 1,430-minute outage, a 24-hour fake deadline, 16 indicators and a 33% brand share." width="1200" height="675" loading="lazy">
  <figcaption>A day-long real outage made a 24-hour fake deadline feel plausible. Data: Microsoft, Mimecast, Office 365 for IT Pros, Field Effect.</figcaption>
</figure>

## Why outage lures work so well

Outage lures succeed because the user is already waiting for news. Restoring mail, verifying an account, re-enrolling MFA or talking to support are all steps someone might genuinely take after a long outage, and each has a fraudulent twin.

Field Effect adds two points that are easy to miss:

- **Security teams were partly blind too.** During the outage many lost access to Microsoft Defender XDR and to alerts delivered through Outlook.
- **The fallback channels bypass email filters.** When email is down, scammers switch to phone calls, texts and Teams messages, and a remote support session started through a tool such as Quick Assist is authorised by the user, so it raises fewer alerts.

That second point links this campaign to the help desk impersonation playbook covered in our article on [Com vishing attacks and fake IT help desk calls](/experimental/com-vishing-attacks-bling-libra-unit-42/).

## How does it compare with the CrowdStrike outage lures?

This is not the first global IT failure to turn into a phishing theme. Field Effect draws the comparison with the July 2024 CrowdStrike outage, when attackers sent malware disguised as a fix.

| | CrowdStrike outage, July 2024 | Microsoft 365 outage, November 2026 |
|---|---|---|
| Real cause | Faulty Falcon content update | Latent Windows defect in network gateways |
| Scale cited | 8.5 million Windows devices (Microsoft estimate, via CISA) | 23 h 50 min Exchange Online incident; reports from 74 countries |
| Main lure | Fake fixes and recovery help | Fake "held messages" and reconnect notices |
| Payload | Malicious ZIP aimed at Latin America customers (CrowdStrike, via CISA) | Links only; no malware seen by Microsoft |
| Goal | Malware delivery and phishing | Likely credential capture |
| Official warning | CISA alert with repeated updates | Microsoft, national CERT and vendor warnings |

The 2026 version is quieter. There is no file to scan, only a link that hides its destination, and the lure needs nothing from the victim but a sign-in.

## How do you detect Microsoft 365 outage phishing?

Start with mail, then follow every click to the identity layer. Microsoft published sample advanced hunting queries and a table of indicators; the full list is in its report, linked below.

### Mail indicators

- Sender domains moments-notice[.]com, planetmaison[.]com and newbooker[.]com, plus their mail-from and tracking subdomains.
- Subjects matching "Outage -", "Restore - 4 messages" or "Strengthen - Security" followed by a random string. External-mail tags may come first.
- Destination domains reallifeaccounting[.]com, outagefixed[.]sbs and outagerestored[.]sbs, and a tracking-pixel host at 162.120.17[.]69 on port 8080.
- Display names such as "Service Health", "Health Status" or "Mail-Restore-Auth" on mail from outside your tenant.

Microsoft warns that some tracking hosts sit on shared SendGrid infrastructure. Combine them with sender, content and behaviour signals rather than blocking the whole service.

### Log sources to query

| Log source | What to look for |
|---|---|
| Defender XDR EmailEvents | Sender domains and the outage subject pattern |
| EmailUrlInfo and UrlClickEvents | Clicks on the destination and tracking URLs, and whether they were allowed |
| Entra ID sign-in logs | New locations, devices or user agents after a click |
| Entra ID audit logs | New MFA methods and OAuth consent grants |
| Purview unified audit log | New inbox rules, forwarding and delegate permissions |
| Endpoint and remote tool logs | Unexpected Quick Assist or remote support sessions since 12 November |

Field Effect notes that Entra sign-in and audit logs are kept for 30 or 90 days depending on licence, so export the outage window now if you have not already.

### MITRE ATT&CK techniques

Microsoft mapped three techniques and deliberately did not map credential capture or later stages, because it did not see them.

| Technique | ID | What it looked like |
|---|---|---|
| Phishing: Spearphishing Link | T1566.002 | "Restore messages" link through tracked redirects |
| Masquerading | T1036 | Fake Microsoft 365 service-health notice |
| User Execution: Malicious Link | T1204.001 | 24-hour deletion deadline to force a click |

## How to protect your organisation

Work through these in order. The first three deal with what may already have happened.

1. **Find and purge the messages.** Search message trace and Threat Explorer for the published senders, subjects and URLs, and remove delivered copies.
2. **Identify who clicked.** Use URL click events, proxy logs and browser history to see who reached the destination and might have typed a password.
3. **Clean up compromised accounts.** For anyone who may have entered credentials, remove unknown inbox rules, forwarding, OAuth consents, delegates and MFA methods first, then reset the password and revoke sessions and refresh tokens. Field Effect stresses that a password reset alone leaves this persistence in place.
4. **Verify money and identity changes.** Call back on a known number before acting on any payment, bank detail, password reset or MFA change requested during or after the outage week.
5. **Move to phishing-resistant MFA.** Passkeys or security keys stop a stolen password and code from becoming a working session.
6. **Turn on the mail controls you already own.** Microsoft recommends Safe Links, Safe Attachments and zero-hour auto purge, which pulls messages back out of inboxes after new intelligence arrives.
7. **Restrict the side doors.** Limit Teams external access to trusted domains and limit Quick Assist and similar tools to IT staff.
8. **Tell users where real notices live.** Microsoft posts outage updates in the admin center's Service health page and does not send people to outside domains to recover mail.

If you are tightening consent and token controls at the same time, our breakdown of [BluePhishing consent abuse in Entra ID](/experimental/bluephishing-entra-agent-id-consent-phishing/) covers the OAuth side in more depth.

<figure>
  <img src="/assets/images/experimental/microsoft-365-outage-phishing-held-messages-lure-post-click-checks.svg" alt="Five post-click checks from finding recipients to verifying payment requests by phone." width="1200" height="675" loading="lazy">
  <figcaption>Remove persistence before the reset, or the attacker keeps a way back in. Data: Microsoft and Field Effect guidance.</figcaption>
</figure>

## What the reports do not tell us

Several important questions are still open.

- **Did anyone lose credentials?** Microsoft did not see the landing page content or any submissions. No source reports a confirmed account takeover from this campaign.
- **How big was it?** Microsoft calls it high-volume but gives no message or recipient count.
- **Is it one actor or many?** The English held-messages lure and the French reconnect lure used different platforms and, according to Mimecast, no shared infrastructure. The phone, text and payment scams Field Effect describes may come from yet other groups.
- **When exactly did it start?** Mimecast says lures appeared within hours of the 12 November disruption, while Microsoft dates its observation to 13 November. Sources also give different outage start times.
- **How did the sender get its accounts?** None of the reports says whether the SendGrid and Salesforce Marketing Cloud accounts were fraudulent sign-ups or hijacked customer accounts.

## The bottom line

Microsoft 365 outage phishing worked by being accurate: a real outage, a real incident ID and a real-looking quarantine notice, wrapped around a link that hid where it went. Microsoft has not confirmed stolen credentials, but any user who clicked should be treated as possibly compromised until their inbox rules, consents and MFA methods are checked. The next big outage will bring the same playbook, so decide now where your users will get real status news.

For another look at how phishing kits keep rewriting messages until they reach the inbox, see our article on [TheMailer and its AI rewrite loop](/experimental/themailer-ai-phishing-kit-inbox-loop/).

## Sources

- [Microsoft Threat Intelligence: High volume phishing campaign uses Microsoft 365 outage lures to target multiple industry sectors](https://www.microsoft.com/en-us/security/blog/2026/11/16/high-volume-phishing-campaign-uses-microsoft-365-outage-lures-target-multiple-industry-sectors-2/)
- [Mimecast: Attackers exploit the Microsoft 365 outage with fake 'held messages' lures](https://www.mimecast.com/blog/attackers-exploit-the-microsoft-365-outage-with-fake-held-messages-lures/)
- [Field Effect: Microsoft 365 outage theme drives credential phishing and support scams](https://fieldeffect.com/blog/microsoft-365-outage-theme)
- [Office 365 for IT Pros: The great Exchange Online outage of November 2026](https://office365itpros.com/2026/11/16/exchange-online-outage-nov26/)
- [CISA: Widespread IT outage due to CrowdStrike update](https://www.cisa.gov/news-events/alerts/2024/07/19/widespread-it-outage-due-crowdstrike-update)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
