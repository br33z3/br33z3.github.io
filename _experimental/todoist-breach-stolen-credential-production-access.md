---
title: "Todoist Breach: 27 Hours From One Credential to Production"
short_title: "Todoist Breach"
description: "The Todoist breach began with one stolen version control credential and reached production in 19 hours, exposing emails and SHA1 hashes for 6% of users."
date: 2026-11-29
order: 94
image: /assets/images/experimental/todoist-breach-stolen-credential-production-access.png
image_alt: "Todoist breach attack path from a stolen version control credential through automation workflows to production databases"
tags: [Todoist breach, data breach, CI/CD security, credential theft, cloud security, incident response, password hashes]
tldr:
  - "Todoist says an attacker first used a stolen version control credential at 14:04 UTC on 22 November 2026 and was flagged at 17:01 UTC the next day, about 27 hours later."
  - "The attacker modified automated workflows in three repositories, pulled an admin credential for the employee sign-in system, took over an employee account and reached production databases."
  - "About 6% of users lost email addresses, account creation dates and legacy salted SHA1 password hashes. Much smaller groups lost API and Slack tokens, secrets stored in tasks, and Outlook mailbox previews."
  - "No application code was changed, according to Todoist. How the first credential was stolen is still unconfirmed; the company's leading theory is a compromised employee device."
faq:
  - q: "Was Todoist hacked in November 2026?"
    a: "Yes. Todoist published a security incident notice on 24 November 2026 saying an attacker reached its production systems on 23 November and retrieved some customer information, starting from a stolen credential for its version control system."
  - q: "What data was stolen in the Todoist breach?"
    a: "About 6% of users had their email address, account creation date and a legacy salted SHA1 password hash taken. Around 0.003% lost API or Slack integration tokens, about 0.001% had content searched for secrets, and about 0.001% had connected Outlook mailboxes previewed."
  - q: "Do I need to change my Todoist password?"
    a: "Todoist reset the passwords of affected accounts and emailed those users from no-reply@notify.todoist.com. If you got that email, set a new password and change it anywhere you reused the old one. Todoist says users without an email need to do nothing."
  - q: "Were my Google or Apple passwords exposed in the Todoist breach?"
    a: "No. Todoist says Google and Apple account passwords were not affected. A password hash notice refers to a separate Todoist password set on the account."
  - q: "How did the attacker get into Todoist?"
    a: "With a stolen credential tied to Todoist's version control system. Todoist has not established how it was stolen and calls a compromised employee device its leading, unconfirmed theory. TechRadar suggested infostealer malware, but Todoist has not said that."
  - q: "Was Todoist's source code changed?"
    a: "Todoist says the attacker could read source code and modified automated workflows in three repositories, but its investigation found no changes to application code."
  - q: "How many people were affected by the Todoist breach?"
    a: "Todoist gives percentages, not counts. TechRadar estimated roughly three million people based on Todoist's claim of more than 50 million users, but that figure is the outlet's own estimate and Todoist has not confirmed it."
  - q: "Who was behind the Todoist breach?"
    a: "Nobody knows publicly. As of 26 November, TechRadar reported that no group had claimed the attack, the data had not appeared on the dark web and no ransom had been demanded."
---

At 14:04 UTC on 22 November 2026, someone used a stolen developer credential against Todoist's version control system. Nineteen hours later they were inside production databases, and Todoist's monitoring only noticed when an unexpected administrator account showed up the following afternoon.

In short: the Todoist breach was a credential theft that moved through automated workflows into the cloud, and it exposed email addresses and old SHA1 password hashes for about 6% of Todoist users, plus tokens, stored secrets and Outlook mailbox previews for a much smaller group. Todoist says no application code was changed.

* TOC
{:toc}

## What happened in the Todoist breach?

Todoist, the task manager made by Doist, published a notice on 24 November 2026 describing unauthorized access to its production systems on 23 November. It expanded the notice on 25 and 26 November with a minute-by-minute timeline in UTC.

The attacker started with one credential tied to Todoist's version control system. Todoist does not name the platform. With it, they changed automated workflows in three repositories and used those workflows to collect more credentials.

One of those was an administrative credential for Todoist's employee sign-in system. The attacker used it to change one employee's authentication settings, signed in to cloud infrastructure as that person, created extra accounts to keep access and then ran commands in production.

<figure>
  <img src="/assets/images/experimental/todoist-breach-stolen-credential-attack-chain.svg" alt="Eight-step Todoist breach attack chain from a stolen credential to production data export and containment." width="1200" height="675" loading="lazy">
  <figcaption>Every step after the first used a credential the attacker found along the way. Data: Todoist incident notice.</figcaption>
</figure>

## Why does this breach matter now?

Todoist is one of three software companies that disclosed incidents involving developer access in a single week. 1Password disclosed its GitHub token incident on 25 November, and SAP confirmed suspicious activity on 26 and 27 November amid reports of stolen GitHub tokens.

Todoist's notice is the most detailed of the three. It publishes timestamps for nearly every step, which makes it a useful case study in how quickly developer access turns into production access.

### What is a version control credential?

A version control credential is a password, token or key that lets a person or program read and change code in a repository host. In many companies the same repositories also hold the automation that deploys code, so this credential can reach far beyond the code itself.

### What is an automated workflow?

An automated workflow is a script stored in a repository that runs on its own when code changes, for example to test, build or deploy software. Workflows often hold secrets for cloud accounts, which is why the attacker targeted them.

## How did the attack unfold, step by step?

Todoist's own timeline gives the clearest picture. All times below are UTC, as Todoist states them.

### Stage 1: workflows become a credential pump (22 November)

At 14:04 on 22 November the stolen credential was first used, and the attacker began modifying automated workflows. Todoist says they could read source code during this time.

Changing a workflow, rather than the product code, is a quiet move. The workflow runs with its own permissions and can be told to hand over whatever secrets it can see.

### Stage 2: from automation to identity (early 23 November)

At 06:06 on 23 November the attacker obtained an administrative credential for the employee sign-in system through an infrastructure automation workflow. Between 06:33 and 06:54 they changed an employee's authentication settings and signed in to cloud infrastructure as that employee.

At 08:20 to 08:22 they created additional accounts to keep access. This is persistence: a way back in even if the first credential is revoked.

### Stage 3: production and data theft (23 November)

From 09:08 the attacker accessed production databases and ran commands in production. Between 12:45 and 12:51 they exported and downloaded account records.

From 13:05 until 17:12 they ran targeted queries for account tokens, read connected Outlook mailboxes and searched some Todoist content for credentials.

### Stage 4: detection and containment

At 17:01 Todoist's security monitoring flagged an unexpected administrator account. Between 17:10 and 17:42 the team disabled an attacker-created access key in the main production account, removed the attacker's accounts and restricted remote command execution.

<figure>
  <img src="/assets/images/experimental/todoist-breach-stolen-credential-timeline.svg" alt="Timeline of the Todoist breach from first credential use on 22 November to the public notice on 24 November." width="1200" height="675" loading="lazy">
  <figcaption>Detection came almost 27 hours after the stolen credential was first used. Data: Todoist incident notice.</figcaption>
</figure>

## What data was taken in the Todoist breach?

Todoist splits affected users into four groups with what it calls minimal overlap. It gives percentages, not counts.

| Group | Share of users | What the attacker got |
|-------|----------------|-----------------------|
| Account records | About 6% | Email address, account creation date, legacy salted SHA1 password hash |
| Tokens | About 0.003% | Todoist API tokens and Slack integration tokens; for some, project, task and comment data read through the API |
| Stored secrets | About 0.001% | Excerpts of tasks, comments, attachment names and project details that matched credential searches |
| Outlook add-in | About 0.001% | Subjects, senders, first 255 characters of messages and attachment names from connected mailboxes |

<figure>
  <img src="/assets/images/experimental/todoist-breach-stolen-credential-key-numbers.svg" alt="Four headline numbers from the Todoist breach, including 6% of users and three modified repositories." width="1200" height="675" loading="lazy">
  <figcaption>The large group lost account metadata; the small groups lost the data that is most useful to a thief. Data: Todoist.</figcaption>
</figure>

### Why do SHA1 hashes matter?

A password hash is a scrambled form of a password that a service stores instead of the password itself. Salted SHA1 is an old, fast scheme, and fast hashes are easier to guess offline than modern slow ones.

Todoist says these hashes belonged to accounts whose passwords had not changed since SHA1 was in use more than a decade ago. It admits it should have retired SHA1 support sooner and says it has now done so. BreachNews reports, citing Todoist's CEO, that most of those accounts are inactive.

### What were the secret searches looking for?

Todoist lists search terms that point at cryptocurrency: seed phrase, mnemonic, private key, wallet and xprv. Excerpts were limited to between 200 and 700 characters per match. BreachNews adds that patterns for cloud, AI and payment service keys were also searched.

### What happened in the Outlook mailboxes?

For users of the Todoist for Outlook add-in, the attacker previewed the 10 most recent messages in selected mailboxes and ran keyword searches returning 25 or 50 results each. Todoist says full message bodies were not requested. It disabled the add-in at 05:06 UTC on 24 November.

## Who is affected and how do you check?

Todoist says it emailed every affected user from no-reply@notify.todoist.com, and that each email states which groups applied to that account. If you received no email, Todoist says there is nothing to do.

How many people that means is unclear. TechRadar estimated roughly three million, working from Todoist's claim of more than 50 million users. That is the outlet's own arithmetic, and BreachNews notes Todoist has not given a count.

Google and Apple passwords were not affected, according to Todoist's FAQ. A password hash notice refers to a separate Todoist password on the account.

## How did the attacker get the first credential?

Nobody has said for certain. Todoist states it has not established how the credential was obtained, and its leading theory is that an employee's device may have been compromised.

TechRadar went further and wrote that the employee was most likely hit by infostealer malware. Todoist's own notice does not say that, so treat it as a reasonable guess rather than a finding. No group has claimed the attack, and as of 26 November TechRadar reported no dark web listing and no ransom demand.

## How does the Todoist breach compare with 1Password and SAP?

All three incidents began with developer access and became public within days of each other. They ended in different places.

| | Todoist | 1Password | SAP |
|---|---------|-----------|-----|
| Disclosed | 24 Nov 2026 | 25 Nov 2026 | 26-27 Nov 2026 |
| Entry point | Stolen version control credential | Employee GitHub account token | Reported stolen GitHub tokens (not confirmed by SAP) |
| Code changed? | Workflows yes, application code no | Malicious code pushed to backend services | Reported, not confirmed |
| Customer data | Emails, SHA1 hashes, tokens, mailbox previews | Account metadata, no vault contents | No evidence of customer business data access, per SAP |
| Detail published | Minute-level timeline | Summary, root cause pending | Little |

Our earlier breakdowns cover the [1Password breach and its stolen GitHub token](/experimental/1password-breach-stolen-github-token/) and [SAP's Project Granite response](/experimental/sap-project-granite-github-token-breach/). The workflow abuse at Todoist also resembles the [wfx-loot GitHub Actions secret stealer](/experimental/wfx-loot-github-actions-secret-stealer/), where poisoned workflows were used to steal CI secrets at scale.

## How do you detect an attack like this?

Todoist did not publish indicators of compromise or MITRE ATT&CK mappings. Its notice does name the behaviours that gave the attacker away or would have, and those translate directly into detections.

### Log sources worth watching

1. **Repository audit logs.** Alert on edits to workflow files, especially from accounts that rarely touch them or outside working hours.
2. **CI run logs.** Flag workflow runs that print, upload or send secrets, and runs triggered from unusual branches.
3. **Identity provider admin logs.** Changes to another user's authentication settings, such as a new MFA method or a reset, deserve an immediate review.
4. **Cloud audit logs.** New users, new access keys and new admin accounts are high-signal events. Todoist's own detection came from exactly this.
5. **Database and remote command logs.** Bulk exports and interactive commands in production from human accounts are rare in a well-run environment.
6. **OAuth and add-in telemetry.** Watch mailbox API calls made through third-party add-ins for unusual volume or keyword searches.

### A behaviour mapping, by us

These ATT&CK techniques are our own mapping of what Todoist describes, not Todoist's: Valid Accounts (T1078), Unsecured Credentials (T1552), Account Manipulation (T1098), Create Account: Cloud Account (T1136.003), Data from Information Repositories (T1213) and Remote Email Collection (T1114.002).

<figure>
  <img src="/assets/images/experimental/todoist-breach-stolen-credential-durations.svg" alt="Bar chart comparing Todoist breach phase durations, from a 6-minute export to 1,617 minutes before detection." width="1200" height="675" loading="lazy">
  <figcaption>The export took six minutes; finding the intruder took more than a day. Data: Todoist incident notice.</figcaption>
</figure>

## What should defenders and users do?

### If you are a Todoist user

1. Follow the instructions in any email from no-reply@notify.todoist.com. Todoist says it will never ask for your password or ask you to install software.
2. If your password was disabled, set a new one, and change it on every other site where you reused it.
3. Replace any Todoist API token used in scripts with a new one, and reconnect Slack or the Outlook add-in if prompted.
4. Revoke and replace any API keys, recovery phrases or other secrets you stored in tasks, comments or projects. Deleting the text does not cancel a copy the attacker may hold.
5. Restrict or replace shared file links in your projects that let anyone with the link open a file.

### If you run engineering infrastructure

Todoist's list of changes reads like a checklist. In priority order:

1. Restrict which changes can trigger sensitive infrastructure workflows, so editing a workflow file does not hand over production secrets.
2. Tighten permissions for developer automation and remove admin-level credentials from anything a workflow can read.
3. Enforce short credential lifetimes. Todoist moved relevant tokens to a short time-to-live on 24 November.
4. Alert on new cloud admin accounts and access keys, and on changes to another user's authentication settings.
5. Add automated review for changes that could expose credentials or private data. Todoist added this check at 20:27 UTC on 24 November.
6. Retire legacy password hashing and force a reset for accounts still on it.

## What is still unknown?

Several questions remain open in the public record:

- **The first credential.** Device compromise is a theory, not a finding, and TechRadar's infostealer suggestion is not confirmed by Todoist.
- **The platforms.** Todoist names neither its version control host nor its cloud provider.
- **The numbers.** No absolute counts have been published for any group.
- **The investigators.** Neither the notice nor TechCrunch mentions law enforcement or an outside forensics firm.
- **A small date mismatch.** Todoist's update log says the notice went live at 16:11 UTC on 24 November, while its timeline row says 17:11.

## The bottom line

The Todoist breach shows that the shortest path to customer data often runs through the automation that builds software, not the software itself. One stolen credential became production access in 19 hours because each workflow handed over the next key. Lock down who can change workflows and what those workflows can see, and alert the moment a new admin appears.

## Sources

- Todoist, [Security incident in November 2026](https://www.todoist.com/help/articles/security-incident), first published 24 November 2026, updated 25 and 26 November 2026
- TechCrunch (Ivan Mehta), [Todoist confirms 6% of customers' details were stolen in data breach](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/), 25 November 2026
- TechRadar (Sead Fadilpasic), [Todoist confirms data breach, says 6 percent of customers' details were stolen](https://www.techradar.com/pro/security/todoist-confirms-data-breach-says-6-percent-of-customers-details-were-stolen-including-email-ids-and-account-info), 26 November 2026
- BreachNews, [Todoist data breach exposes password hashes for about 6% of users](https://breachnews.com/breaches/todoist-data-breach-password-hashes-6-percent-users/), 26 November 2026
- Privacy Guides, [Data Breach Roundup (Nov 20 - 26, 2026)](https://www.privacyguides.org/news/2026/11/27/data-breach-roundup-nov-20-26-2026/), 27 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
