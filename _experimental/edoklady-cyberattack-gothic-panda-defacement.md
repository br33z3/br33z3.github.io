---
title: "eDoklady Cyberattack: One Defaced Page, 1.1M IDs Offline"
short_title: "eDoklady Cyberattack"
description: "The eDoklady cyberattack began as a defaced Citizen Portal page signed Gothic Panda Enterprises. Czechia pulled its digital ID for 1.1M users for two days."
date: 2026-12-01
order: 200
image: /assets/images/experimental/edoklady-cyberattack-gothic-panda-defacement.png
image_alt: "eDoklady cyberattack summary card on the Gothic Panda Enterprises defacement of the Czech Citizen Portal"
tags: [eDoklady cyberattack, Czech Citizen Portal, Gothic Panda Enterprises, website defacement, digital identity, government cybersecurity, incident response]
tldr:
  - "On the weekend of 28-29 November 2026 an attacker altered pages of the Czech Citizen Portal through its content management system, leaving the signature 'Hacked by Gothic Panda Enterprises'."
  - "The Digital and Information Agency (DIA) took the Citizen Portal, the Public Administration Portal and the eDoklady digital ID app offline as a precaution. Police told people to carry physical ID cards."
  - "DIA says no personal data leaked and that the content system is separate from the parts that hold citizens' data. Services began returning on the morning of 1 December after security testing."
  - "The same signature appeared on the Andorra police website and on Porto city council pages in November. No authority has attributed the attacks, and reporting finds no evidence linking them to the Chinese group APT3, which also goes by Gothic Panda."
faq:
  - q: "What happened to eDoklady?"
    a: "The Czech eDoklady digital ID app was switched off on the weekend of 28-29 November 2026 after an attacker defaced pages of the Citizen Portal. The app itself was not reported as hacked; the Digital and Information Agency took it offline as a precaution together with two linked portals."
  - q: "Is eDoklady working again?"
    a: "Yes. According to Expats.cz, the Citizen Portal, the Public Administration Portal and eDoklady began returning on the morning of 1 December 2026 after security testing, roughly two days after the shutdown."
  - q: "Was personal data stolen in the Czech Citizen Portal attack?"
    a: "The DIA says no. Its spokesperson said data had probably not leaked during the first assessment, and later reports say the authorities confirmed no personal data was leaked. The DIA also says the content system that was altered is separate from the parts handling citizens' data."
  - q: "Who is Gothic Panda Enterprises?"
    a: "It is the name signed on defacements in Czechia, Andorra and Portugal in November 2026. Its members and origin are unknown. The name echoes Gothic Panda, an alias of the China-based group APT3, but no source has found evidence linking the defacements to APT3."
  - q: "Was China behind the eDoklady cyberattack?"
    a: "There is no evidence of that. Czech authorities have not attributed the attack to China or any group. A defacement signature is only a claim made by the attacker and can copy any name."
  - q: "Can I use eDoklady at a police check during an outage?"
    a: "Not while the service is down. During this outage the Czech police said officers could not read electronic ID documents through eDoklady and asked people to carry their physical ID cards."
  - q: "What is a website defacement?"
    a: "A defacement is an attack that changes how a website looks, usually to display a message or a claim of responsibility. MITRE ATT&CK tracks it as External Defacement, technique T1491.002. It does not by itself mean that databases or internal systems were accessed."
  - q: "Who is investigating the Czech government portal attack?"
    a: "The police National Centre Against Terrorism, Extremism and Cybercrime (NCTEKK) leads the criminal investigation. The DIA is securing evidence and working with NUKIB, the national cyber and information security agency."
---

For two days, more than a million Czechs could not show their phone at a police check, because someone changed the header of a government web page. The eDoklady digital ID app was not reported as hacked at all; it was switched off as a precaution after the Citizen Portal it shares a login with was defaced.

In short: the eDoklady cyberattack started on the weekend of 28-29 November 2026, when an attacker altered Citizen Portal pages through its content management system and signed them "Hacked by Gothic Panda Enterprises". The Digital and Information Agency (DIA) pulled three services offline, says no personal data leaked, and restored them on 1 December. The same signature hit Andorra and Porto in the same month, and nobody has attributed it. This article covers what is confirmed, why a cosmetic attack caused a national outage, and what defenders running public portals should check.

* TOC
{:toc}

## What happened in the eDoklady cyberattack?

The DIA, the Czech agency that runs the state's digital services, detected an attempted attack on the Citizen Portal (Portal obcana) and took three services offline: the Citizen Portal, the Public Administration Portal and eDoklady, the mobile app that holds a digital version of the national ID card. Sources disagree on the day. Expats.cz and Biometric Update say the attack was detected on Sunday morning, 29 November; The Record, as cited by The Global Eye and NEXA, says Saturday morning, 28 November.

According to Biometric Update, the attacker got into the content management system (CMS) of the Citizen Portal and changed several pages. A CMS is the software editors use to publish text and pages on a website, separate from the applications that process logins or personal records. Screenshots shared on social media showed the portal header reading "HACKED BY GOTHIC PANDA ENTERPRISES".

<figure>
  <img src="/assets/images/experimental/edoklady-cyberattack-gothic-panda-defacement-timeline.svg" alt="Timeline of Gothic Panda Enterprises defacements in Porto, Andorra and the Czech Citizen Portal in late November 2026." width="1200" height="675" loading="lazy">
  <figcaption>The Czech defacement was the third public sighting of the same signature in November. Data: Expats.cz, Biometric Update, La Veu Lliure, Freemindtronic, The Record.</figcaption>
</figure>

### Timeline of the Czech outage

| When | What happened | Source |
|---|---|---|
| Sat 28 or Sun 29 Nov | DIA detects attempted attack; three services taken offline | Expats.cz, The Record |
| Sun 29 Nov | DIA experts trace the attack path and assess risks | DIA spokesperson Jakub Palata via CTK |
| Mon 30 Nov | Services "technically ready" but still offline; police ask for physical ID | Biometric Update, IDTechWire |
| Tue 1 Dec, morning | Services begin returning after security testing | Expats.cz |

DIA spokesperson Jakub Palata told iDNES.cz on 1 December that restoring access for all users could take several dozen minutes. The agency also apologised for the outage and for showing so little information on the affected sites while they were down.

## Why did a defacement take eDoklady offline?

Because the DIA could not yet rule out that the attacker had gone further than the pages they changed. On Monday the agency said all three services were technically ready to restart, but it wanted to be sure they could come back without putting user data at risk, and it was preserving evidence for the police.

The three services are linked. The Citizen Portal is the front door to Czech e-government: according to BankInfoSecurity, it gives access to official records such as criminal record and trade-licensing extracts, government messages and other state portals through a single verified login. eDoklady sits in the same ecosystem. When the front door showed signs of tampering, the DIA closed every room behind it.

<figure>
  <img src="/assets/images/experimental/edoklady-cyberattack-gothic-panda-defacement-outage-chain.svg" alt="Five-step chain showing how a CMS defacement led to the eDoklady digital ID outage." width="1200" height="675" loading="lazy">
  <figcaption>The outage came from the precautionary shutdown, not from the defacement itself. Data: DIA statements via Biometric Update and Expats.cz.</figcaption>
</figure>

### Was it the right call?

That is a judgement the sources leave open, but the reasoning is standard incident response. A defacement proves that an attacker could write to a server. Until responders know how they got write access, they cannot be sure the same access does not reach session handling, authentication or stored data. Taking services down for 48 hours is expensive; leaving a compromised login path running for the whole country would be worse.

## Who was affected by the outage?

The numbers explain why a two-day outage became national news. According to Expats.cz, the Citizen Portal has about 2.7 million users and eDoklady about 1.1 million. Biometric Update reports, citing the DIA, that 48,568 organisations are registered to verify eDoklady, including 7,751 public authorities.

<figure>
  <img src="/assets/images/experimental/edoklady-cyberattack-gothic-panda-defacement-key-numbers.svg" alt="Three figures showing Citizen Portal users, eDoklady users and organisations registered to verify the app." width="1200" height="675" loading="lazy">
  <figcaption>Millions of users and tens of thousands of verifying organisations lost the service at once. Data: DIA via Expats.cz and Biometric Update.</figcaption>
</figure>

### What changed for people in Czechia?

- **Police checks:** the Police of the Czech Republic said on X that officers could not read electronic ID documents through eDoklady, so people had to carry physical ID cards.
- **Firearms records:** police said extracts from the Central Firearms Register could not be issued, although designated offices still issued firearms licences.
- **Other services:** Expats.cz reports that data boxes (the state's official electronic mailboxes) and other government websites stayed available, and Czech POINT counters and government offices offered alternatives.

The new EU digital identity wallet that Czechia is preparing, called Valetka and due by the end of 2027, was not affected, according to Biometric Update.

## Was any personal data stolen?

According to the DIA, no. On 30 November Palata said data had probably not leaked, an assessment the agency described as provisional. By 1 December, Expats.cz reported that the authorities confirmed no personal data was leaked. The DIA also said the CMS is separate from the parts of the portal that handle citizens' data.

That is the operator's own finding, and the forensic work was still under way when it was made. NUKIB, the National Cyber and Information Security Agency, said through spokesperson Jakub Nescivera that it could not share more for security and operational reasons.

## Who is Gothic Panda Enterprises?

Nobody knows. The name was signed on the Czech defacement and on at least two other European targets in November 2026, but no authority has said who uses it.

### The same signature in Andorra and Portugal

- **Andorra:** La Veu Lliure reported on 28 November that the Andorra police website had been altered to show a pig in a police uniform and the message "Hacked by Gothic Panda Enterprises". The Global Eye reports that no internal databases or personal data were reported compromised, that other institutional sites including the main government portal were closed as a precaution, and that the newspaper Diari d'Andorra was also targeted and restored in about three hours.
- **Portugal:** The Global Eye and NEXA report that Porto's municipal website and the site of Portugal's Public Prosecutor's Office were defaced weeks earlier. Freemindtronic's analysis, which describes itself as editorial rather than forensic, says a Portuguese cybersecurity outlet found the signature in at least four Porto council pages around 21 November.

### Is Gothic Panda the Chinese group APT3?

There is no evidence of that. MITRE ATT&CK lists Gothic Panda as an alias of APT3 (G0022), a China-based group that researchers attribute to China's Ministry of State Security. But MITRE's APT3 entry lists no defacement technique and no 2026 activity, and every report on these incidents says no link to APT3 has been found.

Czech authorities have not attributed the attack to China or any group. BankInfoSecurity's reporting characterises the defacements as looking more like hacktivism than nation-state activity, and The Global Eye calls the signature poorly consistent with how APT3 is known to operate. A defacement banner is a claim the attacker writes about themselves; it can borrow any name.

## How does this compare with earlier attacks on Czech government services?

Czech public services have been hit before, but mostly by traffic floods rather than intrusions. Biometric Update lists distributed denial-of-service (DDoS) attacks, which knock sites offline by overwhelming them with requests, against the Government Office, ministries, the Chamber of Deputies, banks and Czech Railways.

| Incident | Year | Type | What it showed |
|---|---|---|---|
| Killnet claims on government sites | 2022 | DDoS | Public Administration Portal was taken offline; no data leaked, per the Interior Minister |
| Road and Motorway Directorate | 2022 | Ransomware | NUKIB called it professional-grade |
| NoName057(16) on banks and others | 2023 | DDoS | Hacktivist floods on finance and transport |
| Financial Administration tax portal | 2024 | DDoS | Tax filing disrupted |
| eDoklady during the parliamentary election | Oct 2025 | Overload, not an attack | Nearly five hours of problems; DIA said it underestimated demand |
| Citizen Portal, Gothic Panda Enterprises | Nov 2026 | Defacement via CMS | Write access to a portal led to a two-day shutdown of three services |

The 2026 case differs in one important way: the attacker was inside a system that runs part of the portal, not just pushing traffic at it. That is why the response was a shutdown and a forensic investigation rather than traffic filtering.

The same week brought other government incidents. Our coverage of [the Canada NEXCOL export portal breach](/experimental/canada-ai-cyberattack-nexcol-export-portal-breach/) and the [DWP cyber attack that locked out 8.4 million UK claimants](/experimental/dwp-cyber-attack-universal-credit-pip-offline/) shows the same pattern: public portals taken down as a precaution while responders work out how deep an intrusion went.

## How do you detect a website defacement like this?

Defacement is technique T1491.002 (External Defacement) in MITRE ATT&CK, under the Impact tactic. MITRE describes it as changing systems outside the organisation to deliver a message, often by hacktivists. Its detection guidance focuses on how the change was written, not on the visible page.

### Log sources and behaviours to watch

- **CMS audit logs:** new admin accounts, logins from unusual countries or hosting providers, edits to global templates such as headers and footers, and edits outside normal publishing hours.
- **File integrity monitoring:** unexpected changes to template, theme or static files on web servers; MITRE's analytics cover web files overwritten after a web shell, credential abuse or a web application exploit.
- **Web server logs:** requests to upload or plugin endpoints, POST requests to unusual admin paths, and new files that are executed shortly after being written.
- **Cloud and hosting consoles:** content changed through management APIs or consoles, which MITRE lists as a separate analytic for cloud-hosted sites.
- **External content monitoring:** a scheduled check that compares rendered public pages with a known-good baseline and alerts on strings such as "hacked by".

### What the sources do not give you

None of the sources publish indicators of compromise, an initial access method or a timeline of the attacker's actions inside the CMS. For the Czech case, defenders have the signature string and the target type, nothing more.

## What should defenders running public portals do?

1. **Separate the CMS from the application.** The DIA's statement that its CMS is separate from citizen data is what allowed it to say no data leaked. Run publishing systems on separate hosts, accounts and networks from login and records services.
2. **Lock down CMS admin access.** Require phishing-resistant MFA for every editor, restrict admin interfaces to internal networks or a VPN, and remove dormant editor accounts.
3. **Patch the CMS and its plugins first.** Public-facing content systems are a common way in for defacement crews. Track plugin versions as carefully as the core product.
4. **Monitor the rendered page, not only the server.** An outside check that alerts within minutes on changed headers would have flagged the defacement even if the attacker never touched a monitored file.
5. **Keep clean, offline copies of web content.** MITRE's listed mitigation for defacement is data backup (M1053), which lets you restore a known-good site quickly.
6. **Plan the shutdown and the message in advance.** The DIA apologised for the lack of information on its sites and now plans to show outage notices directly on affected portals. Decide ahead of time which linked services go down together and what users will see.
7. **Give critical identity services a fallback.** Police could still accept physical IDs. Any service built on a digital ID needs a documented offline path for when the app is unavailable.

## What is still unknown?

- **The entry point.** No source says how the attacker reached the CMS: stolen credentials, a vulnerable plugin or something else.
- **The exact detection date.** Czech outlets say Sunday 29 November; The Record says Saturday 28 November.
- **Whether the campaigns are one actor.** The Global Eye and NEXA both say it is unclear whether the Czech, Andorran and Portuguese incidents involved the same attackers.
- **The full scope inside the portal.** "No data leaked" is a preliminary operator finding; the criminal investigation led by NCTEKK has not reported.
- **Motive.** The Andorra defacement carried a protest message against the police, according to Freemindtronic's summary of the image. No message beyond the signature has been reported for the Czech portal.

## The bottom line

The eDoklady cyberattack was, as far as anyone has shown, a defacement: an attacker wrote to a content system and signed a name that borrows from a Chinese espionage group. The real damage came from how tightly Czech e-government services are linked, which left the DIA no safe choice but to switch off a national digital ID for two days. If your public website shares infrastructure or trust with an identity service, a cosmetic hack can cost you the identity service too.

## Sources

- [Expats.cz: Czechia shuts down eDoklady after cyberattack; people must carry physical ID](https://www.expats.cz/czech-news/article/czechia-shuts-down-edoklady-after-cyberattack-people-must-carry-physical-id)
- [Expats.cz: Czech government portals return online following cyberattack](https://www.expats.cz/czech-news/article/czech-government-portals-return-online-following-cyberattack)
- [Biometric Update: Czech digital ID app eDoklady goes offline after Citizen Portal hack](https://www.biometricupdate.com/202611/czech-digital-id-app-edoklady-goes-offline-after-citizen-portal-hack)
- [BankInfoSecurity: Cyberattacks Disrupt European Government Services](https://www.bankinfosecurity.com/cyberattacks-disrupt-european-government-services-a-33550)
- [SC Media: Cyberattack forces Czech digital identity app offline](https://www.scworld.com/brief/cyberattack-forces-czech-digital-identity-app-offline)
- [IDTechWire: Czechia Takes Digital ID App and Citizen Portal Offline After Cyberattack](https://idtechwire.com/czechia-takes-digital-id-app-and-citizen-portal-offline-after-cyberattack/)
- [The Global Eye: Czech Republic, digital identity goes offline](https://theglobaleye.it/2026/12/01/repubblica-ceca-lidentita-digitale-va-offline-la-nuova-porta-dingresso-delleuropa-czech-republic-digital-identity-goes-offline-europes-new-gateway/)
- [NEXA: Czechia Suspends Digital Government Services Following Cyberattack](https://nexa.news/czechia-suspends-digital-government-services-following-cyberattack)
- [La Veu Lliure: Andorra Police Website Hacked](https://laveulliure.ad/en/news/andorra-police-website-hacked-pig-dressed-officer)
- [Freemindtronic: Gothic Panda Cyberattacks, Espionage or Hacktivism in Andorra?](https://freemindtronic.com/gothic-panda-cyberattacks/)
- [MITRE ATT&CK: T1491.002 External Defacement](https://attack.mitre.org/techniques/T1491/002/)
- [MITRE ATT&CK: APT3 (G0022)](https://attack.mitre.org/groups/G0022/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
