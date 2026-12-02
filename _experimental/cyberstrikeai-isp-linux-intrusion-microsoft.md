---
title: "CyberStrikeAI ISP Hack: Subscriber Data in 7 Minutes"
short_title: "CyberStrikeAI ISP hack"
description: "CyberStrikeAI ISP hack: Microsoft says attackers reached subscriber records 7 minutes after the first command and shelled 3 more Linux servers in 13 minutes."
date: 2026-12-02
order: 219
image: /assets/images/experimental/cyberstrikeai-isp-linux-intrusion-microsoft.png
image_alt: "CyberStrikeAI console linked by Microsoft to a fast Linux intrusion at an internet service provider"
tags: [CyberStrikeAI, Microsoft Threat Intelligence, offensive AI, Linux security, web shells, ARTEX, threat detection]
tldr:
  - "Microsoft says an attacker-controlled CyberStrikeAI console ran an intrusion at an unnamed internet service provider, querying subscriber records about 7 minutes after the first recovered command."
  - "Within 13 minutes PHP shells sat on three peer servers, and when two peers could not reach the internet the operation built an internal relay through a third within minutes."
  - "Microsoft saw seven more intrusions with the same task-ID naming and shell patterns, at a government body, a retailer, a rail operator, a university and others, but does not call them one campaign."
  - "Microsoft assesses that AI assisted parts of the work, not that it ran alone. The defensive lesson: hunt application runtimes that spawn bursts of shell commands, and rotate every secret they could read."
faq:
  - q: "What is CyberStrikeAI?"
    a: "CyberStrikeAI is a self-hostable, AI-native penetration testing platform with a web console, agent planning, tool execution, multi-agent workflows, web-shell management and command-and-control functions. It was built for authorised testing, but attackers have run their own copies."
  - q: "What did Microsoft report about CyberStrikeAI on 1 December 2026?"
    a: "Microsoft described an intrusion at an unnamed internet service provider whose Linux servers talked to 2.26.80.51, an address hosting a CyberStrikeAI console tied to the domain internet-money.xyz. Subscriber records were queried about 7 minutes after the first recovered command."
  - q: "Was the CyberStrikeAI ISP attack fully automated by AI?"
    a: "No such claim is made. Microsoft assesses that AI capabilities assisted portions of the operation, but says the evidence does not establish complete autonomy or a continuous end-to-end command-and-control session."
  - q: "Which internet service provider was hacked?"
    a: "Microsoft did not name the provider and did not say how many subscribers were affected. The queried fields included names, addresses, telephone numbers, account identifiers, connection locations and network identifiers of subscriber equipment."
  - q: "Is ARTEX connected to the CyberStrikeAI ISP intrusion?"
    a: "Microsoft says that within the past month the operator replaced the CyberStrikeAI console on the same server with a modified ARTEX rebranded as 'Hounded'. Because many unrelated actors use ARTEX, Microsoft says that swap alone does not link this operation to earlier ARTEX activity."
  - q: "How do you detect CyberStrikeAI-style intrusions on Linux?"
    a: "Look for shells spawned by PHP-FPM, Java, Node.js or web server processes, especially labelled command batches and bursts of 20 or more distinct commands in a minute. Add alerts for reads of credential and key files from application context, curl uploads to webhook services such as ntfy.sh, and servers that start relaying traffic for peers."
  - q: "Is CyberStrikeAI still on GitHub?"
    a: "The original Ed1s0nZ/CyberStrikeAI repository returned 'not found' from the GitHub API on 2 December 2026. Copies remain, including an Apache-2.0 repository with 192 stars and 182 forks."
  - q: "What should an ISP do after an application-origin shell is found?"
    a: "Contain the affected hosts while keeping evidence, rotate database and service credentials, replace SSH keys and revoke tokens, then check every peer server reachable from the same application. Microsoft warns that deleting one shell does not prove recovery."
---

About seven minutes after the first command investigators could recover, an attacker at an internet service provider was already pulling subscriber names, addresses and phone numbers. Within 13 minutes of that same command, PHP web shells sat on three more of the provider's Linux servers.

Microsoft says the infrastructure behind it was an attacker-controlled CyberStrikeAI console. In short: the CyberStrikeAI ISP hack is real and fast, Microsoft assesses that AI helped speed it up, but nothing in the evidence shows a machine running the attack on its own. The techniques were old. The tempo was not.

This article walks through what Microsoft's 1 December 2026 report shows, the seven other intrusions with the same fingerprints, and how to detect and contain this kind of operation on Linux.

* TOC
{:toc}

## What happened in the CyberStrikeAI ISP intrusion?

Microsoft Security Research investigated an intrusion at an unnamed internet service provider where activity across Linux servers moved quickly and changed course after every failure. Compromised hosts communicated with the IP address 2.26.80.51. When Microsoft analysed the incident, the web interface at that address, tied to the domain internet-money.xyz, was a CyberStrikeAI console.

That link places the operation on a threat-actor-controlled CyberStrikeAI instance. Microsoft is careful about what it does not show: it says the link does not reveal how each action was performed or how work was split between the human operator and the AI.

<figure>
  <img src="/assets/images/experimental/cyberstrikeai-isp-linux-intrusion-microsoft-stats.svg" alt="Four headline figures from the CyberStrikeAI ISP intrusion: 7 minutes, 13 minutes, 3 peers, 8 intrusions." width="1200" height="675" loading="lazy">
  <figcaption>The whole observed operation ran from first console contact to containment within a few hours. Data: Microsoft Security Research.</figcaption>
</figure>

Microsoft did not name the provider or say how many subscribers were affected. It also stresses that its minute counts cover observed activity only, not any preparation before the first event, so they are not a dwell-time figure.

## What is CyberStrikeAI?

CyberStrikeAI is an AI-native penetration testing platform built for authorised testing. Microsoft describes it as self-hostable and run through a web console, with public documentation listing agent planning, tool execution, multi-agent workflows, web-shell management and command-and-control (C2) functions. C2 is the channel an attacker uses to send commands to compromised machines and receive results.

Microsoft's point is that these features chain application access, command execution and follow-up tasks into one workflow, rather than only writing scripts for a human to run. That puts CyberStrikeAI in the class researchers call agentic offensive frameworks: a large language model plans the steps and calls ordinary security tools to carry them out.

### Who owns it now?

Mallory's story roundup, citing The Hacker News, says ThreatBook acquired the open-source project toward the end of September 2026 and later announced its immediate discontinuation after abuse by threat actors. We covered that shutdown in [CyberStrikeAI Shut Down: 7,000 Stars Gone, Forks Remain](/experimental/cyberstrikeai-shut-down-threatbook-forks/).

The shutdown did not remove the code. On 2 December 2026 the GitHub API returned "not found" for the original Ed1s0nZ/CyberStrikeAI repository, but a search still listed several copies. The largest, Sycun/CyberStrikeAI, is Apache-2.0 licensed with 192 stars and 182 forks and was updated the same day.

## How did the attack unfold, minute by minute?

Microsoft gives relative times only. There is no named vulnerability, no CVE and no absolute clock time. The entry point was a custom PHP application on an internet-facing Linux server.

<figure>
  <img src="/assets/images/experimental/cyberstrikeai-isp-linux-intrusion-microsoft-timeline.svg" alt="Timeline of the ISP intrusion from first command to containment, measured in minutes from the first command." width="1200" height="675" loading="lazy">
  <figcaption>Collection, spread to peers and relay setup overlapped instead of running one after another. Data: Microsoft.</figcaption>
</figure>

### Minute 0: reading the application, not the host

The first recovered commands checked the account, kernel, PHP restrictions and the application files that handled database access. Microsoft notes the focus was narrow: the operation went straight for the parts of the app that held database credentials rather than doing broad host discovery.

It then read the app's security configuration, the routines that decode stored credentials, and the database connection settings.

### Minute 7: subscriber records

Using the recovered credentials, the operation called the application's own database helper to run SQL against a database on another host. It went from schema reads to record counts and samples, then joined subscriber, service and device tables into compact output.

The fields Microsoft lists are telephone numbers, account identifiers, names, addresses, connection locations and network identifiers tied to subscriber equipment. Address references were resolved into readable locations. Microsoft does not say how much data left the network.

### Minute 13: three peer servers

In parallel, the operation inspected a peer application's upload handler, reused the path it found, and placed PHP shells on three peer servers. A web shell is a small script on a web server that runs commands sent to it over HTTP. Native executables were then staged on those peers.

### The relay: working around a blocker

When two peers could not connect directly to an external destination, the operation configured a third peer that did have connectivity as an internal relay and rerouted the others through it within minutes. Payloads were pointed at local listeners instead of public addresses.

<figure>
  <img src="/assets/images/experimental/cyberstrikeai-isp-linux-intrusion-microsoft-relay.svg" alt="Four-step flow showing blocked egress on two peers solved by an internal relay through a third peer." width="1200" height="675" loading="lazy">
  <figcaption>Blocking direct egress slowed the operation for minutes, not hours, because a reachable peer became the exit. Data: Microsoft Security Research.</figcaption>
</figure>

Microsoft reads this as the strongest sign of AI help. Because the blocker could not have been planned for in advance, it says the speed of the workaround "strongly suggests AI-assisted orchestration."

## Was AI really running the attack?

Partly, in Microsoft's assessment, and no more than that. The evidence Microsoft cites is a repeated loop: the operation changed an account, service name, parser, packet setting, port, upload target or route right after each result. One Oracle listener probe was rewritten on the fly, moving a packet offset from 26 to 28 bytes and a timeout from 6 to 8 seconds.

### The limits Microsoft states

Microsoft says the evidence does not establish complete autonomy or a continuous end-to-end C2 session. It says the sequence does not show that AI caused every timing pattern or selected every action, and the telemetry cannot tell whether a person or a model chose each change.

### It was fast, not tidy

Microsoft also calls the operation "fast and adaptive, but not uniformly disciplined." It saw repeated host checks, the same discovery run on several machines, overlapping relay configurations, probing that continued after a working path existed, and several listeners aimed at the same external address. That noise is useful: it is exactly what defenders can alert on.

### The ARTEX twist

Within the past month, Microsoft says, the operator replaced the CyberStrikeAI console on the same server with a modified ARTEX rebranded as "Hounded". Microsoft adds that many unrelated actors use ARTEX, so the swap alone does not tie this operation to earlier ARTEX reporting. For that background, see [ARTEX Detection: Microsoft Says Blocking It Won't Work](/experimental/artex-detection-microsoft-hunting-guide/).

## Who else was hit with the same pattern?

Microsoft found seven more intrusions that shared a task-ID naming pattern and shell command patterns with the ISP case. It assesses they were likely also driven by AI-enabled offensive tooling, but it could not link them to a known AI console, found no shared infrastructure, and says they are not confirmed CyberStrikeAI operations or one campaign.

| Victim type | Entry runtime or context | What Microsoft observed |
|---|---|---|
| Government organisation | WebLogic | Authentication-relay activity and a network logon using a domain-controller machine account; no certificate issuance or domain takeover established |
| Retailer | Two Talend integration servers | Credential and config theft, gift-card data queries, an ERP host accessed, output sent to public webhook services |
| Telecom and payments provider | Node.js | Repeatedly corrected custom database client, scheduled-task changes, a detached agent, a reverse shell |
| National rail operator | Content-management servers | Configs, cryptographic keys and local credentials collected; booking and travel services probed |
| Business school | PHP | Searches for credentials, sessions, keys and certificates; scripts able to change a site admin account |
| University | Web application | Credential files and certificates accessed, implants in several upload folders |
| Shared hosting provider | Hosting backups | Password, authentication and signing-key material pulled from backups through an existing app path |

The common thread is the entry: every case started with command execution from an application runtime, then raced to secrets. Microsoft's alert table lists shells spawned by PHP-FPM, PHP-CGI, WebLogic, Talend and Next.js.

## How does this compare with other AI-assisted intrusions?

This is not the first CyberStrikeAI intrusion on record. Mallory's roundup summarises a Kaspersky report from 2 November 2026 on a different CyberStrikeAI operation, which makes a useful comparison.

| | Microsoft ISP case (1 Dec 2026) | Kaspersky case (2 Nov 2026, as summarised by Mallory) |
|---|---|---|
| Victims | Unnamed ISP, plus seven similar cases in other sectors | Educational organisations in Africa and Latin America |
| Entry point | Custom PHP application on Linux | Microsoft SQL Server compromise |
| Speed | Subscriber data in ~7 min, three peers in 13 min | Domain admin within 3 to 4 days |
| Role of the AI | Assisted parts; full autonomy not established | An LLM on the C2 server selected tools |
| Attribution | No actor named; ARTEX swap proves nothing alone | Chinese-language artefacts suggested, not confirmed, a link |

The two cases differ by orders of magnitude in speed, which is a warning against treating any single number as the "AI tempo". How fast an operation moves depends on the entry point, the network and how much the human lets the agent do. For other angles on agent speed and Linux footprints, see [How to Detect AI Agent Attacks: The 1.4-Second Tell](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) and [ZQAgent Backdoor: What ARTEX Left on a Linux Server](/experimental/zqagent-linux-backdoor-artex-fog0003/).

What sets the Microsoft report apart is its honesty about attribution. It names the console, but it separates three claims that headlines often merge: the tool was present, AI sped things up, and AI was in control. Only the first two are supported.

## Who is affected and how do you check exposure?

Any organisation running internet-facing PHP, Java or Node.js applications on Linux fits the profile, especially where those apps hold database credentials in config files and can reach other servers freely. ISPs and telecoms are notable because subscriber databases sit one hop from customer-facing portals.

### Quick exposure checks

- Can your web application's service account read database passwords, SSH keys or backups in clear text?
- Can one application server upload files to, or open shells on, its peers?
- Can application servers make outbound connections to arbitrary internet hosts or webhook services?
- Do you collect process creation telemetry on Linux application servers at all?

If the last answer is no, none of the detections below will fire.

## How do you detect CyberStrikeAI-style activity?

Detect the behaviour, not the brand. Microsoft notes several first alerts arrived only after the operation had started, and its indicators will age quickly.

### Process telemetry on application servers

Microsoft publishes two advanced hunting queries worth copying into any EDR or SIEM:

- **Labelled shell batches:** shells such as sh or bash started by php, java, node, httpd, apache2 or nginx, with at least five labelled command batches per host in 15 minutes.
- **Command bursts:** at least 20 distinct command lines per host in one minute from a PHP, Java or Node.js parent.

Microsoft tells defenders to tune thresholds and runtime names to their environment. Also watch for privilege probes such as `sudo -n -l`, pkexec and SUID searches launched from a web context.

### File, network and identity signals

- Reads of `.env`, `wp-config.php`, `id_rsa`, `authorized_keys`, `/etc/shadow` and similar files by application processes.
- `curl` uploading files to public webhook or notification services such as ntfy.sh.
- New listeners on servers, and a server suddenly forwarding traffic for peers.
- On Linux, command lines referencing ntlmrelayx, PetitPotam or Certipy.
- Changes to `authorized_keys`, crontab and sudoers.

### Indicators and ATT&CK techniques

Microsoft's published indicators include 2.26.80.51, internet-money.xyz, the download and relay address 78.47.123.137, and a PHP web shell with SHA-256 `9c70b61a4c0da2dd6d8c998a52c7b60c9d4005e2e36e658e94af9f18fb4f13f1`. See the Microsoft report for the full list. Techniques mapped in coverage include T1190 (exploit public-facing application), T1505.003 (web shell), T1059.004 (Unix shell), T1552.001 and T1552.004 (credentials and private keys in files), T1090.001 (internal proxy), T1570 (lateral tool transfer) and T1567.004 (exfiltration over webhook).

If you use open detection content, the MIT-licensed ThreatDefence/agentic-attack-detections repository (1,062 stars on 2 December) lists CyberStrikeAI among the frameworks it covers. Review any third-party rule before deploying it.

## How do you mitigate and recover?

Microsoft's guidance, in priority order:

1. **Shrink the application surface.** Patch internet-facing apps and their dependencies, restrict admin interfaces to management networks, block unauthorised uploads, and disable PHP functions that run shell commands where possible.
2. **Get secrets out of reach.** Move database passwords out of config files, shell histories and backups into a vault. Use key-based SSH with password logins disabled.
3. **Limit downstream trust.** Run apps under least-privileged accounts and let database listeners accept connections only from the hosts that need them.
4. **Constrain east-west and outbound traffic.** Allow only required server-to-server paths and approved egress, and alert when a server relays for others. Blocking egress alone is not enough, as the relay showed.
5. **Use deception.** Decoy credentials, honeypots and tarpits exploit an agent's habit of trying everything it finds. See [AI Agent Honeypots: How Defenders Trap AI Pentesters](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/).
6. **Contain and recover in parallel.** Isolate hosts, keep evidence, rotate every credential the app could read, revoke tokens and sessions, and check peers.

<figure>
  <img src="/assets/images/experimental/cyberstrikeai-isp-linux-intrusion-microsoft-response.svg" alt="Five-step response order from containing hosts to verifying recovery after an application-origin shell." width="1200" height="675" loading="lazy">
  <figcaption>Removing the shell is step one of five; exposed secrets stay valid until rotated. Based on Microsoft's guidance.</figcaption>
</figure>

To confirm recovery, Microsoft lists upload directories, deployed code, scheduled tasks, authorized keys, stored snippets, plugin settings, account changes, listeners and background processes. In its words, deleting one shell or script "does not establish recovery."

## What is still unknown?

- **The victim.** The ISP, its country and the number of subscribers affected are not disclosed.
- **Initial access.** Microsoft does not name a vulnerability in the custom PHP application or say how it was found.
- **Data volume.** How much subscriber data actually left the network is not established.
- **The split between human and model.** Microsoft states it cannot tell who chose each step.
- **The seven other cases.** No common operator, console or infrastructure has been found, and their business impact is not quantified.
- **Who runs the console.** No threat actor name is given, and the later ARTEX "Hounded" swap does not settle it.

## The bottom line

Microsoft's CyberStrikeAI report shows an attacker reaching an ISP's subscriber data in about seven minutes and spreading to three servers in thirteen, using nothing more exotic than a PHP app, recovered credentials and an upload handler. AI, in Microsoft's view, made the trial-and-error faster; it did not make the attack new. Defenders who log what their application runtimes spawn and keep secrets out of those runtimes' reach can catch the same pattern, whichever console is behind it.

## Sources

- [Microsoft Security Blog: Threat actors use AI-assisted framework to target Linux systems (1 Dec 2026)](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)
- [Mallory: AI-Assisted CyberStrikeAI Framework Linked to Linux Intrusion at ISP](https://mallory.ai/stories/01a2344f-2d4b-71cd-8024-65ce2b9eae1e)
- [Threadlinqs: TL-2026-7235, CyberStrikeAI and ARTEX 'Hounded' console in ISP intrusion](https://intel.threadlinqs.com/threat/TL-2026-7235)
- [GitHub: Sycun/CyberStrikeAI](https://github.com/Sycun/CyberStrikeAI)
- [GitHub: ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
