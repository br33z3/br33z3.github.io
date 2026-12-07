---
title: "GTA 6 Scams: 36 Fake Sites in Two Weeks After Launch"
short_title: "GTA 6 Scams"
description: "GTA 6 scams mapped by Flare: 36 fake sites, a cloud gaming app that steals card numbers, a reusable phishing kit and 20+ malware samples in two weeks."
date: 2026-12-08
order: 328
image: /assets/images/experimental/gta-6-scams-fake-cloud-gaming-phishing-kit-flare.png
image_alt: "GTA 6 scams in December 2026: fake cloud gaming sites, crypto presales, a phishing kit and infostealers"
tags: [GTA 6 scams, infostealer, phishing kit, Vidar, cloud gaming scam, threat intelligence]
tldr:
  - "Flare reported on 7 December 2026 that a 10-minute search found 36 malicious or highly suspicious GTA VI domains, less than two weeks after the game's 19 November console launch."
  - "The lures include a fake cloud gaming app that sends raw card numbers to the operator, fake PC installers with zero VirusTotal detections, Solana token presales and a reusable 'GTA VI LEAKS' phishing kit."
  - "More than 20 GTA VI-named malware samples reached VirusTotal in two weeks, including Vidar, Blank Grabber, XWorm and Meterpreter."
  - "Flare says three infected gamers lost 9,162 browser cookies, 152 saved passwords and 16 secrets, including Microsoft 365 Copilot session tokens that can bypass MFA."
faq:
  - q: "Is there a legitimate way to play GTA 6 on PC?"
    a: "No. GTA VI launched on 19 November 2026 on PS5 and Xbox Series X|S only, and Rockstar has not announced a PC version. Any PC installer, emulator build, leaked build or 'native Windows version' is fake."
  - q: "Can you play GTA 6 through cloud gaming on a phone or PC?"
    a: "Not through the third-party sites in Flare's report. goyexa[.]com and giocagta[.]cloud sell GTA VI cloud gaming subscriptions, but one is a card harvester and the other streams four prerecorded gameplay videos while taking cryptocurrency."
  - q: "What is the GTA VI LEAKS phishing kit?"
    a: "It is a fake game key store hosted on Tencent EdgeOne addresses. Flare found it collects Rockstar Social Club logins, card and PayPal details, crypto wallet private keys and six-digit verification codes, and sends them to a Discord webhook."
  - q: "Is the $GTA6 token presale real?"
    a: "No. Flare found bestgta6[.]live running a $GTA6 token presale on Solana with a Connect Wallet button, a pattern it describes as consistent with wallet-drainer attacks. Rockstar has not issued any token."
  - q: "What malware do fake GTA 6 downloads install?"
    a: "Flare found more than 20 GTA VI-named samples on VirusTotal in two weeks, including the Vidar and Blank Grabber infostealers, the XWorm remote access trojan and Meterpreter. A separate GitHub wave delivered Cobalt Strike."
  - q: "Why should a company care about GTA 6 scams?"
    a: "Infostealers on a home gaming PC also take saved work passwords and active session cookies. Flare found Microsoft 365 Copilot session tokens in one victim's stolen data, which could let an attacker reuse the session without passing MFA."
  - q: "What should I do if I ran a fake GTA 6 installer?"
    a: "Disconnect the PC, then from a clean device change passwords and sign out of all sessions for email, work accounts, Steam, Discord and banking. Revoke sessions, not just passwords, and reinstall Windows if the file ran."
  - q: "Who is behind the GTA 6 scams?"
    a: "Flare does not attribute the activity to a single actor. It describes many separate operations, from subscription fraud to infostealer and remote access campaigns, all using the same lure."
---

Less than two weeks after Grand Theft Auto VI reached consoles, a single researcher at threat intelligence firm Flare found 36 malicious or highly suspicious GTA VI websites in about ten minutes of searching. One of them sells a "cloud gaming" app that takes your full card number and CVC, sends it to the operator and then tells you the card did not work.

The short answer: GTA 6 scams now form an ecosystem of fake cloud gaming services, fake PC installers, crypto presales, a reusable phishing kit and infostealer malware. Flare published the research on 7 December 2026 as a sponsored article on BleepingComputer, first reported that day, and it shows the lure has moved well beyond one fake download. This article covers each scam type, who is at risk, how defenders can spot it, and what is still unknown.

* TOC
{:toc}

## What did Flare find?

Flare says GTA VI launched on 19 November and was a widely exploited cybercrime lure by 1 December. What stood out to the researchers was not the volume but the variety: subscription fraud, card harvesting, fake installers, token presales, credential phishing and malware for remote access.

<figure>
  <img src="/assets/images/experimental/gta-6-scams-fake-cloud-gaming-phishing-kit-flare-key-numbers.svg" alt="Four headline figures: 36 suspect domains, 20+ malware samples, 124 GitHub repos, 9,162 stolen cookies." width="1200" height="675" loading="lazy">
  <figcaption>Two weeks of GTA VI abuse, measured from domains, VirusTotal samples, GitHub and stealer logs. Data: Flare.</figcaption>
</figure>

The report groups the activity into five families:

| Lure type | Example from Flare | What the victim loses |
|---|---|---|
| Fake cloud gaming | goyexa[.]com, giocagta[.]cloud | Card details or crypto payments |
| Fake PC installer | playgtaonpc[.]com ("LEONIDA.SYS") | Control of the PC |
| Crypto presale and fake store | bestgta6[.]live, gtavibuy[.]store, grand-theft-auto[.]xyz | Wallet contents or crypto payments |
| Phishing kit | "GTA VI LEAKS" on Tencent EdgeOne | Logins, cards, PayPal, wallet keys, 2FA codes |
| Malware downloads | 20+ VirusTotal samples, 124 GitHub repos | Passwords, cookies, remote access |

Domains are written with `[.]` so they cannot be clicked. Do not visit them.

### Why this is new now

GTA VI lures are not new. BforeAI counted 922 lure domains before launch, and we covered Flare's earlier GitHub finding in [Fake GTA 6 PC Port on GitHub Drops Cobalt Strike](/experimental/fake-gta-6-pc-port-github-kytyps5-cobalt-strike/). The 7 December report is a different piece of work: it maps the scams that appeared after launch, reverse engineers the cloud gaming app and the phishing kit, and ties the lure to real stealer infections.

## Is there a real GTA 6 for PC or cloud gaming?

No. Malwarebytes and Help Net Security both reported that GTA VI was released on 19 November 2026 for PS5 and Xbox Series X|S, with no PC version announced. That gap between demand and supply is what every scam in this report sells into.

<figure>
  <img src="/assets/images/experimental/gta-6-scams-fake-cloud-gaming-phishing-kit-flare-research-timeline.svg" alt="Timeline of 2026 research on GTA VI lures from July domain tracking to Flare's December ecosystem report." width="1200" height="675" loading="lazy">
  <figcaption>Each wave of GTA VI abuse followed a news moment: trailers, launch, then the hunt for a PC version. Data: BforeAI, Malwarebytes, Cynet, Flare.</figcaption>
</figure>

## How do the fake GTA 6 cloud gaming scams work?

Cloud gaming means running a game on a remote server and streaming the picture to your device. It is a believable story for "GTA VI on iPhone or PC", which is why Flare calls it the most sophisticated lure it found.

### goyexa: a card harvester posing as an app

Flare says goyexa[.]com had been registered about 12 days before its analysis and promised "Play GTA VI on iPhone, Android & Windows via Cloud." It offered three monthly tiers at $6.99, $12.99 and $22.99 with a Black Friday promotion, and accepted cards and cryptocurrency through OxaPay.

The download button claims to come from Google Play but serves a 47.5 MB APK straight from the site. Flare reverse engineered it and found:

- a custom form that collects the cardholder name, full card number, expiry date and CVC;
- no payment processor, no Stripe SDK and no tokenisation, so the raw card data goes to the operator's own backend;
- a screen that always says the card is unavailable, steering the victim to pay again in cryptocurrency.

The victim is robbed twice: the card is stolen, then the crypto payment is taken too.

### giocagta: a "live stream" that is a video loop

The Italian-language giocagta[.]cloud, registered on 24 November, sells sessions for 5 to 20 euros and walks visitors through buying Bitcoin with Revolut. Flare found the "game" is four prerecorded gameplay videos. A developer comment left in the code described it as a fake live stream where everyone sees the same point of the video. The login is a local demo, and booking and support are not connected to anything.

<figure>
  <img src="/assets/images/experimental/gta-6-scams-fake-cloud-gaming-phishing-kit-flare-scam-prices.svg" alt="Bar chart of prices asked by fake GTA VI offers, from 6.99 dollar subscriptions to a 450 dollar bundle." width="1200" height="675" loading="lazy">
  <figcaption>The scams price themselves like real products, from cheap monthly tiers to a $450 bundle that does not exist. Data: Flare.</figcaption>
</figure>

## What are the fake GTA 6 PC installers?

playgtaonpc[.]com advertises a "200 MB native build for Windows and macOS" branded LEONIDA.SYS, named after the game's fictional state. It has a fabricated FAQ, fake SHA-256 hashes to look careful, and Telegraph articles that act as search bait.

The download is a 192 MB ZIP. While a progress bar shows messages about connecting to Rockstar and verifying a licence, Flare says the program contacts an attacker server, downloads more malware and runs commands. Key details:

- It is built with Electron, the framework behind many legitimate desktop apps, with the malicious logic in heavily obfuscated JavaScript.
- It reuses legitimate files from Ankama's game Dofus to load malicious code, hidden in a folder named `.abra`.
- The ZIP, the executable and the bundled DLLs had zero detections on VirusTotal when Flare checked.

Zero detections is the point a defender should remember. Antivirus silence does not mean a game download is safe.

## What are the GTA 6 crypto and store scams?

Three patterns appear in Flare's research:

1. **Token presale.** bestgta6[.]live runs a "$GTA6" token presale on Solana with a tokenomics chart, a roadmap and a Connect Wallet button. Flare says this matches the well-known wallet-drainer pattern, where connecting and approving a transaction empties the wallet.
2. **Discount stores.** gtavibuy[.]store and gtavibuy[.]online, identical sites on one IP registered on 10 November, offer 50 percent off if you pay in crypto, with a working invoice backend for BTC, ETH and USDT.
3. **Fake products.** grand-theft-auto[.]xyz sells a $450 "GTA VI Co-op Bundle" and a $150 "GTA VI PC Edition". Checkout accepts crypto only, and Flare found no destination configured for orders, so the money goes out and nothing comes back.

Crypto payments are a common thread because they are hard to reverse. A chargeback is impossible, and the victim has little recourse.

## What is the GTA VI LEAKS phishing kit?

A phishing kit is a ready-made package of fake pages and a back end that a criminal can deploy many times. Flare found "GTA VI LEAKS" on at least three Tencent EdgeOne addresses, posing as a store for cheap game keys and "loaded" gaming accounts.

### What it collects

- Email and password through a fake Rockstar Social Club login.
- Card and billing details, PayPal credentials, or a crypto wallet address with its private key at checkout.
- Six-digit verification codes, which Flare says could support account takeover if used before they expire.
- Basic browser and screen details, sent with everything else to a Discord webhook the operator configures.

### Why Flare calls it a kit

Countdown timers, fake purchase pop-ups and a claim of more than 8,000 orders push visitors to act fast. A built-in admin panel lets the operator change prices, timers, appearance and the destination for stolen data. Flare is careful to say the evidence shows deliberate data theft, not how many people submitted data.

## Which malware is spreading through GTA 6 lures?

Flare searched VirusTotal for files named "GTAVI" or "GTA VI" that at least five antivirus engines flagged, and found more than 20 distinct samples submitted in two weeks.

| Family | Type | How it arrived (per Flare) |
|---|---|---|
| Vidar | Infostealer | Fake installers and a "leaked build" via a downloader |
| Blank Grabber | Infostealer | Fake installers |
| XWorm | Remote access trojan | A GTA VI-themed package |
| Meterpreter | Remote access payload | Several GTA VI-named files |
| Cobalt Strike Beacon | Remote access implant | Fake PS5 emulator on GitHub |
| Remus | Infostealer | Found in a gamer's stealer log |

An infostealer is malware that copies saved passwords, browser cookies, crypto wallets and tokens and sends them to the attacker. A remote access trojan gives the attacker ongoing control of the PC. One installer carried mixed stealer and ransomware labels, which Flare notes does not prove what it actually does.

The GitHub part of the operation spans 59 accounts and organisations and 124 repositories. Flare observed one release download counter rise from 193 to 329, about 70 percent, in roughly 12 hours.

## Who is affected, and why is this a company problem?

The direct victims are gamers looking for a PC version, a cheap key or a cloud session. The indirect victims are their employers.

<figure>
  <img src="/assets/images/experimental/gta-6-scams-fake-cloud-gaming-phishing-kit-flare-gamer-to-employer.svg" alt="Five-step flow from a fake GTA VI download to stolen work session cookies being reused." width="1200" height="675" loading="lazy">
  <figcaption>A personal gaming PC with a work login saved in the browser is an entry point into the company. Based on Flare's stealer log findings.</figcaption>
</figure>

Flare says its data shows GTA VI players being infected in the wild. Two examples from stealer logs:

- A Turkish gamer on a high-end laptop was infected by the Remus stealer, with what Flare describes as some indications of a GTA VI link.
- A week later, a Vietnamese gamer in South Korea was hit by Vidar build 4.4 from a trojanised file named `RobRunUI_v7.64.319.exe` on the Desktop, a filename Flare says was previously linked to GTA VI stealers.

Across three infections, Flare counted 9,162 browser cookies, 152 saved credentials and 16 secrets such as wallet seeds, SSH keys and tokens. The Turkish victim's cookies included active Microsoft 365 Copilot session tokens. A stolen session cookie can let an attacker use an account that is already signed in, skipping the MFA prompt. We saw the same session-theft pattern in [Remus Stealer: The Gmail 'Zero-Day' Was a Fake Extension](/experimental/remus-stealer-gmail-zero-day-fake-google-sheets/).

### How to check your exposure

- Search proxy and DNS logs for domains containing "gta6", "gtavi" or "grand-theft" registered since mid-2026.
- Check whether employees can sign in to work apps from personal devices and whether those sessions are bound to a managed device.
- Check stealer log monitoring, if you have it, for your company domains appearing alongside game-related filenames.

## How do you detect GTA 6 scam activity?

Flare does not publish ATT&CK mappings or a full indicator list. The following is our mapping of the behaviour it describes, to help defenders search:

| Behaviour | ATT&CK technique (our mapping) | Where to look |
|---|---|---|
| User runs a fake game installer | T1204.002 User Execution: Malicious File | EDR process trees from Downloads and unzipped folders |
| Stealer reads browser passwords | T1555.003 Credentials from Web Browsers | EDR file access to browser profile databases |
| Stealer takes session cookies | T1539 Steal Web Session Cookie | Identity logs: same session from a new IP or country |
| Phishing kit collects 2FA codes | T1111 Multi-Factor Authentication Interception | Sign-ins right after a code is issued, from new locations |
| Defender exclusions added (GitHub wave) | T1562.001 Impair Defenses | Defender event ID 5007 and exclusion registry keys |

### Practical signals

1. **New Electron apps from user folders.** A large Electron executable launched from a Downloads or Desktop folder, then spawning network connections and command shells, deserves a look.
2. **Unexpected hidden folders.** Flare names a `.abra` directory in the fake installer. Search endpoint inventories for it.
3. **Session anomalies.** In Microsoft Entra ID and similar identity platforms, look for sessions reused from new IPs without a fresh MFA event. Token theft looks like a sign-in that never happened.
4. **Discord webhook traffic.** Requests to `discord.com/api/webhooks/` from browsers on corporate networks are unusual and worth reviewing, since the phishing kit uses a webhook to receive data.
5. **Newly registered domains.** Block or flag domains under 30 days old that contain game titles, as the goyexa and gtavibuy cases show.

## How do you protect against GTA 6 scams?

In priority order:

1. **Tell people there is no PC version.** One sentence in a security newsletter removes the reason to download anything.
2. **Revoke sessions, not just passwords.** After any suspected infection, sign out every session and reissue tokens. Malwarebytes made the same point in August: a password change alone may not end a stolen session.
3. **Bind sessions to managed devices.** Conditional access that requires a compliant device makes stolen cookies far less useful.
4. **Keep work logins out of personal browsers.** Browser-saved work passwords on a home gaming PC are exactly what stealers harvest.
5. **Block newly registered domains** at the DNS or proxy layer where the business allows it.
6. **Never pay for game access in crypto.** Every crypto-only store and presale in this report was a scam.
7. **Monitor stealer markets** for your domains, through a vendor or your own threat intelligence process.

## How does this compare with earlier GTA 6 lures?

| Date | Researcher | Finding |
|---|---|---|
| 29 July 2026 | BforeAI | 922 GTA-themed domains tracked from 1 May to 26 June; 610 (66%) used the GTA 6 or GTA VI brand |
| 24 August 2026 | Malwarebytes | Fake "Extended Look" and demo sites delivering Vidar through `gta6_installer.exe` |
| 13 November 2026 | Cynet, via Help Net Security | A Google Colab notebook link leading to the WARDEN stealer |
| 4 December 2026 | Flare | 59 GitHub accounts and 124 repositories delivering Cobalt Strike |
| 7 December 2026 | Flare | 36 domains, cloud gaming fraud, a phishing kit, 20+ samples and real stealer infections |

The shift is clear. Before launch the abuse was mostly domain squatting and pre-order fraud. After launch, the lures became products: apps, stores, kits and installers that look finished. The same pattern played out with other gaming lures, such as the campaign in [Roblox Malware: 1,075 YouTube Videos Push Stealer Add-ons](/experimental/roblox-malware-youtube-chrome-extensions-stealer/).

## What is still unknown?

- **Victim numbers.** Flare documents infrastructure and three infections. It does not say how many people paid, submitted data or ran malware.
- **Who runs it.** Flare does not attribute the activity. The variety suggests many unrelated operators using one lure, but the report does not prove that either way.
- **What the installer's final payload is.** Flare describes the fake PC installer downloading more malware and running commands, but does not name the final family in the published article.
- **Primary sourcing.** The main write-up is a sponsored article written by Flare, which sells stealer log monitoring. The technical details are consistent with other reports on the same lure, but the counts have not been independently verified.
- **Takedowns.** The report does not say whether the domains, EdgeOne pages or Discord webhooks have been taken down.

## The bottom line

GTA 6 scams are no longer a single fake download: in two weeks they grew into fake cloud services, crypto stores, a reusable phishing kit and stealers with zero detections. The fix for players is simple, because there is no PC or third-party cloud version to buy. For companies, the real risk is a stolen work session from a home PC, so revoke sessions, bind them to managed devices and keep work logins out of personal browsers.

## Sources

- [BleepingComputer (sponsored, written by Flare): Grand Theft Access: How GTA VI Became a Lure in a Cybercrime Ecosystem (7 December 2026)](https://www.bleepingcomputer.com/news/security/grand-theft-access-how-gta-vi-became-a-lure-in-a-cybercrime-ecosystem/)
- [ATLABYTE: Flare: 36 fraudulent domains appeared around GTA VI in two weeks (7 December 2026)](https://atlabyte.com/en/news/flare-36-fraudulent-domains-appeared-around-gta-vi-in-two-weeks)
- [BforeAI: Pre-Release Domain Abuse Campaign Targeting GTA 6 (29 July 2026)](https://bfore.ai/report/pre-release-domain-abuse-campaign-gta-6-grand-theft-auto/)
- [Malwarebytes: Fake GTA 6 Extended Look and demo sites deliver an infostealer (24 August 2026)](https://www.malwarebytes.com/blog/threat-intel/2026/08/fake-gta-6-extended-look-and-demo-sites-deliver-an-infostealer)
- [Help Net Security: Fake GTA 6 download goes after Steam logins and crypto wallet data (13 November 2026)](https://www.helpnetsecurity.com/2026/11/13/fake-gta-6-download-scam/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
