---
title: "Skill Rotsquatting: 200,000 Agent Downloads in 48 Hours"
short_title: "Skill Rotsquatting"
description: "Skill rotsquatting: Bloom Security found 2,692 dead names in AI agent skills that anyone can claim. Its harmless stand-ins drew 200,000+ downloads in 48 hours."
date: 2026-12-18
order: 481
image: /assets/images/experimental/skill-rotsquatting-ai-agent-supply-chain.png
image_alt: "Summary card for skill rotsquatting, the AI agent skill supply chain risk found by Bloom Security"
tags: [skill rotsquatting, Project Dibs, Bloom Security, AI agent skills, software supply chain, slopsquatting]
tldr:
  - "Skill rotsquatting is Bloom Security's name for AI agent skills that tell an agent to install a package, repo, image or domain that no longer exists, so anyone can register it and have agents run their code."
  - "Bloom's 15 December 2026 write-up counts 5,183 skills pointing at 2,692 names that anyone could register, most of them on PyPI (960) and npm (696)."
  - "Bloom registered 872 of the names itself as inert placeholders and says they drew more than 200,000 downloads in the first 48 hours. No malicious use has been reported."
  - "Defenders should inventory SKILL.md and AGENTS.md files on developer machines, pin every install command, and stop internal package names from falling through to public registries."
faq:
  - q: "What is skill rotsquatting?"
    a: "Skill rotsquatting is an AI supply chain risk named by Bloom Security in December 2026. An agent skill tells the agent to install a package, clone a repo, pull an image or fetch a URL whose name has been deleted, renamed or never existed. Whoever registers that name decides what the agent runs."
  - q: "How is rotsquatting different from slopsquatting?"
    a: "Slopsquatting bets on package names an AI model might hallucinate in the future, so it is probabilistic. Rotsquatting targets names that are already written into published skills and instruction files and can be registered today, which Bloom calls deterministic."
  - q: "What is Project Dibs?"
    a: "Project Dibs is Bloom Security's research programme on dangling references in AI agent tooling. It publishes its data in the GitHub repository bloom-security/project-dibs and on project-dibs.bloom.security, and it has two studies so far: Skill Rotsquatting and Instructed to Fail."
  - q: "How many AI agent skills are affected by rotsquatting?"
    a: "Bloom's blog counts 10,185 skills with a rotted reference and 5,183 skills pointing at 2,692 names anyone can register. The CSV in its GitHub repository lists 11,830 flagged references across 9,432 skills. Bloom marks the figures as pending validation."
  - q: "Did attackers exploit skill rotsquatting?"
    a: "No attack using these names has been reported. Bloom registered the names it could as clearly marked, inert placeholders, and the 200,000 downloads it reported in 48 hours measure how often agents pulled them, not harm done."
  - q: "Were Fortune 500 companies affected by skill rotsquatting?"
    a: "News coverage of the research, led by The Hacker News, says agents at Fortune 500 firms were among those that downloaded the placeholders. Bloom's own pages do not give a company count or explain how downloaders were identified."
  - q: "How do I check if my AI agent skills are affected?"
    a: "List every SKILL.md, AGENTS.md, CLAUDE.md and editor rules file your developers and agents use, extract each install command and URL, and check the names against the affected-skills.csv and affected-instruction-files.csv files in bloom-security/project-dibs. Then confirm each name still belongs to the owner you expect."
  - q: "What is the Instructed to Fail research?"
    a: "Instructed to Fail is Bloom's second Project Dibs study, published on 17 December 2026. It scanned agent instruction files such as AGENTS.md and CLAUDE.md in 858,951 public repositories and found 141 repos referencing 171 names that anyone can register."
---

One deleted GitHub account is still named in the install steps of 337 AI agent skills. Whoever registers that account name next decides what every one of those skills installs, and Bloom Security says it found thousands of names like it.

Skill rotsquatting is the name Bloom Security gives to this risk: an AI agent skill tells the agent to install a package, clone a repo, pull a container image or fetch a URL whose name is unregistered, abandoned or free to claim. The research, called Project Dibs and written up by Golan Myers on 15 December 2026, counts 2,692 such names that anyone could register. To prove agents really follow them, Bloom registered 872 names itself as inert placeholders, and it says they drew more than 200,000 downloads in the first 48 hours.

The data is public in the GitHub repository `bloom-security/project-dibs`, created on 16 December 2026, and news coverage started on 17 December. 

* TOC
{:toc}

## What is skill rotsquatting?

Skill rotsquatting is squatting on references that have rotted. A reference "rots" when the thing it names disappears or never existed, but the text pointing at it stays published.

An **agent skill** is a folder, usually built around a `SKILL.md` file plus scripts and manifests, that teaches an AI coding agent how to do one task. Many skills include a step such as "install this package" or "clone this repo", and agents such as Claude Code, Codex and Cursor follow it.

The problem is simple. If a skill says `pip install some-name` and nobody owns `some-name` on PyPI, the first person to register it controls the code the agent runs, with the permissions of the developer who launched the agent. Bloom's README puts it this way: the agent "silently executes a stranger's code".

<figure>
  <img src="/assets/images/experimental/skill-rotsquatting-ai-agent-supply-chain-attack-flow.svg" alt="Five-step flow from a published skill to a rotted reference, a claimed name and code running with user permissions." width="1200" height="675" loading="lazy">
  <figcaption>The attacker never touches the skill itself: claiming the dead name is enough. Data: Bloom Security, Project Dibs.</figcaption>
</figure>

### Rotsquatting vs slopsquatting vs typosquatting

**Slopsquatting** is registering package names that AI models tend to hallucinate, in the hope that a model suggests them later. **Typosquatting** is registering names one typo away from a popular package. **Dependency confusion** is publishing a public package with the same name as a company's internal one, so a misconfigured installer picks the public copy.

Bloom's distinction is that rotsquatting needs no guessing. The references are already shipped in real artifacts.

| Technique | What the attacker bets on | Certainty | Example trigger |
|---|---|---|---|
| Typosquatting | A human mistypes a name | Low | `reqeusts` instead of `requests` |
| Slopsquatting | A model hallucinates a name later | Probabilistic | Model invents a package in generated code |
| Dependency confusion | Installer prefers the public registry | Depends on configuration | Internal name published publicly |
| Skill rotsquatting | A published skill already names a free package | Deterministic, per Bloom | `SKILL.md` installs a deleted package |

## Who is behind Project Dibs?

Project Dibs is run by Bloom Security, which also runs AI agent monitoring; its runtime install figures below come from that monitoring. The skill rotsquatting post on the Bloom blog carries a single byline, Golan Myers, and the project site credits "Bloom Research".

Project Dibs has three public homes:

- The blog posts at `bloom.security/blog/skill-rotsquatting` (15 December) and `bloom.security/blog/instructed-to-fail` (17 December).
- The project site `project-dibs.bloom.security`, whose summary was updated on 17 December 2026.
- The GitHub repository `bloom-security/project-dibs`, created on 16 December 2026, which holds the flagged-name CSV files.

When this article was written the repository had 0 stars and 0 forks on the GitHub API and no licence file. 

<figure>
  <img src="/assets/images/experimental/skill-rotsquatting-ai-agent-supply-chain-timeline.svg" alt="Timeline of the Project Dibs releases from the 15 December blog post to news coverage on 17 December 2026." width="1200" height="675" loading="lazy">
  <figcaption>The research went from first post to wide coverage in two days. Data: Bloom Security, GitHub API, The Hacker News.</figcaption>
</figure>

## How Bloom found the rotted names

Bloom scanned skills from five public marketplaces and aggregators, which its blog names as LobeHub, skills.sh, agentskill.sh, claudemarketplaces.com and SkillsMP. It then ran a separate GitHub scan of 925,065 public repositories with at least 10 stars that had been pushed since October 2025. That scan found 1,093,159 skills in 65,279 repositories.

The checks covered far more than npm and PyPI. Bloom says later passes looked at raw GitHub URLs, GitHub Pages sites, jsDelivr and unpkg scripts, `docker run` and `docker pull`, Homebrew, cargo, gem, Go modules, editor extensions, MCP configs, `uvx`, `bunx`, `pnpm dlx` and Deno specifiers. Obvious placeholders such as `your-package-name` were dropped.

### The headline numbers

The marketplace scan alone found 3,749 dangling references in 3,526 skills, pointing at 1,610 distinct names. Combined with GitHub, Bloom counts 10,185 skills with a rotted reference and 5,377 distinct rotted names. Of those, 5,183 skills point at 2,692 names that anyone could register.

| Measure | Figure | Source |
|---|---|---|
| Skills analysed | 1.5M | Project site |
| Skills with a rotted reference | 10,185 | Blog |
| Names anyone can register | 2,692 | Blog |
| Names only the namespace owner can fill | 2,707 | Blog |
| Names Bloom claimed (npm 763, crates.io 93, Docker Hub 16) | 872 | Project site |
| Downloads of the placeholders in 48 hours | 200,000+ | Blog, project site |

The registerable names also sit in popular projects. Bloom says they appear in 56 GitHub repos with more than 1,000 stars and 11 with more than 10,000.

<figure>
  <img src="/assets/images/experimental/skill-rotsquatting-ai-agent-supply-chain-claimable-names.svg" alt="Bar chart of claimable names in agent skills by ecosystem, led by PyPI with 960 and npm with 696." width="1200" height="675" loading="lazy">
  <figcaption>Python and JavaScript registries hold more than half of the names anyone could claim. Data: Bloom Security blog, 15 December 2026.</figcaption>
</figure>

### Why the numbers do not all match

The CSV published in the GitHub repo uses a different snapshot. Its README lists 11,830 flagged references across 9,432 unique skills and 5,328 unique rotted names, with 3,816 marked registerable and 1,522 marked "Protected by Bloom". The project site labels its figures a research preview pending validation.

The differences look like different snapshot dates and units (references vs skills vs names); the CSV is the version you can check line by line.

## Why do agent skill references rot?

Bloom sorts dead references into four causes. Each one points at a different fix.

1. **Vanished.** The package or repo was deleted, renamed or unpublished. The largest single cluster is 337 skills that install companions from one deleted GitHub account.
2. **Misplaced.** The name exists, but in a private registry the agent's installer does not use. This is the classic dependency confusion pattern.
3. **AI slop.** The name never existed, probably because a model wrote the skill. Bloom counts 64 unpublished npm names starting with `ai-`, and 549 skills that reference packages under an `@anthropic` scope that, Bloom says, belongs to an unrelated npm account. Anthropic itself publishes under `@anthropic-ai`.
4. **Local.** The package is the repository itself, but a bare `pip install <name>` or `uv add <name>` goes to the public registry instead.

### What does an agent install in a month?

Bloom adds runtime numbers from its own agent monitoring. It says an average agent installs about 70 packages a month, and about 350 on developer endpoints. It also says 6% of install attempts it saw were for packages that did not exist on the registry in use.

That 6% is the part worth remembering. Each failed install is a name that someone else could make succeed.

## The proof of concept: 872 placeholders

Bloom did not stop at a list. Where a registry allowed it, Bloom registered rotted names as what its blog calls "inert, clearly-marked placeholders", so that nobody else could take them.

The project site lists 763 names claimed on npm, 93 on crates.io and 16 on Docker Hub. It reports more than 200,000 observed downloads across these placeholders in the first 48 hours after registration. One example on the project site is a Docker Hub image referenced by a skill in a repository with more than 36,000 stars, which Bloom says drew more than 6,500 downloads within days.

<figure>
  <img src="/assets/images/experimental/skill-rotsquatting-ai-agent-supply-chain-key-numbers.svg" alt="Four figures: 1.5 million skills analysed, 2,692 claimable names, 872 names claimed and over 200,000 downloads." width="1200" height="675" loading="lazy">
  <figcaption>A few hundred placeholder names were enough to draw six-figure download counts in two days. Data: project-dibs.bloom.security, figures pending validation.</figcaption>
</figure>

### Which registries cooperated?

Other registries refused placeholder registrations, even for research. According to the blog, Bloom emailed Docker Hub, npm, crates.io, PyPI and RubyGems, filed a GitHub support ticket, used the Open VSX process, and reported the VS Code Marketplace names to Microsoft's MSRC. Names are held on Docker Hub, npm and crates.io. On PyPI, RubyGems, GitHub, Open VSX and the VS Code Marketplace they are not, so some names in the public list are still claimable.

Bloom says it published the full list anyway, for transparency. That is a real trade-off: defenders get the data, and so does anyone else.

## Instructed to Fail: the same bug in AGENTS.md and CLAUDE.md

Bloom's second study, Instructed to Fail, published on 17 December 2026, applies the same idea to agent instruction files. These are files such as `AGENTS.md`, `CLAUDE.md`, `.cursor/rules` and `copilot-instructions.md` that tell a coding agent how to work in a repository.

Bloom scanned 858,951 public repositories with at least 50 stars and found 158,301 instruction files in 54,279 of them. It found 141 repositories referencing 171 names that anyone can register; 20 of those repositories have more than 1,000 stars and 5 have more than 10,000. Of the 171 names, 113 sit inside a command (72 npm, 31 PyPI and a handful of others) and 58 are URLs or domains the agent is told to read or call.

The sharpest example in the post is an `npx tsgo` command in a CRM with about 62,000 stars and three other projects, where Bloom says no package named `tsgo` existed. For a linter or type checker, Bloom notes, an attacker's package does not even need to do anything visible: exiting cleanly is enough to make a broken check look green.

Earlier work on this site covered a related trust problem, [hidden instructions planted in GitLab for its AI agent](/experimental/gitlab-hidden-ai-agent-instructions-work-items/). Instructed to Fail is the quieter version: the instructions are legitimate, only the names in them have died.

## Is anyone exploiting skill rotsquatting?

No. None of the sources report a malicious package registered under one of these names. Bloom's numbers describe how often agents pulled its own harmless placeholders.

The Fortune 500 detail needs the same care. Coverage led by The Hacker News on 17 December says agents at Fortune 500 firms were among the downloaders. Bloom's own blog and project site, which this article checked, give no company count and do not explain how downloaders were identified.

## How skill rotsquatting compares with earlier AI supply chain attacks

Rotsquatting is a new route into an old target: the developer workstation where an agent runs with real credentials. The cases below show how the same target has been reached in other ways.

| Case | How malicious code arrives | Needs the attacker to publish a fake? | Reported abuse |
|---|---|---|---|
| Skill rotsquatting (Bloom, Dec 2026) | A real skill names a dead package | No, only to claim a free name | None reported |
| Fake AI skills ([TrojanPony](/experimental/trojanpony-fake-ai-coding-skills-malware/)) | Attacker publishes malicious skills | Yes | Yes |
| Compromised real package ([Microsoft Agent Framework on PyPI](/experimental/microsoft-agent-framework-pypi-attack-1-26-1/)) | A trusted package release is poisoned | No, the real name is hijacked | Yes |
| Slopsquatting | Model invents a name, attacker registers it | Yes, a guessed name | Limited public cases |

The difference that matters is who does the work. In a fake-skill campaign the attacker has to get people to install something new. In rotsquatting the legitimate, popular skill does the persuading, and the attacker only fills an empty name.

## Who is affected and how to check your exposure

You are exposed if developers or automation in your organisation run AI coding agents that load third-party skills or obey instruction files from repositories they clone. The risk is highest on developer laptops and CI runners where agents can run install commands without approval.

To check exposure:

- Collect every `SKILL.md`, `AGENTS.md`, `CLAUDE.md`, `.cursor/rules` and `.claude/` file on developer endpoints and in your repositories.
- Extract each install command (`pip`, `uv`, `npm`, `npx`, `bunx`, `uvx`, `docker pull`, `brew`, `cargo`, `go install`) and each URL.
- Compare the names with `affected-skills.csv` and `affected-instruction-files.csv` in `bloom-security/project-dibs`. The skills CSV includes the skill path, its source marketplace, the host repository's stars, the ecosystem and the exact rotted name.
- For every name not on the list, confirm that it exists and that the owner is who the skill author meant.

## How to detect rotsquatting attempts

Bloom publishes no indicators of compromise or ATT&CK mappings, since no malicious use was observed. These behaviours follow from its findings.

### Log sources that matter

- **Package proxy and registry logs** (Artifactory, Nexus, a supply-chain firewall): requests for packages that do not exist, and first-time installs of packages published in the last few days.
- **Endpoint process telemetry**: agent processes (the CLI or editor running the agent) spawning `npx`, `uvx`, `pip`, `docker` or `curl | bash`, especially for names never seen before in your fleet.
- **DNS and proxy logs**: lookups for domains named in skills that were unregistered and have just been registered.
- **Internal-name leakage**: any request for an internal package name that reaches a public registry, which Bloom specifically recommends alerting on.

In ATT&CK terms, our own mapping (not Bloom's) is T1195.001, Supply Chain Compromise: Compromise Software Dependencies and Development Tools, followed by whatever the claimed package then runs.

## What defenders should do now

Bloom's recommendations split between skill authors and security teams. In priority order:

1. **Inventory skills and instruction files** on every endpoint that runs an AI agent, and scan the inventory continuously, not once.
2. **Put a supply-chain firewall in front of agents** that holds newly appearing packages for review before they can be installed.
3. **Configure private registries on every endpoint** so internal names never fall through to npm or PyPI, and alert when one does.
4. **Hold your own names publicly.** Scope internal packages to a namespace your organisation also owns on the public registry.
5. **Pin everything in skills you write**: exact versions, tags or commits, and URLs you control. Never reference internal packages or domains in a skill that may leave the organisation.
6. **Test every skill on a clean machine** before publishing and on each update, so a dead reference fails for you first.
7. **Review changes to instruction files like CI workflows.** Bloom suggests treating them as a list of things to be fetched.
8. **Set usage policies** for which skills are allowed, which commands may run without approval, and which registries agents may use.

## Open questions

Several things the sources do not answer:

- **Who downloaded the placeholders.** Bloom does not say how many of the 200,000 downloads came from AI agents, registry mirrors, CI systems or security scanners.
- **The Fortune 500 claim.** It appears in news coverage, but Bloom's pages give no number and no method.
- **Which figures are final.** The blog, the repository CSV and the project site give different counts, and the site marks them as pending validation.
- **The names still open.** Names on PyPI, RubyGems, GitHub, Open VSX and the VS Code Marketplace were not held, and the full list is public. Whether those registries will reserve them is not yet known.

## The bottom line

Skill rotsquatting turns forgotten names into a delivery route: a popular, honest skill points at a package that no longer exists, and whoever registers it gets code execution on developer machines. Bloom's placeholders drew more than 200,000 downloads in 48 hours without any attack. Inventory your skills and instruction files, pin what they install, and make sure your own package names cannot be claimed by someone else.

## Sources

- [Skill Rotsquatting, Bloom Security blog (Golan Myers, 15 December 2026)](https://bloom.security/blog/skill-rotsquatting)
- [Instructed to Fail, Bloom Security blog (17 December 2026)](https://bloom.security/blog/instructed-to-fail)
- [Project Dibs project site](https://project-dibs.bloom.security/)
- [bloom-security/project-dibs on GitHub (README and skill-rotsquatting README, read via the GitHub API)](https://github.com/bloom-security/project-dibs)
- [Bloom Security Details Rotsquatting Risk in AI Agent Tooling, Let's Data Science (17 December 2026)](https://letsdatascience.com/news/bloom-security-details-rotsquatting-risk-in-ai-agent-tooling-d79b4e14)
- [Agents at large firms downloaded 200,000 planted packages in 48 hours, AI Matter (17 December 2026)](https://aimatter.in/2026/12/17/agents-at-large-firms-downloaded-200-000-planted-packages/)
- [AI Agents at Fortune 500 Firms Download Researcher-Planted Packages, The Hacker News (as cited by the two reports above)](https://thehackernews.com/2026/12/ai-agents-at-fortune-500-firms-download.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
