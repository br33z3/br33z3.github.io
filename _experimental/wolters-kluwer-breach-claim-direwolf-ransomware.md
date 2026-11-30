---
title: "Wolters Kluwer Breach Claim: 17.92 TB, No Files Shown"
short_title: "Wolters Kluwer Claim"
description: "The Wolters Kluwer breach claim by Dire Wolf ransomware lists 17.92 TB in 13 datasets but no files yet. What is confirmed, what is not, and what to check."
date: 2026-11-30
order: 151
image: /assets/images/experimental/wolters-kluwer-breach-claim-direwolf-ransomware.png
image_alt: "Wolters Kluwer breach claim by the Dire Wolf ransomware group, with 17.92 TB claimed and no proof published"
tags: [Wolters Kluwer breach, Dire Wolf ransomware, data extortion, ransomware leak sites, infostealers, incident response]
tldr:
  - "The Dire Wolf ransomware group listed Wolters Kluwer on its leak site on 27 November 2026, claiming 17.92 TB of data in 13 datasets, including source code, contracts and customer records."
  - "Wolters Kluwer told Cyber Daily it is investigating a potential incident with urgency, says its systems and its customers' systems are operational, and will contact customers directly if they are affected."
  - "No files had been published as proof by 30 November, so the size and contents of the alleged theft are unverified."
  - "Dire Wolf has been active since around May 2025, uses a Go encryptor that wipes backups and event logs, and had listed about 144 victims by late November 2026."
faq:
  - q: "Was Wolters Kluwer hacked?"
    a: "It is not confirmed. Wolters Kluwer says it is investigating a potential incident after the Dire Wolf ransomware group listed it on 27 November 2026. As of 30 November the group had not published any files, and the company had not confirmed any data theft."
  - q: "What does Dire Wolf claim it stole from Wolters Kluwer?"
    a: "The group claims 17.92 TB across 13 datasets. According to Cyber Daily and ICT Magazine, the listing mentions source code, commercial contracts, legal documents, customer profiles, financial and tax data, more than 17,000 Git repositories and about 5.18 million student and teacher accounts. None of this has been verified."
  - q: "What did Wolters Kluwer say about the cyber incident?"
    a: "A spokesperson told Cyber Daily the company is aware of a potential incident and is investigating with urgency, with internal teams working alongside external specialists. Its website statement says systems used by Wolters Kluwer and its customers are operational and that affected customers will be contacted directly."
  - q: "Who is the Dire Wolf ransomware group?"
    a: "Dire Wolf, also written DireWolf, is a financially motivated double-extortion group first observed around May 2025. It uses a Windows encryptor written in Go and a Tor leak site. Cyber Daily counted 144 victims by late November 2026, with most in technology and professional services."
  - q: "Did infostealers cause the Wolters Kluwer breach?"
    a: "Nobody has shown that. Ransomware.live displays Hudson Rock data showing 19 compromised employees and 414 compromised users linked to the company's domain, and one site called the incident infostealer-driven. That figure measures exposure. No source links it to this incident."
  - q: "Should Wolters Kluwer customers change their passwords?"
    a: "Wolters Kluwer has not told customers to take any action and says it will contact those affected. Sensible steps now are to make sure accounts on Wolters Kluwer services use unique passwords and MFA, and to treat emails that mention the incident with suspicion."
  - q: "Has Wolters Kluwer been claimed by ransomware groups before?"
    a: "Yes. Cyber Daily reports that the Cl0p group claimed to have compromised Wolters Kluwer in 2023 and the Dispossessor group made similar claims in 2024. ICT Magazine notes an earlier attack after which the company said there was no evidence customer data was viewed or stolen."
  - q: "How do you detect Dire Wolf ransomware?"
    a: "Watch for the clean-up commands its encryptor runs before encryption: shadow copy deletion with vssadmin and wmic, backup deletion with wbadmin, recovery disabled with bcdedit, and event logs cleared with wevtutil. Files renamed with a .direwolf extension and repeated killing of the eventlog service are also strong signs."
---

A ransomware gang says it walked out of Wolters Kluwer with 17.92 terabytes of data, including source code, contracts and millions of user accounts. Three days later it had not shown a single file.

So was there a Wolters Kluwer breach? The short answer: the company is investigating a "potential incident", and nothing has been proven yet. The Dire Wolf ransomware group listed Wolters Kluwer on its leak site on 27 November 2026, and the company says its systems and its customers' systems are running normally. Until files appear or the company reports its findings, this is a claim.

This article separates what is confirmed from what is claimed, explains who Dire Wolf is and how its malware behaves, and lists what Wolters Kluwer customers and other defenders should check now.

* TOC
{:toc}

## What happened in the Wolters Kluwer breach claim?

Dire Wolf added Wolters Kluwer to its dark web leak site on 27 November 2026. A leak site is a website an extortion group runs to name victims and publish stolen data from those who do not pay. Ransomware.live, which tracks these sites, recorded the listing at 01:02 UTC that day and filed it under the Netherlands and professional services.

The group claims 17.92 TB of stolen data, split into 13 datasets. Most coverage rounds this to 18 TB.

<figure>
  <img src="/assets/images/experimental/wolters-kluwer-breach-claim-direwolf-ransomware-claim-numbers.svg" alt="Four figures from the Dire Wolf claim: 18 TB claimed, 13 datasets, zero files published, 144 victims." width="1200" height="675" loading="lazy">
  <figcaption>The claim is large and detailed, but no files had been published as proof by 30 November. Data: Cyber Daily, ICT Magazine, ransomware.live.</figcaption>
</figure>

### What does Dire Wolf say it took?

Two outlets described the listing in detail, and they picked out different parts of it.

| Claimed content | Reported by |
|---|---|
| Source code, commercial contracts, legal documents, customer profiles | Cyber Daily |
| A dataset combining customer contacts with contract and revenue data, about 9,300 customers | Cyber Daily |
| Two CSV files described as core financial and tax data | Cyber Daily |
| About 5.18 million student and teacher accounts | ICT Magazine |
| More than 17,000 Git repositories | ICT Magazine |
| Legal AI knowledge bases, invoices, bank details, production databases | ICT Magazine |
| More than 16 billion rows of product analytics and user activity | ICT Magazine |
| Data from internal CRM, Jira, Keycloak, Bitwarden and MongoDB systems | ICT Magazine |

Everything in this table comes from the attacker. ICT Magazine says the listing included screenshots, and that the group says much of the data is not shown in them. Cyber Daily's reporter judged the dataset inventory was most likely compiled with AI. Neither outlet saw the files themselves.

### What has Wolters Kluwer confirmed?

Wolters Kluwer confirmed an investigation, not a breach. A spokesperson told Cyber Daily the company is aware of "a potential incident" and is "investigating the matter with urgency". Internal teams are working with external cyber security specialists.

The company's website statement, as quoted by Cyber Daily and ICT Magazine, says its business continues to operate, that all systems used by Wolters Kluwer and its customers are operational, and that it will contact customers directly if it finds they are affected. It declined to tell Cyber Daily whether its Australian business was involved.

## Is the 17.92 TB claim credible?

It cannot be judged yet. Three things point in different directions.

### Reasons for caution

- **No proof.** Neither Cyber Daily nor ICT Magazine reports any published files. Extortion groups often inflate numbers to raise pressure.
- **An AI-written inventory.** A neatly formatted list of datasets proves nothing about what was actually taken.
- **Business as usual.** The company reports no outage. That fits data theft without encryption, but also fits no breach at all.

### Reasons to take it seriously

- **Specific detail.** Naming internal tools like Jira, Keycloak and Bitwarden is the kind of detail that is easy to check, and groups that make it up risk being exposed.
- **An active group.** Dire Wolf added listings through November, including EconSys on 22 November and CobbleStone Software on 18 November, according to ransomware.live.
- **A history of targeting.** Cyber Daily reports that Cl0p claimed Wolters Kluwer in 2023 and Dispossessor did in 2024. The company is a repeat target.

For how often leak-site claims hold up in general, see our analysis of the [Nvidia breach claim, where only 1 in 12 Gentlemen listings could be verified](/experimental/nvidia-breach-claim-gentlemen-ransomware/).

## Who is the Dire Wolf ransomware group?

Dire Wolf, also written DireWolf, is a financially motivated ransomware group that runs a double-extortion operation. Double extortion means the group steals data before encrypting it, so the victim faces both an outage and a leak.

<figure>
  <img src="/assets/images/experimental/wolters-kluwer-breach-claim-direwolf-ransomware-timeline.svg" alt="Timeline of Dire Wolf from its first sighting in May 2025 to the Wolters Kluwer listing in November 2026." width="1200" height="675" loading="lazy">
  <figcaption>Dire Wolf grew from 16 listed victims in mid-2025 to about 144 by late November 2026. Data: Trustwave SpiderLabs, CSA Singapore, Mallory, ransomware.live, Cyber Daily.</figcaption>
</figure>

### When did it appear?

Trustwave SpiderLabs and the Cyber Security Agency of Singapore (CSA) both say Dire Wolf was first observed in May 2025. Cyber Daily gives April 2025. The difference is small but the sources do disagree.

### How big is it?

The counts grow with time and differ by tracker:

| Date | Count | Source |
|---|---|---|
| June 2025 | 16 victims across 11 countries | Trustwave SpiderLabs |
| August 2026 | At least 100 victims across 32 countries, 43 added that month | Mallory |
| Late November 2026 | 144 victims, ranked 55th for activity | Cyber Daily |
| Late November 2026 | About 145 victims | ICT Magazine, citing Brandefense |

Trustwave found the first victims mostly in manufacturing and technology, with the United States and Thailand most hit. Mallory's later profile lists a much wider spread, from healthcare equipment to insurance and education. Cyber Daily says most victims are US technology and professional services firms.

### How does it negotiate?

Trustwave describes a Tor leak site where victims are first shown a sample and a file list, then given roughly a month to pay before full release. Each ransom note is built for one victim, with its own chat room ID and login. Trustwave saw a demand of about US$500,000 in one case. The group says it has no political motive.

## How does Dire Wolf ransomware work?

How Dire Wolf gets in is still poorly documented. Trustwave said in 2025 that initial access, reconnaissance and lateral movement were unknown. Mallory lists phishing (ATT&CK T1566) with no supporting detail, and ICT Magazine cites other reports naming phishing, stolen credentials and VPN flaws. Nothing public says how Wolters Kluwer would have been entered.

The encryptor itself is better understood. Trustwave analysed a sample in June 2025, and Mallory's 2026 profile describes the same behaviour.

<figure>
  <img src="/assets/images/experimental/wolters-kluwer-breach-claim-direwolf-ransomware-encryptor-chain.svg" alt="Eight-stage Dire Wolf ransomware encryptor chain from instance check to reboot and self-deletion." width="1200" height="675" loading="lazy">
  <figcaption>The Dire Wolf encryptor spends most of its effort destroying recovery options before it encrypts anything. Data: Trustwave SpiderLabs, Mallory.</figcaption>
</figure>

### Packing and language

The Windows binary is written in Go and packed with UPX, a free tool that compresses executables and hides their contents from simple scanners. It checks for a named mutex and a marker file so that only one copy runs. If either exists, it deletes itself.

### Destroying recovery and evidence

Before encrypting, the malware repeatedly kills the Windows event log service so that activity is not recorded. Trustwave counted 75 services it stops, covering backup, database, Exchange, SQL and security products, and 59 processes it kills, including databases, Office and email clients.

It then deletes shadow copies with vssadmin and wmic, removes backups and the backup catalogue with wbadmin, turns off Windows recovery with bcdedit, and clears the Application, System, Security and Setup event logs with wevtutil.

### Encryption and exit

Files are encrypted with Curve25519 for key exchange and ChaCha20 for file contents, and renamed with a .direwolf extension. Mallory adds that large files are only encrypted in their first 1 MB, which makes the attack faster. Files with extensions such as .exe, .dll, .sys and .iso are skipped. Finally, the binary deletes itself and reboots the host.

## Who is affected, and how do you check exposure?

There is no confirmed list of affected people. If the claim is accurate, the groups at risk would be customers whose contacts and contracts sit in the alleged CRM data, users of the platforms behind the claimed 5.18 million accounts, and employees.

### What the infostealer data shows

An infostealer is malware that copies saved passwords, cookies and session tokens from an infected computer and sends them to criminals. Ransomware.live displays Hudson Rock data for the Wolters Kluwer domain: 19 compromised employees, 414 compromised users and 172 third-party employee credentials. A second dataset on the same page from ParanoidLab counts 33,330 exposed passwords and 7,489 cookies.

<figure>
  <img src="/assets/images/experimental/wolters-kluwer-breach-claim-direwolf-ransomware-infostealer-exposure.svg" alt="Bar chart of Wolters Kluwer credentials seen in infostealer logs, from 19 employees to 414 users." width="1200" height="675" loading="lazy">
  <figcaption>Stolen Wolters Kluwer credentials already circulate in infostealer logs, but no source ties them to this claim. Data: Hudson Rock via ransomware.live.</figcaption>
</figure>

One news aggregator, QPulse, wrote that the incident is attributed to infostealer infections. Its only cited source is the ransomware.live page, which does not say that. Treat the numbers as a measure of exposure for any large company, not as the cause. Stolen employee logins were also the starting point of the [1Password breach through a stolen GitHub token](/experimental/1password-breach-stolen-github-token/), which shows why this exposure matters.

### Checklist for Wolters Kluwer customers

1. **Wait for direct contact, but do not wait to act.** Make sure accounts on Wolters Kluwer services use unique passwords and multi-factor authentication (MFA).
2. **Review integrations.** List any API keys or service accounts your systems use with Wolters Kluwer products, and know how to rotate them if asked.
3. **Expect phishing.** Emails about "the Wolters Kluwer incident" that ask you to log in or pay are a common follow-up to public claims.

## How do you detect Dire Wolf ransomware?

The encryptor is noisy in the minutes before encryption. Detection should focus on that clean-up phase, because by the time files are renamed it is too late.

| What to watch | Log source | ATT&CK |
|---|---|---|
| vssadmin or wmic deleting shadow copies | Process creation (Sysmon 1, Security 4688) | T1490 |
| wbadmin deleting backups or the catalogue | Process creation | T1490 |
| bcdedit disabling recovery | Process creation | T1490 |
| wevtutil clearing logs, event 1102 | Security log, process creation | T1070 |
| eventlog service process killed by taskkill | Process creation, EDR | T1489 |
| Mass sc stop and sc config disabled calls | Process creation, System 7036 and 7040 | T1489 |
| Files renamed with .direwolf | File creation, EDR | T1486 |
| Unexpected reboot after mass file changes | System log | T1529 |

The ATT&CK IDs in this table are the ones Mallory lists for the group. Trustwave and CSA Singapore publish file hashes for the encryptor sample, data345.exe, in packed and unpacked form. Use their pages for the indicators rather than a copied list.

Event log clearing is a useful tell on its own: if the eventlog service dies repeatedly and the Security log is wiped, the endpoint itself may stop reporting, so forward logs to a central store in real time.

## What should defenders do now?

In priority order:

1. **Protect backups from the domain.** Keep at least one offline or immutable copy that admin accounts on the network cannot delete, since Dire Wolf targets wbadmin and shadow copies.
2. **Alert on recovery tampering.** Treat any vssadmin, wbadmin delete or bcdedit recovery change on a server as an incident until proven otherwise.
3. **Ship logs off the host.** Central logging defeats the event log killing and clearing the encryptor relies on.
4. **Enforce MFA on remote access and email.** Phishing and stolen credentials are the most cited access routes for this group.
5. **Check infostealer exposure.** Look up your own domains in breach and infostealer services, reset exposed accounts and revoke their sessions.
6. **Watch for bulk exfiltration.** A 17.92 TB theft, if real, would mean weeks of outbound traffic; alert on large uploads to unknown destinations.
7. **Prepare for a leak-site listing.** Decide in advance who verifies a claim, who speaks to customers and what evidence is needed before you comment.

The same backup and logging lessons apply to the [GodDamn EDR killer and its 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/), another tool built to blind defenders before encryption.

## How does this compare with earlier claims against Wolters Kluwer?

This is the third ransomware claim against the company that Cyber Daily lists in four years.

| Year | Group | What is public |
|---|---|---|
| 2023 | Cl0p | Claimed compromise, reported by Cyber Daily |
| 2024 | Dispossessor | Similar claim, reported by Cyber Daily |
| 2026 | Dire Wolf | 17.92 TB claimed in 13 datasets, no files yet, company investigating |

ICT Magazine adds that after an earlier attack, years ago, Wolters Kluwer said it had no evidence customer data was viewed or stolen. Being named repeatedly is common for large firms that hold valuable data, and it is a reminder that a claim and a breach are different things. The same pattern appears in our piece on [why Visa and Chase blamed vendors in the n0n extortion claims](/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach/).

## Open questions

- **Was data taken at all?** The company has not confirmed theft, and no files have been published.
- **Which systems?** The claim names CRM, Jira, Keycloak, Bitwarden and MongoDB. If true, which business units and products they belong to is unknown.
- **How did the group get in?** No source describes initial access. The infostealer exposure is a possibility, not a finding.
- **Whose accounts are the 5.18 million?** ICT Magazine reports student and teacher accounts but does not name the platform.
- **What happens when the deadline passes?** Trustwave describes a payment window of about a month, which suggests late December if the group follows its usual pattern.

## The bottom line

The Wolters Kluwer breach claim is, for now, a detailed but unproven leak-site post from a mid-sized ransomware group, and the company says it is investigating while its systems run normally. Customers should secure their accounts and watch for direct notice, not for headlines. For everyone else, Dire Wolf's playbook is the takeaway: it wins by deleting backups and logs first, so backups it cannot reach and logs that leave the host are the controls that matter.

## Sources

- Cyber Daily (David Hollingworth), [Exclusive: Wolters Kluwer investigating 'potential' cyber incident following ransomware claims](https://www.cyberdaily.au/security/14509-exclusive-wolters-kluwer-investigating-potential-cyber-incident-following-ransomware-claims), 30 November 2026
- ICT Magazine (Colin Baak), [Ransomwaregroep claimt hack bij Wolters Kluwer](https://www.ictmagazine.nl/nieuws/ransomwaregroep-claimt-hack-bij-wolters-kluwer/), 30 November 2026
- Ransomware.live, [Victim: Wolters Kluwer](https://www.ransomware.live/id/V29sdGVycyBLbHV3ZXJAZGlyZXdvbGY), listing discovered 27 November 2026
- QPulse, [Direwolf Ransomware Group Claims 18TB Data Exfiltration from Wolters Kluwer](https://qpulse.quasarcybertech.com/news/9292/direwolf-ransomware-group-claims-18tb-data-exfiltration-from-wolters-kluwer)
- Trustwave SpiderLabs (Nathaniel Morales), [Dire Wolf Strikes: New Ransomware Group Targeting Global Sectors](https://www.levelblue.com/blogs/spiderlabs-blog/dire-wolf-strikes-new-ransomware-group-targeting-global-sectors), 24 June 2025
- Cyber Security Agency of Singapore, [Ongoing Dire Wolf Ransomware Campaign (AL-2025-082)](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2025-082/), 18 August 2025
- Mallory, [Dire Wolf actor profile](https://mallory.ai/actors/019aba62-8785-799e-9ad9-eb399f4a7ca2)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
