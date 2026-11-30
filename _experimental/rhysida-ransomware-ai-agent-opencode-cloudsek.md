---
title: "Rhysida Ransomware AI Agent: 3 Ways In, None of Them New"
short_title: "Rhysida AI Agent"
description: "A Rhysida ransomware affiliate ran intrusions with the OpenCode AI agent, CloudSEK says. Every foothold came from 3 old weaknesses. How to detect and stop it."
date: 2026-11-30
order: 115
image: /assets/images/experimental/rhysida-ransomware-ai-agent-opencode-cloudsek.png
image_alt: "Rhysida ransomware AI agent case: an affiliate used the OpenCode coding agent during live intrusions"
tags: [Rhysida ransomware, OpenCode, CloudSEK, AI-assisted attacks, Metabase, ransomware, offensive AI]
tldr:
  - "CloudSEK says a Rhysida ransomware affiliate used OpenCode, an open-source AI coding agent, for reconnaissance, tooling and tracking intrusions. The research was published around 29 November 2026 after CloudSEK found the operator's staging server open to the internet."
  - "The human operator still chose targets and controlled sensitive actions. The AI supported the campaign; it did not run the ransomware on its own, according to the coverage of CloudSEK's report."
  - "Every confirmed foothold traced back to three ordinary weaknesses: leaked VPN credentials without MFA, a default administrator password, and an unpatched Metabase server (CVE-2026-72898, CVSS 10.0)."
  - "Defenders should patch Metabase and revoke its sessions, enforce MFA on every VPN, remove default credentials, use immutable backups, and watch for backup tampering and unexpected AzCopy traffic."
faq:
  - q: "Did Rhysida ransomware use an AI agent?"
    a: "According to CloudSEK, as reported by Cyber Press and GBHackers, one Rhysida affiliate used the open-source OpenCode coding agent during live intrusions in 2026. The agent helped with reconnaissance, tooling and keeping track of several intrusions, while the human operator chose targets and controlled sensitive actions."
  - q: "What is OpenCode?"
    a: "OpenCode is an open-source AI coding agent that runs in a terminal and can read files, run commands and write code with a connected language model. Its GitHub repository (anomalyco/opencode) is MIT licensed and had about 230,000 stars on 30 November 2026. It is a legitimate developer tool, not malware."
  - q: "How did the Rhysida affiliate get into networks?"
    a: "CloudSEK traced every confirmed foothold to one of three weaknesses: leaked VPN credentials on gateways without multifactor authentication, a default administrator password on an internal management service, and Metabase servers vulnerable to CVE-2026-72898. Broad scanning and password spraying produced no confirmed access on their own."
  - q: "What is CVE-2026-72898?"
    a: "CVE-2026-72898 is a critical SQL injection flaw in Metabase's unauthenticated password-reset endpoint, rated CVSS 10.0. It lets a remote attacker gain Metabase administrator access and reach connected databases. Fixed versions are 58.24, 59.21, 60.17, 61.11, 62.9 and 63.5, and Metabase has confirmed active exploitation."
  - q: "Who is behind the Rhysida AI agent attacks?"
    a: "CloudSEK attributes the infrastructure to a Russian-speaking Rhysida affiliate, based on Russian-language operator notes and Rhysida encryptor builds. Hunt.io, which documented overlapping infrastructure on 25 November 2026, assessed a Chinese-speaking crew using a Russian-authored toolkit. The two assessments disagree."
  - q: "How do I detect a Rhysida intrusion?"
    a: "Look for VPN logins without MFA from unusual locations, new or changed Metabase administrator accounts, requests to /api/session/reset_password, Veeam or other backup jobs being deleted, AzCopy transfers to unfamiliar Azure storage, files ending in .rhysida and a ransom note named CriticalBreachDetected.pdf."
  - q: "Is AI-assisted ransomware harder to stop?"
    a: "Not in this case. The AI made the operator faster and better organised, but every entry point was a known weakness that MFA, patching and credential hygiene would have closed. Standard ransomware defences still apply."
  - q: "What is Rhysida ransomware?"
    a: "Rhysida is a ransomware-as-a-service operation active since at least 2023 that steals data and encrypts systems, then threatens to publish the data. CISA, the FBI and MS-ISAC published joint advisory AA23-319A about it in November 2023, last revised in April 2025."
---

A ransomware affiliate left its whole working environment on an open server, and inside it was something new: notes written so an AI coding agent could pick up yesterday's intrusion where it left off. CloudSEK says the operator, a Rhysida ransomware affiliate, ran live attacks with OpenCode, a popular open-source coding agent.

In short: the Rhysida ransomware AI agent case is real, but the AI was an assistant, not an attacker. The human chose the victims and approved the dangerous steps, and every confirmed break-in used one of three old weaknesses: leaked VPN passwords without MFA, a default admin password, or an unpatched Metabase server.

* TOC
{:toc}

A note on sources: CloudSEK's original report, "Caught in 4K: The Rhysida Files", sits behind a bot check that blocked our reader. The CloudSEK details below come from independent coverage by Cyber Press and GBHackers, and are attributed that way. The Metabase, Hunt.io and CISA material comes from the primary pages.

## What happened in the Rhysida AI agent case?

CloudSEK researchers found a staging server that exposed a Rhysida affiliate's working files without asking for a login, according to Cyber Press. The directory held ransomware builds, stolen records and Russian-language notes recording which attacks worked, which failed and what the operator planned next.

The notes are what make the case stand out. CloudSEK found project files that preserved enough context for new AI sessions to resume earlier work, Cyber Press reports. In other words, the operator used OpenCode the way a developer would on a long project, keeping a running log so each new chat with the agent did not start from zero.

GBHackers, whose coverage was published on 30 November 2026, reports that the server also held custom command-and-control tooling, encryptor builds and stolen data from organisations in the United States, Europe, India, Brazil and Indonesia.

<figure>
  <img src="/assets/images/experimental/rhysida-ransomware-ai-agent-opencode-timeline.svg" alt="Timeline from the 2023 CISA Rhysida advisory to CloudSEK's November 2026 Rhysida files report" width="1200" height="675" loading="lazy">
  <figcaption>The Metabase flaw the affiliate abused was public for almost four months before CloudSEK's report. Data: CISA, Metabase, CSA Singapore, CloudSEK, Hunt.io.</figcaption>
</figure>

### What is Rhysida ransomware?

Rhysida is a ransomware-as-a-service operation, meaning a core group supplies the encryptor and leak site while affiliates break into victims and share the proceeds. The earliest attack listed on Wikipedia is against the Chilean army in June 2023. Later victims listed on Wikipedia include the British Library, the City of Columbus and Seattle-Tacoma International Airport.

CISA, the FBI and MS-ISAC described the group in joint advisory AA23-319A on 15 November 2023, last revised on 30 April 2025. The advisory says Rhysida mainly gets in through external remote services such as VPNs using valid stolen credentials, often where MFA is missing. Encrypted files get a `.rhysida` extension and the ransom note is a PDF named `CriticalBreachDetected`.

### What is OpenCode?

OpenCode is an open-source AI coding agent: a tool that connects a large language model to a terminal so it can read files, run commands and write code on a user's behalf. Its GitHub repository, anomalyco/opencode, describes itself as "the open source coding agent", is MIT licensed and had about 230,000 stars and 31,000 forks on 30 November 2026, according to the GitHub API.

OpenCode is a legitimate developer tool with a huge user base. Nothing in the coverage suggests a flaw in OpenCode itself. The attacker simply used it the way millions of developers use coding agents, which is exactly why it is hard to treat its presence as a signal.

## How did the attackers get in?

Despite broad scanning and repeated password-spraying attempts, CloudSEK traced every confirmed foothold to one of three weaknesses, Cyber Press reports. GBHackers adds that scans against Confluence and password spraying produced no sessions at all.

<figure>
  <img src="/assets/images/experimental/rhysida-ransomware-ai-agent-opencode-entry-points.svg" alt="Four headline figures: three entry routes, six patched Metabase branches, CVSS 10.0, 2,115 files" width="1200" height="675" loading="lazy">
  <figcaption>None of the confirmed entry points needed a new exploit. Data: CloudSEK via Cyber Press; Metabase advisory; Hunt.io.</figcaption>
</figure>

### 1. Leaked VPN credentials without MFA

Some VPN gateways accepted stolen credentials because they had no multifactor authentication, according to Cyber Press. This matches the CISA advisory's description of Rhysida's usual entry: valid accounts (MITRE ATT&CK T1078) on external remote services.

### 2. A default administrator password

At a forestry company, an internal management service still used its default administrator password, Cyber Press reports. A default credential is the password a product ships with; if nobody changes it, anyone who reads the manual can log in.

### 3. Unpatched Metabase servers (CVE-2026-72898)

The affiliate's most productive campaign targeted Metabase, a business analytics platform, Cyber Press says. CloudSEK reports that the operator exploited CVE-2026-72898 to gain administrator access and reach the databases connected to Metabase.

Recovered records included identity documents, tax and banking details, broadband subscriber credentials and API tokens. That shows why an analytics server is a high-value target: it holds live credentials for the data warehouses behind it.

## What is CVE-2026-72898 in Metabase?

CVE-2026-72898 is a critical SQL injection flaw in Metabase's unauthenticated password-reset endpoint, `POST /api/session/reset_password`. SQL injection means an attacker can smuggle database commands into input the application trusts. Metabase's GitHub advisory, published on 6 August 2026, rates it CVSS 10.0 and says it gives an unauthenticated attacker administrator access.

Bishop Fox explains the root cause in plain terms: the endpoint did not reject undeclared fields, and one unexpected value reached the user lookup as structured input that Metabase's query layer could treat as SQL. From admin access, an attacker can change settings, export data, take stored secrets and query connected databases. Bishop Fox does not claim remote code execution.

### Which Metabase versions are affected?

| Branch | Fixed in |
|---|---|
| 58.x | 58.24 |
| 59.x | 59.21 |
| 60.x | 60.17 |
| 61.x | 61.11 |
| 62.x | 62.9 |
| 63.x | 63.5 |

The same fixes apply to the open-source (0.x) and Enterprise (1.x) builds. Metabase's advisory states that it has confirmed active exploitation. Singapore's Cyber Security Agency issued its own alert on 4 November 2026, noting both active exploitation and a public proof of concept.

If you cannot upgrade at once, Metabase's documented workaround is to block `/api/session/reset_password` at the proxy. This flaw has already shown up in other cases on this site, including the [BabidiGhost jailbroken AI agent campaign](/experimental/babidighost-jailbroken-ai-agent-campaign/), which also hit Metabase.

## What did the AI agent actually do?

According to the coverage of CloudSEK's report, OpenCode helped with three jobs: reconnaissance, building tooling, and keeping track of multiple intrusions at once. The operator still chose targets and controlled sensitive actions. Cyber Press puts it plainly: the records show AI supported the campaign, not that it independently stole files or launched the ransomware.

<figure>
  <img src="/assets/images/experimental/rhysida-ransomware-ai-agent-opencode-human-vs-agent.svg" alt="Split of tasks between the human Rhysida operator and the OpenCode AI agent" width="1200" height="675" loading="lazy">
  <figcaption>The agent handled research, scripts and record-keeping; the human kept the decisions. Data: CloudSEK via Cyber Press.</figcaption>
</figure>

### Why the handover notes matter

Coding agents forget everything when a session ends. The affiliate worked around that by keeping project notes that let a fresh session resume earlier work. For a criminal juggling many victims, that is a productivity gain: less time re-reading logs, more time on the next target.

It also changes what defenders might find. Notes written for an AI are structured, explicit and complete, because the model needs context spelled out. That is presumably part of why CloudSEK could reconstruct so much: the operator documented its own campaign for the agent's benefit.

### What the AI did not do

There is no evidence in the coverage that the agent chose victims, decided to encrypt, or ran without supervision. This is assisted operation, not autonomous attack. Compare that with the cases we covered in [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/), where agents ran whole intrusion stages at machine speed.

## How did the attack unfold, step by step?

At a conceptual level, the affiliate's intrusions followed a familiar ransomware pattern. The AI sat inside that pattern rather than replacing it.

<figure>
  <img src="/assets/images/experimental/rhysida-ransomware-ai-agent-opencode-attack-chain.svg" alt="Six-stage Rhysida ransomware AI agent attack chain from scanning to encryption" width="1200" height="675" loading="lazy">
  <figcaption>A standard double-extortion chain, with the AI agent helping at the research and tooling stages. Data: CloudSEK via Cyber Press and GBHackers.</figcaption>
</figure>

### Data theft before encryption

Rhysida runs double extortion: it encrypts files and also steals a copy, then threatens to publish the data if the victim does not pay. GBHackers reports that data left victims through AzCopy, Microsoft's command-line tool for copying files to Azure storage, sent to per-victim Azure Blob containers using long-lived signed URLs. The CISA advisory already lists AzCopy among Rhysida's tools.

### Backups targeted first

The notes distinguished between ransomware that was prepared and ransomware that actually ran, Cyber Press says. At a healthcare organisation, the operator prepared a deployment that targeted Veeam backups before encryption. GBHackers goes further and describes the backups as deleted, while locked copies held elsewhere survived.

At a school, the records showed file and backup servers were encrypted, but cloud backups protected by a retention policy stayed untouched, according to Cyber Press. That is the most useful detail in the whole report for defenders: immutable backups worked.

## Who is affected, and who is behind it?

Cyber Press reports overlap with Hunt.io's investigation of 25 November 2026, including a US manufacturer and a Swiss tax office. GBHackers adds that CloudSEK links the operator, with high confidence, to a breach of a Brazilian court listed on Rhysida's leak site. CloudSEK said it began notifying identified organisations not already named on the leak site before publication.

### What Hunt.io found

Hunt.io's own report describes three exposed directories holding 2,115 files. It lists a large US hospital system with credential dumps, a US manufacturer whose Azure storage contents were listed (Hunt.io did not establish that files were downloaded), law firms targeted without success, and a Swiss tax office where scripts staged copies of the Windows domain database. Hunt.io says it could not confirm those copies left the network.

### The attribution dispute

The two research teams disagree on who is behind it.

| | Hunt.io (25 Nov) | CloudSEK (29 Nov) |
|---|---|---|
| Assessment | Financially motivated, Chinese-speaking crew in the UTC+7 band | Russian-speaking Rhysida affiliate |
| Basis | Operator scripts and working hours; Russian only in shared tooling | Russian-language operator notes and Rhysida encryptor builds |
| Overlap | Shared infrastructure and victims, per CloudSEK | Same |

Hunt.io itself stresses that language is not proof of nationality. We take no position beyond reporting both views. What matters for defenders is the same either way: the infrastructure overlaps, and the techniques are known.

## How does this compare with earlier AI-assisted ransomware?

This is not CloudSEK's first case of a ransomware affiliate with an AI coding assistant. On 5 October 2026 it documented an operator called Azazel, working with the Gentlemen ransomware group, as reported by Cyber Security News.

| | Azazel (Oct 2026) | Rhysida affiliate (Nov 2026) | AuditTeam (Nov 2026) |
|---|---|---|---|
| Researcher | CloudSEK | CloudSEK | Kaspersky |
| How AI was used | Reverse shell registered as an MCP tool; AI interface carried attack commands | OpenCode for recon, tooling and tracking intrusions | Code patterns suggest LLM-assisted malware development |
| Human role | Ran the operation | Chose targets, approved sensitive actions | Ran the operation |
| Main entry | Secrets in GitLab pipelines; SSRF in an imaging API | Leaked VPN creds, default password, Metabase | Not the focus of the report |
| How found | Exposed directory and storage | Exposed staging server | Incident response and telemetry |

MCP, the Model Context Protocol, is a standard way to connect an AI assistant to external tools. Azazel turned that into a command channel. The Rhysida affiliate's use was more conventional, closer to the LLM-assisted development we described for [AuditTeam ransomware](/experimental/auditteam-ransomware-opsagent-audit-fee/).

The common thread across all three: the AI raised the operator's speed and organisation, and the operator's own sloppiness (open directories, misconfigured storage) is how researchers found them.

## How do you detect a Rhysida AI agent intrusion?

You do not detect the AI. You detect the intrusion. OpenCode running on a developer laptop is normal; what matters is the access and behaviour around it.

### Log sources to check

- **VPN and identity logs:** successful logins without an MFA step, logins from new countries or hosting providers, and password-spraying patterns (many accounts, few attempts each).
- **Metabase:** requests to `/api/session/reset_password` in reverse-proxy logs, new or changed administrator accounts, unexpected API keys, and unusual query history against connected databases.
- **Backup platforms:** deleted Veeam jobs or restore points, retention changes, and failed backup alerts shortly before an outage.
- **Cloud egress:** AzCopy or Azure Storage Explorer runs on servers that do not normally use them, and large transfers to unfamiliar storage accounts.
- **Endpoints:** files ending in `.rhysida`, a `CriticalBreachDetected.pdf` note, PsExec and RDP lateral movement, and `ntdsutil.exe` used to copy the domain database.

### ATT&CK techniques

The CISA advisory maps Rhysida activity to, among others, T1078 (valid accounts), T1059.001 (PowerShell), T1003.003 (NTDS credential dumping), T1021.001 (RDP), T1219 (remote access software), T1070.001 (clearing Windows event logs), T1486 (data encrypted for impact) and T1657 (financial theft). The Metabase entry fits T1190 (exploit public-facing application) and the backup targeting fits T1490 (inhibit system recovery); those two mappings are ours.

### Indicators

Cyber Press lists two IP addresses from CloudSEK's report: a C2 receiver at 62.106.66[.]187 and an exfiltration forwarding server at 5.255.101[.]162. Hunt.io publishes its own list, including a Mythic control server at 45.83.182[.]68. Use the original reports for full indicator lists, and check current ownership before blocking any IP.

## How do you protect against it?

1. **Patch Metabase now** to 58.24, 59.21, 60.17, 61.11, 62.9 or 63.5 or later. If the reset endpoint was ever internet-facing, follow Metabase's post-upgrade steps: delete all rows in `core_session`, review API keys and admins, and rotate every connected database credential.
2. **Enforce MFA on every VPN gateway**, including legacy and secondary ones, and remove guest accounts.
3. **Hunt for default credentials** on internal management services, appliances and admin consoles. Treat any you find as already compromised.
4. **Make backups immutable.** The school's retention-locked cloud backups survived; the healthcare organisation's Veeam backups were targeted first. Keep at least one copy that cannot be deleted from the production domain.
5. **Watch outbound storage traffic.** Alert on AzCopy and similar tools on servers, and on new storage accounts receiving data.
6. **Put analytics platforms behind access controls.** Metabase, Grafana and similar dashboards hold credentials to your data. Do not expose them directly to the internet.
7. **Set a policy for AI coding agents** in your own estate: which agents are allowed, which credentials they can reach, and where their logs go. That will not stop an attacker using their own copy, but it keeps your developers' agents from becoming the next entry point.

## What is still unknown?

- **How much work the agent did.** No source quantifies the share of activity OpenCode performed. "Assisted" covers a wide range.
- **Which model sat behind OpenCode.** The coverage does not say which language model the operator connected.
- **Whether backups were deleted or only targeted.** Cyber Press describes a prepared deployment against Veeam; GBHackers describes deletion.
- **Who the operators are.** CloudSEK and Hunt.io disagree, and neither names a person or a state.
- **Victim count.** Neither report gives a total number of affected organisations.
- **The primary report itself.** We could not read CloudSEK's page directly, so treat CloudSEK details here as reported by others until you check the original.

## The bottom line

A Rhysida affiliate used an AI coding agent to work faster and stay organised, but it still walked in through leaked passwords, a default login and a months-old Metabase bug. AI-assisted ransomware is still ransomware: MFA, patching and immutable backups would have stopped or limited every confirmed intrusion in this report.

## Sources

- Cyber Press, [Rhysida Ransomware Hackers Use AI Assistant to Steal Data and Encrypt Company Servers](https://cyberpress.org/rhysida-uses-ai-assistant/) (30 November 2026)
- ZeroHour summary of GBHackers, [Rhysida affiliate used an AI agent to delete backups and encrypt servers](https://zerohour.day/item/c987e5873a4aae377bed3fbfefdf0e7295d6a892) (30 November 2026)
- CloudSEK, [Caught in 4K: The Rhysida Files](https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks) (original report; not directly readable in this run)
- Hunt.io, [US hospital credentials taken, a US manufacturer's cloud accessed, law firms and federal agencies next](https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms) (25 November 2026)
- Security Affairs, [Open Directories Expose a Crew Targeting US Hospitals and Law Firms](https://securityaffairs.com/204278/cyber-crime/open-directories-expose-a-crew-targeting-us-hospitals-and-law-firms.html)
- Metabase, [GHSA-vwf4-m7j8-wcjf: SQL injection using an unauthenticated endpoint leading to admin access](https://github.com/metabase/metabase/security/advisories/GHSA-vwf4-m7j8-wcjf) (6 August 2026)
- Bishop Fox, [Critical SQL Injection in Metabase via Password Reset: CVE-2026-72898](https://bishopfox.com/blog/critical-sql-injection-in-metabase-via-password-reset-cve-2026-72898)
- Cyber Security Agency of Singapore, [Active Exploitation of Metabase Vulnerability (AL-2026-158)](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-158/) (4 November 2026)
- CISA, FBI and MS-ISAC, [#StopRansomware: Rhysida Ransomware (AA23-319A)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-319a)
- Cryptika (republishing Cyber Security News), [Ransomware Hacker Uses AI Coding Assistant as Attack Channel Against Enterprise Networks](https://www.cryptika.com/ransomware-hacker-uses-ai-coding-assistant-as-attack-channel-against-enterprise-networks/) (Azazel case)
- Wikipedia, [Rhysida (hacker group)](https://en.wikipedia.org/wiki/Rhysida_(hacker_group))
- GitHub API, [anomalyco/opencode](https://github.com/anomalyco/opencode) repository data (30 November 2026)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
