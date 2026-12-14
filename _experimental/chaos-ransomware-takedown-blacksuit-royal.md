---
title: "Chaos Ransomware Seized: Same Gang as BlackSuit and Royal"
short_title: "Chaos Ransomware"
description: "Chaos ransomware takedown: German police say the gang is BlackSuit and Royal renamed, with 670+ victims and $500M demanded. How it attacks, how to detect it."
date: 2026-12-14
order: 392
image: /assets/images/experimental/chaos-ransomware-takedown-blacksuit-royal.png
image_alt: "Chaos ransomware takedown summary card linking the Chaos, BlackSuit and Royal ransomware names"
tags: [Chaos ransomware, BlackSuit, Royal ransomware, Operation Checkmate, law enforcement takedown, vishing, threat intelligence]
tldr:
  - "On 8 December 2026, prosecutors in Oldenburg and the Lower Saxony State Criminal Police Office (LKA) said they had taken the Chaos ransomware leak and extortion sites offline, and that Chaos is the same group that operated as BlackSuit and, before that, Royal."
  - "German investigators attribute more than 670 victims worldwide to the group, 40 of them in Germany, with ransom demands above $500 million and estimated total damage of about $370 million."
  - "Ukrainian police arrested four suspects aged 24 to 34 in November 2026. Ukraine's Prosecutor General says at least 28 companies paid the network more than $40.5 million, and that former Conti members are among its people."
  - "Chaos usually gets in by phone, not by exploit: Cisco Talos documented spam floods followed by a fake IT support call and a Microsoft Quick Assist session. That is where defenders have the best chance to stop it."
faq:
  - q: "What is Chaos ransomware?"
    a: "Chaos is a ransomware-as-a-service operation that appeared in February or March 2025 and runs big game hunting attacks with data theft and encryption. German authorities said on 8 December 2026 that it is run by the same group that previously operated as BlackSuit and Royal."
  - q: "Is Chaos ransomware the same as BlackSuit?"
    a: "Yes, according to German investigators. Their 8 December 2026 statement says the group behind Chaos is the one whose BlackSuit infrastructure was taken down in July 2025, and which used the name Royal before that. Cisco Talos had assessed this link with moderate confidence in July 2025."
  - q: "Was Chaos ransomware taken down?"
    a: "Its leak and extortion sites on Tor were seized, first in April 2026 and again in a second international operation in November 2026, and visitors now see a seizure banner. Four suspects were arrested in Ukraine, but at least three more identified suspects are still at large."
  - q: "What is Operation Checkmate?"
    a: "Operation Checkmate is the name of the international law enforcement effort against the Royal, BlackSuit and Chaos group. It took BlackSuit servers and domains offline on 24 July 2025 and, according to the Lower Saxony LKA, has now also shut down Chaos."
  - q: "How many victims did Chaos and BlackSuit have?"
    a: "German authorities attribute more than 670 victims worldwide to the group across its names, including 40 in Germany. They put ransom demands at more than $500 million and estimated total damage at about $370 million."
  - q: "Is the Chaos ransomware gang the same as the old Chaos ransomware builder?"
    a: "No. Cisco Talos says the 2025 Chaos operation has no connection to the older Chaos ransomware builder variants and suggests the actors reused the name to create confusion."
  - q: "How does Chaos ransomware get into a network?"
    a: "Cisco Talos observed spam flooding of a user's mailbox followed by a phone call from someone posing as IT support, who talks the user into starting a Microsoft Quick Assist session. The attackers then install remote management tools such as AnyDesk or ScreenConnect to stay in."
  - q: "How do I detect Chaos ransomware?"
    a: "Watch for Quick Assist sessions that follow an unusual call or a spam burst, new RMM tools installed outside change control, file sync tools such as GoodSync running under system process names, shadow copy deletion, and files renamed with the .chaos extension. Talos publishes Snort and ClamAV signatures and its indicators on GitHub."
---

The ransomware gang behind Royal and BlackSuit lost its servers in July 2025, picked a new name, and kept attacking for another 16 months. On 8 December 2026, German police said they had been watching the new brand the whole time, and have now taken that one down too.

In short: Chaos ransomware is a ransomware-as-a-service operation that surfaced in early 2025, and on 8 December 2026 the Lower Saxony State Criminal Police Office (LKA) and the Oldenburg prosecutors' Central Cybercrime Office (ZCN) confirmed it is the same group that operated as BlackSuit and Royal. Its Tor leak and extortion sites have been seized, four suspects were arrested in Ukraine, and investigators tie the group to more than 670 victims. The new development is the 8 December German announcement; the Ukrainian arrests were first published on 18 November 2026 by Ukraine's Prosecutor General.

* TOC
{:toc}

## What is Chaos ransomware?

Chaos is a ransomware-as-a-service (RaaS) operation, meaning the core team builds and runs the malware and leak site while affiliates carry out intrusions for a share of the ransom. According to the German statement, Chaos first appeared in February or March 2025 and practises big game hunting: going after organisations that can pay the most or where an attack does the most damage.

Cisco Talos published the first detailed analysis on 24 July 2025. It described double extortion (stealing data and encrypting systems, then threatening to publish the data), a ransom demand of $300,000 in one case, and an affiliate programme advertised on the Russian-language RAMP forum. Talos said the group bans attacks on BRICS and CIS countries, hospitals and government bodies.

### Is it the same as the old Chaos ransomware builder?

No. A ransomware builder with the same name has circulated for years. Talos says the 2025 Chaos operation is not connected to those builder variants, and that the actors likely took advantage of the name confusion to hide their identity.

## Is Chaos ransomware the same group as BlackSuit and Royal?

German investigators say yes. Their joint press release, titled in German "Operation Checkmate shuts down Chaos after BlackSuit", states that the same perpetrators are behind Chaos and behind the BlackSuit infrastructure taken offline in July 2025, and that the group used the name Royal in an earlier campaign.

That confirms what researchers suspected. In July 2025 Talos assessed with moderate confidence that Chaos was likely formed by former BlackSuit (Royal) members, pointing to similar encryptor command-line options, a similar ransom note structure, and the same habit of abusing built-in Windows tools and remote management software.

<figure>
  <img src="/assets/images/experimental/chaos-ransomware-takedown-blacksuit-royal-timeline.svg" alt="Timeline from Royal attacks in 2022 to the December 2026 German announcement about Chaos" width="1200" height="675" loading="lazy">
  <figcaption>The same group has now lost infrastructure under two names, and Chaos was running before BlackSuit was even taken down. Data: LKA Niedersachsen, CISA, Ukrainian Prosecutor General.</figcaption>
</figure>

### How the three names fit together

| Name | Active | What happened to it |
|---|---|---|
| Royal | From about September 2022 to June 2023 (CISA) | Evolved into BlackSuit |
| BlackSuit | 2023 to July 2025 | Four servers and nine domains seized on 24 July 2025, nearly $900,000 frozen |
| Chaos | From February or March 2025 | Leak sites seized in April 2026 and again in November 2026, four arrests |

Notice the overlap in the table. Chaos was already operating months before BlackSuit was taken down, so the rebrand was prepared in advance rather than improvised after the seizure.

## What did police seize in the Chaos ransomware takedown?

According to the 8 December release, the takedown happened in two stages:

- **April 2026:** an operation initiated by the Lower Saxony LKA seized the group's leak and extortion sites on the dark web.
- **November 2026:** a second international operation took over several more onion domains (addresses inside the Tor network) that hosted the group's leak and extortion pages. Visitors now see a law enforcement seizure banner.

The November operation involved Germany's Federal Criminal Police Office (BKA), Europol, US Homeland Security Investigations, the FBI, Poland's Central Cybercrime Bureau, France's cybercrime office and Ukraine's cyber police. The release says investigators also identified at least three further suspects who have not yet been caught.

LKA president Thorsten Massinger said anyone who thinks they can carry on under a new name after a shutdown "underestimates our investigators" (translated from German). He also urged companies to report attacks, saying every report helps uncover such networks.

<figure>
  <img src="/assets/images/experimental/chaos-ransomware-takedown-blacksuit-royal-key-figures.svg" alt="Four key figures: 670 victims, 500 million dollars demanded, 370 million in damage, four arrests" width="1200" height="675" loading="lazy">
  <figcaption>German investigators attribute more than 670 victims and over $500 million in demands to the group across all three names. Data: LKA Niedersachsen press release, 8 December 2026.</figcaption>
</figure>

## Who was arrested, and what do Ukrainian prosecutors say?

Ukraine's cyber police ran the arrests in parallel. The German release says 70 searches led to four arrests of suspects aged 24 to 34. Ukraine's Office of the Prosecutor General, which published its own account on 18 November 2026 and credits joint work with the FBI, gives the figure as 66 simultaneous searches in Kyiv and 11 regions. The two sources disagree on the count.

The Ukrainian account adds detail the German one does not:

- The network has at least 27 identified members from countries including Ukraine, Kazakhstan and Russia, and a wider circle of more than 60 people in eight jurisdictions.
- Former members of the Conti ransomware group are among them.
- At least 28 companies paid more than $40.5 million, and the final damage is still being calculated.
- In one case the group stole 1.4 TB from an American company, demanded $10 million and, after negotiation, received $5 million.
- Police seized computers, phones, bank cards, nearly $370,000 and 20,000 euros in cash.

The four suspects were notified of suspicion of participating in a criminal organisation and unauthorised interference with computer systems, and are in custody. They face up to 15 years in prison. The prosecutor's page notes that nobody has been found guilty yet.

<figure>
  <img src="/assets/images/experimental/chaos-ransomware-takedown-blacksuit-royal-money-seized.svg" alt="Bar chart of money seized from the Chaos and BlackSuit group in three separate actions" width="1200" height="675" loading="lazy">
  <figcaption>Seizures so far are a small fraction of the $370 million in estimated damage. Data: LKA Niedersachsen, The Record, Ukrainian Prosecutor General.</figcaption>
</figure>

## Who did Chaos ransomware target?

The German release says the group's focus was clearly on the United States, with one German company currently known as a Chaos victim (40 German victims are attributed to the group across all its names). Ukrainian prosecutors list oil and gas, pharmaceutical, industrial and logistics companies, financial institutions and critical infrastructure among the targets.

Talos found Chaos victims to be opportunistic and mostly in the US, with fewer in the UK, New Zealand and India, based on the group's own leak site.

The earlier brands hit hard too. The Record reported in August 2025 that US investigators counted more than 450 US victims of Royal and BlackSuit and over $370 million in ransom payments since 2022. CISA's BlackSuit advisory says typical demands ran from $1 million to $10 million, with a largest single demand of $60 million.

## How does a Chaos ransomware attack work?

The Talos analysis describes an intrusion that relies on people more than on vulnerabilities. Ukrainian prosecutors describe the same playbook: members posed as IT support, obtained credentials and persuaded employees to install remote access software, and used AI to automate fraudulent calls.

### Step by step, at a conceptual level

1. **Spam flooding.** The victim's mailbox is buried in junk mail, creating a real problem to "fix".
2. **Voice phishing (vishing).** A caller posing as the IT security team offers help. Vishing is phishing by phone call.
3. **Quick Assist.** The victim is talked into opening Microsoft Quick Assist, the built-in Windows remote help tool, and connecting to the caller.
4. **Persistence.** The attackers install remote monitoring and management (RMM) tools. Talos names AnyDesk, ScreenConnect, OptiTune, Syncro RMM and Splashtop.
5. **Discovery and lateral movement.** They query Active Directory, map network shares and move with RDP, SMB, WMI and Impacket. Talos also saw a reverse SSH tunnel over port 443 using the Windows OpenSSH client.
6. **Exfiltration.** Data is copied to cloud storage with GoodSync, run under a binary renamed to look like the Windows process wininit.exe.
7. **Encryption.** The encryptor deletes shadow copies, then encrypts files and appends a .chaos extension.

<figure>
  <img src="/assets/images/experimental/chaos-ransomware-takedown-blacksuit-royal-attack-chain.svg" alt="Eight-stage Chaos ransomware attack chain from spam flood and fake IT call to partial encryption" width="1200" height="675" loading="lazy">
  <figcaption>Most of the chain uses legitimate tools, so the phone call in stage two is the cheapest place to break it. Data: Cisco Talos, July 2025.</figcaption>
</figure>

### What the encryptor does

Talos analysed 32-bit Windows samples compiled between February and May 2025. The actors' forum post also advertises ESXi, Linux and NAS versions, which Talos did not analyse. Key behaviours:

- **Partial encryption:** only part of each file is encrypted, 30% by default, which speeds up the attack and makes it harder to spot. CISA describes the same technique for BlackSuit.
- **Anti-analysis:** it checks for debuggers, virtual machines, sandboxes and security tools, and exits if it finds one.
- **Network mode:** it can scan private subnets and encrypt reachable SMB shares, skipping admin shares.
- **Strong cryptography:** Talos reports Curve25519 key exchange with AES-256 and per-file keys, so files cannot be recovered without the attackers' keys.

## How do you detect Chaos ransomware?

Detection works best early in the chain, before data leaves. The Talos and CISA reports point to these signals:

| Log source | What to look for |
|---|---|
| Email gateway | A sudden flood of newsletter sign-ups or spam to one user |
| Helpdesk and phone logs | Users reporting calls from "IT" that IT did not make |
| EDR process telemetry | quickassist.exe sessions, followed by new RMM installs |
| Software inventory | AnyDesk, ScreenConnect, Syncro, Splashtop or OptiTune outside approved lists |
| Process and network logs | GoodSync or rclone-style syncing, especially under system process names |
| Windows event logs | vssadmin deleting shadow copies, cleared event logs |
| File system | Files ending in .chaos and notes named readme.chaos.txt |

### ATT&CK techniques the sources publish

Talos maps the Chaos activity to techniques including T1598.004 (vishing), T1078 (valid accounts), T1219 (remote access software), T1021.001 and T1021.002 (RDP and SMB), T1036.005 (masquerading), T1567.002 (exfiltration to cloud storage), T1490 (inhibit system recovery) and T1486 (data encrypted for impact). CISA advisory AA23-061A adds BlackSuit techniques such as T1566 (phishing), T1190 (exploiting public-facing applications) and T1562.001 (disabling security tools).

Talos ships Snort SIDs 65125, 65126 and 301273 and the ClamAV signature Win.Ransomware.Chaos-10045485-0. Its full indicator list is in the Cisco-Talos IOCs repository on GitHub, linked in the sources below.

## How do you protect against Chaos ransomware?

1. **Lock down Quick Assist and remote help.** Remove or restrict Quick Assist where it is not needed and publish one approved remote support tool, so any other one is suspicious by definition.
2. **Tell staff how IT really contacts them.** A user who knows IT never cold-calls after a spam flood will hang up. The same social engineering shows up in other campaigns, as in our article on [Com vishing groups posing as the IT help desk](/experimental/com-vishing-attacks-bling-libra-unit-42/).
3. **Allowlist RMM software.** Block installation of unapproved remote management tools and alert on any new one.
4. **Require phishing-resistant MFA** for administrators and remote access, as CISA recommends.
5. **Watch outbound data volumes** to cloud storage and file sync services.
6. **Keep offline, tested backups** that an attacker with domain admin rights cannot delete. The LKA explicitly advises keeping one backup offline.
7. **Report incidents to police.** German investigators say every report helps them map networks like this one.

## How does this compare with other ransomware takedowns?

The Chaos case shows a pattern: infrastructure falls, the people do not, and the brand changes. Royal became BlackSuit, BlackSuit's people were already running Chaos, and Ukrainian prosecutors say Conti veterans are in the mix.

| | BlackSuit action (July 2025) | Chaos action (2026) |
|---|---|---|
| Infrastructure | 4 servers, 9 domains seized | Leak sites seized in April and November |
| Money | Nearly $900,000 frozen | About $370,000 and 20,000 euros cash in Ukraine |
| Arrests | None announced | 4 in Ukraine, 3 more suspects identified |
| Partners | More than nine countries | Germany, US, Europol, Poland, France, Ukraine |

The arrests are the real difference. A seized leak site can be replaced in days; detained operators cannot. For the wider ransomware picture this year, see our reviews of [Q3 2026 ransomware reports](/experimental/q3-2026-ransomware-reports-qilin-gentlemen/) and [November's record month](/experimental/november-2026-ransomware-record-n0n/).

## What is still unknown?

- **Whether Chaos is finished.** Three identified suspects are still free, and the group has rebranded twice before.
- **The suspects' roles.** German authorities did not say which of the four arrested people did what, and The Record notes their identities and charges in detail were not disclosed by Germany.
- **The search count.** Germany says 70 searches, Ukraine says 66.
- **The damage figures.** Germany estimates $370 million in total damage; US investigators in 2025 cited over $370 million in ransom payments for Royal and BlackSuit alone. The numbers measure different things and should not be added up.
- **Indicators from the seizure.** The announcements did not publish the seized onion addresses or new technical indicators.

## The bottom line

Chaos ransomware was not a new gang but the third name of the group behind Royal and BlackSuit, and German police now say so on the record after seizing its sites and helping Ukraine arrest four suspects. The takedown slows the group but does not end the threat, because its playbook depends on a spam flood, a convincing phone call and a remote help session. Organisations that control Quick Assist and RMM tools and teach staff to hang up on surprise IT calls remove the step every one of these attacks needs.

## Sources

- [Generalstaatsanwaltschaft Oldenburg and LKA Niedersachsen: joint press release, 8 December 2026 (PDF)](https://generalstaatsanwaltschaft-oldenburg.niedersachsen.de/download/234460)
- [Office of the Prosecutor General of Ukraine: international hacker network demanding over $40 million uncovered, 18 November 2026](https://gp.gov.ua/en/posts/vikrito-miznarodnu-xakersku-merezu-yaka-vimagala-ponad-40-mln-dolariv-ssa-vikupu)
- [The Record: German police dismantle Chaos ransomware network, four arrested in Ukraine](https://therecord.media/germany-ransomware-blacksuit-chaos)
- [Security Affairs: Operation Checkmate disrupts Chaos ransomware network linked to 670 victims](https://securityaffairs.com/205293/cyber-crime/operation-checkmate-disrupts-chaos-ransomware-network-linked-to-670-victims.html)
- [Cisco Talos: Unmasking the new Chaos RaaS group attacks](https://blog.talosintelligence.com/new-chaos-ransomware/)
- [Cisco Talos IOCs repository, July 2025](https://github.com/Cisco-Talos/IOCs/blob/main/2025/07/)
- [CISA: #StopRansomware: BlackSuit (Royal) Ransomware, AA23-061A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-061a)
- [The Record: US confirms takedown of BlackSuit ransomware infrastructure](https://therecord.media/us-confirms-blacksuit-takedown)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
