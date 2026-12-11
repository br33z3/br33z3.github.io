---
title: "Paragon Spyware in Thailand: 5 Hacks, Survived Updates"
short_title: "Paragon Spyware Thailand"
description: "Paragon spyware hit Thai opposition leader Natthaphong Ruengpanyawut's iPhone 5 times in 2026, Citizen Lab says, and was set up to survive iOS updates."
date: 2026-12-11
order: 377
image: /assets/images/experimental/paragon-spyware-thailand-opposition-leader.png
image_alt: "Paragon spyware case against Thai opposition leader Natthaphong Ruengpanyawut's iPhone in 2026"
tags: [Paragon spyware, Graphite, Citizen Lab, Thailand, iPhone, mercenary spyware, threat intelligence]
tldr:
  - "Citizen Lab reported on 10 December 2026 that it attributes, with high confidence, the compromise of Thai opposition leader Natthaphong Ruengpanyawut's iPhone to Paragon's mercenary spyware."
  - "The phone was exploited at least five times between February and June 2026, each close to a political moment, and some spyware functions, including message theft, were configured to survive reboots and iOS updates."
  - "Citizen Lab does not attribute the attack to any Paragon customer. A Thai phone number linked to the attacker was found on the device, and the Thai government has denied involvement."
  - "The attribution rests on two indicators first seen in 2025 Italian cases: an activity pattern called PRETZELBATH and persistent iOS changes called PRETZELBASKET."
faq:
  - q: "What is Paragon spyware?"
    a: "Paragon Solutions is a surveillance company founded in Israel in 2019 that sells spyware called Graphite to government customers. Citizen Lab has attributed infections of journalists in Italy and, in December 2026, of Thailand's opposition leader to it."
  - q: "Who was hacked with Paragon spyware in Thailand?"
    a: "Natthaphong Ruengpanyawut, leader of the opposition People's Party, who ran for prime minister in the February 2026 election. Citizen Lab analysed his iPhone at his request and published its findings with his consent."
  - q: "Who was behind the Paragon attack on Natthaphong?"
    a: "Citizen Lab is not attributing the infection to any Paragon customer. It found a Thai phone number on the device that it associates with the attacker. The Thai government has called suggestions of state involvement baseless."
  - q: "Can Paragon spyware survive an iOS update?"
    a: "In this case, yes. Citizen Lab says some functions, including message exfiltration, were configured to persist across restarts and iOS updates, because the February infections modified files within the phone's operating system."
  - q: "How did Paragon get into the iPhone?"
    a: "Citizen Lab assesses that the February 2026 access came through an Apple service it does not name, and that changes Apple made later mitigate those entry points. No CVE has been published for this case."
  - q: "What are PRETZELBATH and PRETZELBASKET?"
    a: "They are Citizen Lab's names for two Paragon indicators. PRETZELBATH is an activity pattern on the device, and PRETZELBASKET is a set of persistent modifications to iOS. Both were first found in the 2025 Italian Paragon cases."
  - q: "What should I do if I get an Apple threat notification?"
    a: "Verify it by signing in at account.apple.com, take it seriously, and get expert help such as the Access Now Digital Security Helpline. Apple also recommends updating to the latest software and enabling Lockdown Mode."
  - q: "Was Abhisit Vejjajiva also hacked?"
    a: "Former prime minister Abhisit Vejjajiva said in November 2026 that he also received an Apple warning, but his party's spokesman said his phone was not compromised. Citizen Lab's report covers only Natthaphong's device."
---

Paragon's spyware did not just break into the iPhone of Thailand's opposition leader once. It rewrote parts of the phone's operating system so it could keep stealing messages through restarts and iOS updates, and its operator came back at least four more times, each visit lining up with a political flashpoint.

On 10 December 2026 the Citizen Lab at the University of Toronto reported that it attributes, with high confidence, the compromise of People's Party leader Natthaphong Ruengpanyawut's iPhone to Paragon spyware. The device was exploited at least five times between February and June 2026. Citizen Lab does not say which Paragon customer ran the operation. The story first surfaced on 3 November 2026, when Natthaphong posted Apple's threat notification, as reported by AFP; the attribution to Paragon is the new development.

* TOC
{:toc}

## What is Paragon spyware?

Paragon spyware is the surveillance product of Paragon Solutions, a company established in Israel in 2019 that sells a tool called Graphite. Mercenary spyware is the term researchers and Apple use for commercial hacking tools that a private company builds and sells to governments for targeting specific people.

Citizen Lab's March 2025 report on the company says its founders include former Israeli prime minister Ehud Barak and Ehud Schneorson, a former commander of Israel's Unit 8200. The same report describes Graphite as reportedly giving access to instant messaging apps on a device rather than taking complete control of the phone, which is how Paragon set itself apart from NSO Group's Pegasus.

### Who owns Paragon now?

According to corporate records cited by Citizen Lab, all shares in Paragon Israel were transferred on 13 December 2024 to Paragon Parent Inc., a Delaware company. Reporting cited in that report says the US private equity firm AE Industrial Partners was behind the deal, worth a reported 500 million dollars upfront. Reuters, in its December 2026 story, describes Paragon as US-owned and founded by Israeli intelligence veterans.

### What Paragon says about its customers

In 2021, a Paragon executive told Forbes the company would only sell to governments that respect fundamental rights, and that authoritarian regimes would never be customers, as quoted by Citizen Lab. Paragon did not immediately respond to Reuters' requests for comment on the Thai findings.

## Who is Natthaphong Ruengpanyawut?

Natthaphong Ruengpanyawut is the leader of the People's Party, Thailand's progressive opposition party, and was its candidate for prime minister in the 8 February 2026 general election. His party came second. Citizen Lab notes he first entered parliament in 2019 and is the party's youngest leader.

He was appointed head of the opposition on 14 May 2026. He and 44 other politicians also face a case over their attempt to amend Thailand's lese-majeste law, which makes insulting the monarchy a crime. That case appears repeatedly in Citizen Lab's infection timeline.

## What did Citizen Lab find on the iPhone?

Citizen Lab found that the phone was first infected around 4 and 9 February 2026, then exploited three more times, around 13 March, 19 May and 26 June. The researchers, John Scott-Railton and Bill Marczak, write that the operator may have held a degree of unbroken access from February until forensic artefacts were collected starting in November 2026, and possibly after that.

<figure>
  <img src="/assets/images/experimental/paragon-spyware-thailand-opposition-leader-timeline.svg" alt="Timeline of five Paragon exploitations of Natthaphong's iPhone from February to June 2026, then disclosure" width="1200" height="675" loading="lazy">
  <figcaption>Every exploitation date sits beside a political event, and the operator may have kept access for months. Data: Citizen Lab, AFP.</figcaption>
</figure>

### Why do the dates matter?

Citizen Lab lines up each exploitation with Thai politics. This is its own comparison, reproduced in summary:

| Approximate date | What was happening, per Citizen Lab |
|---|---|
| 4 Feb 2026 | Two days before the People's Party's final election rally |
| 9 Feb 2026 | Day after the election; Natthaphong called for an investigation into the results, and the government said he and 44 others had committed wrongdoing over the lese-majeste amendment |
| 13 Mar 2026 | Day before Parliament's first sitting, when the party was to decide on a candidate for speaker |
| 19 May 2026 | He petitioned the constitutional court over an emergency decree, five days after becoming opposition leader |
| 26 Jun 2026 | Two days before local elections, and several days before a Supreme Court hearing on the lese-majeste matter |

Citizen Lab also says this list does not rule out other exploitation dates.

## How did the spyware survive iOS updates?

Citizen Lab says the two February infections modified files within the phone's operating system, and the three later exploitations relied on those modifications. Some Paragon functions, including message exfiltration, were configured to keep working across reboots and iOS updates.

Persistence, in security terms, means malware surviving events that would normally remove it, such as a restart or a software update. The Hacker News notes that the 2025 Italian Paragon report described no way for the spyware to survive a restart or an update, which makes this case a step up in what has been documented for Paragon.

<figure>
  <img src="/assets/images/experimental/paragon-spyware-thailand-opposition-leader-persistence.svg" alt="Five-stage flow showing how the Paragon infection persisted on the iPhone from February onwards" width="1200" height="675" loading="lazy">
  <figcaption>The February infections changed the operating system itself, which let later visits and ongoing message theft build on them. Data: Citizen Lab.</figcaption>
</figure>

### What could the spyware take?

Citizen Lab writes that Paragon's spyware can hijack functionality inside iOS to enable persistent surveillance, including uploading call history and chat messages from apps such as Signal and WhatsApp. End-to-end encryption does not help once spyware reads messages on the device itself.

### What were the later exploitations for?

Citizen Lab has not established their purpose, since the operator may already have had access. It lists three possibilities: maintaining or updating the implant, cleaning up indicators, or loading new capabilities.

## How did Citizen Lab tie it to Paragon?

The attribution rests on two indicators Citizen Lab first found while analysing the Italian Paragon cases it confirmed in 2025:

- **PRETZELBATH:** an activity pattern on the device.
- **PRETZELBASKET:** a set of persistent modifications to iOS.

Citizen Lab does not publish the technical details of either. That is a deliberate choice in this field: describing an indicator precisely can teach the vendor how to remove it. It means outside researchers cannot yet reproduce the finding, and readers have to weigh Citizen Lab's track record. Reuters quotes the lab's statement that it found multiple indicators previously seen in 2025 cases of confirmed infections of Italian journalists.

<figure>
  <img src="/assets/images/experimental/paragon-spyware-thailand-opposition-leader-key-numbers.svg" alt="Four figures: five exploitations, two Paragon indicators, 30-plus Thai Pegasus victims and 90 WhatsApp users" width="1200" height="675" loading="lazy">
  <figcaption>Thailand's opposition leader joins a short but growing list of confirmed Paragon targets, in a country with a spyware history. Data: Citizen Lab, Reuters.</figcaption>
</figure>

## How did the attackers get in?

Citizen Lab assesses that the February 2026 access was obtained through an Apple service, which it does not name, and that changes Apple made afterwards mitigate those vectors. No CVE number has been published for this case.

That differs from the Italian case. In June 2025 Citizen Lab reported that a Paragon customer used a zero-click iMessage attack against journalists, and Apple confirmed it was fixed in iOS 18.3.1 and assigned CVE-2025-43200. A zero-click attack needs no action from the victim: no link to tap, no file to open.

## Who was behind the attack on Natthaphong?

Nobody has been publicly identified. Citizen Lab says it is not attributing the infection to a particular Paragon customer at this time. It does note a Thai phone number on the device that it associates with the attacker and with the February infections, without further detail.

Natthaphong's party said in November that the state could be behind the targeting. Deputy spokesperson Napath Narangsiya argued that spyware deployed like Pegasus had to come from a state actor, AFP reported. Government spokesman Ekkapob Pianpises called that baseless, and said no budget had been allocated to buy Pegasus in the current or previous financial year. A government spokesperson did not immediately respond to the new findings, Reuters reported.

Citizen Lab's March 2025 infrastructure mapping listed suspected Paragon deployments in Australia, Canada, Cyprus, Denmark, Israel and Singapore. Thailand was not on that list. This article does not speculate beyond what the sources say.

## How does this compare with earlier spyware cases?

Thailand has been here before. In July 2022 Citizen Lab, with Thai groups iLaw and DigitalReach, forensically confirmed that at least 30 Thai pro-democracy activists and others were infected with NSO Group's Pegasus between October 2020 and November 2021. That investigation also began with Apple threat notifications. The same two Thai organisations are working on the Paragon case.

| | Pegasus in Thailand | Paragon in Italy | Paragon in Thailand |
|---|---|---|---|
| Reported | July 2022 | 2025 | 10 December 2026 |
| Vendor | NSO Group | Paragon (Graphite) | Paragon |
| Confirmed targets | At least 30 activists and others | Journalists and activists | Opposition leader |
| Trigger | Apple notifications, Nov 2021 | WhatsApp and Apple notifications | Apple notification, Nov 2026 |
| Entry point | Not covered here | Zero-click iMessage, CVE-2025-43200 | An unnamed Apple service |
| Persistence across updates | Not covered here | None described | Yes, for some functions |
| Customer named | No | Italy acknowledged some use | No |

In Italy, the parliamentary committee overseeing the intelligence services acknowledged in June 2025 that the government had used Graphite against two activists, according to Citizen Lab. No such acknowledgement exists for Thailand. Meta said in 2025 it had detected Paragon attempts against 90 WhatsApp users in more than two dozen countries, Reuters notes.

For other recent surveillance cases against civil society, see our analysis of [Protopterus, the Windows spyware aimed at families of Azerbaijani political prisoners](/experimental/protopterus-malware-azerbaijan-political-prisoners/), and of [UltraMob, spyware that sat in the App Store for six months](/experimental/ultramob-spyware-mysupport-app-store/).

## Who else is at risk?

Apple says mercenary spyware is deployed against a very small number of people, often journalists, activists, politicians and diplomats, and that it has sent threat notifications to users in more than 150 countries since 2021. The November 2026 notification Natthaphong posted said it went to targeted users in 110 countries, AFP reported.

Former prime minister and Democrat Party leader Abhisit Vejjajiva also said he received an Apple warning in November. His party's spokesman said his phone was not compromised. Citizen Lab's report covers Natthaphong's device only.

### Does this affect ordinary iPhone users?

There is no sign of that. The attack required a commercial spyware platform and a chosen target. For organisations, the relevant group is staff whose role makes them targets: executives, lawyers, journalists, campaign staff and anyone handling political or diplomatic contacts.

## How can you detect Paragon spyware?

You probably cannot detect it yourself, and the sources do not suggest you try alone. Citizen Lab has not published the PRETZELBATH or PRETZELBASKET details, so there is no public indicator list to scan for. Detection in this case came from three places:

1. **Vendor alerts.** Apple's threat notification is what led Natthaphong to ask for analysis. Apple calls these high-confidence alerts, delivered on the iPhone lock screen and in Settings, by email from threat-notifications@email.apple.com, and as a banner at account.apple.com.
2. **Expert forensics.** Citizen Lab examined forensic artefacts collected from the device. For organisations, that means routing at-risk staff to specialists rather than to a standard mobile device management scan.
3. **Open tooling for experts.** The open-source Mobile Verification Toolkit, [mvt-project/mvt](https://github.com/mvt-project/mvt), is the common open-source tool for checking phones for signs of compromise. The GitHub API shows about 16,400 stars and a latest release, v2026.11.30, from 30 November 2026. It finds what its indicator files describe, so a clean result is not proof against Paragon.

### What can a security team log?

Because the spyware lives on the phone, network and endpoint logs inside the company see little. Useful signals are administrative: a record of which staff received an Apple, WhatsApp or Google threat notification and when, the iOS version on each managed phone, and whether Lockdown Mode is on for high-risk users. No MITRE ATT&CK mapping or network indicators were published for this case.

## What should defenders do?

The steps below follow Apple's and Citizen Lab's guidance. They are in priority order.

1. **Treat any threat notification as real until shown otherwise.** Verify it by signing in at account.apple.com. Apple says genuine alerts never ask you to click links, open files, install profiles or give a password.
2. **Get expert help fast.** Apple and Citizen Lab both point to the Access Now Digital Security Helpline, available 24 hours a day. Amnesty International's Security Lab also takes cases.
3. **Keep iOS current.** Citizen Lab says Apple's later changes mitigate the entry points used in February. Note the limit: once installed, this implant was configured to survive updates, so patching prevents new infections but may not remove an existing one.
4. **Turn on Lockdown Mode for people at risk.** Apple describes it as an optional, extreme protection that blocks most message attachment types, link previews, some web technologies, unsolicited FaceTime calls and Apple service invitations from unknown contacts.
5. **Plan for compromise of chat apps.** Signal and WhatsApp were named as data sources. Move the most sensitive conversations to separate, minimal devices where the role justifies it.
6. **Keep a notification register.** Record who received an alert and when, so a later forensic finding can be placed on a timeline, as Citizen Lab did here.

<figure>
  <img src="/assets/images/experimental/paragon-spyware-thailand-opposition-leader-response-steps.svg" alt="Four steps to follow after receiving an Apple mercenary spyware threat notification" width="1200" height="675" loading="lazy">
  <figcaption>The first move after an alert is verification and expert help, not a factory reset. Sources: Apple Support, Citizen Lab.</figcaption>
</figure>

## What is still unknown?

The report is short and Citizen Lab calls its analysis ongoing. Several questions remain open:

- **The customer.** No Paragon customer is named. The Thai phone number is the only clue made public.
- **The Apple service.** Citizen Lab does not name the service used for initial access, and no CVE has been published.
- **The persistence mechanism.** The report says the February infections modified operating system files, but not which ones or how they survive updates.
- **The scope.** It is not known whether other People's Party members or Thai politicians were infected. Only one device is covered.
- **The later visits.** The purpose of the March, May and June exploitations has not been established.
- **Paragon's response.** The company did not respond to Reuters, and Apple did not address the Thai cases directly.

Sources broadly agree on the facts. The main difference is framing: Reuters describes Paragon as US-owned, while Citizen Lab's 2025 report describes the ownership as reported rather than confirmed from shareholder records, which are not public.

## The bottom line

Citizen Lab has, with high confidence, tied Paragon spyware to five exploitations of the Thai opposition leader's iPhone across an election year, with message theft built to outlast iOS updates. Who paid for it is still unknown. For anyone in a targeted role, the practical lesson is that an Apple threat notification deserves an immediate call to experts, because patching alone may not remove an implant that is already there.

## Sources

- [Citizen Lab: Thai Opposition Leader Hacked With Paragon Spyware During 2026 Elections (10 December 2026)](https://citizenlab.ca/research/thai-opposition-leader-hacked-with-paragon-spyware-during-2026-elections/)
- [Bangkok Post (Reuters): Thai opposition leader targeted by Paragon spyware, watchdog says](https://www.bangkokpost.com/thailand/politics/3370556/thai-opposition-leader-targeted-by-paragon-spyware-watchdog-says)
- [The Star (AFP): Thai opposition leader targeted in spyware attack, party says (4 November 2026)](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/04/thai-opposition-leader-targeted-in-spyware-attack-party)
- [The Hacker News: Thai Opposition Leader's iPhone Hacked With Spyware Built to Survive Reboots and iOS Updates](https://thehackernews.com/2026/12/thai-opposition-leaders-iphone-hacked.html)
- [Citizen Lab: First Forensic Confirmation of Paragon's iOS Mercenary Spyware Finds Journalists Targeted (2025)](https://citizenlab.ca/research/first-forensic-confirmation-of-paragons-ios-mercenary-spyware-finds-journalists-targeted/)
- [Citizen Lab: A First Look at Paragon's Proliferating Spyware Operations (2025)](https://citizenlab.ca/research/a-first-look-at-paragons-proliferating-spyware-operations/)
- [Citizen Lab: GeckoSpy, Pegasus spyware used against Thailand's pro-democracy movement (2022)](https://citizenlab.ca/2022/07/geckospy-pegasus-spyware-used-against-thailands-pro-democracy-movement/)
- [Apple Support: About Apple threat notifications and protecting against mercenary spyware](https://support.apple.com/en-us/102174)
- [Apple Support: About Lockdown Mode](https://support.apple.com/en-us/105120)
- [GitHub: mvt-project/mvt (Mobile Verification Toolkit)](https://github.com/mvt-project/mvt)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
