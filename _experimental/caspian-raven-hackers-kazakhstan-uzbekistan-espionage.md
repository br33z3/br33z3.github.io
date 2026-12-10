---
title: "Caspian Raven Hackers: 36 Targets, Plink and a Word Macro"
short_title: "Caspian Raven"
description: "Caspian Raven hackers hit energy and defense firms in Kazakhstan and Uzbekistan, stealing Exchange mail via Plink and Cloudflare tunnels. What to check."
date: 2026-12-10
order: 365
image: /assets/images/experimental/caspian-raven-hackers-kazakhstan-uzbekistan-espionage.png
image_alt: "Caspian Raven espionage campaign against energy and defense organisations in Central Asia"
tags: [Caspian Raven, Check Point Research, cyber espionage, TAG-110, Kazakhstan, Microsoft Exchange, threat intelligence]
tldr:
  - "Check Point Research named a new espionage cluster, Caspian Raven, on 9 December 2026. It counted 36 targets between April and early November 2026, mostly energy, defense, government and aviation organisations in Kazakhstan and Uzbekistan."
  - "The goal, in Check Point's assessment, is Microsoft Exchange email. A Python script used stolen NT hashes to download whole mailboxes over Exchange Web Services."
  - "There is no custom backdoor. Access came from password spraying, a macro Word document that persists as a Word template, the legitimate Plink SSH client and Cloudflare Tunnel installed as a Windows service."
  - "Check Point links the activity to TAG-110, which CERT-UA ties to APT28 with medium confidence, but says the evidence does not prove APT28 or GRU involvement."
faq:
  - q: "What is Caspian Raven?"
    a: "Caspian Raven is the name Check Point Research gave on 9 December 2026 to a cyber espionage actor targeting energy, defense, government and aviation organisations around the Caspian region. Check Point assesses it is likely state-aligned and Russian-speaking."
  - q: "Is Caspian Raven the same as APT28?"
    a: "Not proven. Check Point found that its Word macro behaves like documents tied to TAG-110, which overlaps with UAC-0063, which CERT-UA links to APT28 with medium confidence. Check Point says this does not independently establish APT28 or GRU involvement."
  - q: "Which countries did Caspian Raven target?"
    a: "Confirmed targets were in Kazakhstan, Uzbekistan, Armenia, Azerbaijan, Georgia and Turkiye. Check Point also saw probing in Pakistan, Bangladesh, Bhutan and Ukraine, and weaker leads in India, Saudi Arabia, Poland and the United States."
  - q: "What did Caspian Raven steal?"
    a: "Check Point confirmed data exfiltration in two cases in Kazakhstan but does not know what was taken. The group's tooling was built to download Exchange mailboxes, including Inbox, Sent, Drafts, Trash and Junk folders."
  - q: "How does Caspian Raven get in?"
    a: "Mainly through password spraying against Outlook Web Access and Fortinet FortiGate VPN gateways, and through spear-phishing with macro-enabled Word documents, one of which posed as an Uzbek Ministry of Justice training institute."
  - q: "How can I detect Caspian Raven activity?"
    a: "Alert on winword.exe starting cmd.exe, plink.exe in C:\\ProgramData, cloudflared installed as a service, new files in the Word STARTUP folder, NTLM logons to Exchange Web Services from unusual hosts, and spray patterns against OWA and VPN portals."
  - q: "Does Caspian Raven use malware?"
    a: "Only a little. Beyond a macro document and a Python mailbox downloader, it relied on legitimate tools: Plink, cloudflared and the open-source Omnispray framework. Check Point highlights that no dedicated backdoor was needed."
  - q: "Is Caspian Raven still active?"
    a: "Check Point saw no further activity after early November 2026 but says this does not mean the actor has stopped."
---

An espionage crew spent seven months inside the energy and defense sector of Central Asia without deploying a single custom backdoor. It used a free SSH client, a Cloudflare tool and a Word macro that reloads every time Word opens, and it left with Exchange mail.

Caspian Raven is the name Check Point Research gave to this actor in a report first published on 9 December 2026. In short: a likely state-aligned, Russian-speaking group that targeted 36 organisations and systems between April and early November 2026, mainly in Kazakhstan and Uzbekistan, to read their Microsoft Exchange email. The Hacker News covered the report the same day and The Record followed on 10 December.

This article walks through what Check Point found, how the Caspian Raven hackers operate, how they compare with the TAG-110 activity they resemble, and what defenders should look for.

* TOC
{:toc}

## What is Caspian Raven?

Caspian Raven is a cyber espionage cluster tracked by Check Point Research (CPR), the threat research arm of Check Point Software. CPR says it has followed the activity since April 2026, although its investigation started in October 2026 while it was tracking the use of tunneling tools such as PuTTY's Plink.

CPR assesses that Caspian Raven is likely a state-aligned espionage actor. It bases that on the strategic targets, the care the operator took to hide, Russian-speaking hosting providers, and hands-on-keyboard activity that only happened on weekdays during working hours in the UTC+3 time zone.

Check Point does not name a government. The Record notes the company stopped short of attributing the campaign to a specific state.

### Why Central Asia, and why now?

The targets sit on strategic resources. Check Point notes that Kazakhstan is a major crude oil exporter and that Kazakhstan and Uzbekistan together produced about 45% of the world's mined uranium in 2024. Most Kazakh oil exports pass through Russia.

CPR's reasoning is that email between energy producers, ministries and foreign buyers could reveal contract talks, pricing, planned production changes or plans to route exports around Russia. That is an assessment of motive, not a confirmed outcome: Check Point says it does not know what the stolen data contained.

## Who did Caspian Raven target?

Check Point counted 36 targets between April and early November 2026. That number covers organisations and systems targeted, not 36 confirmed breaches.

<figure>
  <img src="/assets/images/experimental/caspian-raven-hackers-kazakhstan-uzbekistan-espionage-impact-stats.svg" alt="Four headline figures from the Caspian Raven report: 36 targets, 2 data thefts, 3 machines, 96 hostnames." width="1200" height="675" loading="lazy">
  <figcaption>Most of the 36 targets were probed or attacked; confirmed compromises were a smaller subset. Data: Check Point Research.</figcaption>
</figure>

### Confirmed compromises

| Country | What Check Point confirmed |
|---|---|
| Kazakhstan | Data exfiltration in two cases; contents unknown |
| Uzbekistan | Three machines compromised in one network, with C2 traffic observed; no exfiltration established |
| Armenia | One compromised computer; no exfiltration established |

### Wider targeting

Confirmed targets were in Armenia, Kazakhstan, Uzbekistan, Turkiye, Georgia and Azerbaijan. The sectors were energy, defense, government and aviation, and Check Point says gas and mining companies stood out.

The reconnaissance went further. CPR saw infrastructure it associates only with Caspian Raven probing the VPN of a power market operator in Pakistan, trying to identify valid Microsoft 365 accounts at a defense organisation in Bangladesh, and probing a VPN used by government services in Bhutan.

Check Point also lists weaker leads in India, Saudi Arabia, Poland and the United States. It says some of these may be opportunistic hits on systems exposed during the June 2026 wave it calls "FortiBleed", so it has limited confidence they were chosen on purpose.

## How does the Caspian Raven attack work?

The chain is short, and almost every step uses something legitimate. Check Point's own summary for defenders is that an actor with a workstation foothold can keep interactive access "without deploying a dedicated backdoor".

<figure>
  <img src="/assets/images/experimental/caspian-raven-hackers-kazakhstan-uzbekistan-espionage-attack-chain.svg" alt="Seven-step Caspian Raven attack chain from password spraying to Exchange mailbox theft." width="1200" height="675" loading="lazy">
  <figcaption>Only the Word document and the mailbox script are custom; every other step reuses a legitimate tool. Data: Check Point Research.</figcaption>
</figure>

### Step 1: password spraying and edge devices

Password spraying is an attack that tries a few common passwords against many accounts, so no single account trips a lockout. Caspian Raven sprayed internet-facing Outlook Web Access (OWA) servers and Fortinet FortiGate firewalls and SSL VPN gateways.

CPR found the group using Omnispray, an open-source Python framework for username enumeration and password spraying that supports Microsoft 365 and OWA. A working OWA password gives the attacker a real mailbox and a trusted sender for the next phishing round.

### Step 2: a Word document that becomes a template

In one intrusion, a spear-phishing email carried a Word document with a VBA macro. It posed as a document from Uzbekistan's Ministry of Justice training institute.

The victims ran an Office 16.0 build from July 2021. That build predates Microsoft's 2022 change that blocks macros by default in files downloaded from the internet, so the user could still click Enable Content.

Once enabled, the macro saves a copy of the document as a template in Word's startup folder. Word loads every template in that folder at launch, so the macro runs again each time Word opens, with no need to reopen the attachment.

### Step 3: checking in with 96 fake news sites

A few seconds after Word starts, the macro builds a list of 96 hostnames made to look like news outlets, such as regiontoday[.]com. It tries them in turn for about a minute. Each request carries a lure identifier plus the computer name, username, screen resolution, system language, operating system version and processor count.

The macro looks for the marker @--@ at the start of a reply. If it finds it, it treats the rest as VBA code to run next. That lets the operator decide what to send only after seeing who opened the lure.

### Step 4: a Plink reverse SSH tunnel

Plink is the command-line SSH client from the PuTTY suite. A reverse SSH tunnel is a connection the victim opens outward that lets the remote server reach a port on the victim machine.

On 14 October 2026, on a workstation in Uzbekistan, Word started a hidden command shell that ran C:\ProgramData\plink.exe. Plink connected to 5[.]180.20.229 on port 443 and asked the server to forward its port 10001 to the workstation's local port 8080, which CPR says was likely used to run shell commands. A victim in Armenia showed the same setup with port 10000.

### Step 5: Cloudflare Tunnel as a Windows service

Cloudflare Tunnel connects a host to Cloudflare through an outbound connection, using the open-source cloudflared client. Because the host dials out, the tunnel works even when the firewall blocks inbound traffic.

The attackers ran cloudflared with the service install option and a tunnel token. As a Windows service, the connector restarts after a reboot, giving persistent access to things like RDP or internal web apps.

### Step 6: internal SMB scanning

On the same Uzbek host, CPR found SMB probes against other addresses in the same network segment. SMB is the Windows file-sharing protocol, and scanning it is a common first move toward lateral movement.

### Step 7: downloading Exchange mailboxes

The payoff is a Python script, download.py, built on the exchangelib library. It logs in to on-premises Exchange through Exchange Web Services (EWS) using NTLM pass-the-hash: it presents a stolen NT password hash instead of the password itself.

It then walks each victim's Inbox, Sent, Trash, Junk and Drafts folders and saves every message as an .eml file for offline review. Check Point reads the use of dumped hashes as proof the operator collects mail with credentials stolen from memory or disk, not only with sprayed passwords.

## How did Caspian Raven hide?

Caspian Raven routed connections through up to three virtual private servers (VPSs) before touching a target. In one chain, the first VPS was a relay, the second fetched tools from a separate file-hosting VPS, and the third ran an OpenVPN server that made the final connection to the victim's FortiGate.

<figure>
  <img src="/assets/images/experimental/caspian-raven-hackers-kazakhstan-uzbekistan-espionage-vps-hops.svg" alt="Caspian Raven connection chain through three VPS hops to a victim FortiGate gateway." width="1200" height="675" loading="lazy">
  <figcaption>Three VPS hops and Starlink exits left the operator's physical location uncertain. Data: Check Point Research.</figcaption>
</figure>

Some sessions traced back to Starlink addresses geolocated to Bulgaria. Check Point cautions that Starlink users in neighbouring countries can also exit through Bulgarian addresses, so the location is not proven.

The same infrastructure touched Ukraine. On 26 August 2026, a VPS in Romania (45[.]11.181.125) probed an IP camera in Kyiv for an authentication bypass flaw. CPR confirmed Caspian Raven used that address in October and saw no sign of a change in control. The Record reports the camera was a Hikvision device and that success was not confirmed. Check Point says the probe carries limited weight for attribution.

## Is Caspian Raven linked to APT28?

The link is indirect, and Check Point is careful about it. The chain of overlaps runs like this:

1. Caspian Raven's Word document persists in the Word startup folder, collects host details and checks replies for a marker before running a second stage.
2. Recorded Future documented the same pattern in TAG-110 templates in a report published on 22 May 2025. Those samples used the marker %%%% instead of @--@.
3. TAG-110 overlaps with UAC-0063, a cluster tracked by CERT-UA, Ukraine's national computer emergency response team.
4. CERT-UA links UAC-0063 to APT28, also called Fancy Bear, with medium confidence. US and UK authorities associate APT28 with GRU Unit 26165.

Check Point's blog states plainly that these findings do not independently establish direct involvement by APT28 or the GRU. Some news coverage headlined the story as "Russia-linked"; that is a fair summary of the overlap, not a proven attribution.

## How does Caspian Raven compare with TAG-110?

The resemblance is strong on the lure and the region, and the differences are in what happens after.

| | TAG-110 (Recorded Future, May 2025) | Caspian Raven (Check Point, Dec 2026) |
|---|---|---|
| Activity window | January to February 2025 | April to early November 2026 |
| Main target | Tajikistan government, education and research | Energy, defense, government, aviation in Kazakhstan and Uzbekistan |
| Lure | Macro-enabled Word templates (.dotm), Tajik government themes | Macro Word document posing as an Uzbek Ministry of Justice institute |
| Persistence | Template in Word STARTUP folder | Template in Word STARTUP folder |
| C2 reply marker | %%%% | @--@ |
| Earlier tooling | HATVIBE, CHERRYSPY, LOGPIE (per Recorded Future) | No custom backdoor seen; Plink, cloudflared, Omnispray |
| Main objective | Intelligence on regional politics and security | Exchange email collection |

<figure>
  <img src="/assets/images/experimental/caspian-raven-hackers-kazakhstan-uzbekistan-espionage-timeline.svg" alt="Timeline from the 2025 TAG-110 report to Check Point naming Caspian Raven in December 2026." width="1200" height="675" loading="lazy">
  <figcaption>The Word template technique was public 19 months before Caspian Raven was named. Data: Recorded Future, Check Point Research.</figcaption>
</figure>

The pattern of hiding in legitimate tools is not unique. Our write-up of [Webworm's SoftEther VPN espionage](/experimental/webworm-softether-vpn-ntmonitor-espionage/) covers another group that spied with almost no new malware, and the [tanker FortiGate attacks](/experimental/tanker-cyberattacks-fortigate-50-ships/) show how often FortiGate gateways are the front door.

## How do you detect Caspian Raven?

Check Point highlights two behaviours as the best detection opportunities: Word launching Plink through a command shell, and cloudflared installed as a service on the same workstation. The list below adds the other observable steps.

### Endpoint telemetry (EDR, Sysmon, Windows event logs)

- winword.exe spawning cmd.exe, especially a hidden shell. This is how Check Point's own endpoint product first caught the activity.
- plink.exe written to or run from C:\ProgramData, or any SSH client making outbound connections on port 443 with a -R remote forward.
- New service creation (Windows event ID 7045 or Sysmon) for cloudflared on a workstation that has no business case for Cloudflare Tunnel.
- New .dotm or .docm files in the user's Word STARTUP folder, which Recorded Future also recommended monitoring in 2025.
- Bursts of SMB connections from a workstation to many peers in its subnet.

### Exchange, identity and network logs

- NTLM logons to EWS from hosts or IPs that do not normally use EWS, followed by large item reads across Inbox, Sent, Drafts, Trash and Junk.
- Password spray patterns on OWA, Microsoft 365 and FortiGate SSL VPN logs: many accounts, few attempts each, from VPS ranges.
- Outbound connections to the indicators Check Point published, including 5[.]180.20.229, 45[.]11.181.125 and regiontoday[.]com. See the CPR report for the full list and hashes; note that the Plink and cloudflared hashes it lists are benign files.

### ATT&CK mapping

Check Point does not publish ATT&CK IDs. The mapping below is ours, based on the behaviour it describes:

| Behaviour | MITRE ATT&CK technique |
|---|---|
| Spraying OWA and VPN logins | T1110.003 Password Spraying |
| Macro Word attachment | T1566.001 Spearphishing Attachment |
| Template in Word STARTUP folder | T1137.001 Office Template Macros |
| Plink and Cloudflare tunnels | T1572 Protocol Tunneling |
| cloudflared as a service | T1543.003 Windows Service |
| EWS login with NT hash | T1550.002 Pass the Hash |
| Bulk mailbox download | T1114.002 Remote Email Collection |
| Three VPS hops | T1090.003 Multi-hop Proxy |

## How do you defend against Caspian Raven?

In priority order:

1. **Put MFA on every OWA, Microsoft 365 and VPN login.** Spraying only works when one password is enough. Add lockout or smart lockout and alert on spray patterns.
2. **Patch and harden FortiGate edge devices.** Check Point ties some opportunistic leads to the June 2026 FortiBleed wave. Remove management interfaces from the internet.
3. **Update Office and block internet macros.** The compromised hosts ran a 2021 Office build that still allowed Enable Content. Current builds block macros from the internet by default; enforce it with policy too.
4. **Allow-list tunneling tools.** Block Plink, cloudflared and similar tools on endpoints that do not need them, through application control or EDR rules.
5. **Restrict and monitor EWS.** Limit which accounts and source networks can use EWS and NTLM to reach Exchange, and alert on bulk mailbox access.
6. **Assume hashes are stolen after a compromise.** The mailbox tool used NT hashes, so reset passwords for affected accounts and hunt for credential dumping, not just the tunnel.
7. **Review mail sent from compromised accounts.** Check Point believes hijacked mailboxes sent follow-on phishing, so warn the recipients.

For another view of how attackers keep access through VPN trust, see our article on [pass-the-device attacks](/experimental/pass-the-device-sase-vpn-trust-code-blue-2026/).

## What is still unknown?

- **What was stolen.** Check Point confirmed exfiltration in two Kazakh cases but does not know the contents.
- **Who is behind it.** The TAG-110 link rests on code behaviour and targeting. Check Point does not claim APT28 or the GRU.
- **When it started.** Check Point says it tracked activity from April 2026 but first identified the actor in October; outlets reported both dates, which describe different things.
- **Whether it stopped.** No activity was seen after early November, which Check Point says is not proof it has ended.
- **Initial access in every case.** The report details one phishing intrusion. For other victims, the route in (spraying, FortiGate, phishing) is not broken down case by case.
- **Whether the Kyiv camera probe succeeded.** It was not confirmed.

## The bottom line

Caspian Raven is a reminder that espionage does not need new malware. A 2021 Office build, a sprayable OWA login and two legitimate tunneling tools were enough to reach energy and defense mailboxes in Central Asia. If your EDR does not alert when Word starts a shell or a workstation installs cloudflared, fix that before you hunt for the next exotic backdoor.

## Sources

- [Check Point Research: Caspian Raven Targets Energy and Defense Across the Caucasus (9 December 2026)](https://research.checkpoint.com/2026/caspian-raven-targets-energy-and-defense-across-the-caucasus/)
- [Check Point blog: Caspian Raven cyber espionage targets Central Asia's energy and defense sectors](https://blog.checkpoint.com/security/caspian-raven-cyber-espionage-targets-central-asias-energy-and-defense-sectors)
- [The Hacker News: Russia-Linked Caspian Raven Hackers Target 36 Entities (9 December 2026)](https://thehackernews.com/2026/12/russia-linked-caspian-raven-hackers.html)
- [The Record: Russia-linked cyber spies target defense and energy organizations in Kazakhstan and Uzbekistan (10 December 2026)](https://therecord.media/cyber-espionage-targets-defense-and-energy-kazakhstan-uzbekistan)
- [Recorded Future: Russia-Aligned TAG-110 Targets Tajikistan with Macro-Enabled Word Documents (22 May 2025)](https://www.recordedfuture.com/research/russia-aligned-tag-110-targets-tajikistan-with-macro-enabled)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
