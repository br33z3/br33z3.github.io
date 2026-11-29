---
title: "n0n Extortion Group: Why Visa and Chase Blame Vendors"
short_title: "n0n Extortion"
description: "The n0n extortion group named Visa, Mastercard and JPMorgan Chase on 16 November 2026. All three blame a vendor. How n0n works and how to detect it."
date: 2026-11-29
order: 72
image: /assets/images/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach.png
image_alt: "The n0n extortion group listed Visa, Mastercard and JPMorgan Chase on its leak site"
tags: [n0n extortion group, data extortion, third-party risk, Qubole, AWS security, threat intelligence, Check Point]
tldr:
  - "n0n is a data-theft extortion group first seen on 18 September 2026. It steals data, posts a ransom note and countdown on a Tor leak site, and usually encrypts nothing."
  - "On 16 November 2026 it named 59 organisations in one day, including Visa, Mastercard and JPMorgan Chase, and later offered their data for download when none paid."
  - "All three companies say the data came from third-party providers, not their own systems, and that no card numbers were involved. Check Point assesses with moderate confidence that the claims trace back to shared data vendors."
  - "Researchers describe n0n as credential-driven: stolen logins, remote access without MFA and over-trusted cloud roles. The Qubole AWS cross-account abuse, which n0n claimed, is the clearest example."
faq:
  - q: "What is the n0n extortion group?"
    a: "n0n is a financially motivated cyber extortion group first observed on 18 September 2026. It steals data, lists victims on a Tor leak site with a ransom note and countdown, and publishes the data if no one pays. Check Point's Cyberint team says it has not observed file encryption in most cases."
  - q: "Did n0n hack Visa, Mastercard and JPMorgan Chase?"
    a: "The three companies say no. Each says the leaked data came from an incident at a third-party provider and that its own systems were not involved. Check Point assesses with moderate confidence that the claims trace back to one or more shared data vendors rather than direct intrusions."
  - q: "What data did n0n leak about Visa and Chase customers?"
    a: "Reuters, as cited by SecurityWeek, found more than 16,000 JPMorgan-related customer email addresses, some with phone numbers and postal codes. Visa's files contain thousands of purported customer records, mostly from Asia-Pacific. The companies say no card numbers or payment data were included."
  - q: "Is n0n a ransomware group?"
    a: "Mostly not. Check Point and SOCRadar describe it as a data-theft extortion group that usually does not encrypt files. Ostorlab, summarising SOCRadar research, notes the group does have a locker that it has used in some intrusions."
  - q: "Where is n0n based?"
    a: "No primary source in this article attributes n0n to a country. TechRadar called it a Russian newcomer without citing evidence, and Check Point lists its affiliations as unknown. Treat any country label as unconfirmed."
  - q: "How does n0n get into networks?"
    a: "Researchers say it relies on stolen credentials rather than software exploits: infostealer logs, VPN and RDP access without MFA, long-lived cloud keys and API tokens. In the Qubole case, an attacker used a vendor's AWS account to assume roles that customers had granted it."
  - q: "What was the Qubole AWS breach?"
    a: "Between 14 and 26 October 2026 an attacker used IAM credentials from an AWS account associated with Qubole to assume cross-account roles in customer environments, read secrets and download S3 data, according to Wiz. Wiz noted a report that n0n claimed the intrusion but did not confirm it."
  - q: "How can I tell if my company is on the n0n leak site?"
    a: "Leak site trackers such as ransomware.live record n0n listings. More useful is checking your own exposure: review which vendors hold your customer data, audit cloud roles that trust outside accounts, and hunt CloudTrail and VPN logs for access from unexpected IP addresses since 1 October 2026."
---

On a single Monday in November, one extortion group named 59 organisations, among them Visa, Mastercard and JPMorgan Chase. Within days the group had published customer data tied to all three, and all three said the same thing: it was not our breach, it was a vendor's.

The short answer: the n0n extortion group, active since September 2026, steals data with stolen credentials and threatens to leak it, and Check Point assesses with moderate confidence that its claims against Visa, Mastercard and Chase trace back to shared third-party data vendors rather than to the banks themselves. That makes this a third-party risk story more than a bank breach story, and it is why defenders should care.

* TOC
{:toc}

## What is the n0n extortion group?

n0n (also written N0N) is a financially motivated cyber extortion group. Data-theft extortion means the attacker copies an organisation's data and demands payment to keep it private, instead of, or as well as, encrypting systems as classic ransomware does.

Check Point's Cyberint team, which published a threat actor investigation on 29 October 2026 and updated it in November, says n0n was first observed on 18 September 2026, when it listed 10 victims in one day. The group does not usually talk to victims directly. It posts a ransom note and a countdown timer for each victim on its Tor leak site, which Ostorlab says carries a "no mercy" tagline.

Check Point lists n0n's affiliations as unknown. Ransom demands seen by Cyberint range from 2.4 million to 25 million US dollars, with payment deadlines between one and seven days. Ostorlab, summarising SOCRadar research, says payment is in Bitcoin only, with a unique address per victim, and that SOCRadar found no transactions on 55 of those addresses as of 16 October 2026.

### How fast has n0n grown?

Very fast, though the exact number depends on who is counting and when. Counts below come from leak-site trackers and vendor reports; none has been independently verified, and many listings may be exaggerated or recycled.

<figure>
  <img src="/assets/images/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach-victim-counts.svg" alt="Bar chart of n0n victim counts rising from 93 in mid-October to about 400 in late November" width="1200" height="675" loading="lazy">
  <figcaption>Every tracker shows n0n's listed victims growing several-fold in about five weeks. Data: SOCRadar via Ostorlab, Check Point, SecurityWeek, TechRadar.</figcaption>
</figure>

| Date | Count | Source |
| --- | --- | --- |
| 15 Oct 2026 | 93 victims in 27 countries | SOCRadar, via Ostorlab |
| 19 Oct 2026 | 120 victims in 28 countries | Largest public tracker, per Check Point Cyberint |
| Early Nov 2026 | More than 170 victims | Check Point, via Ostorlab |
| 20 Nov 2026 | About 200 alleged victims | SecurityWeek |
| 20 Nov 2026 | Almost 400 victims | Ransomnews, via TechRadar |

Check Point also ranked n0n among the top three actors by published victims in October 2026, with about 8 percent of that month's leak-site postings, according to Ostorlab.

## What happened with Visa, Mastercard and JPMorgan Chase?

On 16 November 2026, n0n listed Mastercard, Visa and JPMorgan Chase on its leak site within about two minutes of each other, with a 48-hour countdown. Ostorlab, using a ransomware.live timeline, says a listing called "Company #150" had appeared on 9 November and was renamed JPMorgan Chase that morning. Ransomware.live recorded 59 organisations named by n0n that day, including Walmart, Airbnb and AARP.

<figure>
  <img src="/assets/images/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach-timeline.svg" alt="Timeline of n0n activity from its first leak in September to the Visa and Chase listings" width="1200" height="675" loading="lazy">
  <figcaption>n0n went from its first 10 listings to naming three of the biggest names in payments in under two months. Data: Check Point Cyberint, Wiz, SecurityWeek, Ostorlab.</figcaption>
</figure>

The same morning, Chase customers reported outages on Downdetector. Ostorlab notes the timing, but Chase told Reuters the outage was a software bug in on-premise hardware with no evidence of a cyber link, and later said the outage was unrelated to the claims. There is no public evidence connecting the two.

### What data was leaked?

None of the three paid. By 20 November, SecurityWeek reported that the leak site marked all three as unpaid and offered their data for download. SecurityWeek cites Reuters as finding more than 16,000 JPMorgan-related customer emails, some with phone numbers and postal codes, plus 124 apparent bank employee emails. Visa's files held thousands of purported customer records, mostly from Asia-Pacific.

Newsweek tied the Chase data to an invitation-only premium card programme, and cited Cybernews as finding records on more than 6,000 premium Visa cardholders in a 502 KB file that may have been a sample. Check Point says the released data across these listings is marketing, loyalty and booking material, and that nothing suggests card numbers or credentials.

<figure>
  <img src="/assets/images/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach-key-numbers.svg" alt="Four headline figures from the n0n listing of Visa, Mastercard and JPMorgan Chase" width="1200" height="675" loading="lazy">
  <figcaption>The listing was large in names and small in sensitive data: contact records, not card numbers. Data: Ostorlab, SecurityWeek, Check Point Cyberint.</figcaption>
</figure>

### What did the companies say?

All three pointed to vendors, and none named them:

- **JPMorgan Chase** said on X that third parties serving the bank were targeted and that attackers likely accessed marketing data held by those vendors, which may include some customer names and email addresses.
- **Visa** said the claims relate to an incident at a third-party service provider in Asia-Pacific, and that its systems and card data were not affected.
- **Mastercard** said a third-party provider exposed a limited set of email addresses belonging to a small subset of cardholders in one benefit programme, and that the exposure was contained.

## Why does Check Point think a shared vendor is behind it?

Check Point's headline assessment calls the bank claims a likely supply chain incident. It assesses with moderate confidence that the claims against Chase, Visa and Mastercard trace back to one or more shared data vendors, not direct intrusions. Its reasoning: the released files share a common structure (campaign directories, engagement events, member profiles, bookings and programme counts), which looks like one marketing or loyalty platform rather than three separate bank networks.

Check Point names Qubole as a possible source but says there is no public evidence to confirm it, and that the released files carry no Qubole-specific markers. It makes a similar argument about the 38 maritime and logistics firms n0n listed on 12 October: similar datasets, limited size and no infostealer matches for many victims suggest a shared application or vulnerability, not 38 separate intrusions.

## What was the Qubole AWS breach and is n0n behind it?

Qubole is a cloud data platform. Like many software-as-a-service vendors, it asks customers to create an AWS cross-account role: an identity in the customer's account that the vendor's own AWS account is allowed to "assume", gaining whatever permissions the role has.

Wiz, working with Sentra and Mandiant, reported on 9 November 2026 that between 14 and 26 October an attacker used IAM credentials from an AWS account associated with Qubole to assume those roles in multiple customer environments. Sentra told CSO Online that "dozens" of Qubole customers were affected and that more than 100 passwords and keys were read within minutes.

### How did the Qubole attack work?

According to Wiz, the trust policies themselves were configured correctly; the attacker simply held valid vendor credentials. How those credentials were stolen has not been disclosed. Once inside a customer role, the attacker:

1. Enumerated S3 buckets, databases, EC2 instances, security groups, IAM roles and KMS keys.
2. Read secrets from AWS Secrets Manager, SSM Parameter Store and Lambda environment variables.
3. Tested the stolen AWS, Microsoft Entra ID and Okta credentials with TruffleHog, an open-source secret scanner that can check whether a credential is live.
4. Listed and downloaded S3 objects, in some sessions entire buckets.

Wiz notes that in most affected environments the attacker's requests were the only role assumptions from the vendor account that month, and that most abused roles had been inactive. No write operations were seen, per CSO Online.

### Who claimed it?

Wiz's 11 November update says Risky Business reported that an actor calling itself n0n claimed the Qubole intrusion. Wiz does not confirm the claim, says it has not tied the activity to other public campaigns, and describes the targeting as opportunistic. CSO Online says the campaign had not been attributed to a known group. So the link between n0n and Qubole is a self-claim, and the link between Qubole and the bank data is, in Check Point's words, a possibility.

## How does n0n get in?

Researchers agree on one thing: n0n is credential-driven, not exploit-driven. Check Point calls infostealer-stolen credentials n0n's main access route. An infostealer is malware that copies saved passwords, browser cookies and tokens from an infected computer and sells or leaks them.

<figure>
  <img src="/assets/images/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach-attack-chain.svg" alt="Six-stage n0n extortion group attack chain from stolen credentials to leak site publication" width="1200" height="675" loading="lazy">
  <figcaption>n0n's chain needs no zero-day: every stage abuses access that was valid but poorly guarded. Data: Check Point Cyberint, Ostorlab, Wiz.</figcaption>
</figure>

### Access methods researchers report

- **Remote access without MFA.** Check Point lists exposed VPN, RDP, webmail and admin portals. Ostorlab, summarising SOCRadar, describes FortiGate SSL-VPN credential stuffing through residential proxies and RDP and WinRM sweeps.
- **Cloud keys and tokens.** Long-lived AWS IAM keys, API tokens taken from source code and CI/CD pipelines, and stored administrator browser sessions, per Ostorlab.
- **Vendor trust.** The Qubole case, if n0n's claim is true, shows the same idea at scale: one vendor credential opens many customer accounts.

### What happens after access

Check Point says n0n moves over RDP and that many listings claim network configurations, Active Directory mappings, database scripts and credentials. Ostorlab, citing SOCRadar, describes hidden admin accounts, a SOCKS5 proxy, SSH on a non-standard port, and exfiltration of 1 to 110 GB per bucket. SOCRadar also found operators using an AI coding agent with more than 7,200 US dollars of API spending by 22 October, and calls the operation human-directed and AI-assisted. For more on how AI agents are changing intrusion speed, see our piece on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## How does n0n compare with ShinyHunters and other vendor-driven breaches?

TechRadar compares n0n's way of working to ShinyHunters, the group behind the vishing and SaaS data theft covered in our article on [Com vishing attacks and Bling Libra](/experimental/com-vishing-attacks-bling-libra-unit-42/). The resemblance is in the business model: steal from platforms that hold many companies' data, then extort the brand names.

| | n0n (2026) | ShinyHunters / Bling Libra | Qubole role abuse |
| --- | --- | --- | --- |
| Main entry | Stolen credentials, no-MFA remote access | Vishing help desks, SaaS OAuth abuse | Valid vendor AWS credentials |
| Encryption | Rare | No | No |
| Target | Data held by vendors and service providers | SaaS tenants such as CRM platforms | Customer AWS accounts |
| Extortion | Tor leak site, countdown | Leak site, direct contact | Claimed by n0n, unconfirmed |
| Who got blamed | Banks named, vendors breached | Brands named, SaaS abused | Customers exposed via vendor |

The pattern matches other third-party incidents on this site, such as the [1Password breach traced to a stolen GitHub token](/experimental/1password-breach-stolen-github-token/): the organisation in the headline is often not the one that was entered.

## Who is affected and how do you check exposure?

n0n's victims span transport, healthcare, technology, manufacturing and financial services, with the United States and South Korea most represented, according to Check Point and SOCRadar. Check Point highlights service providers (managed IT, cloud, customer support and port IT) as a major share, which is exactly why the downstream reach is wide.

To check your own exposure:

- **Customers of the three firms:** expect phishing that uses your name, email and premium programme details. The leaked data reportedly does not include card numbers, so card replacement is not the first step; scepticism toward calls and emails is.
- **Companies:** list every vendor that holds customer marketing, loyalty or booking data. Ask each whether it was affected by Qubole or any October 2026 incident.
- **AWS users:** find every IAM role that trusts an external account, and check whether any trusts Qubole's account.

## How do you detect n0n and Qubole-style activity?

Neither Check Point nor Wiz publishes MITRE ATT&CK IDs in readable text, so the mapping below is ours, based on the behaviours they describe.

### Log sources and behaviours

- **AWS CloudTrail:** `AssumeRole` calls from a vendor account where the source IP is not an AWS address. Wiz recommends hunting from 1 October 2026 and flags role session names beginning with `quiam-`. Watch for bursts of `ListSecrets`, `GetSecretValue`, `GetParameter` and `GetFunctionConfiguration` from one session.
- **S3 data events or server access logs:** CloudTrail management events do not record object reads, so bulk `GetObject` activity is only visible if data events are on, per Wiz.
- **Identity provider logs:** TruffleHog user agents in AWS `GetCallerIdentity` calls, Entra ID service principal sign-ins and Okta client-credential token requests.
- **VPN and RDP logs:** many failed logins from residential proxy ranges, then a success; new local admin accounts; RDP from unusual hosts.
- **Endpoint telemetry:** shadow copy deletion and mass service stops, which Check Point suggests alerting on.

| Behaviour | ATT&CK technique |
| --- | --- |
| Logging in with stolen accounts | T1078 Valid Accounts |
| Assuming vendor cloud roles | T1199 Trusted Relationship |
| Reading cloud secrets stores | T1555.006 Cloud Secrets Management Stores |
| Lateral movement over RDP | T1021.001 Remote Desktop Protocol |
| Downloading S3 buckets | T1530 Data from Cloud Storage |

### Indicators

Wiz publishes the Qubole IP addresses, IAM principal IDs, user agents and hashes for a bootable ISO found on attacker infrastructure; see its report for the full list. Check Point gives n0n's onion leak site address. Wiz warns that some IPs are shared commercial VPN exits and are not conclusive alone.

## How do you defend against n0n?

In priority order:

1. **Rotate what a compromised vendor role could read.** If a role trusts Qubole or any vendor you cannot vouch for, rotate every secret, parameter and Lambda environment variable it could reach, and revoke active sessions. Wiz notes rotation alone does not end sessions already issued.
2. **Remove dormant vendor roles.** Most abused Qubole roles had been inactive. Delete integrations you no longer use.
3. **Narrow cross-account trust.** Trust specific vendor principals instead of the whole account, add `aws:SourceIp` or `aws:SourceVpce` conditions, and treat the External ID as non-secret.
4. **Enforce MFA on every remote access path,** including VPN, RDP gateways, webmail and admin portals.
5. **Hunt for infostealer exposure.** Check breach and stealer-log feeds for your domains and reset any matched credentials.
6. **Replace long-lived keys.** Move AWS access keys out of code and CI/CD, and prefer short-lived role credentials.
7. **Turn on S3 data events and an organisation-wide trail** so bulk downloads leave evidence.
8. **Write vendor data-handling into contracts.** Require notice of incidents and limits on how much of your customer data a marketing or analytics vendor keeps.

## What is still unknown?

- **Which vendor held the bank data.** None of the three companies has named it. Check Point calls Qubole possible, not confirmed.
- **Whether n0n really breached Qubole.** The claim came via Risky Business; Wiz and CSO Online do not confirm it.
- **How Qubole's credentials were stolen.** Wiz does not say.
- **Who n0n is.** TechRadar calls it Russian without citing evidence; Check Point says affiliations are unknown. No source here attributes it.
- **How many victims are real.** Counts range from 93 to almost 400 depending on tracker and date, and Check Point says most claims remain independently unverified.

## The bottom line

n0n named three of the biggest names in payments, but the evidence so far points to vendors holding marketing data, not to bank networks. Its method is unglamorous: stolen logins, missing MFA and cloud roles that trust too much. The fix is equally unglamorous: know which vendors hold your data and what your cloud roles allow them to do.

## Sources

- [Check Point Cyberint: Threat Actor Investigation: n0n](https://cyberint.com/blog/threat-intelligence/threat-actor-investigation-n0n/)
- [Wiz: Trusted by Default: Qubole Cross-Account Access Abused in the Wild](https://www.wiz.io/blog/qubole-cross-account-access-abused-in-the-wild)
- [CSO Online: Qubole supply chain attack exposed AWS, Entra ID, and Okta credentials](https://www.csoonline.com/article/4246780/qubole-supply-chain-attack-exposed-aws-entra-id-and-okta-credentials.html)
- [SecurityWeek: JPMorgan, Visa, Mastercard cite third-party incidents amid data leak](https://www.securityweek.com/jpmorgan-visa-mastercard-cite-third-party-incidents-amid-data-leak/)
- [Ostorlab: n0n's claims against Visa, Mastercard and JPMorgan: what the evidence shows](https://blog.ostorlab.co/n0n-claims-visa-mastercard-jpmorgan.html)
- [Newsweek: Hackers leak data on thousands of JPMorgan Chase's richest customers](https://www.newsweek.com/hackers-leak-data-jpmorgan-thousands-richest-customers-12740448)
- [TechRadar: Mastercard and Visa data leaked in breach](https://www.techradar.com/pro/security/mastercard-and-visa-data-leaked-in-breach-ransomware-hackers-leak-information-in-latest-major-attack)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
