---
title: "easyDNS Data Breach: 600 AWS Keys and Unsalted Hashes"
short_title: "easyDNS Breach"
description: "The easyDNS data breach exposed about 600 customer AWS keys and 28,941 unsalted easyMail password hashes. What was taken, what to rotate and how to check."
date: 2026-11-30
order: 139
image: /assets/images/experimental/easydns-data-breach-aws-keys.png
image_alt: "easyDNS data breach attack path from an internal monitoring system to stolen customer AWS keys"
tags: [easyDNS data breach, AWS access keys, Route 53, password hashes, DNS providers, incident response, cloud security]
tldr:
  - "easyDNS says an attacker logged in to its AWS account and abused customer AWS keys stored in its control panel for the easyRoute53 integration, discovered on the morning of 26 November 2026."
  - "BleepingComputer reports the attacker entered on 25 November through an internal monitoring system, copied customer database tables and read about 600 customer AWS keys plus 150 sub-account keys."
  - "easyMail password hashes were plain unsalted SHA-256, which easyDNS admits weaker passwords may not survive. BleepingComputer puts the count at 28,941 mailboxes across 14,780 domains."
  - "DNS, domains, email and certificates kept working. Customers should rotate any AWS key they gave easyDNS, review CloudTrail for Route 53 changes and change easyMail passwords."
faq:
  - q: "Was easyDNS hacked in November 2026?"
    a: "Yes. easyDNS disclosed on 26 November 2026 that someone logged in to its AWS account without authorization and abused customer AWS keys, and on 27 November published a fuller notice saying customer contact data and easyMail password hashes were also exposed."
  - q: "What data was exposed in the easyDNS breach?"
    a: "easyDNS says exposed data varies by customer and may include name, email, postal address, phone and fax numbers, limited billing details such as the last four card digits and expiry date, AWS keys stored for easyRoute53, and unsalted SHA-256 hashes of easyMail passwords. Full card numbers were not stored and not taken."
  - q: "Do I need to rotate my AWS keys after the easyDNS breach?"
    a: "Yes, if you ever stored an AWS access key in the easyDNS control panel for the easyRoute53 integration. easyDNS told those customers to rotate the keys immediately. Deactivate the old key, issue a new one with minimal permissions, and check CloudTrail for activity by the old key."
  - q: "Do I need to change my easyDNS password?"
    a: "easyDNS says control panel passwords and their hashes were not taken, but it is forcing a password reset on every customer's next login anyway. easyMail users should change their mailbox password because those hashes were exposed."
  - q: "How did the attacker get into easyDNS?"
    a: "easyDNS has not described the entry point in its own posts. Its CEO told BleepingComputer the attacker came in through an internal monitoring system that could run management commands on many servers, and that the system has been taken offline."
  - q: "Was easyDNS DNS resolution or email affected?"
    a: "No. easyDNS says domains, DNS, email, SSL certificates, web forwarding and web hosting were not operationally impacted. Only the easyRoute53 integration was taken offline."
  - q: "Who was behind the easyDNS breach?"
    a: "Nobody has been named. Neither easyDNS nor BleepingComputer attributes the attack to any group, and easyDNS says it was not related to the PHP2Shell vulnerabilities."
  - q: "Why are unsalted SHA-256 password hashes a problem?"
    a: "SHA-256 is fast and, without a salt, the same password always produces the same hash. That lets attackers test billions of guesses per second and reuse precomputed tables, so short or common passwords can be recovered quickly."
---

A DNS provider stored hundreds of customers' AWS keys in its control panel, and someone walked off with them over the US Thanksgiving holiday. Customers noticed first: their keys were being used by someone else.

In short: the easyDNS data breach was an intrusion into the DNS provider's internal systems and AWS account that exposed customer contact details, limited billing data, AWS access keys stored for its easyRoute53 integration and unsalted easyMail password hashes. DNS and email kept working, but anyone who gave easyDNS an AWS key should treat that key as burned.

* TOC
{:toc}

## What happened in the easyDNS data breach?

easyDNS sells DNS hosting, email (easyMail), web forwarding and web hosting. On 26 November 2026 its CEO, Mark Jeftovic, posted an urgent notice: the company had seen an unauthorized login to its AWS account and reports that some customers' AWS keys were being used without permission.

Those keys belonged to customers of easyRoute53, a feature that lets easyDNS manage records in a customer's own Amazon Route 53 account. To make that work, customers paste an AWS access key into the easyDNS control panel. easyDNS calls these BYOK (bring your own key) keys.

A day later, on 27 November, easyDNS published a fuller breach notice. Forensics had found that the intrusion went beyond the AWS keys and reached customer records and easyMail password hashes.

### How did the attacker get in?

easyDNS's own posts confirm an entry point was found but do not describe it. The only account comes from Jeftovic's comments to BleepingComputer, published 30 November.

According to that report, the attacker entered on the morning of 25 November through an internal monitoring system that could run management commands on a number of servers. Later that day they copied customer database tables and read the stored AWS keys. Jeftovic told the outlet the system has been taken offline and the path to it sealed.

<figure>
  <img src="/assets/images/experimental/easydns-data-breach-aws-keys-attack-path.svg" alt="Six-step easyDNS breach path from an internal monitoring system to abused customer AWS keys." width="1200" height="675" loading="lazy">
  <figcaption>A monitoring tool with command rights on many servers turned one foothold into access to the customer database. Data: easyDNS, BleepingComputer.</figcaption>
</figure>

### What is a monitoring system with management access?

A monitoring system watches server health and often runs an agent on every host. When that agent can also execute administrative commands, the monitoring server becomes a remote control for the whole fleet. Compromise it, and you inherit its reach.

That is why monitoring and remote management tools keep appearing in breach reports. They are trusted, widely connected and rarely treated as tier-zero assets, the small set of systems whose compromise means compromise of everything else.

## Timeline of the easyDNS breach

The dates below come from the two easyDNS posts, a comment by Jeftovic on BleepingComputer, and BleepingComputer's report. Where only BleepingComputer gives a detail, the table says so.

| Date (2026) | Event | Source |
|---|---|---|
| 25 November, morning | Attacker enters via internal monitoring system | BleepingComputer |
| 25 November, later | Customer tables copied, AWS keys read | BleepingComputer |
| 26 November, morning | Unauthorized AWS login detected; customers report key abuse | easyDNS |
| 26 November | Email to all BYOK users: rotate keys, Route 53 integration disabled | easyDNS |
| 26 November, about 5 p.m. ET | Entry point confirmed, attack contained | easyDNS |
| 27 November | Full breach notice, forced password resets | easyDNS |
| 29 November | easyMail hashes moved to salted SHA512-CRYPT | Jeftovic comment |
| 30 November | BleepingComputer publishes counts and entry vector | BleepingComputer |

<figure>
  <img src="/assets/images/experimental/easydns-data-breach-aws-keys-timeline.svg" alt="Timeline of the easyDNS breach from initial access on 25 November to public reporting on 30 November." width="1200" height="675" loading="lazy">
  <figcaption>Detection came roughly a day after entry, and the first warning to customers went out the same day it did. Data: easyDNS blog, BleepingComputer.</figcaption>
</figure>

The detection gap was about one day. That was long enough for the attacker to start using customer keys before easyDNS knew.

## What data was exposed?

easyDNS says the exposed data varies by customer. Its 27 November notice lists the categories below.

| Data | Exposed? | Detail |
|---|---|---|
| Name, email, postal address, phone, fax | Yes, may be | Whatever was on file |
| Billing data | Partial | Last 4 card digits, expiry, postal code, billing name and address, only for recurring billing via Stripe |
| Full card numbers | No | easyDNS says it never stored them |
| AWS keys stored for easyRoute53 | Yes | Customer BYOK keys |
| easyMail password hashes | Yes | Unsalted SHA-256 |
| Control panel passwords and hashes | No | Per easyDNS |
| REST API keys and Argon2id hashes | No | Per easyDNS |
| DYN tokens and salted hashes | No | Per easyDNS |
| Security questions and recovery codes | No | Per easyDNS |

### How many customers were affected?

easyDNS's own posts give no counts. BleepingComputer, citing the company, reports these figures:

- about 100,000 active users notified on 27 November;
- about 550 customers notified on 26 November, covering about 600 BYOK keys;
- 150 additional sub-account keys stored in easyDNS's AWS account;
- 28,941 easyMail mailbox password hashes across 14,780 domains;
- a legacy file with 6,413 outbound SMTP passwords for inactive accounts.

Treat these as BleepingComputer's reporting. They have not appeared in an easyDNS post as of 30 November.

<figure>
  <img src="/assets/images/experimental/easydns-data-breach-aws-keys-numbers.svg" alt="Key figures from the easyDNS data breach: AWS keys, sub-account keys, mailbox hashes and users notified." width="1200" height="675" loading="lazy">
  <figcaption>The AWS keys are the smallest number here and the most dangerous one. Data: BleepingComputer, citing easyDNS.</figcaption>
</figure>

## Why are the stolen AWS keys the real problem?

An AWS access key is a long-lived credential: an ID plus a secret that lets software call AWS APIs as an IAM user. Unlike a session token, it does not expire on its own. It works until someone deactivates it.

A key handed to a DNS integration should only be able to edit Route 53 records. In practice many keys are over-permissioned, because the quickest way to make an integration work is to attach a broad policy. If any of the stolen keys had wider rights, the attacker could reach far more than DNS.

### What can an attacker do with a Route 53 key?

Even a tightly scoped key is dangerous. Control of DNS records means control of where a domain points. An attacker could redirect web or mail traffic, add records to pass domain verification for certificates or SaaS services, or quietly add a subdomain for phishing. This is a conceptual risk; neither easyDNS nor BleepingComputer has reported any specific DNS changes made with the stolen keys.

easyDNS confirmed that some keys were used without authorization, which is how the breach was found. It has not said what the attacker did with them.

## Why do unsalted SHA-256 hashes matter?

A password hash is a one-way fingerprint of a password. A salt is a random value added to each password before hashing so that identical passwords produce different hashes.

easyMail passwords were stored as plain SHA-256 with no salt. easyDNS acknowledged in its notice that weaker passwords may therefore be crackable, and Jeftovic wrote in a BleepingComputer comment that he had also believed the hashes were salted.

SHA-256 is designed to be fast, which is the opposite of what password storage needs. Purpose-built schemes such as Argon2id, which easyDNS already used for API keys, are deliberately slow. According to Jeftovic's comment, easyMail hashes were moved to SHA512-CRYPT with unique salts and 50,000 rounds on 29 November.

## Who is affected and how do you check?

You are affected if any of the following is true:

1. You stored an AWS access key in the easyDNS control panel for easyRoute53. easyDNS emailed these customers on 26 November.
2. You have an easyMail mailbox. Your password hash was exposed.
3. You are an active easyDNS customer. Your contact details may be exposed, and you will be asked to reset your password at next login.
4. You had an old outbound SMTP account. BleepingComputer reports a legacy file of those passwords was exposed.

If you are unsure whether you used easyRoute53, search your AWS IAM users for keys created around the time you set up the integration, and check the easyDNS control panel for a stored Route 53 key.

## How do you detect misuse of a stolen easyDNS key?

Every Route 53 API call is recorded by AWS CloudTrail, including calls made with access keys. That is where the evidence will be.

### Log sources to check

- **CloudTrail management events** filtered on `eventSource` `route53.amazonaws.com`. Look for `ChangeResourceRecordSets` calls from the easyDNS key outside the integration's normal pattern.
- **CloudTrail events for the key ID itself**, across all services. A DNS key calling IAM, S3, EC2 or Secrets Manager is a red flag.
- **`sourceIPAddress` and user agent** on those events. Compare them with the addresses easyDNS normally uses.

### GuardDuty findings that fit this scenario

If Amazon GuardDuty is enabled, these finding types documented by AWS are the most relevant to a stolen long-term key:

| Finding | What it signals |
|---|---|
| `CredentialAccess:IAMUser/CompromisedCredentials` | AWS threat intelligence flags the key as potentially compromised |
| `Discovery:IAMUser/AnomalousBehavior` | Unusual list, get or describe calls, such as `ListAccessKeys` |
| `Persistence:IAMUser/AnomalousBehavior` | Unusual persistence actions, such as `CreateAccessKey` |
| `UnauthorizedAccess:IAMUser/MaliciousIPCaller` | API calls from a known malicious address |
| `DefenseEvasion:IAMUser/AnomalousBehavior` | Attempts to weaken logging, such as `StopLogging` |

In MITRE ATT&CK terms, abuse of a stolen cloud key maps to Valid Accounts: Cloud Accounts (T1078.004). Neither source publishes ATT&CK mappings or network indicators for this incident, so the mapping is general, not from easyDNS.

### Check your DNS, not just your logs

Export every Route 53 hosted zone the key could reach and compare it with a known-good copy. Look for new subdomains, changed MX or NS records, new TXT verification records and lowered TTLs. A record change is the outcome that hurts most and is easiest to miss.

## What should easyDNS customers do now?

In priority order:

1. **Deactivate and delete any AWS key you gave easyDNS.** easyDNS told BYOK customers to rotate immediately. Deactivating first stops use at once; deleting removes it for good.
2. **Review CloudTrail for the old key** back to at least 25 November, across every region and service, before the logs age out.
3. **Audit Route 53 records** in every zone the key could touch and revert anything you did not make.
4. **Check what the key could do.** If its policy went beyond Route 53, widen the investigation to those services and look for new IAM users, keys or roles.
5. **Issue a new, minimal key** only when easyRoute53 is back, scoped to the specific hosted zones it needs.
6. **Change easyMail passwords** and any other account that shares them, because the unsalted hashes may be cracked.
7. **Reset your control panel password** when prompted, and expect phishing that uses your real contact details.

### Longer-term lessons for any provider integration

AWS's own IAM guidance recommends temporary credentials through IAM roles instead of long-term access keys, and monitoring key use with CloudTrail. When a vendor offers role-based access instead of a pasted key, prefer it: there is then no static secret sitting in the vendor's database to steal.

## How does this compare with other recent vendor breaches?

The easyDNS case fits a pattern we have covered repeatedly this month: an attacker breaches a service provider and walks away with credentials that customers handed to it.

| Incident | Entry point | What customers lost | Our coverage |
|---|---|---|---|
| easyDNS | Internal monitoring system (per CEO) | AWS keys, mail hashes, contact data | This article |
| KARTE | Vendor platform | Integration keys for 754 companies | [KARTE breach](/experimental/karte-breach-plaid-integration-keys-754-companies/) |
| Todoist | Stolen version control credential | Emails, salted SHA1 hashes, tokens | [Todoist breach](/experimental/todoist-breach-stolen-credential-production-access/) |
| 1Password | Stolen GitHub token | Names, emails, account metadata | [1Password breach](/experimental/1password-breach-stolen-github-token/) |

What sets easyDNS apart is how directly the stolen secrets map to customer infrastructure. A leaked email address invites phishing. A leaked cloud key is access, and it stays access until the customer acts. The same lesson ran through the [Key Eater campaign against Entra app secrets](/experimental/key-eater-entra-id-app-credentials-msp-attack/): secrets held by a provider are only as safe as that provider's weakest internal system.

## What is it not?

It is not a DNS outage. easyDNS says domains, DNS, email, certificates, web forwarding and hosting were not operationally affected.

It is not, according to easyDNS, linked to the PHP2Shell vulnerabilities (CVE-2026-109618 and CVE-2026-109619).

It is not, on the evidence so far, a breach of full card data. easyDNS says it never stored full card numbers and none were obtained.

## Open questions

Several important details are still missing as of 30 November:

- **How the monitoring system was reached.** Whether it was exposed to the internet, accessed with stolen credentials or exploited through a vulnerability has not been said.
- **What the attacker did with the AWS keys.** easyDNS confirmed unauthorized use but not which actions were taken or whether DNS records were changed.
- **Who did it.** No group has claimed the attack and no attribution has been made.
- **The official numbers.** The counts come from BleepingComputer, not an easyDNS post.
- **Why the keys were readable.** Neither source says how the BYOK keys were stored or encrypted at rest.

easyDNS has promised a fuller post-mortem once forensics are complete. That document should answer most of these.

## The bottom line

The easyDNS data breach did not take a single domain offline, but it handed an attacker working AWS keys for hundreds of customers' accounts. If you ever pasted an AWS key into easyDNS, delete it, check CloudTrail and audit your Route 53 zones today. Any vendor that stores your cloud keys is part of your attack surface.

## Sources

- [easyDNS: easyDNS Data Breach (27 November 2026)](https://easydns.com/blog/2026/11/27/easydns-data-breach/)
- [easyDNS: URGENT: Rotate AWS Keys Stored in easyDNS CP Immediately (26 November 2026)](https://easydns.com/blog/2026/11/26/urgent-rotate-aws-keys-stored-in-easydns-cp-immediately/)
- [BleepingComputer: easyDNS data breach exposes customer personal info, AWS keys](https://www.bleepingcomputer.com/news/security/easydns-data-breach-exposes-customer-personal-info-aws-keys/)
- [AWS: Manage access keys for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html)
- [AWS: GuardDuty IAM finding types](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_finding-types-iam.html)
- [AWS: Logging Amazon Route 53 API calls with AWS CloudTrail](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/logging-using-cloudtrail.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
