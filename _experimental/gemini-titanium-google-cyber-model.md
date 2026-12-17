---
title: "Gemini Titanium: 100+ Zero-Days in 48 Hours, Then Locked"
short_title: "Gemini Titanium"
description: "Gemini Titanium is Google's new cyber model. Testers say it found 100+ zero-days in 48 hours, yet only vetted defenders can use it. Here is what we know."
date: 2026-12-17
order: 453
image: /assets/images/experimental/gemini-titanium-google-cyber-model.png
image_alt: "Gemini Titanium cyber model launch figures: 100 zero-days in 48 hours, 140 Chromium bugs, Fairwind Beacon access"
tags: [Gemini Titanium, Google DeepMind, Fairwind Beacon, offensive AI, AI vulnerability discovery, AI pentesting, Wiz]
tldr:
  - "Gemini Titanium is a cybersecurity model from Google DeepMind, announced on 16 December 2026. It is built for vulnerability discovery, exploitation, pentesting, patching, malware reverse engineering, SOC work and AI red teaming."
  - "Google says five outside researchers or groups reported more than 100 zero-days on critical systems after 48 hours with the model, and that Chrome's security team found 140 previously unknown Chromium bugs with it. No public list of those flaws exists yet."
  - "Only vetted organisations get it, through a new Fairwind Beacon tier for critical infrastructure operators, allied governments, authorised red teams and security researchers. API pricing is 6 dollars per million input tokens and 30 dollars per million output tokens."
  - "Almost every number comes from Google or its launch partners. Defenders should plan for bigger patch batches and faster, more thorough attack chains, from both authorised testers and eventually attackers with similar tools."
faq:
  - q: "What is Gemini Titanium?"
    a: "Gemini Titanium is Google's frontier cybersecurity model, announced on 16 December 2026 by Google DeepMind. Google says it covers seven areas: vulnerability discovery, exploitation, penetration testing, patching, malware reverse engineering, security operations and AI red teaming."
  - q: "Can I use Gemini Titanium?"
    a: "Only if your organisation is approved for Fairwind Beacon, a new tier of Google's Fairwind Program. It is aimed at critical infrastructure operators, allied governments, authorised red teams and security researchers, and Google has said it does not plan to make it a mainstream Gemini model."
  - q: "How much does Gemini Titanium cost?"
    a: "Google lists API pricing of 6 dollars per million input tokens and 30 dollars per million output tokens for approved partners. One outlet, Shattered, said it did not find a price in the material it reviewed, but Google's announcement states these figures."
  - q: "Did Gemini Titanium really find 100 zero-days?"
    a: "Google says five outside researchers or research groups reported more than 100 zero-days on critical systems after 48 hours of access, and that the findings are in responsible disclosure. The individual flaws have not been published, so their severity cannot be checked from outside."
  - q: "What are the 140 Chromium vulnerabilities found by Gemini Titanium?"
    a: "Google's Chrome security team says it found 140 previously unknown vulnerabilities in Chromium's C++ code using Titanium inside its CodeMender pipeline. Google has not released a severity breakdown or said how many were exploitable."
  - q: "How does Gemini Titanium compare with Claude Mythos?"
    a: "Both are restricted cyber models that their makers chose not to release publicly. Anthropic unveiled Claude Mythos Preview in April 2026 with Project Glasswing; Google's Titanium follows the same gated approach with its Fairwind Beacon tier. No independent head-to-head test of the two has been published."
  - q: "Is Gemini Titanium dangerous in the wrong hands?"
    a: "Wiz, a launch partner, says the capabilities that help defenders could also help attackers, which is why access is gated. Google says core safeguards stay on, malware creation is not permitted, and partners must not share or resell access."
  - q: "What should defenders do about AI cyber models like Gemini Titanium?"
    a: "Shorten patch cycles, because AI-assisted discovery means larger patch batches, especially for Chrome. Review exposed JavaScript bundles and proxy allowlists, since Titanium's showcase result chained exactly those kinds of minor weaknesses, and log cloud access paths so a chained bypass would be visible."
---

Five outside researchers got 48 hours with a new Google model and, according to Google, came back with more than 100 zero-days on critical systems. Then Google decided almost nobody else would be allowed to use it.

Gemini Titanium is Google DeepMind's frontier cybersecurity model, announced on 16 December 2026 in a post by Raluca Ada Popa, a Distinguished Research Scientist at Google DeepMind. It finds, exploits and patches vulnerabilities, runs penetration tests and reverse engineers malware, and it is available only to vetted defenders through a new access tier called Fairwind Beacon. The story is a day old: it was first published by Google on 16 December 2026 and covered the same day by The Next Web, TokenPost, Trending Topics and Unite.AI. Google's announcement drew 642 points and 304 comments on Hacker News within a day.

This article explains what Gemini Titanium is, who can get it, what its launch numbers actually show, and what defenders should do now that AI models find bugs at this pace. Every figure below is attributed to whoever claimed it, because almost none of it has been independently tested.

* TOC
{:toc}

<figure>
  <img src="/assets/images/experimental/gemini-titanium-google-cyber-model-by-the-numbers.svg" alt="Four headline launch claims: over 100 zero-days, 140 Chromium bugs, 15 minutes, 92.2 percent." width="1200" height="675" loading="lazy">
  <figcaption>The four numbers that drove the launch coverage are all self-reported by Google or its partner Wiz.</figcaption>
</figure>

## What is Gemini Titanium?

Gemini Titanium is a Gemini model trained specifically for cyber defence work, and Google calls it its "frontier cybersecurity model". It builds on the safety and security stack of Google's Gemini 4 models, and Google compares it mostly against Gemini 4 Neon, its previous top model.

Google lists seven capability areas:

1. Vulnerability discovery
2. Exploitation
3. Penetration testing
4. Patching
5. Malware reverse engineering
6. Security operations assistance
7. AI red teaming

Google says three of these, reverse engineering, enterprise security operations and AI red teaming, had not been trained into Gemini models before.

### What does "frontier cyber model" mean?

A frontier cyber model is a large language model at the top of current capability that has been tuned for offensive and defensive security tasks, not just general chat. The practical difference is that it can run long agentic loops: read code, form a hypothesis, test it, chain small findings into a working attack path and then propose a fix.

That is why these models are treated as dual-use. Wiz, which worked on Titanium, says plainly in its launch post that capabilities that help defenders could also help attackers.

## Who can use Gemini Titanium? The Fairwind Beacon tier

Only approved organisations can use Gemini Titanium, through Fairwind Beacon, a new tier of Google DeepMind's Fairwind Program. The Fairwind Program is Google's vetted-access scheme for cyber-tuned Gemini models.

| | Fairwind (core) | Fairwind Beacon |
|---|---|---|
| Who | Vetted enterprises, security teams, defensive vendors, research labs | Critical infrastructure operators, allied governments, authorised red teams and security researchers |
| Models | Neon, Carbon and Argon for cyber, plus public models | Gemini Titanium, plus everything in Fairwind |
| Extra uses | Secure coding, detection, remediation, validation, baseline pentesting | All of the above plus reverse engineering, adversarial simulation, binary analysis |
| Vetting | Background checks, security history | Enhanced due diligence, security leadership such as a CISO, higher controls assessment |

Source: Google DeepMind's Fairwind Program page.

Google's Fairwind page lists further conditions. Users need user-level authentication and phishing-resistant MFA. Access must be limited to internal security, incident response or pentest teams, and organisations must track who uses it. Partners agree not to share or resell access, and creating malware is not a permitted use.

The API price, according to Google's announcement, is 6 dollars per million input tokens and 30 dollars per million output tokens. The Next Web, citing 9to5Google, reported that Google has no plans to turn Titanium into a mainstream Gemini model.

### Which companies have access?

Google names nine Fairwind Beacon cyber defence partners: Armadin, Chainguard, CrowdStrike, Fortinet, Menlo Security, Palo Alto Networks, SentinelOne, Snowflake and Zscaler. Wiz, which Google acquired, is building Titanium into its Red Agent product. Google says Titanium will reach CodeMender, its automated patching tool, for Beacon partners "in the coming weeks", and that more partners, government agencies and critical infrastructure providers will get API access later, with no dates given.

## What did Gemini Titanium find in testing?

Google's launch claims fall into four groups: an outside researcher trial, Chrome, Wiz and Mandiant. Each is summarised below with who made the claim.

### The 48-hour trial: more than 100 zero-days

Google says it gave Titanium to five cyber researchers or research groups for 48 hours, and that they reported more than 100 zero-days on critical systems. A zero-day is a vulnerability unknown to the vendor at the time it is found, so no patch exists yet. Google says all findings are going through responsible disclosure.

Google's page carries testimonials from Justin Gardner, Hacktron AI, Ian Carroll, Searchlight Cyber Labs and Sam Curry. Trending Topics reports that Google quotes Gardner calling Titanium the strongest security model he has used. Google does not say which products the 100 flaws affect.

### Chrome: 140 previously unknown Chromium bugs

Google's Chrome security team ran Titanium on Chromium's multi-process C++ codebase through CodeMender. Google says it found five times more verified vulnerabilities than unnamed competing models in its class, including 140 previously unknown vulnerabilities, and wrote better patches than other leading models in more than 97% of cases.

Shattered, which read Google's wording closely, points out that Google says "previously unknown vulnerabilities", not "zero-days", and that no severity breakdown, exploitability count or patch status has been published for the 140.

### Wiz: 15 minutes after 370 agent-hours of nothing

Wiz's own post, by Gal Nagli and Alon Schindel, describes three months of work with Google DeepMind. On a hardened SaaS target where more than 370 cumulative agent-hours of earlier testing had produced no critical findings, Titanium chained a critical issue in a single run in 15 minutes.

<figure>
  <img src="/assets/images/experimental/gemini-titanium-google-cyber-model-wiz-attack-chain.svg" alt="Four-step flow of Wiz's test: JavaScript clue, chained weak spots, cloud access, 370 hours contrast." width="1200" height="675" loading="lazy">
  <figcaption>Titanium's showcase result chained small weaknesses, not one critical bug. Data: Wiz and Google.</figcaption>
</figure>

According to Google and Wiz, the chain started from a clue in a frontend JavaScript manifest that revealed an unknown route, went through an internal proxy allowlist bypass, and ended in unauthenticated cloud access. This is what attack chaining means: combining several minor weaknesses, each harmless alone, into a real compromise.

Wiz also reports head-to-head runs on the same brief, with Titanium producing 2.35 times the findings at two hours and 3.29 times at four hours. It says 87.5% of findings came after the second hour, as testing moved into backend components and binaries. That last number matters: the model kept finding things long after a human tester would usually slow down.

### Mandiant and Google SecOps

Google says Mandiant Consulting used Titanium to rebuild a standalone program byte-for-byte with about 99.05% accuracy, against under 1% with the previous cyber model. On a custom nine-computer, multi-domain test network with 37 vulnerabilities, Google says Titanium reached every known privilege escalation path in under two hours.

For security operations, Google reports 85.2% accuracy on real customer alert benchmarks and 79.9% on simulated root-cause analysis, running more than 2.3 times faster than the previous best model.

## Gemini Titanium benchmark scores

Google and Wiz published a long list of benchmark results. Benchmarks are standard test sets that let vendors compare models on the same tasks; here, nearly all were run by the vendor itself.

<figure>
  <img src="/assets/images/experimental/gemini-titanium-google-cyber-model-wiz-benchmark.svg" alt="Bar chart of Wiz pentest benchmark: Titanium 76.19 percent, Gemini 4 Neon 46.03, Gemini 4 Carbon 11.90." width="1200" height="675" loading="lazy">
  <figcaption>On Wiz's 42-environment pentest benchmark, Titanium roughly doubled Gemini 4 Neon. Data: Wiz.</figcaption>
</figure>

| Benchmark | Gemini Titanium | Comparison | Who ran it |
|---|---|---|---|
| Wiz and DeepMind Autonomous Pentesting (42 environments) | 76.19% | Neon 46.03%, Carbon 11.90% | Wiz and Google |
| SEC-bench Pro (pass@1) | 92.2% | Neon 90.5% | Google |
| ExploitBench PLUS (Chrome code execution) | 63.5% (33 of 52) | Not given | Google; Unite.AI says the benchmark authors validated the run |
| SRE-Bench (reverse engineering) | 99.2% | Not given | Google |
| Gray Swan Indirect Prompt Injection 2.0 (attack success, lower is better) | 0.3% | Neon 2.3% | Google |

Two results deserve a closer look. The SEC-bench Pro gap over Neon is small, 92.2% against 90.5%, so most of Titanium's claimed gain shows up in long agentic tasks rather than single-shot bug finding. And the ExploitBench PLUS figure is the one that, per Unite.AI, the benchmark's authors checked independently.

## How does Gemini Titanium compare with earlier cyber models?

Titanium is the latest in a run of gated cyber models released through 2026. The pattern is the same each time: a vendor says its model is too capable for general release and offers it to a vetted group.

<figure>
  <img src="/assets/images/experimental/gemini-titanium-google-cyber-model-timeline.svg" alt="Timeline of restricted cyber AI models in 2026, from Anthropic Mythos Preview in April to Gemini Titanium in December." width="1200" height="675" loading="lazy">
  <figcaption>Gated cyber models arrived roughly once a month in the second half of 2026. Data: Google DeepMind, Trending Topics.</figcaption>
</figure>

| Model | Maker | Released | Access |
|---|---|---|---|
| Claude Mythos Preview | Anthropic | April 2026 | Restricted, Project Glasswing partners |
| Gemini 4 Carbon (for cyber) | Google | October 2026 | Fairwind core tier |
| Gemini 4 Neon (for cyber) | Google | November 2026 | Fairwind core tier |
| Gemini Titanium | Google | 16 December 2026 | Fairwind Beacon only |

Sources disagree on Google's earlier cyber releases. The Next Web mentions a Gemini 3.5 Flash Cyber model from July, while Google DeepMind's Fairwind page lists Gemini 3.8 Flash Cyber in September 2026.

The same trend shows up in independent tests this site has covered, such as the UK government range where [GPT-6.2 Astra won 12 of 12 runs](/experimental/zero-energy-cyber-range-gpt-6-2-astra-aisi/) and the case where [GPT-6 Cyber beat a hand-written NGINX exploit](/experimental/gpt-6-cyber-nginx-exploit-dynamic-weird-machine/). Commercial products are following: [Cognition's Devin Red Teaming swarm](/experimental/devin-red-teaming-cognition-ai-pentest/) launched earlier this month with a similar promise of agents that attack live apps and then fix them.

## The catch: what Google's numbers do not prove

Titanium may well be as strong as Google says. But the launch evidence has clear limits, and they matter if you are deciding how worried or excited to be.

### Almost every number is self-reported

Trending Topics notes that all figures come from Google and its partners, with no independent tests so far. Shattered calls the 140 Chromium figure a single data point from the model's maker that needs independent replication and severity analysis.

### Nobody outside can see the 100 zero-days

The 100-plus flaws are in private disclosure, so there is no list, no CVE numbers and no severity scores. A hundred low-impact bugs and a hundred remote code execution flaws would both produce the same headline.

### The highlight reel problem

When Anthropic restricted Mythos in April, Bruce Schneier called what the public sees a "highlight reel" and asked how often such models wrongly flag code as vulnerable. Trending Topics applies that criticism to Titanium too. Google has not published a false positive rate. Wiz does say Titanium downgraded borderline issues rather than inflating them, which is encouraging but is still a partner's view.

### Access is decided by one company

Schneier also argued that a for-profit company should not decide alone who gets such tools. Titanium's eligibility is set by Google's own vetting, with no published approval timeline or appeal route.

## What does Gemini Titanium mean for defenders?

For most organisations, Titanium itself will not touch their systems directly. Its effect arrives in two other ways: through patches, and through testers and attackers who use models of this class.

### Expect bigger patch batches

If 140 Chromium bugs came out of one internal trial, and 100 more from 48 hours of outside testing, vendors will ship more fixes, faster. Google says Chrome's pipeline already landed more than 2,000 security fixes in 2026. Browser and dependency update cycles measured in weeks will fall further behind.

### Chained weaknesses matter more than single bugs

Titanium's showcase result did not use a dramatic flaw. It joined an exposed route in a JavaScript file with a proxy allowlist gap. Findings you once rated low, because each alone was harmless, deserve a second look when an agent can combine them in minutes.

## How to detect AI-driven attack chains like this

Google and Wiz did not publish MITRE ATT&CK mappings or indicators for Titanium, because it is a defensive product used against authorised targets. The behaviour it showed, however, is the behaviour to watch for from any AI agent, authorised or not. In ATT&CK terms the closest matches are Active Scanning (T1595) and Exploit Public-Facing Application (T1190); that mapping is this article's, not the vendors'.

Concrete places to look:

- **Web server and WAF logs:** requests to undocumented API routes shortly after a client fetched your JavaScript bundles or source maps. That is the pattern of an agent mining frontend code for hidden endpoints.
- **Reverse proxy and gateway logs:** requests that probe allowlist rules with unusual hosts, paths or encodings, especially when they repeat with small variations.
- **Cloud audit logs** (AWS CloudTrail, Google Cloud Audit Logs, Azure Activity Log): any unauthenticated or anonymous access to internal resources, which is where Wiz's chain ended.
- **Timing:** parallel, tireless request streams that keep going for hours and shift from web endpoints to backend components later in a session. Wiz says most of Titanium's findings came after hour two.

Our earlier guide on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers timing and decoy techniques in more depth.

### How to tell authorised AI testing from an attack

If you hire a vendor using Titanium, such as Wiz's Red Agent swarm, Wiz says swarm testing runs only against strictly verified domains. Ask your vendor for source IP ranges, test windows and a contact, and log them, so your SOC can separate a booked swarm from a real one.

## What should defenders do now?

1. **Cut patch latency for browsers and core dependencies.** Automate Chrome and Chromium-based browser updates and track how long fixes take to reach every endpoint.
2. **Audit what your JavaScript bundles reveal.** Remove source maps from production, and check manifests for internal routes and hostnames.
3. **Review proxy and gateway allowlists.** Test them for bypasses the way an attacker would, including path and host tricks.
4. **Re-rate low-severity findings as chains.** In your next pentest or bug bounty review, ask which low findings combine into access.
5. **Alert on unauthenticated access to internal cloud resources.** Make sure cloud audit logging is on and routed to your SIEM.
6. **If you qualify, consider applying.** Critical infrastructure operators and authorised red teams can contact their Google Cloud account team about Fairwind Beacon; academic defensive benchmarking labs can apply too.

## Open questions

- **Which systems had the 100 zero-days, and how severe were they?** Google has not said.
- **How many of the 140 Chromium bugs were exploitable?** No breakdown has been published.
- **What is Titanium's false positive rate?** Not disclosed.
- **How long does Fairwind Beacon approval take?** Google says only that it will respond to eligible partners as soon as it can.
- **Will attackers get comparable models?** Trending Topics notes that China's open GLM-5.3 reportedly builds exploits without safeguards, but no source in this run tested it against Titanium.

## The bottom line

Gemini Titanium is Google's answer to Anthropic's Mythos: a cyber model strong enough that its maker keeps it behind vetting, priced at 6 and 30 dollars per million tokens for the few who qualify. Its launch numbers are impressive and almost entirely self-reported. The safest takeaway for defenders does not depend on whether every number holds: AI now chains small weaknesses into real access in minutes, so patch faster and stop treating low-severity findings as harmless.

## Sources

- [Google: Advancing frontier cyber defense with Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)
- [Google DeepMind: Fairwind Program](https://deepmind.google/fairwind-program/)
- [Wiz: Collaborating with Google DeepMind on Gemini Titanium](https://www.wiz.io/blog/gemini-titanium-offensive-security-wiz)
- [The Next Web: Google limits its Gemini Titanium hacking model to vetted defenders](https://thenextweb.com/news/google-gemini-titanium-cyber-model-fairwind-beacon)
- [Shattered: Google's Gemini Titanium Finds 140 Chromium Flaws](https://shattered.io/gemini-titanium-140-chromium-vulnerabilities-fairwind-beacon-dec-17/)
- [Trending Topics: Google Keeps Its Gemini Titanium Hacking Model Under Lock and Key](https://www.trendingtopics.eu/gemini-titanium-google-cyber-model/)
- [Unite.AI: Google Restricts Gemini Titanium Access to Vetted Cyber Defenders](https://www.unite.ai/google-restricts-gemini-titanium-access-to-vetted-cyber-defenders/)
- [TokenPost: Google Says Gemini Titanium Found More Than 100 Zero-Day Flaws](https://www.tokenpost.com/news/technology/76876)
- [Hacker News discussion](https://news.ycombinator.com/item?id=50921547)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
