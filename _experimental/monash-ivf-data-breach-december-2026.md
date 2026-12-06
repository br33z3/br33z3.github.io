---
title: "Monash IVF Data Breach: 2 Ways In, Health Data Copied"
short_title: "Monash IVF Breach"
description: "Monash IVF data breach: attackers used social engineering and a website flaw to copy health, Medicare and bank details. What is confirmed and what to do."
date: 2026-12-06
order: 315
image: /assets/images/experimental/monash-ivf-data-breach-december-2026.png
image_alt: "Monash IVF data breach: social engineering and a website flaw led to copied patient data"
tags: [Monash IVF data breach, Monash IVF, healthcare data breach, Australia, social engineering, incident response]
tldr:
  - "Monash IVF, Australia's second-largest fertility provider, found 'material unauthorised access' to some of its data sets between 1 and 2 December 2026 and told the ASX on 4 December."
  - "The attackers came in two separate ways: a successful social engineering attempt and a website vulnerability. The company says health and treatment information was accessed and copied for some people."
  - "For some individuals the copied data may also include names, contact details, dates of birth, Medicare numbers and bank account details. The number of people affected is not known yet."
  - "No ransomware or extortion group had claimed the attack as of 6 December, and Monash IVF says it has seen no evidence the data has been published. Stored embryos, eggs and sperm were not affected."
faq:
  - q: "What happened in the Monash IVF data breach?"
    a: "Between 1 and 2 December 2026 Monash IVF Group found that outsiders had made material unauthorised access to certain data sets. It told the ASX on 4 December that health and treatment information was accessed and copied for some individuals."
  - q: "How did hackers get into Monash IVF?"
    a: "Monash IVF says the attackers used two pathways into its IT environment: a successful social engineering attempt and separate access through a website vulnerability. It has not named the vulnerability or described the social engineering."
  - q: "What data was stolen in the Monash IVF hack?"
    a: "Preliminary analysis found health and treatment information copied for some people. For some individuals the data may also include names, contact details, dates of birth, government identifiers including Medicare numbers, and bank account and other financial details."
  - q: "How many patients are affected by the Monash IVF data breach?"
    a: "That is not known yet. Monash IVF says its forensic investigation is at an early stage and it will contact affected people once it has confirmed who they are."
  - q: "Were embryos or eggs affected by the Monash IVF cyberattack?"
    a: "No. Monash IVF says the embryos, eggs and sperm it stores were not affected, and its clinics, laboratories and day hospitals are operating as normal with treatment continuing as scheduled."
  - q: "Who is behind the Monash IVF data breach?"
    a: "Nobody has said. Monash IVF has not named an attacker, and BleepingComputer reported on 6 December 2026 that no ransomware group had claimed the attack."
  - q: "What is the Monash IVF support line number?"
    a: "The ASX announcement gives the support line as 1800 628 533 and says updates will be posted on monashivf.com once available."
  - q: "What should Monash IVF patients do now?"
    a: "Be wary of unexpected emails, calls or texts that claim to be from Monash IVF, and do not click links, open attachments or share passwords or payment details in reply. Watch bank statements and wait for direct contact from the company about your own records."
---

Somebody walked into the records of Australia's second-largest fertility provider through two doors at once. Monash IVF says attackers reached its IT environment through a successful social engineering attempt and, separately, through a website vulnerability, then copied health and treatment information belonging to some of its patients.

In short: the Monash IVF data breach is a confirmed theft of patient data from Monash IVF Group Limited (ASX: MVF), detected between 1 and 2 December 2026, with no attacker named and no count of affected people yet. It first became public on 3 December 2026 at 12:51pm, when AAP, via ABC News, reported that the company had asked the ASX to halt trading over "material unauthorised data access". The company's ASX announcement followed on 4 December. This article covers what is confirmed, how the two entry points fit together, how it compares with the Genea IVF breach of 2025, and what patients and healthcare security teams should do now.

* TOC
{:toc}

## What happened in the Monash IVF data breach?

Monash IVF says that between 1 and 2 December 2026 it identified material unauthorised access to certain sets of data it holds. The word "material" matters: under ASX continuous disclosure rules, a listed company must tell the market promptly about anything that could reasonably move its share price, and the company judged this incident to be in that class.

The first public sign came on Thursday 3 December. ABC News carried an AAP report at 12:51pm that Monash IVF had requested a trading halt while it investigated, and that it was not yet clear whether patient data had been compromised.

On Friday 4 December the company lifted that uncertainty in an ASX announcement titled "Material unauthorised data access". Preliminary analysis, it said, shows that sensitive health and treatment information was accessed and copied for some individuals.

<figure>
  <img src="/assets/images/experimental/monash-ivf-data-breach-december-2026-timeline.svg" alt="Timeline of the Monash IVF data breach from detection on 1 December to 6 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The incident went from detection to a public confirmation of copied patient data in about three days. Data: Monash IVF ASX notice, ABC News, BleepingComputer.</figcaption>
</figure>

### Timeline of the Monash IVF incident

| Date (2026) | Event | Source |
|---|---|---|
| 1-2 December | Monash IVF identifies material unauthorised access to certain data sets | ASX announcement |
| 3 December, 12:51pm | AAP reports the trading halt; data impact still unclear | ABC News |
| 4 December | ASX notice confirms health and treatment data accessed and copied; halt ends | ASX announcement, BreachNews |
| 4 December | OAIC confirms it was notified and will look into the incident | ABC News |
| 6 December | No ransomware group has claimed the attack | BleepingComputer |

## Who is Monash IVF?

Monash IVF Group is an ASX-listed fertility company that ABC News describes as Australia's second-largest fertility services provider, with a 19% share of the assisted reproduction market. It runs 23 clinics across mainland Australian capital cities and also operates in Malaysia, Singapore and Indonesia.

According to the AAP report carried by ABC, it recorded 20,010 IVF patient treatments in 2025/26. That figure counts treatments, not individual patients, so it is not a measure of how many people may be affected. BleepingComputer, citing a separate November 2026 ASX filing, reports annual revenue of about AUD 269.5 million.

<figure>
  <img src="/assets/images/experimental/monash-ivf-data-breach-december-2026-scale.svg" alt="Key figures for Monash IVF: 23 clinics, about 20,000 treatments a year, 19 percent market share" width="1200" height="675" loading="lazy">
  <figcaption>The size of the patient base explains the concern, but the number of people actually affected has not been established. Data: ABC News (AAP), Monash IVF ASX notice.</figcaption>
</figure>

The breach lands on a company that has had a difficult two years. ABC reports that in April 2025 Monash IVF disclosed that a Brisbane woman had been implanted with another couple's embryo, and that in June 2025 a patient at its Clayton clinic in Melbourne received the wrong embryo, which led to the resignation of the then chief executive. Dr Victoria Atkinson took over as chief executive in January 2026. Those were clinical errors, not cyber incidents; none of the sources reviewed here mentions an earlier Monash IVF cyberattack.

## How did attackers get into Monash IVF?

The company names two separate pathways into its IT environment: a successful social engineering attempt, and separate access through a website vulnerability. It has not said which came first, whether one led to the other, or when the access began.

Social engineering means manipulating a person into giving access, for example by phoning a help desk while posing as an employee, or tricking a staff member into entering credentials on a fake login page. A website vulnerability is a flaw in a public-facing web application that lets an outsider read data or run actions they should not be able to.

<figure>
  <img src="/assets/images/experimental/monash-ivf-data-breach-december-2026-two-pathways.svg" alt="Diagram of the two Monash IVF data breach entry pathways leading to copied patient data" width="1200" height="675" loading="lazy">
  <figcaption>Monash IVF describes two independent ways in, which means fixing the website alone does not close the incident. Data: Monash IVF ASX announcement.</figcaption>
</figure>

### Why two pathways matter

Two independent entry points change the response. Patching the website flaw closes one route, but a successful social engineering attempt usually means a person's account, session or approval was abused, and that has to be traced and revoked separately. The company says it has put additional security measures in place to further restrict access via the website vulnerability; it does not describe what it did about the social engineering route.

### What the company has not said

Monash IVF has not named the vulnerable website or software, the type of social engineering, the number of systems reached or how long the attackers were inside. It has not attributed the attack. BreachNews notes the company has not said when the access began or who is behind it.

## What data was taken in the Monash IVF hack?

The ASX notice describes two layers of exposure, both based on preliminary analysis:

- For some individuals, sensitive information including health and treatment information was accessed and copied.
- For some individuals, the data may also include names, contact details, dates of birth, government identifiers including Medicare numbers, and bank account and other financial details.

The careful wording, "some individuals" and "may include", means the company does not yet know which records belong to which group. It says it is working with external cyber and forensic experts to confirm the number and identity of the people affected, including the subset whose sensitive information was compromised.

### What was not affected

Monash IVF says the embryos, eggs and sperm it stores were not affected, that its clinics, laboratories and day hospitals are running normally, and that patients do not need to change any upcoming appointment or treatment. It also says it has found no evidence that the copied data has been published.

### Why fertility data is a high-value target

Fertility records combine three things criminals value: detailed health information, identity documents such as Medicare numbers, and, in this case, bank details. Health information about fertility treatment is also deeply personal, which makes it a strong lever for extortion of the company or, in the worst cases, of individuals. That is why patients should treat any unexpected contact about their treatment with suspicion.

## Who is behind the Monash IVF cyberattack?

No one has been named. The company has not attributed the attack, and BleepingComputer reported on 6 December 2026 that no ransomware group had claimed it at the time of writing. There is no leak-site listing in any of the reporting reviewed for this article.

That can change. Extortion groups often wait days or weeks before listing a victim, typically while they try to negotiate privately. A claim appearing later would not by itself prove who did it, but it would usually come with sample data and a deadline, which would change the risk for patients.

## How does it compare with the Genea IVF breach?

The obvious comparison is Genea, another major Australian fertility provider, which was breached in February 2025. A TechRadar report from that time notes that Genea, Monash IVF and Virtus together account for about 80% of the industry's revenue, so two of the three biggest players have now had patient data stolen in under two years.

| | Monash IVF (2026) | Genea (2025) |
|---|---|---|
| Detected | 1-2 December 2026 | 14 February 2025 (per Bitdefender) |
| First public sign | ASX trading halt, 3 December | Suspicious activity confirmed around 19-20 February |
| Entry point named | Social engineering plus a website vulnerability | Not stated by the company in the sources reviewed |
| Data | Health and treatment data; for some, IDs, Medicare numbers, bank details | Patient management system data incl. Medicare, insurance, medical history, test results |
| Financial data | May include bank account details for some | No evidence of card or bank numbers impacted, Genea said |
| Claimed by | No one as of 6 December | Termite ransomware, claiming about 700 GB |
| Data published | No evidence so far, company says | Genea said data appeared to be published on 26 February |
| Legal step | Regulators notified | Court injunction against use or publication |

Two differences stand out. Monash IVF says bank details may be involved, which Genea said was not the case for its patients. And Monash IVF named its entry points within days, while Genea's public statements focused on what was taken. The Genea case also shows what can happen next: The Record and Bitdefender both report that Termite published data despite Genea's court order. An injunction limits who can lawfully share the data; it does not stop criminals posting it.

Healthcare and patient data breaches have been a steady theme on this site. The [LifeStance breach](/experimental/lifestance-data-breach-redwire-patient-emails/) showed attackers emailing patients directly, and the [Pacific Blue Cross cyberattack](/experimental/pacific-blue-cross-cyberattack-claims-on-hold/) showed how long an insurer's operations can stall after an intrusion.

## Is social engineering the new front door?

Monash IVF has not described its social engineering attempt, so it is not possible to say what kind it was. But the pattern is familiar from other 2026 incidents. Voice phishing, where a caller impersonates staff or IT support, has been behind several large thefts this year; our analysis of [Com vishing attacks against IT help desks](/experimental/com-vishing-attacks-bling-libra-unit-42/) and the [Boston Scientific data breach](/experimental/boston-scientific-data-breach-vishing/) show how a single convincing call can open access to cloud and business systems.

The lesson for healthcare is that the help desk, the receptionist and the clinician's inbox are part of the attack surface, not only the servers.

## How do you check your exposure?

If you have been a Monash IVF patient, partner, donor or contact, you cannot yet check whether your records were in the copied data. The company says it will contact affected individuals directly once its investigation confirms who they are.

In the meantime, Monash IVF says updates will be posted on monashivf.com, and it has set up a support line on 1800 628 533. The OAIC, the Office of the Australian Information Commissioner, is Australia's privacy regulator; it confirmed to ABC that it was notified, and it will look at whether the company took reasonable steps to protect personal information.

## How can security teams detect this kind of attack?

Monash IVF has not published indicators of compromise or MITRE ATT&CK techniques. The two pathways it names map most closely to Phishing (T1566) or help desk impersonation for the social engineering route, and Exploit Public-Facing Application (T1190) for the website route; that mapping is ours, not the company's. Healthcare teams can look for both patterns in their own logs:

- **Identity provider and help desk logs:** password resets, MFA device changes or new MFA registrations shortly after a help desk call, especially outside normal hours or from new locations.
- **Sign-in logs:** a successful login followed by access to systems the user rarely touches, or impossible-travel patterns.
- **Web server and WAF logs:** unusual request patterns against public web applications, such as parameter tampering, path traversal attempts or high request rates from one source against patient-facing portals.
- **Database and file access logs:** large exports, bulk queries against patient tables or financial records, and reads of data sets by accounts that do not normally use them.
- **Egress monitoring:** unexpected outbound transfers to cloud storage or file-sharing services from servers that hold patient data.

The point of combining these sources is correlation: a single odd login or a single noisy web request is common, but both against the same data within days is the pattern this incident describes.

## What should defenders do now?

For healthcare and fertility providers reviewing their own exposure, in priority order:

1. **Harden help desk identity checks.** Require call-back to a known number or in-person verification before any password reset or MFA change for staff, and log every reset with the ticket it belongs to.
2. **Inventory public web applications.** List every patient portal, booking form and marketing site that touches internal data, confirm its patch level, and put it behind a web application firewall with logging you actually review.
3. **Separate patient and financial data.** Bank details and clinical records do not need to live in the same reachable data sets; segment them and restrict which service accounts can read both.
4. **Alert on bulk reads.** Set thresholds for exports and large queries against patient and payment tables, and route those alerts to someone on call.
5. **Rehearse the disclosure path.** Monash IVF moved from detection to an ASX notice in about two days. Listed companies should know in advance who decides on a trading halt and who drafts the notice.
6. **Prepare patient communications.** Publish one official channel for updates and warn patients early about phishing that uses the breach as a lure, as Monash IVF did.

## What are the open questions?

Several basic facts are still missing:

- **How many people are affected?** The company has not given a number, and the 20,010 treatments figure is not a proxy for it.
- **Which website and which flaw?** Without a product or CVE, other providers cannot check whether they share the weakness.
- **What was the social engineering?** A phone call to the help desk, a phishing email and an MFA fatigue attack each need a different fix.
- **When did access begin?** Detection on 1-2 December says nothing about how long the attackers were inside.
- **Will anyone claim it?** As of 6 December no group has, and the company has seen no evidence of publication.
- **What was the market impact?** BreachNews cites Reuters reporting a fall of about 5% in early trading, but that figure could not be confirmed in another source reviewed here.

## The bottom line

The Monash IVF data breach is confirmed: attackers used social engineering and a website vulnerability to copy health and treatment data, and for some patients Medicare numbers and bank details, from Australia's second-largest fertility provider. Nobody knows yet how many people are affected or who did it. Patients should treat any unexpected contact about their treatment as suspect, and healthcare security teams should assume both the help desk and the website are on an attacker's list.

## Sources

- [Monash IVF Group, ASX announcement: Material unauthorised data access, 4 December 2026](https://announcements.asx.com.au/asxpdf/20261204/pdf/077g9l9j6v30cd.pdf)
- [ABC News (AAP): Monash IVF in trading halt over 'material' data breach, 3 December 2026](https://www.abc.net.au/news/2026-12-03/monash-ivf-trading-halt-over/107456106)
- [ABC News: Sensitive data including bank details and health records stolen in Monash IVF hack, 4 December 2026](https://www.abc.net.au/news/2026-12-04/monash-ivf-data-breach/107460716)
- [BleepingComputer: Monash IVF data breach exposes fertility, patient data, 6 December 2026](https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/)
- [BreachNews: Monash IVF confirms hackers copied patient health and bank details, 4 December 2026](https://breachnews.com/breaches/monash-ivf-data-breach-patient-health-bank-details/)
- [Stocks Down Under: Monash IVF hit by major data breach](https://stocksdownunder.com/monash-ivf-asxmvf-data-breach/)
- [TechRadar: Top IVF firm says hackers accessed private data during cyber incident, 20 February 2025](https://www.techradar.com/pro/security/top-ivf-firm-says-hackers-accessed-private-data-during-cyber-incident)
- [The Record: Australian IVF provider Genea confirms hackers accessed patients' healthcare data, 26 February 2025](https://therecord.media/genea-australia-confirms-hackers-accessed-patient-data)
- [Bitdefender: 'Termite' claims attack on Australian IVF clinic Genea, 27 February 2025](https://www.bitdefender.com/en-us/blog/hotforsecurity/termite-attack-australia-ivf-clinic-genea)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
