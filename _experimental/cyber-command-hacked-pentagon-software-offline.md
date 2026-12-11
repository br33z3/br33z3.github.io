---
title: "Cyber Command Hacked: Pentagon Takes Dev Work Offline"
short_title: "Cyber Command Hacked"
description: "US Cyber Command was hacked: a foreign adversary accessed two internal networks, NBC reports, as the Pentagon took software development offline. What we know."
date: 2026-12-11
order: 373
image: /assets/images/experimental/cyber-command-hacked-pentagon-software-offline.png
image_alt: "Summary card for the report that US Cyber Command was hacked and Pentagon software work taken offline"
tags: [Cyber Command hacked, US Cyber Command, Pentagon, software supply chain, State Department SHIFTS, government breaches, incident response]
tldr:
  - "NBC News reported on 10 December 2026 that a foreign adversary recently accessed two internal US Cyber Command networks, citing two people familiar with the incident."
  - "In a related campaign, hackers targeted Pentagon software development platforms and a commercial vendor reported tampering with its source code. The Defense Department ordered software development work taken offline, as of 4 December per sources quoted by NBC."
  - "No adversary has been named, and no source says what data, if any, was taken. The Pentagon says the downtime is planned upgrade work and that it remains fully operational."
  - "The report follows NBC's 7 December story that the State Department's SHIFTS embassy payment tool was breached and shut down. Nothing published links the two incidents."
faq:
  - q: "Was US Cyber Command hacked?"
    a: "According to NBC News on 10 December 2026, yes: two people familiar with the incident said a foreign adversary recently accessed two internal Cyber Command networks. Cyber Command declined to comment, and the report has not been confirmed on the record."
  - q: "Who hacked US Cyber Command?"
    a: "Nobody has been named. The NBC report did not identify the foreign adversary, and Newsweek notes it is unclear whether the Cyber Command breach is connected to the China-linked campaign US officials have blamed for earlier federal breaches."
  - q: "Was classified information stolen from Cyber Command?"
    a: "No source says so. The two networks were described as used for internal purposes, and reports say it is unclear whether any classified information was accessed or what data, if any, was obtained."
  - q: "Why did the Pentagon take software development offline?"
    a: "NBC reported that hackers targeted Pentagon software development platforms and that a commercial vendor reported its source code had been tampered with. The department ordered development work isolated until new security requirements are issued. A spokesperson called the downtime planned upgrades."
  - q: "What is US Cyber Command?"
    a: "US Cyber Command, often shortened to CYBERCOM, is the US military command responsible for cyberspace operations, including defending Defense Department networks and conducting military operations online."
  - q: "What is the State Department SHIFTS breach?"
    a: "NBC News reported on 7 December 2026 that SHIFTS, the payment tool US embassies use worldwide for housing, schools, transport and payroll, was breached about two weeks earlier and shut down. The State Department says it patched the vulnerability and set up a workaround."
  - q: "Are the Cyber Command and SHIFTS breaches connected?"
    a: "Nothing published links them. They are reported by the same news organisation in the same week, but no official or source has tied them to one actor or one campaign."
  - q: "What should defense contractors and software vendors do now?"
    a: "Review source repository history for unexpected changes, check build and CI systems for new jobs or secret access, verify release artifacts against signatures, and rotate credentials used by build pipelines. Expect new Pentagon security requirements for software delivery."
---

The US military command that defends Pentagon networks has itself been breached. NBC News reported on 10 December 2026 that a foreign adversary recently accessed two internal US Cyber Command networks, and that in a separate campaign the Pentagon ordered its software development work taken offline after a vendor found its source code had been tampered with.

In short: Cyber Command was hacked, according to two people familiar with the incident who spoke to NBC News, but nobody has named the attacker or said what was taken. The story was first reported on 10 December 2026 at 11:32 a.m. EST by NBC News reporters Gordon Lubold, Courtney Kube and Dan De Luce. The Defense Department has not confirmed the breach and says it remains fully operational.

This article sets out what has been reported, what the software development shutdown means for the defense supply chain, how it fits with the State Department SHIFTS breach and other recent federal incidents, and what defenders should check now.

* TOC
{:toc}

## Was US Cyber Command hacked?

According to NBC News, yes. Its report says Cyber Command was recently hacked by a foreign adversary, citing two people familiar with the incident. The two networks involved were described as used for internal purposes.

US Cyber Command, often called CYBERCOM, is the military command responsible for cyberspace operations, including defending Defense Department networks. That is what makes the report notable: the breach reached the organisation whose job is to stop breaches like it.

Everything about the incident still rests on anonymous sourcing. The NBC story is behind a subscriber paywall, and other outlets, including IBTimes, The New Republic and Newsweek, repeat its account rather than adding independent sources. Treat the details below as reported, not confirmed.

<figure>
  <img src="/assets/images/experimental/cyber-command-hacked-pentagon-software-offline-key-facts.svg" alt="Four key facts from the NBC report on the Cyber Command breach and Pentagon response." width="1200" height="675" loading="lazy">
  <figcaption>The verified facts are few: two networks, two sources, no named attacker, and a 4 December order to isolate development work. Data: NBC News via IBTimes, Newsweek and The New Republic.</figcaption>
</figure>

### When did the story first become public?

NBC News published the report on Thursday 10 December 2026. The New Republic followed at 1:53 p.m. ET the same day, Newsweek (syndicated on Yahoo) at about 1:38 p.m. EST, and IBTimes at 3:47 p.m. EST. A search for earlier coverage of a Cyber Command network breach found none. A Forbes story on the report also reached 96 points and 40 comments on Hacker News within a day.

## What do we know about the Cyber Command breach?

Very little beyond the headline. The reported facts are:

| Question | What the sources say |
|---|---|
| What was accessed? | Two internal Cyber Command networks, used for internal purposes |
| Who did it? | A foreign adversary, not named in the report |
| When? | "Recently"; no date for the intrusion is given |
| What was taken? | Not stated; unclear whether classified data was accessed |
| Official response | Cyber Command declined to comment; a DoD spokesperson says the department is mission-capable |
| Link to other breaches | Not established |

IBTimes adds its own framing that the breach reached the command responsible for defending the Pentagon's classified and unclassified networks. Neither NBC's visible text nor the other outlets go that far about the networks themselves, so this describes Cyber Command's role, not the reach of the intrusion.

### What did the Pentagon say?

Cyber Command declined to comment, according to IBTimes, and referred questions onward until they reached the Pentagon. A Defense Department spokesperson, quoted by IBTimes, Newsweek and The New Republic, described the temporary downtime as planned upgrades to modernise and strengthen some unclassified networks. The spokesperson said there was no impact on critical mission capabilities or classified communications, and that the department remains "mission-capable and fully operational".

That account sits uneasily with NBC's sources, who describe an order to take development work offline after a campaign was detected. Both can be partly true: a security-driven isolation can also be called an upgrade. But the sources and the department describe the same downtime in different terms.

## Why did the Pentagon take software development offline?

This is the more concrete part of the report, and potentially the larger story for the defense industry.

According to NBC, as relayed by IBTimes and Newsweek, hackers targeted multiple Pentagon software development platforms, the systems used to build, test and deploy software. The department found the activity during a scan of its cyber defenses. Separately, a commercial software vendor told the department that someone had tampered with its source code.

The Defense Department then ordered software development work across the agency taken offline and kept isolated until new security requirements are issued. A former US official and a cybersecurity expert quoted by NBC put the date at 4 December, according to IBTimes; The New Republic says the order came on a Friday, which matches 4 December 2026.

<figure>
  <img src="/assets/images/experimental/cyber-command-hacked-pentagon-software-offline-supply-chain.svg" alt="Concept diagram showing how tampered vendor code could move through Pentagon build and deploy pipelines." width="1200" height="675" loading="lazy">
  <figcaption>Tampered vendor code is dangerous because the build and deploy pipeline carries it into production; isolating development stops that path while code is reviewed. Concept diagram, data: NBC News via Newsweek and IBTimes.</figcaption>
</figure>

### What is a software supply chain attack?

A software supply chain attack is an intrusion that compromises software before it reaches its users, for example by altering a vendor's source code or a build system, so the victim installs the attacker's changes as a trusted update. MITRE ATT&CK tracks this as T1195, Supply Chain Compromise. That mapping is ours; none of the reports publish ATT&CK techniques for this campaign.

IBTimes says it is unclear whether the campaign caused damage or whether altered code reached software the Pentagon actually uses. The targeted platforms and the vendor have not been named.

### Is this the same incident as the Cyber Command breach?

Not necessarily. Newsweek says it is unclear whether the Cyber Command breach, the software platform campaign and the Air Force Platform One restrictions are connected or involve the same actors. The New Republic's account appears to merge the scan and the vendor alert into the discovery of the Cyber Command breach; IBTimes and Newsweek keep them separate. This article follows the more careful version.

## How does this fit with the other federal breaches?

The Cyber Command report lands in a run of US government incidents. NBC itself framed it as the latest in a series of breaches at federal agencies in recent weeks.

<figure>
  <img src="/assets/images/experimental/cyber-command-hacked-pentagon-software-offline-timeline.svg" alt="Timeline of the SHIFTS breach, the Pentagon development shutdown and the Cyber Command report." width="1200" height="675" loading="lazy">
  <figcaption>Three reported incidents in about three weeks, none publicly tied to one actor. Data: NBC News, IBTimes, TNW.</figcaption>
</figure>

### The State Department SHIFTS breach

NBC News reported on Monday 7 December 2026, in a story by Abigail Williams, that the State Department's payment tool had been breached about two weeks earlier, citing two people familiar with the incident. TNW identifies the tool as SHIFTS and says it is the system embassies worldwide use to pay for diplomats' housing, schools, transport and payroll. Citing NBC, TNW adds that it also handles payments for CIA, FBI and Defense Department personnel abroad.

A State Department official said the department identified the breach quickly and took steps to protect sensitive information, including patching the vulnerability, according to TNW and Yahoo. The department is looking for other weaknesses and has set up a workaround so payments continue. TNW says nobody yet knows who carried out the attack or whether any money was diverted, and nothing so far ties SHIFTS to the wider China-linked campaign.

### The earlier China-linked breaches

Newsweek relays a New York Times report that China-linked hackers were likely behind recent breaches involving the FBI, CIA, Air Force and other agencies, citing a person familiar with the matter and a Western government official. Those intrusions reportedly hit an unclassified system shared by the CIA and the Office of the Director of National Intelligence, the FBI's National Crime Information Center and a Department of Agriculture payments system. We covered that report in detail in [China-linked hackers blamed for the CIA, FBI and USDA breaches](/experimental/china-linked-hackers-cia-fbi-usda-breaches/), and the AI tooling allegedly used in [our explainer on whether the ARTEX AI tool was behind the CIA breach](/experimental/cia-breach-artex-ai-tool-us-intelligence/).

NBC did not attribute the Cyber Command or Pentagon incidents to China-linked hackers, according to IBTimes.

### The Air Force platforms

Newsweek, relaying Reuters, reports that the Air Force restricted access to Platform One, its software delivery platform, after the AI company American Intelligence found Chinese-made code in some of its programs and disclosed it around November. Reuters could not confirm that the restriction was tied to that finding. Newsweek notes this followed the lockdown of Cloud One, the Air Force cloud that hosts Platform One, after a breach we covered in [the Air Force Cloud One control plane breach](/experimental/air-force-cloud-one-breach-control-plane/).

## How does it compare with earlier incidents?

| Incident | First reported | What was hit | Attribution in sources | Status |
|---|---|---|---|---|
| Cyber Command networks | 10 Dec 2026, NBC | Two internal networks | None | Unconfirmed by DoD |
| Pentagon dev platforms | 10 Dec 2026, NBC | Build and deploy platforms, one vendor's source code | None | Dev work isolated since 4 Dec |
| State Department SHIFTS | 7 Dec 2026, NBC | Embassy payment tool | None | Offline, workaround in place |
| CIA, FBI NCIC, USDA | Earlier, NYT via Newsweek | Unclassified intelligence, law enforcement and payment systems | China-linked, "likely" | Under investigation |
| Air Force Platform One | Reuters via Newsweek | Software delivery platform | Chinese-made code found; link to restriction unconfirmed | Access restricted |

The pattern is clear even without attribution: attackers are reaching shared platforms, payment pipelines and software delivery systems, not single endpoints. A breach of one build platform or payment tool affects every agency that depends on it.

## Who is affected, and how can you check exposure?

Directly, the Defense Department and its personnel. Indirectly, three groups should pay attention:

- **Software vendors supplying the Pentagon.** One vendor has already reported source-code tampering. Every vendor whose code flows into DoD build platforms should assume it will be asked for evidence that its repositories and releases are clean.
- **Developers working on DoD programs.** Development work has been isolated with no published timetable for the new requirements, according to IBTimes.
- **Staff paid through SHIFTS.** Diplomats and other personnel abroad depend on the workaround while SHIFTS is down.

To check your own exposure as a vendor, compare what is in your repositories with what you reviewed and released. Look for commits by unexpected accounts or at unusual times, changes to build scripts and dependency files, and release artifacts whose hashes do not match what your pipeline produced.

## How do you detect a software supply chain intrusion?

None of the reports publish indicators of compromise for these incidents. The detection guidance below is general practice for the attack surface described, not drawn from the incident.

<figure>
  <img src="/assets/images/experimental/cyber-command-hacked-pentagon-software-offline-defender-checks.svg" alt="Four places defenders should check first for signs of a software supply chain intrusion." width="1200" height="675" loading="lazy">
  <figcaption>Identity, repository, CI and artifact logs are where a tampered build leaves traces. Checklist based on the reported attack surface.</figcaption>
</figure>

### Log sources to review

- **Identity provider logs:** new personal access tokens, OAuth app grants, service account logins from new locations, and admin role changes on source control and CI accounts.
- **Source control audit logs:** force pushes, branch protection changes, deleted or rewritten history, and commits merged without review.
- **CI/CD logs:** a CI/CD pipeline is the automated system that builds, tests and ships code. Look for new pipeline definitions, jobs run on unusual runners, and jobs that read secrets they did not need before.
- **Artifact and package registries:** uploads outside normal release windows and artifacts without matching signatures or provenance.

### Behaviours that should trigger an investigation

- Build outputs that differ when rebuilt from the same source.
- Outbound connections from build runners to destinations not in the allowlist.
- Credentials used by pipelines appearing from interactive sessions.

Our earlier piece on [GitHub attack paths from a dev branch to Tier Zero](/experimental/github-attack-paths-oidc-entra-tier-zero/) walks through how a small foothold in a repository can reach production systems.

## What should defenders do now?

1. **Rotate pipeline credentials.** Replace tokens and keys used by build and deploy systems, starting with those that can publish releases.
2. **Freeze and verify releases.** Hold unsigned or unverified releases, and rebuild critical artifacts from reviewed source to confirm the hashes match.
3. **Enforce review and branch protection.** Require signed commits and at least one reviewer for protected branches, and alert on any change to those rules.
4. **Isolate build systems.** Restrict build runners' network egress and keep them separate from general corporate networks, as the Pentagon has now done for its own development work.
5. **Keep a software bill of materials.** An SBOM is a list of every component in a piece of software; it lets you answer quickly whether a tampered component is in your product.
6. **Prepare for new requirements.** DoD suppliers should expect new security requirements for software delivery and gather evidence of repository and pipeline controls now.
7. **Check payment change controls.** For organisations running payment systems, as SHIFTS shows, require out-of-band verification for changes to payee or bank details.

## What is still unknown?

- **Who the adversary is.** No source names it, and no official has linked the Cyber Command breach to the China-linked campaign.
- **When the intrusion happened and how it started.** Reports say only "recently".
- **What was taken.** No source says whether data left the networks or whether anything classified was touched.
- **Which vendor and platforms.** Neither has been named, and it is unclear whether tampered code reached deployed software.
- **Whether the incidents are connected.** Newsweek says this is unclear; The New Republic's account blends the discovery details, and IBTimes and Newsweek separate them.
- **Why the Pentagon calls it planned.** The spokesperson's "planned upgrades" framing and NBC's sources' account of a security-driven shutdown have not been reconciled.

## The bottom line

US Cyber Command was hacked, according to two people who spoke to NBC News, but the attacker, the timing and the impact are all still unknown. The more actionable news is the software supply chain campaign: a vendor reported tampered source code and the Pentagon isolated its development work. Anyone who builds software for the Defense Department should verify their repositories and pipelines now, before they are asked to.

## Sources

- [NBC News: New cyber incidents targeted Defense Department systems, sources say (10 December 2026)](https://www.nbcnews.com/politics/national-security/new-cyber-incidents-targeted-defense-department-systems-sources-say-rcna613881)
- [NBC News: State Department payment tool shuts down after hack, sources say (7 December 2026)](https://www.nbcnews.com/politics/national-security/state-department-payment-tool-shuts-hack-sources-say-rcna613305)
- [IBTimes: The U.S. Cyber Command is responsible for defending the Pentagon. It reportedly got hacked (10 December 2026)](https://www.ibtimes.com/foreign-adversary-breached-us-cyber-command-networks-3810752)
- [The New Republic: Pete Hegseth's Defense Department hacked by foreign adversaries (10 December 2026)](https://newrepublic.com/post/218871/hegseth-defense-department-cyber-command-hacked-foreign-adversaries)
- [Newsweek: US Cyber Command hacked, Air Force discovers Chinese code in platform](https://www.newsweek.com/cyber-command-hack-cyberattack-ai-military-pentagon-hegseth-12813537)
- [Yahoo News (Newsweek): U.S. Cyber Command hacked by foreign adversary (10 December 2026)](https://www.yahoo.com/news/us/articles/u-cyber-command-hacked-foreign-183800289.html)
- [TNW: State Department hack takes embassy payment system SHIFTS offline (8 December 2026)](https://thenextweb.com/news/state-department-shifts-payment-system-hack)
- [Yahoo News: Hackers breach State Department embassy payment system (8 December 2026)](https://www.yahoo.com/news/us/articles/hackers-breach-state-department-embassy-155600675.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
