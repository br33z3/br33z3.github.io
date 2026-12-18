---
title: "Unemployment Cyberattack: Social Security Cuts Off States"
short_title: "SSA Cuts Off States"
description: "Social Security cut its links to state unemployment systems after the unemployment cyberattack wave. Connecticut now says 66,399 filers were exposed."
date: 2026-12-18
order: 501
image: /assets/images/experimental/social-security-unemployment-cyberattack-cutoff.png
image_alt: "Summary card for the Social Security cutoff during the unemployment cyberattack wave"
tags: [unemployment cyberattack, Social Security Administration, state unemployment systems, Connecticut ReEmployCT, NSPM-19, public sector security, incident response]
tldr:
  - "The Social Security Administration (SSA) temporarily suspended its connections to state unemployment insurance systems, telling the AP on Saturday 12 December 2026 that it wanted no cyber incident to spread beyond where it started. The links were still down on Monday 14 December."
  - "States use SSA data to verify the identity of people filing claims, so the cutoff mostly slows new claims. Continuing claims are less affected, according to a former Labor Department official."
  - "Since the first wave was reported, Connecticut, Mississippi and Maine took their portals offline. Connecticut says data and banking information of 66,399 past and present filers was exposed, and Kansas says its investigation confirmed AI was used."
  - "No attacker has been named. The Labor Department's Inspector General is leading a criminal investigation, and a White House memorandum signed on 11 December orders federal agencies to inventory internet-facing systems within 30 days."
faq:
  - q: "Why did Social Security cut off state unemployment systems?"
    a: "The SSA says it took preventative action to protect Americans' data and its own systems, suspending connections with state unemployment insurance systems so that no cyber incident could spread beyond where it began. It announced this on 12 December 2026."
  - q: "Will the Social Security cutoff delay my unemployment benefits?"
    a: "It mainly affects new claims, because states use SSA data to verify new applicants. Michele Evermore of the National Employment Law Project said it is less likely to affect payments on continuing claims, though a long outage could affect more people."
  - q: "When will Social Security restore the state connections?"
    a: "The SSA has not given a date. It says it is working with federal partners to restore connections for state systems that were not affected or have been confirmed secure, and it has not published the criteria it uses."
  - q: "Which states have unemployment systems down?"
    a: "As of 17 December 2026, CNBC listed Connecticut, Kansas, Maine, Maryland, Mississippi, Missouri and Texas as having limited online access. Ten more states had seen suspicious activity but stayed online."
  - q: "How many people were affected by the Connecticut unemployment breach?"
    a: "The Connecticut Department of Labor says personal data and banking information of 66,399 past and present filers, about 3 percent, was exposed. It plans to relaunch ReEmployCT around 22 December and will require every user to change their password."
  - q: "Were the unemployment cyberattacks done with AI?"
    a: "Kansas said on 15 December that its investigation confirmed artificial intelligence had been used to gain unauthorised access. Maryland's governor also says the attacks appear AI-driven, but an MS-ISAC brief dated 10 December said many affected states had not confirmed AI involvement."
  - q: "What is NSPM-19?"
    a: "NSPM-19 is a presidential memorandum signed on 11 December 2026 titled Strengthening American Cybersecurity in the Era of Super Intelligence. It orders federal civilian agencies to inventory internet-facing systems within 30 days and reviews whether some federal grants should require minimum security practices."
  - q: "How do I file for unemployment if my state website is down?"
    a: "Affected states are taking claims by phone, and several say you can file missed weeks retroactively once systems return. Use only the phone numbers on your state's official labor department website and ignore unsolicited calls or texts about your claim."
---

The Social Security Administration has pulled the plug on its own connections to state unemployment systems, a step that shows how seriously Washington now takes the unemployment cyberattack wave. A week after the first outages, the SSA told the Associated Press on Saturday 12 December 2026 that it had temporarily suspended those links so that no cyber incident could spread beyond where it started.

In short: the SSA cut the data feeds that states use to check a claimant's identity against federal records, which mostly slows new unemployment claims. This is a new development in a story first reported on 9 December 2026 by The Washington Post and Reuters, and covered here in [our first article on the 17-state unemployment cyberattack](/experimental/unemployment-cyberattack-17-states-ai-attacks/). Since then, Connecticut has confirmed that 66,399 filers had data exposed and Kansas says its investigation confirmed AI was used.

This article covers the SSA cutoff, what changed in each state during the second week, the federal response, and what claimants and state IT teams should do now.

* TOC
{:toc}

## Why did Social Security cut off state unemployment systems?

The SSA says it acted to protect its own data. An SSA spokesperson told the AP by email that, to safeguard Americans' data and agency systems, it was "temporarily suspending connections" with state unemployment insurance (UI) systems so that no cyber incident could penetrate beyond its origination.

The agency holds records on everyone with a Social Security number, and, as Just the News noted, the nation's primary database of deaths. That second point matters here: the first reports on this wave described a spike in claims filed in the names of dead people.

### When did the SSA cutoff become public?

The AP story, by Geoff Mulvihill, was published on Saturday 12 December 2026 at 4:20 p.m. Eastern on PBS NewsHour, and CNBC carried it the same afternoon. StateScoop says the SSA cut the connections on Friday 11 December; the AP reports only that the statement came on Saturday. The sources do not agree on the exact day the links went down.

On Monday 14 December, an SSA spokesperson told StateScoop the connections remained severed. CNBC reported on 17 December that the SSA had confirmed the suspension and gave no date for restoring it.

### What exactly did SSA disconnect?

The SSA has not said which databases or verification services are affected. StateScoop describes the links as giving state labor agencies access to federal data to check identity, eligibility and residency for unemployment claims. "UI" in this article means unemployment insurance, the state-run benefit programmes funded partly by federal grants.

<figure>
  <img src="/assets/images/experimental/social-security-unemployment-cyberattack-cutoff-verification-flow.svg" alt="Four-step flow showing how the Social Security cutoff interrupts identity checks on new unemployment claims." width="1200" height="675" loading="lazy">
  <figcaption>New claims depend on an identity check against federal records, so they feel the cutoff first. Based on AP and StateScoop reporting.</figcaption>
</figure>

## Who is affected by the Social Security cutoff?

New claimants are hit hardest. Michele Evermore, a former Labor Department official and senior policy fellow at the National Employment Law Project (NELP), told the AP the move is most likely to keep states from verifying new claims and less likely to affect payments on continuing claims.

The numbers involved are large. According to the AP, the US has averaged about 192,000 new unemployment claims a week recently, with nearly 1.7 million people on continuing claims. CNBC, citing the Labor Department, puts the average weekly benefit at about $498 over the 12 months to 31 October.

### Can states work around it?

Some can. Evermore said some states may be able to verify claimants another way, and that more people would be affected the longer the connections stay down. She also read the cutoff as a signal of scale, telling the AP that "the hack must have been pretty enormous" if the SSA felt it needed to act.

Hannah Quay-de la Vallee of the Center for Democracy and Technology told StateScoop the action will almost certainly complicate states' ability to verify new applicants. When the AP contacted more than 20 states about the cutoff on 12 December, none answered.

### When will the connections come back?

The SSA says it will restore access first for states that were not hit or are "confirmed secure". It has not published those criteria, so states cannot yet tell claimants when their checks will return to normal.

## What changed in week two of the unemployment cyberattack?

The wave kept growing. StateScoop counted at least 17 states with attacks or disruptions since 4 December, listing Connecticut, Kansas, Maine, Maryland, Michigan, Mississippi, Missouri, New Jersey, Ohio, Pennsylvania, South Carolina, South Dakota, Texas, Utah, Virginia, Wisconsin and Wyoming. CNBC's 17 December list differs slightly and does not name Ohio, Utah or Pennsylvania.

<figure>
  <img src="/assets/images/experimental/social-security-unemployment-cyberattack-cutoff-timeline.svg" alt="Timeline of the unemployment cyberattack from the first attacks on 4 December to Connecticut's planned relaunch." width="1200" height="675" loading="lazy">
  <figcaption>The federal response arrived in the second week, while new states kept going offline. Data: AP, StateScoop, CNBC, White House.</figcaption>
</figure>

### Connecticut: 66,399 filers exposed

Connecticut is the biggest confirmed data exposure so far. Labor Commissioner Danté Bartolomeo ordered the ReEmployCT system shut down after suspicious activity, and a 16 December release says personal data and banking information of 66,399 past and present filers, about 3 percent, was exposed. StateScoop reports the data included names, birth dates and employers.

The state plans to relaunch ReEmployCT around Tuesday 22 December. Payments for claims filed before the shutdown are being reviewed by hand, deposits may take 24 to 48 hours after relaunch, and every user will have to change their password. Affected people will be offered credit monitoring.

### Mississippi and Maine

The Mississippi Department of Employment Security called it a "coordinated cyberattack" on its UI system. The outage also took down its website and the MSWorks, ReEmployMS, ETPL and WOTC services, and MDES said it was not aware of a data breach at the time.

Maine took ReEmployME offline at 1:30 a.m. on 14 December "as a security measure" and expected it to stay down for several days. Claims can be filed by phone.

### Kansas confirms AI was used

Kansas is the only state so far to say its own investigation confirmed artificial intelligence was used to gain unauthorised access, in a 15 December statement reported by CNBC. Its system has been offline since 8 December, after suspicious activity on 7 December. Claimants can file missed weeks later, and a 15 December release said processing would resume by phone "early next week".

### Missouri, Maryland and Texas

Missouri Governor Mike Kehoe signed Executive Order 23, declaring a state of emergency and directing the Office of Cyber Security to defend state systems. Missouri says its data and systems were not successfully breached; it disabled new-user registration on its UInteract portal on 14 December while existing accounts kept working.

Maryland's BEACON portal is still unavailable to new filers. Governor Wes Moore declared a state of emergency on 11 December, the first governor to do so. Texas says payment processing continues, deadlines since 4 December are extended, and paper notices started on 10 December.

<figure>
  <img src="/assets/images/experimental/social-security-unemployment-cyberattack-cutoff-key-numbers.svg" alt="Three headline numbers from the unemployment cyberattack: 17 states, 66,399 Connecticut filers, 7 states limited." width="1200" height="675" loading="lazy">
  <figcaption>Disruption is widespread, but confirmed data exposure is so far concentrated in one state. Data: AP, CNBC, Connecticut Department of Labor.</figcaption>
</figure>

## Which states have unemployment systems down?

As of 17 December 2026, CNBC grouped the states like this:

| Status (CNBC, 17 Dec) | States |
|---|---|
| Limited online access | Connecticut, Kansas, Maine, Maryland, Mississippi, Missouri, Texas |
| Online, suspicious activity reported | Arizona, Colorado, Indiana, Louisiana, Michigan, New Jersey, Oregon, South Carolina, Virginia, Wisconsin |
| Restored after earlier outage (AP, 12 Dec) | New Jersey, Wisconsin |

If your state is in the first row, file by phone and keep a record of every week you could not certify. Several states, including Kansas and Maryland, say missed weeks can be backdated.

## How do the unemployment attacks work?

No state has published a full technical account, and no source has released MITRE ATT&CK mappings or indicators. What the states have said points to two patterns.

### Account and claim fraud

The first reports described claims filed in dead people's names and unusual changes to claimants' email and bank details. StateScoop says the attacks appear to have targeted names, Social Security numbers, birth dates, addresses, employment histories and wage records. Connecticut says some accounts that had filed for benefits were accessed.

### Exploiting state and vendor systems

South Carolina said an unauthorised user exploited a previously unknown vulnerability in its State Unemployment Insurance Tax System (SUITS), and accessed and downloaded names, partial SSNs and wage information for about 2,400 people. Its separate benefits system was not affected. In ATT&CK terms that fits Exploit Public-Facing Application (T1190); that mapping is ours, not South Carolina's.

<figure>
  <img src="/assets/images/experimental/social-security-unemployment-cyberattack-cutoff-records-exposed.svg" alt="Bar chart of confirmed people affected in Connecticut, South Carolina and New Jersey unemployment breaches." width="1200" height="675" loading="lazy">
  <figcaption>Connecticut's figure dwarfs the earlier confirmed counts. Data: Connecticut DOL via CNBC; South Carolina DEW and NJDOL via StateScoop.</figcaption>
</figure>

### Where the AI claim stands

The evidence for AI is still thin in public. Kansas says its investigation confirmed AI use, and Moore says the attacks "appear to have been AI-driven". But an MS-ISAC brief dated 10 December, cited by StateScoop, said many affected states had not confirmed AI involvement. Neither the AP nor any state has named a tool. For background on how agent-driven attacks look in logs, see [our guide to AI agent attack detection signals](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) and [CISA's alert on agentic offensive frameworks](/experimental/agentic-offensive-frameworks-cisa-alert/).

## Who is behind the unemployment cyberattack?

Nobody has been named. The Labor Department and its Office of Inspector General said on 11 December that the OIG is leading a criminal investigation. Maryland is working with the FBI, and Connecticut with law enforcement and federal partners. Labor Secretary Keith Sonderling said the department will keep supporting states to get their systems back online.

## What is the federal government doing?

On 11 December, President Trump signed National Security Presidential Memorandum 19 (NSPM-19), titled Strengthening American Cybersecurity in the Era of Super Intelligence. It does not mention unemployment systems or the SSA; the AP linked it to the wave of state attacks.

### What NSPM-19 orders

- Within 30 days, federal civilian agencies must build a maintained inventory of internet-facing IT and OT systems.
- Within 90 days, they must risk-assess each one, fix what they can and remove unnecessary internet exposure.
- Within 60 days, the Homeland Security Advisor must review federal preparedness, resilience and cybersecurity grant programmes; funding may be conditioned on minimum, risk-based security practices "as appropriate and consistent with applicable law". No specific grants are named.
- Within 15 days, each agency must name a senior action officer.

### States move on their own

Virginia Governor Abigail Spanberger set up a Commonwealth Readiness Complex and a National Guard cyber team. Massachusetts Governor Maura Healey created a cybersecurity resilience task force, and New York Governor Kathy Hochul called for federal cyber funding to be restored. StateScoop notes that the State and Local Cybersecurity Grant Program expired in September 2025 and that DHS partly withdrew funding for MS-ISAC, which serves about 18,000 organisations.

## How does week two compare with week one?

| | Week one (4 to 10 Dec) | Week two (11 to 17 Dec) |
|---|---|---|
| States reporting attacks | At least 17, per an AP source | At least 17, per StateScoop and AP |
| Confirmed data exposure | New Jersey, 112 people | Connecticut 66,399; South Carolina about 2,400 |
| AI evidence | Unnamed official's description | Kansas investigation confirms AI use |
| Federal action | Labor Department briefings | OIG criminal probe, NSPM-19, SSA cutoff |
| State emergencies | None | Maryland, Missouri |

The pattern is the same as in [the Justice Department emergency alert breach](/experimental/justice-department-hack-emergency-alert-system-nemesiis/) and [the Omaha and Douglas County outage](/experimental/omaha-cyberattack-douglas-county-dotcomm-outage/): public bodies take systems offline first and explain later, so the public picture lags the real one by days.

## How can state agencies detect and contain these attacks?

The sources point to a few concrete places to look.

### Logs and signals to check

- Identity provider and single sign-on logs: bursts of logins to claimant accounts from new devices or hosting providers, and password resets followed by contact changes.
- Claimant record changes: email, phone and direct deposit edits, especially several in one session or many accounts changed to the same bank routing number.
- Claims against death records: new claims whose SSNs match deceased individuals.
- Web and WAF logs on tax and employer portals such as SUITS: unusual requests to rarely used endpoints and large data exports.
- Vendor access: remote sessions from system integrators, since several states run vendor-built UI platforms.

### Mitigation, in priority order

1. Keep public portals offline or read-only until the vendor has patched and you have reviewed access logs, as South Carolina and Connecticut did.
2. Force password resets and require multi-factor authentication for claimant and staff accounts before relaunch.
3. Hold any bank detail change for manual review and notify the claimant through a second channel.
4. Prepare evidence for the SSA showing your system is "confirmed secure", so reconnection is not delayed.
5. Offer phone and in-person filing and backdate missed weeks; NELP says states must provide non-digital access.
6. Check vendor contracts for incident response support now; Maryland said security firm backlogs slowed it down.

## What should claimants do?

- Use only the phone numbers on your state labor department's official website.
- When your portal returns, change your password and check your email, phone and bank details.
- Keep a list of weeks you could not certify, so you can claim them retroactively.
- Ignore texts, calls or emails asking for your SSN or bank details about your claim.
- If you are in Connecticut and are told your data was exposed, accept the free credit monitoring and watch your bank account.

## What we still do not know

- Which SSA services are suspended, and what "confirmed secure" means.
- Whether the attacks are one campaign or several actors using the same methods.
- How Kansas confirmed AI use, and which tool was involved.
- How many claimants nationwide had data taken; only three states have given numbers.
- Whether any fraudulent payments went out, and how much.
- Whether NSPM-19's grant review will reach state UI systems at all.

## The bottom line

The Social Security cutoff turns a string of state outages into a national problem for anyone filing a new unemployment claim. Connecticut's 66,399 exposed filers show the attacks are taking real data, not just knocking portals offline, while public evidence of how AI was used remains limited to one state's statement. States that want the SSA link back first need to prove their systems are clean.

## Sources

- [PBS NewsHour (AP): Social Security Administration cuts off some computer connections from states amid cyberattacks (12 December 2026)](https://www.pbs.org/newshour/nation/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks)
- [CNBC (AP): Social Security cuts off some state connections amid cyberattacks (12 December 2026)](https://www.cnbc.com/2026/12/12/social-security-cuts-off-some-state-connections-amid-cyberattacks.html)
- [Just the News: Social Security Administration cuts off state connections amid wave (12 December 2026)](https://justthenews.com/government/federal-agencies/social-security-administration-cuts-state-connections-amid-wave)
- [The Record: Social Security Administration cuts links to state systems (14 December 2026)](https://therecord.media/social-security-cuts-links-to-state-systems-unemployment)
- [StateScoop: Social Security disables connections with state unemployment insurance systems (14 December 2026)](https://statescoop.com/social-security-disables-connections-with-state-unemployment-insurance-systems-following-slew-of-cyberattacks/)
- [StateScoop: Two more states report unemployment system cyberattacks (15 December 2026)](https://statescoop.com/two-more-states-report-unemployment-system-cyberattacks-as-others-ramp-up-defenses-amid-barrage/)
- [StateScoop: Maryland Gov. Wes Moore declares state of emergency (11 December 2026)](https://statescoop.com/maryland-gov-wes-moore-declares-state-of-emergency-following-cyberattack-on-states-unemployment-system/)
- [CNBC: Cyberattacks disrupt unemployment claims and payments (17 December 2026)](https://www.cnbc.com/2026/12/17/cyberattacks-unemployment-benefits.html)
- [Broadband Breakfast (AP): Trump orders federal cybersecurity review as AI-fueled attacks hit states (11 December 2026)](https://broadbandbreakfast.com/trump-orders-federal-cybersecurity-review-as-ai-fueled-attacks-hit-states/)
- [The White House: National Security Presidential Memorandum NSPM-19 (11 December 2026)](https://www.whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
