---
title: "GitHub Breach: 4,300 Repos Lost to One VS Code Extension"
short_title: "GitHub Breach Report"
description: "GitHub breach final report: a poisoned Nx Console VS Code extension stole one token, and attackers copied about 4,300 internal repos. Timeline and lessons."
date: 2026-12-11
order: 380
image: /assets/images/experimental/github-breach-nx-console-vs-code-extension.png
image_alt: "GitHub breach caused by the poisoned Nx Console VS Code extension, with 4,300 internal repositories copied"
tags: [GitHub breach, Nx Console, VS Code extension, supply chain attack, GitHub Actions, developer security]
tldr:
  - "On 10 December 2026 GitHub published its full report on the May 2026 breach: attackers copied about 4,300 GitHub-internal repositories, up from the roughly 3,800 GitHub cited in May."
  - "The entry point was Nx Console 18.95.0, a malicious build of a popular VS Code extension that auto-updated on a GitHub employee's laptop and stole their GitHub CLI OAuth token on 18 May."
  - "The attacker also ran unauthorized GitHub Actions workflows in 11 internal repositories to print secrets, then deleted the runs. GitHub says it found no evidence that customer enterprises, organizations or repositories were accessed."
  - "GitHub's fixes include an extension allowlist, auto-revocation of tokens that bulk-clone from new locations, and SHA-pinning of third-party Actions across about 1,950 repositories."
faq:
  - q: "What happened in the GitHub breach of May 2026?"
    a: "A malicious version of the Nx Console VS Code extension auto-updated on a GitHub employee's device on 18 May 2026 and stole their GitHub CLI OAuth token. The attacker used it to copy about 4,300 GitHub-internal repositories and to pull secrets through GitHub Actions workflows."
  - q: "Was customer data affected by the GitHub breach?"
    a: "GitHub says it found no evidence that the attacker accessed data in customer enterprises, organizations or repositories. Some internal repositories held a limited amount of customer-provided operational information, such as names and business contact details, and GitHub notified affected enterprise customers directly on 10 December 2026."
  - q: "What is Nx Console 18.95.0?"
    a: "It is a malicious build of Nx Console, the open-source VS Code extension for the Nx build system (extension ID nrwl.angular-console). It was published on 18 May 2026 with a compromised contributor's credentials and is tracked as advisory GHSA-c9j4-9m59-847w; 18.100.0 and later are clean."
  - q: "How do I check if I installed Nx Console 18.95.0?"
    a: "List your installed VS Code extensions with versions and look for nrwl.angular-console at 18.95.0, then check for the persistence files named in the Nx advisory, such as a cat.py file under a kitty folder. If you find either, treat the machine as compromised and rotate every credential on it."
  - q: "How many repositories were stolen from GitHub?"
    a: "About 4,300 GitHub-internal repositories, according to GitHub's 10 December 2026 report. That includes 3,566 private internal repositories downloaded as archives, plus further clones made with compromised bot credentials."
  - q: "Do GitHub Enterprise Server admins need to do anything?"
    a: "Yes, if they have not already. One copied repository held the private key that signs GitHub Enterprise Server update packages, so GitHub rotated it and told GHES administrators on 26 May 2026 to rotate the GPG public keys on their instances."
  - q: "Who was behind the GitHub breach?"
    a: "GitHub's report says the attacker publicly claimed responsibility on 19 May 2026 but does not name the group. GitHub ties the malicious extension to a broader supply-chain attack on the Nx ecosystem."
  - q: "How do I stop malicious VS Code extensions?"
    a: "Treat extensions as software dependencies: keep an inventory, enforce an allowlist on managed devices and control automatic updates. GitHub and Nx both moved to these controls after the incident."
---

One auto-update of one editor extension on one laptop was enough. On 10 December 2026 GitHub published its full report on the May 2026 GitHub breach, and the numbers are bigger than first said: about 4,300 internal repositories copied, plus secrets pulled from 11 more through GitHub Actions.

In short: the GitHub breach was a supply-chain intrusion in which Nx Console 18.95.0, a poisoned build of the popular Nx Console VS Code extension (nrwl.angular-console), auto-updated on a GitHub employee's device on 18 May 2026 and stole their GitHub CLI OAuth token. GitHub first disclosed the incident on 20 May 2026; the new development, first published on 10 December 2026 in a post by GitHub CISO Alexis Wales, is the final report with the revised scope, a minute-by-minute timeline and the list of changes GitHub made. GitHub says customer repositories were not touched.

* TOC
{:toc}

## What is new in GitHub's December 2026 breach report?

The December report revises the scope, explains the root cause in detail and lists what GitHub changed. In May, GitHub said the attacker's claim of about 3,800 repositories was "directionally consistent" with its investigation. Forensics have since raised that to about 4,300.

The report also adds facts that were not public in May:

- the attacker ran unauthorized GitHub Actions workflows in 11 internal repositories to print repository and organization secrets, then deleted the runs;
- the internal GitHub API and GitHub's Slack workspace were queried on 19 and 20 May with an internal automation token and several Slack bot tokens;
- GitHub found and handled one more affected device besides the first laptop;
- affected enterprise customers were notified directly on 10 December 2026.

<figure>
  <img src="/assets/images/experimental/github-breach-nx-console-vs-code-extension-key-numbers.svg" alt="Four figures from GitHub's report: 4,300 repos copied, 11 workflow repos, 85 minutes, 1,950 pinned repos" width="1200" height="675" loading="lazy">
  <figcaption>The final report puts hard numbers on an incident that was only sketched in May. Data: GitHub security blog.</figcaption>
</figure>

### Background: what GitHub said in May

GitHub's first post, dated 20 May 2026, said it had detected and contained the compromise of an employee device on Monday 18 May, involving a poisoned VS Code extension from a third party. It said the activity appeared limited to GitHub-internal repositories and promised a fuller report. A 26 May update added the most practical item for customers: GitHub was rotating the key that signs GitHub Enterprise Server (GHES) packages, and GHES admins had to rotate GPG public keys on their instances.

## What is Nx Console and how was it poisoned?

Nx Console is an open-source VS Code extension for the Nx monorepo build tool, published by Nrwl under the ID nrwl.angular-console. Its GitHub repository, nrwl/nx-console, is MIT-licensed and had 1,419 stars when we checked the GitHub API on 11 December 2026. A VS Code extension is a plug-in that runs with the same rights as the editor, so it can read files and tokens the developer can read.

The poisoned build did not start with Nx. According to the Nx postmortem by Jack Hsu, dated 21 May 2026, the chain began a week earlier in the npm ecosystem.

### Step 1: the TanStack npm compromise (11 May)

On 11 May 2026, between 19:20 and 19:26 UTC, an attacker published 84 malicious versions across 42 `@tanstack/*` npm packages. At 20:43 UTC an Nx core contributor ran `pnpm install` in an unrelated repository and pulled one of them, `@tanstack/zod-adapter@1.166.15`, which fetched a 2.3 MB obfuscated credential harvester.

Nx had a safeguard that should have stopped this. Its `.npmrc` set a 7-day minimum release age for packages. But the project pinned pnpm 10.14, which ignores that setting; Nx says support arrived in pnpm 10.16. The malicious package was 77 minutes old when it was installed.

### Step 2: a five-day dwell inside Nx

With the stolen credentials the attacker pushed a commit within a minute, with an author email made to look like a trusted bot, and bulk-deleted CodeQL workflow runs to cover tracks. Nx puts the dwell time at about 5 days and 4 hours, with the last use of the stolen token on 16 May.

### Step 3: the malicious extension (18 May)

On 18 May at 12:30 UTC the Visual Studio Marketplace registered an upload of Nx Console 18.95.0, authenticated as the compromised contributor. The release pipeline had no required-reviewer gate, so one contributor could publish alone. A maintainer spotted the publish notification email at 12:36 and pulled the version at 12:47. On Open VSX, the alternative marketplace used by many VS Code forks, it stayed up from 12:33 to 13:09 UTC.

<figure>
  <img src="/assets/images/experimental/github-breach-nx-console-vs-code-extension-attack-chain.svg" alt="Six-stage chain from poisoned TanStack npm packages to secrets pulled from GitHub repositories" width="1200" height="675" loading="lazy">
  <figcaption>The breach chained two supply-chain compromises: npm into Nx, then Nx Console into GitHub. Data: Nx postmortem, GitHub.</figcaption>
</figure>

## How did the attacker get from a laptop to 4,300 repos?

GitHub says one of its employees had Nx Console installed and the extension auto-updated to 18.95.0. At about 15:21 UTC on 18 May the payload read the employee's GitHub CLI OAuth token and sent it to attacker infrastructure. The GitHub CLI (`gh`) keeps a long-lived token so developers do not have to log in for each command; that convenience is what was stolen.

The Nx advisory lists far more than GitHub tokens as targets of the payload: Vault and Kubernetes tokens, AWS credentials and metadata, npm tokens, 1Password CLI sessions, SSH keys, `.env` files, Google Cloud credentials and Docker configuration. Nx says the payload used a stolen GitHub CLI token against the GitHub API within 74 seconds of running.

### The 18 May timeline

GitHub's report gives this sequence in UTC:

| Time (18 May 2026) | Event |
|---|---|
| 15:21 | Extension harvests the CLI token; first unauthorized workflows run |
| 16:45 | Automated detection fires on workflow-run deletions plus archive downloads |
| 16:48 to 17:47 | Bulk download of internal repositories |
| 17:58 / 18:03 | Incident response engaged; incident opened |
| 19:57 to 22:55 | More secret-extraction workflows using compromised bot credentials |
| 19:58 | CSIRT revokes the stolen OAuth token |

<figure>
  <img src="/assets/images/experimental/github-breach-nx-console-vs-code-extension-timeline.svg" alt="Timeline of 18 May 2026 from token theft at 15:21 to token revocation at 19:58" width="1200" height="675" loading="lazy">
  <figcaption>Detection took about 85 minutes, but the bulk download still ran for an hour after it. Data: GitHub security blog.</figcaption>
</figure>

### Secrets through GitHub Actions

GitHub Actions is GitHub's built-in automation service; workflows in a repository can read that repository's secrets when they run. The attacker ran workflows in 11 internal repositories that printed repository and organization secrets, then deleted the runs. Deleting a run removed its logs, but GitHub's audit log still recorded which secrets were passed to each run, which let responders know what to rotate.

### Days two and three

On 19 May at 01:25 UTC the attacker publicly claimed responsibility; GitHub's report does not name the group. On 19 and 20 May the attacker used exposed tokens to query GitHub's internal API and Slack. Canary tokens, which are fake credentials planted to raise an alert when used, flagged that activity, and GitHub removed the affected Slack apps. GitHub paused production deployments for about 8 hours on 20 to 21 May to rotate high-risk credentials and declared the incident contained on 23 May.

## Was GitHub customer data affected?

GitHub says it found no evidence that the attacker accessed data in customer enterprises, organizations or repositories. The activity was limited, in GitHub's assessment, to copying internal repositories and querying the internal API and Slack for secrets.

There is a catch. Some internal repositories held a limited amount of customer-provided information, which GitHub describes as mainly operational and administrative, in some cases including names and business contact details. Its May post also mentioned excerpts of support interactions. Customers in that set were notified on 10 December.

### The GHES signing key

One copied repository held the private key that signs GitHub Enterprise Server update packages. GitHub rotated it out of band. If a GHES instance was never updated with the new GPG public key, upgrades fail with an error saying the file is not a valid GHES package, according to GitHub's May guidance.

### Bugs found in the stolen code

GitHub scanned the copied source with AI-assisted code scanning and found a limited number of vulnerabilities. It says none were reachable or externally exposed, and it hardened its edge anyway: stricter authorization-format checks at the load balancer, cache hardening and full token authentication at the edge.

## Who is affected and how do you check exposure?

Most GitHub customers need to do nothing, GitHub says. Three groups do have work:

- **Anyone who ran Nx Console 18.95.0** in VS Code, Cursor or another fork during the 18 May window (12:30 to 13:09 UTC).
- **GHES administrators** who have not yet rotated GPG public keys per the 26 May guidance.
- **Enterprise customers who received a notice** from GitHub on 10 December.

How many people installed the bad build is disputed. Nx cites Microsoft telemetry of 28 Marketplace installs and Open VSX data of 41 downloads from 21 IP addresses, but its own telemetry counted about 6,000 activations. Nx says the numbers are still being reconciled and advises treating the machine as compromised either way.

<figure>
  <img src="/assets/images/experimental/github-breach-nx-console-vs-code-extension-exposure.svg" alt="Bar chart of Nx Console 18.95.0 spread: 28 Marketplace installs, 41 Open VSX downloads, 21 IPs" width="1200" height="675" loading="lazy">
  <figcaption>Official install counts were small, yet one install inside GitHub was enough. Data: Nx postmortem.</figcaption>
</figure>

## How do you detect a compromise like this?

The detection that worked at GitHub was a combination, not a single alert: workflow-run deletions together with bulk archive downloads. That pairing is worth copying.

### Log sources and behaviours to watch

- **GitHub audit log:** workflow runs deleted shortly after they ran, workflows triggered by a personal token in repositories the user rarely touches, and a spike in archive downloads or clones.
- **Token use from new locations:** a CLI OAuth token that suddenly clones many repositories from an unfamiliar IP. GitHub is now building automatic revocation for exactly that pattern.
- **Canary tokens** in internal repositories and chat workspaces. They caught GitHub's day-two activity.
- **Endpoint telemetry:** extension auto-updates, and editors spawning Python or network tools.

### Indicators published by Nx

The Nx advisory (GHSA-c9j4-9m59-847w) lists file artifacts including a `cat.py` file under `.local/share/kitty`, a LaunchAgent named `com.user.kitty-monitor.plist` on macOS, `.gh_update_state` files in temp folders, and on Windows an unexpected `bun.exe` under the user's `.bun\bin` folder. It also lists a process marker: an environment variable `__DAEMONIZED=1`. Use the advisory for the full list rather than this summary.

Neither GitHub nor Nx maps the incident to MITRE ATT&CK. The behaviour lines up with well-known techniques such as supply-chain compromise of software (T1195.002), stealing application access tokens (T1528) and indicator removal (T1070), but that mapping is ours, not theirs.

## What should defenders do now?

1. **Hunt for Nx Console 18.95.0.** Check installed extensions on every developer machine. If you find it, update to 18.100.0 or later, kill the processes and remove the persistence files from the advisory, then rotate every credential reachable from that machine.
2. **Rotate GHES GPG keys** if you run GitHub Enterprise Server and skipped the 26 May guidance.
3. **Put editor extensions under change control.** Keep an inventory, enforce an allowlist on managed devices and decide whether auto-update should be on. GitHub now does this for employees.
4. **Shorten token lifetimes.** Long-lived CLI tokens on laptops were the pivot here. Prefer short-lived, narrowly scoped credentials.
5. **Pin third-party Actions to full commit SHAs** and enforce it by policy. GitHub did this across about 1,950 internal repositories from 10 June.
6. **Alert on run deletions plus bulk downloads**, and make workflow history hard to erase.
7. **Test your package-age delay.** Nx had one configured, and it silently did nothing because of an old pnpm version.
8. **Rotate Slack bot tokens properly.** GitHub notes that deactivating or "reinstalling" an app does not change its OAuth token; uninstall it fully and install it again.

## How does this compare with the Nx compromise itself?

The two halves of this incident look alike, which is the point: the same playbook worked twice in a week.

| | Nx (first victim) | GitHub (second victim) |
|---|---|---|
| Entry point | Malicious `@tanstack/zod-adapter` npm package | Malicious Nx Console 18.95.0 extension |
| Date | 11 May 2026 | 18 May 2026 |
| What was stolen first | GitHub CLI token and publish credentials | GitHub CLI OAuth token |
| Cover-up | Bulk deletion of CodeQL workflow runs | Deletion of secret-dumping workflow runs |
| Dwell time | About 5 days 4 hours | About 4.5 hours to token revocation |
| Control that failed | 7-day package delay ignored by pnpm 10.14 | Extension auto-update on employee device |

The wider pattern of developer tokens being the prize is not new on this site. See our coverage of the [1Password breach through a stolen GitHub token](/experimental/1password-breach-stolen-github-token/), the [HashiCorp CI release key incident](/experimental/hashicorp-breach-ci-release-keys-hcsec-2026-64/) and the [TrojanPony fake AI coding skills campaign](/experimental/trojanpony-fake-ai-coding-skills-malware/) for other ways attackers go after developer machines.

## Open questions

- **Who did it?** GitHub says the attacker claimed responsibility on 19 May but does not name them, and neither GitHub nor Nx offers attribution.
- **How many machines ran the bad build?** Nx's figures range from 28 installs to about 6,000 activations.
- **Which marketplace delivered it to GitHub?** GitHub's report mentions only the Visual Studio Marketplace. Nx and a secondary write-up by The CyberSec Guru also cover Open VSX.
- **The timing gap.** Nx says the Marketplace build was pulled at 12:47 UTC, while GitHub dates the token theft to about 15:21 UTC. Neither source explains the gap; a delayed extension activation would fit, but that is not stated.
- **What the other stolen secrets were worth.** GitHub lists what it rotated but not whether any secret was used elsewhere.

## The bottom line

GitHub lost about 4,300 internal repositories because one auto-updating editor extension handed over one long-lived CLI token. Its fixes are simple and copyable: allowlist extensions, pin Actions to SHAs, kill tokens that behave oddly, and keep workflow history that attackers cannot delete. If your developers run VS Code, treat extensions as supply-chain dependencies starting today.

## Sources

- [Update on the May 2026 GitHub security incident (GitHub blog, 10 December 2026)](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)
- [Investigation update: GitHub Enterprise Server signing key rotation (GitHub blog, 20 May 2026, updated 26 May)](https://blog.github.com/security/investigating-unauthorized-access-to-githubs-internal-repositories/)
- [Postmortem: Nx Console v18.95.0 supply-chain compromise (Nx, 21 May 2026)](https://nx.dev/blog/nx-console-v18-95-0-postmortem)
- [GHSA-c9j4-9m59-847w: Compromised Nx Console version 18.95.0 (nrwl/nx-console advisory)](https://github.com/nrwl/nx-console/security/advisories/GHSA-c9j4-9m59-847w)
- [How One VS Code Extension Let Attackers Copy 4,300 Private GitHub Repos (The CyberSec Guru, 11 December 2026)](https://thecybersecguru.com/news/github-breach-vs-code-extension-nx-console)
- [nrwl/nx-console repository (GitHub API)](https://github.com/nrwl/nx-console)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
