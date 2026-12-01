---
title: "Canada AI Cyberattack: What We Know About the NEXCOL Breach"
short_title: "Canada AI Cyberattack"
description: "Canada AI cyberattack: Ottawa says AI-enabled attackers spent weeks in federal networks and breached NEXCOL, the export permit portal. What is confirmed so far."
date: 2026-12-01
order: 173
image: /assets/images/experimental/canada-ai-cyberattack-nexcol-export-portal-breach.png
image_alt: "Canada AI cyberattack on federal networks and the NEXCOL export controls portal"
tags: [Canada AI cyberattack, NEXCOL, Global Affairs Canada, Canadian Centre for Cyber Security, offensive AI, ARTEX, incident response]
tldr:
  - "On 30 November 2026 Canada's Office of the Chief Information Officer said attackers using AI-enabled tools had been active in federal networks for several weeks, and that some public web pages may go offline while patches are applied."
  - "The only system named so far is NEXCOL, the Global Affairs Canada portal exporters use to apply for export permits, including for military goods. It was breached, taken offline on discovery on 25 November and restored on 28 November."
  - "Ottawa has not named the attackers, the tool, the entry point or what data was taken. Affected NEXCOL users are being contacted directly."
  - "The Cyber Centre's guidance for this class of attack is concrete: patch internet-facing systems within hours, hide verbose errors, watch cloud identity logs for new app secrets and consent grants, and rotate every reachable credential after an incident."
faq:
  - q: "What happened in the Canada AI cyberattack?"
    a: "On 30 November 2026 the Government of Canada said it had detected unauthorised activity in its networks over several weeks that appears to come from malicious actors using AI-enabled tools. Global Affairs Canada confirmed that its NEXCOL export permit portal was breached."
  - q: "What is NEXCOL?"
    a: "NEXCOL, short for New Export Controls Online, is a Global Affairs Canada web application that exporters have used since 2006 to apply for export permits and certificates, request amendments and file quarterly utilisation reports for military goods."
  - q: "Was data stolen in the NEXCOL breach?"
    a: "The government has not said. Foreign Affairs Minister Anita Anand directed officials to contact impacted users on 30 November, and the Office of the Chief Information Officer said departments will notify anyone whose information is found to be affected."
  - q: "Who was behind the Canada AI cyberattack?"
    a: "Canada has not identified the attackers and has not attributed the activity to any country or group. Its statement also did not link the activity to the recent AI-assisted attacks on the European Commission or the UK welfare and pensions department."
  - q: "Which AI tool was used against the Canadian government?"
    a: "The government has not named one. The Cyber Centre separately says it is tracking ARTEX, CyberStrikeAI and PentAGI, and has seen months of activity against Canadian organisations from servers running ARTEX, but it has not tied any tool to this breach."
  - q: "Are Government of Canada websites down because of the cyberattack?"
    a: "Some may be. The Office of the Chief Information Officer said it may temporarily take some public-facing web pages and services offline as a precaution while security patches are applied. NEXCOL itself was restored on 28 November."
  - q: "What should organisations do about AI-enabled attacks?"
    a: "The Cyber Centre recommends phishing-resistant MFA, least privilege, immediate patching of internet-facing systems, suppressing verbose error messages, alerting on new cloud app secrets and consent grants, and practising incident response measured in hours."
  - q: "How is this different from the European Commission AI cyberattack?"
    a: "The Commission's attack was first detected on 22 October and forced several applications offline until most were restored by 19 November. Canada's case surfaced later, has one named system so far, and Ottawa has not linked the two."
---

For several weeks, someone using AI-enabled tools was moving through Government of Canada networks, and the first system anyone has named is the portal companies use to apply for permits to export military goods. On 30 November 2026, Ottawa disclosed the intrusion, and Foreign Affairs Minister Anita Anand confirmed that the NEXCOL export controls system had been breached.

The short answer: the Canada AI cyberattack is a confirmed intrusion into federal networks that the government attributes to AI-enabled tools, with one confirmed breach (NEXCOL, offline from 25 to 28 November), no named attacker, and no public statement yet on what data was taken. Everything beyond that is either the Cyber Centre's general warning about AI-enabled tools or speculation, and this article keeps the two apart.

* TOC
{:toc}

## What happened in the Canada AI cyberattack?

On Monday 30 November 2026, Canada's Office of the Chief Information Officer (OCIO), part of the Treasury Board Secretariat, issued a statement. As quoted by Euronews and UPI, it said the government had detected unauthorised activity in its networks over the past several weeks that appears to be the work of malicious cyber threat actors using AI-enabled tools.

The statement made three practical points, according to those reports:

- Some public-facing web pages and services may be taken offline temporarily, as a precaution, while security patches are applied.
- Where individuals' or organisations' information is affected, the responsible department will notify them as quickly as possible.
- The activity is similar to what other organisations in Canada and abroad have detected, as UPI reported.

Euronews noted what the statement left out: it did not identify the attackers, did not name the affected departments and did not say whether information had been stolen.

<figure>
  <img src="/assets/images/experimental/canada-ai-cyberattack-nexcol-export-portal-breach-key-numbers.svg" alt="Four figures: NEXCOL offline 3 days, 1 named system, under 3 hours to cloud admin, 12,000 ARTEX copies." width="1200" height="675" loading="lazy">
  <figcaption>What is confirmed is small; what the Cyber Centre warns about is large. Data: Global Affairs Canada, Canadian Centre for Cyber Security.</figcaption>
</figure>

### The one named victim: NEXCOL

The same day, Global Affairs Canada (GAC) published a statement from Minister Anand. It says GAC became aware on 25 November of a cyber security breach involving the New Export Controls Online (NEXCOL) system, and that the breach was uncovered after the wider detection of AI-enabled unauthorised activity across federal networks.

GAC says it contained the incident, took NEXCOL offline while protective measures were put in place and tested, and restored all services on 28 November. Anand said she had directed officials to contact the impacted users that day, and called the breach something she was taking extremely seriously.

## What is NEXCOL and why does it matter?

NEXCOL is a web-based application that Canadian exporters have used since 31 March 2006, according to Global Affairs Canada's own product page. Exporters use it to apply for export permits and certificates and to request amendments. Recognised users can also file quarterly utilisation reports for military goods.

Access works through an enrolment process: a company applies to become a Recognised User and then receives an Access Key login. The page describes the connection as fully encrypted through the Government of Canada Secure Channel.

That matters for two reasons:

1. **The data is commercially and strategically sensitive.** An export permit application can describe controlled goods, buyers and destinations. GAC has not said what the attackers could see, so the exposure is unknown, not confirmed.
2. **It is internet-facing by design.** NEXCOL exists so that outside companies can log in. Internet-facing applications are exactly what the Cyber Centre says AI-enabled tools are best at finding and testing at scale.

## How did we get here? The Cyber Centre's warnings

The 30 November disclosure did not come out of nowhere. The Canadian Centre for Cyber Security (Cyber Centre), part of the Communications Security Establishment, published three relevant notices in the preceding two months.

<figure>
  <img src="/assets/images/experimental/canada-ai-cyberattack-nexcol-export-portal-breach-timeline.svg" alt="Timeline from the 29 September Cyber Centre statement to the 30 November breach disclosures." width="1200" height="675" loading="lazy">
  <figcaption>Two months separate 'no indication of compromise' from a confirmed breach, though Ottawa has not said the two events are connected. Data: Cyber Centre, Global Affairs Canada, OCIO via Euronews and UPI.</figcaption>
</figure>

### 29 September: probing, but no compromise

On 29 September the Cyber Centre said it was aware of reports of suspicious activity, including suspected AI agent activity, aimed at publicly accessible websites such as the Government of Canada's. At that time it said there was no indication that government systems had been compromised, and pointed out that public sites routinely receive automated and potentially malicious requests.

Nothing published links that probing to the NEXCOL breach. It is context, not evidence.

### 25 October: the agentic AI bulletin

On 25 October the Cyber Centre published a threat bulletin titled "Agentic artificial intelligence is accelerating cyber attacks". Agentic AI means AI systems that can plan and carry out a series of tasks with limited human direction.

The bulletin pointed to Storm-0940, an actor Microsoft reported had used the ARTEX framework against hundreds of organisations. In some cases, it said, the activity went from choosing a target to privileged access in cloud systems in under three hours. The Cyber Centre's framing is worth repeating: none of the techniques were new; what was new was linking them, automating them and repeating them across many targets.

### 21 November: the tools are named

On 21 November the Cyber Centre published an advisory warning that threat actors increasingly use automated and AI-enabled tools against internet-facing systems. It names three it tracks: ARTEX, CyberStrikeAI and PentAGI.

The advisory adds two facts that matter for Canada specifically. First, the developer of ARTEX made it closed source on 8 October 2026, after it had been copied more than 12,000 times. Second, the Cyber Centre says it is aware of activity against Canadian organisations, across several sectors, from servers running ARTEX, ongoing for several months and not attributed to any actor. It stresses that being targeted is not the same as being compromised.

<figure>
  <img src="/assets/images/experimental/canada-ai-cyberattack-nexcol-export-portal-breach-ai-tool-share.svg" alt="Bar chart of AI-enabled attack infrastructure: ARTEX 46%, CyberStrikeAI 28%, PentAGI 14%, other 12%." width="1200" height="675" loading="lazy">
  <figcaption>ARTEX accounts for nearly half the AI-enabled offensive infrastructure the Cyber Centre sees worldwide; 'other' is the remainder. Data: Canadian Centre for Cyber Security, 21 November 2026.</figcaption>
</figure>

We have covered these tools before: see [why ARTEX became so popular with attackers](/experimental/artex-framework-why-so-popular/) and [what happened when CyberStrikeAI was shut down](/experimental/cyberstrikeai-shut-down-threatbook-forks/).

## Was ARTEX used against the Government of Canada?

Nobody has said so. This is the most important caveat in the story. The OCIO statement says "AI-enabled tools" and nothing more specific. The Cyber Centre's ARTEX observations are about Canadian organisations in general, and its own advisory says targeting is not an indication of compromise.

It is reasonable for defenders to plan against the tools the Cyber Centre names. It is not reasonable to report that ARTEX breached NEXCOL. If Ottawa names a tool later, that will be news in its own right.

## How do AI-enabled intrusions work?

An AI-enabled offensive security tool is software that uses AI models to automate or speed up parts of an intrusion that used to need a human at the keyboard. The Cyber Centre describes the shape of these operations in its two notices; the diagram below summarises that description at a conceptual level.

<figure>
  <img src="/assets/images/experimental/canada-ai-cyberattack-nexcol-export-portal-breach-ai-intrusion-flow.svg" alt="Six-stage flow of an AI-enabled intrusion, from human target selection to collection across many targets." width="1200" height="675" loading="lazy">
  <figcaption>The human chooses the target and the goal; the machine does the volume work in between. Based on Cyber Centre descriptions, not on details of the NEXCOL breach.</figcaption>
</figure>

### Humans still choose the target

The Cyber Centre is explicit that attacks are not yet fully autonomous. People still choose targets, set objectives and oversee the operation. What changes is how much of the work between those decisions is delegated to machines, which leaves defenders less time.

### Trial and error at machine speed

These tools work by trial and error at high volume and adjust quickly after a failure. The Cyber Centre singles out verbose error messages and stack traces: they let an automated agent correct a failed payload and try again within seconds. A payload is the data or code an attacker sends to trigger a flaw.

### The cloud identity layer

The 21 November advisory says much of this activity happens inside cloud identity and cloud application services, where it leaves little trace in an organisation's own network traffic. Persistence there means things like a new secret added to an existing app registration, which survives a password reset.

## Who is affected, and how do you check your exposure?

Directly affected so far are NEXCOL users, whom GAC says it is contacting. If you are a Canadian exporter with NEXCOL access and have not heard from GAC, contact the NEXCOL help desk listed on the GAC product page rather than replying to unsolicited emails. Incidents in the news make convenient phishing lures, as the [Microsoft 365 outage phishing campaign](/experimental/microsoft-365-outage-phishing-held-messages-lure/) showed.

Indirectly, the Cyber Centre says any Canadian organisation running internet-facing applications, databases or cloud services should assume this activity could reach it. To check your own exposure:

- List every internet-facing application and API, including old and forgotten ones.
- Confirm each is on a current patch level; the Cyber Centre asks for immediate patching of internet-facing systems.
- Review third-party and multi-tenant app access in your cloud tenant and remove what is not needed.
- Check whether production apps return detailed errors or stack traces to anonymous users.

## How to detect AI-enabled attacks

Neither the OCIO nor GAC has published indicators of compromise or MITRE ATT&CK mappings for this incident. The Cyber Centre's 21 November advisory does list behaviours and log sources, and those are the best guide available.

### Log sources to watch

The Cyber Centre names web access and error logs, application and API logs, web application firewall (WAF) events, authentication logs, and firewall, proxy and IDS/IPS telemetry. A WAF is a filter in front of a web application that blocks malicious requests.

### Behaviours that stand out

| Behaviour the Cyber Centre describes | Where it shows | Our ATT&CK mapping |
|---|---|---|
| Very high request volume against one application | Web access logs, WAF | T1595 Active Scanning |
| Long runs of failed requests, then a success | Web and error logs | T1190 Exploit Public-Facing Application |
| Application errors followed immediately by a working request | Application logs | T1190 |
| Many failed sign-ins and lockouts across accounts from changing addresses | Authentication logs | T1110 Brute Force |
| Successful sign-in followed at once by automated reads of mail, files or directory | Cloud audit logs | T1078.004 Cloud Accounts |
| New secret or certificate on an existing app, or new consent grant | Cloud identity audit logs | T1098.001 Additional Cloud Credentials |
| Unexpected outbound connections from servers | Firewall, proxy | T1041 Exfiltration Over C2 Channel |

The ATT&CK column is our mapping of the Cyber Centre's descriptions, not something the Cyber Centre published. For a deeper detection playbook, see [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) and [Microsoft's ARTEX hunting guidance](/experimental/artex-detection-microsoft-hunting-guide/).

The Cyber Centre also says this activity is currently noisy enough for sophisticated defenders to catch, and expects it to become more targeted and harder to see as the technology improves.

## What should defenders do now?

In priority order, drawn from the Cyber Centre's 25 October bulletin and 21 November advisory:

1. **Patch internet-facing systems immediately** and remove services you no longer need. Plan on exploitation within hours of exposure, not days.
2. **Require phishing-resistant MFA** for administrators, remote access and other important accounts.
3. **Suppress verbose errors in production.** Detailed error output is what lets an automated agent fix a failed attempt in seconds.
4. **Alert on cloud identity changes** that survive a password reset: new app secrets or certificates, newly granted app permissions and consent to unfamiliar apps.
5. **Limit access** for users, applications and service accounts, and give each app registration its own credentials. Keep refresh tokens revocable and short-lived.
6. **Harden the paths to code execution:** parameterise input, review file upload handling, mount application roots read-only where possible, and disable database OS command features you do not use.
7. **Decide now who can isolate** an account, application, network or service, and rehearse incidents that unfold in hours.
8. **Verify remediation after any incident.** Re-scan your external surface, rotate every credential the actor could have reached, and hunt for persistence such as new service accounts, web shells, access keys and scheduled tasks.

The Cyber Centre's own summary is that agentic AI makes established practice more important, not obsolete.

## How does this compare with other AI-assisted attacks on governments?

Canada's disclosure landed the same day the UK prime minister, Andy Burnham, said AI tools had enabled an attack on the welfare and pensions department, according to Euronews. It also follows the European Commission's disclosure of an AI-assisted attack. Canada's statement did not link its incident to either.

| | Canada (federal networks) | European Commission | UK welfare and pensions department |
|---|---|---|---|
| Disclosed | 30 November 2026 | Before Canada, after 22 October | 30 November 2026 (PM's remarks) |
| First detected | Over several weeks; NEXCOL on 25 November | 22 October | Not stated in sources reviewed |
| Named systems | NEXCOL export permit portal | Several applications | Some services |
| Downtime | NEXCOL 25 to 28 November; more pages may go offline | Most applications restored by 19 November | Some services offline the previous week |
| Attacker named | No | Not in sources reviewed | Not in sources reviewed |
| Data loss stated | Not yet; users being contacted | Not in sources reviewed | Not in sources reviewed |

Sources: Euronews, UPI, Global Affairs Canada. For the full stories see our coverage of the [European Commission cyberattack](/experimental/european-commission-cyberattack-ai-tool-artex/) and the [DWP cyber attack](/experimental/dwp-cyber-attack-universal-credit-pip-offline/). UPI also lists the College Board among organisations that have disclosed attacks suspected of involving AI tools; see our [College Board breach analysis](/experimental/college-board-breach-css-profile-signup-flaw/).

The pattern across all three is the same: governments are saying "AI-enabled" early, before they say how attackers got in. That is useful as a warning and frustrating as evidence.

## It is not magic: what 'AI-enabled' does and does not mean

The label is doing a lot of work in the coverage. The Cyber Centre's own description is restrained: the underlying techniques and vulnerabilities are mostly well known, and AI helps attackers find and use them faster.

So an AI-enabled intrusion is still an intrusion through a weakness: an unpatched app, a weak or reused password, an over-permissioned cloud identity, a missing alert. The AI changes the speed and the number of targets, not the doors. That is good news for defenders, because the controls in the list above still close those doors.

It also means "AI-enabled" is not, by itself, a measure of sophistication or of damage. A noisy automated tool that breaks into one portal can do less harm than a careful human operator. We will not know which this was until Ottawa publishes more.

## Open questions

The public record leaves most of the important questions unanswered:

- **How did the attackers get in?** No entry point, vulnerability or credential path has been disclosed.
- **What was taken from NEXCOL?** GAC is contacting impacted users but has not said what data was exposed.
- **Which other systems were touched?** The OCIO said "networks" and named no other department.
- **How does Ottawa know AI tools were used?** The statements do not say what evidence supports the AI-enabled assessment.
- **Who was behind it?** No attribution, and no link to the European or UK incidents.
- **Is it over?** The warning that pages may go offline for patching suggests remediation was still under way at disclosure.

## The bottom line

Canada has confirmed that attackers using AI-enabled tools spent weeks in federal networks and breached NEXCOL, its export permit portal, but has not said how they got in, who they were or what they took. Until it does, the useful response is the one the Cyber Centre has been repeating since October: patch exposed systems in hours, lock down cloud identity, and watch for the noisy shape of automated attacks while it is still noisy.

## Sources

- Global Affairs Canada, [Statement by Minister of Foreign Affairs on cyber security breach](https://www.canada.ca/en/global-affairs/news/2026/11/statement-by-minister-of-foreign-affairs-on-cyber-security-breach.html), 30 November 2026
- Global Affairs Canada, [Export Controls Online (NEXCOL)](https://www.international.gc.ca/controls-controles/systems-systemes/excol-ceed/index.aspx?lang=eng)
- Canadian Centre for Cyber Security, [Cyber threat actors increasingly use automated and AI-enabled tools in cyber attacks](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks), 21 November 2026
- Canadian Centre for Cyber Security, [Cyber threat bulletin: Agentic artificial intelligence is accelerating cyber attacks](https://www.cyber.gc.ca/en/guidance/cyber-threat-bulletin-agentic-artificial-intelligence-accelerating-cyber-attacks), October 2026
- Canadian Centre for Cyber Security, [Statement regarding reported activity targeting Government of Canada websites](https://www.cyber.gc.ca/en/news-events/statement-regarding-reported-activity-targeting-government-canada-websites), 29 September 2026
- Euronews, [Canadian government says it was targeted by 'AI-enabled' cyberattack](https://www.euronews.com/2026/12/01/canadian-government-says-it-was-targeted-by-ai-enabled-cyberattack), 1 December 2026
- UPI, [Canada detects suspected AI-assisted cyberattack](https://www.upi.com/Top_News/World-News/2026/12/01/canada-artificial-intelligence-cyber-attack/8371796104133), 1 December 2026
- CTV News (Reuters), [Canada detects unauthorized AI cyber intrusion across government networks](https://www.ctvnews.ca/politics/article/canada-detects-ai-enabled-cyber-intrusion-may-take-public-websites-offline/), 30 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
