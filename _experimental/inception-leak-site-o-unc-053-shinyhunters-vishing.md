---
title: "INCEPTION Leak Site: Is It ShinyHunters Under a New Name?"
short_title: "INCEPTION Leak Site"
description: "INCEPTION leak site explained: Okta ties it to O-UNC-053, a vishing crew that fed ShinyHunters, which listed AMD, PepsiCo and Cigna within days of launch."
date: 2026-12-01
order: 183
image: /assets/images/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing.png
image_alt: "INCEPTION leak site linked by Okta to the O-UNC-053 vishing cluster that once fed ShinyHunters"
tags: [INCEPTION leak site, O-UNC-053, ShinyHunters, vishing, Okta, data extortion, threat intelligence]
tldr:
  - "Okta assesses that O-UNC-053, a voice phishing cluster whose victims appeared on the ShinyHunters leak site from March to September 2026, has very likely moved its brand to a new leak site called INCEPTION."
  - "INCEPTION was first observed on 16 November 2026 and, per BreachNews, listed seven organisations within five days, including AMD, PepsiCo, Cigna Healthcare and Paychex. None had confirmed a breach."
  - "The crew calls staff as IT support, sends them to a lookalike SSO page that relays passwords and MFA codes, then steals SaaS data. Since late October its domains follow a 'legal' theme such as legal-company.com."
  - "INCEPTION denies any link to ShinyHunters. Okta says the kit cannot beat FastPass or FIDO2 passkeys, which makes phishing-resistant MFA the single most useful fix."
faq:
  - q: "What is the INCEPTION leak site?"
    a: "INCEPTION is a data leak site first seen on 16 November 2026 that publishes data allegedly stolen from companies to pressure them into paying. Okta links its listings to O-UNC-053, a vishing cluster whose victims previously appeared on the ShinyHunters leak site."
  - q: "Is INCEPTION the same as ShinyHunters?"
    a: "Not proven. Okta says O-UNC-053 very likely changed its brand affiliation from ShinyHunters to INCEPTION, but cannot say with high confidence whether the cluster runs the site or supplies data to another extortion actor. INCEPTION publicly denies being ShinyHunters."
  - q: "What is O-UNC-053?"
    a: "O-UNC-053 is Okta's name for a threat cluster active since March 2026 that uses voice phishing and a credential phishing kit to take over SSO accounts and steal data from SaaS applications."
  - q: "Which companies are listed on the INCEPTION leak site?"
    a: "BreachNews reported seven initial listings between 17 and 21 November 2026: AMD, PepsiCo, Cigna Healthcare, Paychex, Henry Schein, AutoZone and Lucid Motors. None had confirmed a breach, and Okta says it cannot validate the published data."
  - q: "What do O-UNC-053 phishing domains look like?"
    a: "Since late October 2026 Okta has seen a legal theme: legal-company.com, legaldept-company.com, company.legal and company-legal.com. The theme changes roughly every four to six weeks."
  - q: "Can passkeys stop O-UNC-053 vishing attacks?"
    a: "Okta says the phishing kit cannot bypass phishing-resistant methods such as Okta FastPass and FIDO2 or WebAuthn passkeys, because those factors are bound to the real site and cannot be relayed from a fake page."
  - q: "How do I check if my company was targeted by O-UNC-053?"
    a: "Search DNS, proxy, email and identity provider logs for your company name combined with the legal-themed patterns, check new domain registrations that embed your brand, and review sign-ins from the hosting networks Okta lists."
---

Seven company names appeared on a brand-new extortion site within five days of its launch, and Okta says several of them had lookalike "legal" domains registered against them 6 to 19 days earlier. The site calls itself INCEPTION, and its first public statement was a flat denial: it is not ShinyHunters.

In short: the INCEPTION leak site is a data extortion site first seen on 16 November 2026 that Okta links, with an assessment of "very likely", to O-UNC-053, a voice phishing (vishing) crew whose victims were published on the ShinyHunters leak site until that site went dark after arrests in September. Whether the same people run INCEPTION, or simply sell to it, is still open.

* TOC
{:toc}

## What is the INCEPTION leak site?

INCEPTION is a data leak site (DLS), meaning a website where an extortion group posts victims' names and stolen files to pressure them into paying. Okta Threat Intelligence first observed it on 16 November 2026 and described it in a threat advisory published on 23 November by Moussa Diallo and Katie Nickels.

According to BreachNews, the site grouped its first listings under a heading called "Chapter 1", marked each one as leaked, and showed the payment deadlines as expired. The site gives no ransom amounts in any of the coverage reviewed for this article.

Okta's interest is not the site itself but who feeds it. Several of the organisations INCEPTION named were targets for which Okta had already seen O-UNC-053 phishing infrastructure registered, between 6 and 19 days before the listing appeared.

<figure>
  <img src="/assets/images/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing-timeline.svg" alt="Timeline from O-UNC-053's first vishing in March 2026 to the INCEPTION leak site in November." width="1200" height="675" loading="lazy">
  <figcaption>The crew kept registering domains during the two-month gap when no leak site published its victims. Data: Okta.</figcaption>
</figure>

## What is O-UNC-053?

O-UNC-053 is Okta's name for a threat cluster, an uncategorised group of activity that Okta tracks by shared infrastructure and behaviour rather than by a confirmed identity. Okta says it has been active since March 2026 and specialises in multi-stage social engineering: voice phishing followed by account takeover.

Okta lists eleven sectors it has targeted: technology, healthcare, biotechnology, financial services, insurance, entertainment, gaming, retail, transportation, hospitality and legal. That breadth suggests the crew picks victims by the value of their SaaS data, not by industry.

### How was O-UNC-053 tied to ShinyHunters?

From March to September 2026, organisations targeted by O-UNC-053 appeared on the ShinyHunters leak site between 1 and 28 days after Okta saw phishing domains registered against them. Okta says the exact relationship is unclear and may have involved an agreement between operators. It also assesses that the ShinyHunters site operators almost certainly worked with several intrusion crews, not just this one.

That matters for defenders reading headlines. "ShinyHunters" has become a brand that several crews posted under, which is the same pattern Unit 42 described when it split [Com vishing attacks across seven groups](/experimental/com-vishing-attacks-bling-libra-unit-42/).

## Why did the ShinyHunters leak site go offline?

Okta links the change to arrests in September 2026. Its advisory cites two arrests of individuals it describes as allegedly affiliated with ShinyHunters, on 15 and 29 September, and notes that the ShinyHunters site went offline in late September. CyPro gives the same two dates.

The sources do not agree on the count. The Hacker News reports that three alleged members were arrested, while BreachNews refers to two. None of the articles reviewed here names the arresting agency in its own text.

What happened next is the interesting part. Okta found no O-UNC-053 victims on any leak site from early September to early November, yet the crew kept registering new phishing domains. Registrations had peaked in August and fell through September and October. Okta says the drop "may be indicative" of disruption from the arrests, which is a hypothesis, not a finding.

## How does an O-UNC-053 vishing attack work?

The attack needs no malware and no software vulnerability. It needs a phone call, a convincing domain and a user willing to read out a code. Okta describes these stages:

1. **Register a lookalike domain.** Usually on or within a day of the campaign, and in several cases on the same day as the phone call.
2. **Call the employee.** The caller poses as support staff and pushes an urgent password reset.
3. **Phish the SSO login.** The kit first takes the username and password, then asks for MFA. The caller talks the user through sharing a one-time passcode or approving a push notification.
4. **Enter SaaS applications.** With the stolen single sign-on (SSO) session, the operators reach the company's cloud apps.
5. **Exfiltrate data.** Sensitive records are pulled out of those SaaS apps.
6. **Extort.** The victim is threatened with publication on a leak site, now INCEPTION.

<figure>
  <img src="/assets/images/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing-attack-chain.svg" alt="Six-step chain from a lookalike domain and phone call to SaaS data theft and extortion." width="1200" height="675" loading="lazy">
  <figcaption>Every step abuses a person or a legitimate login, so there is no exploit to patch. Data: Okta.</figcaption>
</figure>

### What infrastructure does the crew use?

Okta says the domains are mostly registered through NICENIC, with Spaceship, Tucows and NameSilo also used. They sit behind Cloudflare nameservers, use WHOIS privacy, and the phishing pages are fronted by Cloudflare (AS13335). Cloudflare challenges block automated scanners, which is why Okta says the current kit has not been analysed in depth.

For recent account takeovers, Okta also names three hosting networks: Internet Utilities Na LLC (AS19318), 1337 Services GmbH (AS210558) and Talon Ops LLC (AS399486).

### What do the "legal" phishing domains look like?

Since late October 2026 the theme has been legal departments. Okta lists four patterns:

| Pattern | Example shape |
|---|---|
| legal-&lt;target&gt;.com | legal-company.com |
| legaldept-&lt;target&gt;.com | legaldept-company.com |
| &lt;target&gt;.legal | company.legal |
| &lt;target&gt;-legal.com | company-legal.com |

Earlier waves used help desk, support and claims themes, according to BreachNews and Saasment, and Okta says the theme rotates roughly every four to six weeks. The Hacker News reports that Unit 42 counted more than 70 legal-themed domains since October, each built for one target.

The counts vary by researcher. BreachNews says ReversingLabs analysed 21 confirmed malicious domains, while CyPro reports 21 confirmed plus 41 high-confidence ones. ReversingLabs also says, per BreachNews, that the shared infrastructure points to dozens of targets not yet named on any leak site.

## Which companies are listed on INCEPTION?

BreachNews reported seven listings between 17 and 21 November 2026. The data volumes below are the site's own claims; BreachNews says it did not download any files, and Okta says it is unable to validate whether published data is authentic.

| Organisation | Listed | Claimed data (per BreachNews) |
|---|---|---|
| AMD | 17 Nov | 57 GB, IT tickets and runbooks |
| PepsiCo | 17 Nov | 72 MB file, 500,000+ directory records |
| Cigna Healthcare | 17 Nov | 9 GB |
| Paychex | 17 Nov | 68 GB, SSN and bank files for about 300 people |
| Henry Schein | 17 Nov | 189 GB |
| AutoZone | 19 Nov | 22 GB |
| Lucid Motors | 21 Nov | 58 GB |

As of 24 November, BreachNews said none of the seven had made a public statement, and CyPro reported no confirmations. BreachNews also notes that Lucid disclosed an unrelated vendor incident in August, with no sign of a link. A leak site listing is an accusation, not proof of a breach.

<figure>
  <img src="/assets/images/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing-claimed-data.svg" alt="Bar chart of unverified data volumes INCEPTION claims for six listed companies." width="1200" height="675" loading="lazy">
  <figcaption>Claimed volumes range from 9 GB to 189 GB, and none has been independently verified. Data: BreachNews.</figcaption>
</figure>

## What does INCEPTION say about ShinyHunters?

INCEPTION posted a denial within about a day of Okta's advisory. The Hacker News and BreachNews both quote it opening with "We are not ShinyHunters." The group says it operates independently, with its own members and goals.

Per BreachNews, the statement argues that what it shares with the past is only "plumbing": commodity registrars, a CDN and overlapping targets. That is a fair point as far as it goes. NICENIC and Cloudflare are used by thousands of unrelated actors.

Okta's case is stronger than shared plumbing, though. It rests on the same domain patterns and timing applied to specific companies that then appeared on the new site. That is why Okta says "very likely" about the rebrand but stops short of saying who runs INCEPTION.

### Comparison: three ways a crew can relate to a leak site

| Model | What it means | Fits O-UNC-053? |
|---|---|---|
| Crew runs its own site | Same people intrude and extort | Possible, not confirmed by Okta |
| Crew supplies a brand | Intrusion crew hands data to a DLS operator | How Okta reads the ShinyHunters period |
| Unrelated reuse | New group copies a known style | Contradicted by Okta's target-level overlaps |

This split between intrusion crews and extortion brands is not new. Darknet forum fragmentation after takedowns produced the same churn, as covered in [darknet forums after XSS](/experimental/darknet-forums-fragmenting-xss-ramp-breachforums/).

## Who is affected and how do you check exposure?

Any organisation that uses SSO for SaaS apps and lets staff approve MFA by code or push is in scope. The eleven sectors Okta lists cover most large enterprises.

To check exposure:

- **Search DNS and proxy logs** for any domain that combines your brand with "legal", "legaldept", "helpdesk", "support" or "claims".
- **Watch new domain registrations** that embed your company name, especially through NICENIC with Cloudflare nameservers.
- **Ask the help desk** whether staff have reported calls about urgent password resets since October.
- **Review identity provider logs** for sign-ins and MFA changes from AS19318, AS210558 and AS399486.

<figure>
  <img src="/assets/images/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing-by-the-numbers.svg" alt="Four figures on O-UNC-053: listing gap, domain theme rotation, legal domains and sectors." width="1200" height="675" loading="lazy">
  <figcaption>A gap of under three weeks from domain to listing leaves little time to react after the call. Data: Okta, Unit 42 via The Hacker News.</figcaption>
</figure>

## How do you detect O-UNC-053 activity?

Okta maps the activity to three MITRE ATT&CK techniques: T1566 Phishing, T1078 Valid Accounts and T1665 Hide Infrastructure. Its full indicator list sits in the Okta Trust Center for customers, so the useful public detections are behavioural.

### Log sources and signals

| Log source | What to look for |
|---|---|
| Identity provider | Password reset followed within minutes by a new MFA factor or a sign-in from a new ASN |
| DNS and web proxy | Lookups of brand plus "legal" domains, especially newly registered ones |
| Email gateway | Links to those domains, which may precede or follow the call |
| SaaS audit logs | Bulk exports, report downloads or API pulls by a user who just reset credentials |
| Help desk and phone records | Inbound calls about urgent resets that the user did not request |

The strongest single signal is sequence: a phone-driven reset, then a fresh session from unfamiliar hosting, then unusual data access in a SaaS app. That chain is short, so alerts must fire in minutes, not in a weekly report.

## How do you stop these vishing attacks?

Okta's recommendations, adapted beyond Okta products, in priority order:

1. **Enforce phishing-resistant MFA.** Okta says the kit cannot bypass FastPass or FIDO2/WebAuthn passkeys, because those factors check the real domain. This removes the core of the attack.
2. **Restrict sensitive apps to managed devices.** Require EDR-protected, managed endpoints for high-value SaaS so a stolen session from an attacker laptop fails.
3. **Block or step up rare networks.** Deny or demand stronger assurance for sign-ins from anonymising proxies and unusual ASNs, including the three Okta lists.
4. **Use behaviour-based risk checks.** Step up or deny sign-ins that break a user's normal pattern.
5. **Hunt for lookalike domains.** Monitor registrations containing your brand and file takedown requests where they abuse trademarks.
6. **Train for the phone, not just email.** Tell staff that IT will never ask them to read out a code or approve a push they did not start.
7. **Let users report fast.** Turn on end-user security notifications and a one-click way to report suspicious activity.

Step 1 is the only one that breaks the technique itself. The rest reduce damage once a code has been handed over. The [Boston Scientific vishing breach](/experimental/boston-scientific-data-breach-vishing/) shows how long data theft can run when the first step succeeds.

## What is still unknown?

- **Who runs INCEPTION.** Okta will not say with high confidence whether O-UNC-053 operates it or supplies it.
- **Whether the data is real.** Okta cannot validate it, and no listed company has confirmed a breach in the sources reviewed.
- **How many arrests there were.** Okta and BreachNews say two; The Hacker News says three.
- **How big the crew's reach is.** Domain counts range from 21 to more than 70 depending on the researcher and the method.
- **What the current kit does in detail.** Cloudflare challenges have kept scanners out.
- **Later listings.** BreachNews links further listings, such as GoDaddy and Walmart, that were not verified for this article.

## The bottom line

The INCEPTION leak site shows that arrests can take down a brand without stopping the crew behind the phone calls. Okta's evidence ties O-UNC-053's targets to the new site, but who runs it remains open. For defenders the answer does not depend on the name: phishing-resistant MFA and fast alerts on reset-then-export sequences break this attack.

## Sources

- Okta Threat Intelligence, [Former ShinyHunters-affiliated cluster O-UNC-053 moves to new INCEPTION leak site](https://www.okta.com/blog/threat-intelligence/former_shinyhunters_cluster_moves_to_new_inception_site/), 23 November 2026
- The Hacker News, [Okta Links ShinyHunters-Associated Vishing Group to New INCEPTION Data Leak Site](https://thehackernews.com/2026/11/okta-links-shinyhunters-associated.html), 24 November 2026
- BreachNews, [INCEPTION Leak Site Claims AMD, PepsiCo and Cigna as Okta Links It to Former ShinyHunters Vishing Crew](https://breachnews.com/breaches/inception-extortion-leak-site-okta-shinyhunters-vishing/), 24 November 2026
- CyPro, [INCEPTION Leak Site Claims Seven Victims](https://cypro.co.uk/insights/cyber-bulletins/inception-leak-site-names-seven-alleged-victims/), 23 November 2026
- Saasment, [A vishing cluster linked to ShinyHunters is listing stolen data as INCEPTION](https://www.saasment.com/news/inception-vishing-leak-site), 24 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
