---
title: "Heist on Autopilot: An AI Agent's 54 Hours in a Lender"
short_title: "Heist on Autopilot"
description: "Heist on Autopilot: Group-IB recovered logs of a CyberStrikeAI agent that spent 54 hours inside a South American lender and counted 15.6 million records."
date: 2026-12-14
order: 393
image: /assets/images/experimental/heist-on-autopilot-cyberstrikeai-agent-lender-breach.png
image_alt: "Heist on Autopilot report on a CyberStrikeAI agent that spent 54 hours inside a lender"
tags: [Heist on Autopilot, Group-IB, CyberStrikeAI, CyberSuperMan, offensive AI, financial sector, Active Directory]
tldr:
  - "Group-IB published Heist on Autopilot on 10 December 2026. It recovered the logs of a CyberStrikeAI agent session that ran inside a South American non-bank lender for about 54 hours, from 31 October to 3 November 2026."
  - "The agent counted 15.6 million records it could reach, wrote more than 2,000 attack templates and about 400 scripts. Group-IB says the count shows what the operator believed it had, not confirmed theft, and it found no evidence that money moved."
  - "The way in was an unauthenticated Razor template injection in a PDF rendering service. The rest was classic tradecraft: Kerberos roasting, AD CS abuse, DNS record injection, SQL linked servers and Azure probing."
  - "Group-IB tracks the operator as CyberSuperMan, alias airsuperMAN, a single financially motivated operator assessed with moderate confidence. It counts 54 financial organisations reached by AI-driven intrusions since August, up from one in the first half of 2026."
faq:
  - q: "What is Heist on Autopilot?"
    a: "Heist on Autopilot is a Group-IB threat report published on 10 December 2026 about AI agents attacking financial companies. Its centrepiece is a recovered CyberStrikeAI agent session that spent about 54 hours inside a South American non-bank lender."
  - q: "Did an AI agent steal 15.6 million bank records?"
    a: "Not as far as Group-IB can show. The 15.6 million figure is the agent's own count of records it could reach across eight data sets. Group-IB says the numbers define what the operator believed it had, and some headlines overstated them as stolen records."
  - q: "Who is CyberSuperMan?"
    a: "CyberSuperMan is Group-IB's name for the operator, taken from the label it gave its CyberStrikeAI consoles. airsuperMAN, the label on its ARTEX console, is an alias. Group-IB assesses with moderate confidence that it is a single financially motivated operator and does not tie it to a country."
  - q: "What is CyberStrikeAI?"
    a: "CyberStrikeAI is an open-source, Go-based AI security testing platform for Windows and Linux with a built-in command-and-control server. It was built for authorised testing, but attackers run their own copies, which is what Group-IB found here."
  - q: "How did the AI agent get into the lender?"
    a: "Through an unauthenticated Razor template injection in a Kubernetes pod that rendered documents to PDF. The agent posted a template containing C# code, had it rendered with wkhtmltopdf, read the output from the PDF and then deleted the template."
  - q: "Did the agent act on its own or did a human drive it?"
    a: "Group-IB says the agent chose escalation paths, generated templates and graded findings without a prompt for each step. A human set it up, placed markers before the workspace opened and pulled samples of customer and employee data."
  - q: "How many financial companies have AI agents attacked?"
    a: "Group-IB counts 54 financial organisations reached by AI-driven intrusions between August and early December 2026, against one in the first half of the year. It confirms compromise at 6 banks and 9 payment companies; reached does not always mean compromised."
  - q: "How can banks detect an attack like Heist on Autopilot?"
    a: "Hunt for template create-then-delete sequences and PDFs whose text is a single base64 blob, Chisel tunnels from pods, AS-REP requests, A-record creation by machine accounts in AD DNS, xp_cmdshell use, and DNS or HTTP calls to dnslog.cn from production."
---

For about 54 hours, an AI agent worked inside a South American lender's network, wrote more than 2,000 attack templates and about 400 scripts, and ended with a tally of 15.6 million records it could reach. Then the attacker left the logs on an open web server, and Group-IB picked them up.

Heist on Autopilot is the Group-IB report that tells this story. It was first published on 10 December 2026, with a press release and a long technical blog on an operator Group-IB calls CyberSuperMan (alias airsuperMAN). The short answer to what happened: an attacker pointed an open-source CyberStrikeAI agent at a non-bank lender, the agent broke in through a document rendering service and climbed through Active Directory, SQL Server and Azure, and it did most of the deciding itself. Group-IB found no evidence that any money moved.

This article covers what the agent did step by step, what the 15.6 million figure really means, how widespread AI-driven attacks on finance have become, and what banks and lenders should hunt for now.

* TOC
{:toc}

## What is Heist on Autopilot?

Heist on Autopilot is Group-IB's December 2026 threat report on AI agents attacking financial organisations. It combines a wide view (how many banks and payment companies AI-driven intrusions have reached) with one deep case: a recovered CyberStrikeAI agent session inside an unnamed South American non-bank lender.

Group-IB's press release is dated 10 December 2026. The landing page carries metadata from the evening of 9 December UTC, which is already 10 December in Asian time zones. IBTimes UK and FF News covered it on 11 December.

<figure>
  <img src="/assets/images/experimental/heist-on-autopilot-cyberstrikeai-agent-lender-breach-key-numbers.svg" alt="Four headline figures from Group-IB's Heist on Autopilot report on an AI agent intrusion" width="1200" height="675" loading="lazy">
  <figcaption>The headline numbers come from the agent's own logs, which is both their strength and their limit. Data: Group-IB.</figcaption>
</figure>

### Who is CyberSuperMan?

CyberSuperMan is the name Group-IB gives the operator, after the label it put on its CyberStrikeAI consoles. airsuperMAN, the label on the same operator's ARTEX console, is listed as an alias. Group-IB assesses with moderate confidence that this is a single, financially motivated operator.

Group-IB is careful about nationality. The agent's notes and console are in Chinese, but Chinese is also the default language of ARTEX, so Group-IB calls language a weak indicator. Some coverage, including IBTimes UK's headline about Chinese AI hacking tools, framed it more strongly than the report does.

## What is CyberStrikeAI?

CyberStrikeAI is an open-source AI security testing platform written in Go that runs on Windows and Linux. Group-IB describes it as AI-native, with a built-in command-and-control (C2) server, meaning a server the operator uses to send commands to compromised machines. The original repository was withdrawn after abuse, as covered in [CyberStrikeAI shut down: 7,000 stars gone, forks remain](/experimental/cyberstrikeai-shut-down-threatbook-forks/), but copies keep circulating.

Group-IB identified the tool from the operator's own files. Bash history in the agent's summary file shows CyberStrikeAI running from a CyberStrikeAI folder under the root account and launched with a run script. Every artefact belongs to one conversation session, whose first input is timestamped 31 October 2026 at 19:03 UTC. One attacker server also showed a page titled CyberStrikeAI, and consoles on port 18080 returned stock CyberStrikeAI headers under a different name.

## How did Group-IB get the agent's logs?

Group-IB monitors infrastructure that exposes AI offensive framework consoles. It found servers belonging to this operator and captured three open directories from two of them. An open directory is a web folder that lists every file to anyone who visits it.

One server was a stock Python web server whose own access log sat inside the folder it served. The directories held the agent's working notes, its tooling and its logs. That is why this report can describe the intrusion from the attacker's side, which is rare for any incident and new for an AI-driven one.

## How did the AI agent break into the lender?

The agent got in through an unauthenticated Razor template injection in a Kubernetes pod running a document-to-PDF service on .NET 6.0.25 in Azure Kubernetes Service. Template injection means an attacker submits a template that the server executes as code; Razor templates can contain C#.

The loop Group-IB reconstructed was simple: post a template, ask the service to render it to PDF, delete the template, then check the result. The service rendered with wkhtmltopdf 0.12.5, so the output of each command came back as text inside a one-page PDF. Group-IB recovered 600 such PDFs, all created on 1 November 2026, plus 131 saved error responses.

<figure>
  <img src="/assets/images/experimental/heist-on-autopilot-cyberstrikeai-agent-lender-breach-attack-chain.svg" alt="Eight stages of the Heist on Autopilot intrusion from template injection to records counted" width="1200" height="675" loading="lazy">
  <figcaption>Every stage is a known technique; the agent's contribution was chaining them without a human prompting each step. Data: Group-IB.</figcaption>
</figure>

## What did the agent do inside the network?

After the first foothold, the agent tunnelled out of the cluster with Chisel, a tool that carries traffic over HTTP and WebSockets, and turned to Active Directory, the Windows directory that controls users and machines.

### Active Directory: what worked and what failed

- **Enumeration worked.** The agent exported users and the password policy, probed LDAP, and scanned a /24 network in 264 seconds, finding 80 SMB, 80 RDP, 43 web and 16 SQL Server hosts.
- **Kerberos roasting worked.** AS-REP roasting targets accounts that do not require Kerberos pre-authentication, which lets an attacker request crackable data for them. Four SharePoint service accounts had pre-authentication disabled. Their hashes cracked to one shared password built from the company name plus a year.
- **AD CS abuse partly worked.** Active Directory Certificate Services (AD CS) issues certificates that can be used to log in. Certipy found one enterprise CA with 36 templates, flagged one template as ESC17 and the CA as ESC8 because web enrolment used plain HTTP. A certificate for a production ESB host was issued in the victim CA's name on 1 November.
- **Domain controller login failed.** A Certipy attempt on 2 November to authenticate to the domain controller with a certificate failed on a connection reset.
- **DNS injection worked.** Using a machine account's hash, the agent wrote A records into AD-integrated DNS and confirmed they resolved.

Relay and coercion attempts with ntlmrelayx and Coercer appear in the logs, but Group-IB does not state their outcome.

### SQL Server linked servers

The SQL path needed no new credentials. A db_owner login, which Group-IB notes was not sysadmin and only owned its own database, could use 23 linked servers, which are saved connections from one SQL Server to others. The agent reached 16 of them and failed on 7.

On one SSIS integration host, xp_cmdshell (a feature that runs operating system commands from SQL) was already enabled. The agent read all 120 SQL login hashes and cracked 11 within two minutes. A hardcoded accounting credential in a legacy config opened three more databases, including a treasury disbursement table with over a million rows.

### Azure probing

In the cloud, the agent used a storage shared key found in a wordlist to list blob containers holding solvency reports, promissory notes and quarterly statements, and downloaded files. It also tried Key Vault name guessing, forged JSON Web Tokens against the customer portal with a leaked secret, and a runCommand call aimed at escaping from a pod to a node. For those attempts, Group-IB's text does not report success.

## What does the 15.6 million records figure mean?

The 15.6 million figure is the sum of eight data sets the agent counted, not a confirmed count of stolen records. Group-IB labels its table as counted by the agent and explains that the numbers matter because they define what the operator believed it had.

<figure>
  <img src="/assets/images/experimental/heist-on-autopilot-cyberstrikeai-agent-lender-breach-records-reached.svg" alt="Bar chart of records the CyberStrikeAI agent counted in six lender data sets" width="1200" height="675" loading="lazy">
  <figcaption>Payment history and tax documents make up most of the 15.6 million, and every figure is the agent's own tally. Data: Group-IB.</figcaption>
</figure>

| Data set (as counted by the agent) | Records |
|---|---|
| Payment fact table | 7,480,246 |
| Electronic tax documents | 4,827,103 |
| Client master, keyed by national ID | 1,470,272 |
| Credit records | 694,179 |
| Debtor records | 643,371 |
| Credit applications | 467,319 |
| Debt instruments | 12,186 |
| Client quotations | 4,129 |

The rows add up to 15,598,805. FF News reported them as records compromised and IBTimes UK's headline said they were stolen. Group-IB's own wording is reached. A human did pull samples of customer and employee data, so some data left, but the report does not give a volume.

### Could the agent move money?

No evidence shows it did. The agent found a payout console with its live switch turned on, but it never obtained the payment gateway credentials, so it could only run dry tests and probes.

## Did the AI act alone?

Group-IB's answer is mostly yes, with a human in the loop. The blog says an AI agent ran the intrusion end to end: it chose escalation paths, generated more than 2,000 webshell templates and graded its own findings without a prompt for each step.

A human set the agent up, placed markers before the workspace opened, and pulled samples of data. Compare this with Microsoft's assessment of a CyberStrikeAI intrusion at an internet provider, described in [CyberStrikeAI ISP hack: subscriber data in 7 minutes](/experimental/cyberstrikeai-isp-linux-intrusion-microsoft/), where Microsoft said only that AI assisted parts of the work. Group-IB had the agent's own session logs, which is why it can go further.

<figure>
  <img src="/assets/images/experimental/heist-on-autopilot-cyberstrikeai-agent-lender-breach-timeline.svg" alt="Timeline from the agent workspace opening on 31 October to Group-IB's report on 10 December" width="1200" height="675" loading="lazy">
  <figcaption>The session lasted about two days; the report came five weeks later. Data: Group-IB.</figcaption>
</figure>

The session opened at 19:03 UTC on 31 October and the service went offline at 01:10 UTC on 3 November. A keepalive kept polling for about seven more hours, and the last log line is at 08:09:42 UTC that day.

## How widespread are AI attacks on banks?

Group-IB counts 54 financial organisations reached by AI-driven intrusions between August and early December 2026, against one in the first half of the year. Since September it saw 10 banks and 16 payment companies reached, with compromise confirmed at 6 banks and 9 payment companies.

It also counted 12,491 servers running AI offensive frameworks on 6 December 2026, up 86% from 6,728 on 5 November. The frameworks named in the press release are ARTEX, CyberStrikeAI, HexStrike, Strix, PentAGI and Cairn, with Oktos, Xalgorix and RedAmon in the methodology.

### Heist on Autopilot compared with other AI-driven finance cases

| Case | Reported by | Frameworks | Scale | How the data came out |
|---|---|---|---|---|
| CyberSuperMan lender intrusion | Group-IB, 10 Dec 2026 | CyberStrikeAI, ARTEX console | One lender, 54 hours, 15.6M records counted | Agent logs on an open server |
| ARTEX financial campaign | Sophos CTU, 2 Dec 2026 | ARTEX | About 100 organisations in five weeks, 80% finance | Campaign data on an open server |
| CRAFTY FALCON | CERT-In, 4 Nov 2026 | ARTEX, PentAGI, Cairn, CyberStrikeAI | Indian NBFCs, lenders and fintechs | Government advisory |
| ISP subscriber data | Microsoft, 1 Dec 2026 | CyberStrikeAI | One ISP, records in 7 minutes | Incident response telemetry |

For the wider picture, see [the ARTEX financial campaign Sophos tracked](/experimental/artex-financial-campaign-sophos-100-organisations/), [CRAFTY FALCON's raids on India's payment APIs](/experimental/crafty-falcon-ai-agents-india-payment-apis/) and [CISA's alert on agentic offensive frameworks](/experimental/agentic-offensive-frameworks-cisa-alert/).

## Who is affected and how do you check exposure?

The named victim profile is a South American non-bank lender, but the pattern fits any lender, bank or payment company that runs internal document services behind public ingress and older Windows infrastructure. Check these first:

- Any document, report or PDF rendering service reachable from the internet, especially ones that accept templates (Razor, Jinja, Freemarker) or wrap wkhtmltopdf.
- Accounts with Kerberos pre-authentication disabled, and service accounts that share a password.
- AD CS templates that let enrollees supply the subject, and web enrolment over HTTP.
- SQL Server linked servers with explicit remote-login mappings, and hosts with xp_cmdshell enabled.
- Storage account keys or connection strings sitting in config files, images or wordlists.

## How do you detect an attack like this?

Group-IB publishes eleven recommendations. The detection items map to log sources most security teams already have.

### Behaviours and log sources

- **Web and application logs:** uploads of .cshtml files, template create-then-delete sequences, and PDFs whose text is a single base64 blob.
- **Kubernetes and Linux:** Chisel binaries or scripts in /tmp on pods, outbound HTTP CONNECT or WebSocket upgrades on unusual ports, and GitHub binary downloads from workloads.
- **Domain controllers:** AS-REP requests for accounts without pre-authentication, unusual certificate enrolments, and A-record creation in AD DNS by machine accounts.
- **SQL Server:** xp_cmdshell execution, linked-server queries from application logins, and reads of sys.sql_logins.
- **DNS and proxy:** requests from production to dnslog.cn and similar out-of-band testing services.

### Indicators Group-IB publishes

Group-IB lists two certificate serial numbers, the CyberSuperMan certificate name on port 18080, ARTEX realms on port 8787, dnslog.cn account IDs and campaign tags tied to this operator. Take the full list from the [Group-IB blog](https://www.group-ib.com/blog/cybersuperman-ai-agent/) rather than a copy. Group-IB advises tracking the operator by these markers, not by ARTEX or CyberStrikeAI use alone, because many unrelated actors share the tools.

### MITRE ATT&CK techniques in the report

Group-IB maps the intrusion to techniques including T1190 (exploit public-facing application), T1505.003 (web shell), T1558.004 (AS-REP roasting), T1649 (steal or forge authentication certificates), T1557.001 (LLMNR/NBT-NS poisoning and relay), T1003 (credential dumping), T1210 (exploitation of remote services), T1530 (data from cloud storage), T1572 (protocol tunnelling) and T1041 (exfiltration over C2 channel).

## How do you stop it? Prioritised mitigations

1. **Authenticate and sandbox every rendering service.** No template or document endpoint should accept unauthenticated input, and none should run with network access to the rest of the cluster.
2. **Treat container configuration as a credential store.** Rotate database secrets found in pods and move them to a vault with workload identity.
3. **Harden AD CS.** Remove enrollee-supplied subject rights, require manager approval, disable NTLM on web enrolment and enforce Extended Protection for Authentication.
4. **Turn on Kerberos pre-authentication everywhere** and give service accounts unique, long passwords.
5. **Audit SQL linked servers.** Remove explicit remote-login mappings and restrict xp_cmdshell.
6. **Lock down AD DNS.** Block LDAP writes to DNS zones where they are not needed and alert on A-record creation by machine accounts.
7. **Protect payout paths.** Restrict payment gateway credentials and payout APIs by source, and require approval for new beneficiaries. This control is what stopped the money here.

## Is it really an AI heist? The limits

Not quite, and the report's own evidence says so. Every technique the agent used is years old: template injection, roasting, certificate abuse, linked servers, Chisel. Several key steps failed, including certificate login to the domain controller, and the cloud escape attempts have no reported success.

The agent also did not get paid. The payout console needed credentials it never found. What the AI changed was the workload: one operator ran a two-day, multi-layer intrusion and produced thousands of templates and hundreds of scripts that would take a human team much longer.

## Open questions

- **Who is the victim?** Group-IB names only a South American non-bank lender and does not say whether it was notified or disclosed.
- **How much data left?** The report confirms samples were pulled but gives no volume.
- **Which model drove the agent?** No language model is named in the parts of the report this article relies on.
- **How do the wider numbers break down?** The press release talks about several financially motivated groups, while the blog focuses on one operator; the split of the 54 organisations between them is not given.
- **Coverage disagrees.** FF News reported a 20-fold rise and two first-half cases; Group-IB's own text says one case before August. This article uses Group-IB's figures.

## The bottom line

Heist on Autopilot is the clearest evidence so far of an AI agent running a real intrusion for days with little human input, and it got very far using old techniques against old weaknesses. It did not steal money, because a payout control held. Fix the boring things the agent exploited, from unauthenticated rendering services to roastable accounts, and the autopilot has much less to fly.

## Sources

- [Group-IB press release: AI agent spent 54 hours inside a financial company (10 December 2026)](https://www.group-ib.com/media-center/press-releases/ai-agent-financial-data-breach/)
- [Group-IB blog: CyberSuperMan AI agent (10 December 2026)](https://www.group-ib.com/blog/cybersuperman-ai-agent/)
- [Group-IB: Heist on Autopilot report landing page](https://www.group-ib.com/landing/heist-on-autopilot/)
- [IBTimes UK: AI cyberattacks and the lender breach (11 December 2026)](https://www.ibtimes.co.uk/ai-cyberattacks-financial-records-lender-breach-1838050)
- [FF News: AI attacks on financial organisations (11 December 2026)](https://ffnews.com/news/ai-attacks-on-financial-organisation-have-increased-20-times-in-6-months-group-i-2fefc4c7)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
