---
title: "Vidoc OpenAI Codex Hack: 4 Researchers, 1 AI, 3 Weeks"
short_title: "Vidoc OpenAI Codex"
description: "Vidoc says its free AI security model helped 4 researchers get developer access to OpenAI's Codex build system in days. What is claimed, what is proven."
date: 2026-12-01
order: 214
image: /assets/images/experimental/vidoc-openai-codex-ai-security-model.png
image_alt: "Vidoc OpenAI Codex claim: an AI security model and four researchers reaching a private build system"
tags: [Vidoc Security, OpenAI Codex, AI security models, vulnerability research, CI/CD security, offensive AI]
tldr:
  - "Vidoc Security Lab says four of its researchers, working with its own AI model vidoc-1, got developer-level access to OpenAI's private Codex build workspace within a couple of days. The claim is Vidoc's own; no OpenAI statement was found."
  - "Over three weeks the same run reportedly covered about 15 million lines of code and produced more than 60 high and critical findings across OpenAI, the Anthropic ecosystem and eight open-source projects."
  - "Vidoc says it stopped once access was proven, without touching secrets, running jobs or pulling data, and that the entry point is fixed. It has not published the technical route or any CVE."
  - "The real argument of the post is about access: Vidoc says a specialised open-weights model can do frontier security work without the approval programmes OpenAI and Anthropic run for their most cyber-capable models."
faq:
  - q: "Did Vidoc really hack OpenAI's Codex build system?"
    a: "Vidoc says its researchers gained developer-level access to OpenAI's private Codex build workspace and then stopped. As of 1 December 2026 the claim rests on Vidoc's own blog post; no OpenAI statement or independent confirmation was found."
  - q: "What is vidoc-1?"
    a: "vidoc-1 is Vidoc Security Lab's security-focused AI model, offered free by invitation with 50 million tokens per account. Vidoc says it is built on an open-weights Chinese base model and trained on decisions recorded from experienced human hackers."
  - q: "Was any OpenAI customer data exposed in the Vidoc research?"
    a: "Vidoc says it did not touch secrets, run jobs or pull data from the build workspace. No source reports customer data exposure, and OpenAI has not commented publicly in the sources reviewed."
  - q: "How many vulnerabilities did Vidoc find?"
    a: "Vidoc reports more than 60 high and critical findings, including 16 in OpenAI products and acquisitions, 7 in the Anthropic ecosystem and 44 across eight open-source projects such as Traefik, ZITADEL and authentik."
  - q: "Is the Vidoc finding related to the Codex sandbox escapes Heapjack and Overpatch?"
    a: "No. Heapjack and Overpatch were sandbox escapes in the Codex desktop app and CLI, reported by Oren Yomtov of Accomplish AI in August 2026 and fixed that month. Vidoc's claim concerns OpenAI's internal build workspace."
  - q: "What is OpenAI's Trusted Access for Cyber?"
    a: "It is an identity-based programme OpenAI announced on 5 February 2026 that gives verified defenders access to its most cyber-capable models, with an invite-only tier for more permissive models and 10 million dollars in API credits for grants."
  - q: "Should I patch anything because of the Vidoc research?"
    a: "Not yet for the OpenAI findings, which have no public advisories. If you run Argo, Atlantis, authentik, Dex, NetBird, Sourcegraph, Traefik or ZITADEL, watch those projects' security advisories, because Vidoc says 44 fixes are being coordinated with maintainers."
---

A four-person team says it got developer access to OpenAI's internal Codex build system within a couple of days, using an AI model anyone could request for free. The team is Vidoc Security Lab, and the same three-week run reportedly produced more than 60 high and critical findings across OpenAI, the Anthropic ecosystem and eight popular open-source projects.

The short answer: Vidoc says its researchers, guided by its own security model vidoc-1, reached a private OpenAI build workspace, stopped once access was proven, and saw the entry point fixed. That is a vendor claim. Vidoc has not published how it got in, and no OpenAI statement was found when this was written. What can be checked is the shape of the work, the numbers Vidoc gives, and what this kind of AI-assisted research means for anyone who runs a build pipeline.

* TOC
{:toc}

## What is the Vidoc OpenAI Codex claim?

On 27 November 2026 Vidoc Security Lab published a post by Dawid Moczadło, Grzegorz Niedziela and Klaudia Kloc titled "You don't need trusted access for frontier AI security research". Its headline result is that, within a couple of days of starting, the team broke into OpenAI's internal Codex build system. Moczadło, Vidoc's co-founder and CTO, promoted the post on X on 1 December, according to a wpnews report of the same day.

Codex is OpenAI's coding agent, available as a desktop app, a command-line tool and a cloud service. A build system is the infrastructure that compiles, tests and packages software before it ships. Access to a build workspace matters because whoever can change what a build produces can, in principle, change what users install.

Vidoc's own summary table describes the result as developer access to OpenAI's private build workspace, plus a 30-report review of the platform. It rates the issue critical or high and lists its status as entry point fixed, with 50 patches delivered.

### What Vidoc says it did not do

The post is explicit that the team stopped once access was proven, without touching secrets, running jobs or pulling data. That is the standard line for responsible research on live production systems: prove the door opens, then stop. wpnews repeats the same limits.

### What has not been published

Vidoc has not named the vulnerability classes, the specific systems involved or the technical route into the workspace. There is no CVE, no OpenAI advisory and no disclosure timeline in the post. Vidoc says technical write-ups will follow as fixes ship.

## Who is Vidoc Security Lab, and what is vidoc-1?

Vidoc Security Lab is a security company that sells AI-assisted security testing. Its homepage links HackerOne profiles for its founders, who come from the bug bounty world. The OpenAI research doubles as the launch story for its model.

vidoc-1 is Vidoc's security-focused language model. According to its product page it is free, available by invitation only, with 50 million tokens per account; new sign-ups are closed. It accepts requests in OpenAI and Anthropic API formats, has a 262,144-token context window, and stores requests and responses for security and compliance purposes.

### Which base model is it built on?

Vidoc's materials are not consistent here. The blog post says the model sits on top of an open-weights Chinese base model. The product page names DeepSeek-V4.1-Flash-1017 as the base, while a benchmark chart on the same page labels GLM-5.3 as the model vidoc-1 runs. A base model is the general-purpose model a company starts from before specialising it; which one it is affects licensing, data handling and how far the reported results transfer.

### How was it trained?

Vidoc says each time a researcher redirected the model, dropped a lead or reopened one, the decision and its reason were recorded as a training example. The post argues that this kind of judgement cannot be scraped from public vulnerability reports, and that it is what makes a small specialised model useful. No parameter count, licence or independent evaluation of vidoc-1 is published.

## How did four researchers cover 15 million lines of code?

Vidoc says the run covered roughly 15 million lines of code across about 40 repositories, plus desktop and mobile clients, more than 45,000 hostnames and about 310 SaaS tenants. Targets spanned two AI ecosystems, including 38 acquisitions, and eight core open-source projects.

<figure>
  <img src="/assets/images/experimental/vidoc-openai-codex-ai-security-model-scale.svg" alt="Four headline figures from Vidoc's three-week research run, including 15 million lines of code" width="1200" height="675" loading="lazy">
  <figcaption>The scale Vidoc reports is the point of its argument: far more code than four people could read alone. Data: Vidoc Security Lab (self-reported).</figcaption>
</figure>

### The division of labour

According to the post, the model did the bulk of the reading: exploring codebases, generating leads and triaging them. The researchers set up environments, steered difficult investigations, verified real impact and decided where to stop. Vidoc says the model ruled many of its own leads out, and humans checked the rest.

<figure>
  <img src="/assets/images/experimental/vidoc-openai-codex-ai-security-model-workflow.svg" alt="Six-stage workflow showing the model mapping and triaging leads before researchers verify and report" width="1200" height="675" loading="lazy">
  <figcaption>In Vidoc's account the model handles recon and triage, while people verify impact and decide when to stop. Data: Vidoc Security Lab blog.</figcaption>
</figure>

Vidoc's core claim is that reconnaissance, not exploitation, is the time sink in security research. Reconnaissance means mapping what exists and where the attack surface is. By the post's own arithmetic, reading 15 million lines at 500 lines an hour would take about 15 researcher-years.

### Where the compute went

The model read 28.9 billion tokens and wrote 293.3 million, a ratio of about 100 to 1. Roughly 14.95 billion of the input tokens were served from cache. Vidoc concludes that the price of input, and how much of it can be cached, matters far more than the price of output. No dollar cost is given.

This matches what other AI security work on this site has shown: most of an agent's effort is reading, not writing exploits. The [AI vs human pentesters study](/experimental/ai-vs-human-pentesters-netspi-synack-study/) found the same gap between broad coverage and verified impact.

## What did Vidoc find besides the Codex build system?

The Codex build workspace is one row of five in Vidoc's findings table. The others are wider and, for most defenders, more relevant.

| Target | What Vidoc reports | Severity | Status (per Vidoc) |
|---|---|---|---|
| OpenAI internal Codex build system | Developer access to a private build workspace; 30-report platform review | Critical / High | Entry point fixed; 50 patches delivered |
| TBPN (owned by OpenAI) | Master messaging-account credential exposed without authentication | Critical | Fixed, confirmed on retest |
| OpenAI products and acquisitions | 16 issues, including a private deck rewrite in NextSlide and command execution in Prism | Critical / High | Reported |
| Anthropic ecosystem | 7 issues, including account takeover and cross-tenant workspace access at a partner | High | Reported |
| Argo, Atlantis, authentik, Dex, NetBird, Sourcegraph, Traefik, ZITADEL | 44 vulnerabilities | Critical / High | Coordinating with maintainers |

<figure>
  <img src="/assets/images/experimental/vidoc-openai-codex-ai-security-model-findings.svg" alt="Bar chart of Vidoc's reported findings, led by 44 in eight open-source projects" width="1200" height="675" loading="lazy">
  <figcaption>Most of the reported findings sit in open-source infrastructure projects, not in OpenAI itself. Data: Vidoc Security Lab (self-reported, unverified).</figcaption>
</figure>

### Why the open-source row matters most

The eight projects are infrastructure components: Argo for Kubernetes delivery, Atlantis for Terraform automation, authentik, Dex and ZITADEL for identity, NetBird for networking, Sourcegraph for code search and Traefik as a reverse proxy. Many organisations run several of them. If Vidoc's 44 findings are confirmed, the advisories will matter to far more people than the OpenAI story.

## Why does "trusted access" matter here?

The title of Vidoc's post is an argument against gatekeeping. Frontier AI labs restrict their most cyber-capable models to vetted users. OpenAI announced Trusted Access for Cyber on 5 February 2026: an identity-based pilot tied to GPT-5.3-Codex, with identity checks for individuals, team access through OpenAI for enterprises, an invite-only tier for more permissive models, and 10 million dollars in API credits through its grant programme. OpenAI says misuse such as data exfiltration and malware deployment stays blocked, and automated classifiers still run.

Vidoc names this programme and Anthropic's Cyber Verification Program as the gates it set out to avoid. The post also says standard-tier safeguards interrupted its work, showing a flagged message from Claude Opus 5.5 and saying the team switched to Opus 4.8. That is Vidoc's description of its experience, not a statement from either lab.

### The uncomfortable implication

Vidoc says attackers can fine-tune open-weights base models just as easily, and argues defenders should build such models openly. If a specialised open-weights model can do this work, access programmes slow down only the people who follow them. CISA made a related point in its [alert on agentic offensive frameworks](/experimental/agentic-offensive-frameworks-cisa-alert/): the tools do not change attacker tactics, but they change speed and scale.

## How does this compare with earlier AI-found bugs?

Vidoc's run is not the first time an AI system has been credited with serious findings, and it is not the first Codex security story of 2026.

<figure>
  <img src="/assets/images/experimental/vidoc-openai-codex-ai-security-model-timeline.svg" alt="Timeline of 2026 Codex security events from Trusted Access launch to Vidoc's announcement" width="1200" height="675" loading="lazy">
  <figcaption>The Vidoc claim lands after a year of Codex security news, but concerns a different part of OpenAI's estate. Data: OpenAI, BleepingComputer, Vidoc, wpnews.</figcaption>
</figure>

| Case | Who | What was reached | Evidence published | Independent confirmation |
|---|---|---|---|---|
| Vidoc run (Nov 2026) | 4 researchers plus vidoc-1 | OpenAI Codex build workspace; 60+ findings | Summary table only | None found |
| Heapjack and Overpatch (Aug 2026) | Oren Yomtov, Accomplish AI | Codex desktop and CLI sandbox escapes | Technical write-up, fixed versions | OpenAI statement to BleepingComputer |
| [Cairn zero-day](/experimental/cairn-ai-agents-found-a-zero-day/) (Nov 2026) | Threat actor's AI agents | A previously unknown vulnerability | Vendor threat report | See linked article |
| [OpenAI Daybreak](/experimental/openai-daybreak-red-team-ai-pentesting/) | OpenAI | Red-team AI service | Vendor launch material | See linked article |

### The Codex sandbox escapes

BleepingComputer reported on 20 September 2026 that Oren Yomtov of Accomplish AI found two Codex sandbox escapes. Heapjack abused the way the desktop app's Node.js component mixed trusted and untrusted code in one process. Overpatch abused overly broad write permissions in the open-source CLI's patch tool. Both were reported to OpenAI on 12 August and fixed within eight days; the fixed versions are Codex Desktop build 26.818.21641 and Codex CLI 0.149.0. OpenAI confirmed it addressed both issues in August.

That case is the useful contrast: specific bugs, named versions and a vendor statement. Vidoc's claim may be just as real, but today it cannot be checked the same way.

## Who is affected, and how do you check your exposure?

Most readers are not OpenAI. The practical exposure comes from three places.

1. **Codex users.** Nothing in Vidoc's post says a shipped Codex build was altered, and Vidoc says it ran no jobs. There is no action to take for this claim beyond normal updating. For the separate sandbox escapes, confirm you run at least Codex Desktop 26.818.21641 and Codex CLI 0.149.0.
2. **Users of the eight open-source projects.** Inventory where you run Argo, Atlantis, authentik, Dex, NetBird, Sourcegraph, Traefik and ZITADEL, and subscribe to their GitHub security advisories.
3. **Anyone with a build pipeline.** The broader lesson is that AI-assisted reconnaissance makes large estates, especially acquisitions and forgotten tenants, cheap to search. If four people can map 45,000 hostnames, so can an attacker.

## How do you detect an intrusion into a build system?

Vidoc publishes no indicators and no MITRE ATT&CK mapping, so there is nothing campaign-specific to hunt for. The general signals for unauthorised build-system access are well known, and they are what would catch both a researcher and a criminal.

### Log sources to watch

- **CI/CD audit logs** (GitHub, GitLab, Buildkite, Jenkins and similar): new members, role changes, new runners and new deploy keys.
- **Identity provider logs**: sign-ins to build platforms from new devices, locations or service accounts, and OAuth or OIDC token grants.
- **Build workspace activity**: who viewed secrets, triggered jobs or edited pipeline definitions, and from where.
- **Acquired and peripheral SaaS tenants**: the TBPN finding shows that credentials in a smaller subsidiary can be a route in.

### ATT&CK techniques worth mapping

These are this article's general mapping for build-system intrusions, not techniques Vidoc published: T1078 (Valid Accounts), T1199 (Trusted Relationship), T1552 (Unsecured Credentials) and T1195.002 (Compromise Software Supply Chain). For a real-world example of this chain, see the [SAP Project Granite breach via stolen GitHub tokens](/experimental/sap-project-granite-github-token-breach/).

## What should defenders do now?

1. **Inventory the build estate.** List every CI/CD system, runner, build workspace and the identities that can reach them, including those inherited from acquisitions.
2. **Remove standing developer access.** Use short-lived, just-in-time access to build workspaces and require phishing-resistant MFA.
3. **Hunt for exposed credentials in subsidiaries.** Scan acquired companies' repositories and messaging tools for live secrets; one such credential was a critical finding here.
4. **Separate build from release.** Require signed, reproducible builds and a second approval before anything built is published.
5. **Track the open-source advisories.** Patch the eight named projects as their advisories appear.
6. **Test with AI-assisted recon yourself.** Run your own coverage-focused review of large or old code bases before someone else does, with humans verifying every finding.

## Is this a breakthrough? The limits

It is a strong claim with thin public evidence. Every figure here, from the 15 million lines to the 60+ findings, comes from Vidoc, a company selling the model and services that produced them.

- **No technical detail.** The route into the Codex workspace is undisclosed, so its depth cannot be judged. Developer-level access can mean many things.
- **No vendor confirmation.** No OpenAI or Anthropic statement appears in the sources reviewed.
- **Counting is generous.** The 60+ total mixes very different targets, and the 50 patches for the build system are not described.
- **The model is unclear.** Vidoc's own pages disagree on the base model, and no independent evaluation exists.
- **Humans were essential.** Four experienced bug hunters set up environments, steered investigations and verified every result. This is AI-assisted research, not an autonomous AI hacking OpenAI.

## Open questions

- What was the entry point into the Codex build workspace, and how long was it exposed?
- Will OpenAI confirm the finding, its severity and its fix date?
- Which Anthropic partner had the cross-tenant issue, and has it been fixed?
- When will the 44 open-source advisories and CVEs appear?
- Which base model does vidoc-1 actually use, and under which licence?
- How many leads did the model produce for each verified finding?

## The bottom line

Vidoc says four researchers and a free specialised model reached OpenAI's internal Codex build system in days and found 60+ serious bugs in three weeks. Until OpenAI confirms it or the technical write-ups appear, treat it as a credible but unverified vendor claim. The lasting lesson does not depend on the details: AI-assisted reconnaissance makes sprawling estates cheap to search, so build systems and acquired tenants need tight access and close watching.

## Sources

- [Vidoc Security Lab: You don't need trusted access for frontier AI security research](https://blog.vidocsecurity.com/blog/you-dont-need-trusted-access-for-frontier-ai-security-research)
- [Vidoc Security Lab: vidoc-1 model page](https://model.vidocsecurity.com/)
- [Vidoc Security Lab homepage](https://vidocsecurity.com/)
- [wpnews: Vidoc says researchers used its AI model to access OpenAI's Codex build system](https://wpnews.pro/news/vidoc-says-researchers-used-its-ai-model-to-access-openai-s-codex-build-system)
- [OpenAI: Introducing Trusted Access for Cyber](https://openai.com/index/trusted-access-for-cyber/)
- [BleepingComputer: Researchers escape OpenAI Codex sandbox to run commands on host](https://www.bleepingcomputer.com/news/security/researchers-escape-openai-codex-sandbox-to-run-commands-on-host/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
