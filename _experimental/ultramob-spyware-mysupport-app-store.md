---
title: "UltraMob Spyware: 6 Months in the App Store as MySupport"
short_title: "UltraMob Spyware"
description: "UltraMob spyware sat in Apple's App Store as MySupport, a network test app, for about six months. How it switched on, who is linked to it, and how to check."
date: 2026-12-02
order: 222
image: /assets/images/experimental/ultramob-spyware-mysupport-app-store.png
image_alt: "UltraMob spyware hidden in the MySupport iPhone app on Apple's App Store"
tags: [UltraMob spyware, MySupport app, iOS spyware, Android spyware, Osservatorio Nessuno, App Store, threat intelligence]
tldr:
  - "UltraMob is an Android and iOS spyware framework. Its iPhone version was published on Apple's App Store as MySupport, a network test app from developer MKV Srls, from April 2026 until Apple pulled it on 7 October 2026."
  - "Osservatorio Nessuno published the research on 30 November 2026, the same day as 404 Media. It attributes UltraMob to Robco SpA, an Italian company, based on shared servers and corporate records."
  - "The app stayed harmless until the user ran a signed iCloud Shortcut and redeemed a Pro code. After that it could record the microphone in the background and upload location, contacts and photos."
  - "Sensor Tower estimated fewer than 5,000 users, as reported by 404 Media. The researchers found no confirmed victims and published domains, package names and hashes."
faq:
  - q: "What is UltraMob spyware?"
    a: "UltraMob is a surveillance framework for Android and iOS documented by the Italian group Osservatorio Nessuno on 30 November 2026. It records audio and collects location, contacts, photos and, on Android, screen content and chat messages. The researchers attribute it to the Italian company Robco SpA."
  - q: "What was the MySupport app?"
    a: "MySupport was an iPhone app on Apple's App Store, listed under the developer MKV Srls, that presented itself as a tool for testing cell reachability, call quality and speed. Researchers found it was the iOS delivery vehicle for UltraMob. Apple removed it on 7 October 2026."
  - q: "How long was UltraMob on the App Store?"
    a: "About six months. Osservatorio Nessuno lists version 1.0.2 dated 2 April 2026 and the last version, 1.1.7, dated 30 September 2026. The researchers say Apple concluded its review and pulled the app on 7 October, while 404 Media, as cited by Security Affairs and Engadget, places the removal in September."
  - q: "Who is behind UltraMob?"
    a: "Osservatorio Nessuno attributes UltraMob to Robco SpA, citing domains under robcospa.com that share a server with the phishing sites and corporate records linking Robco, Makrovision Srl and MKV Srls through one administrator. Who operated the campaign and who the customers were is not known."
  - q: "How many people installed MySupport?"
    a: "Sensor Tower estimated fewer than 5,000 users, according to 404 Media as relayed by Security Affairs and Engadget. Apple does not publish download counts, and Osservatorio Nessuno says it identified no confirmed victims."
  - q: "How do I know if my iPhone has UltraMob?"
    a: "Check whether MySupport (bundle ID com.mkv.MobAssistance) was ever installed, look in the Shortcuts app for shortcuts you did not create, and review which apps have microphone, location, contacts and photos access. If you find signs, contact a digital security organisation before deleting anything."
  - q: "Did UltraMob use an iOS exploit?"
    a: "Version 1.1.7 contained code that used bad_query, a sandbox escape that was already public, to read the WhatsApp chat database. The researchers say it works only on iOS 26.0 to 26.6.1 and iOS 27.0 beta 4, so updated iPhones were not exposed to that part."
  - q: "Was UltraMob on Google Play?"
    a: "No. Security Affairs and Engadget report the Android version was not on Google Play. It was spread through fake support pages imitating Italian mobile carriers, a hospital records portal and a lottery page."
---

An app that tested your phone signal sat on Apple's App Store for about six months, and it was spyware the whole time. The Italian digital rights group Osservatorio Nessuno published the details on 30 November 2026 and named the framework UltraMob.

UltraMob spyware is a surveillance framework for Android and iOS that records the microphone and collects location, contacts and photos; on iPhone it was distributed as MySupport, an App Store app listed under the developer MKV Srls. Osservatorio Nessuno attributes it to Robco SpA, an Italian company. The story was first reported on 30 November 2026 by Osservatorio Nessuno and, the same day, by 404 Media. This article covers how the app got past review, how it switched itself on, who is linked to it and how to check a phone.

* TOC
{:toc}

## What is UltraMob spyware?

UltraMob is a commercial-grade spyware framework with an Android agent and an iOS agent. Spyware is software that secretly collects data from a device and sends it to someone else. Osservatorio Nessuno describes it as the product of a previously unknown Italian spyware vendor.

The iOS agent records audio, logs location history, copies contacts and lists and copies photos and videos. The Android agent goes further: screen recording, camera photos, browser history, Gmail notifications and messages from WhatsApp, Telegram and Messenger as the victim opens them.

### What was the MySupport app?

MySupport was the iPhone face of UltraMob. It presented itself as a network test tool that checks cell tower reachability, call quality and connection speed. The researchers analysed iOS versions 1.1.4 to 1.1.7 and Android version 2.9.1.

### Who found it?

Osservatorio Nessuno, an Italian non-profit, did the research. Its report thanks Apple's security team and Amnesty International's Security Lab. Security Affairs, citing 404 Media, says Amnesty technologist Donncha O Cearbhaill and Citizen Lab researcher Kristina Balaam reviewed the analysis.

<figure>
  <img src="/assets/images/experimental/ultramob-spyware-mysupport-app-store-key-numbers.svg" alt="Four figures on MySupport: 11 versions, six months on the store, under 5,000 users, no confirmed victims" width="1200" height="675" loading="lazy">
  <figcaption>A small but long-lived operation: eleven listed versions over six months and an estimated user base under 5,000. Data: Osservatorio Nessuno; Sensor Tower via 404 Media.</figcaption>
</figure>

## How long was MySupport on the App Store?

About six months. The researchers' version table starts at 1.0.2, dated 2 April 2026, and ends at 1.1.7, dated 30 September 2026, with nine releases in between. Each update passed Apple's review.

The investigation itself took most of the year. The first sample reached a public sandbox on 12 January 2026, research began on 12 February, and a first draft was ready on 14 September.

### When did Apple remove it?

Osservatorio Nessuno says it first contacted Apple through a partner on 1 October 2026 and that Apple concluded its review and pulled the app on 7 October. 404 Media, as cited by Security Affairs and Engadget, places the removal in September. The sources disagree, and the researchers' own timeline gives 7 October.

<figure>
  <img src="/assets/images/experimental/ultramob-spyware-mysupport-app-store-timeline.svg" alt="Timeline of the UltraMob investigation from January 2026 sample to the 30 November report" width="1200" height="675" loading="lazy">
  <figcaption>The app kept shipping updates while researchers were analysing it, and the report went public about eight weeks after the takedown. Data: Osservatorio Nessuno.</figcaption>
</figure>

## How did UltraMob get past App Store review?

It did nothing visibly harmful until an operator turned it on. Apple has not explained how the app passed review, but the design explains a lot.

### A useful-looking app that asks for real permissions

Each sensitive permission came with a plausible feature. An audio test plays numbers for the user to repeat, which justifies microphone access. Tools to deduplicate contacts and pictures justify contacts and photo access. The researchers list usage strings for photos, contacts, location (always and while in use), calendars and microphone.

### Dormant until a Shortcut and a code

The spyware stayed inert until two extra steps. First, the user runs a signed iCloud Shortcut. A Shortcut is an automation in Apple's Shortcuts app that can run actions and call web services. This one asks the command server for an address and a device ID; with no ID yet, the server answers false and nothing happens.

Second, the user redeems a "Pro" code. The app sends it to the server, receives an activation value and stores the device ID in the Keychain. From then on the Shortcut starts the agent's connections. The researchers believe operators hand out the codes by text or phone call, which would let them pick targets one by one. An Osservatorio Nessuno researcher told Engadget the code mechanism exists to avoid infecting general users.

<figure>
  <img src="/assets/images/experimental/ultramob-spyware-mysupport-app-store-ios-activation.svg" alt="Five-step flow showing how MySupport became UltraMob spyware after a Shortcut and Pro code" width="1200" height="675" loading="lazy">
  <figcaption>Review saw a network test app; the spying only started after two steps an operator had to talk the target into. Data: Osservatorio Nessuno.</figcaption>
</figure>

## What can UltraMob do on an iPhone?

Once active, the iOS agent could do the following, according to the report:

- Record the microphone with AVAudioEngine, continuing in the background or while locked and stopping when the phone is unlocked.
- Play a silent MP3 to keep itself running.
- Log location history into a local database.
- Export contacts and copy photos and videos.
- Zip the collection and upload it to a MinIO server. MinIO is open source object storage that works like Amazon S3.
- Accept Apple push notifications that reset the agent.

The command format defines actions for starting ambient recording, sending a file and uninstalling, but the researchers say only the ambient recording command is actually handled in the versions they studied.

### The bad_query exploit in version 1.1.7

The last App Store release added classes that read WhatsApp's local chat database, ChatStorage.sqlite, through bad_query. bad_query is a sandbox escape, a bug that lets an app read data outside its own container. The report says it was already public when UltraMob adopted it and works only on iOS 26.0 to 26.6.1 and iOS 27.0 beta 4. Security Affairs and Engadget say Apple patched it in August; the report itself does not give a patch date.

## How did the Android version spread?

Not through Google Play. The Android agent was pushed through phishing pages, according to the report.

### Fake carrier support pages

Osservatorio Nessuno found clones of support sites for six Italian mobile carriers: Very Mobile, TIM, Vodafone, WindTre, Lyca Mobile and Kena Mobile. It also found a copy of the medical records page of the Istituto Ortopedico Rizzoli, a public hospital, and a fake lottery page offering Amazon gift cards. Only the Very Mobile download, SupportoVery.apk, still worked; the others returned errors.

### From dropper to full control

The dropper installs two further stages. A fake "verify SIM activation" screen asks for Accessibility, the Android feature meant for assistive tools that can read the screen and tap on the user's behalf. With it, the malware grants itself notification access, unknown-source installs, battery exemption and all-files access, disables Play Protect and hides under the label "Impostazioni" (Settings). An overlay blocks uninstallation and alarm and notification volumes are set to zero.

<figure>
  <img src="/assets/images/experimental/ultramob-spyware-mysupport-app-store-android-chain.svg" alt="Five-step Android infection chain from fake carrier page to Accessibility abuse and surveillance" width="1200" height="675" loading="lazy">
  <figcaption>On Android, one Accessibility approval was enough for the malware to grant itself everything else. Data: Osservatorio Nessuno.</figcaption>
</figure>

## Who is behind UltraMob?

Osservatorio Nessuno attributes UltraMob to Robco SpA. It does not say who operated the campaign or who the customers were, and CyberInsider notes the operator remains unclear.

The evidence, as the report lays it out:

- Most phishing and command domains sit on a single server at one hosting provider.
- Several subdomains are under robcospa.com, including a Robco test environment that shares the phishing server.
- Corporate records show the same administrator for Robco SpA, Makrovision Srl and MKV Srls, the App Store publisher.
- Historical DNS and certificate records tie the UltraMob infrastructure to Robco domains.

The researchers say MKV Srls is now terminated and was likely used to pass Apple's developer verification. The app's privacy policy named a "Mobilenet Italia S.p.A." that they could not match to any active company. Security Affairs, citing 404 Media, reports that Robco and Makrovision did not answer certified email.

### Is it government spyware?

The headlines say so, but the primary report does not name customers. 404 Media, as quoted by Engadget, describes Robco as a company that makes spyware for government clients, and Security Affairs says it appears to sell to Italian government customers. Treat the customer question as open.

## Who is affected?

The confirmed exposure is small. Sensor Tower estimated fewer than 5,000 MySupport users, per 404 Media, and Osservatorio Nessuno found no confirmed victims. The number of activated devices is unknown, because only phones that ran the Shortcut and redeemed a code were spied on.

The lures point at Italian mobile users: carrier support, a public hospital and a lottery. That fits targeted use against chosen people rather than mass infection.

## How does UltraMob compare with Morpheus and other recent spyware?

It is the second Italian spyware story in a week. On 28 November 2026 Security Affairs reported on Morpheus, Android spyware that Osservatorio Nessuno named in April 2026 and that was spread through a fake Interior Ministry signing app aimed at asylum seekers.

| | UltraMob (MySupport) | Morpheus |
|---|---|---|
| Platforms | iOS and Android | Android |
| Delivery | Apple App Store (iOS), fake carrier pages (Android) | Download site imitating Poste Italiane |
| Disguise | Network test and carrier support | Interior Ministry digital signature app |
| Vendor linked | Robco SpA, per Osservatorio Nessuno | IPS, per IrpiMedia, as reported by Security Affairs |
| Activation | Shortcut plus Pro code on iOS | Not described in the coverage read |
| Reported | 30 November 2026 | 28 November 2026 (Security Affairs) |

The App Store is what sets UltraMob apart. Most commercial spyware reaches iPhones through exploits or not at all; this one passed review eleven times. The site has covered other spyware aimed at small target groups, such as [Protopterus, the Windows spyware used against families of Azerbaijani prisoners](/experimental/protopterus-malware-azerbaijan-political-prisoners/), and other official-store abuse, such as [four fake 2FA apps in the Microsoft Store](/experimental/microsoft-store-malware-fake-2fa-apps/). On Android, the Accessibility abuse resembles what we described in [TZRat, the Android malware that pairs with itself](/experimental/tzrat-android-malware-wireless-debugging-scrcpy/).

## How do you detect UltraMob?

The report publishes indicators in its IoC section; use the report for the full list rather than copies. The authors warn against relying on hashes, because each operator branding produces a different APK.

### On iPhones

- Look for MySupport, bundle ID `com.mkv.MobAssistance`, in MDM inventories or the App Store purchase history.
- Check the Shortcuts app for shortcuts the user did not create.
- Review apps holding microphone, location (Always), contacts and photos access, and battery usage.
- In managed fleets, flag network traffic to `mobassistance.com` and `supportassistances.com` and their subdomains.

### On Android phones

- Hunt for the package names `com.smart.scan.installer`, `com.smart.scan` and `com.app.smart.scan`.
- Review apps with Accessibility enabled, especially one labelled "Impostazioni" that is not the system Settings.
- Check whether Play Protect was turned off.

### For anyone who thinks they were targeted

The report advises reviewing whether anyone asked you to run a shortcut or redeem a code, checking linked devices in WhatsApp, Signal and Telegram, and auditing Google account sessions. It also says to contact a trusted organisation and not to delete the app before it is analysed.

## How do you protect against it?

1. Update iOS. The WhatsApp reading only works on iOS 26.0 to 26.6.1 and 27.0 beta 4, per the report.
2. Treat any request to run a Shortcut or redeem a code sent by text or call as hostile, even for an App Store app.
3. Refuse Accessibility requests from apps that are not assistive tools, and block sideloading on managed Android devices.
4. Audit app permissions regularly, and remove microphone and Always location access from utilities that do not need them.
5. Consider Lockdown Mode if you are at high risk, as Security Affairs advises.
6. Block the published domains at DNS and the mobile gateway, and search proxy logs for past contact.

## What is still unknown?

- **Removal date.** The researchers say 7 October; 404 Media, as cited by others, says September.
- **Operators and customers.** The report names a vendor but not who used it.
- **Activations.** The download estimate exists; the number of activated phones does not.
- **How review missed it.** Apple told 404 Media it found hidden code collecting data without disclosure, and says it rejected more than 22,000 submissions with hidden features in 2025, according to Security Affairs. It has not said how MySupport passed.
- **bad_query patch.** The August date comes from news coverage, not the report.

## The bottom line

UltraMob shows that App Store review checks what an app does on the day it is submitted, not what it does after an operator sends a code. Real spyware sat in Apple's store for six months and eleven updates. Defenders should audit Shortcuts and permissions, not only app lists, and treat "run this shortcut" from a stranger the same way they treat "install this APK".

## Sources

- [Osservatorio Nessuno: UltraMob, an Android and iOS spyware framework](https://osservatorionessuno.org/blog/2026/11/ultramob-android-and-ios-spyware-framework/)
- [404 Media: Government Malware Was Just Sitting on the Apple App Store for Months](https://www.404media.co/government-malware-was-just-sitting-on-the-apple-app-store-for-months/)
- [Security Affairs: UltraMob, Italian spyware that got onto Apple's App Store](https://securityaffairs.com/204381/malware/ultramob-italian-spyware-that-got-onto-apples-app-store.html)
- [CyberInsider: UltraMob spyware hid in Apple's App Store for six months](https://cyberinsider.com/ultramob-iphone-android-spyware-app-store/)
- [Engadget: A spyware app was reportedly on the App Store for six months](https://www.engadget.com/2331602/a-government-spyware-app-was-reportedly-on-the-app-store-for-six-months/)
- [Daily CyberSecurity: UltraMob iOS spyware lurked on the Apple App Store as MySupport](https://securityonline.info/ultramob-ios-spyware-mysupport-app-store/)
- [Security Affairs: Fake government app exposes Italy's expanding spyware industry](https://securityaffairs.com/204142/intelligence/fake-government-app-exposes-italys-expanding-spyware-surveillance-industry.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
