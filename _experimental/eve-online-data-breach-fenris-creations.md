---
title: "EVE Online Data Breach: Your Alts Are No Longer Secret"
short_title: "EVE Online Breach"
description: "The EVE Online data breach let an attacker link characters, emails and some real names after one internal credential leaked. What was taken and what to do."
date: 2026-12-15
order: 408
image: /assets/images/experimental/eve-online-data-breach-fenris-creations.png
image_alt: "EVE Online data breach summary card showing characters linked to real player identities"
tags: [EVE Online data breach, Fenris Creations, CCP Games, gaming security, credential exposure, phishing, data breach]
tldr:
  - "Fenris Creations, formerly CCP Games, says a third party took an internal credential for its login service from one of its websites on 5 December 2026 and used it to collect EVE Online account data at scale."
  - "Most affected accounts lost email address, username and character names. Some, mostly created before June 2019, also lost full name and date of birth. Fenris says passwords and payment data were not involved."
  - "The real damage is linkage: whoever holds the data can see which characters share an account and, for some players, the real person behind them. EVE Vanguard accounts are affected too."
  - "Fenris found the intrusion on 9 December, replaced the credential that day and published its notice on 11 December. It has not said how many players are affected or whether anyone has demanded a ransom."
faq:
  - q: "Was EVE Online hacked in December 2026?"
    a: "Yes. Fenris Creations said on 11 December 2026 that a third party used an internal login-service credential, taken from one of its websites on 5 December, to collect EVE Online and EVE Vanguard account information at scale."
  - q: "What data was exposed in the EVE Online data breach?"
    a: "For most affected accounts: email address, account username and character names. For some accounts, mostly those created before June 2019, the full name and date of birth were also taken."
  - q: "Were EVE Online passwords stolen?"
    a: "Fenris says no. Its notice states that passwords and payment information were not involved and that it found no evidence of any account being taken over or of access to characters, assets or ISK."
  - q: "Can people now see which EVE characters are my alts?"
    a: "Fenris says yes for most affected accounts. The data shows which characters belong to the same account and email address, and for some accounts the real name behind them. Fenris tells players to assume those links are known."
  - q: "How many EVE Online players were affected?"
    a: "Fenris has not published a number. BleepingComputer reports that the company also did not say whether the attacker made any extortion demand."
  - q: "Is EVE Vanguard affected by the breach?"
    a: "Possibly. EVE Vanguard uses the same EVE account system, so Fenris says the same account data may have been taken for Vanguard players."
  - q: "What should EVE Online players do after the breach?"
    a: "Turn on two-factor authentication for the EVE account and the email account, change the EVE password if it is reused anywhere, ignore login links in emails, and treat any message that uses your real or character name as possible phishing."
  - q: "Is Fenris Creations the same company as CCP Games?"
    a: "Yes. The Icelandic studio behind EVE Online announced on 6 May 2026 that it would operate as Fenris Creations. The breach notice calls it Fenris Creations (formerly CCP Games)."
---

In EVE Online, a spy alt is worth years of play. On 5 December 2026 someone took a single internal credential from one of the developer's own websites and used it to download the data that ties those alts to their owners.

In short: the EVE Online data breach exposed email addresses, account usernames and character names for affected players, plus full names and dates of birth for some older accounts, after an attacker used a leaked internal login-service credential at Fenris Creations, the Icelandic studio formerly known as CCP Games. Fenris first disclosed it on 11 December 2026 in an official notice, and says passwords and payment data were not involved.

The rest of this article covers what was taken, why it matters more in EVE than in most games, how a single exposed credential produces a breach like this, and what players and defenders should do now.

* TOC
{:toc}

## What happened in the EVE Online data breach?

Fenris Creations published "Important EVE Online Security Update" on 11 December 2026, signed by the EVE Online Team. It says that on Saturday 5 December a third party obtained an internal credential for the EVE login service from one of the company's websites and used it to collect account information at scale.

The company says it identified the incident on Wednesday 9 December, closed the vulnerability and replaced the credential across its systems the same day. BleepingComputer, which reported the breach on 12 December, says Fenris told it the credential had been inadvertently exposed on one of its websites.

<figure>
  <img src="/assets/images/experimental/eve-online-data-breach-fenris-creations-timeline.svg" alt="Timeline of the EVE Online data breach from the 5 December credential theft to the 12 December press confirmation" width="1200" height="675" loading="lazy">
  <figcaption>Four days passed between the credential theft and detection, and two more before players were told. Data: Fenris Creations, BleepingComputer.</figcaption>
</figure>

### Who is Fenris Creations?

Fenris Creations is the new name of CCP Games, the Icelandic studio behind EVE Online. According to Wikipedia's summary of company announcements, Pearl Abyss bought CCP in 2018, sold it back to management for US$120 million in May 2026, and the studio announced on 6 May 2026 that it would operate as Fenris Creations. Chief executive Hilmar Veigar Petursson said the old initials had long risked confusion with the Chinese Communist Party.

The rename matters for searchers: news reports, player emails and old support pages will use both names. They refer to the same company.

### What is EVE Vanguard?

EVE Vanguard is a first-person shooter set in the EVE universe. It uses the same EVE account system, so Fenris says Vanguard players may have had the same data taken.

## What data was exposed, and what was not?

Fenris splits the exposure into two groups. Everyone affected lost a basic set of identifiers. A smaller group, mostly older accounts, lost personal details as well.

| Data | Exposed? | Who | Source |
|---|---|---|---|
| Email address | Yes | Most affected accounts | Fenris notice |
| Account username | Yes | Most affected accounts | Fenris notice |
| Character names | Yes | Most affected accounts | Fenris notice |
| Full name and date of birth | Yes | Some accounts, mostly created before June 2019 | Fenris notice |
| Passwords | No | None | Fenris notice |
| Payment information | No | None | Fenris notice |
| Characters, assets, ISK | No evidence of access | None | Fenris notice |

Fenris says it is emailing every affected player, and that players whose full name and date of birth were taken get a separate email saying so. It also says those emails will not contain login links and will not ask for any information.

<figure>
  <img src="/assets/images/experimental/eve-online-data-breach-fenris-creations-key-numbers.svg" alt="Key numbers from the EVE Online data breach notice, including four days to detection and zero passwords exposed" width="1200" height="675" loading="lazy">
  <figcaption>No passwords or payment data left, but the identifiers that did leave are the ones EVE players guard most. Data: Fenris Creations.</figcaption>
</figure>

### How many EVE Online players were affected?

Nobody outside Fenris knows. The company has not published a count, and neither the notice nor its statement to BleepingComputer gives one. The phrase "at scale" in the notice suggests bulk collection rather than a handful of records, but it is not a number.

## Why is this breach worse for EVE players than most game breaches?

Because the stolen fields can be joined. Fenris itself says that whoever holds the data can see which characters belong to the same account and email address, and for some accounts who the real person is. It tells players who keep characters separate to assume those links are now known.

### What is an alt in EVE Online?

An alt is a secondary character, often on a separate account, that a player keeps apart from their main character. In EVE, alts are part of the game's design: BleepingComputer notes that players use them to infiltrate rival corporations and alliances, gather intelligence and trade without revealing who they are.

That secrecy is the asset here. A spy alt that has spent years inside a rival alliance is useless once its owner is known, and BleepingComputer reports that players on Reddit worried exactly about that, as well as about real-world harassment.

### Real names raise the stakes

For the older accounts that also lost a full name and date of birth, the chain runs from in-game persona to legal identity. EVE has a long history of player feuds, and Fenris explicitly asks players to report harassment or threats to customer support. Players in the official forum thread also asked for clarity about links to Steam identities; no staff answer on that point was visible when this article was written.

## How did the attacker get in?

Fenris gives only the outline: an internal credential for its login service was exposed on one of its websites, a third party took it, and used it to collect account data. It has not named the website, the type of credential or how it ended up there.

<figure>
  <img src="/assets/images/experimental/eve-online-data-breach-fenris-creations-attack-chain.svg" alt="Four-stage attack chain from an exposed internal credential to linked player identities" width="1200" height="675" loading="lazy">
  <figcaption>No exploit was needed: one exposed service credential gave read access to account records. Data: Fenris Creations, BleepingComputer.</figcaption>
</figure>

### What is a service credential?

A service credential is a key, token or password that one internal system uses to talk to another, rather than a login for a person. Because it is built for machine-to-machine traffic, it often has broad read access and no second factor, which is why a leaked one can be used to pull records in bulk.

How such a credential becomes visible on a website is a familiar pattern: it gets embedded in front-end code, a configuration file or a build artefact that is served publicly. Fenris has not said which of these happened here, so treat that as context, not a finding.

### How this maps to MITRE ATT&CK

Fenris did not publish ATT&CK techniques. Based only on what it described, the closest matches are:

- **T1552 Unsecured Credentials**: a credential reachable on a public website.
- **T1078 Valid Accounts**: the attacker authenticated with a real credential instead of exploiting a bug.
- **T1213 Data from Information Repositories** or bulk collection from an internal service: account records gathered at scale.

These are our mapping, not the company's.

## How does it compare with earlier gaming breaches?

EVE has been here before, and the wider industry had a similar incident only two weeks earlier. Our breakdown of the [RuneScape data breach and Jagex's authenticator reset](/experimental/runescape-data-breach-jagex-authenticator-reset/) is the closest recent comparison.

| Incident | Date | Entry point (as disclosed) | Data | Passwords |
|---|---|---|---|---|
| EVE Online (Fenris) | Dec 2026 | Internal login-service credential exposed on a website | Emails, usernames, characters; some names and birth dates | Not involved |
| RuneScape (Jagex) | Nov 2026 | Not disclosed | Emails; hashed passwords and authenticator data possibly accessed | Possibly hashes |
| EVE Online (CCP) | Oct 2007 | Not disclosed; database anomaly | CCP said no credentials or card numbers exposed | No |
| EVE ISD volunteers (CCP) | Sep 2009 | External volunteer-program resources | Volunteer program data | Player accounts unaffected |

The 2007 and 2009 rows come from Shacknews and Engadget coverage at the time. The pattern that stands out in 2026 is different: neither of the recent gaming breaches has come with a public account count or a detailed root cause.

### The same root cause outside gaming

An exposed secret leading to bulk data theft is not a gaming problem. We saw the same shape in the [Todoist breach, where one stolen credential reached production](/experimental/todoist-breach-stolen-credential-production-access/), and in [Docker Hub secrets that bots used within seconds](/experimental/docker-hub-secrets-stolen-8-seconds-containerbots/).

## What should EVE Online players do now?

Fenris's own advice, in priority order:

1. **Turn on two-factor authentication** for the EVE account and for the email account behind it. Fenris says compromised email has historically been a common route into EVE accounts.
2. **Change your EVE password if you reused it** on any other site. It was not leaked here, but your email and username were, which makes password-reuse attacks easier.
3. **Never click login links in emails or messages.** Go to eveonline.com or open the launcher yourself.
4. **Distrust anyone who uses your real name or character names** to sound legitimate, in game, on Discord or anywhere else. Fenris says it will never ask for passwords, authenticator codes or payment details.
5. **Replace date of birth as a security answer** on other services if yours was in the breach.
6. **Report harassment or threats** to EVE customer support. Privacy questions go to the Fenris data protection team at the address in the notice.

### Check whether you are affected

Fenris says every affected player gets an email. If you did not receive one, that is the only signal the company offers; there is no lookup tool. A real notification will contain no login link and ask for nothing.

## How do defenders detect this kind of breach?

The EVE case is a useful drill for any organisation that runs an account system behind web front ends. Four days passed between misuse and detection, so the question is how to make that shorter.

### Log sources and behaviours to watch

- **Service-credential usage by source:** a credential meant for internal traffic suddenly used from an unfamiliar network or address range.
- **Volume anomalies:** account lookups or exports from one identity far above its normal rate. "At scale" collection is noisy if anyone is measuring.
- **Access pattern changes:** sequential or exhaustive enumeration of account IDs, which normal application traffic rarely produces.
- **Public asset scanning:** secret scanning of deployed web content, JavaScript bundles and config files, not only source repositories.

### Mitigations, in priority order

1. **Find and rotate exposed secrets** on every public-facing site now, and add secret scanning to the build and deploy pipeline.
2. **Scope service credentials narrowly**: a credential a website needs should not be able to read the full account store.
3. **Bind credentials to callers** with network allow-lists, mutual TLS or workload identity, so a copied key fails from outside.
4. **Rate-limit and alert** on bulk reads per identity.
5. **Minimise stored personal data**: Fenris's older accounts still held full names and birth dates years after collection.

## What is still unknown?

Several questions remain open as of 15 December 2026:

- **How many players are affected.** No figure from Fenris or the press.
- **Which website exposed the credential, and how.** The notice says only "one of our websites".
- **Whether there was an extortion demand.** BleepingComputer says this is unclear; there is no sign the data has been published.
- **Which regulators were notified.** The notice says Fenris has started notifying Iceland's Data Protection Authority; BleepingComputer reports that authorities in Iceland and the UK were notified.
- **Who did it.** No group has claimed the attack and Fenris has not named anyone.
- **Whether this is linked to older spam reports.** A player posted on the EVE forums in July 2025 that crypto-scam emails reached an address used only for EVE; other players attributed it to ordinary spam or marketing data sharing. Nothing connects that thread to this breach.

Fenris says it will update its notice if the investigation changes the picture. The breach also came days after the studio announced layoffs on 30 November, which Wikipedia says mainly affected the EVE Frontier and EVE Vanguard teams; no source links the two events.

## The bottom line

The EVE Online data breach took no passwords and no money, yet it may cost players more than a typical leak: it removes the anonymity between characters, and between characters and people, that EVE's politics rely on. The cause was not an exploit but one internal credential left where the public could reach it. Players should enable 2FA and assume their alts are known; defenders should go and look for the same mistake on their own websites.

## Sources

- [Fenris Creations: Important EVE Online Security Update, 11 December 2026](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026)
- [EVE Online forums: EVE Online Security Update thread](https://forums.eveonline.com/t/eve-online-security-update/523661)
- [BleepingComputer: EVE Online data breach exposes players' real-world identities](https://www.bleepingcomputer.com/news/security/eve-online-data-breach-exposes-players-real-world-identities/)
- [SMTPedia: EVE Online breach exposes player email addresses and character names](https://smtpedia.com/eve-online-breach-player-email-addresses-character-names/)
- [Wikipedia: Fenris Creations](https://en.wikipedia.org/wiki/Fenris_Creations)
- [Shacknews: EVE Online database security breach (2007)](https://www.shacknews.com/article/49539/eve-online-database-security-breach)
- [Engadget: EVE Online's volunteer program compromised (2009)](https://www.engadget.com/2009/09/23/eve-onlines-volunteer-program-compromised/)
- [EVE Online forums: possible data leak thread, July 2025](https://forums.eveonline.com/t/security-concern-possible-EVE-Online-data-leak-unique-emails-targeted-by-crypto-scammers/491990)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
