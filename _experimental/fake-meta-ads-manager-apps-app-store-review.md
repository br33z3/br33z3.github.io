---
title: "Fake Meta Ads Manager Apps: 19 Passed App Store Review"
short_title: "Fake Ads Manager Apps"
description: "19 fake Meta Ads Manager apps passed Apple's App Store review in 12 days and two bought the top ad slot. How they stole Facebook sessions and what to check."
date: 2026-12-04
order: 276
image: /assets/images/experimental/fake-meta-ads-manager-apps-app-store-review.png
image_alt: "Fake Meta Ads Manager apps on the App Store stealing Facebook business sessions"
tags: [fake Meta Ads Manager apps, App Store, Facebook account takeover, session hijacking, Meta Business Suite, iOS, threat intelligence]
tldr:
  - "Researcher Hussein Saleh found 19 fake Meta Ads Manager apps that Apple approved between 18 and 30 November 2026, published by 19 different developer accounts. He published the findings on 1 December and Apple removed all 19 on 2 December."
  - "Each app showed App Review a harmless business tool, then a switch on the attacker's server turned it into a Meta Ads Manager login screen. No app update was needed."
  - "The apps loaded the real facebook.com login inside their own browser and contained code to read Facebook session cookies, so two-factor authentication did not protect the account."
  - "Two of the apps bought Apple's paid search ad slot for 'ads manager' on consecutive days and appeared above Meta's own apps. The only official apps are Meta Ads Manager and Meta Business Suite from Meta Platforms, Inc."
faq:
  - q: "What are the fake Meta Ads Manager apps?"
    a: "They are 19 iPhone and iPad apps approved on Apple's App Store between 18 and 30 November 2026 that posed as business tools, then opened as 'Meta Ads Manager' and asked users to log in with Facebook. Researcher Hussein Saleh documented them on 1 December 2026 and Apple removed them the next day."
  - q: "How did the fake Ads Manager apps pass App Store review?"
    a: "Each app contained a working decoy, such as a quotes tool or shop ledger, which is what the reviewer saw. After approval, a switch on the attacker's server turned on the hidden Meta screens, so the app changed behaviour without any new version being submitted for review."
  - q: "Does two-factor authentication protect against these apps?"
    a: "No. The apps loaded Facebook's real login page inside their own browser, so the victim's password and 2FA code worked and Facebook created a real session. The app could then read the session cookies, which give access without needing the password or code again."
  - q: "Which Meta Ads Manager app is real?"
    a: "Meta's official apps for managing ads are Meta Ads Manager and Meta Business Suite, both published by Meta Platforms, Inc. Check the developer name on the App Store listing rather than the icon, and skip a top result marked Ad if it comes from another developer."
  - q: "What should I do if I logged in through a fake Ads Manager app?"
    a: "Change your Facebook password and choose to log out of all other sessions, which ends the stolen session. Then review people, partners and admins in Business Settings, check ad account payment methods and spending, delete the app and report it to Apple."
  - q: "Did Apple remove the fake Meta Ads Manager apps?"
    a: "Yes. According to Saleh and BleepingComputer, Apple removed all 19 apps by 2 December 2026, a day after the investigation was published. Apple did not answer BleepingComputer's questions about how the apps were approved."
  - q: "Who is behind the fake Ads Manager apps?"
    a: "No one has been publicly identified. Saleh found the same cookie list, storage keys and Vietnamese text in all three apps he analysed, and concludes one operator used one template. The developer names on the listings may belong to bought or misused accounts."
  - q: "Is this only a Facebook problem?"
    a: "Saleh argues it is not. The same decoy, remote switch and in-app login could be used against any service whose customers log in through a web page, such as banks, email providers or crypto exchanges."
---

Apple approved 19 copies of the same fake app in 12 days, and then sold two of them the top search ad above Meta's real app. Every one of them opened Facebook's genuine login page inside its own browser and took the session behind it, 2FA included.

The fake Meta Ads Manager apps were 19 iPhone and iPad apps, released between 18 and 30 November 2026 under 19 different developer names, that posed as business tools during App Store review and switched to a Meta Ads Manager login once live. The story was first reported on 1 December 2026 by independent researcher Hussein Saleh on his own site, and BleepingComputer confirmed on 3 December that Apple had removed all 19. This article explains how the decoy-then-switch trick works, why two-factor authentication did not help, who is exposed and what ad account owners and security teams should check now.

* TOC
{:toc}

## What are the fake Meta Ads Manager apps?

They are lookalike apps that copied the name and icon of Meta Ads Manager, the app businesses use to run and pay for ads on Facebook and Instagram. Saleh found 19 of them by running 12 search terms across 10 national App Stores on 1 December 2026. All had no ratings, were between 2.5 and 10 MB, and listed an individual's name as the developer.

The names were built from the same parts: "Ads Manager" plus Hub, Suit, Studio, Desk Pro or Offer Lap. One, "Ads Manаger Retail Ledger", used a Cyrillic letter in place of a Latin "a". That is a homoglyph: a character from another alphabet that looks identical, used to slip past name filters.

<figure>
  <img src="/assets/images/experimental/fake-meta-ads-manager-apps-app-store-review-key-numbers.svg" alt="Four figures: 19 fake apps approved in 12 days, across 10 App Store countries, two days in the paid ad slot" width="1200" height="675" loading="lazy">
  <figcaption>One operator, one template, a new app nearly every day for two weeks. Data: Hussein Saleh.</figcaption>
</figure>

### Who found them?

Hussein Saleh, a security researcher who publishes investigations and vulnerability write-ups on his own site. He first reported the same scheme to Apple in July 2025 and says Apple closed that report as out of scope. After his December reports went unanswered, he shared the findings with BleepingComputer, which contacted Apple. Apple removed the apps but did not answer BleepingComputer's questions.

### Why target Meta Ads Manager?

Business accounts are worth more than personal ones. Behind a Meta business login sit ad accounts with saved payment cards, Pages with large audiences and a business portfolio that can run paid campaigns. Saleh makes the same point: accounts with ad budgets and payment cards are worth a lot, and Meta's own ad apps have been impersonated before (see the comparison below).

## How did the fake apps pass App Store review?

They showed the reviewer a different app from the one users later got. Saleh describes each app as two apps in one: a working decoy and a hidden Meta login, with a switch on the attacker's server deciding which one opens.

### The decoy

The decoy is a real, harmless app. In the 2026 wave it was a sales, catalog or gift card dashboard filled with sample data. The App Store screenshots, description and the version Apple's reviewer saw all showed only the decoy. Ads Manager Marketing Suit, for example, described itself as a wholesale quotes app.

### The remote switch

After approval, the operator flipped the switch. From then on, opening the app showed a Meta splash screen and a "Log in with Facebook" button, while the App Store page still showed the decoy. No update was submitted, so there was nothing new for Apple to review, and the operator could turn the switch off again if anyone looked closely.

Saleh demonstrated this on 1 December 2026. With airplane mode on, Ads Manager Offer Lap ran as a normal business tool. Seconds after he went back online, the same unchanged app became "Meta Ads Manager" with a Facebook login. In July 2025 he saw an earlier app open as a notepad one day and as a fake Meta Business Suite the next, with no update in between.

<figure>
  <img src="/assets/images/experimental/fake-meta-ads-manager-apps-app-store-review-decoy-switch-chain.svg" alt="Six-step chain from decoy app passing review to Facebook account takeover through stolen session cookies" width="1200" height="675" loading="lazy">
  <figcaption>The app never changes; only the attacker's server-side switch does. Data: Hussein Saleh; BleepingComputer.</figcaption>
</figure>

### Apple's rules already banned this

Apple's guidelines have long prohibited hidden or undocumented features. On 16 October 2026, Apple moved that rule into its own guideline, 2.5.19, which makes hiding features grounds for removal and account termination. Six weeks later the 19 apps were approved anyway. A rule checked at submission cannot see a feature that is switched on afterwards.

## How did the apps steal Facebook accounts?

They did not fake the Facebook login page. They loaded the real one, inside a browser the app controlled, and read the session it created. A session cookie is the small token a website stores after login so you stay signed in; whoever holds it is treated as you.

### A real login page in the app's own browser

When a victim tapped Continue, a sheet showed facebook.com's genuine login form, with no address bar. Saleh notes that iOS did not show its usual system prompt asking whether the app may use facebook.com to sign in. The password and 2FA code were correct, so Facebook created a fully signed-in session.

### What was inside the apps

Saleh downloaded three of the apps, from three different developer accounts, and examined the readable parts of the files without decrypting the code. All three contained:

- The names of Facebook session cookies, including c_user (the account ID) and xs (the session secret), plus datr, fr, sb, fbl_st and wl_cbv.
- Storage keys such as saved_fb_c_user and pending_switch_backup_cookies.
- A detector for Facebook pages, including phrases for Ads Manager, Meta Business and security checkpoints.
- Vietnamese strings in the same kit.
- Apple's in-app browser cookie store, injected page scripts, base64 encoding and network upload functions.

What was missing was just as telling. None used Apple's system sign-in window (ASWebAuthenticationSession), Safari's view controller or Meta's official Facebook SDK, and none declared a Facebook app ID. A legitimate "Log in with Facebook" app normally uses those, partly because they keep the website's cookies away from the app. BleepingComputer, which reviewed Saleh's material, also reports code and strings consistent with session cookie theft in at least three apps.

### What happened after login

In 2025, Saleh logged in to one of the earlier apps with a Meta test account, a separate account Meta provides for security testing. Within two to four hours, the account's ad account and business portfolio disappeared, and posts promoting dangerous organizations appeared under his name. He reads the pattern as: take the business assets, then post content that gets the real owner banned.

## Why two-factor authentication did not help

Two-factor authentication protects the login step. This scheme lets the victim complete the login step honestly and then takes what comes after it. Once the c_user and xs cookies are loaded into another browser, the attacker is inside the account with 2FA already satisfied, including Ads Manager and Business Suite on the web.

Saleh adds a detail defenders should note. Facebook's "Where you're logged in" list will not flag the theft clearly, because the session was created on the victim's own phone, from their own location. The victim also has no reason to change their password, since everything they saw was genuine.

## How did the fake apps rank above Meta's real app?

They paid for it. Apple Search Ads lets any developer bid on a search term. On 30 November 2026, the first result for "ads manager" was AdCampaign Analytics, marked Ad, a two-week-old app with no ratings and a Meta-like icon. On 1 December, Ads Manager Marketing Suit held the same paid slot. Both sat above Meta Ads Manager and Meta Business Suite.

Saleh points to Apple's own advertising policies, which require licensed use of other parties' logos and forbid ads that mislead users into handing over personal information. He says the same thing happened in 2025, when one reported app was still running as an ad above Meta's apps on 6 September 2025.

## Timeline: from the first report to the November 2026 wave

The 2026 wave is the same scheme Saleh reported 16 months earlier. Apple removed individual apps then too, and new ones kept being approved.

| Date | Event |
|---|---|
| 19 July 2025 | Saleh files a report with Apple covering three apps, hashes and steps to reproduce |
| 13 to 15 August 2025 | Apple says malicious apps are out of scope for Product Security and closes the report |
| 6 September 2025 | A reported app is still live and running as an ad above Meta's apps |
| 16 October 2026 | Apple adds guideline 2.5.19 on hidden features |
| 18 to 30 November 2026 | 19 new lookalike apps are released |
| 30 November and 1 December 2026 | Two fake apps hold the paid "ads manager" slot on consecutive days |
| 1 December 2026 | Saleh publishes his investigation |
| 2 December 2026 | Apple removes all 19 apps without public comment |
| 3 December 2026 | BleepingComputer reports the removal after contacting Apple |

<figure>
  <img src="/assets/images/experimental/fake-meta-ads-manager-apps-app-store-review-report-timeline.svg" alt="Timeline from the July 2025 report to Apple to the removal of all 19 apps on 2 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The scheme was reported, closed as out of scope and back 16 months later. Data: Hussein Saleh; BleepingComputer.</figcaption>
</figure>

### How fast did the operator publish?

Very fast. Based on the release dates in Saleh's table, new apps arrived in steady batches, with five released on 25 November alone and four on 30 November. A cadence like that suggests the operator expects some apps to be removed and plans to replace them.

<figure>
  <img src="/assets/images/experimental/fake-meta-ads-manager-apps-app-store-review-release-timeline.svg" alt="Bar chart of the 19 fake Ads Manager apps grouped by release date in November 2026" width="1200" height="675" loading="lazy">
  <figcaption>Releases picked up toward the end of the wave, peaking on 25 and 30 November. Data: Hussein Saleh's list of 19 apps.</figcaption>
</figure>

## Who is affected and how to check exposure

Anyone who installed a third-party "Ads Manager" style app on an iPhone or iPad between 18 November and 2 December 2026 and logged in to Facebook through it should treat the account as compromised. Marketing staff, agencies and small business owners who manage ads from a phone are the obvious targets.

How to check:

- **The app's developer.** Meta's official apps are Meta Ads Manager and Meta Business Suite, both from Meta Platforms, Inc. Any other developer name means the app was not Meta's.
- **Bundle IDs and app IDs.** Saleh's investigation lists all 19 App Store IDs and bundle IDs, such as com.business.quoteflow and com.dragon.audiencemap. Mobile device management inventories can be searched for them.
- **Business assets.** Look for new admins, partners or people in Business Settings, changed payment methods and unexpected ad spend.
- **Account content.** Posts you did not write are a late but clear sign.

Saleh notes that IPA file hashes differ per download because Apple encrypts each copy, so bundle IDs and the shared strings are the stable markers. The full list is on his site rather than reproduced here.

## How to detect fake Ads Manager apps in an organisation

For security teams, the question is less about one app and more about catching the pattern. These signals come from the behaviour the sources describe.

### Mobile and identity signals

- **MDM app inventory.** Flag apps whose display name contains a major brand's product name but whose publisher is not that brand. Watch for homoglyphs in app names.
- **Meta Business audit trail.** Review the business portfolio's activity for new users, removed admins, new payment methods and campaigns created outside normal hours.
- **Session anomalies.** The same Facebook session in use from two devices or networks at once is a sign of cookie replay, even when the login itself looked normal.

## What should defenders and ad account owners do?

1. **Reset and sign out everywhere.** Change the Facebook password and choose to log out of all other sessions. That invalidates the stolen cookies.
2. **Do not trust the session list.** Log out of everything even if "Where you're logged in" looks normal, because the stolen session looks like your own.
3. **Clean up the business portfolio.** Remove unknown people, partners and admins from Business Settings and from each ad account.
4. **Check money first.** Review payment methods and recent spend on every ad account, and contact the card issuer if charges are unfamiliar.
5. **Delete and report the app.** Remove it from the device and report it through reportaproblem.apple.com as a scam or fraud.
6. **Install from the publisher, not the search.** Reach business apps from the vendor's own website or a pinned App Store link, and ignore the top result marked Ad when the developer name does not match.
7. **Set an MDM policy.** For managed devices, allow-list the official Meta apps and block lookalikes, especially for staff who hold admin rights on ad accounts.

## How does this compare to earlier App Store abuse?

Fake Meta business apps are not new, and other malicious apps have slipped past App Review in 2026. What stands out here is the combination of a remote switch, a genuine login page and paid placement.

| Case | When | How it got users | What it took |
|---|---|---|---|
| Fake Meta Ads Manager apps (this wave) | November 2026 | Paid "ads manager" search ad, lookalike icon | Facebook session cookies, ad accounts |
| [UltraMob spyware as MySupport](/experimental/ultramob-spyware-mysupport-app-store/) | April to October 2026 | Network test app, activated by a Shortcut and code | Microphone, location, contacts, photos |
| [SYS010 fake wallpaper ads](/experimental/sys010-malware-fake-wallpaper-ads-meta-business/) | From October 2026 | Meta ads for fake wallpaper apps on Windows | Meta Business sessions, cookies |
| Earlier fake Meta apps, as cited by Saleh | 2022 to 2025 | Lookalike Ads Manager and Business Suite apps | Facebook logins |

The UltraMob case, which ran for about six months, shows a similar gap: an app that behaves differently after approval. SYS010 shows the same appetite for Meta business accounts on the desktop side. Session theft also links this case to identity attacks that skip passwords entirely, like the [device code phishing campaign that planted rogue Entra devices](/experimental/device-code-phishing-rogue-entra-devices-305-tenants/).

### Why the in-app browser matters

The technical root is an in-app browser, a web view an app embeds to show web pages. Unlike Apple's system sign-in window, a web view the app owns can read the cookies of any page it loads. Saleh's point is that this works for any login: a bank, Google, Microsoft 365, PayPal or an exchange, loaded the same way, would hand over its session the same way.

## What is still unknown?

Several important questions are not answered by the sources.

- **How many people logged in.** No victim count has been published, and Apple does not publish download numbers.
- **Who the operator is.** The Vietnamese strings and shared code point to one operator, but nobody has been named. The developer names on the listings may belong to bought or misused accounts, as Saleh notes.
- **Where the cookies went.** In the 2026 apps the server address is decoded at runtime and was not recovered. The 2025 apps sent data to a path pointing at a Telegram bot.
- **What Apple changed.** Apple removed the apps but has not said whether review or ad sales checks will change. BleepingComputer says Apple did not respond to repeated requests.
- **Meta's view.** None of the sources include a statement from Meta.

## The bottom line

The fake Meta Ads Manager apps did not exploit a bug in iOS or Facebook. They exploited a review that happens once and an ad system that sells a brand's search term to anyone. A real login page inside an app you do not trust is still a phishing page, so anyone who signed in through one of these apps should log out of every session today, whatever the session list says.

## Sources

- [Hussein Saleh: 19 Fake Meta Ads Manager Apps Passed App Store Review in 12 Days (1 December 2026)](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/)
- [BleepingComputer: Fake Meta Ads Manager apps in App Store stole Facebook accounts (3 December 2026)](https://www.bleepingcomputer.com/news/security/fake-meta-ads-manager-apps-in-app-store-stole-facebook-accounts/)
- [iThinkDiff: 19 Fake Meta Ads Manager Apps Slipped Past App Review on iPhone (3 December 2026)](https://www.ithinkdiff.com/fake-meta-ads-manager-apps-app-store-review/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
