---
title: "Julia CI Breach: 4 AWS Keys Stolen Through One Reused Key"
short_title: "Julia CI Breach"
description: "The Julia CI breach: an AI-assisted attacker took 4 AWS keys and 2 live PyPI tokens because a key leaked in May was reused. What was hit and what to check."
date: 2026-12-17
order: 469
image: /assets/images/experimental/julia-ci-breach-aws-keys-pypi-tokens.png
image_alt: "Julia CI breach in December 2026: stolen AWS keys and PyPI tokens from a reused sealing key"
tags: [Julia CI breach, supply chain security, CI/CD secrets, AWS Bedrock, LLMjacking, PyPI tokens, GitHub Actions]
tldr:
  - "On 16 December 2026 (UTC) the Julia project disclosed that an attacker it believes was AI-assisted obtained live CI secrets: 4 AWS IAM access keys, 2 PyPI publishing tokens, an SSH deploy key, a Cloudflare R2 key and a package server hashing key."
  - "The root cause was key reuse: the sealing key for Julia's old base CI, already exposed in a May 2026 incident, had also been used to seal ecosystem package secrets and then leaked again in a SciML benchmarks repository."
  - "Julia's maintainers found no tampered artifacts and no malicious PyPI releases, but cannot rule out that 30 days of package server access logs (IP addresses and usage statistics) were copied."
  - "The attacker's apparent goal was running AI inference on AWS Bedrock. Revoked signing credentials mean older Julia builds may fail signature checks; the fix is updating to 1.13.5 or 1.10.14."
faq:
  - q: "What happened in the Julia CI breach?"
    a: "An attacker obtained live secrets from continuous integration systems in the Julia ecosystem, including 4 AWS access keys and 2 PyPI tokens. The Julia project disclosed it on its Discourse forum on 16 December 2026 (UTC) and says the access has been mitigated and all secrets revoked."
  - q: "Do Julia users need to do anything after the CI breach?"
    a: "The advisory says no user action is required. Because an old GPG key and an Apple code signing certificate were revoked, older Julia versions may fail signature checks, so the maintainers recommend updating to the latest supported point releases, 1.13.5 or 1.10.14."
  - q: "Were any Julia packages or binaries tampered with?"
    a: "Julia's maintainers found no evidence of tampering. They compared the Cloudflare R2 store with the upstream S3 store and found no differences, and Julia checks every downloaded artifact against a tree hash before extracting it."
  - q: "Were the stolen PyPI tokens used to publish malicious packages?"
    a: "No, according to the maintainers. The tokens covered the enzyme-ad and enzyme-jax PyPI projects, logs show they were never used, and a package maintainer added that PyPI's security logs show no suspicious activity."
  - q: "Was the Julia attacker using AI?"
    a: "The Julia team says the attacker appears to be AI-assisted, because its GitHub Actions scripts match an earlier, unsuccessful AI-assisted campaign against Julia's hosted CI. That is the maintainers' assessment; they have not published technical proof beyond it."
  - q: "What is LLMjacking?"
    a: "LLMjacking is the theft of cloud credentials to run large language models at the victim's expense. Sysdig named it in May 2024. Julia's maintainers say this attacker's apparent end goal was AI inference on AWS Bedrock."
  - q: "Is this the same as the June 2026 Julia CI incident?"
    a: "No. In June 2026 Julia halted all CI after security researchers found an arbitrary code execution issue in May. The December breach is a second incident by a different, apparently malicious actor, made possible because a key exposed in May had been reused elsewhere."
  - q: "Was Julia base CI hacked again?"
    a: "No, according to a clarification posted on 17 December 2026. The new base CI system built after May held up, though the attacker probed it. The stolen secrets belonged to CI for ecosystem packages that had copied the old design, including long-lived secrets."
---

A security team at a vector-search company noticed something odd in mid-December: an AWS identity belonging to the Julia programming language was trying to get into its systems. Pulling that thread showed that an attacker had collected live cloud keys, publishing tokens and a deploy key from Julia's build infrastructure, all because one key that leaked in May had quietly been reused.

In short: the Julia CI breach is a CI/CD secrets compromise in which an attacker, described by Julia's maintainers as an apparently AI-assisted malicious actor, obtained 4 AWS IAM access keys, 2 PyPI publishing tokens and three other secrets from continuous integration systems in the Julia ecosystem. It was first disclosed by Julia maintainer Keno in a security advisory on the Julia Discourse forum, posted at 02:15 UTC on 16 December 2026 (the evening of 15 December in the US), and reported by The Hacker News later that day. No tampered package or binary has been found, and the maintainers say users do not need to act.

This article covers what was stolen, how one reused key undid a fix from June, what the attacker tried to do with the keys, how it compares with other recent CI attacks, and what maintainers of any open-source project should check today.

* TOC
{:toc}

## What is the Julia CI breach?

The Julia CI breach is the second compromise of Julia's build secrets in 2026. Continuous integration (CI) is the automated system that builds, tests and publishes software every time code changes, and it holds the credentials needed to upload artifacts and publish packages. Whoever can read those credentials can act as the project.

Julia is an open-source language for scientific and numerical computing. The Hacker News notes the project says it has been downloaded more than 100 million times, which is why anything touching its build and distribution chain gets attention.

### Who found it?

The alert came from outside. According to the advisory, turbopuffer's security team reported that an IAM user tied to Julia's AWS account had attempted to access turbopuffer's systems. An IAM user is a named identity in Amazon Web Services with its own long-lived access keys.

That user was not one of the identities Julia's CI uses routinely; it existed only for testing CI scripts. Investigating it, the team found a repository containing an accidentally committed copy of the key that seals that repository's CI secrets.

## How did the attacker get the keys?

The short answer is key reuse. Julia's CI stores secrets in encrypted form inside repositories, sealed with a per-repository key, using a system the advisory calls "cryptic". Anyone holding the sealing key can decrypt the secrets.

### The May key that never went away

In May 2026, security researchers found an arbitrary code execution issue that exposed the sealing key for Julia's base CI. That led to the June shutdown, when all CI services on JuliaLang and JuliaPackaging were halted on 11 June. By 3 July the maintainers said all signing secrets had been rotated.

While scanning for further leaks in December, the team discovered that the same base CI sealing key had also been reused to seal secrets for the wider Julia ecosystem, along with some AWS credentials, and had leaked again in the output of the SciML benchmarks repository. The advisory admits the team had been under the mistaken impression that the keys were separate.

<figure>
  <img src="/assets/images/experimental/julia-ci-breach-aws-keys-pypi-tokens-attack-chain.svg" alt="Seven-step diagram of the Julia CI breach from leaked sealing key to revocation of all secrets." width="1200" height="675" loading="lazy">
  <figcaption>One sealing key, exposed in May and reused for ecosystem secrets, unlocked everything that followed. Data: Julia security advisory.</figcaption>
</figure>

### Base CI or ecosystem CI?

Early social media coverage said Julia's main CI had been hacked again. Keno posted a clarification on 17 December: the new base CI system put in place after May worked properly as far as the team knows, even though the attacker probed it. The stolen secrets belonged to CI for various ecosystem packages that had copied the old design, long-lived secrets included.

That distinction matters for users. The core Julia build pipeline was not shown to be compromised. The weakness sat in downstream projects that inherited an old pattern.

## What was stolen in the Julia CI breach?

The advisory lists the live secrets the attacker obtained, all since revoked. The attacker also obtained several secrets that had already been revoked, and tried a JuliaHub token that had already expired.

| Secret | What it could do | What the logs show |
|---|---|---|
| 4 AWS IAM access keys | Mostly scoped to test S3 buckets; one could read raw package server logs, one could reach docs.sciml.ai | 154 to 205 attempted API calls per key; nearly all failed |
| 2 PyPI publishing tokens | Publish releases of enzyme-ad and enzyme-jax | Never used |
| 1 SSH deploy key | Write to the SciMLBenchmarksOutput repository | Used to push GitHub Actions branches; Codecov upload token exfiltrated |
| 1 Cloudflare R2 access key | In theory, overwrite artifacts served by package servers | Unknown if tried; no object differences found |
| Package server HLL key | Confirm whether an IP address matches a stored hash | Exposure still being assessed |

<figure>
  <img src="/assets/images/experimental/julia-ci-breach-aws-keys-pypi-tokens-secrets.svg" alt="Bar chart of live secrets stolen, led by four AWS IAM access keys and two PyPI tokens." width="1200" height="675" loading="lazy">
  <figcaption>Nine live secrets in five categories; every one has now been revoked. Data: Julia security advisory.</figcaption>
</figure>

### Why the PyPI tokens did not turn into a supply chain attack

PyPI is the Python Package Index, and a publishing token lets its holder upload a new release under a project's name. The two tokens were live for enzyme-ad and enzyme-jax. Julia contributor giordano wrote on the forum that the project had stopped using the long-lived token a few months earlier and that PyPI's security logs show no suspicious activity.

### The one open question: package server logs

One AWS key had access to the raw storage of Julia's package server logs. The team thinks theft is unlikely but says its logging cannot rule it out. Per Julia's privacy policy, those logs hold request IP addresses and statistics from the past 30 days, and no other user data.

The HLL key is related. It hashes IP addresses in those logs and can confirm a guess (this IP matches that hash) but cannot reverse a hash. The team had not decided how to handle it as of the advisory.

<figure>
  <img src="/assets/images/experimental/julia-ci-breach-aws-keys-pypi-tokens-stats.svg" alt="Four headline figures: 4 AWS keys, 2 PyPI tokens, up to 205 API calls per key, 0 tampered artifacts." width="1200" height="675" loading="lazy">
  <figcaption>Narrow IAM scoping turned hundreds of attacker API calls into failures. Data: Julia security advisory.</figcaption>
</figure>

## What did the attacker want?

According to the advisory, the attacker's apparent goal was to escalate access laterally, with the final objective of running AI inference on AWS Bedrock, Amazon's managed service for large language models. Most of the 154 to 205 API calls per AWS key were attempts to gather more data or invoke Bedrock.

### What is LLMjacking?

This pattern has a name. LLMjacking is the use of stolen cloud credentials to run large language models on someone else's bill. Sysdig's Threat Research Team coined the term in May 2024, and estimated that an undetected attack of that kind could cost a victim more than $46,000 a day in model usage. Julia's narrow permissions meant the Bedrock calls failed, so there was no such bill here.

### How it tried to climb

With the SciMLBenchmarksOutput deploy key, the attacker created several GitHub branches containing GitHub Actions scripts and tried to escalate privileges. GitHub Actions runs workflow files from a repository on GitHub's build machines, so a pushed workflow can often read that repository's CI secrets. Julia believes the escalation failed, apart from the theft of the repository's Codecov upload token, which shows no sign of misuse.

The attacker connected from rotating IP addresses that, according to the advisory, appear to come from compromised residential routers. That makes IP blocking almost useless.

## Was the attacker using AI?

The Julia team says yes, as an assessment rather than a proven fact. The GitHub Actions scripts match, in structure and behaviour, an earlier and unsuccessful AI-assisted campaign to escalate privileges on Julia's hosted CI. The team believes it is the same actor, or at least a shared toolset.

The advisory does not publish the scripts' contents or explain what marked the earlier campaign as AI-assisted. The pushed branches are visible in the SciMLBenchmarksOutput repository's GitHub activity log, which the advisory links.

### AI on the defending side too

The advisory says the primary investigation was performed by Claude Mythos 5.2, which mapped the full extent of the compromised credentials, while human members of the Julia and JuliaHub security teams revoked keys and contacted affected projects. Keno also notes that model safeguards slowed the investigation at a few points, and that the team could not have responded so quickly without AI help. For a closer look at AI in a different intrusion, see our breakdown of the [Justice Department hack where exposed AI logs gave the attacker away](/experimental/justice-department-hack-emergency-alert-system-nemesiis/).

## Who is affected and how to check exposure

Most Julia users are not directly affected. The practical effects are:

- **Old Julia binaries may fail signature checks.** The project revoked a GPG key and asked Apple to revoke a code signing certificate carried over from base CI. Some operating systems may refuse to launch older versions, depending on settings. The Hacker News reports the current supported releases are 1.13.5 and 1.10.14, signed with unaffected keys.
- **Users of enzyme-ad or enzyme-jax** can check that installed versions match releases published before the breach. No malicious release has been reported.
- **Anyone who downloaded Julia packages recently** may have had their IP address in the 30-day package server logs that may have been read.
- **Maintainers of Julia ecosystem packages** whose CI copied the old secret-sealing design should assume their sealed secrets were readable and rotate them.

<figure>
  <img src="/assets/images/experimental/julia-ci-breach-aws-keys-pypi-tokens-timeline.svg" alt="Timeline of two Julia CI compromises in 2026, from the May discovery to the December clarification." width="1200" height="675" loading="lazy">
  <figcaption>Seven months separate the first exposure of the key from its second leak. Data: Julia Discourse, The Hacker News.</figcaption>
</figure>

## How to detect a similar CI secrets compromise

The advisory does not publish ATT&CK mappings or a list of indicators beyond the linked repository activity. Our mapping of the behaviour it describes is T1552 (Unsecured Credentials) for the leaked sealing key, T1078.004 (Valid Accounts: Cloud Accounts) for the use of stolen IAM keys and T1496 (Resource Hijacking) for the Bedrock goal.

### Log sources that caught or would have caught it

- **AWS CloudTrail.** Julia counted attempted calls per key here. Alert on any CI identity calling `bedrock:InvokeModel`, identity lookups such as `sts:GetCallerIdentity` from new IP ranges, or session token requests from keys that should only write to S3.
- **Partner notices.** The breach surfaced because another company saw a Julia identity knocking. Make sure the security contact in your cloud and SaaS accounts reaches a person.
- **GitHub audit and activity logs.** Look for branches containing new workflow files pushed with deploy keys, which GitHub attributes to the person who created the key, not the attacker.
- **Secret scanning of build output.** Julia's key leaked in benchmark output, not source code. Scan CI logs and published artifacts, not only commits.

## What should defenders do?

Ranked by impact, based on the advisory's own hardening recommendations and what failed here:

1. **Never reuse a sealing or signing key across systems.** A rotated key is only retired if every copy is gone. Inventory where each key was ever used.
2. **Replace long-lived tokens with OIDC workload federation.** OpenID Connect federation lets CI request short-lived credentials per job, so there is nothing durable to steal. PyPI's Trusted Publishing is one example.
3. **Scope every IAM identity narrowly.** This is what saved Julia: almost every attacker call failed for lack of permission. Deny Bedrock and other expensive services to CI identities explicitly.
4. **Revoke even "low risk" credentials after an incident.** Julia left a GPG key and an Apple certificate live after May because the finder was a cooperating researcher. Plan for the next finder not being friendly.
5. **Log enough to answer "was it read?".** Julia's logging settings could not prove the package server logs were untouched.
6. **Prefer a revocation path that does not need the original key.** The advisory asks vendors for public revocation endpoints and revocation-only credentials.

## How does it compare with other CI attacks?

Julia is the third major CI secrets story on this site in a week. The [Redis GitHub hack](/experimental/redis-github-hack-ci-signing-key/) used hijacked engineer accounts to push secret-dumping workflows, and the [pyxcp supply chain attack](/experimental/pyxcp-supply-chain-attack-pypi-credential-stealer/) shipped a stealer through a validly attested PyPI release.

| Incident | Disclosed | Entry point | Secrets at risk | Malicious release? |
|---|---|---|---|---|
| Julia CI breach | 16 Dec 2026 | Reused sealing key leaked in benchmark output | 4 AWS, 2 PyPI, deploy, R2, HLL keys | None found |
| Julia CI (first) | 11 Jun 2026 | Code execution found by researchers | Base CI sealing key | None reported |
| Redis GitHub hack | 16 Dec 2026 | Two compromised engineer accounts | CI secrets incl. APT signing area | None found as of 16 Dec |
| pyxcp | 9 Dec 2026 | Hijacked maintainer account | Victims' credentials | Yes, 0.31.1 and 0.31.2 |
| GhostAction | 5 Sep 2025 | 327 compromised GitHub users | 3,325 secrets across 817 repos | 24 packages at risk |

The common thread is that CI holds standing credentials worth more than the code. What sets Julia apart is that nothing new was hacked in December: an old exposure was simply used again.

## What is still unknown

- **When the malicious access started.** The advisory does not say.
- **Whether package server logs were copied.** Logging cannot settle it.
- **Who the attacker is.** No name, no claimed group, and the AI-assisted label is the team's judgment.
- **What the HLL key decision will be.** Still under assessment at publication.
- **How many ecosystem repositories copied the old design.** Keno said "various ecosystem packages" without a count.

## The bottom line

The Julia CI breach did not need a new vulnerability, only a key that had been exposed in May and reused elsewhere. Tight IAM scoping turned stolen AWS keys into hundreds of failed calls, and no tampered release has been found. If your project rotated keys after an incident, check that the old key was not also sealing something else.

## Sources

- Julia Discourse (Keno), [Security Advisory [No user action required]: Wide-scale compromise of CI secrets](https://discourse.julialang.org/t/security-advisory-no-user-action-required-wide-scale-compromise-of-ci-secrets/143871), 16 December 2026 UTC, with follow-ups on 16 and 17 December
- Julia Discourse, [PSA: All CI services temporarily halted](https://discourse.julialang.org/t/psa-all-ci-services-temporarily-halted/137559), 11 June to 3 July 2026
- The Hacker News (Swati Khandelwal), [Hackers Breach Julia Programming Language CI Systems, Steal AWS Keys and PyPI Tokens](https://thehackernews.com/2026/12/hackers-breach-julia-programming.html), 16 December 2026
- Sysdig (Alessandro Brucato), [LLMjacking: Stolen Cloud Credentials Used in New AI Attack](https://www.sysdig.com/blog/llmjacking-stolen-cloud-credentials-used-in-new-ai-attack), 6 May 2024
- GitGuardian (Gaetan Ferry, Guillaume Valadon), [The GhostAction Campaign: 3,325 Secrets Stolen Through Compromised GitHub Workflows](https://blog.gitguardian.com/ghostaction-campaign-3-325-secrets-stolen/), 5 September 2025

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
