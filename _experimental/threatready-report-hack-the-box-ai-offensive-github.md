---
title: "HTB ThreatReady Report: AI in 50.8% of Offensive Repos"
short_title: "ThreatReady Report"
description: "Hack The Box's ThreatReady report finds AI in 50.8% of popular new offensive GitHub projects, up from 21.9%. The data, the top techniques and what to do."
date: 2026-12-10
order: 363
image: /assets/images/experimental/threatready-report-hack-the-box-ai-offensive-github.png
image_alt: "Social card about the Hack The Box ThreatReady report showing AI in half of new offensive GitHub projects"
tags: [ThreatReady report, Hack The Box, offensive security tools, MITRE ATT&CK, GitHub, red team, security research trends]
tldr:
  - "Hack The Box published its ThreatReady Insights Report on 9 December 2026. It analysed 6,055 security research publications from 646 sources, January to October 2026."
  - "AI was involved in 50.8% of popular new offensive security projects on GitHub in 2026, up from 21.9% in 2025. For defensive projects the share rose from 9.5% to 26.7%."
  - "Supply chain compromise (14.4%), phishing (13.1%) and exploiting public-facing applications (11.0%) were the most researched attack techniques. Research on public-facing apps rose from 8.8% to 22.8% of offensive research by October."
  - "The report measures what researchers write and build, not how often attacks happen. Hack The Box says so itself."
faq:
  - q: "What is the Hack The Box ThreatReady Insights Report?"
    a: "It is a 13-page report by Hack The Box, published on 9 December 2026, that classifies 6,055 cybersecurity research publications from January to October 2026 by attack technique, platform and AI involvement, and compares popular new GitHub security projects in 2025 and 2026."
  - q: "What share of offensive security tools on GitHub use AI?"
    a: "According to Hack The Box, 50.8% of the most-starred new offensive security projects created between January and October 2026 used or targeted AI, compared with 21.9% in the same months of 2025. That is a 2.3x increase."
  - q: "What was the most researched attack technique in 2026?"
    a: "Supply chain compromise (MITRE ATT&CK T1195) appeared in 14.4% of offensive research publications in the Hack The Box dataset, ahead of phishing (T1566) at 13.1% and exploitation of public-facing applications (T1190) at 11.0%."
  - q: "Does the ThreatReady report show how often attacks happen?"
    a: "No. Hack The Box states that the findings reflect research interest and tool development, not the real frequency of attacks. It uses separate industry reports from CrowdStrike, Microsoft and others to give context on observed attacks."
  - q: "How did Hack The Box measure AI in GitHub projects?"
    a: "It compared 1,428 of the most-starred new security projects from January to October 2026 with 1,463 from the same period in 2025, and judged AI involvement from each project's name, description and topic labels."
  - q: "What does Hack The Box forecast for 2027?"
    a: "It projects more than 150,000 CVEs published by NVD, 350 or more CISA KEV additions, at least 15 AI or agent-platform flaws added to KEV, AI in over 25% of security research and in over 60% of popular new offensive GitHub projects."
  - q: "Who wrote the ThreatReady Insights Report?"
    a: "Bernama and Hack The Box name Dimitrios Bougioukas, Hack The Box's Senior Vice President of IT Security Training, as the report's author."
---

Half of the popular new offensive security projects on GitHub in 2026 used or targeted AI. A year earlier it was about one in five.

That is the headline of the ThreatReady Insights Report, published by training platform Hack The Box (HTB) on 9 December 2026 and covered by Malaysia's Bernama news agency on 10 December. The Hack The Box ThreatReady report analysed 6,055 security research publications from 646 sources between January and October 2026 and found AI in 50.8% of popular new offensive GitHub projects, up from 21.9% in 2025. It also ranks which attack techniques researchers studied most: supply chain compromise came first.

* TOC
{:toc}

## What is the Hack The Box ThreatReady report?

The ThreatReady Insights Report is a data study of what the security research community wrote about and built in the first ten months of 2026. It is not a threat intelligence report about a single actor or campaign.

HTB collected blog posts, technical write-ups, practitioner articles and academic papers from 646 curated sources. After removing duplicates, general news, marketing and vulnerability notices without technical analysis, 6,055 publications remained. Each one was tagged by offensive or defensive focus, platform, MITRE ATT&CK technique and whether AI played a significant role.

MITRE ATT&CK is a public catalogue of attacker behaviour, where each technique has an ID such as T1566 for phishing. HTB used ATT&CK version 20.

Separately, HTB compared the most-starred new security repositories on GitHub created from January to October in 2025 and 2026. The report is 13 pages long and was written by Dimitrios Bougioukas, HTB's Senior Vice President of IT Security Training, according to Bernama.

### ThreatReady report at a glance

| Item | Detail |
|---|---|
| Publisher | Hack The Box |
| Published | 9 December 2026 (New York dateline) |
| Research publications analysed | 6,055 from 646 sources |
| Period | 1 January to 31 October 2026 |
| GitHub sample | 1,428 new projects (2026) vs 1,463 (2025) |
| ATT&CK version | v20 |
| Classification check | 250 publications reviewed, 91% to 94% agreement |
| Stated limit | Measures research trends, not attack frequency |

## How much offensive security tooling now uses AI?

According to HTB, 50.8% of popular new offensive security projects on GitHub in 2026 were built with AI or designed to attack AI. In 2025 the figure was 21.9%. That is a 2.3x increase.

Defensive projects moved too, from 9.5% to 26.7%. So the offensive share is still almost twice the defensive share. HTB's monthly view shows the offensive figure climbing from 32.9% in January to 58.2% in October 2026, about one percentage point a month since June.

<figure>
  <img src="/assets/images/experimental/threatready-report-hack-the-box-ai-offensive-github-github-ai-share.svg" alt="Bar chart comparing AI share of new offensive and defensive GitHub security projects in 2025 and 2026" width="1200" height="675" loading="lazy">
  <figcaption>AI went from one in five new offensive projects to one in two, while defensive projects lag behind. Data: Hack The Box ThreatReady Insights Report.</figcaption>
</figure>

### What counts as AI involvement?

HTB counted a project as AI-related when its name, description or topic labels showed that it used AI or targeted AI systems. "Popular" means the most-starred new projects of the period; the public pages do not give a star threshold.

That covers two very different things. One is an attack tool with a language model inside, such as an agent that runs a penetration test. The other is a tool that attacks AI, such as a prompt injection tester. The headline number merges both.

### What these projects look like

HTB does not name individual repositories. Two projects active this month show the range the category covers, based on their GitHub data on 10 December 2026:

- `jm33-m0/emp3r0r`, a long-running Linux post-exploitation framework with 2,254 stars, now describes itself as a C2 with an "AI-driven MCP assistant, and autonomous evasion loop". C2 (command and control) is the server an operator uses to steer implants on compromised hosts.
- `MopMonkAI/MopMonk-DS-1.0-Preview`, created on 28 November 2026 with 286 stars, describes itself as a cybersecurity-specialised language model built on DeepSeek V4.1 Flash.

This site has followed the same shift in AI pentest agents, from the [Strix, Shannon and PentAGI comparison](/experimental/strix-vs-shannon-vs-pentagi-ai-pentest-agents/) to [Cognition's Devin Red Teaming launch](/experimental/devin-red-teaming-cognition-ai-pentest/).

## What did researchers study most in 2026?

Old initial access techniques dominated. Supply chain compromise appeared in 14.4% of offensive research publications, phishing in 13.1% and exploitation of public-facing applications in 11.0%. Initial access is the ATT&CK tactic for how an attacker first gets into a network.

<figure>
  <img src="/assets/images/experimental/threatready-report-hack-the-box-ai-offensive-github-top-attack-techniques.svg" alt="Bar chart of the seven MITRE ATT&amp;CK techniques that drew the most offensive security research in 2026" width="1200" height="675" loading="lazy">
  <figcaption>The three most studied techniques are all ways in, not ways to move or persist. Data: Hack The Box ThreatReady Insights Report.</figcaption>
</figure>

### The full top 10

| Rank | Technique | ATT&CK ID | Share | Change Jan-Jun to Jul-Oct |
|---|---|---|---|---|
| 1 | Supply Chain Compromise | T1195 | 14.4% | Down 2 |
| 2 | Phishing | T1566 | 13.1% | Steady |
| 3 | Exploit Public-Facing Application | T1190 | 11.0% | Up 3 |
| 4 | User Execution | T1204 | 9.1% | Down 1 |
| 5 | Credentials from Password Stores | T1555 | 5.6% | Steady |
| 6 | Data Encrypted for Impact | T1486 | 4.8% | Steady |
| 7 | Valid Accounts | T1078 | 4.0% | Up 1 |
| 8 | Command and Scripting Interpreter | T1059 | 3.7% | Down 3 |
| 9 | Unsecured Credentials | T1552 | 3.5% | Up 1 |
| 10 | Indirect Prompt Injection | T1698 | 3.3% | Down 3 |

A publication can cover several techniques, so the shares do not add up to 100%. Indirect prompt injection, where an AI agent picks up hidden instructions from content it reads, made the top 10 as its own ATT&CK technique. It slid three places in the second half of the year.

### Which platforms got the attention?

Windows remained the most researched platform at 28% of publications, followed by cloud and identity at 17%. Windows dropped from 29% to 26% between the two halves of the year, while Linux rose from 4% to 7%. macOS fell from 3% to 2%.

## Why did public-facing application research jump?

Exploitation of internet-facing systems was the fastest rising theme. It made up 8.8% of offensive research from January to June and 22.8% in October alone.

HTB links this to the volume of disclosures. It cites NVD data showing 92,319 published vulnerabilities from January to October 2026, more than double the previous year, with monthly counts rising from 5,143 in January to 17,481 in October. NVD is the US National Vulnerability Database, which publishes CVE records.

That matches what defenders saw in the same weeks: this site covered exploited flaws in the [Cisco Secure Email Gateway](/experimental/cisco-secure-email-gateway-cve-2026-131530-anti-spam-root/) and [F5 BIG-IP APM](/experimental/f5-big-ip-apm-cve-2026-145717-vdi-rce/), both edge systems reachable from the internet.

<figure>
  <img src="/assets/images/experimental/threatready-report-hack-the-box-ai-offensive-github-rising-themes.svg" alt="Bar chart of the seven fastest rising security research themes between early and late 2026" width="1200" height="675" loading="lazy">
  <figcaption>Web application exploitation rose twice as fast as any other theme. Data: Hack The Box ThreatReady Insights Report.</figcaption>
</figure>

### What rose and what faded

HTB ran a statistical trend test that compares January to June with July to October and adjusts for volume. Thirteen themes rose and eight faded.

| Rising | Score | Fading | Score |
|---|---|---|---|
| Web App Exploitation | +29.9 | Package and Extension Worms | -14.6 |
| Exploit Development | +14.5 | DLL Sideloading and Hijacking | -9.2 |
| Linux and eBPF | +12.5 | macOS | -7.4 |
| AI Supply Chain | +11.0 | Detection Engineering | -5.1 |
| Firmware and UEFI | +8.1 | Kubernetes and Containers | -4.9 |
| Defense Impairment | +7.5 | CI/CD and GitHub Actions | -4.7 |
| Autonomous Offensive Agents | +5.5 | Malvertising and SEO Poisoning | -3.6 |
| Device Code Phishing | +5.5 | Infostealers | -3.3 |

HTB warns that a fading theme can still be a serious threat. Infostealers and CI/CD attacks did not stop in 2026; researchers simply wrote about them less in the second half.

## How does the AI share in research compare?

The GitHub number is much higher than the AI share in written research. About 19% of all publications involved AI as an attacker's tool, a defender's tool or a target, rising from 18% in the first half to 23% in October.

| Period | AI as target | Attacker's tool | Defender's tool | Any AI role |
|---|---|---|---|---|
| Q1 2026 | 11.6% | 4.3% | 2.9% | 18% |
| Q2 2026 | 9.9% | 5.0% | 3.7% | 18% |
| Q3 2026 | 10.3% | 7.9% | 4.4% | 21% |
| October 2026 | 12.3% | 8.0% | 3.7% | 23% |

Two patterns stand out. More research treats AI as a target than as a weapon. But AI as an attacker's tool nearly doubled, from 4.3% to 8.0%. About 8% of all publications dealt with attacks on AI agents.

The gap between 19% of papers and 50.8% of popular repos suggests that building AI tooling is easier and more rewarded with stars than publishing research about it. That is an inference, not a claim HTB makes.

## The four developments HTB highlights

HTB groups its findings into four shifts, each with a recommendation. Some supporting figures come from other vendors, and HTB attributes them.

### 1. The supply chain moved onto developer machines

Research focused on developer workstations, open-source packages and CI systems, including compromised release pipelines and leaked secrets. HTB cites CrowdStrike saying 87% of software registry threats in the first half of 2026 involved npm. Recent examples on this site include the [fake MCP servers on GitHub](/experimental/miou-fake-mcp-servers-910-github-repos/) and the [HashiCorp CI breach](/experimental/hashicorp-breach-ci-release-keys-hcsec-2026-64/).

### 2. Public-facing applications became a bigger focus

Covered above: 8.8% to 22.8% of offensive research.

### 3. AI agents became an attack surface

HTB cites Microsoft telemetry from Azure AI workloads, where 52% of observed attacks involved malicious link injection and exfiltration. The impact of a hijacked agent depends on its identity and permissions, which is why [prompt injection against AI coding agents](/experimental/ai-coding-agent-prompt-injection-git-push-531-sites/) can leak source code.

### 4. Phishing moved to hijacking real sign-ins

Device code phishing and adversary-in-the-middle (AiTM) kits drew more research. Device code phishing tricks a user into approving a sign-in code on a real Microsoft or other identity provider page. HTB cites CrowdStrike reporting a 15x increase in monthly device code phishing attempts in the first half of 2026.

## Who should care about this data?

Three groups get the most from it:

- **Security leaders** deciding where to spend 2027 detection and training budgets. The report shows where offensive research and tooling are heading.
- **Red teams** benchmarking their own tradecraft. If half of new public offensive tools involve AI, clients will start asking about AI-assisted testing.
- **Detection engineers** who want to know which techniques will have fresh public proof-of-concept code. Research attention often comes before tooling, and tooling often comes before abuse.

## How to use the report for detection

The report has no indicators of compromise; it is not that kind of document. Its ATT&CK ranking is still useful as a coverage checklist. For each top technique, confirm you have a log source and at least one tested detection:

| Technique | Log sources to check | Behaviour to look for |
|---|---|---|
| T1195 Supply Chain Compromise | CI runner logs, package manager logs, EDR on developer hosts | Install scripts spawning shells, new outbound connections from builds |
| T1566 Phishing (device code, AiTM) | Identity provider sign-in logs | Device code flow sign-ins, new session tokens from unusual locations |
| T1190 Exploit Public-Facing Application | Web server, WAF and appliance logs | Unexpected child processes from web or appliance services after requests |
| T1078 Valid Accounts | Identity and VPN logs | Logins from new devices right after a phishing report |
| T1698 Indirect Prompt Injection | AI agent audit logs, process lineage | Agents fetching new URLs or running commands not linked to a user request |

## What defenders should do now

HTB's own recommendations, put in priority order:

1. **Patch internet-facing systems by known exploitation first.** Track CISA's Known Exploited Vulnerabilities (KEV) catalogue and treat additions as deadlines, then watch appliance and web server behaviour after requests.
2. **Monitor developer workstations and CI runners like production.** Start by collecting CI logs, then add EDR to build hosts and alert on install-time scripts.
3. **Use identity provider logs to find session abuse.** Alert on device code sign-ins you do not expect and restrict that flow where you can.
4. **Inventory AI agents, their tools and their permissions.** Review agent audit logs and process lineage so you know what each agent did and why.
5. **Expect more AI-assisted offensive tools in your tests.** Ask red team providers how they use AI and how they control it.

## Forecasts for 2027

HTB makes six projections, and labels them as projections, not guaranteed outcomes.

<figure>
  <img src="/assets/images/experimental/threatready-report-hack-the-box-ai-offensive-github-2027-forecasts.svg" alt="Four headline 2027 forecasts from the Hack The Box ThreatReady report on CVEs and AI" width="1200" height="675" loading="lazy">
  <figcaption>HTB expects vulnerability volume and AI tooling to keep climbing in 2027. Data: Hack The Box ThreatReady Insights Report.</figcaption>
</figure>

| Forecast for 2027 | 2026 baseline in the report |
|---|---|
| More than 150,000 CVEs published by NVD | 92,319 through October 2026 |
| 350 or more CISA KEV additions | 282 through 30 October 2026 (186 in 2024, 245 in 2025) |
| 15 or more AI or agent-platform flaws added to KEV | 11 from March to September 2026, one in 2025 |
| AI in more than 25% of security research | 19% |
| AI in more than 60% of popular new offensive GitHub projects | 50.8% |
| 3 or more new AI-related ATT&CK techniques or sub-techniques | 4 in ATT&CK v19, 8 in v20 |

## What the report does not tell you

This is the part most coverage skips.

- **It measures attention, not attacks.** HTB says plainly that its findings reflect research interest and tool development. A technique that tops the research list is not proven to be the most common in real intrusions.
- **Stars are not use.** "Popular" means most-starred. A starred GitHub repo is not proof that anyone uses it in an attack.
- **AI labelling is keyword-based.** Projects were judged by names, descriptions and topics. Adding "AI" to a README is cheap in 2026, so some inflation is likely.
- **Some numbers are borrowed.** The 87% npm figure, the 15x device code rise and the 52% Azure figure come from CrowdStrike and Microsoft, not HTB's dataset. They were not independently checked here.
- **The source is a training vendor.** HTB sells AI and offensive security training, so a report that stresses AI skills fits its business. The methodology is published, but no outside group has replicated it.
- **The source list is curated.** Which 646 sources were chosen shapes every share in the report, and the public pages do not list them.

## The bottom line

The Hack The Box ThreatReady report shows that AI is now in half of the popular new offensive tools on GitHub, while the most researched attacks are still supply chain compromise, phishing and exploiting internet-facing systems. AI is changing the tools faster than it is changing the ways in. Defenders should fix the old entry points first and inventory their AI agents next.

## Sources

- [Hack The Box: ThreatReady Insights Report 2027 (landing page and methodology)](https://www.hackthebox.com/business/reports/threat-ready-2027)
- [Hack The Box blog: AI's share of popular new offensive security projects more than doubled, 9 December 2026](https://www.hackthebox.com/blog/ai-offensive-security-research-2026)
- [Bernama: HTB Report Finds AI Security Projects More Than Double, 10 December 2026](https://www.bernama.com/en/business/news.php?id=2646194)
- [GitHub: jm33-m0/emp3r0r](https://github.com/jm33-m0/emp3r0r)
- [GitHub: MopMonkAI/MopMonk-DS-1.0-Preview](https://github.com/MopMonkAI/MopMonk-DS-1.0-Preview)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
