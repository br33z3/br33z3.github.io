---
title: "pCloud Pass Breach: Third Password Manager Hit in November"
short_title: "pCloud Pass Breach"
description: "The pCloud Pass breach exposed user emails and set off 'new device' alerts on 27 November 2026, the third password manager incident in 24 days."
date: 2026-11-29
order: 88
image: /assets/images/experimental/pcloud-pass-breach-password-manager-attack.png
image_alt: "pCloud Pass breach: new device alerts, exposed email addresses and the third password manager incident of November 2026"
tags: [pCloud Pass breach, pCloud, password managers, data breach, phishing, incident response, zero-knowledge encryption]
tldr:
  - "pCloud confirmed on 27 November 2026 that an attack on its pCloud Pass password manager exposed 'a small number' of user email addresses and led to login attempts."
  - "Users first noticed through emails about a new device called 'pd' signing in, some with 2FA on, from IP addresses users linked to pCloud's own network in Luxembourg."
  - "pCloud says vault contents stay encrypted with the master password and that its cloud storage was not affected. It has not said how many users were hit, how attackers got in, or whether encrypted vaults were copied."
  - "It is the third password manager incident in November 2026, after mSecure (encrypted database copied) and 1Password (customer account data taken through a GitHub account)."
faq:
  - q: "Was pCloud Pass hacked?"
    a: "Yes. On 27 November 2026 pCloud confirmed a cyber attack targeting pCloud Pass, its password manager. The company says it contained the attack, that a small number of user email addresses were exposed and that login attempts were made on those accounts."
  - q: "Were my pCloud Pass passwords stolen?"
    a: "pCloud says no one can read vault contents without the master password, which it does not store. It has not said whether encrypted vault files were accessed or copied, so that question is still open."
  - q: "Why did I get a pCloud Pass new device alert?"
    a: "pCloud says its system automatically emailed every address involved in the login attempts. Users reported alerts naming a device called 'pd', including some who had 2FA enabled and some who say they never used pCloud Pass."
  - q: "Was pCloud cloud storage affected?"
    a: "No, according to pCloud. The company says the incident was limited to pCloud Pass and did not affect pCloud cloud storage."
  - q: "Should I change my pCloud Pass master password?"
    a: "pCloud has not required a reset. Changing it from a trusted device is a sensible step if your master password is short, reused or based on a name, date or dictionary word, because an encrypted vault copy could be attacked offline."
  - q: "How many users were affected by the pCloud Pass breach?"
    a: "pCloud has only said 'a small number' of email addresses were exposed. No count, start date, entry point or duration has been published."
  - q: "Which other password managers were breached in November 2026?"
    a: "mSecure warned users on 3 November 2026 that an encrypted copy of a database was taken, and 1Password disclosed on 25 November that an attacker used an employee's GitHub account to take customer account data. 1Password says vaults were not affected."
---

People who had never opened pCloud Pass woke up to emails saying a new device had signed in to it. A few days later pCloud confirmed what Reddit had already worked out: its password manager had been attacked.

In short: the pCloud Pass breach, confirmed on 27 November 2026, exposed "a small number" of user email addresses and led to login attempts on those accounts. pCloud says encrypted vault contents cannot be read without the master password, but it has not said how attackers got in or whether vault files were copied. It is the third password manager incident in 24 days.

* TOC
{:toc}

## What happened in the pCloud Pass breach?

pCloud, a Swiss cloud storage company, confirmed that a cyber attack targeted pCloud Pass and was "promptly contained" by its team. The statement came in replies to Reddit users and posts on the company's X account on 27 November 2026, as reported by BleepingComputer, The Hacker News and BreachNews.

According to pCloud, two things happened: some pCloud Pass user email addresses were exposed, and login attempts were made against those accounts. Its system then sent an automatic notification to each affected address.

pCloud says the incident was limited to pCloud Pass. Its main cloud storage product, which the company says serves more than 24 million users in over 130 countries, was not affected.

### Who is pCloud?

pCloud is a Switzerland-based cloud storage provider that began in 2013 and trades as pCloud International AG. Its core product is file storage with optional client-side encryption.

pCloud Pass is a separate password manager the company launched in 2022. Beinsure dates the launch to September 2022. It stores credentials, payment details and secure notes and runs on desktop, mobile and as browser extensions.

## How did users find out?

Users found out before any announcement. Customers began posting on Reddit after receiving emails saying a new device had connected to their pCloud Pass account.

Several details in those reports stood out, as BleepingComputer and The Hacker News documented:

- Some users received the alert even though two-factor authentication (2FA, a second login step such as an app code) was enabled.
- Some recipients said they had never used pCloud Pass at all.
- One person got an alert at an address tied to a storage account they had asked pCloud to delete almost a year earlier.
- Every case The Hacker News saw named an unfamiliar device called "pd".
- The logins came from 45.131.244.7 and, per The Hacker News, also 45.131.247.10. Users said both belong to pCloud's own infrastructure in Luxembourg. BleepingComputer noted it did not verify that ownership.

<figure>
  <img src="/assets/images/experimental/pcloud-pass-breach-password-manager-attack-user-reports.svg" alt="Five-step flow of what pCloud Pass users saw, from new device alert to pCloud's confirmation." width="1200" height="675" loading="lazy">
  <figcaption>Users pieced together the incident from alert emails before pCloud said anything. Data: Reddit users via BleepingComputer and The Hacker News.</figcaption>
</figure>

### The QA hostname in the alert email

The alert emails had an "Open settings" button meant for users who did not recognise the sign-in. A Reddit user found that the link went through a tracking URL and ended at passqa1.pcloud.com. BleepingComputer confirmed this in a copy of the notification it received.

A QA (quality assurance) environment is a test copy of a service used before changes go live. A production security email pointing to one is unusual. pCloud has not explained it, and no source links it to how the attack worked. It may be a simple template mistake; it may not. Readers should treat it as an open question, not evidence.

## What was exposed, and what was not?

pCloud's description of the impact is short. Here it is next to what the company has not addressed.

| pCloud says | pCloud has not said |
|-------------|---------------------|
| A small number of Pass email addresses were exposed | How many addresses |
| Login attempts were made on those accounts | Whether any login succeeded |
| The attack was promptly contained | When it started or how long it lasted |
| Vault data needs the master password to read | Whether encrypted vault files were accessed or copied |
| pCloud cloud storage was not affected | How attackers got in |
| pCloud never asks for the master password or recovery words | Why alerts reached non-users and deleted accounts |

pCloud also commented that advances in AI are speeding up the discovery of software vulnerabilities. Every outlet that reported this, including BleepingComputer and BreachNews, stresses that pCloud did not say AI was used in this attack or name any flaw.

## Why are the vaults supposed to be safe?

pCloud Pass uses a zero-knowledge design. Zero-knowledge encryption means data is encrypted on your own device with a key derived from your master password, so the provider only ever stores scrambled data it cannot read.

pCloud says the master password is never stored on its servers and that without it, "no one – not even us – can read your data." Beinsure, citing pCloud's technical documentation, reports that Pass uses 256-bit AES with PBKDF2 and HMAC-SHA256. We could not confirm those specifics on pCloud's own Pass pages, which did not render readable text.

PBKDF2 (Password-Based Key Derivation Function 2) is a method that turns a password into an encryption key slowly on purpose, so each guess costs an attacker time.

### Where the guarantee stops

Zero-knowledge protects the contents of a vault. It does not protect the email address, account identifiers or the fact that you use the service, because the provider needs those to run your account.

It also cannot protect a vault from an offline attack if a copy is stolen and the master password is weak. That is why the unanswered question about vault copies matters more than anything else in pCloud's statement.

<figure>
  <img src="/assets/images/experimental/pcloud-pass-breach-password-manager-attack-vault-risk.svg" alt="Flow showing how a stolen encrypted vault copy can be guessed offline when the master password is weak." width="1200" height="675" loading="lazy">
  <figcaption>Encryption holds only as long as the master password does once a vault copy leaves the provider. Concept based on the LastPass and mSecure cases.</figcaption>
</figure>

## Is this the third password manager breach this month?

Yes. The pCloud Pass breach is the third incident at a password manager vendor in November 2026, as The Hacker News and BleepingComputer both point out.

<figure>
  <img src="/assets/images/experimental/pcloud-pass-breach-password-manager-attack-timeline.svg" alt="Timeline of the mSecure, 1Password and pCloud Pass incidents between 3 and 28 November 2026." width="1200" height="675" loading="lazy">
  <figcaption>Three password manager vendors disclosed incidents within 24 days. Data: BleepingComputer, 1Password, pCloud.</figcaption>
</figure>

### mSecure (3 November)

mSeven Software, maker of mSecure, sent customers a security notice on 3 November 2026, reported by BleepingComputer the next day. In a support response a customer copied to mSecure's forum, the company said an unauthorised actor obtained an encrypted copy of a database holding data on current and former users who synced with mSecure Cloud.

mSeven said it had no evidence the actor accessed the information inside. It still told users to change passwords, reset or re-enrol 2FA and replace passkeys. It has not said how the attacker got in.

### 1Password (25 November)

1Password disclosed on 25 November that an attacker used an employee's corporate GitHub account to push malicious code to backend services and download customer account data. The company says vaults, vault keys and recovery keys were never reachable. We covered the details in our breakdown of [the 1Password breach and the stolen GitHub token](/experimental/1password-breach-stolen-github-token/).

### How the three compare, plus LastPass 2022

| | mSecure (Nov 2026) | 1Password (Nov 2026) | pCloud Pass (Nov 2026) | LastPass (2022) |
|---|---|---|---|---|
| Disclosed | 3 Nov | 25 Nov | 27 Nov | Aug to Dec 2022 |
| Entry point | Not disclosed | Employee GitHub account | Not disclosed | Compromised engineer laptop, then a DevOps engineer via vulnerable third-party software |
| Account data | Encrypted database copy | Names, emails, IDs, tokens | Some email addresses | Names, emails, billing, phone, IPs |
| Encrypted vaults copied? | Encrypted database taken | No, per 1Password | Not stated | Yes, a backup of all customer vault data |
| User action asked | Change passwords, 2FA, passkeys | None required | None required, watch for phishing | Recommended actions published March 2023 |

LastPass is the case everyone remembers, for good reason. Its December 2022 notice confirmed that an attacker copied a backup of customer vault data. Usernames, passwords and notes were encrypted with 256-bit AES, but website URLs were stored in plain text. LastPass said it used 100,100 PBKDF2 iterations by default.

<figure>
  <img src="/assets/images/experimental/pcloud-pass-breach-password-manager-attack-key-numbers.svg" alt="Four headline figures from the pCloud Pass breach and the wider November 2026 password manager incidents." width="1200" height="675" loading="lazy">
  <figcaption>The most important number, how many pCloud Pass users were affected, has not been published. Data: pCloud, BleepingComputer, The Hacker News.</figcaption>
</figure>

## Who is affected, and how can you check?

Anyone who received a pCloud Pass new device or login alert around 27 November 2026 should assume their address was in the exposed set. pCloud says it emailed every affected address automatically.

To check your own exposure:

1. Search your inbox for pCloud Pass alerts from late November 2026. Read them, but do not click their buttons.
2. Open pCloud Pass from the official app, or type the address yourself, and review the list of recognised devices. Remove anything you do not know, especially a device named "pd".
3. Confirm 2FA is turned on and that your recovery codes are stored safely.
4. If you never used Pass but got an alert, your email address is still in play for phishing even if no vault exists.

## How should defenders detect follow-on attacks?

The realistic next step for an attacker holding a list of password manager users is phishing, not cryptography. BreachNews notes that confirmed follow-on campaigns have not been reported, but exposed addresses make impersonation easy.

For security teams whose staff use pCloud Pass, watch for:

- **Email gateway logs:** messages that mention pCloud Pass, a "security check", "new device" or "verify your vault", especially from look-alike domains or with links that do not point to pcloud.com.
- **Help desk and phone calls:** callers claiming to be pCloud support. pCloud says it will never ask for a master password or recovery words by email, phone or chat. Our analysis of [Com vishing attacks posing as IT help desks](/experimental/com-vishing-attacks-bling-libra-unit-42/) shows how effective those calls can be.
- **Identity provider sign-in logs:** unusual logins on accounts whose passwords were stored in Pass, which could signal a vault was opened.
- **Proxy and DNS logs:** visits to newly registered domains containing "pcloud" or "pass".

The sources publish no malware, ATT&CK mapping or indicator list beyond the two IP addresses users reported, and those appear to belong to pCloud itself, so blocking them is not useful.

## What should you do now?

In priority order:

1. **Do not trust links in password manager emails this month.** Open the app or type the address yourself. This applies to pCloud, mSecure and 1Password users alike.
2. **Never share your master password, recovery words or 2FA codes.** pCloud says it will never ask for them.
3. **Change a weak master password from a trusted device.** If it is short, reused, or built from a name, date or dictionary word, replace it with a long unique passphrase. If an encrypted copy was taken, the new password does not protect that copy, so also do step 4.
4. **Rotate your most valuable stored credentials if your master password was weak.** Start with email, banking, cloud and admin accounts.
5. **Review recognised devices and turn on 2FA.** Remove unknown sessions.
6. **Organisations: tell staff first.** A short internal notice that names the real alert and warns about fakes beats any filter rule.

## What is still unknown?

Several important questions remain open as of 29 November 2026:

- **Were encrypted vaults copied?** pCloud has not confirmed or denied it. Sources disagree in tone: The Arabian Post says pCloud did not explicitly clarify, while BreachNews calls it a long-term risk to watch.
- **Did any login succeed?** pCloud says attempts were made. Some users saw an unknown device listed in their sessions; others saw nothing.
- **Was 2FA bypassed?** Alerts reached accounts with 2FA on, but pCloud has not said whether any second factor was defeated.
- **Why did non-users get alerts?** This suggests the attacker reached a list of addresses broader than active Pass users, but pCloud has not explained it.
- **Why did the alert link point to a QA host?** Unexplained.
- **How did the attacker get in, and when?** Not disclosed. The Hacker News said it had asked pCloud for comment.

## The bottom line

The pCloud Pass breach looks small on paper: some email addresses and failed or unclear login attempts. But pCloud has not answered the one question that decides the real risk, whether encrypted vaults were copied, and three password manager vendors have now been hit in under a month. Treat every password manager email with suspicion, make sure your master password could survive an offline attack, and wait for pCloud's full account before calling this a near miss.

## Sources

- BleepingComputer (Lawrence Abrams), [pCloud confirms password manager hack after suspicious login alerts](https://www.bleepingcomputer.com/news/security/pcloud-confirms-password-manager-hack-after-suspicious-login-alerts/), 27 November 2026
- The Hacker News (Ravie Lakshmanan), [pCloud Password Manager Hit by Cyber Attack Involving Email Address Exposure and Login Attempts](https://thehackernews.com/2026/11/pcloud-password-manager-hit-by-cyber.html), 28 November 2026
- BreachNews, [pCloud Pass password manager breach](https://breachnews.com/breaches/pcloud-pass-password-manager-breach/), 28 November 2026, updated 29 November 2026
- Beinsure, [pCloud confirms password manager cyberattack exposing user email addresses](https://beinsure.com/news/pcloud-confirms-password-manager-cyberattack-exposing-user-email-addresses/), 28 November 2026
- The Arabian Post, [pCloud discloses cyberattack on password management service](https://thearabianpost.com/pcloud-discloses-cyberattack-on-password-management-service/), 29 November 2026
- pCloud, [home page](https://www.pcloud.com/) and [blog](https://blog.pcloud.com/), accessed 29 November 2026
- BleepingComputer (Lawrence Abrams), [mSecure password manager hack prompts password reset warnings](https://www.bleepingcomputer.com/news/security/msecure-password-manager-hack-prompts-password-reset-warnings/), 4 November 2026
- mSecure support forum, [customer-shared support response](https://support.msecure.com/en/support/discussions/topics/36000039016), November 2026
- 1Password, [Update on a security incident involving 1Password's backend systems](https://1password.com/blog/update-on-nov-2026-security-incident), 25 November 2026
- LastPass, [Notice of recent security incident](https://blog.lastpass.com/2022/12/notice-of-recent-security-incident/), 22 December 2022
- LastPass, [Security incident update and recommended actions](https://blog.lastpass.com/2023/03/security-incident-update-recommended-actions/), 1 March 2023

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
