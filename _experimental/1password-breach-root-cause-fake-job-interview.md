---
title: "1Password Breach Root Cause: A Fake Coding Interview"
short_title: "1Password Root Cause"
description: "The 1Password breach began with a fake LinkedIn job offer and a rigged coding test on a personal PC. How one token led to production in 24 minutes."
date: 2026-12-18
order: 494
image: /assets/images/experimental/1password-breach-root-cause-fake-job-interview.png
image_alt: "Social card on the 1Password breach root cause: a fake coding interview that led to a stolen GitHub token"
tags: [1Password breach, social engineering, fake job interview, GitHub security, CI/CD security, incident response]
tldr:
  - "1Password published its root cause analysis on 17 December 2026: the November breach began when a fake recruiter on LinkedIn gave a developer a live coding challenge that contained the attacker's code."
  - "The developer ran it on a personal computer on 14 November. The attacker used an existing SSH connection to reach the developer's work Linux laptop and copied a GitHub CLI token that worked from any network."
  - "On 19 November the attacker poisoned a CI workflow, pushed a fake release tag and had code exporting two database tables live in production for 24 minutes before 1Password rolled it back."
  - "1Password says encrypted vaults were not taken. It is blocking remote sessions into corporate devices, retiring internal Linux laptops and reserving release tags for approved automation."
faq:
  - q: "How did the 1Password breach happen?"
    a: "According to 1Password, a fake recruiter on LinkedIn gave a developer a live coding challenge. The downloaded repository contained malicious code, which ran on the developer's personal computer on 14 November 2026. The attacker then pivoted over SSH to a work Linux laptop and stole a GitHub CLI token."
  - q: "Was the 1Password hack a fake job interview?"
    a: "Yes. 1Password's root cause analysis of 17 December 2026 says the first step was a 'recruiter' approach on LinkedIn about a backend role at a large European fintech company, followed by a coding challenge that carried the attacker's code."
  - q: "Were 1Password vaults stolen in the breach?"
    a: "No. 1Password says encrypted vaults were not taken and no vault data was accessed or downloaded. The attacker exported rows from a users table and a file references table in the US region, plus private source code."
  - q: "What customer data was taken in the 1Password breach?"
    a: "Names, email addresses, language, account and user identifiers, timestamps, status and permission fields, SRP verifiers and salts, public keys, the non-secret account key format, and a verification token used in some invitation and recovery emails. File references contained IDs only, no file names or contents."
  - q: "Do 1Password users need to change their password after the breach?"
    a: "1Password's guidance is that customers do not need to change anything in their account. It advises caution with unexpected invitation or recovery emails, texts or calls, and to enter the account password or Secret Key only in the official app or website."
  - q: "Who was behind the 1Password breach?"
    a: "1Password has not named an attacker. It says several aspects of the attack suggest it was AI-assisted, including tool user agents tied to the OpenCode AI coding agent. The Hacker News reports no group has been identified."
  - q: "How many 1Password customers were affected?"
    a: "1Password has not published a number. It says only US-region (1Password.com) data was affected, that not all user records were downloaded, and that it finished notifying all affected customers on 1 December 2026."
  - q: "Who investigated the 1Password breach?"
    a: "1Password ran its own investigation and engaged CrowdStrike to validate its investigation, containment and remediation. Both 1Password posts say CrowdStrike's work is ongoing and has found no evidence contradicting the conclusions."
---

The 1Password breach that exposed customer account data in November did not start with a zero-day. It started with a job offer. A "recruiter" contacted a 1Password developer on LinkedIn, set a live coding challenge, and the repository the developer downloaded carried the attacker's code.

In short: the 1Password breach root cause, published by 1Password on 17 December 2026, was a fake job interview that led to a stolen GitHub token, a poisoned CI pipeline and a rogue production release that exported two database tables. The breach itself was first disclosed on 25 November 2026; this article covers the new root cause and technical analysis, which The Hacker News reported on 18 December.

* TOC
{:toc}

## What is new in the 1Password breach?

1Password, the password manager made by AgileBits, published two posts on 17 December 2026: a root cause and remediation summary and a much longer technical analysis. Together they answer the question its first notice left open: how the attacker got an employee's GitHub access in the first place.

Our earlier article on the [1Password breach and the stolen GitHub token](/experimental/1password-breach-stolen-github-token/) covered the 25 November disclosure. That notice said an attacker took over an employee's corporate GitHub account, pushed malicious code to backend services and downloaded administrative data. It did not say how the account was taken.

The new posts add four things:

- **The entry point:** a social engineering lure dressed as a coding test.
- **The pivot:** a remote session from a personal computer into a corporate Linux laptop.
- **The pipeline abuse:** a workflow rewritten to print secrets and a fake release tag that the deployment system trusted.
- **The gaps:** five specific control failures that 1Password names and says it has closed.

The discussion has been loud. The technical analysis reached 172 points and 147 comments on Hacker News within a day, and Google searches for "1password breach" spiked on 17 and 18 December.

## How did the fake job interview work?

1Password says that in early November 2026 a "recruiter" approached one of its developers on LinkedIn about a backend development role at a large European fintech company. The developer agreed to a live coding challenge.

On 14 November the developer downloaded a repository onto a personal computer and completed the challenge. That download also included the threat actor's malicious code. 1Password maps this stage to MITRE ATT&CK T1204.002, User Execution: Malicious File, meaning the victim ran the attacker's code themselves.

1Password does not name the malware or describe what the code did on the personal machine. Its indicator table lists no file hash for the lure.

<figure>
  <img src="/assets/images/experimental/1password-breach-root-cause-fake-job-interview-attack-chain.svg" alt="Eight-stage attack chain from a fake recruiter to a database export through the CDN" width="1200" height="675" loading="lazy">
  <figcaption>Every stage after the coding test reused something the company already trusted: an SSH session, a token, a workflow, a release tag. Data: 1Password technical analysis.</figcaption>
</figure>

### From a personal computer to a work laptop

The key step happened next. According to the technical analysis, the attacker used an established SSH connection to pivot from the personal computer to the developer's 1Password Linux device, which only had partial security tooling deployed.

SSH (Secure Shell) is the standard encrypted protocol for logging into and running commands on another machine. An open session is a ready-made bridge: whoever controls one end can often act on the other. 1Password's own gap analysis says its endpoint controls did not stop other devices from opening remote sessions on corporate laptops, which left a path from a personal device onto a corporate one.

### The token that worked anywhere

On the Linux laptop the attacker copied the developer's GitHub CLI OAuth token for 1Password's internal GitHub organization. An OAuth token is a credential that lets a tool act on a user's behalf without a password. The developer last used it legitimately on 16 November; the attacker first used it on 17 November from their own server.

1Password lists this as a separate gap: the token could be used on its own and worked from any network once copied.

## What happened inside 1Password's systems?

The technical analysis splits the intrusion into numbered stages, all times UTC.

<figure>
  <img src="/assets/images/experimental/1password-breach-root-cause-fake-job-interview-timeline.svg" alt="Timeline of the 1Password breach from the 14 November coding test to the 17 December root cause" width="1200" height="675" loading="lazy">
  <figcaption>Five days passed between the coding test and production access, and a month between production access and the root cause report. Data: 1Password.</figcaption>
</figure>

### Stage one: cloning the source code (17 November)

The stolen token was first used at 20:35 UTC on 17 November from 45.155.39.82, an address 1Password attributes to a commercial UK hosting provider. The attacker listed repositories at 20:42 and started cloning at 20:43. Private source code is listed among the data taken.

### Stage two: testing leaked AWS keys (19 November)

At 04:23 on 19 November the attacker tested an AWS access key that was hard-coded in one of the cloned repositories. It belonged to a different developer and could only list objects in one non-production bucket. 1Password says secret scanning had detected this key, but it was not rotated.

A second AWS key, found later in a workflow log, could assume one read-only role. 1Password's verdict on both: they gave the attacker no useful access.

### Stage three: poisoning the pipeline

From 12:31 the attacker ran broad reconnaissance through GitHub's REST API. At 13:40 they rewrote a deployment workflow to print the repository's secrets to the job log.

The method, at a conceptual level: create a new branch from main with an innocent-looking name, overwrite the workflow file on that branch, and trigger it. Branch protection covered only main and release branches, so the new branch had no review gate. The secrets were encoded before printing, so GitHub's automatic secret masking did not hide them. MITRE ATT&CK tracks this as T1677, Poisoned Pipeline Execution: running attacker code inside a trusted CI job to borrow its permissions.

### Stage four: the fake release

Thirteen seconds later, at 13:40:41, the attacker pushed a tag named `release/2026.11.19.dump-git` on a commit authored by "dump-bot". The tag matched the repository's release pattern, so the pipeline built and deployed it to production. The commit also stripped tests and other non-deploy steps from the release workflow.

The first release failed. 1Password says the attacker fixed it in about 30 seconds, and five pushes produced three deployments in 21 minutes. The first malicious deployment was live at 13:46:49.

### Stage five: exporting data through the CDN

The deployed code used the service's own production database credentials to read every row of two tables, `users` and `file_references`. It wrote the rows in chunks into the customer file attachments bucket under made-up account IDs, then hijacked an existing API route to hand out 24-hour download links signed with the service's own CDN key.

The attacker never touched the storage bucket directly. Every file came out through the normal content delivery hostname, starting around 13:53. To monitoring, it looked like the service serving files, because it was.

1Password rolled the service back at 14:11, 24 minutes after the code went live, and suspended deployment tooling.

### Stage six: trying to get back in

The attacker did not stop. On 19 November they tried to redeploy through two other repositories, once through a re-tag workflow and once through a Kubernetes manifest change; both were blocked. They tried to unsuspend a GitHub App 11 times in under two minutes. From 20 to 23 November they probed the removed export route and tried rotated credentials. The last evidence of activity was on 26 November.

<figure>
  <img src="/assets/images/experimental/1password-breach-root-cause-fake-job-interview-numbers.svg" alt="Four figures from the 1Password breach: 24 minutes live, 5 pushes, 11 retries, 0 vaults" width="1200" height="675" loading="lazy">
  <figcaption>The attacker moved in minutes once inside; the vault encryption model held. Data: 1Password technical analysis.</figcaption>
</figure>

## What data was taken in the 1Password breach?

Only the US environment, 1Password.com, was affected. Canadian, European and other regions were not, and 1Password says not all user records were downloaded. It has not published a count of affected customers. It finished notifying them on 1 December.

| Data | Taken? | What 1Password says |
|---|---|---|
| Names, emails, language | Yes | From the users table |
| Account and user IDs, status, permissions | Yes | Administrative metadata |
| SRP verifiers, salts, parameters | Yes | Cannot be used to sign in or read a vault |
| Public keys | Yes | Public by design |
| Account key format and identifier | Yes | Non-secret, for example a short prefix code |
| Invitation and recovery verification token | Yes | Useless without a separate confirmation code |
| File references | Yes | IDs and dates only, no names or contents |
| Private source code | Yes | Repositories cloned on 17 November |
| Encrypted vaults and items | No | Not accessed or downloaded |
| Account password, Secret Key | No | Never stored on 1Password servers |
| Apps and browser extensions | No | Malicious code did not change them |

SRP (Secure Remote Password) is the protocol 1Password uses to check a login without the server ever learning the password. The server stores a "verifier" derived from the password and the 128-bit Secret Key. 1Password says having the verifier does not let anyone sign in or read a vault.

As a precaution it changed account confirmation codes from six digits to 10 alphanumeric characters. It says it saw no attempt to guess or abuse flows that need a confirmation code.

### A small discrepancy

The 25 November notice listed "last sign-in times" among the data taken. The technical analysis says that field stopped being tracked in early 2023. The Hacker News flagged the same inconsistency. The practical effect is small, but it shows the first notice was written before the investigation finished.

## Was the 1Password attack AI-assisted?

1Password says "several aspects of the attack suggest it was AI-assisted." It gives four reasons: unusually descriptive custom user agents such as `credential-audit/1.0` and `offline-dump`, the speed of the work, hyper-specific and verbose commit messages, and one IP repeating actions. Some requests carried user agents for OpenCode, an open-source AI coding agent.

That is evidence, not proof. The Hacker News describes AI assistance as plausible rather than proven, and 1Password gives no confidence level. Nobody has attributed the attack to a named group or country.

The pattern is familiar. The [Julia CI breach](/experimental/julia-ci-breach-aws-keys-pypi-tokens/) disclosed on 16 December also involved an attacker the project believes was AI-assisted, and also turned on CI secrets.

## How does it compare with other fake job interview attacks?

Fake recruiting is now a standard way into engineering teams. The difference is in what the attacker did after the lure.

| Case | Lure | Pivot | Goal reached |
|---|---|---|---|
| 1Password (Nov 2026) | LinkedIn recruiter, live coding challenge | SSH from personal PC to work laptop, GitHub CLI token | Two database tables and source code; no vaults |
| [Binance hack](/experimental/binance-hack-6-3-billion-fake-job-interview/) (Sep to Oct 2026) | Fake job interview, coding assignment with macOS malware | Wallet staff and a container deployment token | About 6.36 billion dollars moved, per TRM Labs |
| [Malicious NuGet packages](/experimental/malicious-nuget-packages-fake-job-assessments/) (Jul to Nov 2026) | Fake .NET take-home assessment | Build hook staged a side-loaded DLL | Developer machine compromise, per Socket |
| [Redis GitHub hack](/experimental/redis-github-hack-ci-signing-key/) (Dec 2026) | Not disclosed | Two engineer GitHub accounts | 27 secret-dumping workflow commits |

Two lessons repeat. A take-home test is code the candidate runs with their own privileges. And once an engineer's identity is stolen, CI/CD systems trust it, so the attack moves from endpoint security to pipeline security.

## Who is affected and how to check exposure

For 1Password customers, exposure is limited to US-region accounts that received a notice. The practical risk is phishing: the attacker holds real names, email addresses and account metadata, which make convincing fake invitation or recovery messages.

For other companies, the question is whether the same chain would work against you. Ask:

- Can a personal device open a remote session into a corporate laptop?
- Do all corporate endpoints, Linux included, run the full security stack?
- Do GitHub CLI and personal access tokens work from any network, with no device binding?
- Who can create a tag that matches your release pattern?
- Does branch protection cover every branch that can run a deployment workflow?
- Are leaked keys rotated after secret scanning finds them, not just flagged?

## How to detect an attack like the 1Password breach

1Password published indicators and an ATT&CK mapping. Use them as hunting ideas; see the source for the full list.

### Log sources

- **GitHub audit log:** token use from new IPs or ASNs, mass repository listing and cloning, workflow file changes on new branches, `workflow_dispatch` calls from unusual users, tag creation that matches release patterns, GitHub App suspend and unsuspend events.
- **CI job logs:** encoded blobs printed to output, and workflows that suddenly drop test steps.
- **Cloud logs (CloudTrail or similar):** first use of an access key from a new IP, and list operations on buckets that service code never reads.
- **Application and CDN logs:** a burst of downloads from one IP through a template or file route, and new objects under account IDs that do not exist.
- **Endpoint telemetry:** inbound SSH or remote sessions to corporate laptops from unmanaged hosts.

### Published indicators

1Password lists the IP 45.155.39.82, custom user agents including `credential-audit/1.0`, `repo-inventory/1.0`, `offline-dump` and `dump-monitor`, the commit author `dump-bot`, tags matching `release/YYYY.MM.DD.dump-git`, a workflow titled "Read-only credential probe", the file `offline.go`, and the cloud session name `read-only-inventory`. Its mapping includes T1204.002, T1078.004 (valid cloud accounts), T1677 (poisoned pipeline execution), T1528 (stealing application access tokens), T1552.001 (credentials in files) and T1567 (exfiltration over web service).

## What should defenders do?

In priority order:

1. **Block remote sessions from personal devices into corporate machines.** 1Password now does this with a technical control. Treat inbound SSH to laptops as an exception that needs approval.
2. **Bind developer tokens to managed devices.** Shorten GitHub CLI and personal token lifetimes, restrict them by IP allow list or device, and require SSO for organization access.
3. **Reserve release tags.** Use an organization-level tag ruleset so only release automation can create tags matching your deployment pattern. 1Password notes that write access to a repository also lets someone create tags.
4. **Protect every branch that can deploy.** Require review for workflow file changes, and use deployment environments with required reviewers so a new branch cannot reach production secrets.
5. **Rotate, do not just detect.** A key flagged by secret scanning is still a live key until it is revoked. Scan logs for encoded secrets and secrets without a known format.
6. **Bring every endpoint up to the same standard.** 1Password is deprecating internal Linux laptops after one ran with partial tooling. Whatever your choice, no OS should be the unmonitored one.
7. **Brief engineers on recruiting lures.** Run take-home tests only in a disposable VM with no access to work sessions or credentials, never on a machine that holds a live connection to corporate systems.

## What is still unknown?

- **The malware.** 1Password does not name the code in the coding challenge or say what it did on the personal computer.
- **The attacker.** No group, country or motive has been named.
- **The numbers.** No count of affected customers or records has been published.
- **The detection trigger.** The posts give the rollback time but do not explain what first alerted the team on 19 November.
- **The AI question.** The AI-assistance evidence is circumstantial, and 1Password does not rate its confidence.
- **The lawsuit.** The Hacker News reports a class action filed on 2 December in federal court in Texas against AgileBits; its outcome is open.

CrowdStrike is validating the investigation and, according to both posts, has found nothing that contradicts 1Password's conclusions so far.

## The bottom line

The 1Password breach was a chain of ordinary trust: a recruiter, an SSH session, a portable token, a release tag the pipeline believed. The vault design held, which is why the damage stopped at metadata. For everyone else, the lesson is to treat developer identity and CI release rights as production access, because for this attacker they were.

## Sources

- [1Password: November 2026 security incident, root cause and remediation (17 December 2026)](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)
- [1Password: Technical analysis of the November 2026 security incident (17 December 2026)](https://1password.com/blog/security-incident-technical-analysis-nov-2026)
- [1Password: Update on a security incident involving 1Password's backend systems (25 November 2026)](https://1password.com/blog/update-on-nov-2026-security-incident)
- [The Hacker News: 1Password hack began with a fake job interview (18 December 2026)](https://thehackernews.com/2026/12/1password-hack-began-with-fake-job.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
