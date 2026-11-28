---
title: "COLD RELIC: Russian Hackers Turn One Breach Into the Next"
short_title: "COLD RELIC"
description: "COLD RELIC, a Russian FSB-linked group, used Google Workspace data stolen from one US firm to impersonate its staff and breach a second. How to detect it."
date: 2026-11-28
order: 46
image: /assets/images/experimental/cold-relic-russian-hackers-google-workspace.png
image_alt: "COLD RELIC, the Russian espionage group that reused stolen Google Workspace data to breach a second US organisation"
tags: [COLD RELIC, COLDRIVER, Star Blizzard, Google Workspace, Microsoft Entra ID, MFA fatigue, threat intelligence]
tldr:
  - "Google Threat Intelligence Group and Mandiant published a report on COLD RELIC on 18 November 2026. The group was formerly tracked as COLDRIVER and is also known as Star Blizzard, Callisto and Gossamer Bear."
  - "In late 2025 it took over a US organisation's Google Workspace Super Admin account with stolen credentials and MFA push fatigue, then exported the entire Drive."
  - "In 2026 it posed as an employee of that first victim on a messaging app to phish a Microsoft Entra ID user at a second US organisation."
  - "Password resets did not remove it. Defenders need to revoke sessions, OAuth grants, passkeys, backup codes and rogue MFA devices together."
faq:
  - q: "What is COLD RELIC?"
    a: "COLD RELIC is Google's name for a Russian state-sponsored cyber espionage group, formerly tracked as COLDRIVER and UNC4057. Google cites a US Department of Justice assessment that the group operates within Russia's Federal Security Service (FSB)."
  - q: "Is COLD RELIC the same as Star Blizzard?"
    a: "Yes. Google lists Star Blizzard, Callisto and Gossamer Bear as other names used for the same group. COLD RELIC replaces Google's older COLDRIVER label."
  - q: "How did COLD RELIC get into Google Workspace?"
    a: "In the first case Google describes, the attackers logged in to a Super Admin account with stolen credentials from a residential proxy near the victim, then sent repeated MFA push requests until the user accepted one. They then enrolled their own device, passkeys and backup codes."
  - q: "Why did a password reset not stop COLD RELIC?"
    a: "The attackers had enrolled their own passkeys and set up OAuth mail sync, which do not depend on the password. Google says one victim reset passwords without revoking sessions, and the group kept its access."
  - q: "How do I detect COLD RELIC activity?"
    a: "Watch for MFA fatigue followed by a new passkey or device, Customer Takeout creation, directory user list downloads, Alert Center deletions, bulk Drive sharing to free-mail accounts, and broad-scope OAuth grants to desktop mail clients. Google maps these to 13 ATT&CK techniques and 7 SecOps rules."
---

The most dangerous thing COLD RELIC stole from its first victim was not a document. It was the victim's address book. A Russian espionage group used it to pose as a real employee and talk its way into a second US organisation.

In short: COLD RELIC is a Russian state-sponsored group, linked by the US Department of Justice to the FSB, that took over a Google Workspace tenant in late 2025 and reused the stolen staff data in 2026 to phish a partner organisation through a messaging app. Google Threat Intelligence Group (GTIG) and Mandiant published both cases on 18 November 2026.

## What is COLD RELIC?

COLD RELIC is a Russia-nexus cyber espionage group that Google tracked until now as COLDRIVER, and before that as UNC4057. Other vendors call it Star Blizzard, Callisto or Gossamer Bear. Google says it has tracked and disrupted the group's phishing since 2015.

On attribution, Google does not give its own confidence level. It cites the US Department of Justice, which has assessed that the group operates within Russia's Federal Security Service. Its targets, according to Google, are government officials, defence contractors and NGOs in Europe and North America.

The report does not name either victim or its sector. Both were US organisations.

## How did COLD RELIC breach the first organisation?

It logged in with a stolen Super Admin password and wore the user down with MFA push requests. Google says the login came through a US residential proxy network close to the victim's location, so the sign-in did not look foreign.

Once the user accepted a push, the attackers registered a device model never seen before in the tenant. Then they set up persistence that does not depend on a password: passkeys, MFA backup codes and rogue MFA devices.

<figure>
  <img src="/assets/images/experimental/cold-relic-russian-hackers-google-workspace-attack-chain.svg" alt="Six-stage COLD RELIC attack chain from MFA fatigue to a second organisation breached" width="1200" height="675" loading="lazy">
  <figcaption>The first intrusion supplied the contacts and context that made the second one work. Data: Google Threat Intelligence Group and Mandiant.</figcaption>
</figure>

What followed, as Google describes it:

| Stage | What COLD RELIC did in the Workspace tenant |
|---|---|
| Visibility check | Queried security investigation and email audit logs in the Admin Console |
| Anti-forensics | Viewed, changed and deleted Alert Center notifications about the intrusion |
| Discovery | Downloaded full employee lists from the directory |
| Bulk theft | Started a domain-wide Customer Takeout export |
| Drive theft | Mass-shared the entire organisation's Drive to an attacker-run email account, and downloaded files directly |
| Long-term access | Synced mailboxes to external email clients through OAuth for several months |
| Targeted search | Hunted for credentials, .pst email archives and personnel files |

Even after it was removed, the group sent social engineering emails from accounts impersonating the victim's employees, aimed at internal staff and people in the same professional circles.

## How did the impersonation lead to a second breach?

COLD RELIC contacted a user at a second US organisation over an encrypted messaging app while pretending to be an employee of the first victim. Google says the operator used real contact and relationship details from the first breach to make the approach believable.

After building rapport, the operator shared links that redirected to document lures relevant to the conversation. The pages captured Microsoft Entra ID credentials and tokens. That organisation used Entra ID as its single sign-on provider for Google Workspace, so one phished login opened the cloud drive.

The attacker then registered a new MFA device in the SSO system and bulk-downloaded the user's files. Afterwards, the messaging profile was renamed to a fresh persona, which GTIG believes was used to target the same professional network again.

This is the same playbook as the help desk impersonation in our piece on [Com vishing attacks and Bling Libra](/experimental/com-vishing-attacks-bling-libra-unit-42/), with one difference: COLD RELIC did not need to guess who to impersonate. Its first victim told it.

<figure>
  <img src="/assets/images/experimental/cold-relic-russian-hackers-google-workspace-timeline.svg" alt="Timeline of COLD RELIC activity from 2015 tracking to new phishing in November 2026" width="1200" height="675" loading="lazy">
  <figcaption>Google says COLD RELIC was still running new phishing operations in November 2026. Data: Google Threat Intelligence Group.</figcaption>
</figure>

## How did Google connect the two intrusions?

Through a URL. COLD RELIC's first link usually points to a compromised website that redirects to the real phishing page, and the URL often carries the name of a previous victim or a lure topic as a parameter. A redirector referencing the first victim was submitted to VirusTotal in June 2026, and GTIG correlated it with the second intrusion.

That detail matters for defenders: an inbound link that names a partner organisation is not proof it came from that partner.

## How do you detect COLD RELIC?

Google maps the activity to 13 MITRE ATT&CK techniques and publishes seven detection rules for Google SecOps. The strongest signals are the ones that link a weak login to a durable foothold.

| Signal | ATT&CK technique |
|---|---|
| Several MFA challenges for one user, then success from the same IP | T1621 MFA Request Generation |
| New passkey or device right after MFA fatigue, or from an unusual location | T1098.005 Device Registration |
| Backup code logins from residential or non-corporate networks | T1078.004 Cloud Accounts |
| Alert Center batch deletions, admin investigation queries | T1562.008 Disable or Modify Cloud Logs |
| Directory user list downloads | T1087.004 Cloud Account Discovery |
| CUSTOMER_TAKEOUT_CREATED events, unusual Drive download volume | T1530 Data from Cloud Storage |
| Bulk sharing to free-mail addresses | T1567.002 Exfiltration to Cloud Storage |
| OAuth grants with full mail scope to desktop clients | T1528 Steal Application Access Token |
| Drive searches for .pst, password or cred | T1552.001 Credentials In Files |

<figure>
  <img src="/assets/images/experimental/cold-relic-russian-hackers-google-workspace-detections.svg" alt="Key figures from the COLD RELIC report: 13 ATT&amp;CK techniques, 7 detection rules, 5 advice groups" width="1200" height="675" loading="lazy">
  <figcaption>Google's report leans on behaviour and log events rather than throwaway infrastructure. Data: Google Threat Intelligence Group and Mandiant.</figcaption>
</figure>

## What should defenders do now?

- **Replace push MFA for admins.** Google recommends FIDO2 or WebAuthn hardware keys and its Advanced Protection Program. Push approval is exactly what COLD RELIC abused.
- **Gate new authenticators.** Require an existing admin or out-of-band check before a new passkey or MFA device is accepted, and alert on every admin enrolment.
- **Evict completely.** Google says one victim reset passwords but did not revoke sessions, and the attacker stayed. Revoke sessions, refresh tokens and OAuth grants in both Workspace and Entra ID, and remove unknown passkeys, backup codes and devices in the same change window. The same lesson shows up in our [Azure API Management credential rotation guide](/experimental/azure-api-management-vulnerability-apim-classic/).
- **Restrict Takeout.** Disable Google Takeout for users at the organisation level and monitor Customer Takeout logs.
- **Watch residential proxies.** Enrich sign-in logs with residential proxy and VPN reputation, and flag privileged logins from consumer ISPs.
- **Clean your drives.** Credentials stored in cloud documents widened the damage here. Cross-cloud DLP for passwords, rosters and .pst files helps.
- **Verify partners out of band.** If a known contact moves a conversation to a new messaging app and sends a document link, call them on a number you already have.

## What the report does not tell you

Google's write-up is a behaviour guide, not an indicator dump. It names two example ASNs and log event names but, in the parts we read, no domains, IP addresses or hashes. It also does not name the victims, their sectors or the messaging app, and it gives no count of other organisations hit. Treat claims that COLD RELIC hit any specific company as unconfirmed unless Google or the company says so.

The group's techniques are not new on their own. MFA fatigue, OAuth mail sync and passkey persistence have all been seen before, including in the token abuse behind the [1Password breach](/experimental/1password-breach-stolen-github-token/). The new part is the deliberate chaining: every breach becomes the pretext for the next.

## The bottom line

COLD RELIC shows that a cloud breach is also a breach of everyone who trusts your staff. Lock admin accounts to phishing-resistant keys, revoke everything during eviction rather than just resetting passwords, and verify any partner who suddenly reaches out on a new channel.

## Sources

- [Google Cloud: COLD RELIC, a case study in impersonation and compromise](https://cloud.google.com/blog/topics/threat-intelligence/cold-relic-a-case-study-in-impersonation-and-compromise)
- [The Hacker News: Russian COLD RELIC hackers use stolen Google Workspace data to breach second US organization](https://thehackernews.com/2026/11/russian-cold-relic-hackers-use-stolen.html)
- [Check Point Research: 23rd November threat intelligence report](https://research.checkpoint.com/2026/23rd-november-threat-intelligence-report/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
