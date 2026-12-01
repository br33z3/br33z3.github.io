---
title: "Agentic Offensive Frameworks: CISA Names 5 AI Attack Tools"
short_title: "CISA AOF Alert"
description: "CISA's alert on agentic offensive frameworks names ARTEX, Cairn, PentAGI, HexStrike and Cyber Strike AI. What it says, what it omits, and how to defend."
date: 2026-12-01
order: 181
image: /assets/images/experimental/agentic-offensive-frameworks-cisa-alert.png
image_alt: "Summary card for the CISA alert on agentic offensive frameworks naming five AI attack tools"
tags: [agentic offensive frameworks, CISA, ARTEX, PentAGI, HexStrike, offensive AI, threat detection]
tldr:
  - "On 30 November 2026 CISA published an alert saying it has responded to numerous incidents involving agentic offensive frameworks across federal agencies, state and local governments and critical infrastructure."
  - "CISA names five frameworks: ARTEX, Cairn, PentAGI, HexStrike and Cyber Strike AI. It says they change the speed and scale of attacks, not the techniques or the vulnerabilities used."
  - "The alert has no indicators, no ATT&CK mapping and no incident count. The FBI FLASH on ARTEX from 13 November supplies those details, including intrusions that reached privileged access in under three hours."
  - "The defence is familiar but urgent: shrink internet exposure, patch by risk under BOD 26-04, use phishing-resistant MFA, watch cloud identity changes and hunt for bursts of automated activity."
faq:
  - q: "What are agentic offensive frameworks?"
    a: "CISA defines agentic offensive frameworks (AOFs) as offensive tools driven by large language models that use AI agents to automate stages of a cyberattack. The agents plan steps, run ordinary security tools against a target, read the results and decide what to do next."
  - q: "Which AI attack tools did CISA name?"
    a: "CISA's 30 November 2026 alert names ARTEX, Cairn, PentAGI, HexStrike and Cyber Strike AI as examples of agentic offensive frameworks used by threat actors. It does not say which tool appeared in which incident."
  - q: "Who has been attacked with agentic offensive frameworks?"
    a: "CISA says it has seen numerous incidents in the United States across Federal Civilian Executive Branch agencies, state, local, tribal and territorial governments, and critical infrastructure organisations. It does not name victims or give a count."
  - q: "Do AI attack frameworks use new hacking techniques?"
    a: "No, according to CISA and the UK NCSC. Both say the frameworks exploit familiar weaknesses such as unpatched internet-facing systems, leaked credentials and weak authentication, but do it much faster and against many more targets at once."
  - q: "How fast are ARTEX attacks?"
    a: "The FBI FLASH of 13 November 2026 says some ARTEX intrusions went from initial targeting to privileged access in under three hours. The Canadian Cyber Centre reports the same under-three-hours figure for access to cloud systems in some activity."
  - q: "How do you detect an agentic offensive framework attack?"
    a: "Look for bursts of high-volume requests with short pauses, long runs of failures followed by a success, sequential lookups on portals, new credentials added to OAuth applications, and unexpected outbound calls to LLM API endpoints. Centralise logs in a tamper-protected SIEM so the evidence survives."
  - q: "What is BOD 26-04 and why does CISA link it?"
    a: "BOD 26-04 is CISA's June 2026 directive that tells federal civilian agencies to fix vulnerabilities by risk, using exposure, KEV status, whether exploitation can be automated, and technical impact. CISA links it because AI tools shrink the time between a patch and its exploitation."
  - q: "Is ARTEX still available after its repository was removed?"
    a: "Yes. The FBI says the developer made the GitHub repository unavailable on 8 October 2026, but the framework still spreads through forks, mirrors, archived copies and a commercial ARTEX PRO version."
---

CISA has now told every US federal agency the same thing the UK and Canada said a week earlier: attackers are letting AI agents run their intrusions, and it is working. The 30 November alert names five tools, but it does not name a single victim, indicator or technique.

In short: agentic offensive frameworks are LLM-driven attack tools that automate stages of an intrusion, and CISA says threat actors have used ARTEX, Cairn, PentAGI, HexStrike and Cyber Strike AI against US federal, state, local and critical infrastructure networks. The weaknesses they exploit are old; what changed is speed and scale, so the fix is faster exposure reduction and patching, plus detection tuned for automated bursts of activity.

* TOC
{:toc}

## What did CISA's agentic offensive frameworks alert say?

CISA published "Defending Against Malicious Use of Agentic Offensive Frameworks" on 30 November 2026. It says that, as of November 2026, the agency has observed and responded to numerous incidents involving these frameworks in the United States.

The affected groups are Federal Civilian Executive Branch (FCEB) agencies, state, local, tribal and territorial (SLTT) governments, and critical infrastructure organisations. The alert credits Canada's Centre for Cyber Security as a contributor.

The core message is one sentence long. CISA says the frameworks do not change the tactics, techniques and procedures attackers use or the vulnerabilities they target; they let attackers work at greater speed and scale, hit more organisations and try more attack paths.

<figure>
  <img src="/assets/images/experimental/agentic-offensive-frameworks-cisa-alert-key-numbers.svg" alt="Four headline figures on agentic offensive frameworks from the CISA alert and the FBI FLASH on ARTEX." width="1200" height="675" loading="lazy">
  <figcaption>CISA supplies the list of five tools; the timing, exposure and victim numbers come from the FBI's ARTEX FLASH. Data: CISA, FBI FLASH-20261113-001.</figcaption>
</figure>

### What the alert asks agencies to do

The guidance is grouped in three blocks: reduce exposure, improve detection, and prepare incident response. BleepingComputer, which reported the alert on 1 December, notes that CISA wants federal agencies to act immediately. The full list is in the mitigation section below.

### What the alert does not contain

There is no incident count beyond "numerous", no named agency, no indicator of compromise and no MITRE ATT&CK mapping. It also does not say which of the five tools appeared in which incident. For that level of detail you have to read the documents CISA links to, especially the FBI FLASH on ARTEX.

## What is an agentic offensive framework?

CISA defines agentic offensive frameworks (AOFs) as offensive frameworks driven by large language models that use what it calls super intelligence (SI) agents to automate stages of offensive cyber activity. An AI agent here is a program that lets a language model choose actions, run tools and react to the results without a human approving each step.

The UK NCSC's 24 November guidance explains it more plainly. The model plans the attack steps, runs off-the-shelf security tools against the target, reads what comes back and decides the next move. Most of these frameworks were built for authorised red teaming and are being used beyond that purpose.

### Why "super intelligence agents"?

The phrase is unusual for a government alert, and CISA does not define it. The FBI FLASH uses the same term because it is ARTEX's own name for its agents: the FBI says ARTEX turns natural-language goals into commands run by specialised SI agents. Read it as product vocabulary, not as a claim that these tools are superintelligent.

## Which five tools does CISA name?

CISA lists ARTEX, Cairn, PentAGI, HexStrike and Cyber Strike AI as examples. Three of them are open source projects on GitHub with large followings, which helps explain how quickly they spread.

| Framework | What the sources say | GitHub status (1 Dec 2026) |
|---|---|---|
| ARTEX | Go-based multi-agent platform released by developer 'Autumn-27' in July 2026; repository pulled on 8 October (FBI) | Original repo removed; forks, mirrors and a paid ARTEX PRO remain (FBI) |
| Cairn | Named by CISA and the NCSC as an agentic framework | oritera/Cairn: 6,314 stars, 1,458 forks, AGPL-3.0 |
| PentAGI | Tracked by the Cyber Centre; 14% of observed AI attack tool infrastructure | vxcontrol/pentagi: 35,383 stars, 5,736 forks, MIT |
| HexStrike | Named by CISA | 0x4m4/hexstrike-ai: 14,040 stars, 2,914 forks, MIT; describes itself as an MCP server running 150+ security tools |
| Cyber Strike AI | Tracked by the Cyber Centre; 28% of observed AI attack tool infrastructure | Many copies named CyberStrikeAI, several updated on 1 Dec 2026 |

The star counts come from the GitHub API on the day of writing. They measure interest, not malicious use: most people who star PentAGI or HexStrike are testers and researchers. We covered the background of several of these tools before, including [why ARTEX became so popular](/experimental/artex-framework-why-so-popular/), [Cairn finding a zero-day on its own](/experimental/cairn-ai-agents-found-a-zero-day/) and [a comparison of Strix, Shannon and PentAGI](/experimental/strix-vs-shannon-vs-pentagi-ai-pentest-agents/).

### Which framework is used most?

ARTEX, by a wide margin. The Canadian Cyber Centre says that of the AI-enabled offensive tool infrastructure it observed worldwide, about 46% was associated with ARTEX, 28% with CyberStrikeAI and 14% with PentAGI, with several other tools making up the rest.

<figure>
  <img src="/assets/images/experimental/agentic-offensive-frameworks-cisa-alert-infrastructure-share.svg" alt="Bar chart of observed AI attack tool infrastructure: ARTEX 46 percent, CyberStrikeAI 28, PentAGI 14." width="1200" height="675" loading="lazy">
  <figcaption>ARTEX accounts for almost half of the attack infrastructure Canada tracked; 'other tools' is the remainder we calculated. Data: Canadian Centre for Cyber Security.</figcaption>
</figure>

These shares describe servers, not victims. A framework that is easy to expose on the internet will look bigger in this kind of count than one that runs quietly on a laptop.

## How did we get here? A short timeline

ARTEX went from a public GitHub project to the subject of an FBI FLASH in about four months. The FBI says malicious use started in August 2026 at the latest. The NCSC says it saw a marked rise in agentic attacks from September.

<figure>
  <img src="/assets/images/experimental/agentic-offensive-frameworks-cisa-alert-timeline.svg" alt="Timeline from the July 2026 ARTEX release to CISA's 30 November alert on agentic offensive frameworks." width="1200" height="675" loading="lazy">
  <figcaption>Four governments published warnings within 17 days, after the main tool had already been pulled from GitHub. Data: FBI, NCSC, Canadian Cyber Centre, CISA.</figcaption>
</figure>

According to the FBI, ARTEX reached an estimated 1,500 to 2,000 GitHub stars within ten weeks. The developer said it was meant for authorised testing and removed it on 8 October after reports of abuse. The Cyber Centre says it had been copied more than 12,000 times by then. As of early November, researchers cited by the FBI counted more than 1,600 ARTEX consoles exposed on the internet.

## How do agentic offensive framework attacks work?

The FBI FLASH of 13 November is the most detailed public account. It maps observed ARTEX activity to MITRE ATT&CK phases, from scanning to exfiltration. MITRE ATT&CK is a public catalogue of attacker techniques, each with an ID such as T1190.

<figure>
  <img src="/assets/images/experimental/agentic-offensive-frameworks-cisa-alert-attack-chain.svg" alt="Six-stage attack chain observed in ARTEX intrusions, from reconnaissance to data exfiltration." width="1200" height="675" loading="lazy">
  <figcaption>Every stage uses well-known techniques; the agents simply run them back to back without waiting for a human. Data: FBI FLASH-20261113-001.</figcaption>
</figure>

### Getting in

The FBI lists ordinary web flaws: SQL injection, XXE, SSRF, server-side template injection, IDOR, anonymous file upload, unsigned SAML assertions and missing authentication on web APIs. It also lists hardcoded administrator passwords in JavaScript bundles, stolen VPN configurations and compromised partner credentials used through trusted federation.

In cloud environments the agents mapped the real permissions of stolen Azure credentials with sub-second checks, test blob writes and dry-run deployments. That is the reconnaissance a human would do over an afternoon, done in moments.

### Staying in and moving up

Once inside, the FBI saw JSP and PHP web shells, open-source remote access tools (WISP, vshell and AdaptixC2), new credentials added to existing OAuth applications, Kerberoasting and DCSync. Our earlier piece on [AdaptixC2 moving from red team tool to real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/) covers one of those tools.

In one case the agents enumerated more than 110,000 Active Directory objects and checked which Windows machines lacked an EDR sensor. Attempts to move to domain controllers with pass-the-ticket, WinRM and relay attacks were blocked by endpoint protection, the FBI notes.

### Getting data out

The final stage included mass reads of cloud storage, reading mailboxes, creating 100 GB volumes to stage data and sending command output to rotating webhook.site endpoints. Traffic was routed through residential proxies, Tor and tunnels such as Chisel and SoftEther.

### The two cases the FBI highlights

The FBI cites a financially motivated campaign against South Korean financial institutions that exposed personal data of about 67,000 people. It also cites a supply chain compromise of ConnectWise Cloud Backup customers that led to attempted sign-ins to more than 2,250 downstream tenants.

## Who is affected and how do you check your exposure?

Anyone with internet-facing systems is in range, because the agents scan widely and try everything. The FBI says ARTEX is good at finding peripheral systems: partner and supplier portals, mobile backends, employee apps, legacy services and apps built by individual business units.

Three quick checks help you gauge exposure:

- **Inventory.** Can you list every internet-facing application, including the ones IT did not build? If not, that list is your first job.
- **Secrets.** Search repositories, infrastructure-as-code, container images and JavaScript bundles for embedded keys and passwords. The FBI saw agents use exactly these.
- **Cloud apps.** Review which third-party and multi-tenant applications hold consent in your Microsoft 365 or other cloud tenants, and remove what you do not use.

## How do you detect agentic offensive framework attacks?

You detect the shape of the activity, not a specific tool. CISA asks for high-volume bursts of activity, disabled security tools and outbound traffic that departs from a system's normal behaviour. The NCSC adds that agents produce bursts of requests followed by short thinking pauses, unusual variety in endpoints and parameters, and rising error rates.

### Log sources to collect

The Cyber Centre gives the most concrete list: web access and error logs, application and API logs, WAF events, authentication logs, firewall, proxy and IDS telemetry, and cloud authentication and audit logs. CISA adds that these should go to a separate SIEM that defenders protect from tampering.

### Signals worth alerting on

| Signal | Source that recommends it |
|---|---|
| Long runs of failures followed by a success, or errors followed by a working request | Cyber Centre, FBI |
| Sequential lookups or unusually many records read per session on portals | FBI |
| New secret or certificate added to an existing application, or new consent grants | Cyber Centre, FBI |
| Sign-in followed immediately by automated reads of mail, files or directory data | Cyber Centre |
| Unexpected outbound calls to LLM APIs such as api.anthropic.com or api.deepseek.com | FBI |
| Test blob writes and deletes with sub-second timing, or ARM dry-run deployments | FBI |
| *.aspx or *.jsp files in unexpected web application paths | FBI |

The FBI warns that the LLM API calls only matter alongside other suspicious activity, since many organisations call these services legitimately. It also lists self-hosted LLM gateways such as CLIProxyAPI and New API in egress logs as a signal.

### ATT&CK techniques to prioritise

The FBI table covers more than 40 techniques. Good starting points for hunting are T1190 (exploit public-facing application), T1078.004 (valid cloud accounts), T1098.001 (additional cloud credentials), T1505.003 (web shell), T1558.003 (Kerberoasting) and T1530 (data from cloud storage). The full table and the IP indicators are in the [FBI FLASH](https://www.ic3.gov/CSA/2026/261113.pdf), which is marked TLP:CLEAR. The FBI notes that many of the IPs sit on cloud hosting and may since have been reassigned.

For hunting queries, see our [ARTEX detection guide based on Microsoft's research](/experimental/artex-detection-microsoft-hunting-guide/) and [how Unit 42 and the NCSC spot AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## How do you defend against agentic offensive frameworks?

The order below follows CISA, with the more specific steps from the FBI, NCSC and Cyber Centre folded in.

1. **Cut internet exposure.** Remove internet-facing assets you do not need and put the rest behind identity-aware access or VPN. Restrict cloud admin, Kudu/SCM publishing endpoints, hypervisors and backup consoles to management networks (FBI).
2. **Patch by risk, fast.** Fix exposed, exploited and automatable flaws first. If you cannot patch, remove the asset or add compensating controls (CISA).
3. **Use phishing-resistant MFA and drop legacy authentication.** Stolen passwords and VPN configurations are a main way in.
4. **Apply least privilege everywhere.** Public-facing appliances and service principals should reach only the internal resources they need (CISA). Scope multi-tenant app permissions tightly (FBI).
5. **Segment the network.** Flat networks let agents turn one foothold into many.
6. **Hide error detail.** Do not show stack traces or SQL errors to outside users. The Cyber Centre says verbose errors let an agent fix a failed payload and retry within seconds.
7. **Rate-limit APIs per account, token and session.** The NCSC says blocking IPs is often ineffective because agents rotate through proxies and VPNs.
8. **Add deception.** The NCSC recommends honeytokens for high-confidence alerts and tarpits that waste an agent's budget. See our piece on [AI agent honeypots](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/).
9. **Rehearse response.** CISA wants playbooks for public-facing exploitation, identity compromise, API authorisation abuse and secret exposure, with named owners who can contain systems without waiting for approval.

### Where BOD 26-04 fits

CISA's patching advice links to Binding Operational Directive 26-04, issued on 10 June 2026. It replaces BOD 22-01 and BOD 19-02 and sets deadlines from four factors: is the asset exposed, is the flaw in the KEV catalogue, can exploitation be automated, and how much control does it give. In CISA's own implementation FAQ, an exposed, automatable KEV flaw with total impact gets a three-day deadline.

The directive's background already warned that attacker use of AI may narrow the gap between a patch and exploitation. The AOF alert is that warning arriving. Phase III of the directive, which requires remediation within the risk-based timelines, falls 180 days after issuance, in early December 2026.

## How does CISA's alert compare with the other warnings?

CISA's alert is the shortest and most general of the four government documents. It reads best as a cover letter for the others.

| | CISA (30 Nov) | FBI FLASH (13 Nov) | UK NCSC (24 Nov) | Canadian Cyber Centre (Nov) |
|---|---|---|---|---|
| Tools named | ARTEX, Cairn, PentAGI, HexStrike, Cyber Strike AI | ARTEX | ARTEX, Cairn, PentAGI, RedAmon, Xalgorix, Darkmoon | ARTEX, CyberStrikeAI, PentAGI |
| Numbers | None | Under 3 hours; 1,600+ consoles; 67,000 people | None | 46/28/14% infrastructure shares; under 3 hours |
| ATT&CK mapping | No | Yes, 40+ techniques | No | No |
| Indicators | No | IPs, a domain, behaviours | No | Behaviours only |
| Distinctive advice | Tamper-proof SIEM; IR playbooks | Kudu/SCM lockdown; OAuth credential review | Bot challenges; sign-up throttling; deception | Error suppression; cloud consent alerts |

The Canadian advisory is also the most cautious about autonomy. It says attacks are not yet fully autonomous: people still pick targets, set goals and oversee the work, while machines do more of it. That matches the [Infrawatch data on 128 AI agent intrusions](/experimental/ai-agent-intrusions-infrawatch-128-attacks/), where success was far from guaranteed.

## What is still unknown?

- **How many incidents.** CISA says "numerous" and gives no number, no victims and no sectors beyond the three broad groups.
- **Which tool did what.** The alert does not tie any incident to a specific framework. Cairn and HexStrike appear in CISA's list but not in the FBI's evidence, which covers ARTEX only.
- **The intelligence community breaches.** BleepingComputer reports that breaches at the CIA, ODNI and NGA were linked to actors using ARTEX. CISA's alert does not mention them, and we found no official confirmation in the documents reviewed.
- **Attribution.** CISA attributes nothing. The FBI describes a variety of actors, and the Cyber Centre says ARTEX activity against Canadian targets is not attributed to a specific actor.
- **Stealth.** The NCSC says today's frameworks are noisy and trade stealth for speed, but warns future ones may not. Detection built only on noise may age badly.

## The bottom line

CISA's alert confirms that AI attack frameworks are hitting US government and critical infrastructure networks, but it adds little detail of its own. The FBI FLASH is the document to read for techniques and indicators. The defence is not new: fewer exposed systems, faster risk-based patching, strong authentication and detection that looks for automated bursts rather than a single bad IP.

## Sources

- CISA, [Defending Against Malicious Use of Agentic Offensive Frameworks](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks), 30 November 2026
- FBI, [FLASH-20261113-001: Threat Overview of ARTEX Autonomous Penetration Testing Framework](https://www.ic3.gov/CSA/2026/261113.pdf), 13 November 2026
- UK NCSC, [Familiar weaknesses, exploited faster: defending against agentic cyber attacks](https://www.ncsc.gov.uk/blogs/familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks), 24 November 2026
- Canadian Centre for Cyber Security, [Cyber threat actors increasingly use automated and AI-enabled tools in cyber attacks](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks), November 2026
- CISA, [BOD 26-04: Prioritizing Security Updates Based on Risk](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) and [implementation guidance](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk)
- BleepingComputer, [CISA warns of hackers using AI tools to target federal agencies](https://www.bleepingcomputer.com/news/security/cisa-warns-of-hackers-using-ai-tools-to-target-federal-agencies/), 1 December 2026
- GitHub API data for [vxcontrol/pentagi](https://github.com/vxcontrol/pentagi), [0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai) and [oritera/Cairn](https://github.com/oritera/Cairn), retrieved 1 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
