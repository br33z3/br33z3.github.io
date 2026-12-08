---
title: "FBI AI Warning: 102 IPs and an 'artex' User-Agent Tell"
short_title: "FBI AI Warning"
description: "The FBI AI warning I-120526-PSA says AI-driven attacks have hit government and law enforcement since October 2026. The 102 IPs, log tells and fixes explained."
date: 2026-12-08
order: 344
image: /assets/images/experimental/fbi-ai-warning-i-120526-psa-artex-indicators.png
image_alt: "Summary card for the FBI AI warning I-120526-PSA on automated attacks by ARTEX and similar tools"
tags: [FBI AI warning, ARTEX, super intelligence, offensive AI, indicators of compromise, threat detection, non-human identities]
tldr:
  - "On 5 December 2026 the FBI published PSA I-120526-PSA, titled 'Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector'. Super intelligence (SI) is the term US agencies now use for AI."
  - "The FBI says SI-enabled campaigns have targeted government, law enforcement and multiple critical infrastructure sectors worldwide since at least October 2026, with ARTEX as one example of a wider shift."
  - "The PSA lists 102 IP addresses and behavioural tells such as 'artex' in User-Agent strings, account names created seconds apart, sub-second cloud storage writes and traffic to LLM gateways like CLIProxyAPI."
  - "Its main advice: automate containment of stolen credentials, swap permanent machine credentials for short-lived tokens, and stop internal AI tools that read untrusted input from making changes without a human."
faq:
  - q: "What did the FBI AI warning of December 2026 say?"
    a: "PSA I-120526-PSA, published 5 December 2026, says malicious actors have used super intelligence (AI) frameworks such as ARTEX to automate attacks on government, law enforcement and critical infrastructure since at least October 2026. It lists 102 IP addresses, behavioural indicators and a long set of mitigations."
  - q: "What is I-120526-PSA?"
    a: "It is the alert number of the FBI public service announcement 'Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector', dated 5 December 2026 and published on ic3.gov. It updates tactics and indicators for AI-driven attacks."
  - q: "Why does the FBI say super intelligence instead of AI?"
    a: "The PSA uses super intelligence (SI) throughout and never says artificial intelligence. Newsweek attributes the wording to a Trump administration executive order; in practice SI means the same AI tools and models defenders already know."
  - q: "How do you detect ARTEX from the FBI indicators?"
    a: "Check web, proxy and identity logs for 'artex' in User-Agent headers, file names or account names, for accounts created within seconds of each other, and for bursts of subdomain, DNS and API requests. Treat User-Agents as a weak signal, because the FBI says attackers change them after reconnaissance."
  - q: "Should I block the 102 IP addresses in the FBI PSA?"
    a: "Search for them first. The FBI says the addresses may be reassigned on cloud platforms and should be treated as historical, and it asks organisations to investigate indicators before taking action such as blocking."
  - q: "Is the FBI PSA the same as the November ARTEX FLASH?"
    a: "No. The 13 November 2026 product, 'Threat Overview of ARTEX Autonomous Penetration Testing Framework', focused on one tool. The 5 December PSA widens the scope to SI-driven attacks in general and says it should be read together with the November product."
  - q: "What are non-human identities and why does the FBI mention them?"
    a: "Non-human identities are service accounts, API tokens and application identities that software uses instead of people. The FBI says attackers hijack them instead of using malware because their activity blends into normal business operations."
  - q: "Who should report AI-driven attacks to the FBI?"
    a: "Any organisation that suspects an SI-enabled attack. The FBI asks victims to contact their local field office or IC3 and to include logs, LLM traffic indicators, cloud audit data, malware artefacts and impact figures."
---

The FBI has stopped talking about one AI hacking tool and started talking about a whole class of them. Its new public service announcement says AI-driven intrusions have been hitting government and law enforcement networks since at least October 2026, and it hands defenders 102 IP addresses and a list of log patterns to hunt for.

In short: the FBI AI warning, alert number I-120526-PSA, was published on 5 December 2026 under the title "Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector". It says attackers use ARTEX and other super intelligence (SI) frameworks to automate everything from reconnaissance to data theft, and tells organisations to automate their own containment to keep up.

* TOC
{:toc}

## What is the FBI AI warning I-120526-PSA?

It is a public service announcement on the FBI's Internet Crime Complaint Center site (ic3.gov), dated 5 December 2026. The FBI first published it that day on ic3.gov, The Hacker News covered it the same day, followed by BleepingComputer, The Next Web and Newsweek on 6 December.

The PSA's stated purpose is to update tactics, techniques and indicators for "recent Super Intelligence (SI)-enabled cyber attacks" against public and private organisations. It names ARTEX as one example and calls the problem a broader shift toward largely automated attacks.

<figure>
  <img src="/assets/images/experimental/fbi-ai-warning-i-120526-psa-artex-indicators-key-numbers.svg" alt="Four headline figures from the FBI AI warning, including 102 listed IP addresses." width="1200" height="675" loading="lazy">
  <figcaption>The PSA is heavy on indicators and reporting guidance but names no victims and gives no incident count. Data: FBI PSA I-120526-PSA.</figcaption>
</figure>

### Why "super intelligence" and not AI?

The PSA uses super intelligence throughout and never says artificial intelligence. Newsweek attributes the change of wording to a Trump administration executive order. For defenders the meaning is unchanged: SI here means large language models and the agent tools built on them.

An AI agent, in this context, is a program that lets a language model pick the next action, run a tool, read the result and decide again without a human approving each step. An SI framework is a packaged set of such agents aimed at offensive work.

## What is new compared with the November ARTEX alert?

The PSA says it "should be read in conjunction with" the FBI's 13 November 2026 product, "Threat Overview of ARTEX Autonomous Penetration Testing Framework". That earlier document focused on a single tool. We covered the tool itself in [what the ARTEX framework is and why it spread so fast](/experimental/artex-framework-why-so-popular/).

The December PSA changes three things, according to the PSA and the outlets that compared the two:

- **Scope.** It moves from ARTEX to SI-enabled attacks in general. The Next Web described it as widening the November alert from one tool to the whole class.
- **Sectors.** The Hacker News says it adds law enforcement to the list of targeted sectors. The PSA itself names government, law enforcement and "multiple critical infrastructure sectors".
- **Indicators.** It publishes 102 IP addresses and a longer list of behavioural tells, plus detailed reporting guidance.

<figure>
  <img src="/assets/images/experimental/fbi-ai-warning-i-120526-psa-artex-indicators-timeline.svg" alt="Timeline from the ARTEX release in July 2026 to the FBI PSA of 5 December 2026." width="1200" height="675" loading="lazy">
  <figcaption>Six weeks of vendor reports and one FBI tool alert preceded the broader PSA. Data: FBI, The Hacker News.</figcaption>
</figure>

### How the three government alerts compare

| | FBI ARTEX overview | CISA AOF alert | FBI PSA I-120526-PSA |
|---|---|---|---|
| Published | 13 November 2026 | Earlier in the week of 5 December, per The Hacker News | 5 December 2026 |
| Focus | ARTEX only | Five agentic offensive frameworks | All SI-enabled attacks |
| Tools named | ARTEX | ARTEX, Cairn, PentAGI, HexStrike, Cyber Strike AI | ARTEX, plus WISP, vshell, AdaptixC2, BLOODALCHEMY, CLIProxyAPI, New API |
| Start of activity | At least August 2026, per The Hacker News | Not stated | At least October 2026 |
| IP indicators | Not checked for this article | None reported | 102 |

Our earlier article on [the CISA agentic offensive frameworks alert](/experimental/agentic-offensive-frameworks-cisa-alert/) covers the middle column in detail.

## Who is being targeted?

The PSA says that since at least October 2026, malicious actors have run SI-enabled campaigns against organisations worldwide across several critical infrastructure sectors, including government and law enforcement. It names no victims, gives no number of incidents and attributes the activity to no actor.

Newsweek reported that the FBI did not say which agencies were targeted and announced no arrests or charges. The Next Web reported that Brett Leatherman of the FBI's Cyber Branch said on 3 December that the bureau had not yet directly blamed ARTEX for an attack on critical infrastructure.

### Which earlier cases does the PSA build on?

The PSA's footnotes cite four vendor reports from October 2026:

- Zscaler ThreatLabz, 14 October: a threat actor abusing an agentic AI pentesting framework against South Korean financial institutions.
- Microsoft, 21 October: a large-scale nation-state campaign using ARTEX that enabled a supply chain compromise.
- Akamai, 23 October: what ARTEX reveals about overlooked attack surfaces, including APIs.
- Google Threat Intelligence Group and Mandiant, 30 October: "ARTEX and Friends", on agentic offensive frameworks.

The Hacker News adds context the PSA itself does not give. It says Microsoft tied the China state-aligned group Storm-0940 to ARTEX use in the ConnectWise supply chain compromise, with AI agents trying to sign in to more than 2,250 cloud tenants. It also cites CrowdStrike's report on VAPOR PANDA, which we covered in [200+ targets in 11 days with ARTEX AI agents](/experimental/vapor-panda-artex-ai-agents-200-organisations/).

## How do SI-driven attacks work, according to the FBI?

The PSA describes behaviour rather than exploits. Its core point is that agents make decisions faster than people, change failed requests quickly and use new credentials as soon as they find them.

<figure>
  <img src="/assets/images/experimental/fbi-ai-warning-i-120526-psa-artex-indicators-behaviour-chain.svg" alt="Five-stage chain of an SI-driven intrusion as described in the FBI PSA." width="1200" height="675" loading="lazy">
  <figcaption>Each stage leaves a log trail; the speed and overlap between stages is what gives automation away. Data: FBI PSA I-120526-PSA.</figcaption>
</figure>

### Stage by stage

1. **Reconnaissance.** Certificate Transparency lookups, extensive subdomain enumeration, DNS and service enumeration, and rapid queries against many APIs at once. Certificate Transparency logs are public records of issued TLS certificates, and they reveal hostnames.
2. **Authentication probing.** Discovery of ADFS and other sign-in endpoints, capture of HTTP 401 responses, scripts that harvest CSRF tokens and submit logins, and password spraying through proxy infrastructure. Password spraying means trying a few common passwords against many accounts to avoid lockouts.
3. **Identity takeover.** The PSA says adversaries are bypassing traditional malware to hijack non-human identities, service accounts and API tokens that blend into normal operations.
4. **Cloud activity.** Cloud deployment dry-runs across resource types, sub-second test writes and deletes in storage, cloud metadata service queries and instance-profile changes.
5. **Persistence.** Web shells and open-source remote access tools named in the PSA: WISP, vshell and AdaptixC2, plus a component called BLOODALCHEMY.

The PSA also mentions Playwright browser automation scripts, testing of Exchange Web Services, ADFS and Azure AD B2C flows, and collection of Oracle HCM API metadata.

### The prompt injection warning

One section is aimed at defenders' own AI tools. The PSA warns that internal SI assistants that read untrusted data, such as emails, vendor invoices or customer tickets, can be fed hidden prompts that trigger unauthorised actions. Prompt injection is the trick of hiding instructions inside content a model will read.

## What indicators did the FBI publish?

The ARTEX-specific tells are the most usable part of the PSA:

| Indicator | Where to look | Caveat |
|---|---|---|
| "artex" in User-Agent headers, for example "artex-auth-pentest" | Web server, WAF, proxy and identity provider logs | Attackers change User-Agents after reconnaissance |
| Friendly User-Agent keywords such as "authorized" or "security-scan", or copied domain names | Same log sources | Easy to spoof, weak on its own |
| "artex" in file names, often numbered in sequence | File integrity and upload logs | Only after a successful write |
| Accounts created within seconds of each other | Directory and application audit logs | Strong signal when names repeat a pattern |
| Captured 401 pages and ADFS endpoint discovery | Identity provider and ADFS logs | Also seen in legitimate scanning |
| Outbound traffic to LLM APIs, CLIProxyAPI or New API gateways, token or billing spikes | Egress proxy, firewall, cloud billing | Needs a baseline of normal AI use |

CLIProxyAPI and New API are gateway and reseller software that sit in front of language model APIs. Their appearance in a victim network suggests an agent is calling a model from inside it. Our article on [ARTEX agents stealing LLM API keys](/experimental/artex-ai-agents-steal-llm-api-keys/) explains why attackers care about this layer.

### Handling the 102 IP addresses

The PSA lists 102 IP addresses, several of them in shared /24 blocks. It warns that addresses can be reassigned on cloud and virtual platforms, so they should be treated as historical, and it asks organisations to investigate indicators before acting on them, for example by blocking. Search your logs for them first; block only after you understand what they touched. The full list is on the [FBI PSA page](https://www.ic3.gov/PSA/2026/PSA261205).

## How do you detect an SI-driven attack?

Detection here is about tempo. Human operators pause; agents do not. Build hunts around:

- **Compressed bursts.** Hundreds of subdomain, DNS or API requests from one source in minutes, followed by targeted sign-in attempts.
- **Iterative failure.** Long runs of failed requests that change slightly each time, then a success. The PSA calls out rapid modification of failed requests.
- **Overlapping sub-agents.** Duplicate or conflicting requests in the same second, as parallel agents step on each other.
- **Service principal oddities.** Successful and failed service-principal sign-ins from sources outside the provider's expected infrastructure. Review the two separately, as the PSA advises.
- **Cloud dry-runs and sub-second storage churn.** Validation-only deployment calls and test objects written and deleted within a second.

The PSA does not map these behaviours to MITRE ATT&CK. Our own mapping, for teams that tag detections: Active Scanning (T1595), Password Spraying (T1110.003), Cloud Accounts (T1078.004), Cloud Instance Metadata API (T1552.005) and Web Shell (T1505.003). For hunting queries, see our [ARTEX detection guide based on Microsoft's advice](/experimental/artex-detection-microsoft-hunting-guide/).

### Audit log events the FBI wants reviewed

The PSA lists specific events: credentials added to apps or service principals, new apps or owners, app role assignments and consent grants, privileged role assignments, changes to users, groups or authentication methods, and conditional access changes. It also asks for monitoring of unusual certificate enrolment by privileged users or unexpected systems.

## What should defenders do now?

The FBI's general advice comes first, then its immediate actions. In priority order:

1. **Automate containment.** Configure credential revocation and system isolation to run automatically, with staff reviewing afterwards. The FBI's argument is that human-speed response loses to machine-speed attacks.
2. **Replace permanent machine credentials** with short-lived, task-specific tokens, and scan code, configs, infrastructure-as-code, CI/CD pipelines and container images for embedded secrets. Rotate anything exposed.
3. **Shrink the attack surface.** Inventory every internet-facing app, including partner portals, mobile backends and legacy services, and move admin interfaces for cloud, network, hypervisor and backup systems to private paths.
4. **Gate internal AI tools.** Tools that read untrusted input should not be able to make payments, change records or change settings without human validation.
5. **Rate-limit business APIs and portals.** Alert on sequential lookups and high record counts per session, enforce server-side authorisation and return only required fields.
6. **Lock down publishing.** Disable basic authentication where not needed, restrict deployment credentials and source control access, and consider immutable deployment packages.
7. **Harden certificate services.** Require CA approval for higher-risk enrolments and enable extended protection on web enrolment.
8. **Test continuously.** Run automated testing inside the network to find privilege escalation paths, because periodic human pentests only measure human-paced attacks.
9. **Hide error detail.** Do not show stack traces, database errors, internal paths or framework versions to unauthenticated users.

<figure>
  <img src="/assets/images/experimental/fbi-ai-warning-i-120526-psa-artex-indicators-exposed-consoles.svg" alt="Bar chart showing most exposed ARTEX consoles appeared after the repository was removed." width="1200" height="675" loading="lazy">
  <figcaption>Removing the ARTEX repository did not stop its spread: most exposed consoles appeared afterwards. Data: crawl figures reported by The Hacker News.</figcaption>
</figure>

The chart explains why the PSA moved beyond ARTEX. The Hacker News reports that crawl data from 1 June to 24 November found 8,427 publicly exposed ARTEX consoles, 7,596 of which first appeared after the repository was removed on 8 October. It notes that not every console belongs to an attacker, since researchers and red teams run them too.

### If you find activity

The PSA asks responders to preserve identity sign-in logs, audit logs, SIEM data and API telemetry, but not to delay urgent containment while exporting evidence. Only an authorised responder should remove credentials, grants, owners, roles or identities, and only after evidence is kept. Do not delete enterprise app registrations as a first step, and keep affected third-party app connections disabled until formal restoration.

## What should you send the FBI?

Report to a local FBI field office or IC3. The PSA lists eight kinds of evidence: attacker infrastructure artefacts such as console screenshots; authentication logs with User-Agents, ASNs and first-seen infrastructure; directory and cloud audit logs; LLM traffic indicators including CLIProxyAPI or New API use and token billing anomalies; cloud IAM and metadata logs; malware artefacts such as web shells, BLOODALCHEMY, WISP, vshell or AdaptixC2; attack characteristics such as bursts and overlapping sub-agents; and impact figures such as accounts compromised and time to containment.

## Is this AI attack threat overstated?

The PSA is cautious in what it claims, and it is worth reading it that way.

- **No victims or numbers.** It gives no incident count and names no affected agency. CISA, per The Hacker News, also gives no count and does not separate attempts from break-ins.
- **No new techniques.** Every behaviour listed, from password spraying to metadata queries, is an old technique. The change is speed and volume.
- **Weak single indicators.** A User-Agent containing "artex" is a gift when present, but the FBI itself says attackers swap User-Agents. BleepingComputer concluded that these may not be reliable ways to block or detect attacks.
- **Attribution is elsewhere.** The PSA names no actor. Claims about Storm-0940, VAPOR PANDA or breaches of US agencies come from vendors and press reports, not from this document.

## Open questions

- **What happened to the sector list?** Newsweek quoted a ten-sector list and an August 2026 start date as the FBI's announcement. That text does not appear in the PSA; it probably comes from the November ARTEX overview, which we could not read in full for this article.
- **Is there a machine-readable indicator file?** The Hacker News says IC3 publishes a STIX attachment. We did not see one on the PSA page, so check the live page before building automation around it.
- **How many attacks succeeded?** Neither the FBI nor CISA has said.
- **Which advice came from which agency?** The Hacker News lists phishing-resistant MFA and network segmentation as shared advice. Neither appears in the PSA text we read; they may come from CISA's alert.

## The bottom line

The FBI AI warning does not reveal a new exploit. It tells defenders that AI agents now run old attacks at machine speed against government, law enforcement and critical infrastructure, and that the answer is equally automated: instant credential revocation, short-lived tokens and hunts built on tempo, not signatures. Search for the 102 IPs and the "artex" strings today, then fix the slower problem of long-lived machine credentials.

For the FBI's wider campaign on the same theme, see [FBI Countershift: six shifts, six fixes for AI-speed attacks](/experimental/fbi-countershift-six-shifts-ai-attacks/).

## Sources

- FBI / IC3, [Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector (I-120526-PSA)](https://www.ic3.gov/PSA/2026/PSA261205), 5 December 2026
- The Hacker News, [FBI Warns Hackers Are Using Autonomous AI to Attack Government and Critical Infrastructure](https://thehackernews.com/2026/12/fbi-warns-hackers-are-using-autonomous.html), 5 December 2026
- BleepingComputer, [FBI urges automated defenses against AI-powered cyberattacks](https://www.bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks/), 6 December 2026
- The Next Web, [FBI warns hackers are using AI agents against government and infrastructure](https://thenextweb.com/news/fbi-ai-cyberattacks-artex-government-critical-infrastructure), 6 December 2026
- Newsweek, [FBI issues new warning over AI cyberattacks targeting U.S. government](https://www.newsweek.com/fbi-issues-new-warning-over-ai-cyberattacks-targeting-us-government-12797302), 6 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
