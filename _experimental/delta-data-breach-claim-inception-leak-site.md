---
title: "Delta Data Breach Claim: What Inception Says It Stole"
short_title: "Delta Breach Claim"
description: "Delta data breach claim: Inception lists 144 GB it says holds 138,594 passport numbers, plus Hilton, Vail, Roche and Texas Roadhouse. None is confirmed yet."
date: 2026-12-03
order: 259
image: /assets/images/experimental/delta-data-breach-claim-inception-leak-site.png
image_alt: "Delta data breach claim on the Inception leak site alongside Hilton, Vail Resorts, Roche and Texas Roadhouse"
tags: [Delta data breach, Inception leak site, data extortion, vishing, Okta, ransomware, threat intelligence]
tldr:
  - "On the evening of 2 December 2026 the Inception extortion group listed Delta Air Lines, Hilton, Vail Resorts, Texas Roadhouse and Roche on its leak site, each with a 4 December deadline."
  - "For Delta it claims 144 GB, including 138,594 passport numbers, 982 full card numbers and about 1.16 million SkyMiles IDs. Delta had not commented and nobody has verified the files."
  - "Inception claims data theft only, no encryption. Okta links the site to a vishing crew, O-UNC-053, that phishes SSO logins over the phone, but no source shows how these five were breached."
  - "ReversingLabs lists legal-delta[.]com as a high-confidence lookalike domain, without evidence it was used. Customers should expect breach-themed phishing; companies should move to phishing-resistant MFA."
faq:
  - q: "Was Delta Air Lines hacked in December 2026?"
    a: "It is not confirmed. On 2 December 2026 the Inception extortion group listed Delta on its leak site and claimed 144 GB of data, but Delta had not commented and no researcher had verified the files as of 3 December."
  - q: "What data does Inception claim to have from Delta?"
    a: "The group claims about 433,000 customer contact records, 138,594 passport numbers, 982 full card numbers, about 1.16 million SkyMiles IDs, 53,712 employee records and about 127,000 internal documents. These are the group's own figures."
  - q: "What is the Inception ransomware group?"
    a: "Inception is a data extortion group whose leak site appeared in mid-November 2026. It posts stolen files rather than encrypting systems. Okta assesses that a former ShinyHunters-linked vishing cluster, O-UNC-053, very likely moved its victims to this site."
  - q: "Which companies did Inception list on 2 December 2026?"
    a: "Delta Air Lines, Hilton Hotels and Resorts, Vail Resorts, Texas Roadhouse and F. Hoffmann-La Roche. Ransomware.live counted 20 Inception victims in total by 3 December."
  - q: "Is the Delta data breach related to ShinyHunters?"
    a: "Not proven. Okta links Inception to a cluster whose victims used to appear on the ShinyHunters site, and Inception denies being ShinyHunters. No source ties the Delta listing to a specific intrusion method."
  - q: "What should Delta customers do now?"
    a: "Treat emails, texts or calls about a Delta breach, refund or frozen SkyMiles account as suspicious, sign in only by typing the address, change reused passwords, turn on two-step verification and watch card statements."
  - q: "Did Inception encrypt Delta's systems?"
    a: "No such claim was made. BreachNews notes that Inception does not claim encryption at any of the five companies; the listings describe data theft only."
---

An extortion group says it holds the passport numbers of 138,594 Delta Air Lines travellers, and it gave the airline until 4 December to get in touch. As of 3 December, Delta had said nothing, and nobody outside the group had seen the files.

In short: the Delta data breach claim comes from Inception, a data extortion group that listed Delta, Hilton, Vail Resorts, Texas Roadhouse and Roche on its leak site on the evening of 2 December 2026, first reported that day by BreachNews and Ransomware.live. It claims 144 GB from Delta alone. None of the five companies has confirmed a breach, so this is a claim, not a proven incident.

* TOC
{:toc}

## Was Delta Air Lines really breached?

Nobody can say yet. The only evidence is the group's own listing, which BreachNews, Ransomware.live and DeXpose all describe the same way, and all three say they could not verify it.

Ransomware.live first saw the Delta listing at 23:53 UTC on 2 December, which matches BreachNews spotting it at about 6:55 PM Eastern. BreachNews adds that the site itself dates the posts 3 December, so even the listing date differs by source.

A leak-site listing is a pressure tactic. It tells the victim, and the public, that the group wants contact. Some listings turn out to be real, some are exaggerated, and some are old data repackaged. Ransomware.live flags Inception as an emerging group whose claims should be treated with caution.

## What is the Inception leak site?

A data leak site (DLS) is a website, usually on Tor, where an extortion group names victims and threatens to publish their files. Inception's site appeared in mid-November 2026: Okta and BreachNews date it to 16 November, while ReversingLabs and Ransomware.live first recorded listings on 17 November.

Inception does not claim to encrypt anything. Every listing describes stolen files, a deadline and a demand to make contact over Tox, an encrypted messenger. No ransom amount appears in any listing covered here.

We covered the site's launch and its link to a former ShinyHunters vishing crew in [our explainer on the INCEPTION leak site](/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing/). This article covers what is new: the 2 December batch, which moved the group from tech and retail names to an airline, a hotel chain, a ski operator, a restaurant chain and a pharmaceutical giant.

### How fast has the list grown?

Ransomware.live counted 20 Inception victims by 3 December, 18 of them in the United States, one in Switzerland and one in Canada. Six were added in December alone.

<figure>
  <img src="/assets/images/experimental/delta-data-breach-claim-inception-leak-site-timeline.svg" alt="Timeline of Inception leak site listings from AMD on 17 November to Delta on 2 December." width="1200" height="675" loading="lazy">
  <figcaption>The group went from seven names to twenty in under two weeks, with its largest batch on 2 December. Data: Ransomware.live, ReversingLabs, BreachNews.</figcaption>
</figure>

| Date (discovered) | Companies listed | Source |
|---|---|---|
| 17 Nov 2026 | AMD, PepsiCo, Cigna Healthcare, Paychex, Henry Schein | ReversingLabs, Ransomware.live |
| 19 to 21 Nov | AutoZone, Lucid Motors | ReversingLabs |
| 26 Nov | GoDaddy, McDonald's, Mattel, Verisk, Restaurant Brands International, Paramount | Ransomware.live |
| 30 Nov to 1 Dec | Walmart, Costco | BreachNews, Ransomware.live |
| 2 Dec | Delta, Hilton, Vail Resorts, Texas Roadhouse, Roche | BreachNews, Ransomware.live |

Two details show how loose these lists are. BreachNews says Paramount had already disappeared from the site by 28 November, and it dates Restaurant Brands International to 25 November rather than 26.

## What does Inception claim it stole from Delta?

The Delta listing claims 144 GB in 108,964 files. According to BreachNews, which summarised the group's description, the set includes:

- about 433,000 customer records with names, emails and phone numbers
- 138,594 passport numbers, 80,745 of them with what the group calls full identity records
- 982 full payment card numbers
- 109,793 gift card or eCredit numbers
- about 1.16 million SkyMiles IDs and about 395,000 booking codes
- about 95,000 sensitive customer support entries
- 53,712 employee records
- about 127,000 internal documents, including payroll files, credential vault procedures and 10 GB of packet captures

Ransomware.live describes the vault material as CyberArk credential procedures; BreachNews calls it password vault procedures. CyberArk is a privileged access management product that stores and rotates administrator passwords, so documents about it are useful to an attacker planning a return visit.

<figure>
  <img src="/assets/images/experimental/delta-data-breach-claim-inception-leak-site-delta-claimed-records.svg" alt="Four headline figures Inception claims from Delta, from SkyMiles IDs to full card numbers." width="1200" height="675" loading="lazy">
  <figcaption>Passport numbers and SkyMiles IDs are the figures customers should care about most, if the claim holds. Values rounded. Data: BreachNews.</figcaption>
</figure>

### Why is a small number of card records telling?

982 full card numbers out of hundreds of thousands of customer records points away from a payment system compromise. A payment database would yield far more. A small count fits data that leaked into support tickets, emails or shared files, which is also where packet captures and procedure documents tend to live. That is an inference from the claimed mix, not a finding by any source.

## What about Hilton, Vail, Texas Roadhouse and Roche?

The other four listings carry the same 4 December deadline and the same "warning" status, meaning the files had not yet been published.

| Company | Claimed size | Files | Main claimed contents |
|---|---|---|---|
| Vail Resorts | 270 GB | 154,595 | 120,000+ employee pay records, 329,000+ customer emails, 1,798 password reset emails, BI extracts, wiki pages |
| F. Hoffmann-La Roche | 169 GB | 406,147 | 3,061,816 unique people, about 2.89 million of them patients |
| Delta Air Lines | 144 GB | 108,964 | passports, cards, SkyMiles IDs, employee and internal files |
| Hilton Hotels and Resorts | about 101 GB | about 43,000 | mostly OneDrive files and a 120,000-row Salesforce customer export |
| Texas Roadhouse | 70 GB | 5,132 | 57 million orders, 27.4 million customer profiles, about 18,300 card tokens, 40 GB of OneDrive |

The Roche figures come from both BreachNews and DeXpose, which quotes the group's description of a persons file holding 3,534,580 records. The Hilton listing does not claim guest passport or payment data.

<figure>
  <img src="/assets/images/experimental/delta-data-breach-claim-inception-leak-site-claimed-data-size.svg" alt="Bar chart comparing data volumes Inception claims from Vail, Roche, Delta, Hilton and Texas Roadhouse." width="1200" height="675" loading="lazy">
  <figcaption>Volume is not impact: Texas Roadhouse is the smallest claim by size but the largest by customer count. Data: BreachNews, Ransomware.live.</figcaption>
</figure>

### What do the listings have in common?

Three listings mention OneDrive or Salesforce exports. Earlier Inception listings did the same: BreachNews reports that the Costco listing claims files from compromised Google Drive data, and the McDonald's listing points to AWS storage, GitHub, Confluence and Jira. These are SaaS and cloud collaboration stores, reachable with a single stolen login, not on-premises servers.

## How does Inception get in?

No source explains how any of the five December companies was breached. BreachNews says the timing and method are not disclosed for any of them, and that there is no public evidence the vishing method below was used here.

What exists is research on who feeds the site. Okta Threat Intelligence, in an advisory published 23 November 2026, assesses that a cluster it tracks as O-UNC-053 "very likely" moved its victims from the ShinyHunters leak site to Inception. Okta also says it cannot assess with high confidence whether the cluster runs the site or sells to it, and it cannot validate the published data.

### What is vishing, and how does O-UNC-053 use it?

Vishing is voice phishing: an attacker phones a target and talks them into giving up access. Okta describes this sequence:

1. Register a lookalike domain, often on the day of the campaign.
2. Call an employee while posing as IT support and push an urgent password reset.
3. Send the employee to a fake single sign-on (SSO) page that captures the password.
4. Talk the employee through reading out a one-time code or approving a push prompt.
5. Use the SSO session to reach connected SaaS apps and pull data out.
6. Extort the company through the leak site.

Okta maps this to three MITRE ATT&CK techniques: T1566 Phishing, T1078 Valid Accounts and T1665 Hide Infrastructure.

### Is there a Delta lookalike domain?

Yes, but with a caveat. ReversingLabs, in research published 23 November, sorted suspected lure domains into tiers. Its confirmed tier holds 21 domains with direct evidence of the SSO phishing kit. legal-delta[.]com sits in its high-confidence tier of 41 domains, which match the naming, timing and registrar patterns but lack evidence of active SSO targeting.

ReversingLabs does not say Delta was phished. It found the high-confidence names, which also include legal-cigna, legal-openai and legal-netflix, showed dozens of corporate targets that had not yet appeared on the leak site. Delta has since appeared there, which makes the domain worth checking, not proof of cause.

## How do you read a leak-site claim like this?

A listing moves through stages, and at each stage the picture can change. For the 2 December five, the process had only reached the first step.

<figure>
  <img src="/assets/images/experimental/delta-data-breach-claim-inception-leak-site-claim-lifecycle.svg" alt="Five-stage flow from a leak-site warning listing to an independently verified breach." width="1200" height="675" loading="lazy">
  <figcaption>Delta and the other four were still at stage one on 3 December. Data: BreachNews, Ransomware.live.</figcaption>
</figure>

### What happened with earlier Inception listings?

The earlier listings show both how far these claims can go and how unclear they stay:

| Earlier listing | What happened next, per BreachNews |
|---|---|
| GoDaddy (37.5 GB) | Told reporters it was investigating; researchers said file timestamps look like 2020 to 2024, suggesting an old backup |
| Walmart (58 GB) | Files marked leaked; no customer or card data claimed; no comment from Walmart |
| Costco (about 38 GB) | 134,208 email addresses claimed; no card or prescription data claimed; no comment |
| First seven (AMD to Lucid) | All marked leaked; none had confirmed a breach by 24 November |

The pattern so far: data does get posted after the deadline, companies rarely confirm quickly, and the content is often corporate documents rather than the customer databases the headlines suggest. For a recent case where a victim did confirm after a group's claim, see our report on [the Accenture and Foxconn breach confirmations](/experimental/accenture-breach-inc-ransom-foxconn-whitearmor/).

## Who is affected and how do you check exposure?

If the Delta claim is genuine, the people most exposed are travellers whose passport numbers, booking codes or SkyMiles IDs sit in the files, and Delta staff in the employee records. Nobody can check this yet: no notification has been issued and the files were not public as of 3 December.

What is certain is that breach headlines trigger phishing. BreachNews warns customers of all five companies to be wary of messages about a breach, a refund, a frozen loyalty account or a booking problem.

### What should customers do now?

- Treat any Delta, Hilton, Vail or Texas Roadhouse breach message as suspicious, especially one that quotes your booking or passport details.
- Open the airline or hotel app or type the address yourself; never use a link in the message.
- Change reused passwords and turn on two-step verification for SkyMiles, Hilton Honors and Epic Pass accounts.
- Watch card statements for unfamiliar charges.

## How do defenders detect this kind of intrusion?

For security teams, the useful lesson is not Delta's specific case but the access path Okta and ReversingLabs describe, which leaves traces in identity and network logs.

### Log sources and signals

- **Identity provider logs:** password resets or new MFA enrolments shortly followed by sign-ins from unfamiliar networks. Okta names AS19318, AS210558 and AS399486 as hosting used in account takeovers.
- **DNS and web proxy logs:** lookups of domains that pair your brand with "legal", "legaldept" or a .legal ending. ReversingLabs advises hunting from 21 October 2026 onward.
- **Certificate transparency logs:** new certificates for brand-plus-legal names.
- **SaaS audit logs:** bulk downloads from OneDrive, SharePoint, Google Drive or Salesforce exports soon after a reset.
- **Help desk records:** reset requests that came by phone without a callback to a known number.

ReversingLabs notes the lure domains have no mail records, so email filtering will not catch them. Okta keeps its full indicator list on its Trust Center for customers; link to the source reports below for details.

## How do you stop it?

Both research teams agree on the first fix. Listed by impact:

1. **Enforce phishing-resistant MFA** for SSO and admin accounts: FIDO2 security keys, passkeys or Okta FastPass. Okta says the kit cannot defeat these, because they are bound to the real site.
2. **Change help desk procedure** so password and MFA resets require identity checks and a callback through a known number.
3. **Brief staff** that IT or legal never asks for one-time codes, and that urgent "legal" or "compliance" sign-in requests are a red flag.
4. **Restrict sign-ins** to managed devices and block anonymising proxies and suspect hosting networks.
5. **Alert on MFA changes** and on reset-then-export sequences in SaaS apps.
6. **Monitor and take down** new brand-plus-legal domains, and block them at DNS and proxy.

If you confirm activity, revoke sessions and reset credentials for affected accounts. The [Boston Scientific vishing breach](/experimental/boston-scientific-data-breach-vishing/) shows what happens when step one fails.

## What is still unknown?

- **Whether the Delta data is real.** No company, researcher or outlet had seen the files by 3 December.
- **How old it is.** GoDaddy's files looked years old; the Delta set may or may not be current.
- **How access was gained.** The vishing link is about the group, not proven for these five.
- **Who runs Inception.** Okta will not say with high confidence, and Inception denies being ShinyHunters.
- **What happens on 4 December.** Earlier listings were published after their deadlines.

## The bottom line

The Delta data breach is, for now, a claim on an extortion site, backed by detailed numbers but by no confirmation. Inception has listed 20 large companies in 16 days, and its earlier files did get posted. Customers should expect breach-themed phishing now; companies should assume the phone call, not the firewall, is the weak point.

## Sources

- BreachNews, [Inception Claims Delta Air Lines Passport and Card Data](https://breachnews.com/breaches/delta-hilton-roche-inception-leak-site-claim/), 2 December 2026
- Ransomware.live, [Victim: Delta Air Lines, Inc.](https://www.ransomware.live/id/RGVsdGEgQWlyIExpbmVzLCBJbmMuQEluY2VwdGlvbg) and [Group: Inception](https://www.ransomware.live/group/inception), accessed 3 December 2026
- DeXpose, [Inception Ransomware Group Compromises Delta Air Lines](https://www.dexpose.io/inception-ransomware-group-compromises-delta-air-lines/) and [Inception Group Targets F. Hoffmann-La Roche AG](https://www.dexpose.io/inception-group-targets-f-hoffmann-la-roche-ag-in-ransomware-attack/), 3 December 2026
- Okta Threat Intelligence, [Former ShinyHunters-affiliated cluster O-UNC-053 moves to new INCEPTION leak site](https://www.okta.com/blog/threat-intelligence/former_shinyhunters_cluster_moves_to_new_inception_site/), 23 November 2026
- ReversingLabs, [SSO Vishing Campaign Associated with Emerging Inception Extortion Group](https://www.reversinglabs.com/blog/threat-researchers-notebook-sso-vishing-campaign-associated-with-emerging-inception-extortion-group), 23 November 2026
- BreachNews, [INCEPTION Claims AMD, PepsiCo, Cigna in Vishing Extortion](https://breachnews.com/breaches/inception-extortion-leak-site-okta-shinyhunters-vishing/), 24 November 2026
- BreachNews, [GoDaddy Inception leak site claim](https://breachnews.com/breaches/godaddy-inception-leak-site-data-claim/), [Walmart Inception leak site claim](https://breachnews.com/breaches/walmart-inception-leak-site-claim/) and [Costco Inception leak site claim](https://breachnews.com/breaches/costco-inception-leak-site-claim/), 29 November to 1 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
