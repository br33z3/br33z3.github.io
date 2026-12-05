---
title: "Handala Hackers Hit US Jails: Tablets Showed Bomb Threats"
short_title: "Handala Jail Hack"
description: "Handala hackers, linked to Iran's MOIS, stole US inmate calls, messages and warrants and pushed bomb threats to tablets in three county jails, Reuters reports."
date: 2026-12-05
order: 307
image: /assets/images/experimental/handala-hackers-us-jails-inmate-data-bomb-threats.png
image_alt: "Handala hackers claim a supply chain attack on US jail technology vendors and inmate tablets"
tags: [Handala hackers, Handala Team, Iran MOIS, Prodigy Solutions, US jails, supply chain attack, incident response]
tldr:
  - "On 4 December 2026 Reuters reported that Handala Team, a hacking persona the US government and researchers link to Iran's Ministry of Intelligence and Security, stole US inmate data and sent bomb threats to jails."
  - "Officials confirmed the threat appeared on inmate tablets in three jails: Zapata County Regional Jail in Texas, Canadian County Jail in Oklahoma and the Wapello County Sheriff's Office and Jail in Iowa."
  - "Handala gave Reuters a 130 GB sample with nearly 1,300 call recordings, nearly 1,000 message transcripts, photos, body-camera video and a list of 1,644 active warrants with partial SSNs."
  - "Handala calls it a supply chain attack on three jail technology vendors. Prodigy Solutions will neither confirm nor deny a breach, Tech Friends says it was not targeted, and the third firm is unknown."
faq:
  - q: "Who are the Handala hackers?"
    a: "Handala, or Handala Team, is a hacking persona that appeared in December 2023. The US government and security researchers have linked it to Iran's Ministry of Intelligence and Security (MOIS), and the US Justice Department has described it as a fictitious identity MOIS uses for influence and scare campaigns."
  - q: "What did Handala do to US jails?"
    a: "According to Reuters, Handala stole data from US county jails and displayed a bomb threat on inmate tablets. Officials confirmed the threat appeared in three jails in Texas, Oklahoma and Iowa. The group emailed Reuters on 16 November 2026 and the story was published on 4 December."
  - q: "Which jails were affected by the Handala hack?"
    a: "Officials confirmed the bomb threat on devices at Zapata County Regional Jail in Texas, Canadian County Jail in Oklahoma and the Wapello County Sheriff's Office and Jail in Iowa. Beckham County, Oklahoma, appears in the stolen material, but it is unclear whether it received a threat. The full number of jails is unknown."
  - q: "Was Prodigy Solutions hacked?"
    a: "Not confirmed. Officials in Iowa and Oklahoma said Prodigy Solutions told them on 16 November of a cybersecurity incident. Its CEO told Reuters the company could neither confirm nor deny a breach. Tech Friends said multiple Prodigy servers had gone offline."
  - q: "What inmate data was stolen?"
    a: "The 130 GB sample Handala shared with Reuters included nearly 1,300 recordings of inmate calls, nearly 1,000 message transcripts, hundreds of photos, body-camera video, screenshots of jail camera feeds and a warrant list with 1,644 entries including names, dates of birth, partial Social Security numbers and addresses."
  - q: "Were the bomb threats real?"
    a: "The sources report the threats as messages shown on inmate tablets and do not describe any explosive device being found. The purpose fits Handala's pattern of psychological operations, which US prosecutors have described as scaremongering campaigns."
  - q: "Is the FBI investigating the jail hack?"
    a: "Local officials in Oklahoma said they were told the FBI was investigating. The FBI declined to comment to Reuters, and CISA did not respond. Separately, the US Rewards for Justice program offers up to $10 million for information identifying Handala."
  - q: "What should jails and their vendors do now?"
    a: "Ask each technology vendor whether it was affected, rotate any credentials and API keys shared with Prodigy Solutions or similar hosted platforms, review who can push messages to inmate tablets, and warn the families of inmates that call recordings and messages may be used in scams."
---

A message threatening a bomb appeared on inmate tablets inside three American county jails, and the sender was not a prisoner. Reuters reported on 4 December 2026 that the Handala hackers, an Iran-linked group, had stolen inmate data from US jails and used jail devices to deliver the threat.

The short answer: Handala Team, a hacking persona that the US government and security researchers link to Iran's Ministry of Intelligence and Security (MOIS), claims it breached three jail technology vendors in a supply chain attack, stole calls, messages, photos and warrant records, and pushed bomb threats to inmate tablets. Officials confirmed the threat in jails in Texas, Oklahoma and Iowa. The story was first reported on 4 December 2026 in a Reuters exclusive by AJ Vicens, based on a 16 November email Handala sent to Reuters and a 130 GB data sample.

This site has covered other attacks that came in through a supplier, such as [the G.SKILL website hack that served a backdoor](/experimental/g-skill-malware-website-hacked-trident-z/) and [the n0n extortion group's vendor breach affecting Visa and JPMorgan](/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach/). This one is different because the end targets are prisons and jails, and the goal looks like fear, not money.

* TOC
{:toc}

## Who are the Handala hackers?

Handala, also written Handala Team or Handala Hack Team, is a hacking persona that first appeared on Telegram and X on 18 December 2023, according to Wikipedia's account of the group. It began with wiper attacks and leaks against Israeli targets and moved to US targets during 2026.

Reuters describes Handala as a persona that the US government and cybersecurity researchers have previously linked to Iran's Ministry of Intelligence and Security. TechCrunch reported in March that US prosecutors had formally accused MOIS of operating it. The US Justice Department has called Handala a fictitious identity used for influence operations and scaremongering, as summarised on Wikipedia.

### Handala aliases: Void Manticore, Storm-0842, Banished Kitten

Security vendors track the unit behind the persona under other names. Wikipedia, citing Iran International, links Handala to an MOIS cyber unit known as Banished Kitten, also tracked as Storm-0842 and Dune, and says the same unit is known as Void Manticore and Red Sandstorm. These names describe the same operator in different vendor naming schemes. The Reuters jail story itself uses only the name Handala Team.

A persona, in threat intelligence, is a public brand an operator uses to post claims and leaks, often to hide a state sponsor. That matters for reading this story: the group's public statements are designed to frighten, so its claims need checking.

## What happened in the US jail hack?

The attack, as reported, had two visible parts: data theft from jail systems and a threat message pushed to inmate tablets.

On 16 November 2026 Handala emailed Reuters claiming it had sent bomb threats to prisons nationwide. It attached a screenshot of the threat text and offered about 130 GB of data as proof of access, saying this was a sample of a larger collection. Reuters found that the data points to county jails, not state or federal prisons.

Jail officials in Texas, Iowa and Oklahoma confirmed the wording of the threat and that devices displayed it in three facilities:

| Jail | State | What officials confirmed |
|---|---|---|
| Zapata County Regional Jail | Texas | Threat shown on devices |
| Canadian County Jail | Oklahoma | Threat shown on devices; vendor notified sheriff on 16 November |
| Wapello County Sheriff's Office and Jail | Iowa | Threat shown on devices; vendor notified jail on 16 November |
| Beckham County | Oklahoma | Named in the stolen material; unclear whether a threat was received |

None of the sources reports an explosive device being found. The threat was a message on a screen, delivered through the same tablets inmates use to call and write to family.

### Which companies were involved?

Handala told Reuters that it compromised three companies in what it called a supply chain attack on the jails. A supply chain attack is one where the attacker breaks into a supplier and uses the supplier's access to reach its customers. Two firms are named:

- **Prodigy Solutions**, a New Jersey-based jail technology provider. Officials in Iowa and Oklahoma said Prodigy notified them on 16 November of a cybersecurity incident that was being addressed. CEO Brian Hartman told Reuters: "We can neither confirm nor deny whether a breach occurred."
- **Tech Friends**, a jail financial services provider whose Lockdown Resident Banking System handles inmate intake, release and commissary purchases. Founder Bob Shipman said Prodigy licenses Tech Friends' software and runs it on Prodigy's own servers, that Tech Friends was not targeted, and that he had been told multiple Prodigy servers were offline. Tech Friends later told Newsweek that Reuters' account of its limited involvement was correct.

Reuters could not establish the identity of the third company.

<figure>
  <img src="/assets/images/experimental/handala-hackers-us-jails-inmate-data-bomb-threats-claimed-attack-path.svg" alt="Five-step path Handala claims, from jail technology vendors to inmate tablets and a leak to Reuters" width="1200" height="675" loading="lazy">
  <figcaption>Handala says it reached the jails through their technology suppliers; only the tablet threats are confirmed by officials. Data: Reuters.</figcaption>
</figure>

## What inmate data did Handala steal?

The 130 GB sample is a mix of intimate, legal and operational data. Reuters reviewed it and described:

- nearly 1,300 audio and video recordings of what appear to be inmates' personal calls;
- nearly 1,000 text transcripts of messages between inmates and people outside;
- hundreds of photos, including booking photos, personal photos and images showing inmate injuries;
- police body-camera videos;
- screenshots that appear to show video feeds inside cells and administrative offices;
- a county sheriff's spreadsheet of 1,644 active warrants with names, charges, dates of birth, partial Social Security numbers and addresses.

<figure>
  <img src="/assets/images/experimental/handala-hackers-us-jails-inmate-data-bomb-threats-stolen-data.svg" alt="Key figures from the Handala sample: 130 GB, about 1,300 recordings, 1,000 transcripts, 1,644 warrants" width="1200" height="675" loading="lazy">
  <figcaption>The sample alone exposes inmates, their families and people with open warrants; the full haul may be larger. Data: Reuters.</figcaption>
</figure>

### How much of it is verified?

Reuters could not verify the whole tranche. It confirmed two inmate-contact conversations, one in Texas and one in Oklahoma, by reaching the people outside, who said they had not known about the hack. It matched several inmate names to public records and partly checked recipient details against dark web data from District 4 Labs. Some files were years old; the newest messages dated from mid-November.

One outlet, EM360Tech, described the warrant file as containing credentials. Reuters describes it as a warrant list with personal details. This article follows Reuters.

## Timeline of the Handala jail attack

The dates below come from the Reuters report and outlets that followed it.

<figure>
  <img src="/assets/images/experimental/handala-hackers-us-jails-inmate-data-bomb-threats-timeline.svg" alt="Timeline from mid-November 2026 stolen messages to the Reuters exclusive on 4 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The vendor warned at least two jails on the same day Handala contacted Reuters, almost three weeks before the story became public. Data: Reuters via The Star, Newsweek and EM360Tech.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| Mid-November 2026 | Newest messages in the stolen sample | Reuters |
| 16 November 2026 | Handala emails Reuters claiming bomb threats and attaching proof | Reuters |
| 16 November 2026 | Prodigy notifies Iowa and Oklahoma officials of an incident | Reuters |
| Not stated | Tech Friends told that multiple Prodigy servers are offline | Reuters |
| 4 December 2026 | Reuters publishes its exclusive | Reuters, Newsweek, EM360Tech |

The FBI declined to comment to Reuters. Beckham County's undersheriff and the Oklahoma Sheriffs' Association both said they had been told the FBI was investigating. CISA did not respond, and Iran's UN mission did not immediately respond.

## Why would Iran-linked hackers target county jails?

The sources do not state a motive beyond the group's own words. Handala said the attack showed that US security claims are an illusion, and Reuters places the attack against the backdrop of the US-Iran war and faltering peace talks.

The target fits Handala's record. Its operations mix data theft with public humiliation and fear: leaking officials' emails, posting bounties on individuals, and wiping devices. A bomb threat on a jail tablet causes disruption and anxiety with very little technical effort once the attacker controls the messaging platform.

Jails are also attractive for a practical reason. County facilities rarely run their own systems; they depend on a small number of specialist vendors for calls, messaging, banking and commissary. One vendor breach can reach many counties at once.

## How does this compare to Handala's earlier attacks?

This is Handala's latest US operation of 2026, and it is smaller in technical scale than its best-known attack but more personal in the data it exposed.

<figure>
  <img src="/assets/images/experimental/handala-hackers-us-jails-inmate-data-bomb-threats-2026-operations.svg" alt="Timeline of Handala hackers' 2026 US operations from Stryker in March to the jail attack in December" width="1200" height="675" loading="lazy">
  <figcaption>Handala has moved from a corporate wiper attack to leaks and threats against public institutions. Data: TechCrunch, Newsweek, Wikipedia, Reuters.</figcaption>
</figure>

| Operation | Date | What happened | What the group claimed |
|---|---|---|---|
| Stryker | 11 March 2026 | Newsweek reports phishing into Microsoft Entra ID and abuse of Intune to wipe devices; TechCrunch says tens of thousands of employee devices were wiped | About 200,000 systems wiped and about 50 TB stolen |
| Kash Patel emails | 27 March 2026 | Personal emails and photos of the FBI director leaked; the FBI said the material was historical and contained no government information | Access to his personal email |
| St. Joseph County, Indiana | 1 April 2026 | Local officials said only third-party fax systems were affected | 2 TB of data |
| US county jails | Reported 4 December 2026 | Threat shown on tablets in three jails; data sample verified in part | Breach of three vendors and threats to prisons nationwide |

The pattern repeats: the group claims more than is later confirmed, and the confirmed part is still serious. The St. Joseph County case is a reminder that Handala's size claims can be inflated; the Stryker case is a reminder that they can also be close to the truth. For another state-linked campaign against US government bodies this week, see [the China-linked breaches at the CIA, FBI and USDA](/experimental/china-linked-hackers-cia-fbi-usda-breaches/).

## Who is affected and how to check exposure

Three groups face risk from this breach, and they need different actions.

### Jails and sheriff's offices

Any facility that uses Prodigy Solutions for inmate tablets, calls, messaging or hosted banking should assume exposure until the vendor says otherwise. Ask in writing which of your data was hosted on the affected servers, when the vendor detected the incident, and whether any of your accounts, API keys or VPN links to the vendor were used.

### Inmates, families and outside contacts

People who called or messaged someone in an affected jail may have had recordings and transcripts stolen. The two contacts Reuters reached had not been told. Personal content of this kind is useful for extortion, impersonation and scams that quote real conversations.

### People on the warrant list

The warrant spreadsheet contains partial Social Security numbers, dates of birth and addresses for 1,644 people. That is enough to support identity fraud and targeted phishing.

## How to detect a jail vendor compromise

The sources do not publish indicators of compromise or MITRE ATT&CK mappings for this incident, so defenders must work from behaviour. MITRE ATT&CK is a public catalogue of attacker techniques. As this author's own mapping, not the sources', the reported activity fits Supply Chain Compromise (T1195), Trusted Relationship (T1199) and Data from Information Repositories (T1213).

Signals worth checking now:

- **Tablet and kiosk broadcast logs.** Look for facility-wide or multi-facility messages sent outside normal staff hours, from vendor accounts, or from accounts not tied to a named officer.
- **Vendor remote access.** Review VPN, remote desktop and jump-host logs for vendor connections between October and December 2026, especially from new IP ranges or at unusual times.
- **Bulk exports.** Search call recording, messaging and records systems for large downloads or archive creation, since Handala held at least 130 GB.
- **Identity logs.** If you use Microsoft Entra ID or Intune, review admin role changes and device wipe commands. Newsweek reports these were the tools abused in the Stryker attack.
- **Outbound data volume.** Check firewall and proxy logs for large uploads to cloud storage or unknown hosts.

## What jails and vendors should do now

1. **Get a written statement from each vendor.** Ask Prodigy Solutions and any other hosted jail platform whether your data or accounts were in scope.
2. **Rotate shared secrets.** Change passwords, API keys and VPN credentials shared with vendors, and remove vendor accounts that are not needed.
3. **Lock down tablet messaging.** Limit who can send broadcast messages to inmate devices, require named accounts, and alert on every broadcast.
4. **Prepare a bomb threat playbook for digital threats.** Staff need a fast way to judge a message shown on a screen without evacuating or locking down on every hoax, while still following safety procedure.
5. **Notify affected people.** Warn inmates' families and contacts that their calls and messages may be in criminal hands, and offer identity protection to people on the warrant list.
6. **Use phishing-resistant MFA for admins.** Hardware keys or passkeys for vendor and county administrators close off the route Newsweek describes in the Stryker attack.
7. **Report to the FBI and CISA.** Share logs and any Handala contact so investigators can link cases across counties.

## Open questions

Several important facts are missing, and some sources disagree.

- **How many jails?** Reuters could not determine how many jails' data was stolen or how much data the group holds.
- **Was Prodigy breached?** The vendor will not confirm, but it warned customers of an incident and its servers went offline, according to Tech Friends.
- **Who is the third company?** Handala says three vendors were compromised; only two are named.
- **How did the attackers get in?** No source describes the initial access method for this incident.
- **Jails or prisons?** Handala said prisons; Reuters says the evidence points to county jails.
- **Is the FBI investigating?** Local officials say yes; the FBI declined to comment.

## The bottom line

The Handala hackers did not need to break into a single jail. By reaching the vendors that run inmate tablets and records, an Iran-linked persona stole intimate calls and messages and put a bomb threat in front of inmates in three states. Every county that relies on a hosted jail platform should treat its vendor's security as its own and ask the hard questions this week.

## Sources

- [Reuters via The Star: Iran-linked hackers steal US inmate data, send bomb threats to jails (4 December 2026)](https://www.thestar.com.my/news/world/2026/12/04/exclusive-iran-linked-hackers-steal-us-inmate-data-send-bomb-threats-to-jails)
- [Newsweek via Yahoo News: US prisoners have photos, messages stolen in Iran-linked hack (4 December 2026)](https://www.yahoo.com/news/us/articles/us-prisoners-photos-messages-stolen-120820876.html)
- [EM360Tech: Iran hackers expose inmate data in US jail cyberattack (4 December 2026)](https://em360tech.com/tech-articles/us-jail-cyberattack-iran-linked-hackers-expose-inmate-data)
- [TechCrunch: Iranian hackers claim breach of FBI director Kash Patel's personal email account (27 March 2026)](https://techcrunch.com/?p=3106985)
- [Wikipedia: Handala Hack Team](https://en.wikipedia.org/wiki/Handala_Hack_Team)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
