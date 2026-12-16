---
title: "Redis GitHub Hack: 27 Commits Aimed at Its Signing Key"
short_title: "Redis GitHub Hack"
description: "Redis GitHub hack: two engineer accounts pushed 27 secret-dumping workflows to 9 repos in 15 minutes, reaching for the APT signing key. What to pin now."
date: 2026-12-16
order: 440
image: /assets/images/experimental/redis-github-hack-ci-signing-key.png
image_alt: "Redis GitHub hack summary card: 27 secret-dumping commits pushed to nine Redis repositories in 15 minutes"
tags: [Redis GitHub hack, Redis supply chain attack, GitHub Actions, CI/CD security, package signing key, RediSearch, supply chain attack]
tldr:
  - "On 14 December 2026, between about 18:45 and 19:00 UTC, two Redis engineers' GitHub accounts pushed 27 commits to nine Redis repositories: one probe and 26 workflows built to dump CI secrets, according to StepSecurity and The Hacker News."
  - "The targets included RediSearch, RedisJSON, RedisTimeSeries and memtier_benchmark. Two workflows reached toward the CI area that holds the key Redis uses to sign its Linux APT packages."
  - "Nobody has confirmed that a secret was stolen. StepSecurity found no misuse of the signing key and no tampered packages or images as of 16 December; Aikido says the attacker likely obtained the secrets. Redis had not commented."
  - "Until Redis confirms rotation, pin Redis packages, images, Helm charts and Terraform providers to versions published before 14 December, and watch the APT signing key fingerprint for changes."
faq:
  - q: "Was Redis hacked in December 2026?"
    a: "Two Redis engineers' GitHub accounts were used on 14 December 2026 to push secret-dumping GitHub Actions workflows to nine Redis repositories. The activity was first disclosed on 16 December by Aikido Security and StepSecurity. Redis had not commented publicly as of that date."
  - q: "Which Redis repositories were affected?"
    a: "StepSecurity lists RediSearch, ftsb, RedisJSON, jsonpath_rs, RedisTimeSeries, redis/docs, memtier_benchmark, redis-benchmarks-specification and vector-db-benchmark. The second account also touched the RedisLabs Terraform provider for Redis Cloud but pushed no workflow there."
  - q: "Was the Redis package signing key stolen?"
    a: "It is not known. The workflows reached toward the APT signing key, but StepSecurity found no sign it was misused and no APT or RPM metadata newer than 8 December. Aikido advises treating the secrets as exposed until Redis confirms rotation."
  - q: "Are Redis Docker images or packages compromised?"
    a: "No tampered release had been found as of 16 December. StepSecurity checked packages.redis.io, Docker Hub, crates.io, PyPI and module tags and saw no unexpected new versions. The risk is future releases signed or built with stolen credentials."
  - q: "Is Redis Stack affected by the GitHub hack?"
    a: "Aikido says the targeted modules, the Query Engine, JSON and time series, ship in both Redis 8 and Redis Stack, so Redis Stack users should pin current versions and check new releases against their tags before upgrading."
  - q: "How did the attacker get past GitHub's secret masking?"
    a: "GitHub hides secret values in job logs, but not encoded copies of them. The Redis payloads printed the full secrets object in hexadecimal, which the log mask does not recognise, so anyone reading a public log could decode it offline."
  - q: "Is the Redis attack linked to the HashiCorp breach?"
    a: "No link has been shown. The HashiCorp attack on 5 December also used two accounts and printed secrets in hex, and a 15 December attack on bex used a near-identical template, but StepSecurity and The Hacker News both say shared traits do not prove a shared operator."
  - q: "What should Redis users do now?"
    a: "Pin Redis packages by checksum and images by digest to versions from before 14 December, suspend automatic upgrades, watch for a change in the APT signing key fingerprint and verify any new key through a separate channel."
---

For fifteen minutes on a Monday evening, two Redis engineers' GitHub accounts pushed 27 commits into nine Redis repositories. Twenty-six of them were built to dump every secret the build system could see, including the area that holds the key Redis uses to sign its Linux packages.

In short: the Redis GitHub hack is a CI/CD supply chain intrusion in which an unknown attacker used two compromised engineer accounts on 14 December 2026 to push secret-dumping GitHub Actions workflows to RediSearch, RedisJSON, RedisTimeSeries, memtier_benchmark and five other Redis repositories. It was first reported on 16 December 2026 by Aikido Security and StepSecurity, then by The Hacker News. Whether any secret was actually taken is still unresolved, and no tampered Redis release has been found.

This article walks through the timeline, how the hex-dump trick beat GitHub's log masking, what was exposed, how it compares with the HashiCorp breach nine days earlier, and what Redis users and maintainers of other projects should do now.

* TOC
{:toc}

## What happened in the Redis GitHub hack?

According to StepSecurity, the first account created and deleted a branch named `i27620-secret-audit-20261215` in RediSearch at 18:45 UTC on 14 December. Twenty seconds later it pushed a probe workflow that only printed "hi", a test of whether a pushed workflow would run.

From 18:46 the account pushed real payloads to RediSearch, ftsb, jsonpath_rs, RedisJSON and RedisTimeSeries. Around 18:50 it moved on to redis/docs, memtier_benchmark, redis-benchmarks-specification and vector-db-benchmark. The last branch was deleted at 19:00 UTC. The Hacker News summarises it as 27 commits in about 15 minutes: one harmless probe, then 26 secret-dumping workflows.

A GitHub Actions workflow is a YAML file in a repository that GitHub runs automatically on its build machines. A workflow pushed to any branch can often read the repository's stored secrets, which is why write access to a repository is effectively access to its build credentials.

<figure>
  <img src="/assets/images/experimental/redis-github-hack-ci-signing-key-attack-chain.svg" alt="Six-step diagram of the Redis GitHub hack from account use to branch and run cleanup." width="1200" height="675" loading="lazy">
  <figcaption>The whole attack ran inside Redis's own CI: push a branch, let a workflow dump secrets, save the dump, delete the evidence. Data: StepSecurity, Aikido.</figcaption>
</figure>

### What did the second account do?

A second engineer account created and deleted the same branch name three times in `RedisLabs/terraform-provider-rediscloud`, the Terraform provider for Redis Cloud, but pushed no workflow there, StepSecurity says. At 18:48 UTC a tag push from that account started the provider's v2.21.0 release, which GitHub's bot published at 18:56.

StepSecurity says public records do not show whether the account's owner or the attacker pushed that tag. The release was signed with the provider's usual key, and Aikido describes the changes since v2.20.0 as routine. The two accounts also moved in step: StepSecurity logged actions one second apart, which points to a single operator or script.

### Who disclosed it, and has Redis responded?

Aikido Security researcher Oliver Smith identified the activity and notified Redis on 16 December. StepSecurity published a detailed timeline the same day, and The Hacker News followed, citing both firms. As of 09:15 UTC on 16 December, StepSecurity says, Redis had not published a statement, and The Hacker News reported that Redis had not commented publicly.

<figure>
  <img src="/assets/images/experimental/redis-github-hack-ci-signing-key-timeline.svg" alt="Timeline of the Redis CI attack from the first probe push on 14 December to disclosure on 16 December." width="1200" height="675" loading="lazy">
  <figcaption>The attack window was about 15 minutes; public disclosure came less than two days later. Data: StepSecurity, Aikido.</figcaption>
</figure>

## How did the hex-dump trick beat GitHub's secret masking?

GitHub masks secret values in job logs, replacing them with asterisks when they appear in plain text. It does not mask an encoded copy. StepSecurity explains that the payloads converted the entire secrets object to JSON and printed it as hexadecimal, so the literal values never appeared and the mask never fired.

Because many Redis repositories are public, their job logs are public too. Anyone who could read the log could decode the hex offline. StepSecurity notes that none of the payloads sent data to an outside server: they talked only to `api.github.com`, which leaves no attacker domain or IP address to block.

### What were the three payload types?

StepSecurity splits the 27 commits into three groups. The probe checked that workflows would run. Nine hex-dump payloads, one per repository, printed secrets to the job log. Seventeen write-back payloads base64-encoded the same data and saved it as a file on the attacker's branch, using the job's own token through the GitHub contents API.

The first write-back attempts in RediSearch failed because a branch variable was empty, so nothing landed. The attacker fixed that around 18:53 UTC by hard-coding the branch name, according to both StepSecurity and Aikido. That kind of live debugging suggests a person watching results, not a fully automated tool.

<figure>
  <img src="/assets/images/experimental/redis-github-hack-ci-signing-key-payloads.svg" alt="Bar chart of the 27 Redis commits: one probe, nine hex dumps and seventeen write-back payloads." width="1200" height="675" loading="lazy">
  <figcaption>Most of the 27 commits tried to save the dump back to the repository rather than only print it. Data: StepSecurity.</figcaption>
</figure>

## What secrets could the attacker reach?

The highest-value target was the Redis APT repository signing key, stored as `APT_SIGNING_KEY` alongside S3 credentials used to upload packages, StepSecurity reports. That key signs the Debian and Ubuntu packages at packages.redis.io. StepSecurity gives its ID as 5F4349D6BF53AA0C, labelled Redis (Package Signing).

A signing key is what lets a package manager trust that a file really came from Redis. With a stolen key and upload access, an attacker could publish a package that installs cleanly with no warning.

### Which other credentials were exposed?

StepSecurity lists secrets stored outside any protected environment, so any pushed workflow could read them:

| Secret | Repository | What it unlocks |
|---|---|---|
| `APT_SIGNING_KEY` and S3 keys | memtier_benchmark release path | Signing and uploading Linux packages |
| `CARGO_REGISTRY_TOKEN` | jsonpath_rs | Publishing Rust crates |
| `PYPI_TOKEN` | redis-benchmarks-specification | Publishing Python packages |
| `DOCKERHUB_TOKEN`, `DOCKER_PASSWORD` | memtier_benchmark, vector-db-benchmark | Pushing container images |
| `RC_API_KEY` | redis/docs | Redis Cloud API |
| GitHub App private keys | RediSearch, redis/docs | Acting as Redis GitHub Apps |
| `CLAUDE_CODE_OAUTH_TOKEN`, OpenAI keys | RediSearch and others | Paid AI services |

StepSecurity adds that the crates.io token owner also co-owns the `redis-module` crate, which has about 838,000 downloads. The Terraform provider's release workflow keeps its GPG signing key outside any environment, so a payload in that repository could have read it.

### Why did GitHub environments not protect the key?

A GitHub environment is a named deployment target that can hold its own secrets and restrict who may use them. StepSecurity found that an environment in memtier_benchmark had no branch rule and no required reviewers, and that the `staging` environment in vector-db-benchmark was also unrestricted. One payload ran a job inside such an environment. StepSecurity's summary: an environment protects a secret only if it limits branches or needs a reviewer the attacker does not control.

## Was anything actually stolen?

Nobody knows yet, and the sources disagree on how worried to be. The Hacker News calls it unresolved. StepSecurity found no sign the signing key was misused, no record of secrets leaving GitHub and no dump landing on any branch.

Aikido takes the darker view. It says the workflows likely ran and the attacker likely obtained the secrets, pointing to missing run records for 26 of the 27 commits: a code coverage check appeared on those commits, but no GitHub Actions check did. Workflow runs that existed and then vanished are hard to explain innocently.

### What did StepSecurity check for tampering?

As of 16 December, StepSecurity reports:

- No APT InRelease file newer than 8 December and no RPM metadata newer than 8 December on packages.redis.io.
- No unexpected Docker Hub updates: the official `redis` image was last updated 11 December, and Redis Stack images on 3 November 2025.
- No new crates.io or PyPI versions and no post-attack module tags.
- S3 files written after 18:00 UTC on 14 December match normal CI runs.

### Which users are exposed?

Aikido frames the risk around Redis Stack users, because RediSearch, RedisJSON and RedisTimeSeries ship in both Redis 8 and Redis Stack. Its warning is blunt: your next Redis upgrade is where this would reach you. StepSecurity adds that Redis 8.2 to 8.8 images are built from module tags that no ruleset protects, while `redis:8` and 8.10 use SHA-256 pinned tarballs. That is a risk, not evidence that any tag moved.

<figure>
  <img src="/assets/images/experimental/redis-github-hack-ci-signing-key-key-numbers.svg" alt="Four figures from the Redis GitHub hack: 27 commits, 9 repositories, 15 minutes and 0 tampered releases." width="1200" height="675" loading="lazy">
  <figcaption>Fast and wide, but so far without a poisoned release. Data: StepSecurity, The Hacker News.</figcaption>
</figure>

## How does the Redis hack compare with HashiCorp and bex?

This is the third CI secret-dumping attack on a well-known project in ten days. On 5 December, two HashiCorp automation accounts pushed secret-stealing code to 12 repositories, which we covered in [the HashiCorp breach and its release keys](/experimental/hashicorp-breach-ci-release-keys-hcsec-2026-64/). On 15 December, The Hacker News reports, an attacker ran a near-identical workflow template against the bex project.

| | HashiCorp | Redis | bex |
|---|---|---|---|
| Date | 5 December 2026 | 14 December 2026 | 15 December 2026 |
| Identities used | Two automation accounts | Two engineer accounts | Maintainer identity or org GitHub App (sources differ) |
| Repositories | 12 | 9 | bex-co projects |
| Exfiltration | Outside servers first, then hex in logs | Hex in logs and write-back, no outside server | Credential-harvesting CI changes |
| Confirmed theft | Credentials left CI, per Aikido | Unresolved | Not established |
| Vendor statement | Bulletin HCSEC-2026-64 | None as of 16 December | Not covered here |

StepSecurity says the bex and Redis payloads share job names, log-marker style and branch naming, but calls it a shared template, not proof of a shared operator. The Hacker News makes the same point about HashiCorp. No actor has been named or has claimed any of the three attacks. The same pattern of hijacked identities pushing short-lived workflows also drove [the wfx-loot campaign across 4,837 GitHub accounts](/experimental/wfx-loot-github-actions-secret-stealer/).

## How do you detect a workflow like this?

None of the three sources maps the activity to MITRE ATT&CK techniques, so the useful signals are GitHub-native.

### Indicators published by StepSecurity

- Branch `i27620-secret-audit-20261215`
- Workflow file `.github/workflows/i27620-secret-audit.yml`
- Log markers starting `I27620B_` and `I27620E_`
- Files named `i27620-secret-dump-<run_id>-<job>.txt` with the commit message "i27620 secret dump"

See the StepSecurity post for commit IDs and run numbers.

### Behaviours worth alerting on

1. **Branches created and deleted within minutes** that contain new or changed workflow files. The repository activity API keeps these events; StepSecurity says the public events feed holds only some of them.
2. **Deleted workflow runs.** The audit log event `workflows.delete_workflow_run` shows who deleted each run. StepSecurity says the surviving RediSearch run did not appear in the repository-wide runs list and showed up only when listing runs per workflow, where gaps in run numbers revealed deletions.
3. **Registered workflows whose file is not on the default branch**, a sign a workflow ran from a throwaway branch.
4. **Hex or base64 blobs in job logs**, especially after `toJSON(secrets)` appears in a workflow.
5. **Bursts of pushes from one account across many repositories**, or two accounts acting within the same second.

Export or stream the audit log now. StepSecurity notes that Git events are kept for only seven days on GitHub Enterprise Cloud, so records for this attack expire around 21 December.

## What should Redis users do now?

1. **Pin to versions published before 14 December.** Pin packages by checksum or use your own mirror, and pin images by digest. StepSecurity warns that a version pin alone does not help if an index is re-signed.
2. **Suspend automatic upgrades** of Redis packages, container images, Helm charts and Terraform providers until Redis confirms rotation, as Aikido advises.
3. **Watch the APT signing key.** The current fingerprint, per StepSecurity, is `5431 8FA4 052D 1E61 A6B6 F7BB 5F43 49D6 BF53 AA0C`. If it changes, verify the new key through a separate channel before trusting it.
4. **Check each new release against its tag and changelog** before deploying, and preserve artifacts and logs in case they are needed later.
5. **Inventory what you installed since 14 December**, as The Hacker News recommends.

## How should maintainers harden GitHub Actions?

StepSecurity's recommendations apply to any project that publishes from CI:

1. **Give every environment holding a publishing secret a branch or tag rule**, protect matching tags with a ruleset and turn on "Prevent self-review" for required reviewers.
2. **Move publishing credentials out of repository and organisation secrets.** Use OIDC trusted publishing where the registry supports it, so there is no long-lived token to steal.
3. **Protect tags that other builds fetch**, since downstream images may build from them.
4. **Export or stream the audit log** so evidence outlives GitHub's retention.

A single engineer account with write access was enough here, so treat developer accounts as production credentials. Our breakdown of [Comment2Shell and GitHub Actions trust](/experimental/comment2shell-github-actions-vulnerability/) covers another route into the same secrets.

## What is still unknown?

- **How were the accounts compromised?** StepSecurity says this is not public. No source mentions a phishing campaign, token theft or malware.
- **Did any workflow actually run with secrets?** StepSecurity and Aikido read the same evidence differently.
- **Who deleted runs #1 to #4 in RediSearch?** StepSecurity says the runs existed and were deleted but does not establish by whom.
- **Has Redis rotated anything?** No source reports rotation or revocation as of 16 December.
- **Who is behind it, and is it the same operator as HashiCorp and bex?** No actor has been named.

## The bottom line

The Redis GitHub hack shows how little an attacker needs: two developer logins, fifteen minutes and a hex encoder were enough to put a Linux package signing key within reach. No poisoned Redis release has been found, but until Redis says its keys are rotated, pinned versions and manual upgrades are the safe default.

## Sources

- StepSecurity (Owais Shaikh), [Redis CI Compromise: Secret-Dumping Workflows Pushed From Two Engineer Accounts](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline), 16 December 2026
- Aikido Security (Oliver Smith), [Compromised Redis CI/CD environment puts Redis Stack users at risk](https://www.aikido.dev/blog/redis-github-accounts-compromised), 16 December 2026
- The Hacker News (Swati Khandelwal), [Two Redis Engineers' GitHub Accounts Hijacked in Attack Targeting Linux Package-Signing Key](https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html), 16 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
