---
title: "Deployteq Cyberattack: Why Transavia Emails Stopped"
short_title: "Deployteq Cyberattack"
description: "The Deployteq cyberattack took the Dutch marketing platform offline on 1 December 2026, cutting Transavia boarding pass emails and Schiphol alerts. What to do."
date: 2026-12-04
order: 290
image: /assets/images/experimental/deployteq-cyberattack-transavia-schiphol.png
image_alt: "Deployteq cyberattack takes the marketing platform offline and stops Transavia and Schiphol messages"
tags: [Deployteq cyberattack, Transavia, Schiphol, supply chain attack, marketing automation, token rotation, Netherlands]
tldr:
  - "Deployteq, a Dutch marketing automation and messaging platform owned by Inspired Thinking Group (ITG), cut all traffic to and from its platform around 17:30 on 1 December 2026 after what Dutch media and Deployteq describe as a cyberattack."
  - "Transavia could not email boarding passes, and Schiphol's email confirmations, app push notifications and security time-slot confirmations were disrupted. Transavia booking and check-in emails were flowing again by 3 December."
  - "Deployteq rebuilt the affected servers, added a web application firewall and asked every client to replace all passwords, tokens and credentials for systems it could reach. As of 4 December 17:45 the platform was still offline and new tokens were being issued."
  - "No group has claimed the attack, the entry point has not been disclosed, and Deployteq says it has no findings yet on whether customer data was accessed."
faq:
  - q: "What is Deployteq?"
    a: "Deployteq is a customer data and marketing automation platform based in Huis ter Heide near Utrecht. Companies use it to send campaigns, newsletters, transactional emails, app push notifications and WhatsApp messages. Its website footer names Inspired Thinking Group (ITG) Limited as the owner."
  - q: "What happened in the Deployteq cyberattack?"
    a: "On 1 December 2026, around 17:30 Dutch time, Deployteq blocked all incoming and outgoing traffic to contain a cyberattack. The platform has been offline since, while external forensic specialists investigate. Deployteq has not said how the attackers got in."
  - q: "Why can't Transavia email my boarding pass?"
    a: "Transavia sends its passenger emails through Deployteq, which has been offline since 1 December 2026. Booking confirmations and check-in emails were being sent again by 3 December, but boarding passes by email were still unavailable. Transavia directs passengers to My Transavia, its website or its app."
  - q: "Is Schiphol affected by the Deployteq outage?"
    a: "Yes. Schiphol's email confirmations, Schiphol app push notifications and confirmations for security check time slots were affected. Schiphol advises travellers to take a screenshot of their QR code. According to Luchtvaartnieuws, Schiphol sends millions of WhatsApp messages through the platform."
  - q: "Was customer data stolen in the Deployteq breach?"
    a: "That is not known. Dutch outlets report that possible data access is still being investigated, and Deployteq's status page says there are no new findings to share. Deployteq says it will contact customers directly if it confirms specific impact."
  - q: "Who is behind the Deployteq cyberattack?"
    a: "Nobody has said. Deployteq has not named an attacker, and PrivacyAffairs reported that no extortion group had listed Deployteq on ransomware.live as of 3 December. Any name circulating online is speculation."
  - q: "What should Deployteq customers do now?"
    a: "Replace every password, token and credential for systems Deployteq could access, such as CRM, webshop and SFTP servers, then load the new Deployteq tokens into source systems. Deployteq says it will never ask for passwords or tokens by email."
  - q: "Are phishing emails using the Deployteq outage?"
    a: "Deployteq has warned about phishing emails sent in its name. Travellers should be careful with unexpected messages about their booking and avoid clicking login or payment links in them."
---

On the evening of 1 December 2026, a Dutch company most travellers have never heard of switched itself off, and Transavia passengers stopped getting their boarding passes by email. Three days later, the platform is still dark, and every one of its business clients has been told to replace the keys that connect it to their systems.

In short: the Deployteq cyberattack is an incident at Deployteq, a marketing automation and messaging platform owned by Inspired Thinking Group (ITG), that led the company to block all traffic around 17:30 on 1 December 2026. Clients including Transavia and Schiphol lost emails, push notifications and confirmations they send through it. Nobody has claimed the attack, and Deployteq has not disclosed how it happened or whether data was taken.

Deployteq first reported the incident on its own status page on 1 December 2026; PrivacyAffairs, Luchtvaartnieuws, Reisbizz and Security.NL covered it on 3 December. This article lays out what is confirmed, why one vendor outage reached airport passengers, how it compares with the Conga and KARTE incidents of the past three weeks, and what client companies and defenders should do now.

* TOC
{:toc}

## What is Deployteq?

Deployteq is a customer data platform (CDP) and marketing automation tool. A CDP collects customer records from several systems into one profile so a company can target messages, and marketing automation sends those messages on triggers, such as a booking or a check-in.

According to Luchtvaartnieuws and PrivacyAffairs, Deployteq is based in Huis ter Heide near Utrecht and was founded in 2000. Its website footer names Inspired Thinking Group (ITG) Limited as owner, alongside sister products such as Storyteq. PrivacyAffairs, citing Deployteq's own pages, reports more than 150 employees and 5,000 active users; that is the company's figure, not an independent count.

### Who uses Deployteq?

Only Transavia and Schiphol have been publicly confirmed as affected users. Dutch outlets list Renault, Vodafone, Wehkamp, Center Parcs and the Van Gogh Museum as Deployteq customers, and Deployteq's own client list, as cited by PrivacyAffairs, adds Wickes, Virgin Media and Marston's. Being a customer does not mean a company has reported disruption.

## What happened in the Deployteq cyberattack?

Deployteq took its entire platform offline around 17:30 on Tuesday 1 December 2026. Its status page entry from 20:30 that evening says the platform was taken offline according to plan and that there was no traffic to or from it. PrivacyAffairs reports that queued messages kept going out until 18:00, so some campaigns were only partly sent.

With traffic blocked, clients could not send campaigns, newsletters, automated emails or triggers. API connections, imports, exports and archiving also stopped, according to PrivacyAffairs.

### The first four days, step by step

The status page tells the story in nine updates between 1 and 4 December. The key ones:

| Date and time | What Deployteq said |
|---|---|
| 1 Dec, about 17:30 | All incoming and outgoing traffic cut |
| 1 Dec, 20:30 | Platform offline, setting up a system for token rotation, forensic team monitoring |
| 2 Dec, 11:40 | Servers involved removed and completely rebuilt; web application firewall added; systems scanned and cleaned |
| 2 Dec, 16:05 | Clients told to replace credentials for external systems Deployteq can reach |
| 2 Dec, 21:00 | Not back today; strict conditions set for restoring access |
| 3 Dec, 14:15 | "Action required: Rotate your secrets"; no reliable return estimate |
| 3 Dec, 20:15 | Investigation progressing, no new findings |
| 4 Dec, 17:45 | Still offline; new tokens being issued through a secure environment |

<figure>
  <img src="/assets/images/experimental/deployteq-cyberattack-transavia-schiphol-timeline.svg" alt="Timeline of the Deployteq cyberattack from the 1 December traffic cut to new tokens on 4 December" width="1200" height="675" loading="lazy">
  <figcaption>Four days in, Deployteq had rebuilt servers and reissued tokens but still had no return date. Data: Deployteq status page.</figcaption>
</figure>

A web application firewall (WAF) is a filter in front of a web application that blocks malicious requests. Adding one after an incident often suggests, but does not prove, that the entry point was a web-facing component. Deployteq has not said so.

### Was it a cyberattack or a precaution?

Both words appear. Luchtvaartnieuws, Reisbizz and PrivacyAffairs all report that Deployteq went offline to contain a cyberattack, and PrivacyAffairs quotes a 17:15 status entry naming a cyberattack on the platform. The status page as read on 4 December starts at 20:30 and describes a planned shutdown without that word. The earlier wording may have been edited out; the press reports and the rebuild of compromised servers make clear this was a security incident, not routine maintenance.

## Why can't Transavia email boarding passes?

Transavia sends its passenger emails through Deployteq, so when Deployteq went dark the emails stopped. Security.NL reports that Transavia could not send booking confirmations, check-in emails or emailed boarding passes. By 3 December booking and check-in emails were going out again; boarding passes by email were still unavailable.

Transavia points passengers to My Transavia, its website or its app to get boarding passes. Luchtvaartnieuws reports that Transavia had no date for full recovery.

### What changed at Schiphol?

Schiphol lost email confirmations, push notifications in the Schiphol app and confirmations for booked security check time slots, according to Security.NL and Reisbizz. Schiphol advises travellers to take a screenshot of their QR code. Luchtvaartnieuws adds that Schiphol sends millions of WhatsApp messages through the platform.

<figure>
  <img src="/assets/images/experimental/deployteq-cyberattack-transavia-schiphol-blast-radius.svg" alt="Flow showing how client tokens, the Deployteq platform and blocked messages lead to traveller disruption" width="1200" height="675" loading="lazy">
  <figcaption>The platform sits between client systems and customers, so its shutdown silenced every channel at once. Data: Deployteq, Luchtvaartnieuws, Security.NL.</figcaption>
</figure>

This is the core of why the Deployteq cyberattack matters beyond one company. A messaging platform is a single point that many brands route through. When it goes down, the failure shows up at the airport gate, not at the vendor.

## Was customer data accessed?

Nobody knows yet. Luchtvaartnieuws, Reisbizz and Travel Focus all report that possible data access is still under investigation. Deployteq's 4 December update says there are no new findings it can share, and that it will contact customers directly if it confirms specific impact.

PrivacyAffairs makes a fair point: nothing published so far shows consumer data was taken, but Deployteq has also not said that it was not. A platform like this holds the names, email addresses, phone numbers and booking-linked triggers that its clients feed it, so the question matters.

### Who is responsible under GDPR?

Under the GDPR, Deployteq acts as a processor and its clients are the data controllers. PrivacyAffairs notes that controllers must notify the Dutch data protection authority (Autoriteit Persoonsgegevens) within 72 hours of becoming aware of a breach, where feasible. None of the sources reports that Deployteq, Transavia or Schiphol has filed such a notification; that is an absence of reporting, not proof that none was made.

## Who is behind the attack?

No one has claimed it, and Deployteq has not named a suspect. PrivacyAffairs checked ransomware.live at 19:50 UTC on 3 December and found no extortion group listing Deployteq. No source reports a ransom demand, and Deployteq has not said whether ransomware was involved.

<figure>
  <img src="/assets/images/experimental/deployteq-cyberattack-transavia-schiphol-key-figures.svg" alt="Key figures of the Deployteq incident: traffic cut time, status updates, shutdowns and claims" width="1200" height="675" loading="lazy">
  <figcaption>Plenty of status updates, no attacker and no entry point disclosed so far. Data: Deployteq status page, PrivacyAffairs.</figcaption>
</figure>

### The October shutdown

This is Deployteq's second full shutdown in six weeks. PrivacyAffairs reports that on 21 October 2026 Deployteq took all systems offline for close to a day as a precaution against PHP2Shell, a critical PHP flaw. Nothing published links the two events. For background on that bug family, see our article on [phpAfterShell, the PHP session flaw PHP2Shell's fix missed](/experimental/phpaftershell-cve-2026-126714-php-session-rce/).

## How does it compare with Conga and KARTE?

Deployteq follows two other SaaS vendor incidents from the past three weeks that forced a full or near-full shutdown and hit clients' customers. The pattern is the same: a vendor holds integration credentials for hundreds of companies, so a compromise forces both an outage and a mass key rotation.

| Incident | Start | Vendor type | Response | Data impact so far |
|---|---|---|---|---|
| KARTE (PLAID) | 13 Nov 2026 | Customer experience platform, Japan | Full shutdown, restart targeted mid-January 2027 | Integration keys of 754 companies leaked, per PLAID (see our earlier coverage) |
| Conga | 25 Nov 2026 | Document and contract apps for Salesforce | Salesforce disabled Conga connected apps; phased restore | No exfiltration of PII, PHI or financial data found yet, per Conga |
| Deployteq | 1 Dec 2026 | Marketing automation and messaging, Netherlands | All traffic cut, servers rebuilt, tokens reissued | Under investigation |

Conga says it discovered on 25 November that an unknown actor had accessed its network. Salesforce temporarily disabled Conga connected apps in customer orgs as a precaution, Conga recommended that all customers reset credentials, and as of its 3 December update Composer, Batch, Trigger, XA Advanced and Sign 2.0 were still not restored. Conga says it has seen no evidence of ransomware. Our earlier article covers the [KARTE breach, where one vendor hack leaked 754 companies' keys](/experimental/karte-breach-plaid-integration-keys-754-companies/).

<figure>
  <img src="/assets/images/experimental/deployteq-cyberattack-transavia-schiphol-vendor-outages.svg" alt="Bar chart of days since the KARTE, Conga and Deployteq vendor incidents began, as of 4 December" width="1200" height="675" loading="lazy">
  <figcaption>Vendor incidents that require mass credential rotation tend to run for weeks, not days. Data: PLAID, Conga and Deployteq statements.</figcaption>
</figure>

The difference with the [Optimizely supply chain attack that hit 178 brands in 19 hours](/experimental/optimjack-optimizely-supply-chain-attack/) is instructive. There, attackers used the vendor to push malicious code to visitors. At Deployteq, so far the visible harm is the outage itself and the risk carried by credentials the platform held.

## Who is affected and how do you check exposure?

Any company that sends messages through Deployteq is affected by the outage. Exposure to a possible credential leak depends on what you connected to it.

### Questions client companies should answer today

1. Which of our systems hold a Deployteq token, and which Deployteq stores a credential for? Think CRM, webshop, booking engine, SFTP drop points, webhooks and SMTP gateways.
2. Which customer data fields do we sync to Deployteq, and how far back?
3. Which customer-facing journeys depend on it, such as confirmations, boarding passes, password resets or one-time codes?
4. Has our legal or privacy team assessed the 72-hour notification question as controller?

If the answer to the third question includes security messages such as password resets or verification codes, those journeys need a fallback now, not after the platform returns.

## How to detect misuse after the Deployteq incident

Deployteq has not published indicators of compromise or MITRE ATT&CK techniques, so detection has to focus on the credentials it held and on the phishing that follows any public incident.

### Log sources to review

- **Integration and API logs** in CRM, webshop and booking systems: look for calls made with Deployteq credentials after 1 December 17:30. With the platform offline, legitimate traffic from it should be zero, so any use is suspicious.
- **SFTP server logs** for logins by the Deployteq account, unusual source IP addresses or bulk downloads before and after 1 December.
- **Webhook receivers** for requests that claim to come from Deployteq while it is down.
- **Email security gateways** for messages impersonating Deployteq, Transavia or Schiphol. Deployteq has warned of phishing in its name.

### Behaviours worth alerting on

- Use of an old Deployteq token after you have rotated it.
- New API keys or users created in connected systems by the integration account.
- Data exports larger than normal sync volumes over the past weeks.

## What should Deployteq customers do now?

The priority is to close every door the platform held open, then rebuild trust in the channel before switching it back on.

1. **Rotate every credential Deployteq could use.** Replace passwords, tokens and keys for CRM, webshops, SFTP servers not hosted by Deployteq and any other external system, as Deployteq asked on 2 and 3 December.
2. **Install the new Deployteq tokens only through the secure channel.** Deployteq says it sends a link to a secure environment and will never ask for passwords or tokens by email. Treat any email asking for them as phishing.
3. **Review logs back to before 1 December.** The intrusion started before the shutdown; how long before is unknown.
4. **Set up fallback messaging for critical journeys.** Boarding passes, booking confirmations and account security emails should not depend on a single vendor.
5. **Warn your customers.** Tell them which messages are delayed, where to get documents instead, and that you will not ask for payment or login details by email.
6. **Document your GDPR assessment** as controller, including when you learned of the incident.
7. **Plan the restart.** Deployteq said its next update would include a handout on restarting the portal; test campaigns and triggers on a small audience before full volume.

For travellers, the advice is simpler: get boarding passes from the Transavia app or website, screenshot Schiphol QR codes, and do not click login or payment links in unexpected booking emails.

## What is still unknown?

- **The entry point.** Deployteq has not disclosed how the attackers got in. The rebuilt servers and new WAF point to a web-facing component, but that is inference, not a published finding.
- **The dwell time.** No source says when the attackers first got access.
- **Data access.** Under investigation, with no findings shared as of 4 December.
- **The attacker.** No claim, no ransom demand reported, no attribution.
- **The early wording.** Press reports quote a status entry naming a cyberattack that no longer appears on the status page.
- **The return date.** Deployteq said on 4 December the platform would not be back that day and gave no date.

## The bottom line

The Deployteq cyberattack shows how a messaging vendor most people never see can stop boarding passes and airport alerts with one shutdown. The outage is the visible part; the real work for Deployteq's clients is rotating every credential the platform held and checking logs for misuse. With Conga and KARTE in the same three weeks, any company should know today which vendors hold its keys and what it would send customers if one of them went dark.

## Sources

- [Deployteq status page](https://deployteq.com/status/)
- [Deployteq homepage](https://www.deployteq.com/)
- [Luchtvaartnieuws: Emailplatform Transavia kampt met zware cyberaanval](https://www.luchtvaartnieuws.nl/airlines/2026/12/03/emailplatform-transavia-kampt-met-zware-cyberaanval/)
- [Security.NL: Transavia en Schiphol kunnen door cyberaanval geen mails versturen](https://www.security.nl/posting/964324/Transavia+en+Schiphol+kunnen+door+cyberaanval+geen+mails+versturen)
- [PrivacyAffairs: Deployteq cyberattack](https://www.privacyaffairs.com/deployteq-cyberattack/)
- [Reisbizz: Cyberaanval treft Transavia en Schiphol](https://www.reisbizz.nl/nieuws/cyberaanval-treft-transavia-en-schiphol-e-mails-en-meldingen-verstoord/)
- [Travel Focus: Geen bevestigingsmail van Transavia of Schiphol?](https://travelfocus.nl/2026/12/geen-bevestigingsmail-transavia-schiphol-cyberaanval-vlucht-checken/)
- [Conga: Security incident updates and customer resources](https://conga.com/security-incident-updates-and-customer-resources)
- [Conga Community: Conga incident FAQ](https://community.conga.com/blogs-11/conga-incident-faq-10171)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
