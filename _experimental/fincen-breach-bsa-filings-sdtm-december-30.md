---
title: "FinCEN Breach: Why BSA Filings Now Wait Until December 30"
short_title: "FinCEN Breach"
description: "The FinCEN breach took some systems offline and broke SDTM batch filing. Reports due 18 November to 29 December can now be filed by 30 December. What to do."
date: 2026-11-30
order: 136
image: /assets/images/experimental/fincen-breach-bsa-filings-sdtm-december-30.png
image_alt: "FinCEN breach notice and the 30 December deadline for delayed Bank Secrecy Act reports"
tags: [FinCEN breach, Bank Secrecy Act, BSA E-Filing, SDTM, financial services security, government breaches, incident response]
tldr:
  - "On 24 November 2026 FinCEN, the US Treasury bureau that collects Bank Secrecy Act reports, said it was investigating unauthorized access to a limited subset of its systems and had taken some systems offline."
  - "The same day FinCEN issued order FIN-2026-R002: institutions that filed through SDTM as of 18 November, and some beneficial ownership filers, can submit reports due 18 November to 29 December by 30 December 2026."
  - "On 25 November the OCC, Federal Reserve, FDIC and NCUA said they will not take supervisory or enforcement action for late reports caused by the disruption, within the limits of FinCEN's order."
  - "FinCEN has not said who was behind the intrusion, how they got in, or whether any data was viewed or taken. Monitoring for suspicious activity must continue as normal."
faq:
  - q: "What happened in the FinCEN breach?"
    a: "On 24 November 2026 FinCEN posted an alert saying it was investigating a cybersecurity incident that gave someone unauthorized access to a limited subset of its systems. It took some systems offline as a precaution. It has not said which systems were reached or what data, if any, was taken."
  - q: "Is BSA E-Filing down?"
    a: "FinCEN said the BSA E-Filing website remained operational but some services might be temporarily unavailable. The batch channel SDTM was the main service affected. BreachNews, citing compliance vendor Unit21, reported that manual filing also stopped working around 22 November before returning on 24 November."
  - q: "What is the new FinCEN filing deadline?"
    a: "Under order FIN-2026-R002, covered filers with reports or updates otherwise due between 18 November and 29 December 2026 must submit them by 30 December 2026. FinCEN says it may modify or extend the order."
  - q: "Who qualifies for FinCEN's filing relief?"
    a: "Financial institutions that used SDTM to submit Bank Secrecy Act reports as of 18 November 2026, reporting companies required to file a Beneficial Ownership Information Report in the window, and individuals required to update a FinCEN ID in the window. Other filers are not automatically covered."
  - q: "Do banks still have to file SARs during the FinCEN outage?"
    a: "Covered institutions may file delayed reports by 30 December, but FinCEN says all other anti-money laundering duties continue, including ongoing monitoring for suspicious transactions. Urgent suspicious activity can still go to law enforcement through the Financial Institutions Hotline, 1-866-556-3974."
  - q: "Who hacked FinCEN?"
    a: "No one has said. FinCEN has not named a suspect, no group has claimed the intrusion, and no source has linked it to the other federal breaches reported in November 2026. Reuters reported that Treasury is working with the FBI, CISA and outside forensic examiners."
  - q: "Was data from the FinCEN database stolen?"
    a: "FinCEN has not said. Reuters, as cited by TechInformed, quoted an unnamed person who said there was no evidence of a breach of FinCEN's BSA or beneficial ownership databases. That claim is not confirmed by FinCEN."
  - q: "What is SDTM in FinCEN filing?"
    a: "SDTM is FinCEN's system-to-system channel that lets financial institutions send batches of Bank Secrecy Act reports straight from their own systems. FinCEN's order calls it Secure Data Transfer Mode; news reports call it Secure Direct Transfer Mode."
---

The US agency that collects American banks' suspicious activity reports has been breached, and for days some institutions could not send it reports at all. FinCEN has told them to hold six weeks of filings until 30 December.

In short: the FinCEN breach is an intrusion into "a limited subset" of the Treasury's Financial Crimes Enforcement Network systems, disclosed on 24 November 2026. It disrupted the SDTM batch filing channel, and covered filers with Bank Secrecy Act reports due 18 November to 29 December now have until 30 December 2026. Who did it, how, and what they saw are all still unknown.

* TOC
{:toc}

## What is FinCEN and why does a breach matter?

FinCEN, the Financial Crimes Enforcement Network, is the Treasury bureau that runs the reporting side of the Bank Secrecy Act (BSA). The BSA is the US anti-money laundering law that requires banks and other financial institutions to report certain transactions to the government.

Those reports include suspicious activity reports (SARs), which flag possible crimes, and currency transaction reports (CTRs) for large cash movements. FinCEN also receives beneficial ownership reports, which name the real people who own or control certain companies.

### What makes this data sensitive

SARs are confidential by law because they describe customers who have not been charged with anything, and often describe ongoing investigations. A filing system that holds them is valuable to criminals, foreign intelligence services and anyone who wants to know whether they are being watched.

That is why the first question about any FinCEN breach is data access. As of 30 November 2026, FinCEN has not answered it.

## What happened in the FinCEN breach?

On Tuesday 24 November 2026, FinCEN posted a service alert on its BSA E-Filing website. It said it was investigating a cybersecurity incident that resulted in unauthorized access to a limited subset of its systems, and that it had taken some systems offline as a proactive measure.

According to Nextgov/FCW, The Verge reported the breach first. FinCEN said the E-Filing website remained operational, though some services might be temporarily unavailable, and that it was working to return all systems to normal as soon as possible.

### What FinCEN has not said

The alert gives no detection date, no attack vector and no list of affected systems. The Hacker News notes that the bureau has not named the systems that were reached or the ones it took offline.

Reuters, as cited by TechInformed and BreachNews, reported that a FinCEN official said Treasury is working with the FBI, CISA and third-party forensic examiners to determine scope and impact.

<figure>
  <img src="/assets/images/experimental/fincen-breach-bsa-filings-sdtm-december-30-timeline.svg" alt="Timeline of the FinCEN breach from the first batch filing failures to the 30 December deadline." width="1200" height="675" loading="lazy">
  <figcaption>Filing problems started six days before FinCEN disclosed the breach. Data: FinCEN order FIN-2026-R002, OCC, The Hacker News, BreachNews.</figcaption>
</figure>

## FinCEN breach timeline

The dates below come from FinCEN's order, the OCC bulletin and news reports. The vendor status entries are second-hand: BreachNews quotes them from compliance vendor Unit21's status page, which we could not reach.

| Date (2026) | Event | Source |
|---|---|---|
| 18 November | Filing providers see automated batch submissions fail; FinCEN later uses this date as the start of its relief window | The Hacker News, citing The Deep Dive; FinCEN order |
| 19 November | Unit21 reports it cannot authenticate with FinCEN's batch submission service, delaying SARs and CTRs | BreachNews, citing Unit21 |
| Late that week | FinCEN posts a notice about SDTM problems | The Hacker News |
| 22 November | Unit21 reports FinCEN services unreachable, including manual filing on the website | BreachNews, citing Unit21 |
| 24 November | Manual filing works again, SDTM still down; FinCEN discloses the breach and issues order FIN-2026-R002 | BreachNews; FinCEN |
| 25 November | OCC, Federal Reserve, FDIC and NCUA issue a joint supervisory statement | OCC Bulletin 2026-59 |
| 29 December | End of the relief window | FinCEN order |
| 30 December | Deadline for delayed reports | FinCEN order |

### Did the breach cause the outage?

Probably, but it is not confirmed. The Hacker News points out that FinCEN has not said whether the intrusion caused the filing failures that began on 18 November. FinCEN's relief order itself refers only to "a service disruption" and does not mention a cyber incident.

## What is SDTM and why did it break?

SDTM is the channel large filers use to send Bank Secrecy Act reports in batches, directly from their own compliance systems, instead of typing them into a web form. FinCEN's order calls it Secure Data Transfer Mode; news coverage calls it Secure Direct Transfer Mode.

It matters because banks with high filing volumes, and the compliance software vendors that file for them, depend on it. When it stops, reports pile up inside the bank's systems with nowhere to go.

### What we know about the failure

The Hacker News and TechInformed both say the disruption particularly affected SDTM. Help Net Security infers that beneficial ownership reporting and FinCEN ID updates were also affected, because the relief order covers them; that is an inference, not a FinCEN statement.

No source explains why SDTM failed. Taking a system-to-system gateway offline is a common containment step during an investigation, but FinCEN has not said that is what happened.

## Who is affected by the FinCEN outage?

FinCEN's order names three groups that get relief. Everyone else must file on the normal schedule.

| Group | What the order allows |
|---|---|
| Financial institutions that used SDTM to submit BSA reports as of 18 November 2026 | Reports due 18 November to 29 December may be filed by 30 December |
| Reporting companies required to file a Beneficial Ownership Information Report | Reports due in the same window may be filed by 30 December |
| Individuals required to update a FinCEN ID | Updates due in the same window may be made by 30 December |

TechInformed stresses that the extension does not apply automatically to every institution or filing. A bank that files only through the web form, for example, is not in the SDTM group.

<figure>
  <img src="/assets/images/experimental/fincen-breach-bsa-filings-sdtm-december-30-relief-numbers.svg" alt="Four figures from the FinCEN relief order: 42 days covered, 30 December deadline, 3 filer groups, 4 regulators." width="1200" height="675" loading="lazy">
  <figcaption>The relief covers six weeks of filings, but only for three named groups. Data: FinCEN order FIN-2026-R002, OCC Bulletin 2026-59.</figcaption>
</figure>

## What do the FinCEN relief order and regulators say?

The order, FIN-2026-R002, was issued on 24 November 2026 under 31 U.S.C. 5318(a)(7) and 31 C.F.R. 1010.970, the provisions that let FinCEN grant exceptions to BSA rules. FinCEN says it may modify or extend the order.

### What is not relaxed

The order is narrow. Covered institutions must still meet all other anti-money laundering and counter-terrorist financing requirements, including ongoing monitoring to identify suspicious transactions. Only the filing deadline moves.

If a lead cannot wait, FinCEN tells filers to use the Financial Institutions Hotline, 1-866-556-3974, which it says is not affected by the disruption.

### What bank regulators added

On 25 November the OCC, Federal Reserve, FDIC and NCUA issued a joint statement of supervisory policy, published as OCC Bulletin 2026-59. Subject to conditions, supervised institutions will not face supervisory or enforcement action for missed BSA reporting caused by the disruption, to the same extent as FinCEN's relief.

The statement names suspicious activity reports specifically, including their regulatory deadlines. It also adopts in advance any later change FinCEN makes to its order, so an extension by FinCEN would carry over.

## Who hacked FinCEN?

Nobody knows publicly. FinCEN has not named a suspect, no group has claimed the intrusion, and none of the sources reviewed here attributes it.

That matters because the breach landed in a month of federal incidents. It would be easy to assume a single campaign. No official has said so.

### The other federal breaches in November 2026

Nextgov/FCW lists several incidents around the same time and says officials have not publicly linked any of them to FinCEN:

- An intrusion into an unclassified CIA and ODNI intelligence analysis system, confirmed on 24 November. We covered the early reporting in [CIA breach: was the ARTEX AI tool behind it?](/experimental/cia-breach-artex-ai-tool-us-intelligence/).
- A breach of the FBI's National Crime Information Center.
- A USDA incident that took applications offline and disrupted farmer payment tools.
- A three-day disruption to an NSA classified communications network, which officials attribute to maintenance and technical problems, not an attack.

Help Net Security adds earlier incidents at the Pentagon, the FBI and the Department of Homeland Security. For a different kind of government incident from the same month, see [the Air Force Cloud One breach](/experimental/air-force-cloud-one-breach-control-plane/), where attackers went after the cloud control plane.

## How does it compare with the 2024 Treasury breach?

FinCEN is part of the Treasury, which disclosed a breach of its own in December 2024. BleepingComputer reported that BeyondTrust notified Treasury on 8 December 2024 that attackers had used a stolen API key for BeyondTrust's Remote Support SaaS product to reach Treasury workstations and documents. Treasury attributed that incident to a China state-sponsored APT actor.

There is no reported link between that incident and FinCEN's. The comparison is useful for what it shows about disclosure.

| | Treasury, December 2024 | FinCEN, November 2026 | CIA and ODNI, November 2026 |
|---|---|---|---|
| Disclosed | Letter to lawmakers, reported 30 December 2024 | Service alert, 24 November 2026 | Confirmed to media, 24 November 2026 |
| Entry point | Stolen vendor API key, two BeyondTrust zero-days | Not disclosed | Not officially disclosed |
| Attribution | China state-sponsored APT, per Treasury | None | None official |
| Public impact | Documents accessed on workstations | Filing outage, deadline relief | Unclassified analysis system disrupted |
| Data stolen | Unclassified documents | Unknown | Unknown |

The lesson from 2024 is that the entry point was a remote support vendor, not Treasury's own code. FinCEN has not said whether a third party was involved this time.

<figure>
  <img src="/assets/images/experimental/fincen-breach-bsa-filings-sdtm-december-30-filer-checklist.svg" alt="Six steps a BSA filer should take during the FinCEN outage, from eligibility to filing by 30 December." width="1200" height="675" loading="lazy">
  <figcaption>The order moves the deadline, not the duty to monitor and report. Based on FinCEN order FIN-2026-R002 and OCC Bulletin 2026-59.</figcaption>
</figure>

## How can institutions detect problems from the FinCEN breach?

No source has published indicators of compromise or MITRE ATT&CK techniques for this intrusion, and FinCEN has not asked filers to rotate credentials. Detection on the filer side is therefore about two risks: reports that silently never arrived, and attackers using the incident as a lure.

### Check that every report actually landed

- **Filing system and transfer logs.** Review your SDTM client or compliance platform logs from 18 November onward for failed authentications, timeouts and rejected batches.
- **Acknowledgments.** Match each submitted report to a FinCEN acknowledgment. BreachNews, citing Unit21, says acknowledgments were delayed even after manual filing resumed.
- **Vendor status pages.** If a compliance vendor files for you, get its list of queued and failed submissions in writing.

### Watch for FinCEN-themed phishing

BreachNews warns that attackers may send fake notices asking filers to resubmit reports. A fake resubmission page is a direct way to collect SAR content or filing credentials.

- **Email gateway.** Flag messages that claim to come from FinCEN or BSA E-Filing and link anywhere other than the official domains.
- **Proxy and DNS logs.** Look for visits to look-alike FinCEN or E-Filing domains.
- **Help desk.** Tell compliance staff that FinCEN's official channels for questions are its contact page and the BSA E-Filing help ticket form named in the order.

## What should financial institutions do now?

In priority order:

1. **Confirm whether you are covered.** Relief applies only if you used SDTM as of 18 November, or if you are a beneficial ownership or FinCEN ID filer with a deadline in the window. Web-form filers are not automatically covered.
2. **Keep monitoring.** FinCEN's order says ongoing monitoring for suspicious transactions continues as before. Only the submission deadline moves.
3. **Escalate urgent cases by phone.** Use the Financial Institutions Hotline, 1-866-556-3974, for anything law enforcement needs before SDTM is restored.
4. **Document every attempt.** Record when you tried to file, what failed and which reports were delayed. TechInformed reports that regulators expect this record; it is your evidence that a delay was caused by the disruption.
5. **Plan the backlog.** Six weeks of reports due at once on 30 December, just before a holiday, is a staffing problem. Schedule the batch early and leave time for rejections.
6. **Verify acknowledgments after filing.** Do not treat a sent batch as filed until FinCEN acknowledges it.
7. **Brief staff on phishing.** Assume attackers know your team is waiting for news from FinCEN.

For a reminder of how one outage can freeze a whole public service, see [the DWP cyber attack](/experimental/dwp-cyber-attack-universal-credit-pip-offline/), where claimants were locked out while payments kept flowing.

## What is still unknown about the FinCEN breach?

The sources leave several basic questions open:

- **Detection date.** No source says when FinCEN found the intrusion or how long it lasted.
- **Entry point.** No attack vector, vulnerability or third party has been named.
- **Data access.** FinCEN has not said whether data was viewed or taken. Reuters, as cited by TechInformed, quoted an unnamed person who saw no evidence that the BSA or beneficial ownership databases were breached. FinCEN has not confirmed that.
- **Cause of the outage.** Whether the intrusion caused the 18 November filing failures, or the shutdown came later as containment, is not stated.
- **Manual filing.** FinCEN said the E-Filing website stayed operational; BreachNews, citing Unit21, says manual filing stopped working on 22 November. The two accounts conflict.
- **Restoration.** No public date has been given for SDTM to return.

## The bottom line

The FinCEN breach has already done one concrete thing: it pushed six weeks of Bank Secrecy Act filings to a single 30 December deadline. Whether it also exposed the most sensitive financial crime data in the US government is the question FinCEN has not answered. Until it does, filers should keep monitoring, document every failed submission, and treat any unexpected FinCEN email as suspect.

## Sources

- [FinCEN: Order FIN-2026-R002, temporary, limited exceptive relief (24 November 2026)](https://www.fincen.gov/sites/default/files/100/ORDER-FIN-2026-R002.pdf)
- [OCC Bulletin 2026-59: Joint Statement of Supervisory Policy for BSA Reporting in Response to a Service Disruption (25 November 2026)](https://www.occ.gov/news-issuances/bulletins/2026/bulletin-2026-59.html)
- [The Hacker News: U.S. Treasury's Financial Crimes Agency Takes Some Systems Offline After Cyber Intrusion (25 November 2026)](https://thehackernews.com/2026/11/us-treasurys-fincen-takes-some-systems.html)
- [Nextgov/FCW: Treasury's financial crimes bureau takes systems offline after hack (25 November 2026)](https://www.nextgov.com/cybersecurity/2026/11/treasurys-financial-crimes-bureau-takes-systems-offline-after-hack/417442/)
- [Help Net Security: US agency tracking money laundering is latest casualty in string of federal breaches (26 November 2026)](https://www.helpnetsecurity.com/2026/11/26/fincen-breach-systems-offline/)
- [TechInformed: US FinCEN hit by cyberattack, takes some systems offline (27 November 2026)](https://techinformed.com/us-fincen-hit-by-cyberattack-takes-some-systems-offline/)
- [BreachNews: FinCEN confirms unauthorized access to systems, takes some offline (25 November 2026)](https://breachnews.com/cyber-attacks/fincen-cybersecurity-incident-systems-offline/)
- [BleepingComputer: US Treasury Department breached through remote support platform (30 December 2024)](https://www.bleepingcomputer.com/news/security/us-treasury-department-breached-through-remote-support-platform/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
