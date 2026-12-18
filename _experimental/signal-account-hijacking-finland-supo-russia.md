---
title: "Signal Account Hijacking: Finland Warns of Russian Spies"
short_title: "Signal Hijacking"
description: "Signal account hijacking by Russian intelligence rose in 2026, Finland's SUPO warns: fake support chats steal recovery keys and QR codes link spy devices."
date: 2026-12-18
order: 498
image: /assets/images/experimental/signal-account-hijacking-finland-supo-russia.png
image_alt: "Signal account hijacking social card: Finland's SUPO warns Russian intelligence targets officials"
tags: [Signal account hijacking, SUPO, Russian intelligence, Signal phishing, UNC5792, linked devices, Finland]
tldr:
  - "On 17 December 2026 Finland's Security and Intelligence Service (SUPO) warned that Russian intelligence services have tried to hijack the Signal accounts of Finnish users, and that intelligence-gathering in messaging apps increased in 2026."
  - "SUPO describes two methods: a fake Signal support chat that asks for the 64-character recovery key, and a message from a fake acquaintance with a QR code that links the attacker's device to the victim's account."
  - "Targets are central government staff in foreign and security policy and the management of defence companies. SUPO did not say whether any account was actually taken over."
  - "Signal's encryption is not broken in either method. Defenders should audit linked devices, rotate recovery keys and teach staff that real support never asks for codes or keys in a chat."
faq:
  - q: "What did SUPO say about Signal?"
    a: "Finland's Security and Intelligence Service said on 17 December 2026 that it knows of several phishing campaigns in which Russian intelligence services tried to take over the messaging accounts of Finnish users, mostly on Signal, and that this activity increased during 2026."
  - q: "Has Signal been hacked?"
    a: "No. Neither SUPO nor the FBI and CISA describe a flaw in Signal or a break in its encryption. The attacks trick individual users into handing over a recovery key or scanning a QR code that links the attacker's device to their account."
  - q: "Who is behind the Signal account hijacking in Finland?"
    a: "SUPO attributes the campaigns to Russian intelligence services without naming an agency. Investigative journalist Christo Grozev suggested the latest wave may be the work of the FSB's 16th Center, but that is his assessment, not SUPO's finding."
  - q: "What is the Signal recovery key and why do attackers want it?"
    a: "It is a 64-character key generated on the phone that unlocks Signal Secure Backups. According to the FBI and CISA, an attacker who gets it can restore the backup, read historical private and group messages, and take over the account on a new device."
  - q: "How does the QR code trick work?"
    a: "The QR code is not a group invite or a security check but a device-linking code. Scanning it adds the attacker's computer or tablet as a linked device, which then receives the victim's new messages in parallel without the victim being logged out."
  - q: "How do I check if someone linked a device to my Signal account?"
    a: "Open Signal's settings and review the Linked devices list, as Google's threat intelligence team recommends. Remove any device you do not recognise, and repeat the check regularly, not only after a suspicious message."
  - q: "Does Signal support ever message users?"
    a: "The FBI and CISA say legitimate messaging app support does not ask for verification codes inside the app and does not send verify or restore links. Any chat that claims to be Signal support and asks for a code, PIN or key should be treated as an attack."
  - q: "Were any Finnish accounts compromised?"
    a: "SUPO did not say. Its warning confirms several campaigns and an increase in 2026, but none of the reporting includes a number of victims or a confirmed takeover."
---

Finland's counter-intelligence service has told its own government that the most likely way Russian spies will read their messages is not by breaking Signal, but by asking for the key. On 17 December 2026 SUPO said it knows of several phishing campaigns in which Russian intelligence services tried to take over Signal accounts of Finnish officials and defence executives.

Signal account hijacking, as SUPO describes it, means persuading a user to hand over their 64-character recovery key to a fake "Signal support" contact, or to scan a QR code that silently links the attacker's device to their account. Neither method breaks Signal's encryption; both turn the account owner into the weak point.

The warning was first reported on 17 December 2026 by CyberScoop and Meduza, both citing a SUPO release published that day (a Thursday). SUPO's own page was not reachable for this article because of a bot check, so SUPO's statements below are quoted as reported by CyberScoop, Meduza and the Kyiv Post.

* TOC
{:toc}

## What did Finland's SUPO announce?

SUPO, the Finnish Security and Intelligence Service, said intelligence-gathering through instant messaging apps increased in 2026 and that Russian special services have attempted to hijack Signal accounts of Finnish users. CyberScoop quotes the agency directly: "Intelligence-gathering in instant messaging applications has increased in 2026."

The main targets, according to SUPO as quoted by CyberScoop, are people working in foreign and security policy in central government and the management of defence companies in the private sector. CyberScoop's report adds that social media influencers were among those approached, and Meduza describes the targets as officials, public figures and foreign and security policy experts.

SUPO did not give a number of campaigns or victims, and Meduza notes that it did not say whether any attempt actually gained access to an account.

### Why Signal?

SUPO's own explanation, as translated by the Kyiv Post, is that Signal has built a reputation in recent years as a reliable messaging app. That reputation is exactly what makes it worth attacking. The Kyiv Post also quotes SUPO's warning that conversations are no longer secure once a third party controls the whole account.

In other words, the encryption still works perfectly. It just protects the attacker too, once the attacker is a legitimate participant in the account.

## How does Signal account hijacking work?

SUPO describes two methods. Both are social engineering, and SUPO says what they share is an attempt to convince the user that the attacker's message is real and reliable.

<figure>
  <img src="/assets/images/experimental/signal-account-hijacking-finland-supo-russia-two-methods.svg" alt="Two Signal account hijacking methods: fake support asking for a recovery key, and a QR code linking a spy device" width="1200" height="675" loading="lazy">
  <figcaption>The first method locks the owner out; the second leaves them logged in while a hidden device reads along. Data: SUPO as reported by CyberScoop, FBI/CISA PSA I-062626.</figcaption>
</figure>

### Method 1: the fake Signal support chat

The first method starts with a message from someone posing as Signal support. It claims the account has been compromised and asks the user to send their 64-character recovery key through the chat, according to SUPO as reported by CyberScoop. Once the attacker has the key, the real owner is locked out of their own account.

The recovery key is the code that unlocks Signal Secure Backups. Signal's own September 2025 announcement says the key is generated on the device, is never shared with Signal's servers, and is the only way to unlock a backup when restoring messages. It is a different secret from the Signal PIN.

That design is why the key is valuable. The FBI and CISA, in a public service announcement dated 26 June 2026, say an attacker holding the backup recovery key can view historical private and group messages and take over the account. They add that a leaked key stays valid for a new account registered to the same number.

### Method 2: the fake acquaintance and the QR code

The second method is quieter. The attacker poses as someone the target already knows and sends a link to a QR code. Scanning it adds the attacker's device as a trusted linked device on the victim's account, according to SUPO's description reported by CyberScoop.

A linked device is a second computer, tablet or phone that runs the same Signal account alongside the primary phone. Signal added linking for more device types in August 2026 and offers an optional "link-and-sync" that transfers message history and the last 45 days of media to a newly linked device. A rogue linked device therefore receives new messages and may receive past ones, while the victim keeps using their phone normally and sees no logout.

### What the attacker gets

SUPO lists three consequences, as quoted by CyberScoop: access to the holder's messages and the groups they belong to, the contact details of other people, and a trusted account from which to send convincing phishing to everyone the victim has talked to before.

<figure>
  <img src="/assets/images/experimental/signal-account-hijacking-finland-supo-russia-what-attacker-gets.svg" alt="Key figures: a 64-character recovery key, two hijack methods, no encryption break needed, increase in 2026" width="1200" height="675" loading="lazy">
  <figcaption>The whole campaign rests on one secret and one scan; no exploit and no encryption weakness is involved. Data: SUPO via CyberScoop, FBI/CISA PSA I-062626.</figcaption>
</figure>

That third point matters most for defenders. A hijacked account belonging to a ministry official is the perfect launch pad for the next lure, because the message really does come from a known colleague.

## Who is behind the campaigns?

SUPO attributes the activity to Russian intelligence services. None of the reporting quotes SUPO naming a specific agency such as the FSB, GRU or SVR, or a unit.

Other parties have gone further, and their claims should be kept separate from SUPO's:

- **Christo Grozev**, the investigative journalist, wrote on X that the new wave may be the work of the FSB's 16th Center, according to Meduza. He shared a screenshot of a phishing message that used the G20 summit as a pretext. Meduza also reports he said hackers tried to reach him through Signal in November 2026 via a suspicious message from one of his contacts.
- **Le Monde**, cited by Meduza, reported attacks on several investigative journalists that sources in European security services attributed to UNC5792, a cluster also called Frontier Blizzard or Sentry Bear, which US authorities link to the FSB.
- **The FBI and CISA** say in their June 2026 PSA that the actors tracked publicly as UNC5792 and UNC4221 include FSB officers embedded with FSB Border Guards, plus others working for Russian military services.

Whether the Finnish campaigns are the same clusters is not stated by SUPO. Treat any single-agency attribution as unconfirmed for the Finnish activity.

## How does this compare with earlier Signal and WhatsApp attacks?

Finland's warning is the latest in a two-year pattern of Russian services going after messaging accounts rather than devices. The playbook has shifted from tricking people into linking devices toward asking for backup keys.

<figure>
  <img src="/assets/images/experimental/signal-account-hijacking-finland-supo-russia-timeline.svg" alt="Timeline of Russian messaging app targeting from Star Blizzard in 2025 to SUPO's December 2026 warning" width="1200" height="675" loading="lazy">
  <figcaption>Each public warning describes the same goal, account access, with a new lure on top. Data: Microsoft, Google GTIG, FBI/CISA, SUPO.</figcaption>
</figure>

| Campaign | Reported by | Date | Target app | Main trick |
|---|---|---|---|---|
| Star Blizzard WhatsApp lures | Microsoft Threat Intelligence | 16 Jan 2025 | WhatsApp | Fake group invite whose QR code is WhatsApp's own device-linking code |
| UNC5792, UNC4221, APT44 and others | Google Threat Intelligence Group | 20 Feb 2025 | Signal | Malicious QR codes posing as group invites, security alerts or pairing instructions |
| Russian services impersonating app support | FBI and CISA PSA I-062626 | 26 Jun 2026 | Commercial messaging apps | Fake support accounts asking for verification codes, PINs and the backup recovery key |
| Finnish officials and defence executives | SUPO | 17 Dec 2026 | Signal | Fake support asking for the recovery key, and fake acquaintances sending QR codes |

### Google's 2025 findings

Google Threat Intelligence Group (GTIG) reported in February 2025 that several Russia-aligned actors were targeting Signal. UNC5792, which partly overlaps CERT-UA's UAC-0195, modified Signal group-invite pages so that they triggered a device-linking request instead. UNC4221, tracked by CERT-UA as UAC-0185, used a phishing kit themed on Kropyva, a Ukrainian military application.

GTIG also described APT44 (Sandworm) linking Signal on captured devices, and several groups stealing Signal message databases from Android and Windows machines with tools such as WAVESIGN and Infamous Chisel. The Finnish warning describes only the remote phishing methods, not device theft.

### Microsoft's Star Blizzard case

Microsoft reported in January 2025 that Star Blizzard sent spear-phishing emails offering to add targets to a WhatsApp group about supporting Ukrainian NGOs. The landing page showed a QR code that was really WhatsApp's linking code, giving the actor access through WhatsApp Web. It was the same idea as the SUPO QR method, on a different app.

For a non-Russian comparison, the Gulf-focused group TA393 also went after Signal sessions alongside Microsoft 365 mailboxes; see our breakdown of [TA393's small-talk phishing](/experimental/ta393-hack-for-hire-phishing-gulf/).

## Who is at risk and how do you check exposure?

Anyone whose messages are of interest to a foreign intelligence service is a potential target, but SUPO names central government staff in foreign and security policy and defence company leadership. The FBI and CISA list current and former government officials, military personnel, political figures and journalists.

A quick self-check for any user in those groups:

1. Open Signal's settings and review the Linked devices list. Google's threat intelligence team recommends auditing it regularly. Remove anything you do not recognise.
2. Think back over the last few months: did you ever paste a recovery key, PIN or verification code into a chat, or scan a QR code someone sent you? If yes, treat the account as exposed.
3. Ask whether contacts have received odd messages "from you" that you did not send.

## How can defenders detect Signal account hijacking?

Signal is end-to-end encrypted and usually runs on personal or lightly managed phones, so classic network detection sees very little. Detection depends on people and on mobile management.

### Signals worth watching

- **User reports.** The most reliable sensor is a target who forwards a "Signal support" message. Make reporting fast and blame-free.
- **Unexpected linked devices.** On managed devices, periodic reviews of the linked device list by the user, prompted by IT, catch the QR method.
- **Lockouts.** A user suddenly logged out of Signal, or told their number is registered elsewhere, fits the recovery key method.
- **Downstream phishing.** Colleagues receiving links or document requests from a trusted contact's Signal account, especially around events such as summits, as in the G20-themed lure Grozev shared.
- **Infrastructure.** GTIG published domains used in the 2025 Signal campaigns, such as signal-groups[.]tech and signal-confirm[.]site; block-list and hunt for them in DNS logs, and use the full list in the GTIG report.

### Relevant ATT&CK techniques

The sources do not publish an ATT&CK mapping for the Finnish campaigns. Based on the behaviours they describe, the closest MITRE ATT&CK entries are Phishing (T1566), Impersonation (T1656) and Account Manipulation: Device Registration (T1098.005).

## How to protect Signal accounts: a prioritised list

1. **Never send a code, PIN or recovery key to anyone.** The FBI and CISA say legitimate app support does not request verification codes inside the app and does not send verify or restore links.
2. **Verify through another channel.** SUPO's main advice, per CyberScoop, is to confirm a suspicious message through a different channel, for example a phone call to a known number.
3. **Do not scan QR codes sent by others.** The Kyiv Post reports SUPO's advice to avoid scanning unknown codes. A Signal QR code you did not create on your own device is a red flag.
4. **Audit linked devices on a schedule.** Make it part of a monthly routine for high-risk staff, not a reaction to an incident.
5. **Rotate the recovery key if it may have leaked.** The FBI and CISA say generating a new backup recovery key in Settings invalidates the old one for future backup downloads, but it does not undo a backup the attacker has already downloaded.
6. **Keep the PIN and passwords secret and the app updated.** SUPO advises protecting PINs and passwords, and GTIG recommends keeping both the operating system and Signal up to date.
7. **Report attempts.** SUPO asks people to report suspicious activity; in the US, the FBI and CISA direct reports to IC3 or CISA.
8. **Brief the people around targets.** Assistants, advisers and family members are the "acquaintances" attackers impersonate and the next people they phish from a hijacked account.

For the same lesson in a different setting, our analysis of the [Hostile Harbor phishing kit](/experimental/hostile-harbor-phishing-kit-microsoft-365-takeover/) shows how quickly a single approved prompt becomes a full account takeover.

## It is not a Signal vulnerability

It is tempting to read the headlines as "Russia hacks Signal". The sources say otherwise. Meduza reports that the attacks do not break Signal's encryption, and the FBI and CISA describe the actors as compromising individual accounts, not the app's encryption.

That cuts both ways. Switching apps does not help: the 2025 Microsoft case shows the same QR trick on WhatsApp. And no patch will fix it, because every step uses a real feature exactly as designed. Training and habits are the control.

## What is still unknown?

- **Success rate.** SUPO did not say whether any account was compromised.
- **Scale.** No number of campaigns, messages or targets has been published.
- **Which agency.** SUPO says only "Russian intelligence services". The FSB 16th Center and UNC5792 links come from a journalist and from press sources, not from SUPO.
- **Overlap with other countries.** The FBI and CISA describe similar lures against US and international officials, but nobody has publicly tied the Finnish messages to the same infrastructure.
- **SUPO's full text.** This article relies on three news reports of the release; details such as exact wording in Finnish may differ from those translations.

Russia-linked espionage against the region is a recurring theme; see also [COLD RELIC](/experimental/cold-relic-russian-hackers-google-workspace/) and the [Caspian Raven campaign](/experimental/caspian-raven-hackers-kazakhstan-uzbekistan-espionage/).

## The bottom line

Finland's SUPO is warning that Russian intelligence does not need to break Signal to read it: it needs one recovery key typed into a chat or one QR code scanned on trust. The defence is equally simple and equally human: no one, including "Signal support", ever gets a code or key, and every linked device gets checked.

## Sources

- [CyberScoop: Finland sounds alarm over Russian spies targeting Signal users (17 December 2026)](https://cyberscoop.com/finland-supo-warns-russian-intelligence-signal-account-hijacking/)
- [Meduza: Finland accuses Russian intelligence services of trying to hack officials' Signal accounts (17 December 2026)](https://meduza.io/en/news/2026/12/17/finland-accuses-russian-intelligence-services-of-trying-to-hack-officials-signal-accounts)
- [Kyiv Post: Finland Warns Russia is Targeting Officials and Defense Execs via Signal Phishing (18 December 2026)](https://www.kyivpost.com/post/93333)
- [FBI and CISA: Russian Intelligence Services Continue to Target Commercial Messaging Applications, PSA I-062626 (26 June 2026)](https://www.ic3.gov/PSA/2026/PSA260626)
- [Google Threat Intelligence Group: Signals of Trouble: Multiple Russia-Aligned Threat Actors Actively Targeting Signal Messenger (20 February 2025)](https://cloud.google.com/blog/topics/threat-intelligence/russia-targeting-signal-messenger)
- [Microsoft Threat Intelligence: New Star Blizzard spear-phishing campaign targets WhatsApp accounts (16 January 2025)](https://www.microsoft.com/en-us/security/blog/2025/01/16/new-star-blizzard-spear-phishing-campaign-targets-whatsapp-accounts/)
- [Signal: Introducing Signal Secure Backups (8 September 2025)](https://signal.org/blog/introducing-secure-backups/)
- [Signal: More linked devices are on the table (4 August 2026)](https://signal.org/blog/linked-devices-and-android-tablets/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
