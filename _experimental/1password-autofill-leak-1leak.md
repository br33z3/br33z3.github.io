---
title: "1Password Autofill Leak: Emails Still Exposed by 1Leak"
short_title: "1Password Autofill Leak"
description: "The 1Password autofill leak, 1Leak, let any web page read saved names, emails and card digits. Version 8.12.50.20 fixes two; emails still leak by default."
date: 2026-12-18
order: 492
image: /assets/images/experimental/1password-autofill-leak-1leak.png
image_alt: "Social card about the 1Password autofill leak 1Leak, a side channel in the browser extension autofill menu"
tags: [1Password, 1Leak, autofill, password managers, browser extensions, side channel, privacy]
tldr:
  - "1Leak is a side channel in the 1Password browser extension, published by Terra researcher Oren Yomtov on 17 December 2026. A web page could read a user's saved name, email addresses and the first and last four digits of saved cards while the vault was unlocked."
  - "The page never sees the autofill menu. It types guesses into a hidden field and measures how tall the hidden menu gets, recovering data one character at a time: about 15 seconds for three cards and under 30 seconds for an email."
  - "Version 8.12.48.25 (1 December) stopped the card leak and 8.12.50.20 (15 December) stopped the name leak. On default settings, email addresses still leak, according to Terra."
  - "To close it fully: update the extension to 8.12.50.20 or later and turn off 'Show emails and usernames in autofill suggestions' under Settings, Autofill and save, Suggestions."
faq:
  - q: "What is the 1Password autofill leak?"
    a: "It is a flaw, named 1Leak by its finder Terra, in the 1Password browser extension. While the vault is unlocked, any web page the user visits can infer saved names, email addresses and partial card numbers by measuring the size of the hidden autofill menu as it filters suggestions."
  - q: "Is 1Password safe after 1Leak?"
    a: "Passwords, vault contents and one-time codes were not reported as exposed by 1Leak. The leak covered names, email addresses and the first and last four card digits. Card digits and names are fixed in current versions, and the email leak can be closed with one setting."
  - q: "Which 1Password version fixes the autofill leak?"
    a: "Browser extension 8.12.48.25, released 1 December 2026, fixed the card digit leak. Version 8.12.50.20, released 15 December 2026, fixed the name leak and added a setting to stop email and username suggestions. Terra tested the original issue on 8.12.41.1."
  - q: "How do I stop 1Password leaking my email address?"
    a: "Update the 1Password browser extension to 8.12.50.20 or later, then open Settings, go to Autofill and save, then Suggestions, and turn off 'Show emails and usernames in autofill suggestions'. The option is on by default, which is why Terra says emails still leak."
  - q: "Do I need to click anything for 1Leak to work?"
    a: "No. According to Terra, the victim only needs the extension installed, the vault unlocked and an attacker-controlled page open. The page drives the hidden menu itself; no click on the autofill element is needed."
  - q: "Does 1Leak have a CVE number?"
    a: "No CVE identifier was published for 1Leak in Terra's write-up or the news coverage reviewed for this article. It was reported through 1Password's HackerOne bug bounty programme in October 2026."
  - q: "Is 1Leak the same as the 2025 password manager clickjacking attack?"
    a: "No. Marek Toth's DOM-based extension clickjacking, shown at DEF CON 33 in August 2025, tricks a user into clicking a hidden autofill menu. 1Leak borrows the hiding trick but needs no click at all: it reads data through the menu's size instead of making it fill a form."
  - q: "Are other password managers affected by the same side channel?"
    a: "Terra's published research covers only 1Password. No source reviewed for this article tested other password managers for the menu-height side channel, so their exposure is unknown, not confirmed safe."
---

Any website you visited could quietly work out the email address in your 1Password vault in under 30 seconds, without you clicking anything. That is the core finding of 1Leak, and on default settings it is still true today.

In short: the 1Password autofill leak, which its finders call 1Leak, is a side channel in the 1Password browser extension that let any web page infer a user's saved names, email addresses and the first and last four digits of saved payment cards while the vault was unlocked. It was first published on 17 December 2026 by Oren Yomtov, a security researcher at Terra (terra.security), and reported by CyberInsider on 18 December. 1Password fixed the card leak in extension version 8.12.48.25 and the name leak in 8.12.50.20, but Terra says email addresses still leak unless users turn off one setting.

* TOC
{:toc}

## What is the 1Password autofill leak (1Leak)?

1Leak is a way for a web page to read data out of the 1Password browser extension's inline autofill menu without ever seeing that menu. The menu is the small list of suggestions 1Password shows next to a form field so you can pick a login, identity or card.

A side channel is a leak that comes from a system's behaviour rather than its intended outputs, such as timing, power use or, in this case, the on-screen size of an element. Terra's attack never reads the menu's text. It only watches how the menu changes shape.

The research was published as a Terra blog post on 17 December 2026. On Hacker News the post reached 470 points and 230 comments within a day, one of the most upvoted security stories there that week, alongside the Keycloak account takeover flaw we covered in [Keycloak CVE-2026-127227](/experimental/keycloak-cve-2026-127227-broker-account-takeover/).

| Field | 1Leak |
|---|---|
| Product | 1Password browser extension |
| Version tested | 8.12.41.1, default settings |
| Researcher | Oren Yomtov, Terra |
| Reported | October 2026, via HackerOne |
| First published | 17 December 2026 (Terra blog) |
| Data exposed | Names, email addresses, first and last four card digits |
| User interaction | None beyond visiting the page with the vault unlocked |
| CVE | None published |
| Fixed | Cards in 8.12.48.25; names in 8.12.50.20 |
| Still open | Email addresses, on default settings |

## Background: why autofill menus are a target

Browser extensions like 1Password inject their own interface into the pages you visit. That is what makes inline autofill convenient: the suggestion list appears right under the login box. It also means the extension's interface lives inside a page that a stranger may control.

### The 2025 clickjacking research

In August 2025, independent researcher Marek Toth presented DOM-based extension clickjacking at DEF CON 33. As reported by The Hacker News, his technique used a script to make an extension's injected interface invisible, so a click on something harmless looking, such as a cookie banner, actually triggered autofill.

Toth tested 11 password manager extensions. He found 10 of 11 vulnerable to credential theft with a single click, 9 of 11 for one-time codes (TOTP) and 8 of 11 for passkeys in some scenarios. 1Password extension 8.11.4.27 was among the products listed as unfixed at the time. According to Socket, which reviewed the research, 1Password and LastPass initially marked the reports as informative.

<figure>
  <img src="/assets/images/experimental/1password-autofill-leak-1leak-clickjacking-2025.svg" alt="Bar chart of the 2025 extension clickjacking study showing 10, 9 and 8 of 11 managers exposed" width="1200" height="675" loading="lazy">
  <figcaption>The 2025 clickjacking study found most password manager extensions exposed; 1Leak builds on its hiding trick. Data: Marek Toth via The Hacker News.</figcaption>
</figure>

### 1Password's 2025 response

1Password published a support article on 21 August 2025 titled "DOM-based extension clickjacking". It said there is no complete technical fix for clickjacking and listed its defences: confirmation prompts for sensitive items, filling logins only on the website saved with the item, and an optional exact domain match setting. Extension 8.11.7.2 added an opt-in alert for Identities.

Terra notes that the 2025 advisory said no web page could get user information without interaction with the autofill element. 1Leak, Terra argues, shows that assumption does not hold.

## How does 1Leak work?

1Leak works by turning the autofill menu's filtering into a yes or no answer. The idea is simple, which is why it is worth understanding even if you never use 1Password.

### Step 1: the menu is hidden but still there

The 1Password menu is rendered inside a closed shadow root. A shadow root is a browser feature that walls off part of a page so the host page's scripts cannot read inside it. Closed means the page gets no handle to it at all.

The attacker page places its own input field in the background and hides both that field and the 1Password menu, using the approach from Toth's clickjacking work. The victim sees an ordinary page.

### Step 2: the page measures what it cannot read

While the page cannot read the menu, Terra found it can still measure the menu's height. The menu filters its suggestions as text is typed into the field. If the typed text matches something in the vault, the menu stays; if nothing matches, it shrinks or disappears.

### Step 3: one character at a time

The page types a guess, checks whether the menu is still showing a match, and keeps the character that worked. Then it tries the next one. This is the same brute force pattern used against old password checks that compared one character at a time.

<figure>
  <img src="/assets/images/experimental/1password-autofill-leak-1leak-side-channel.svg" alt="Six-step flow showing how the 1Password autofill leak infers saved data from menu height" width="1200" height="675" loading="lazy">
  <figcaption>1Leak never reads the menu; it learns from whether the hidden menu still has a match after each typed guess. Data: Terra.</figcaption>
</figure>

### How fast is it?

Terra reports that recovering the first and last four digits of three saved cards took about 15 seconds. A full email address took under 30 seconds. Names were recovered the same way. Nothing in Terra's write-up suggests the victim sees anything unusual during that time.

<figure>
  <img src="/assets/images/experimental/1password-autofill-leak-1leak-stats.svg" alt="Key 1Leak figures: 15 seconds for card digits, under 30 seconds for an email" width="1200" height="675" loading="lazy">
  <figcaption>Speed is the point: 1Leak finishes before most visitors would leave a page. Data: Terra.</figcaption>
</figure>

## What data leaked, and what still leaks?

Three kinds of saved data were exposed, and only two have been fixed. Passwords, vault contents and one-time codes are not reported as exposed by 1Leak in any source reviewed.

| Data | Exposed in 8.12.41.1 | Status now | Fix |
|---|---|---|---|
| First and last 4 card digits | Yes | Fixed | 8.12.48.25, card suggestions now match on item title only |
| Names (and Identity labels) | Yes | Fixed | 8.12.50.20, name matching removed from Identity suggestions |
| Email addresses | Yes | Still leaks on defaults | 8.12.50.20 adds an off switch, which is on by default |

Why does a name or an email matter? On its own, an email is not a secret. The risk is that a website you visit anonymously, or one that loaded a malicious ad script, learns exactly who you are and which card brands you hold. That makes tailored phishing far more convincing, and it removes the anonymity many people assume they have on a site they never signed in to.

## The disclosure timeline

Terra reported the issue through 1Password's HackerOne bug bounty programme in October 2026. The fixes arrived in two steps, and 1Password's position changed in between.

<figure>
  <img src="/assets/images/experimental/1password-autofill-leak-1leak-timeline.svg" alt="Timeline of 1Leak from the 2025 DEF CON research to the December 2026 fixes" width="1200" height="675" loading="lazy">
  <figcaption>Two releases closed the card and name leaks; the email leak stays open on default settings. Data: Terra, CyberInsider, 1Password.</figcaption>
</figure>

- **October 2026:** Terra reports 1Leak against extension 8.12.41.1. 1Password confirms a page can use inline suggestions to infer saved information without autofill.
- **1 December 2026:** version 8.12.48.25 changes card suggestions to match only on item titles. According to Terra, 1Password said at this point it would keep name and email matching and accept the remaining exposure. CyberInsider reports that 1Password said the matching helps users find the right entry.
- **8 December 2026:** 1Password tells Terra it will remove name matching for Identities and add a setting for email and username suggestions.
- **15 December 2026:** version 8.12.50.20 ships both changes. Terra retests and finds names no longer leak, but emails still do with the new setting left at its default.
- **17 December 2026:** Terra publishes.

Terra's post does not mention a bounty amount, and no CVE identifier was assigned in any source we found.

## Who is affected and how to check exposure

Anyone using the 1Password browser extension with inline suggestions is in scope. The conditions Terra lists are short: the extension is installed, the vault is unlocked, and the user visits a page the attacker controls or can run script on.

### Check your version

Open the extension's About or settings page and confirm it reports 8.12.50.20 or later. Anything older still leaks names, and anything older than 8.12.48.25 also leaks card digits.

### Check the email setting

In the extension, open Settings, then Autofill and save, then Suggestions. If "Show emails and usernames in autofill suggestions" is on, which is the default, email addresses remain exposed.

### For organisations

If you manage browsers centrally, use your browser or endpoint management tool's extension inventory to find endpoints running versions below 8.12.50.20. This is the same kind of browser extension hygiene that mattered in the [1Password breach involving a stolen GitHub token](/experimental/1password-breach-stolen-github-token/), a separate incident in which vaults stayed out of reach.

## How do you detect 1Leak?

There is very little to detect, and that is worth saying plainly. The attack runs entirely in the victim's browser, uses normal page scripting and sends no unusual traffic to 1Password. Terra and 1Password publish no indicators of compromise, and neither maps the attack to MITRE ATT&CK.

What defenders can do:

- **Version telemetry:** treat extension versions below 8.12.50.20 as a finding in endpoint or browser management reports.
- **Settings audit:** where policy allows, check whether email and username suggestions are enabled.
- **Web filtering:** pages that run the attack must keep a hidden input focused and type into it repeatedly. That is not something a proxy can see, so network detection is not realistic.
- **Threat modelling:** the closest ATT&CK technique is T1555.005, Credentials from Password Stores: Password Managers. That mapping is ours, not the researchers', and 1Leak takes profile data rather than credentials.

No source reports 1Leak being used in the wild.

## How to fix and mitigate the 1Password autofill leak

In order of priority:

1. **Update the 1Password browser extension** to 8.12.50.20 or later. This closes the card digit and name leaks.
2. **Turn off "Show emails and usernames in autofill suggestions"** under Settings, Autofill and save, Suggestions. This is the step Terra says closes the remaining email leak.
3. **Turn on "Ask before filling"** confirmation prompts, which 1Password recommended in its 2025 clickjacking advisory.
4. **Consider exact domain matching**, the optional 1Password setting that blocks autofill on other subdomains and in cross-origin iframes. It can affect usability.
5. **Lock the vault when you are not using it.** Every condition in 1Leak depends on an unlocked vault.
6. **On Chromium browsers, consider setting extension site access to "on click"**, Toth's 2025 advice, so the extension only acts when you ask it to.

1Password advised in 2025 against turning autofill off entirely, arguing that copy and paste habits create their own risks. Terra's recommendations stop short of that too.

## 1Leak vs the 2025 extension clickjacking attack

Both attacks abuse the same fact: an extension's interface lives inside an untrusted page. They differ in what they need from the victim and what they take.

| | DOM-based extension clickjacking (2025) | 1Leak (2026) |
|---|---|---|
| Researcher | Marek Toth | Oren Yomtov, Terra |
| First shown | DEF CON 33, August 2025 | Terra blog, 17 December 2026 |
| Products tested | 11 password managers | 1Password only |
| User action needed | One click on a disguised element | None |
| What leaks | Whatever the click fills: logins, cards, identities, codes | Names, emails, card digits, inferred character by character |
| Mechanism | Hidden menu is clicked | Hidden menu's height is measured |
| 1Password fix | Confirmation prompts, 8.11.7.2 | 8.12.48.25 and 8.12.50.20, plus a setting |

The pattern is familiar from other password manager stories, such as the [pCloud Pass breach](/experimental/pcloud-pass-breach-password-manager-attack/): the vault encryption holds, and the exposure comes from the parts built for convenience.

## Is it really that bad? The limits

1Leak is a real privacy flaw, but it is not a vault compromise. It is worth being precise:

- **No passwords.** No source reports passwords, secure notes or one-time codes leaking through 1Leak.
- **Partial cards only.** Card exposure was limited to the first and last four digits, and that is fixed.
- **Unlocked vault required.** A locked vault shows no suggestions and leaks nothing.
- **Guessing has limits.** The page must guess characters, so it works best on data with a predictable shape, such as emails and card numbers.

The catch is the default. The remaining leak is the email address, and the fix for it is a setting most users will never open.

## What the sources do not say

- **Other password managers.** Terra tested only 1Password. Whether other extensions with filtering inline menus share the side channel is unknown.
- **Other platforms.** Terra's post names only the browser extension. It does not discuss mobile autofill or the desktop app.
- **1Password's public position.** No public 1Password statement on 1Leak was quoted in the coverage we read; its responses appear only in Terra's timeline and CyberInsider's summary of it.
- **Future defaults.** Neither source says whether 1Password plans to turn the email suggestion setting off by default.

## The bottom line

1Leak shows that a password manager can leak without breaking its encryption: a hidden menu's size was enough to spell out your email address in under 30 seconds. Update the 1Password extension to 8.12.50.20 or later and switch off email and username suggestions, because the default setting still leaks. For defenders, the lesson is that browser extension versions and settings belong in the same inventory as everything else you patch.

## Sources

- [Terra: 1Password's autofill menu leaked your name, email and card digits to any web page](https://www.terra.security/blog/1leak-1password-autofill-leak)
- [CyberInsider: 1Password autofill flaw lets websites see users' email addresses](https://cyberinsider.com/1password-browser-extension-autofill-data-leak/)
- [1Password Support: DOM-based extension clickjacking](https://support.1password.com/kb/202508)
- [The Hacker News: DOM-based extension clickjacking exposes popular password managers](https://thehackernews.com/2025/08/dom-based-extension-clickjacking.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
