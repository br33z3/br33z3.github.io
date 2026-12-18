---
title: "Kazu Ransomware Arrest: 42 Victims, One Suspect in Morocco"
short_title: "Kazu Arrest"
description: "Kazu ransomware: Morocco arrested a suspected operator behind the ManageMyHealth breach, NZ Police said on 12 December 2026. 42 victims, NZ$925k demands."
date: 2026-12-18
order: 491
image: /assets/images/experimental/kazu-ransomware-arrest-morocco-managemyhealth.png
image_alt: "Kazu ransomware arrest summary card showing a Moroccan suspect, 42 victims and the ManageMyHealth breach"
tags: [Kazu ransomware, ManageMyHealth, New Zealand Police, SmokeLoader, healthcare ransomware, law enforcement]
tldr:
  - "On 12 December 2026 New Zealand Police announced that Moroccan authorities had arrested a Moroccan national suspected of operating the Kazu ransomware group, the group that claimed the December 2025 ManageMyHealth breach."
  - "Police link Kazu to at least 42 victims worldwide over the past 12 months, with ransom demands of roughly NZ$74,000 to NZ$925,000. Criminal proceedings are now before the courts in Morocco."
  - "The ManageMyHealth attack hit about 100,000 current and former patients of a New Zealand patient portal, according to police; the company had earlier estimated 120,000 to 127,000 people."
  - "Kazu reportedly gets in with stolen credentials, exposed remote services and vulnerable web applications, then uses SmokeLoader. Its leak sites were all offline on 18 December, but investigators say they are still looking for more people involved."
faq:
  - q: "What is Kazu ransomware?"
    a: "Kazu (also written KAZU) is a ransomware group that has been active since mid to late 2025. It steals data, encrypts systems and threatens to publish the data on a dark web leak site unless the victim pays. Healthcare is its most frequent target."
  - q: "Who was arrested for the ManageMyHealth hack?"
    a: "New Zealand Police said on 12 December 2026 that authorities in Morocco arrested a Moroccan national suspected of operating the Kazu ransomware group. The person has not been named, and police said criminal proceedings are now before the Moroccan courts."
  - q: "How many victims does Kazu ransomware have?"
    a: "New Zealand Police link Kazu to at least 42 victims worldwide over the past 12 months. The public tracker ransomware.live lists 20 victims named on Kazu's leak sites, so the police figure includes victims the group never posted publicly or that the tracker missed."
  - q: "How much ransom did Kazu demand?"
    a: "New Zealand Police put Kazu's demands at roughly NZ$74,000 to NZ$925,000. For ManageMyHealth, police say the group asked for about NZ$111,000 on its leak site. SC Media and ImmuniWeb give a range of $60,000 to $500,000 without stating a currency."
  - q: "How does Kazu ransomware get into networks?"
    a: "SC Media and ImmuniWeb report that Kazu gains access through compromised credentials, exposed remote services and vulnerable web applications, and uses the SmokeLoader malware to deliver its ransomware. In the ManageMyHealth case, the company's chief executive said the attackers used valid credentials."
  - q: "What is SmokeLoader?"
    a: "SmokeLoader is a long-running loader: malware whose main job is to download and run other malware on an infected machine. Reports on Kazu say the group used it as a delivery stage before deploying ransomware."
  - q: "Is Kazu ransomware still active after the arrest?"
    a: "Its activity had already slowed. Ransomware.live shows no new leak-site victim since 7 September 2026 and all five known leak sites offline on 18 December 2026. Police say investigations continue to identify other people involved, so a single arrest does not prove the group is finished."
  - q: "What data was stolen in the ManageMyHealth breach?"
    a: "The attackers reached a document storage module, not the core patient database. Documents included specialist referrals, discharge summaries, lab results, imaging reports and patient-uploaded files; media reported more than 400,000 documents."
---

A patient portal used by about 100,000 New Zealanders was robbed of medical documents in December 2025. A year later, the person police suspect of running the gang behind it is in custody in Morocco. That is the short version of the Kazu ransomware arrest, first announced by New Zealand Police on Saturday 12 December 2026.

In plain terms: Kazu (also written KAZU) is a double-extortion ransomware group that claimed the ManageMyHealth breach, and Moroccan authorities have arrested a Moroccan national suspected of operating it after an investigation led by New Zealand Police with US agencies and the Royal Moroccan Gendarmerie. Police link the group to at least 42 victims in the past 12 months. This article covers what Kazu is, how it attacks, what the arrest does and does not change, and what defenders should do now.

* TOC
{:toc}

## What happened in the Kazu ransomware arrest?

New Zealand Police published the news on 12 December 2026 at 12:12pm. The release says authorities in Morocco arrested a person under the supervision of the competent public prosecutor's office, and that criminal proceedings are now before the courts in Morocco. The suspect is described only as a Moroccan national. No name, age or arrest date has been published.

The case is built around one New Zealand victim. Police say the investigation began with the cyber attack on ManageMyHealth (MMH), which Kazu claimed in December 2025. Detective Inspector Stuart Mills of the National Criminal Investigations Group called the arrest a significant step towards holding those responsible to account.

Mills also said "cybercriminals cannot hide behind keyboards, fake identities or international borders". Police added that investigators seized infrastructure and digital evidence that may help identify more offenders.

### Who took part in the investigation?

The release names a wide group of agencies across three countries:

| Country | Agencies named by NZ Police |
|---|---|
| New Zealand | NZ Police cybercrime unit, National Cyber Security Centre (NCSC), Health New Zealand, plus cooperation from ManageMyHealth |
| United States | Homeland Security Investigations (HSI), Department of Justice, Army Criminal Investigation Division, Naval Criminal Investigative Service, IRS Criminal Investigation |
| Morocco | Royal Moroccan Gendarmerie Judicial Analysis and Processing Unit (UTAJ) |

### The US domain seizure one day earlier

On 11 December 2026, one day before the NZ announcement, US Immigration and Customs Enforcement published a release titled "HSI Denver-led investigation leads to seizure of domain used for alleged cybercrimes". It describes an international takedown of a domain and servers allegedly used to attack critical infrastructure in the US and other countries for over a year.

The partner list in that release matches the Kazu case closely: HSI offices including Casablanca and Canberra, Army CID, NCIS, IRS-CI, New Zealand Police and the Moroccan UTAJ. The NZ Police release links to it. The ICE page itself does not name Kazu or the seized domain, so the connection is strong but not stated outright.

<figure>
  <img src="/assets/images/experimental/kazu-ransomware-arrest-morocco-managemyhealth-timeline.svg" alt="Timeline of the Kazu ransomware group from its first victim in November 2025 to the December 2026 arrest" width="1200" height="675" loading="lazy">
  <figcaption>Kazu went quiet in September 2026, three months before the arrest was announced. Data: NZ Police, ransomware.live, Wikipedia, US ICE.</figcaption>
</figure>

## What is Kazu ransomware?

Kazu is a financially motivated ransomware group that uses double extortion. Double extortion means the attackers copy a victim's data before encrypting it, then threaten to publish the data if the victim does not pay, so restoring from backup does not end the pressure.

Sources disagree slightly on when it started. SC Media and ImmuniWeb say mid-2025. The tracker ransomware.live describes the group as active since September 2025, while the first victim in its records has an estimated attack date of 6 November 2025.

### How many victims does Kazu have?

The figures depend on who is counting and what they count.

| Source | Figure | What it measures |
|---|---|---|
| New Zealand Police (12 Dec 2026) | 42+ | Victims linked to Kazu worldwide in the past 12 months |
| ransomware.live (18 Dec 2026) | 20 | Victims named on Kazu leak sites |
| ransomware.live | 12 | Countries in its victim list |
| ransomware.live | 28.1 TB | Data the group claims to have leaked, for 8 victims |

The gap between 42 and 20 is normal for ransomware cases. Leak sites only show victims the gang chose to name, usually those who did not pay. Police can see victims who paid quietly or never appeared online.

<figure>
  <img src="/assets/images/experimental/kazu-ransomware-arrest-morocco-managemyhealth-numbers.svg" alt="Four headline figures from the Kazu ransomware case: victims, patients affected, top ransom and arrests" width="1200" height="675" loading="lazy">
  <figcaption>One arrest stands against 42 linked victims; police say the search for other offenders continues. Data: New Zealand Police.</figcaption>
</figure>

### Who does Kazu target?

Healthcare, by a wide margin. Of the 20 victims ransomware.live lists, 11 (55 percent) are healthcare organisations. SC Media and ImmuniWeb name education, government and healthcare as Kazu's main sectors.

By country, ransomware.live counts five US victims, two each in Canada, Brazil, Mexico and Colombia, and one each in Argentina, Pakistan, Spain, New Zealand and Saudi Arabia. Its group summary also points to a claimed breach of Dubai's Ports, Customs and Free Zone Corporation, with 1.94 TB said to have been taken. That is a claim by the group, not a confirmed incident.

<figure>
  <img src="/assets/images/experimental/kazu-ransomware-arrest-morocco-managemyhealth-sectors.svg" alt="Bar chart of Kazu ransomware leak-site victims by sector, led by healthcare with 11" width="1200" height="675" loading="lazy">
  <figcaption>More than half of Kazu's publicly named victims are in healthcare. Data: ransomware.live.</figcaption>
</figure>

## How does Kazu ransomware attack?

Public reporting on Kazu's methods is thin. No vendor has published a full technical report on the group, so the picture below comes from news briefs and the victim side of one case.

### Initial access

SC Media and ImmuniWeb report three entry routes: compromised or stolen credentials, exposed remote services and vulnerable web applications. Exposed remote services means things like remote desktop or VPN logins reachable from the internet.

The ManageMyHealth case fits the first route. According to RNZ reporting summarised on Wikipedia, MMH's chief executive said on 7 January 2026 that the attackers came in "through the front door", using valid credentials. Critics questioned that description, and the full root cause has not been published.

### SmokeLoader

Both SC Media and ImmuniWeb say Kazu used SmokeLoader to deliver its ransomware. SmokeLoader is a loader, a type of malware whose main job is to fetch and run other malware. Loaders let an attacker keep a foothold and choose later what to install. New Zealand Police did not mention SmokeLoader in its release.

### Theft, encryption and the leak site

After getting in, Kazu copies data out and then encrypts systems. The group posts victims on Tor leak sites with a deadline and sample files. Ransomware.live measures an average of 2.5 days between the estimated attack date and the public claim, which is fast and leaves little time for quiet negotiation.

<figure>
  <img src="/assets/images/experimental/kazu-ransomware-arrest-morocco-managemyhealth-attack-chain.svg" alt="Six-stage Kazu ransomware attack chain from initial access through SmokeLoader to the ransom demand" width="1200" height="675" loading="lazy">
  <figcaption>Each stage is described in public reporting, but no vendor has yet published a full technical analysis. Data: SC Media, ImmuniWeb, NZ Police.</figcaption>
</figure>

## The ManageMyHealth breach that started the case

ManageMyHealth is a New Zealand patient portal that lets people see records and documents from their GP and other providers. According to the Wikipedia article on the breach, the company learned of the intrusion on 30 December 2025 after a warning from a partner organisation, and notified police, the Privacy Commissioner and Health New Zealand the same day.

### What was taken

MMH and evidence filed in the High Court say the attackers reached a document storage module, not the core patient database or national clinical systems. The documents included specialist referrals, discharge summaries, lab results, imaging reports, clinical letters and files patients had uploaded themselves. Media reported more than 400,000 documents. MMH said there was no evidence that usernames or passwords were compromised.

### How many people were affected

The numbers moved over time. In early January 2026 the company estimated 6 to 7 percent of its registered users, or 120,000 to 127,000 people. New Zealand Police now put the figure at about 100,000 current and former patients.

### The ransom and the court order

Police say Kazu demanded about NZ$111,000 on its leak site and threatened to publish the data. Wikipedia records the demand as US$60,000. The two figures may describe the same demand in different currencies, but no source says so directly. Samples were published, and the deadline reportedly moved several times in early January.

On 6 January 2026 the High Court granted interim injunctions against unknown defendants, forbidding publication and ordering anyone holding the data to delete it. On 21 January the Privacy Commissioner announced an investigation.

## How does this compare with other December 2026 takedowns?

December 2026 has been a busy month for ransomware enforcement. The Kazu case is much smaller than the others, but it is unusual in one way: it was driven by a single victim's home country, not by Europol or the FBI.

| | Kazu | Akira | Chaos (BlackSuit, Royal) |
|---|---|---|---|
| Announced | 12 Dec 2026 | 14 Dec 2026 | 8 Dec 2026 |
| Lead | New Zealand Police | US DOJ, Europol, Eurojust | Lower Saxony LKA, Oldenburg prosecutors |
| Victims cited | 42+ | 12,000+ | 670+ |
| Arrests | 1 in Morocco | 1 in Romania | 4 in Ukraine (Nov 2026) |
| Core group arrested? | Suspected operator | No | Partly |

You can read the full breakdowns in our articles on the [Akira ransomware takedown in Operation Dystopia](/experimental/akira-ransomware-takedown-operation-dystopia/) and the [Chaos ransomware seizure and its BlackSuit and Royal lineage](/experimental/chaos-ransomware-takedown-blacksuit-royal/).

The pattern is the same in all three: infrastructure goes down quickly, arrests are few, and the people who wrote and ran the operation are often out of reach. Kazu is the rare case where police say they arrested a suspected operator, not a hosting provider or affiliate.

## How to detect Kazu-style intrusions

No source has published MITRE ATT&CK technique IDs for Kazu. The mapping below is ours, based only on the behaviours the sources describe.

| Behaviour (per sources) | ATT&CK technique (our mapping) | Where to look |
|---|---|---|
| Logins with stolen credentials | T1078 Valid Accounts | Identity provider and VPN logs: new countries, impossible travel, logins after password resets |
| Exposed remote services | T1133 External Remote Services | Firewall and RDP or VPN gateway logs, internet-facing asset inventory |
| Vulnerable web applications | T1190 Exploit Public-Facing Application | Web server and WAF logs, error spikes, new files in web roots |
| SmokeLoader stage | T1105 Ingress Tool Transfer | EDR alerts on unknown executables, outbound HTTP to new domains |
| Data copied before encryption | TA0010 Exfiltration | Unusual outbound volume, archive tools, cloud storage uploads |
| Encryption | T1486 Data Encrypted for Impact | Mass file renames, shadow copy deletion, ransom notes |

### Indicators

Ransomware.live publishes six indicators for Kazu, including contact email addresses, an IP address and file hashes, plus a YARA rule. Use the [ransomware.live Kazu page](https://www.ransomware.live/group/kazu) for the current list rather than copying it from news articles. Treat contact addresses as useful for confirming attribution, not for blocking.

### The ManageMyHealth lesson for detection

The MMH intrusion was found by a partner organisation, not by the company's own monitoring. For portals that hold documents, alert on bulk downloads from the document store by a single account or session, and on access patterns that do not match how patients or staff normally use the system.

## What should defenders do now?

The arrest does not remove the techniques Kazu relied on, and police say other offenders may still be found. Prioritise these steps:

1. **Enforce phishing-resistant MFA on every remote login.** Kazu's reported entry points are stolen credentials and exposed services; MFA on VPN, RDP gateways and admin portals blocks most credential replay.
2. **Remove or shield exposed remote services.** Put RDP and management interfaces behind a VPN or zero-trust gateway, and scan your own address ranges for anything you forgot.
3. **Patch internet-facing web applications first.** Track public-facing apps separately and patch them on a shorter cycle than internal systems.
4. **Hunt for loaders.** SmokeLoader and similar tools are an early warning. An unknown process fetching payloads from new domains deserves investigation before ransomware arrives.
5. **Watch for bulk data access.** Set thresholds for downloads from document stores, file shares and patient portals, and alert when a single account exceeds them.
6. **Keep offline, tested backups.** They will not stop a leak, but they remove the encryption half of the extortion.
7. **Plan the legal response.** MMH used an urgent High Court injunction within a week. Healthcare and other regulated organisations should know in advance who would seek such an order and how fast.

For a broader view of how attackers abuse identity in healthcare and other sectors, see our article on [device code phishing and rogue Entra devices](/experimental/device-code-phishing-rogue-entra-devices-305-tenants/).

## Is Kazu ransomware finished?

Not provably. Several signals point to a group in decline:

- Ransomware.live shows no new leak-site victim since 7 September 2026, and marked the group inactive for 102 days on 18 December.
- All five known Kazu leak sites were offline when the tracker checked them on 18 December, and their average uptime over 30 days was just 9.3 percent.
- Investigators seized servers, digital evidence and, if the ICE release is the same case, at least one domain.

On the other side, police describe the arrested person as a suspected operator, not the sole member, and say they are still working to identify others. Ransomware crews often rebrand after enforcement, as the Royal, BlackSuit and Chaos line shows.

## Open questions

The sources leave several things unanswered:

- **The suspect's identity and role.** No name, age or charge has been published, and it is not clear whether this person ran Kazu alone or with others.
- **The arrest date.** NZ Police announced the arrest on 12 December but did not say when it happened.
- **The ICE domain seizure.** The 11 December HSI release shares almost all its partners with the Kazu case but does not name Kazu or the domain.
- **Ransom figures.** Police give NZ$74,000 to NZ$925,000; SC Media and ImmuniWeb give $60,000 to $500,000 with no currency. These may be the same range in two currencies, but no source confirms it.
- **Victim counts.** Police say 42 or more, ransomware.live lists 20, and the MMH count changed from 120,000 to 127,000 to about 100,000.
- **Root cause at ManageMyHealth.** The company said attackers used valid credentials, but how those credentials were obtained has not been made public.

## The bottom line

Kazu was a small, fast, healthcare-focused extortion crew, and one breach of a New Zealand patient portal was enough to put a suspected operator in front of a Moroccan court. The arrest is a real result, but the techniques that made Kazu work, stolen logins, exposed remote services and unpatched web apps, are still the most common way into hospitals and clinics. Fix those, and the next Kazu has a much harder job.

## Sources

- New Zealand Police, [International arrest made in ManageMyHealth cyber attack](https://www.police.govt.nz/news/release/international-arrest-made-managemyheath-cyber-attack), 12 December 2026
- US Immigration and Customs Enforcement, [HSI Denver-led investigation leads to seizure of domain used for alleged cybercrimes](https://www.ice.gov/news/releases/hsi-denver-led-investigation-leads-seizure-domain-used-alleged-cybercrimes), 11 December 2026
- SC Media, [Authorities arrest suspected operator of Kazu ransomware group](https://www.scworld.com/brief/authorities-arrest-suspected-operator-of-kazu-ransomware-group), 14 December 2026
- Security Affairs, [New Zealand Police seize infrastructure in KAZU ransomware investigation](https://securityaffairs.com/205588/cyber-crime/new-zealand-police-seize-infrastructure-in-kazu-ransomware-investigation.html), 15 December 2026
- ImmuniWeb, [Cybercrime Investigations Weekly, Issue #203](https://immuniweb.com/blog/issue-203-december-2026-week-3.html), 17 December 2026
- ransomware.live, [Kazu group profile](https://www.ransomware.live/group/kazu), accessed 18 December 2026
- Wikipedia, [ManageMyHealth data breach](https://en.wikipedia.org/wiki/ManageMyHealth_data_breach), accessed 18 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
