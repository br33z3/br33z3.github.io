---
title: "AGCO Cyberattack: PTx Plants Down, 22 Days to Disclose"
short_title: "AGCO Cyberattack"
description: "AGCO cyberattack explained: an intruder reached PTx precision farming systems on 15 November, knocked facilities offline and will hit Q4 2026 results."
date: 2026-12-10
order: 355
image: /assets/images/experimental/agco-cyberattack-ptx-precision-agriculture.png
image_alt: "AGCO cyberattack summary card about the PTx precision agriculture unit going offline"
tags: [AGCO cyberattack, PTx, precision agriculture, SEC 8-K, manufacturing, food and agriculture, incident response]
tldr:
  - "AGCO, the maker of Fendt, Massey Ferguson and Valtra machinery, told the SEC on 7 December 2026 that a third party accessed business and manufacturing systems of PTx, its precision agriculture unit."
  - "AGCO detected the access on 15 November 2026. Certain PTx facilities are still temporarily unavailable and some PTx orders cannot be fulfilled, with no restoration date given."
  - "AGCO says the incident is reasonably likely to materially affect its Q4 and full-year 2026 results, but believes it is contained within PTx and has found no affected personal data so far."
  - "No group had claimed the attack as of 8 December, and AGCO has not said how the attackers got in or whether ransomware was involved. It is AGCO's second disruptive cyber incident since 2022."
faq:
  - q: "What happened in the AGCO cyberattack?"
    a: "On 15 November 2026 AGCO detected unauthorized third-party access to certain business and manufacturing systems of PTx, its precision agriculture technology business. Some PTx facilities went offline and some customer orders are delayed, according to AGCO's Form 8-K filed on 7 December 2026."
  - q: "What is AGCO PTx?"
    a: "PTx is AGCO's precision agriculture brand. Its own website says it brings together PTx Trimble and Precision Planting, and it sells retrofit guidance, steering, planter, sprayer and tillage products plus platforms such as Precision-IQ, OutRun, 20|20 and FarmENGAGE."
  - q: "Was the AGCO cyberattack ransomware?"
    a: "AGCO has not said. Its filing does not describe the type of attack, and both BleepingComputer and The Record reported that no group had claimed responsibility as of 8 December 2026."
  - q: "Was customer or dealer data stolen in the AGCO PTx breach?"
    a: "AGCO says it has not identified any affected personal data of employees, dealers or customers so far, and that it will notify individuals and regulators if that changes. The investigation is ongoing."
  - q: "Are PTx and Precision Planting products in the field safe to use?"
    a: "AGCO says it has no evidence that the quality or safety of PTx products already in the market has been affected. The disruption it describes is to manufacturing and order fulfilment."
  - q: "When will AGCO PTx operations be restored?"
    a: "AGCO has not given a timeline. Its 8-K says the timing of recovery is not yet known, and The Record reported that AGCO is unsure when the platform will be restored."
  - q: "Why did AGCO file an 8-K about the cyberattack?"
    a: "Since late 2023, SEC rules require listed US companies to file a Form 8-K under Item 1.05 within four business days of deciding a cybersecurity incident is material. AGCO decided this one is reasonably likely to have a material impact on its 2026 results."
  - q: "Has AGCO been hacked before?"
    a: "Yes. In May 2022 AGCO reported a ransomware attack that affected some of its production facilities, as reported by The Record. BleepingComputer says that attack was later claimed by the BlackBasta group."
---

For more than three weeks, part of one of the world's biggest farm equipment makers has been running without some of its own factories, and the public only found out on 7 December 2026. That day AGCO told the US Securities and Exchange Commission that an intruder had reached the systems of PTx, the business behind its GPS steering, planting and spraying technology.

In short: the AGCO cyberattack is an intrusion that AGCO detected on 15 November 2026 in "certain business and manufacturing systems" of PTx, its precision agriculture unit. AGCO, the Duluth, Georgia company behind Fendt, Massey Ferguson and Valtra, says some PTx facilities are still temporarily unavailable, some orders cannot be fulfilled, and its fourth-quarter and full-year 2026 results will likely take a material hit. Nobody has claimed the attack, and AGCO has not said how it happened.

The story first became public through AGCO's Form 8-K, signed on 7 December 2026, and was first covered by BleepingComputer, The Record and ISSSource on 8 December. This article covers what the filing says, what it leaves out, who is affected, how it compares with AGCO's 2022 ransomware attack and earlier attacks on agriculture, and what defenders in manufacturing should take from it.

* TOC
{:toc}

## What is the AGCO cyberattack?

The AGCO cyberattack is a security incident in PTx, the precision agriculture technology business of AGCO Corporation, disclosed in a Form 8-K under Item 1.05, the SEC's item for material cybersecurity incidents. It is the only item in the filing.

According to the 8-K, AGCO detected unauthorized access by a third party to certain PTx business and manufacturing systems on 15 November 2026. The company activated its incident response and business continuity protocols, brought in outside advisors, and notified law enforcement and its insurance carriers.

The disruption that followed is the core of the disclosure. The filing says operations at certain PTx facilities are temporarily unavailable and that AGCO's ability to fulfil certain PTx orders is impacted. BleepingComputer and teiss both note that the disruption came from the response itself: the protocols AGCO activated caused service interruptions that left some facilities unavailable.

<figure>
  <img src="/assets/images/experimental/agco-cyberattack-ptx-precision-agriculture-key-numbers.svg" alt="Four headline figures from the AGCO PTx incident: 22 days, Q4, zero claims, 30 countries." width="1200" height="675" loading="lazy">
  <figcaption>Twenty-two days passed between detection and the SEC filing, and nobody has claimed the attack. Data: AGCO Form 8-K, BleepingComputer, The Record.</figcaption>
</figure>

## What is AGCO PTx?

PTx is AGCO's precision agriculture brand. The PTx website describes it as a brand that brings together PTx Trimble and Precision Planting, and it sells products that are retrofitted onto existing machines: guidance, automated steering, planter, sprayer and tillage equipment.

Precision agriculture is the use of GPS, sensors and software to steer machines and apply seed, fertilizer and chemicals field by field instead of uniformly. PTx sells the hardware for that and the software platforms around it, including Precision-IQ, OutRun, 20\|20 and FarmENGAGE, according to its site.

The Record describes PTx as AGCO's flagship smart farming and autonomous system, fitted to planters, air seeders, drills, sprayers, fertilizer applicators and harvesters. That breadth is why a shutdown matters: PTx products ride on machines from many brands, not only AGCO's own.

### How big is AGCO?

BleepingComputer and teiss put AGCO at more than 10 billion dollars in annual revenue, about 22,000 employees in 30 countries, and sales in 140 countries. The Record reports that AGCO posted 2.3 billion dollars in net sales for its last quarter. Its main brands are Fendt, Massey Ferguson, Valtra and PTx.

## Timeline: from 15 November to the 8-K

The gap between detection and disclosure is the first thing most readers ask about. Here is what the sources establish.

| Date | Event | Source |
|---|---|---|
| 15 Nov 2026 | AGCO detects third-party access to PTx business and manufacturing systems | AGCO 8-K |
| After 15 Nov | Incident response and business continuity protocols activated; some PTx facilities become unavailable | AGCO 8-K, BleepingComputer |
| 6 Dec 2026 | Date of report on the 8-K cover page | AGCO 8-K |
| 7 Dec 2026 | 8-K signed by CFO Indira Agarwal and filed | AGCO 8-K, The Record |
| 8 Dec 2026 | First press coverage; no group has claimed the attack | BleepingComputer, The Record, ISSSource |

<figure>
  <img src="/assets/images/experimental/agco-cyberattack-ptx-precision-agriculture-timeline.svg" alt="Timeline of AGCO cyber incidents from the May 2022 ransomware attack to the December 2026 PTx filing." width="1200" height="675" loading="lazy">
  <figcaption>The PTx breach is AGCO's second disruptive cyber incident in four and a half years. Data: The Record, SEC, AGCO Form 8-K.</figcaption>
</figure>

### Why did AGCO wait 22 days?

It may not have waited in the legal sense. The SEC's rules, adopted in July 2023, require a company to file an Item 1.05 8-K within four business days of determining that an incident is material, not four days after detection. The clock starts at the materiality decision.

AGCO's 8-K gives 6 December as the date of report, and the filing says the materiality conclusion was based on information available at the time of filing. A plausible reading is that the scale of lost PTx output only became clear after weeks of disruption. AGCO has not explained its decision timeline, so that remains an inference.

## How did the attack unfold?

AGCO has disclosed effects, not methods. The filing does not name an initial access vector, a malware family, a threat actor or a ransom demand. What it does describe is a chain of business consequences.

<figure>
  <img src="/assets/images/experimental/agco-cyberattack-ptx-precision-agriculture-impact-chain.svg" alt="Five-step chain from third-party access to PTx systems through offline facilities to material financial impact." width="1200" height="675" loading="lazy">
  <figcaption>The 8-K describes consequences in order, from unauthorized access to a material hit on 2026 results. Data: AGCO Form 8-K.</figcaption>
</figure>

### What AGCO says is affected

- **Systems:** certain PTx business and manufacturing systems.
- **Facilities:** operations at certain PTx sites are temporarily unavailable. No source names or locates them.
- **Orders:** AGCO's ability to fulfil certain PTx customer orders is impacted.
- **Scope:** AGCO believes the threat is contained within PTx and has found no evidence of a broader compromise of its corporate environment.

### What AGCO says is not affected

- **Products in the field:** AGCO says it has no evidence that the quality or safety of PTx products already in the market has been affected.
- **Personal data:** according to BleepingComputer and teiss, AGCO has not identified any affected personal data of employees, dealers or customers, and will notify individuals and regulators if that changes.
- **Long-term finances:** the 8-K says AGCO does not expect a material impact on its long-term financial condition.

## Was it ransomware?

Nobody has said so. Ransomware is malware that encrypts systems and demands payment, often paired with data theft and a threat to leak. Taking manufacturing systems offline for weeks is consistent with a ransomware response, but it is also what a company does after any serious intrusion into operational networks.

ISSSource points out that AGCO did not say who the threat actor was, how access was gained, whether ransomware was used or what was stolen. The Record reported on 8 December that no group had claimed the attack and that AGCO did not respond to requests for comment. Until AGCO or a claiming group says more, calling this a ransomware attack is speculation.

## What does it cost AGCO?

The 8-K uses the SEC's own language: the incident is "reasonably likely to have a material impact" on results for the fourth quarter and full year 2026. AGCO ties that impact to delayed PTx customer orders and gives no dollar figure.

The company also says it expects to recover a meaningful portion of the affected PTx revenue as operations ramp up and backlogs are cleared. That matters for reading the number when it arrives: some of the Q4 loss is deferred revenue, not revenue gone for good. AGCO also states the incident does not change its long-term technology strategy or its commitment to growing precision agriculture.

## Who is affected and how to check exposure

The groups with a direct stake are clear even though AGCO has published no customer-facing notice.

| Group | Likely impact | What to check |
|---|---|---|
| Farmers waiting on PTx orders | Delayed deliveries, possibly into planting season | Order status with the dealer; plan alternatives for installation and calibration |
| AGCO and PTx dealers | Backlogs, customer questions | Official AGCO channels only; treat unsolicited 'order update' emails as possible phishing |
| Suppliers connected to PTx | Possible trust or access changes | Review VPN, portal and file-share links to AGCO; rotate shared credentials |
| Investors | Material Q4 and 2026 impact | AGCO's Q4 earnings and any amended 8-K |

### Watch for outage-themed phishing

High-profile outages are reliable lures. Criminals send fake order updates, invoice changes and 'reset your dealer portal password' emails that borrow the victim's name. Dealers and suppliers should confirm any change in payment details or ordering systems by phone, using a number they already have.

## How does it compare with earlier attacks on agriculture?

AGCO has been here before, and so has the wider food and agriculture sector.

| Incident | Date | What happened | Production impact |
|---|---|---|---|
| AGCO ransomware | May 2022 | Ransomware affected some AGCO production facilities; BleepingComputer says BlackBasta later claimed it | Operations expected to be affected for several days or longer |
| Grain cooperatives (FBI PIN 20220420-001) | Sep to Oct 2021 | Six grain cooperatives hit by Conti, BlackMatter, Suncrypt, Sodinokibi and BlackByte | Some halted production completely |
| Multi-state grain company (FBI PIN) | Mar 2022 | LockBit 2.0 ransomware during spring planting | Seed, fertilizer and logistics services at risk |
| AGCO PTx | Nov to Dec 2026 | Third-party access to PTx business and manufacturing systems | Certain facilities unavailable for weeks; orders delayed |

### The 2022 AGCO attack

The Record reported on 6 May 2022 that AGCO had told shareholders a ransomware attack that week affected some of its production facilities. AGCO expected business operations to be adversely affected for several days and potentially longer, and declined to answer further questions at the time.

### What the FBI warned about timing

In an April 2022 Private Industry Notification, the FBI warned that ransomware actors may be more likely to hit agricultural cooperatives during planting and harvest seasons, when a delay is most costly. It listed the initial access vectors it had seen: known but unpatched vulnerabilities, abuse of shared network resources, and compromised managed service providers.

PTx is a manufacturer, not a cooperative, but the logic carries over. Precision hardware that misses the window before spring planting has to be installed and calibrated later, and every week of downtime pushes deliveries closer to the season.

### The pattern across sectors

AGCO is one of several large companies forced offline in recent weeks. The Record links the case to a run of shutdowns at insurers, banks and ports. We covered two of them in detail: the [Munich Re cyberattack that took all internet-facing systems offline](/experimental/munich-re-cyberattack-internet-systems-offline/) and the [LG Energy Solution attack that shut down global IT](/experimental/lg-energy-solution-cyberattack-global-it-shutdown/). The common thread is that the containment decision, not the intruder, often causes most of the visible outage.

## How do you detect an intrusion like this?

AGCO and the reporting outlets have published no indicators of compromise and no MITRE ATT&CK techniques for this incident, so there is nothing specific to hunt for yet. Defenders in manufacturing can still watch the places where business-side intrusions usually cross into production.

### Log sources to prioritise

1. **Remote access logs:** VPN, remote desktop gateways and vendor access portals, looking for new source countries, off-hours logins and accounts used from two places at once.
2. **Identity provider and Active Directory logs:** new privileged group memberships, service accounts logging in interactively, and bursts of failed logins.
3. **Boundary between IT and manufacturing networks:** any new flows from office networks into plant systems, especially remote management protocols.
4. **Managed service provider activity:** remote monitoring and management tools running outside agreed windows. The FBI listed compromised managed services as a recurring way into agriculture firms.
5. **Backup systems:** deletion of snapshots or changes to backup jobs, which often precede ransomware deployment.

### Behaviours worth an alert

- Mass file renames or high write rates on file servers.
- Remote management tools installed on hosts that never had them.
- Large outbound transfers to cloud storage or unfamiliar hosts in the days before an outage.

For a broader view of how intrusions move from IT into plant networks, see our write-up on [TURNTAG, the ICS malware that hit Rockwell PLCs](/experimental/turntag-ics-malware-dragos-struvite-rockwell-plcs/).

## What should manufacturers do now?

These steps are ordered by how much risk they remove for the least effort. They are general practice, not lessons AGCO has published.

1. **Patch internet-facing systems first.** The FBI's 2022 notice names known, unpatched vulnerabilities as a leading way into agriculture companies.
2. **Put phishing-resistant MFA on every remote access path,** including vendor and managed service accounts.
3. **Separate business IT from manufacturing networks** so that an intruder in one cannot reach the other without crossing a monitored boundary.
4. **Keep offline, tested backups** of manufacturing execution and order systems, and practise restoring them.
5. **Write a plan for running orders without IT,** including manual fulfilment and customer communication. AGCO's disruption came largely from containment, which every incident response plan should expect.
6. **Decide materiality criteria in advance** if you are an SEC registrant, so the four-business-day clock does not start in the middle of a crisis.

## Open questions

The 8-K and the coverage leave several things unanswered:

- **How did the attackers get in?** AGCO will not speculate on the access method.
- **Was data taken?** No personal data has been identified so far, but the investigation is ongoing and the 8-K's forward-looking statements mention a possible release of data.
- **Is it ransomware?** No claim and no ransom demand have been reported.
- **Which facilities, and where?** None of the sources names a PTx site.
- **How much revenue?** AGCO has given no figure. The Q4 report is the next likely place for one.
- **When does PTx come back?** No timeline has been given.

## The bottom line

The AGCO cyberattack shows how a contained intrusion can still become a material event: AGCO says the attacker stayed inside PTx, yet some PTx factories have been unavailable for weeks and the hit will show in 2026 results. The disclosure tells us the cost, not the cause. Until AGCO says how the attackers got in, the safest lesson for other manufacturers is to plan for weeks of running without the systems they would have to shut down.

## Sources

- [AGCO Corporation, Form 8-K, Item 1.05 (SEC EDGAR)](https://www.sec.gov/Archives/edgar/data/0000880266/000110465926135257/agco-20261206x8k.htm)
- [BleepingComputer: AGCO cyberattack disrupts manufacturing, delays customer orders](https://www.bleepingcomputer.com/news/security/agco-cyberattack-disrupts-manufacturing-delays-customer-orders/)
- [The Record: Farm equipment giant AGCO reports business and manufacturing disruption after cyberattack](https://therecord.media/agco-agriculture-company-ptx-hacked)
- [teiss: AGCO cyberattack disrupts PTx manufacturing and delays customer orders](https://www.teiss.co.uk/news/agco-cyberattack-disrupts-ptx-manufacturing-and-delays-customer-orders-18608)
- [ISSSource: Attack shuts down precision agriculture technology maker](https://www.isssource.com/attack-shuts-down-precision-agriculture-technology-maker/)
- [PTx official website](https://www.ptxag.com/)
- [The Record: AGCO ransomware attack, May 2022](https://therecord.media/agco-ransomware-attack-agricultural-sector)
- [SEC press release 2023-139: cybersecurity disclosure rules](https://www.sec.gov/newsroom/press-releases/2023-139)
- [FBI Private Industry Notification 20220420-001: ransomware attacks on agricultural cooperatives](https://www.ic3.gov/Media/News/2022/220420-2.pdf)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
