---
title: "Liberty Mutual Data Breach: 257,000 Home Photos Claimed"
short_title: "Liberty Mutual Breach"
description: "Liberty Mutual data breach: the Redwire group emailed customers claiming 165,014 claim records and 257,063 home photos from a claims photo vendor."
date: 2026-12-07
order: 321
image: /assets/images/experimental/liberty-mutual-data-breach-redwire-home-photos.png
image_alt: "Liberty Mutual data breach summary card about Redwire's claimed theft of home claim photos"
tags: [Liberty Mutual data breach, Redwire, insurance security, third-party risk, data extortion, phishing, incident response]
tldr:
  - "On Friday 4 December 2026 a new extortion group called Redwire emailed Liberty Mutual customers, saying their homeowners claim records and photos of their homes were on its leak site."
  - "Redwire claims 47 GB: 165,014 insurance project records and 257,063 home photos. Liberty Mutual has not confirmed any number."
  - "Liberty Mutual says a third-party vendor used for photo uploads in its mobile homeowners claims flow was affected, that its own systems were not, and that it has suspended the vendor's access."
  - "It is the third vendor or edge-system incident at the insurer since 2025. The immediate risk for customers is convincing phishing that quotes real claim details."
faq:
  - q: "Was Liberty Mutual hacked?"
    a: "Liberty Mutual says its own systems were not affected. It confirmed to BleepingComputer on 6 December 2026 that it is investigating a security incident at a third-party vendor used for photo submission in its mobile app's homeowners claims process."
  - q: "What data was stolen in the Liberty Mutual data breach?"
    a: "According to Redwire, the data includes customer names, home addresses, property details and conditions, claim information, and photos of home interiors, exteriors and roofs. Liberty Mutual has not confirmed what was taken."
  - q: "How many Liberty Mutual customers are affected?"
    a: "Nobody has confirmed a number. Redwire claims 165,014 insurance project records and 257,063 photos, about 47 GB in total. A single customer can have several records and photos, so the record count is not a head count."
  - q: "Who is Redwire?"
    a: "Redwire is a new data-theft extortion group that publishes stolen data when victims do not pay and emails the affected people directly. It has also claimed LifeStance Health and the University of Rochester Medical Center."
  - q: "Is the Redwire email to Liberty Mutual customers real?"
    a: "BleepingComputer saw copies of emails sent on 4 December 2026 that match the group's leak site listing. The email does not ask for money. Do not reply or follow its links; confirm anything about your claim through the Liberty Mutual app or the number on your policy."
  - q: "Are photos I sent by text or email affected?"
    a: "Liberty Mutual says no. The company says the incident is limited to customers who submitted photos for homeowners claims through the third-party service inside the mobile app."
  - q: "Who is the Liberty Mutual photo vendor?"
    a: "Liberty Mutual has not named it. BleepingComputer asked and received no response, and no other source has identified the vendor."
  - q: "Has Liberty Mutual had a data breach before?"
    a: "Yes. In October 2025 the New York Attorney General announced a 2 million dollar penalty after attacks on three Liberty Mutual quote tools exposed data on about 50,000 New Yorkers, and in May 2026 the Everest group leaked data it said it took on 30 April, which Liberty Mutual linked to a vendor."
---

The email did not ask anyone for money. It told Liberty Mutual policyholders that their claim records and photos of the inside of their homes were already on the dark web, because their insurer had refused to pay.

In short: the Liberty Mutual data breach is a third-party incident in which a new extortion group called Redwire says it stole 47 GB of homeowners claims data, including 165,014 insurance project records and 257,063 home photos, from a vendor that handles photo uploads in Liberty Mutual's mobile app. Redwire emailed customers on Friday 4 December 2026, and the story was first reported by BleepingComputer on 6 December 2026, when Liberty Mutual confirmed it is investigating a vendor incident and has suspended that vendor's access.

This article covers what Liberty Mutual confirmed, what Redwire claims, who is affected, how the extortion play works, how it compares with Redwire's earlier victims and Liberty Mutual's own history, and what customers and security teams should do now.

* TOC
{:toc}

## What happened in the Liberty Mutual data breach?

On Friday 4 December 2026, Liberty Mutual customers began receiving emails from a group calling itself Redwire. BleepingComputer, which saw copies, reports that the emails claim the group stole insurance records with names, home addresses, property details, property conditions and claim information.

The emails also claim the group holds photographs of customers' homes, including interiors, exteriors and roofs, taken during the insurer's home-scan process. A home-scan or photo submission flow is the part of a claims app where a policyholder photographs damage so an adjuster can assess it without visiting.

The message blames the insurer. It says Redwire contacted Liberty Mutual privately and the company decided the customers' data was "not worth some money", then points readers to Redwire's leak site.

### What did Liberty Mutual confirm?

Liberty Mutual confirmed a security incident at one outside vendor, not at its own systems. In its statement to BleepingComputer, the company said it is aware of a situation affecting a third-party vendor used for photo submission in its mobile app's homeowners claims experience, and that it is actively investigating.

The company drew a clear boundary. It says the incident is limited to customers who submitted photos for homeowners claims through that third-party service in the app, and that photos shared by text message or email are not affected.

Liberty Mutual also says there was no operational impact on its systems and that it suspended the vendor's access in its mobile claims application after learning of the incident. It did not name the vendor when BleepingComputer asked, and it has not said how many customers are affected.

## Liberty Mutual data breach timeline

The incident sits on top of two earlier Liberty Mutual data incidents and a busy week for Redwire.

<figure>
  <img src="/assets/images/experimental/liberty-mutual-data-breach-redwire-home-photos-timeline.svg" alt="Timeline from the 2025 New York penalty to Liberty Mutual confirming the vendor incident in December 2026." width="1200" height="675" loading="lazy">
  <figcaption>Two of Liberty Mutual's three incidents since 2025 ran through outside vendors. Data: NY AG, BankInfoSecurity, TechCrunch, BleepingComputer.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| 14 Oct 2025 | New York AG announces Liberty Mutual will pay 2 million dollars over attacks on three quote tools | NY Attorney General |
| 30 Apr 2026 | Everest group says it stole data from Liberty Mutual; it starts leaking it on 4 May | BankInfoSecurity |
| 2 Dec 2026 | Redwire emails LifeStance Health patients overnight | TechCrunch |
| 4 Dec 2026 | Redwire emails Liberty Mutual customers | BleepingComputer, Beinsure |
| 6 Dec 2026 | BleepingComputer reports the incident; Liberty Mutual confirms a vendor investigation | BleepingComputer |
| 7 Dec 2026 | SC Media and Beinsure follow up; no customer count disclosed | SC Media, Beinsure |

Note on sourcing: almost all coverage of this incident traces back to BleepingComputer's report, which is the only outlet that says it saw the emails and the leak site listing. The insurer's statements are quoted from it.

## What does Redwire claim it stole?

Every number in this story comes from the attackers. The email speaks of 165,000 other customer records and 257,000 home photos. The leak site listing is more precise: 165,014 insurance project records and 257,063 photographs, about 47 GB in total.

<figure>
  <img src="/assets/images/experimental/liberty-mutual-data-breach-redwire-home-photos-claims.svg" alt="Four figures from Redwire's claim: 165K records, 257K photos, 47 GB, and zero counts confirmed by the insurer." width="1200" height="675" loading="lazy">
  <figcaption>Redwire's numbers are precise, but Liberty Mutual has confirmed none of them. Data: Redwire leak site via BleepingComputer.</figcaption>
</figure>

Beinsure makes a useful point: an insurance project record is not a person. One homeowner with one claim can have several records and several photos, so 165,014 records likely means fewer than 165,014 customers. That is an inference, not a confirmed figure.

### What fields are in the data?

According to the hackers, as reported by BleepingComputer:

- names and home addresses
- property details and property conditions
- claim information
- interior, exterior and roof photos from the home-scan process

Email addresses are not on that list. Yet Redwire reached customers by email, so it holds at least some addresses from somewhere. Whether they came from the same vendor is not known.

## Who is affected?

By Liberty Mutual's account, only homeowners customers who uploaded claim photos through the third-party service inside the Liberty Mutual mobile app. Auto policyholders, people who never filed a homeowners claim, and people who sent photos by text or email fall outside the company's description.

### How to check if you are affected

There is no lookup tool from Liberty Mutual yet. Practical signals:

1. You received the Redwire email on or after 4 December 2026.
2. You filed a homeowners claim and uploaded photos through the Liberty Mutual app.
3. You receive a formal notice from Liberty Mutual. US breach notification laws generally require one when certain personal data is confirmed exposed, but the company has not said when or whether it will send them.

Do not visit the leak site to check. It gains you nothing and exposes your device to an attacker-run server.

## Who is Redwire?

Redwire is a new data-theft extortion group. It steals data, asks the victim organisation to pay, and publishes the data when the victim refuses. BleepingComputer describes it as a group that threatens public release unless organisations pay a ransom.

The group's FAQ, as summarised by BleepingComputer, promises paying victims three things: deletion logs with SHA-256 hashes and timestamps, a vulnerability report describing how the hackers got in, and a copy of the stolen data if needed. Beinsure rightly notes that such logs do not prove every copy was deleted.

### What else has Redwire claimed?

Redwire's leak site lists several healthcare organisations. BleepingComputer has seen Redwire emails about an alleged breach at the University of Rochester Medical Center (URMC), where the group claims to have leaked 3.4 million medical research and survey records on topics including cancer, HIV, mental health, pregnancy and genetics. URMC had not responded at the time of BleepingComputer's report.

Days earlier, Redwire emailed LifeStance Health patients. TechCrunch reported on 2 December that LifeStance confirmed a breach through an unnamed third-party marketing vendor, and that the stolen data included names, emails, phone numbers and patient reviews. We covered that incident in detail in [LifeStance Data Breach: Hackers Emailed Patients First](/experimental/lifestance-data-breach-redwire-patient-emails/).

<figure>
  <img src="/assets/images/experimental/liberty-mutual-data-breach-redwire-home-photos-redwire-victims.svg" alt="Bar chart of Redwire's claimed record counts for URMC, LifeStance and Liberty Mutual, in millions." width="1200" height="675" loading="lazy">
  <figcaption>Liberty Mutual is Redwire's smallest claim by count, but the only one with photos of the inside of victims' homes. Data: TechCrunch, BleepingComputer.</figcaption>
</figure>

BleepingComputer says it is unclear whether the healthcare claims are linked to a common third-party service provider. Two confirmed victims, LifeStance and Liberty Mutual, both point to outside vendors, but they describe different vendor types: marketing for LifeStance, claims photos for Liberty Mutual.

## How does the Redwire extortion play work?

The model is simple, and it is aimed at the victim's customers as much as at the victim. Nothing in the sources describes how Redwire got into the vendor, so the walk-through below covers only the extortion stage.

<figure>
  <img src="/assets/images/experimental/liberty-mutual-data-breach-redwire-home-photos-extortion-flow.svg" alt="Six-stage flow of the Redwire extortion play from vendor data theft to phishing risk for customers." width="1200" height="675" loading="lazy">
  <figcaption>The pressure step is the customer email: it asks for nothing and makes the insurer the villain. Data: BleepingComputer, TechCrunch.</figcaption>
</figure>

1. **Data is taken from a vendor.** In both confirmed cases the organisation says an outside service, not its core systems, was the source.
2. **A private demand.** Redwire says it contacted the company privately to negotiate.
3. **No payment.** The group says the company refused.
4. **Leak site post.** The data is listed with precise counts.
5. **Direct emails to affected people.** TechCrunch reported the LifeStance emails appeared to come from hacked email accounts rather than LifeStance. The emails link to the leak site and ask the reader for nothing.
6. **Reputational and phishing fallout.** Customers are angry at the company, and anyone who downloads the data now holds material for targeted fraud.

TechCrunch notes that contacting victims' customers directly is an increasingly common pressure tactic for financially motivated hackers. Redwire has made it the core of its approach within a single week.

## Why are home claim photos so sensitive?

Most breached insurance data is text. This set, if Redwire's description is accurate, pairs a home address with pictures of the inside of that home and a description of what is damaged.

That combination has three uses for criminals:

- **Claim phishing.** A message saying your adjuster needs two more roof photos for your recent claim, with a link to an upload page, would look exactly like the real process. The attacker knows your address, your damage and roughly when you filed.
- **Payment diversion.** A fake request to "confirm the account for your claim payout" is far more believable when it quotes real claim details.
- **Physical risk.** Interior photos can show layout, valuables and entry points. No source reports this misuse, but it is the reason this leak deserves more care than a list of emails.

## Liberty Mutual's earlier incidents compared

This is not the first time Liberty Mutual data has leaked through a system at the edge of the business. A comparison helps defenders see the pattern.

| Incident | When | What was hit | Claimed or confirmed scale | Company position |
|---|---|---|---|---|
| Quote tool attacks | Penalty announced 14 Oct 2025 | Three internally built online quote tools | About 50,000 New Yorkers (NY AG) | Paid 2 million dollars under a New York AG settlement |
| Everest leak | Theft claimed 30 Apr 2026 | Data the group says it took from Liberty Mutual | 108 GB claimed (Everest) | Said it appears to involve a third-party vendor; no sign of internal compromise |
| Redwire leak | Emails 4 Dec 2026 | Third-party claims photo service in the mobile app | 47 GB, 165,014 records, 257,063 photos claimed | Confirmed vendor incident; suspended vendor access |

The New York Attorney General's October 2025 action covered eight car insurers and 14.2 million dollars in total. For Liberty Mutual, the office said attacks on three consumer quote tools exposed data on about 50,000 New Yorkers. Beinsure reports that investigators found the tools had not undergone privacy assessments.

The Everest case is the closer match. BankInfoSecurity reported on 4 May 2026 that Everest began leaking what it said was 108 GB stolen on 30 April, and Liberty Mutual said the matter appeared to involve an incident at a third-party vendor.

For a non-insurance example of the same pattern, see [KARTE Breach: One Vendor Hack, 754 Companies' Keys Leaked](/experimental/karte-breach-plaid-integration-keys-754-companies/), where one integration provider's compromise spread to hundreds of customers.

## How can defenders detect this kind of vendor breach?

The sources publish no indicators of compromise and no MITRE ATT&CK techniques for this incident, and none describe how Redwire got in. Detection advice here is therefore about the vendor-integration pattern, not about Redwire's tooling.

### Log sources worth watching

- **Vendor API and storage logs.** Request volume per integration credential against its normal baseline. A photo service that suddenly lists or downloads every object in a bucket is a red flag.
- **Object storage access logs.** Bulk reads of claim images, especially from new IP ranges or outside business hours.
- **Identity provider logs for vendor accounts.** New devices, impossible travel, or MFA changes on accounts that third parties use to reach your data.
- **Customer contact centre and abuse mailbox.** Redwire tells you about the breach by emailing your customers. A spike in customers forwarding a suspicious email is often the first alert.

### Behaviours that matter

- Exports far larger than any single claim workflow needs.
- Long-lived API keys shared between the vendor's environments.
- Data kept by the vendor long after the claim closed.

## What should Liberty Mutual customers do?

1. **Do not reply and do not click.** A reply confirms your address is read by a person.
2. **Never pay anyone who contacts you about this.** Redwire has not asked customers for money so far. A follow-up that does is a further scam.
3. **Verify through a channel you already trust.** Open the Liberty Mutual app or call the number on your policy documents before acting on any claim message.
4. **Treat claim emails, texts and calls with suspicion.** Requests for more photos, payout account details or to reopen a claim need checking in the app first.
5. **Watch your post and your door.** The claimed data includes home addresses, so letters and visits are possible too.
6. **Keep the email.** If Liberty Mutual sends a formal notice, the Redwire email helps establish when you were first contacted.

## What should insurers and other companies do?

1. **Inventory every vendor that touches claims data.** Include photo, inspection, estimating and communications services, and record what data each one holds and for how long.
2. **Cut retention at the vendor.** Claim photos rarely need to live in a third party's storage after the claim closes. Contract for deletion and verify it.
3. **Scope and rotate integration credentials.** One key per environment, least privilege, short lifetimes, and alerting on bulk reads.
4. **Prepare a customer-facing response before the extortion email lands.** Redwire's play makes your customers the first to hear. A ready status page and support script cut the damage.
5. **Run vendor assessments, not questionnaires.** The NY AG case turned on tools that had not been assessed; vendor services deserve the same scrutiny as your own.
6. **Rehearse claim-themed phishing.** Warn customers proactively that you will never ask for payout details by email.

Our coverage of the same-week [Principal Financial cyberattack](/experimental/principal-financial-cyberattack-401k-outage/) shows how quickly a "no customer impact" statement can be tested in this sector.

## What is still unknown?

- **The vendor's name.** Liberty Mutual has not said, and no source has identified it.
- **How Redwire got in.** No source describes the entry point, and Redwire's promised "vulnerability report" goes only to victims who pay.
- **The real customer count.** Only Redwire's figures exist.
- **When access began and ended.** Beinsure notes Liberty Mutual has not disclosed when unauthorised access started or how long it lasted.
- **Whether other insurers use the same vendor.** If the service is a common claims platform, other carriers could be exposed. No source says so.
- **A link between Redwire's victims.** BleepingComputer says it is unclear whether the healthcare claims share a provider.

## The bottom line

The Liberty Mutual data breach is, by the insurer's account, a vendor breach, and it is Liberty Mutual's second vendor-linked leak in 2026. Redwire's claimed haul is unusual because it pairs addresses with photos of the inside of people's homes, which makes the next phishing email the real danger. Until Liberty Mutual names the vendor and confirms a count, treat every message about a homeowners claim as hostile until the app says otherwise.

## Sources

- [BleepingComputer: Liberty Mutual investigates data breach after hackers email customers](https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/)
- [SC Media: Liberty Mutual investigates data breach involving third-party vendor](https://www.scworld.com/brief/liberty-mutual-investigates-data-breach-involving-third-party-vendor)
- [Beinsure: Liberty Mutual investigates insurance data breach as Redwire claims 47 GB theft](https://beinsure.com/news/liberty-mutual-investigates-insurance-data-breach-as-redwire-claims-47-gb-theft/)
- [GBlock: Liberty Mutual Breach: Hackers Emailed Customers Directly](https://www.gblock.app/articles/liberty-mutual-vendor-breach-hackers-email-customers-2026)
- [TechCrunch: Hacking group claims data breach at therapy platform LifeStance by mass-emailing patients](https://techcrunch.com/2026/12/02/hacking-group-claims-data-breach-at-therapy-platform-lifestance-by-mass-emailing-patients/)
- [BankInfoSecurity: Everest Group Begins Leaking Alleged Liberty Mutual Data](https://www.bankinfosecurity.com/everest-group-begins-leaking-alleged-liberty-mutual-data-a-31589)
- [New York Attorney General: $14.2 Million from Car Insurance Companies Over Data Breaches](https://ag.ny.gov/press-release/2025/attorney-general-james-secures-142-million-car-insurance-companies-over-data)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
