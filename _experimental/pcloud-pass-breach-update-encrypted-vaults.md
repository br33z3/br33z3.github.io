---
title: "pCloud Pass Breach Update: Encrypted Vaults Were Exposed"
short_title: "pCloud Vault Update"
description: "pCloud Pass breach update: pCloud now says attackers could see emails and a fully encrypted copy of Pass vault data. What changed and what to do now."
date: 2026-12-03
order: 253
image: /assets/images/experimental/pcloud-pass-breach-update-encrypted-vaults.png
image_alt: "pCloud Pass breach update showing that attackers could see email addresses and encrypted vault copies"
tags: [pCloud Pass breach, pCloud, password managers, encrypted vault, offline cracking, incident response]
tldr:
  - "pCloud first said on 27 November 2026 that only 'a small number' of pCloud Pass email addresses were exposed. A follow-up notice, reported by SecurityWeek on 30 November, says attackers could also see a fully encrypted copy of users' Pass data."
  - "pCloud says the vault copy is unreadable without each user's master password, which it never receives or stores. It has not named the vulnerability, the number of affected users or its key derivation settings."
  - "An encrypted vault in an attacker's view changes the risk: guesses against it happen offline, where login limits and two-factor authentication do not apply. A long, unique master password is what protects you."
  - "pCloud advises changing a master password that is reused anywhere, changing passwords for important accounts, and resetting pCloud Pass two-factor authentication by turning it off and on again."
faq:
  - q: "Were pCloud Pass vaults stolen?"
    a: "pCloud's follow-up notice says attackers could see a fully encrypted copy of users' pCloud Pass data. TEISS describes the data as copied, while pCloud and most outlets use 'could see' or 'accessed'. pCloud has not said whether vault files were downloaded."
  - q: "Can hackers read my pCloud Pass passwords?"
    a: "Not without your master password, according to pCloud. Vault data is encrypted on your device with a key from the master password, which pCloud says it never receives or stores. A weak or reused master password is the main way that protection could fail."
  - q: "Should I change my pCloud Pass master password?"
    a: "pCloud says to change it if you use it anywhere else. Because an encrypted copy was exposed, changing a short or guessable master password is also sensible, but remember a new password does not re-protect a copy taken before the change."
  - q: "How many pCloud Pass users were affected?"
    a: "pCloud has not published a number. Its only description is 'a small number' of users, from its first statement on 27 November 2026."
  - q: "How did attackers get into pCloud Pass?"
    a: "pCloud says it fixed the vulnerability that was used but has not named it. heise online reported on 1 December 2026 that the company had not said which vulnerability was exploited."
  - q: "Was pCloud cloud storage affected?"
    a: "No, according to pCloud. The company says the attack was limited to pCloud Pass and did not reach its cloud storage service."
  - q: "Why do I need to reset pCloud Pass two-factor authentication?"
    a: "pCloud advises users who already had 2FA on to turn it off and on again with a new authenticator setup and to save the new backup codes. The company has not explained the technical reason."
  - q: "Is the pCloud Pass breach like the LastPass breach?"
    a: "Partly. In 2022 LastPass confirmed that an attacker copied a backup of encrypted customer vaults, which also contained unencrypted website URLs. pCloud says attackers could see an encrypted copy of Pass data but has not described the vault format or what, if anything, was stored unencrypted."
---

pCloud's first word on its password manager breach was that "a small number" of email addresses leaked and some logins were attempted. Days later, its own notice told users that attackers could also see a fully encrypted copy of their pCloud Pass data.

The pCloud Pass breach update in one sentence: on 27 November 2026 attackers reached the systems behind pCloud Pass, the password manager from Swiss-based pCloud, and a follow-up notice first reported by SecurityWeek on 30 November 2026 says they could see users' email addresses and an encrypted copy of their vault data. pCloud says the vaults cannot be read without each user's master password. Whether that holds depends on how strong your master password is.

* TOC
{:toc}

## What changed in the pCloud Pass breach?

The scope grew. On 27 November pCloud replied on Reddit that a small number of pCloud Pass user email addresses were exposed and that login attempts were made. That was the version we covered in our [first report on the pCloud Pass breach](/experimental/pcloud-pass-breach-password-manager-attack/), which flagged one unanswered question above all others: were encrypted vaults touched?

pCloud has now answered it. According to the notice quoted by BleepingComputer, attackers "could see your account's email address (readable)" and a fully encrypted copy of the user's pCloud Pass data, which pCloud calls unreadable.

SecurityWeek reported the new notice on 30 November, heise online on 1 December, BleepingComputer on 2 December and TEISS on 3 December. heise says pCloud sent it by email to affected customers; Help Net Security says it also appeared on Reddit.

<figure>
  <img src="/assets/images/experimental/pcloud-pass-breach-update-encrypted-vaults-timeline.svg" alt="Timeline of the pCloud Pass breach from the 27 November attack to the encrypted vault notice and 2FA advice" width="1200" height="675" loading="lazy">
  <figcaption>The incident was stopped on 27 November, but the account of what attackers could see widened over the following days. Data: pCloud notices via SecurityWeek, heise and BleepingComputer.</figcaption>
</figure>

### Statement against statement

| | First statement (27 November) | Follow-up notice (by 30 November) |
|---|---|---|
| Channel | pCloud reply on Reddit | Email to affected customers, also posted on Reddit |
| Email addresses | A small number exposed | Visible to attackers, readable |
| Vault data | Not mentioned | Fully encrypted copy visible, unreadable per pCloud |
| Login activity | Login attempts made | Not repeated in quoted text |
| Data compromised? | Help Net quotes pCloud saying user data was not compromised | Master passwords not compromised |
| Vulnerability | Not mentioned | Fixed, not named |

## What is pCloud Pass?

pCloud Pass is the password manager sold by pCloud, a cloud storage company that BleepingComputer and heise describe as based in Switzerland; its website footer names pCloud International AG. SecurityWeek describes Pass as using zero-knowledge encryption for passwords, card data and notes.

Zero-knowledge encryption means the provider stores your data only in encrypted form and never holds the key. In pCloud's words, quoted by heise, the master password is something "pCloud never receives or stores".

That design is exactly why the follow-up notice matters. Zero-knowledge protects the contents of a vault. It does not stop someone who obtains the encrypted file from trying to guess the password that unlocks it.

## What exactly did the attackers see?

According to pCloud's notice, two things: each affected account's email address in readable form, and a fully encrypted copy of that account's pCloud Pass data.

pCloud says the master passwords were not compromised and that the encrypted copy cannot be read with decryption means available today. It also says the attack stayed inside pCloud Pass and did not reach its cloud storage service.

### Seen, accessed or copied?

The sources do not use the same verb, and the difference matters.

- pCloud's notice says attackers "could see" the data.
- BleepingComputer and heise say attackers accessed or gained access to an encrypted copy.
- TEISS says attackers "copied encrypted versions of their vault data".

No source quotes pCloud confirming that vault files were downloaded. For planning purposes, treat any data an attacker could see as data they may have kept. That is the safe assumption for every affected user.

### What pCloud has not said

pCloud has not published the number of affected users, the vulnerability that was exploited, the encryption algorithm, the key derivation function or its settings, or whether any field inside a vault (such as website addresses) is stored unencrypted. We looked for a pCloud Pass security page with those details during this research and found none readable.

## How did users find out?

Through alerts, not an announcement. SecurityWeek reports that late in the week of 27 November, users posted on Reddit about emails warning that a new device had connected to their pCloud Pass accounts. One device was named "pd" and came from pCloud IP addresses.

Some of those users had two-factor authentication (2FA) turned on, which means a second code is needed on top of the password. SecurityWeek says they still received the new-device emails, although no suspicious device was added. pCloud told users on Reddit that its system sends a notification automatically to each affected address.

Help Net Security quotes one Reddit commenter claiming the attackers "SUCCESSFULLY logged in" despite 2FA, and another user who traced a Luxembourg IP address in an alert back to pCloud itself. These are user claims. pCloud's notice describes access to its systems, not confirmed logins to individual accounts.

### The two-factor code outage

After pCloud signed out every active session, many users had to log back in at once. BleepingComputer reports that some waited hours for SMS verification codes; pCloud said a surge in code requests overwhelmed its systems and that codes should now arrive normally.

## Why does an encrypted vault copy still matter?

Because guessing moves offline. An offline attack is one where the attacker works on a copy of the encrypted data on their own hardware, instead of trying passwords against pCloud's login page.

Online, a service can slow attackers with rate limits, lockouts and 2FA. Offline, none of those exist. TEISS makes the same point in its coverage: login limits and 2FA do not slow offline cracking.

<figure>
  <img src="/assets/images/experimental/pcloud-pass-breach-update-encrypted-vaults-offline-risk.svg" alt="Four-step flow showing how an exposed encrypted vault can be guessed offline when the master password is weak" width="1200" height="675" loading="lazy">
  <figcaption>Once a vault copy leaves the provider, only the master password and the key derivation settings stand between the attacker and the contents. Concept based on pCloud's notice and the 2022 LastPass case.</figcaption>
</figure>

### What is key derivation, and why does it decide the outcome?

A key derivation function (KDF) turns your master password into the encryption key, and is deliberately slow so that each guess costs real computing time. The setting that controls the slowness is called the work factor or iteration count.

The OWASP Password Storage Cheat Sheet explains that a higher work factor makes each hash more expensive and so cuts the number of guesses per second an attacker can make. Its current minimums include:

| Algorithm | OWASP minimum recommendation |
|---|---|
| Argon2id | 19 MiB of memory, 2 iterations, 1 degree of parallelism |
| scrypt | Cost 2^17, block size 8, parallelism 1 |
| PBKDF2-HMAC-SHA256 | 600,000 iterations |
| PBKDF2-HMAC-SHA512 | 220,000 iterations |
| bcrypt | Work factor 10 or more |

pCloud has not said which of these, if any, protects pCloud Pass vaults, or with what settings. Until it does, nobody outside pCloud can estimate how long a weak master password would hold.

## How does this compare with the LastPass breach?

The closest precedent is LastPass. In its notice of 22 December 2022, LastPass confirmed that an attacker copied a backup of customer vault data from a cloud storage environment, using access keys taken after an earlier incident in August 2022.

LastPass said the vaults used 256-bit AES encryption with a key derived from each user's master password, with 100,100 PBKDF2 iterations in its implementation and a 12-character minimum master password since 2018. The copied backup also held unencrypted data such as website URLs.

<figure>
  <img src="/assets/images/experimental/pcloud-pass-breach-update-encrypted-vaults-pbkdf2.svg" alt="Bar chart comparing LastPass 2022 PBKDF2 iterations with current OWASP minimums for SHA-256 and SHA-512" width="1200" height="675" loading="lazy">
  <figcaption>LastPass protected vaults with 100,100 PBKDF2 iterations in 2022, a sixth of today's OWASP minimum for SHA-256; pCloud has published no figure to compare. Data: LastPass notice (2022), OWASP Password Storage Cheat Sheet.</figcaption>
</figure>

| | LastPass (2022) | pCloud Pass (2026) |
|---|---|---|
| Vault data exposed | Backup copied | Encrypted copy visible to attackers |
| Unencrypted vault fields | Website URLs among others | Not disclosed |
| Encryption disclosed | 256-bit AES, PBKDF2 100,100 iterations | Not disclosed |
| Account data exposed | Names, billing and email addresses, phone numbers, IPs | Email addresses |
| Users affected | Customer vault backup | "A small number", no figure |
| Advice at disclosure | No action for most users | Change reused master passwords, rotate key passwords, reset 2FA |

Two differences stand out. pCloud's exposure of account data looks narrower, since it names only email addresses. But LastPass published its encryption parameters, while pCloud has not, so users cannot judge their own risk.

November 2026 was a rough month for password managers. For the other incidents, see our coverage of the [1Password breach through a stolen GitHub token](/experimental/1password-breach-stolen-github-token/) and our [first pCloud Pass report](/experimental/pcloud-pass-breach-password-manager-attack/), which compares pCloud with the mSecure incident earlier in the month.

## Who is affected, and how can you check?

pCloud says the notice went to affected customers by email. If you use pCloud Pass:

1. Search your inbox, including spam, for messages from pCloud since 27 November 2026 that mention pCloud Pass and a cyberattack.
2. Check for new-device alerts from the same period, including the device name "pd" that users reported.
3. If you received either, assume your email address and an encrypted copy of your vault were visible to the attackers.
4. If you received nothing but are unsure, contact pCloud support through its website, not through a link in an email.

pCloud's cloud storage customers who never used Pass are not affected, according to the company.

## What should pCloud Pass users do now?

pCloud's own advice, as reported by heise and Help Net Security, comes first in this list; the rest follows from the offline-guessing risk.

1. **Change your master password if you use it anywhere else.** pCloud says never to use it outside pCloud Pass.
2. **Change passwords for your most important accounts**, such as email and banking, even though pCloud says everything except email addresses was encrypted.
3. **Reset pCloud Pass 2FA.** Turn it off, turn it on again with a fresh authenticator setup, and save the new backup codes. If you never had 2FA, turn it on.
4. **Judge your master password honestly.** If it is short, reused, or built from a name, date or dictionary word, rotate the passwords stored in the vault, starting with email, banking and work accounts. A new master password protects future copies, not one already taken.
5. **Watch for phishing.** heise notes pCloud will never ask for your master password or recovery words. Any email that does is fraudulent.

## How should defenders detect follow-on attacks?

Security teams with staff who use pCloud Pass should treat this as a credential exposure event with a delay, not a closed incident.

- **Email gateway logs:** messages that mention pCloud Pass, vault verification or 2FA resets, especially from look-alike domains. Leaked addresses plus a real breach make convincing lures.
- **Identity provider sign-in logs:** unusual sign-ins to accounts whose passwords live in pCloud Pass, which would be the first sign that a vault was opened. Credential use maps to MITRE ATT&CK T1078, Valid Accounts.
- **Password reset activity:** bursts of reset requests on high-value accounts tied to employees who use pCloud Pass.
- **Credential stuffing:** if staff reused a master password elsewhere, watch for login attempts against your services using those emails.

Make the rotation list concrete: ask affected employees to rotate any work credential stored in pCloud Pass, and prioritise privileged and remote access accounts.

## What is still unknown?

- **How many users were affected.** pCloud gives no figure.
- **How attackers got in.** pCloud says it fixed the vulnerability but has not named it, as heise noted on 1 December.
- **Whether vault files left pCloud's systems.** pCloud says attackers could see the copies; TEISS says copied. No source quotes pCloud confirming a download.
- **How vaults are protected.** No algorithm, KDF or iteration count has been published.
- **Whether all users were told.** A BleepingComputer reader claims only the affected group got the new notice. heise also says the email went to affected customers, but the size of that group is unknown.
- **Why 2FA must be reset.** pCloud advises it without giving a reason, which leaves open whether 2FA material was within reach.

SecurityWeek also carried a pCloud statement about AI speeding up the discovery of vulnerabilities. pCloud has not linked that to how this attack happened, so we do not draw that link either.

## The bottom line

pCloud Pass users were first told only their email addresses leaked; they now know an encrypted copy of their vault was exposed too. The encryption is only as strong as each master password and the unpublished settings behind it, so anyone with a short or reused master password should rotate the passwords inside the vault now. pCloud could settle most of the remaining doubt by publishing its key derivation settings and the vulnerability it fixed.

## Sources

- [pCloud confirms hackers accessed encrypted password vaults (BleepingComputer, 2 December 2026)](https://www.bleepingcomputer.com/news/security/pcloud-confirms-hackers-accessed-encrypted-password-vaults/)
- [pCloud Says Hackers Accessed Encrypted Password Manager Data (SecurityWeek, 30 November 2026)](https://www.securityweek.com/pcloud-says-hackers-accessed-encrypted-password-manager-data/)
- [pCloud reports successful attack on pCloud Pass (heise online, 1 December 2026)](https://www.heise.de/en/news/pCloud-reports-successful-attack-on-pCloud-Pass-11544361.html)
- [pCloud Pass breach reached deeper than first disclosed (Help Net Security, 3 December 2026)](https://www.helpnetsecurity.com/2026/12/03/pcloud-pass-breach-encrypted-vault-data/)
- [pCloud Pass says attackers accessed encrypted copies of user vaults (TEISS, 3 December 2026)](https://www.teiss.co.uk/news/pcloud-pass-says-attackers-accessed-encrypted-copies-of-user-vaults-18571)
- [Notice of Recent Security Incident (LastPass, 22 December 2022)](https://blog.lastpass.com/posts/notice-of-recent-security-incident)
- [Password Storage Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
