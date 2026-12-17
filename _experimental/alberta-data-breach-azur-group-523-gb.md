---
title: "Alberta Data Breach: 'No Evidence' to Confirmed in 2 Days"
short_title: "Alberta Data Breach"
description: "Alberta data breach: the province said 'no evidence' on 14 December, then confirmed personal data was accessed. Azur Group claims 523 GB of government files."
date: 2026-12-17
order: 452
image: /assets/images/experimental/alberta-data-breach-azur-group-523-gb.png
image_alt: "Alberta data breach confirmed after the Azur Group claimed 523 GB of government data"
tags: [Alberta data breach, Azur Group, data extortion, government cyberattack, Azure storage, Canada cybersecurity]
tldr:
  - "On 16 December 2026, Alberta's Technology and Innovation Minister Nate Glubish confirmed that some personal information of Albertans was accessed in a cybersecurity incident, two days after his office said there was no evidence of a breach."
  - "The confirmation followed a 12 December listing by a new extortion crew, Azur Group, which claims 523 GB of Alberta government data, including 415 GB from 26 Microsoft Azure storage accounts."
  - "The government has not named Azur, said how many people are affected, what data was taken, or how the attackers got in. Azur's claims are unverified."
  - "Azur appeared on 8 December, steals data without encrypting systems, and also lists Michaels and Enjo.ai as victims, according to Ransomnews."
faq:
  - q: "Was the Alberta government hacked?"
    a: "Yes. On 16 December 2026, Technology and Innovation Minister Nate Glubish said in a statement on X that some personal information of Albertans was accessed in a cybersecurity incident affecting government IT systems."
  - q: "Who is behind the Alberta data breach?"
    a: "The government has not attributed the incident. A data theft and extortion group called Azur Group listed 'State of Alberta (Canada)' on its leak site on 12 December 2026 and claims 523 GB of data, but the province has not confirmed that Azur is responsible."
  - q: "What data was stolen in the Alberta data breach?"
    a: "The government has only said that some personal information was accessed. Azur's listing claims a wildfire database, HR and finance records including employee earnings, aviation contracts, Oracle and SQL Server databases, and a GitHub backup. None of that has been verified."
  - q: "Why did Alberta say there was no evidence of a breach?"
    a: "On 14 December, the minister's office said there was no evidence confirming that Albertans' information was breached while it investigated Azur's claim with the Canadian Centre for Cyber Security. Two days later the government confirmed personal information had been accessed."
  - q: "How many Albertans are affected by the data breach?"
    a: "The government has not said. It has promised to notify affected individuals directly and give them guidance on how to protect themselves."
  - q: "What is Azur Group?"
    a: "Azur Group is a data theft and extortion crew whose first leak-site listing was recorded on 8 December 2026. According to Ransomnews, it copies data from cloud storage and posts victims with short deadlines rather than encrypting systems."
  - q: "Do I need to do anything if I live in Alberta?"
    a: "Wait for an official notice from the government, and treat any unexpected message about the breach as a possible scam. Do not click links or share passwords or codes, and watch bank and credit activity."
  - q: "Is the Alberta breach related to Azure?"
    a: "Azur's listing claims 415 GB came from 26 Microsoft Azure storage accounts. The government has not said whether Azure storage was involved or how access was gained, so a link to any Azure flaw is unconfirmed."
---

On Monday 14 December 2026, Alberta's government said there was no evidence that residents' information had been breached. On Wednesday it said the opposite: some personal information of Albertans was accessed.

In short: the Alberta data breach is a confirmed cybersecurity incident affecting the Government of Alberta's IT systems, announced on 16 December 2026 by Technology and Innovation Minister Nate Glubish. It surfaced after a new data theft and extortion crew, Azur Group, listed "State of Alberta (Canada)" on its leak site on 12 December, claiming 523 GB of government data. The listing was first reported that day by the threat-intelligence outlet Ransomnews. The government has not named Azur, said how many people are affected, or explained how the attackers got in.

* TOC
{:toc}

## What happened in the Alberta data breach?

The Government of Alberta runs the province's public services, from wildfire response to payroll for its own staff. On 16 December 2026, Minister Nate Glubish posted a statement on X saying the government was assessing "the full scope and impact" of an incident and that "some personal information of Albertans was accessed", as reported by The Canadian Press.

He said the government had acted to secure its systems, that its immediate focus was on mitigating vulnerabilities, and that it would notify affected individuals and give them guidance. The statement did not say when the incident happened, which systems were involved, what data was taken, or how many people are affected.

### The reversal

The confirmation came two days after a very different message. On 14 December, as quoted by BreachNews from CTV, the minister's office said there was "no evidence confirming that Albertans' information was breached". At that point the province said it had been investigating since it learned of the allegations, was working with the Canadian Centre for Cyber Security, and had taken some systems offline as a precaution.

Culture Alberta, which covered the story from the first leak-site listing, noted that the 16 December statement still did not say whether the province had notified Alberta's Information and Privacy Commissioner, Diane McLeod. Her office had posted nothing about the incident by Wednesday afternoon.

## Alberta data breach timeline

Here is the sequence as the sources report it. No source says when the government first detected the intrusion.

| Date (2026) | Event | Source |
|---|---|---|
| 8 December | Azur Group's first leak-site listing recorded | Ransomnews |
| 12 December, 17:14 UTC | Azur lists "State of Alberta (Canada)", claims 523 GB | Ransomnews |
| 13 December | Azur's 24-hour release deadline passes | Culture Alberta, Ransomnews |
| 14 December | Minister's office: no evidence residents' data was breached | BreachNews citing CTV, Western Standard |
| 15 December | Trackers move the listing from waiting to leaked; Azur posts on X | BreachNews, Culture Alberta, Canadian Press |
| 16 December | Government confirms some personal information was accessed | Canadian Press, Culture Alberta |

<figure>
  <img src="/assets/images/experimental/alberta-data-breach-azur-group-523-gb-timeline.svg" alt="Timeline of the Alberta data breach from Azur's 8 December debut to the 16 December confirmation." width="1200" height="675" loading="lazy">
  <figcaption>Four days separate Azur's listing from the government's confirmation. Data: Ransomnews, Canadian Press, Culture Alberta.</figcaption>
</figure>

On 15 December, according to The Canadian Press, Azur used its X account to tell the government to stop lying to its citizens, after earlier mocking the province's no-evidence statement. Ransomware trackers changed the listing's status to "leaked" the same day. BreachNews and Culture Alberta both point out that this status is set by the group itself, and nobody independent has confirmed that files were actually published.

## What does Azur Group claim it stole?

Azur's leak-site entry, as described by Ransomnews on 12 December, lists six kinds of data:

- a wildfire database called FIRE_PROD, covering fires, incidents, operations and weather;
- HR and finance records, marked by the group as personal information, covering employees, earnings and invoices;
- 26 Microsoft Azure storage accounts holding 415 GB;
- aviation records on aircraft, contracts and vendors;
- Oracle and SQL Server databases;
- a GitHub backup and scripts.

The total claimed is 523 GB. The terms were unusual: "No ransom demands. Free release in 24 hours", with a deadline of 13 December.

<figure>
  <img src="/assets/images/experimental/alberta-data-breach-azur-group-523-gb-claims.svg" alt="Three figures from Azur's listing: 523 GB total, 415 GB from Azure storage, 26 storage accounts." width="1200" height="675" loading="lazy">
  <figcaption>Most of the claimed data, 415 of 523 GB, is said to come from cloud storage accounts. Data: Azur listing via Ransomnews, unverified.</figcaption>
</figure>

### What the listing does not claim

The listing does not mention health records, tax records, driver's licences or benefit files, according to both Ransomnews and Culture Alberta. It gives no employee count and no figure for residents.

That matters for how to read the government's wording. Culture Alberta points out it is unclear whether "personal information of Albertans" means public servants, contractors or members of the public. HR and payroll files on provincial employees would still be personal information about Albertans.

Ransomnews also says it saw no screenshot, sample or download link when it wrote up the claim. Treat every figure above as the attacker's own statement.

## Who is Azur Group?

Azur Group is a data theft and extortion crew that first appeared on 8 December 2026, according to Ransomnews. A data extortion group is one that steals data and threatens to publish it, as opposed to ransomware, which also encrypts the victim's systems. Ransomnews notes that none of Azur's listings mention encrypted or disabled systems.

In its first week, Azur claimed three victims, per Ransomnews:

| Victim | Listed | Claimed data | Claimed source |
|---|---|---|---|
| Enjo.ai (US AI support software) | 8 December | 800 GB | "Full S3 dump" on AWS |
| Michaels (craft retailer) | 10 December | 1.2 TB | 28 Google Cloud Storage buckets |
| State of Alberta | 12 December | 523 GB | 26 Azure storage accounts and databases |

<figure>
  <img src="/assets/images/experimental/alberta-data-breach-azur-group-523-gb-victims.svg" alt="Bar chart of Azur Group's claimed data volumes for Michaels, Enjo.ai and Alberta." width="1200" height="675" loading="lazy">
  <figcaption>Each Azur claim names a different cloud provider: AWS, Google Cloud and Microsoft Azure. Data: Ransomnews, unverified claims.</figcaption>
</figure>

BreachNews separately reports that Azur listed Relias and its Nurse.com platform on 14 December with a claim of 40.2 million user records. Ransomnews found no public confirmation from Enjo.ai, Michaels or Alberta at the time of its report.

There is one more thread. Ransomnews cites PrivacyAffairs, which in turn cites another tracker, saying a Session messenger ID used by Azur appeared earlier on a site using the Lapsus$ name. That is a third-hand link, and none of the sources treat it as attribution. It should not be read as one.

### A pattern in the claims

The common thread across Azur's listings is cloud storage. The Enjo.ai and Michaels entries, according to Ransomnews, include credentials or secrets: build-pipeline secrets and a GitHub token at Enjo.ai, Vault secrets and a Google Cloud service account key at Michaels. Alberta's listing includes a GitHub backup and scripts.

That suggests, but does not prove, a crew that harvests secrets from code and pipelines and then uses them to empty cloud storage. No source says how any of the three victims was breached.

## How did the attackers get in?

Nobody has said. The government's statements give no entry point, and none of the sources read for this article mention a software flaw, stolen credentials or phishing.

Two things are worth stating clearly. First, the Azure figure in the claim describes where the data supposedly sat, not a flaw in Azure. Second, the same weeks saw widespread attacks on Microsoft IIS servers through the NemesIIS flaw, but no source connects Alberta's incident to it. Any article that does so is speculating.

## Is this part of a wider wave in Canada?

Premier Danielle Smith, speaking at an unrelated news conference on 16 December before the confirmation, told reporters she did not want people to panic and said Alberta was well ahead of most other jurisdictions, according to The Canadian Press. BreachNews, citing the Edmonton Sun, reports that she said cyberattacks by hostile entities have escalated since October.

The context backs that up:

| Incident | What the sources report |
|---|---|
| Global Affairs Canada export-control system | About 4,600 people and organisations and about 125,000 documents affected; attacker not identified (Canadian Press) |
| Interac | Intruder using AI-assisted methods got in on 23 November; data on fewer than 3,600 bank customers and 4,300 employees (Culture Alberta) |
| Alberta voter list | Exposed 2.9 million residents; class action launched (Culture Alberta) |
| Alberta government, 2025 | Close to 3,000 cyber incidents handled, about 35% more than 2024 (ministry statement cited by Culture Alberta and Ransomnews) |

We covered the federal case in [Canada's AI cyberattack on the NEXCOL export portal](/experimental/canada-ai-cyberattack-nexcol-export-portal-breach/) and the bank-network case in [the Interac data breach](/experimental/interac-data-breach-ai-assisted-reporting-tools/). Unlike those, the Alberta incident has no AI angle in any source.

## How it compares to other extortion claims

Azur's model is steal, list, set a short clock, then declare the data leaked. It does not ask publicly for money, at least not on the Alberta listing.

<figure>
  <img src="/assets/images/experimental/alberta-data-breach-azur-group-523-gb-extortion-model.svg" alt="Four-step flow of a steal-and-leak extortion claim, from copying cloud data to marking it leaked." width="1200" height="675" loading="lazy">
  <figcaption>Azur's listings skip encryption and apply pressure through a public clock. Based on listings described by Ransomnews.</figcaption>
</figure>

That differs from crews that combine encryption with a large ransom demand, such as the group behind the [Nestle cyberattack and its 80 million ransom](/experimental/nestle-cyberattack-emperador-80-million-ransom/). It is closer to data-only crews such as [the n0n extortion group behind the Visa and JPMorgan vendor breach](/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach/), where the threat is publication rather than downtime. The Alberta case also differs from local government outages like the [Omaha and Douglas County cyberattack](/experimental/omaha-cyberattack-douglas-county-dotcomm-outage/): there is no reported service disruption to the public, only the precautionary offline systems mentioned on 14 December.

## Who is affected and how to check

The government has not published a count or a list of affected groups. Based on the claim, the people most likely to be in scope are provincial employees and contractors (HR and payroll), vendors (invoices and aviation contracts) and anyone whose details sit in wildfire operations data. That is an inference from Azur's claim, not a government statement.

What Albertans can do now:

1. Wait for a direct notice from the Government of Alberta. The minister said affected people will be notified.
2. Treat any email, text or call about the breach as suspect. Do not click links or give passwords or one-time codes.
3. Check bank and card statements, and consider pulling credit reports from Equifax Canada and TransUnion Canada, as Culture Alberta advises.
4. Report fraud to the Canadian Anti-Fraud Centre at 1-888-495-8501.
5. Provincial employees and vendors should verify any request to change payroll or banking details by phone, as BreachNews suggests.

## How to detect this kind of cloud data theft

The sources publish no indicators of compromise and no MITRE ATT&CK mapping for this incident. The guidance below is general defensive practice for the type of theft Azur describes, not findings from Alberta.

### Log sources to watch

- **Azure Storage resource logs**: large or unusual read and list operations, especially from new IP ranges or at odd hours.
- **Microsoft Entra ID sign-in logs**: service principal and managed identity sign-ins from locations that do not match normal use.
- **Azure Activity Log**: listing of storage account keys and creation of shared access signatures. A shared access signature (SAS) is a token that grants time-limited access to storage without a password.
- **Source control audit logs**: repository clones, archive downloads and new personal access tokens.
- **Database audit logs**: bulk exports from Oracle and SQL Server.

### Behaviours that stand out

Watch for a single identity reading across many storage accounts in a short window, for egress volumes far above baseline, and for secrets from code repositories being used outside the pipeline that owns them. In ATT&CK terms, the relevant techniques include Data from Cloud Storage (T1530), Unsecured Credentials (T1552) and Exfiltration Over Web Service (T1567). That mapping is ours, not the sources'.

## What should organisations do now?

Public bodies and companies that hold data in cloud storage can take these steps, in order of priority:

1. **Rotate storage account keys and revoke long-lived SAS tokens.** Disable shared key access where your workloads allow it, and prefer Entra ID authentication.
2. **Search code, backups and CI variables for secrets.** A GitHub backup with scripts, as Azur claims to hold, often contains connection strings and keys.
3. **Turn on and retain storage resource logs.** Without them, an organisation cannot answer "what was read", which is exactly the question Alberta took days to settle.
4. **Restrict network access to storage accounts** with private endpoints or firewall rules.
5. **Prepare breach communications in advance.** A "no evidence" statement that reverses in 48 hours costs trust. Saying "we are investigating and cannot yet rule out access" is safer.
6. **Know your notification duties.** Culture Alberta and Ransomnews both point to section 10(2) of Alberta's Protection of Privacy Act, which requires written notice to affected people, the commissioner and the minister when there is a real risk of significant harm.

## Open questions

- **When did the intrusion happen?** No source gives a detection or intrusion date.
- **Is Azur responsible?** The government has not named the group or confirmed that the 523 GB figure or any item on the list is accurate.
- **Whose data was accessed?** Employees, contractors, vendors or the public: the government has not said.
- **Was data published?** The "leaked" status is self-reported. No independent party has confirmed publication.
- **How did the attackers get in?** No entry point has been disclosed.
- **Was the privacy commissioner notified?** As of 16 December, neither the government nor the commissioner had said.

## The bottom line

The Alberta data breach is confirmed, but almost every detail beyond that comes from the attacker's own listing. The lasting lesson is the 48-hour reversal: an extortion crew went public first, and the government's early denial did not hold. Any organisation with data in cloud storage should assume a crew like Azur will announce the breach before it does, and prepare its logs and its statement accordingly.

## Sources

- Ransomnews Research Team, [Alberta government listed by Azur Group: 523 GB claimed](https://ransomnews.com/alberta-government-azur-group-claim-2026/), 12 December 2026
- Western Standard, [Alberta government says no evidence of breach after hackers threaten data release](https://www.westernstandard.news/alberta/alberta-government-says-no-evidence-of-breach-after-hackers-threaten-data-release/79561), 14 December 2026
- The Canadian Press via Yahoo News Canada, [Alberta government says some personal information accessed in cybersecurity breach](https://ca.news.yahoo.com/cp-newsalert-alberta-government-confirms-212124621.html), 16 December 2026
- BreachNews, [Alberta confirms cyberattack accessed some residents' personal information after Azur Group leak threat](https://breachnews.com/cyber-attacks/alberta-confirms-cyberattack-accessed-some-residents-personal-information-after-azur-group-leak-threat/), 16 December 2026
- Culture Alberta, [Alberta government confirms Albertans' personal information was accessed in cybersecurity incident](https://www.culturealberta.com/articles/alberta-government-confirms-albertans-personal-information-was-accessed-in-cybersecurity-incident-tw), 16 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
