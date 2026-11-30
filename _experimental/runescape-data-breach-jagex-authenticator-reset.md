---
title: "RuneScape Data Breach: Why Jagex Wiped Every Authenticator"
short_title: "RuneScape Breach"
description: "The RuneScape data breach exposed player emails and possibly password hashes and authenticator data, so Jagex reset every 2FA token. What players should do now."
date: 2026-11-30
order: 120
image: /assets/images/experimental/runescape-data-breach-jagex-authenticator-reset.png
image_alt: "RuneScape data breach summary card showing Jagex resetting every authenticator token"
tags: [RuneScape data breach, Jagex, gaming security, two-factor authentication, phishing, data breach, incident response]
tldr:
  - "Jagex detected unauthorised access to some of its systems on 28 November 2026 and took the login servers for RuneScape and Old School RuneScape offline."
  - "Email addresses were exposed. Hashed passwords and authenticator token information may also have been accessed. Jagex says no payment details or game data were exposed."
  - "Jagex reset every authentication token, so authenticator apps stopped working and logins fall back to a code sent by email until players set up 2FA again on the website."
  - "Jagex has not said how many accounts were affected, how the attackers got in or who they were. Expect phishing that uses the leaked email addresses."
faq:
  - q: "Was RuneScape hacked in November 2026?"
    a: "Yes. Jagex said on 28 November 2026 that it detected unauthorised access to some of its systems, took the RuneScape and Old School RuneScape login servers offline as a precaution, and later restored them."
  - q: "What data was exposed in the RuneScape data breach?"
    a: "Jagex says email addresses were exposed and that hashed passwords and authenticator token information may have been accessed. Its initial investigation found no exposure of game information, payment details or other sensitive data."
  - q: "Why does my RuneScape authenticator not work anymore?"
    a: "Jagex reset all authentication tokens after the breach. Your old authenticator app entry no longer works, so you log in with a code sent to your Jagex Account email and then set up the authenticator again on the official website."
  - q: "Do I need to change my RuneScape password?"
    a: "Jagex recommends it. It asks players to change their RuneScape password and the password of any other account that reused the same or a similar password."
  - q: "How many RuneScape accounts were affected?"
    a: "Jagex has not published a number. Some outlets wrote 'millions', but Jagex's own notice gives no count, and a 1.55 million record dataset seen days earlier was classed by researchers as an unrelated combo list."
  - q: "Were RuneScape payment details stolen?"
    a: "Jagex says its initial investigation indicates that no payment details were exposed. It describes this as an early finding and says it will update players if that changes."
  - q: "How did hackers get into Jagex?"
    a: "Jagex has not said. As of 30 November 2026 there is no public explanation of the entry point, how long the attackers had access, or who they were, and no group has publicly claimed the attack."
  - q: "Will Jagex compensate players for the RuneScape outage?"
    a: "Jagex said it is exploring a 'Make Good' for the lost playtime and would share details later in the week. A content update and a free membership trial were already planned for 2 December."
---

On Saturday 28 November 2026, Jagex found intruders in its systems and pulled the login servers for RuneScape and Old School RuneScape. When the games came back, every player's authenticator app had stopped working, because Jagex had reset every authentication token it held.

In short: the RuneScape data breach exposed player email addresses, and Jagex says hashed passwords and authenticator token information may also have been accessed, so it wiped all two-factor authentication (2FA) tokens and told players to change passwords and watch for phishing. Jagex says no payment details or game data were exposed, but it has not said how many accounts were hit or how the attackers got in.

* TOC
{:toc}

## What happened in the RuneScape data breach?

Jagex, the UK studio behind RuneScape, posted a notice titled "November 28 Downtime: Act & Keep Your Account Safe" on its official news site. It said the team had detected unauthorised access to some of its systems that day, had contained the situation, and had taken the login servers offline as a precaution.

The notice names login systems and login servers. It does not name any other system, give a time of detection, or describe the attacker. Jagex says it launched a full investigation and strengthened its security controls.

After the outage, Jagex restored game access and added a follow-up at the top of the same notice. It said login systems had stayed stable and that delivery of 2FA emails was back to normal, though Yahoo, AIM and AOL inboxes were throttling Jagex's code emails. ByteWire timestamps that update at 13:00 UTC on 29 November.

<figure>
  <img src="/assets/images/experimental/runescape-data-breach-jagex-authenticator-reset-timeline.svg" alt="Timeline of the RuneScape data breach from the 17 November account migration to the planned 2 December update" width="1200" height="675" loading="lazy">
  <figcaption>The breach landed eleven days after Jagex Accounts became mandatory; nothing published links the two. Data: Jagex, Startup Fortune, BreachNews.</figcaption>
</figure>

### How long were RuneScape logins down?

Sources disagree. ByteWire, citing WiseVoter, put the outage at about two hours before restoration began. Startup Fortune, citing BreachNews, said the status page marked logins unavailable at 11am UK time and that they returned at about 8pm, roughly nine hours. Hardware Busters described it as most of the day. Jagex itself gives no duration.

## Why does this breach matter now?

RuneScape is not a small target. ByteWire notes that Jagex has previously cited more than 300 million player accounts across the franchise. That is a lifetime total, not an affected count, but it shows how large the pool of email addresses behind the login system is.

The timing also matters. On 17 November 2026, Jagex made Jagex Accounts mandatory and retired the 25-year-old legacy login. Its post said Jagex Accounts have 2FA by email by default, with authenticator apps as an option. Startup Fortune reports that Jagex said in October that more than 89% of active players had already moved. The breach hit the system that almost everyone now depends on.

Startup Fortune is explicit that nothing published links the migration to the breach. We repeat that: the timing is a coincidence until Jagex says otherwise.

### What is a Jagex Account?

A Jagex Account is the single login that now holds up to 50 RuneScape and Old School RuneScape characters. It replaced per-character legacy logins, and once a character is upgraded there is no going back. Steam, Apple, Google and Game Center logins were not forced to move.

## What data was exposed?

Jagex lists three kinds of information under "What was affected". One is confirmed; two are described as potentially accessed.

| Data | Jagex's wording | Status |
|---|---|---|
| Email addresses | "Email addresses were exposed" (follow-up update) | Confirmed exposed |
| Hashed passwords | Potentially accessed | Not confirmed |
| Authenticator token information | Potentially accessed | Not confirmed |
| Payment details | Not exposed, per initial investigation | Early finding |
| Game information | Not exposed, per initial investigation | Early finding |

<figure>
  <img src="/assets/images/experimental/runescape-data-breach-jagex-authenticator-reset-key-numbers.svg" alt="Four key figures from the RuneScape breach, including zero disclosed account counts and a 2 to 9 hour outage" width="1200" height="675" loading="lazy">
  <figcaption>Jagex reset every authenticator token but has still not said how many accounts were affected. Data: Jagex, ByteWire, Startup Fortune.</figcaption>
</figure>

### What is a password hash?

A password hash is a one-way scrambled version of a password that a service stores instead of the password itself. Jagex describes its hashes as very hard to decode. That is true for strong, unique passwords and a slow modern algorithm, but Jagex has not named its algorithm, and as Startup Fortune notes via BreachNews, weak or reused passwords can still be cracked offline.

### What is authenticator token information?

An authenticator app such as Google Authenticator generates six-digit codes from a shared secret that both the app and the service hold. Hardware Busters points out the consequence: anyone holding that secret can generate the same codes the player's phone does. That is why this field matters more than the hashes.

## Why did Jagex reset every authenticator?

Because if authenticator secrets may have leaked, the only safe assumption is that every one of them is burnt. Resetting all tokens makes any stolen secret useless, at the cost of breaking 2FA for every player at once.

Jagex told players that an authenticator app used before the breach "will no longer work for now". Until a player sets 2FA up again, each login sends a verification code to the email on their Jagex Account. After logging in, players re-enrol their preferred method on the RuneScape website.

<figure>
  <img src="/assets/images/experimental/runescape-data-breach-jagex-authenticator-reset-risk-chain.svg" alt="How leaked emails, password hashes and authenticator data can each be abused, and how the reset helps" width="1200" height="675" loading="lazy">
  <figcaption>The token reset closes the most dangerous path, but leaked emails and crackable hashes still carry risk. Analysis by the author, based on the Jagex notice.</figcaption>
</figure>

### What is the catch with email codes?

The fallback moves the second factor to the player's inbox. If an attacker controls a player's email, or the email password was reused and is cracked from the hash, email codes protect nothing. That makes the security of the email account the real line of defence until players re-add an authenticator.

The temporary fallback also created friction. Some inbox providers throttled the flood of code emails, which is exactly the kind of delay that makes players click on a convincing fake "verification" email instead.

Coverage words this step differently. Hardware Busters says every authenticator was wiped; Beinsure says app-based 2FA was temporarily disabled. Jagex's own wording is that it reset all authentication tokens.

## Who is affected and how do you check?

Jagex has not published an affected count and has not said whether the exposure covers every Jagex Account or a subset. Since the reset applied to all tokens, every player with an authenticator has to act regardless.

You are in scope if any of these are true:

- You log in to RuneScape or Old School RuneScape with a Jagex Account.
- You used an authenticator app with that account before 28 November 2026.
- You reused your RuneScape password, or a close variant, anywhere else.

Players who log in only through Steam, Apple, Google or Game Center are on separate login paths, but Jagex's notice does not say whether their data was in scope, so changing the Jagex Account password and watching for phishing is still sensible.

### Is the 1.55 million record leak from this breach?

Probably not. Startup Fortune reports that on 24 November, four days before detection, breach trackers indexed a Jagex-labelled dataset of about 1.55 million records. Researchers classed it as a credential combo list, a mix of logins collected from older leaks and malware, rather than data taken from Jagex, and BreachNews found no evidence linking it to the incident. Jagex has not commented on it.

## How does the RuneScape breach compare with Capcom's?

The closest recent case is the CAPCOM ID breach in October 2026. Both are large game publishers, both lost email addresses from a central account service, and both warned about phishing. The differences are in what was disclosed.

| | Jagex (RuneScape) | Capcom (CAPCOM ID) |
|---|---|---|
| Detected | 28 November 2026 | 19 October 2026 |
| Records affected | Not disclosed | 11,774,247, per Capcom via BleepingComputer |
| Emails | Exposed | Exposed |
| Passwords | Hashes possibly accessed | 196 accounts had passwords changed by attackers |
| 2FA data | Authenticator token information possibly accessed | Not mentioned |
| Payment data | Not exposed, initial finding | Credit card data unaffected |
| Police or regulator | Not mentioned | Police and Japan's PPC notified on 21 October |
| Entry method | Not disclosed | Identified and fixed, not disclosed |

Capcom gave a precise count within three days and named the authorities it told. Jagex has so far given neither, although its notice is only days old. Jagex, on the other hand, made the harsher but cleaner call on 2FA by resetting every token at once.

For a contrast outside gaming, the [Todoist breach](/experimental/todoist-breach-stolen-credential-production-access/) also exposed emails and old password hashes, but its operator published a minute-by-minute attack path within days. In password managers, the [pCloud Pass breach](/experimental/pcloud-pass-breach-password-manager-attack/) and the [1Password GitHub token incident](/experimental/1password-breach-stolen-github-token/) show how much more detail a full disclosure can carry.

## What happens next: phishing and credential stuffing

Jagex itself warned that exposed emails mean players should not take anything at face value. It says it will not ask for a password or verification code by email or in-game message, and that sensitive changes should be made only through its website.

Hardware Busters expects phishing themed around bans, compensation, membership offers and security checks over the coming weeks. The promised "Make Good" compensation and the free membership trial planned for 2 December are perfect lures, because players are expecting real emails about both. No source reports an observed phishing wave yet.

### What is credential stuffing?

Credential stuffing is when attackers take email and password pairs from one breach and try them automatically on other sites. If any RuneScape hashes are cracked, the resulting pairs will be tried against email providers, other games and marketplaces, which is why Jagex asks players to change reused passwords too.

## How do you detect follow-on attacks?

Jagex has not published indicators of compromise, attacker infrastructure or MITRE ATT&CK techniques. Defenders therefore cannot hunt for this intrusion itself. What they can do is watch for the predictable follow-on activity that leaked game account data feeds.

### Log sources worth watching

- **Email gateway logs:** messages that use Jagex or RuneScape branding from domains other than Jagex's own, especially with compensation, ban or verification wording.
- **Web proxy and DNS logs:** new lookalike domains that include runescape, jagex or osrs, which are a common pattern in game phishing.
- **Identity provider sign-in logs:** bursts of failed logins across many accounts from a small set of IPs, the classic shape of credential stuffing.
- **Help desk tickets:** users reporting unexpected Jagex verification emails they did not request.

### A behaviour mapping, by us

This mapping is ours, not Jagex's, and covers likely follow-on activity rather than the intrusion itself: phishing (T1566) using the leaked addresses, credential stuffing (T1110.004) with any cracked passwords, and use of valid accounts (T1078) where reused passwords succeed.

## What should players and defenders do?

### If you play RuneScape or Old School RuneScape

1. Log in using the code sent to your Jagex Account email, then change your password to a long, unique one.
2. Change the password on any other account where you reused it, starting with the email account tied to Jagex.
3. Turn on strong 2FA for that email account, because it now carries your RuneScape logins.
4. Set up your authenticator again on the official RuneScape website, and delete the old, dead entry from your authenticator app.
5. Treat every email about compensation, bans, membership or security checks as suspect. Type the website address yourself instead of clicking a link.
6. If something looks wrong with your account, use Jagex's Player Support ticket form linked from the official notice.

<figure>
  <img src="/assets/images/experimental/runescape-data-breach-jagex-authenticator-reset-player-checklist.svg" alt="Six-step RuneScape player checklist after the breach, from email login to re-adding an authenticator" width="1200" height="675" loading="lazy">
  <figcaption>Securing the email inbox matters as much as the new password, because it now carries every login code. Based on the Jagex notice.</figcaption>
</figure>

### If you defend an organisation

1. Check breach notification feeds for corporate email addresses used on gaming accounts, and force a password change where those addresses share credentials with work systems.
2. Block or warn on newly registered lookalike game domains at the proxy and email gateway.
3. Brief staff, especially those who game on company devices, that compensation emails are the likely lure this week.
4. Keep credential stuffing protections, such as rate limits and breached-password checks, active on any internet-facing login you run.

## What is still unknown?

A lot, which is normal two days after detection.

- **Entry point:** Jagex has not said how the attackers got in or how long they had access.
- **Scale:** no account count. The "millions" in some headlines is not from Jagex, and Beinsure's own text says the number is undisclosed.
- **Hashing:** the password hashing algorithm is not named, so the real cracking risk cannot be judged.
- **Backup codes:** Startup Fortune notes the notice does not say whether 2FA backup codes were touched.
- **Attribution:** no group has publicly claimed the attack, and Jagex has not named anyone.
- **Regulators:** the notice does not mention police or the UK Information Commissioner's Office.
- **Outage length:** reported figures range from about two to about nine hours.

## The bottom line

The RuneScape data breach is a login-system compromise in which emails were confirmed exposed and password hashes and authenticator secrets may have been taken. Jagex's decision to reset every authenticator was disruptive but correct, because a leaked 2FA secret is worse than a leaked password hash. For players, the job is simple: new unique password, a secured email inbox, a fresh authenticator, and no trust in any email that mentions compensation.

## Sources

- Jagex, [November 28 Downtime: Act & Keep Your Account Safe](https://secure.runescape.com/m=news/november-28-downtime), 28 November 2026
- Jagex, [Jagex Accounts Now Required - Here's What To Do](https://secure.runescape.com/m=news/jagex-accounts-now-required---heres-what-to-do), 17 November 2026
- Hardware Busters, [Jagex Wipes Every RuneScape Authenticator After a Breach Exposes Emails and Password Hashes](https://hwbusters.com/news/jagex-wipes-every-runescape-authenticator-after-a-breach-exposes-emails-and-password-hashes/), 30 November 2026
- ByteWire, [Jagex Says Hackers Reached RuneScape Player Emails and Hashed Passwords](https://bytewire.news/jagex-says-hackers-reached-runescape-player-emails-and-hashed-passwords/), 29 November 2026
- Startup Fortune, [Jagex resets all RuneScape authenticators after a breach of its systems](https://startupfortune.com/jagex-resets-all-runescape-authenticators-after-a-breach-of-its-systems/), 30 November 2026
- Beinsure, [RuneScape data breach exposes millions of player emails and login information](https://beinsure.com/news/runescape-data-breach-exposes-millions/), 29 November 2026
- BleepingComputer, [Capcom confirms data breach affecting 11.7 million accounts](https://www.bleepingcomputer.com/news/security/capcom-confirms-data-breach-affecting-117-million-accounts/), 22 October 2026
- INCIBE-CERT, [Unauthorised access to CAPCOM ID has been detected, affecting 11.7 million records](https://www.incibe.es/en/incibe-cert/publications/cybersecurity-highlights/unauthorised-access-capcom-id-has-been-detected-affecting-117-million), 27 October 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
