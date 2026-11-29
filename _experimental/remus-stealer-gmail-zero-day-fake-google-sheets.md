---
title: "Remus Stealer: The Gmail 'Zero-Day' Was a Fake Extension"
short_title: "Remus Stealer"
description: "The Remus stealer sold a $1,000-a-month Gmail 'zero-day'. Gen Threat Labs found a fake Google Sheets Chrome extension instead. How it works, how to remove it."
date: 2026-11-29
order: 87
image: /assets/images/experimental/remus-stealer-gmail-zero-day-fake-google-sheets.png
image_alt: "Remus stealer fake Google Sheets Chrome extension reading Gmail through the victim's own session"
tags: [Remus stealer, infostealer, Gmail security, Chrome extensions, Gen Threat Labs, threat detection, threat intelligence]
tldr:
  - "On 8 November 2026 the Remus infostealer's developers began advertising a Gmail 'zero-day' that supposedly kept mailbox access after a password change and session revocation."
  - "Gen Threat Labs published its analysis on 24 November 2026: there is no Gmail bug. A separate DLL module silently installs a fake 'Google Sheets' Chrome extension that reads Gmail through the victim's own signed-in session."
  - "The extension checks up to 10 Gmail accounts every minute and sends the sender, subject, body and victim address to the attackers. It stops when the session ends and resumes when the victim signs back in."
  - "Changing the Google password is not enough. Remove the extension and the stealer, check for Developer Mode you did not enable, and sign back in only after the PC is clean."
faq:
  - q: "What is the Remus stealer?"
    a: "Remus is a Windows infostealer sold to criminals on underground forums as a subscription service with tiers. Its operators configure what it collects from browsers, wallets, apps and files through a dynamic configuration sent from the command server, according to Gen Threat Labs."
  - q: "Is there a Gmail zero-day in the Remus stealer?"
    a: "No. Gen Threat Labs found that the advertised Gmail 'zero-day' is a malicious Chrome extension disguised as Google Sheets. Google told Cybernews that no Gmail or Google vulnerability is involved."
  - q: "How does the fake Google Sheets extension read Gmail?"
    a: "It uses the browser's existing Gmail login. Every minute it queries the Gmail unread feed for up to ten signed-in accounts, downloads new messages in raw form and posts the sender, subject, body and victim address to the attacker's server."
  - q: "Does changing my Gmail password stop Remus?"
    a: "Only temporarily. Signing out or revoking sessions stops the extension from reading mail, but it stays installed and starts collecting again as soon as you sign back in on the infected computer, even with a new password."
  - q: "How do I check if I have the fake Google Sheets extension?"
    a: "Open chrome://extensions and look for a 'Google Sheets' extension marked as unpacked, and check whether Developer Mode is switched on when you never enabled it. Gen published the extension IDs cfmepkojgnkahbmgablgdahdomjdppgf and mgggekjcdcdaiagafcbdhcdapifehhmc."
  - q: "Does the Remus extension steal Gmail attachments?"
    a: "According to Gen Threat Labs, the extension parses attachment names but does not send attachment names or file contents to the attackers. It sends the subject, message text, sender, victim address and a campaign ID."
  - q: "Which browsers does the Remus email module target?"
    a: "Only Google Chrome, according to Gen Threat Labs and Malwarebytes. The module edits Chrome profile preference files on Windows to register the extension."
  - q: "How do I remove the Remus stealer and its extension?"
    a: "Treat it as a full endpoint compromise. From a clean device, change your Google password, sign out of all sessions and review forwarding rules, filters and connected apps. Then clean the infected PC, remove the extension, and only then sign back in."
---

A criminal service charged $1,000 a month for a Gmail "zero-day" that supposedly survived password changes. When Gen Threat Labs took it apart, the zero-day turned out to be a Chrome extension pretending to be Google Sheets.

The short answer: the Remus stealer does not exploit Gmail. It silently installs a fake Google Sheets extension that reads new mail through the victim's own logged-in browser, and it keeps doing so after a password change only because nobody removes the extension.

That distinction matters for anyone cleaning up an infection, because the standard response to a stolen account (reset the password, kill the sessions) leaves the real foothold in place.

* TOC
{:toc}

## What is the Remus stealer?

The Remus stealer is a Windows infostealer, a type of malware that collects passwords, cookies, crypto wallets and other secrets from an infected computer and sends them to an operator. It is sold on underground forums as a subscription service with tiers, according to Gen Threat Labs.

Each Remus customer controls what the malware collects. Gen says the targeted browsers, extensions, wallets, apps, files and registry values are all set per operator through a dynamic configuration that the command-and-control (C2) server sends at runtime. A C2 server is the attacker's machine that issues instructions to infected computers and receives stolen data.

Gen notes Remus has recently added other paid features too: a clipper (which swaps cryptocurrency addresses copied to the clipboard), a fake Ledger wallet module and a reverse proxy. The Gmail feature was marketed alongside these.

None of the sources I read give a first-seen date, a lineage, or victim counts for Remus, so this article does not either.

<figure>
  <img src="/assets/images/experimental/remus-stealer-gmail-zero-day-fake-google-sheets-by-the-numbers.svg" alt="Four Remus stealer figures: one-minute polling, ten Gmail accounts, a $1k tier and zero Gmail bugs." width="1200" height="675" loading="lazy">
  <figcaption>The feature sold as a zero-day polls Gmail every minute through the victim's own session and exploits no Gmail bug (Data: Gen Threat Labs, Malwarebytes).</figcaption>
</figure>

## What did Remus claim about Gmail?

On 8 November 2026 the Remus developers started promoting a Gmail feature on underground forums. Per Gen and Malwarebytes, they said it gave access to a victim's mailbox without stolen cookies and kept working after the victim changed the password and revoked every session. They called it a zero-day they had found themselves and said nobody else offered it.

Malwarebytes reports the feature was sold as exclusive to the $1,000-a-month Enterprise tier. It was announced with Remus version 1.3.9, according to Hudson Rock's reporting as summarised by Malwarebytes on 11 November.

### What the sellers said, and what the evidence was

The marketing promised a "Mail" option in the operator dashboard, interception of email verification codes, and mailbox links that could be shared with other operators. When Hudson Rock asked how it worked, the developer said only that it interacted with browser memory, then executed and exited, and declined to share details.

The only outside evidence was a Remus customer who told Hudson Rock that access survived closing the browser, a session reset and a Google password change. Malwarebytes pointed out on 11 November that this account did not document which sessions were reset or when, that the source's independence was not established, and that no controlled test had been done. It called the persistence claim unverified.

That scepticism turned out to be right.

## Is the Remus Gmail zero-day real?

No. Gen Threat Labs researchers Vojtěch Krejsa and Jan Rubín published a full analysis on 24 November 2026 and found no Gmail vulnerability. Notebookcheck reports that Invoke RE published an independent analysis the same day.

Google told Cybernews that "there is no Gmail or Google vulnerability at play here". Malwarebytes summed it up as a persistence trick and a marketing pitch rather than a Google flaw.

What Remus actually does is older and simpler: it installs a browser extension without asking, hides it under a trusted name, and lets the victim's own login do the rest.

<figure>
  <img src="/assets/images/experimental/remus-stealer-gmail-zero-day-fake-google-sheets-timeline.svg" alt="Timeline of the Remus Gmail claim from the 8 November advert to the 24 November analyses." width="1200" height="675" loading="lazy">
  <figcaption>The zero-day claim lasted just over two weeks before two independent analyses showed it was an extension (Data: Gen Threat Labs, Malwarebytes, Notebookcheck).</figcaption>
</figure>

## How does the Remus stealer install the fake Google Sheets extension?

The Gmail feature is not inside the main Remus binary. Gen found that it is a separate module delivered only to some builds, which fits the tiered pricing.

### Stage 1: the module arrives through the configuration

Remus downloads its dynamic configuration from the C2 server in several parts. Gen says each part is encrypted with ChaCha20, a common stream cipher, and contains JSON instructions. The email module is a native 64-bit Windows DLL (a library file of executable code) that Remus loads into its own memory and runs in a new thread.

The DLL has one job: install a malicious extension into Google Chrome, the only browser it targets. The extension itself sits inside the DLL as an unencrypted ZIP archive.

### Stage 2: why Chrome's own changes forced this route

Malware used to load extensions by launching Chrome with a command-line switch. Gen notes that Chrome 137 removed support for the `--load-extension` switch in official builds, and that since Chrome 134 unpacked extensions only run while Developer Mode is on. Developer Mode is a Chrome setting meant for people building extensions; it allows add-ons that did not come from the Chrome Web Store.

So Remus writes the extension directly into Chrome's profile settings and switches Developer Mode on itself.

### Stage 3: rewriting Chrome's preference files

Chrome stores per-profile settings in two JSON files, `Preferences` and `Secure Preferences`, and protects key entries with HMAC-SHA-256 signatures so that tampering is detected. An HMAC is a keyed checksum: if the content changes without the correct recalculation, Chrome treats the setting as corrupted.

Gen describes the module's sequence at a high level:

1. Unpack the extension into a folder under the user's temp directory.
2. Read Chrome's `Local State` file to list every profile.
3. Register the extension in each profile's preference file and turn Developer Mode on.
4. Recalculate the integrity HMACs so Chrome accepts the change.
5. Keep a `.bak` copy of the original file, close Chrome and write the new file.
6. If Chrome was running, restart it with the last session restored, so the user sees nothing unusual.

Gen stresses this technique is not new. It points to earlier public research on Chromium's Secure Preferences from 2015, 2020 and 2025, including Synacktiv's 2025 "Phantom Extension" work. Remus reused known tradecraft and relabelled it.

<figure>
  <img src="/assets/images/experimental/remus-stealer-gmail-zero-day-fake-google-sheets-infection-chain.svg" alt="Seven-stage chain from Remus infection to a fake Google Sheets extension exfiltrating Gmail messages." width="1200" height="675" loading="lazy">
  <figcaption>Every step happens on the infected PC; Google's servers only ever see a normal, logged-in browser (Data: Gen Threat Labs).</figcaption>
</figure>

## What does the fake Google Sheets extension steal?

Once Chrome restarts, the extension runs in the background with no visible features. It is named Google Sheets, version 0.5.4 according to Notebookcheck, and its description is copied word for word from Google's real Google Docs Offline extension. It asks for access to all websites plus the `storage` and `alarms` permissions.

### The one-minute loop

Gen describes three steps that repeat every minute:

- **Find new mail.** The extension requests Gmail's unread-mail feed (an Atom feed, a standard XML news-feed format) for account slots 0 to 9. Gmail allows up to ten signed-in accounts per browser, so it covers all of them. The requests carry the browser's own cookies.
- **Download the messages.** For each new unread email it fetches the raw message and pulls out headers, text or HTML body, and attachment names.
- **Send them out.** It posts the subject, decoded text, sender, victim's email address and a hard-coded campaign ID to the attacker's server over HTTPS.

Failed uploads are queued and retried, and already-sent messages are tracked in extension storage so nothing is sent twice. Attachment names and files are not sent, per Gen.

### Why that is still serious

Unread mail is exactly where one-time codes and password reset links land. Notebookcheck points out the extension could capture verification codes and reset links, which turns one infected PC into a path to every account tied to that inbox.

## Why does access survive a password change?

It does not, strictly. Gen found that every request depends on a live Gmail session. When the victim signs out or revokes sessions, the extension stops working.

The trick is what happens next. The victim changes the password, signs back in on the same infected computer, and the still-installed extension picks up the fresh session and resumes. From the victim's side it looks exactly like the advert promised: access that outlived a password reset.

Malwarebytes' 11 November article also notes that, per Google's documentation, a password change normally invalidates tokens for apps with Gmail access. That is why the real persistence has to live in the browser, not in a stolen token.

## Who is affected and how do you check exposure?

Anyone running Chrome on a Windows PC infected with a Remus build that includes the email module. Because the module ships only in some builds and higher tiers, not every Remus infection has it. Gmail accounts signed in on that Chrome profile are exposed, up to ten per browser.

### Quick checks on a single machine

- Open `chrome://extensions` and look for **Google Sheets** marked as unpacked. The real Google Sheets is not an extension you install this way.
- Check whether **Developer Mode** is on when you never enabled it.
- Look for the extension IDs Gen published: `cfmepkojgnkahbmgablgdahdomjdppgf` and `mgggekjcdcdaiagafcbdhcdapifehhmc`.

### At scale

For managed fleets, inventory installed Chrome extensions and their install location through your endpoint or browser management tooling, and flag any extension loaded from an unpacked folder on machines where no one develops extensions.

## How do you detect the Remus email module?

Gen published hashes for two module DLLs, two extension ZIPs and two extension JavaScript files, plus the two extension IDs. Use the [Gen report](https://www.gendigital.com/blog/insights/research/remus-stealer-email-interception-analysis) for the full list rather than copying it from secondary coverage. Malwarebytes detects the components as Trojan.Downloader.Ext and Spyware.Remus.

Behaviour-based detection lasts longer than hashes. These are the signals Gen's write-up supports:

### Endpoint signals

- A process other than `chrome.exe` writing to `Preferences` or `Secure Preferences` under `%LOCALAPPDATA%\Google\Chrome\User Data\`.
- A new `.bak` copy of those files appearing next to them.
- PowerShell `Expand-Archive` extracting a ZIP named after a 32-character extension ID in `%TEMP%`.
- Chrome processes being killed and relaunched with `--restore-last-session` by a non-browser parent.
- `extensions.ui.developer_mode` set to true in a profile where it was false.

### Network and account signals

- Requests to `mail.google.com/mail/u/<n>/feed/atom` every minute from a browser, across several account indexes, when nobody uses those feeds.
- HTTPS POSTs from the browser to an unfamiliar domain shortly after those requests.
- New sign-ins on a Google account from the same device right after a password reset, followed by renewed suspicious activity.

### ATT&CK mapping

Gen does not publish MITRE ATT&CK technique IDs. My own mapping, for hunting only, is below. Treat it as my interpretation, not the vendor's.

| Behaviour | Technique |
|---|---|
| Silently installed Chrome extension for persistence | Software Extensions: Browser Extensions (T1176.001) |
| Reading Gmail through the signed-in session | Email Collection: Remote Email Collection (T1114.002) |
| Posting mail content to the operator's server | Exfiltration Over C2 Channel (T1041) |

## How do you clean up a Remus infection?

Order matters. Hudson Rock's advice, as reported by Notebookcheck, and Malwarebytes' guidance agree on the principle: secure the account from a clean device, clean the PC, and only then sign back in.

1. **Treat it as a full endpoint compromise.** Remus is a stealer first; assume browser passwords, cookies and wallets on that PC are already gone.
2. **Use a clean device** to change the Google password and sign out of all sessions.
3. **Review the mailbox settings** from that clean device: forwarding rules, filters, connected apps and recovery options.
4. **Turn on a passkey or multi-factor authentication** if it is not already on.
5. **Clean the infected PC**: run a reputable anti-malware scan, remove the fake Google Sheets extension, and turn off Developer Mode if you did not enable it. Reinstalling Windows is the safer option for a stealer infection.
6. **Rotate every other credential** that was saved in or used from that browser.
7. **Sign back in** on the PC only after it is clean.

<figure>
  <img src="/assets/images/experimental/remus-stealer-gmail-zero-day-fake-google-sheets-recovery-order.svg" alt="Four-step Remus stealer recovery order ending with signing back in only after cleanup." width="1200" height="675" loading="lazy">
  <figcaption>Signing back in before the PC is clean hands the extension a fresh session (Based on Gen, Malwarebytes and Hudson Rock advice).</figcaption>
</figure>

### For organisations

- Block unpacked extensions and Developer Mode through Chrome enterprise policy on machines that do not need them.
- Use an extension allowlist so unknown IDs cannot run at all.
- Alert on non-browser processes modifying browser profile files.

## How does Remus compare with other browser-extension stealers?

Abusing extensions to read mail is a growing pattern, not a one-off. We covered a different route in our analysis of [SYS010 malware, which enrols Chrome into an attacker's admin console](/experimental/sys010-malware-fake-wallpaper-ads-meta-business/) to force-install its extension.

| | Remus email module | SYS010 |
|---|---|---|
| Documented by | Gen Threat Labs, 24 Nov 2026 | Bitdefender Labs, 26 Nov 2026 |
| Delivery | Module sent to some Remus builds via encrypted config | Meta ads for fake wallpaper apps |
| How the extension gets in | Rewrites Chrome preference files, recalculates HMACs, enables Developer Mode | Enrols the browser into attacker-controlled management and force-installs it |
| Visible tell | Unpacked extension, Developer Mode on | "Managed by your organization" notice |
| Mail access | Reads unread Gmail every minute | Chrome build can read and delete Gmail and Outlook messages |
| Main goal | Mailbox contents, codes and reset links | Meta ad accounts, Pages and Business Managers |

The preference-file technique Remus uses is not new either: Gen cites earlier public research on Chromium's Secure Preferences, most recently Synacktiv's 2025 "Phantom Extension" write-up.

The common thread: none of these need a vulnerability in the email service. They need code running on the endpoint, and then the browser's trusted session does the work. Similar logic shows up in account-level attacks such as [COLD RELIC's Google Workspace intrusions](/experimental/cold-relic-russian-hackers-google-workspace/), where the session, not the password, is the prize.

## What is still unknown?

- **Scale.** No source gives victim numbers or how many Remus customers bought the Enterprise tier.
- **The C2 side.** Gen's indicator list contains hashes and extension IDs but no domains or IP addresses.
- **Platform scope.** Notebookcheck describes the profile edit as Windows-only; Gen and Malwarebytes say the module targets Chrome only. Neither says anything about Chromium-based browsers such as Edge or Brave.
- **Hudson Rock's original findings.** I could not read Hudson Rock's two posts; their claims here come through Gen and Malwarebytes.
- **What operators do next.** Gen describes collection, not how operators use stolen mail, though verification codes and reset links are the obvious value.

## The bottom line

The Remus stealer's Gmail "zero-day" is a fake Google Sheets extension that rides the victim's own login. It survives a password reset only because the reset happens while the extension is still installed. Clean the endpoint and remove the extension before signing back in, and block unpacked extensions where you can.

## Sources

- [Gen Threat Labs: Exposing the Gmail "Zero-Day" Behind Remus Stealer's Email Interception Feature](https://www.gendigital.com/blog/insights/research/remus-stealer-email-interception-analysis)
- [Malwarebytes: Malware steals Gmail messages using a fake Google Sheets extension](https://www.malwarebytes.com/blog/news/2026/11/malware-steals-gmail-messages-using-a-fake-google-sheets-extension)
- [Malwarebytes: Remus malware claims Gmail access even after you change your password](https://www.malwarebytes.com/blog/news/2026/11/remus-malware-claims-gmail-access-even-after-you-change-your-password)
- [Notebookcheck: Fake Google Sheets Chrome extension steals Gmail messages](https://www.notebookcheck.net/Fake-Google-Sheets-Chrome-extension-steals-Gmail-messages.1460986.0.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
