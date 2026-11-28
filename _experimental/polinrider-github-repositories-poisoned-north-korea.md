---
title: "PolinRider: 7,609 GitHub Repos Poisoned Under Real Names"
short_title: "PolinRider"
description: "PolinRider rewrote real developers' GitHub commits to hide a blockchain-controlled loader. Apiiro counts 7,609 poisoned repos across 2,330 accounts."
date: 2026-11-28
order: 36
image: /assets/images/experimental/polinrider-github-repositories-poisoned-north-korea.png
image_alt: "PolinRider campaign poisoning GitHub repositories by rewriting real developers' commits with a hidden Ethereum-controlled loader"
tags: [PolinRider, GitHub security, supply chain attack, Contagious Interview, North Korea, incident response, developer security]
tldr:
  - "PolinRider is a supply chain campaign that uses stolen GitHub access to rewrite commits developers already made, hiding a malware loader inside their own projects under their own names."
  - "Apiiro, as reported by The Hacker News, counts at least 7,609 poisoned repositories across 2,330 accounts, and says 86% belong to established personal accounts, not throwaways."
  - "The loaders read their next instructions from Ethereum transactions, then fetch further code from a server. SafeDep says the exact nature of the latest payloads remains unknown."
  - "Researchers assess PolinRider as a sub-cluster running alongside the North Korea-linked Contagious Interview campaign. If you are hit, clean the machine that pushes code and rotate GitHub tokens first."
faq:
  - q: "What is PolinRider?"
    a: "PolinRider is a malware campaign that plants hidden loaders in public GitHub repositories, usually by rewriting the victim's existing commits with stolen access. Researchers link it to the North Korea-associated Contagious Interview activity that targets developers."
  - q: "How many GitHub repositories are infected by PolinRider?"
    a: "Apiiro puts the lower bound at 7,609 repositories owned by 2,330 accounts. Narrower counts exist for single loader variants: SafeDep found 375 repositories with a Python loader and, in a 28 November update, 528 with a TypeScript loader. StepSecurity found the JavaScript api.js variant in 576 repositories it checked."
  - q: "Does cloning a PolinRider repository infect my computer?"
    a: "According to SafeDep, StepSecurity and Computing.net, cloning alone runs nothing. The loader runs when you build, test or start the project, for example through pytest, an npm build script or a VS Code task that runs when the folder opens."
  - q: "How do I check if my repository has PolinRider?"
    a: "Look for unusually long lines or runs of hundreds of spaces or tabs before code in config files, unexpected utils modules or conftest.py files, build scripts prefixed with 'node api.js', and code that queries Ethereum APIs. Review force-push events in your history and PRs, not only the final diff."
  - q: "Is PolinRider linked to North Korea?"
    a: "The Hacker News reports that researchers assess PolinRider as a sub-cluster operating in parallel with Contagious Interview, a long-running North Korea-linked campaign against developers. No source gives a formal confidence level, and the SafeDep and StepSecurity posts do not make the attribution themselves."
---

Your GitHub history says you wrote it. Same author, same commit message, same date. But somebody rewrote that commit with a stolen token and slipped a malware loader inside, hidden behind hundreds of blank characters so the diff looks empty.

PolinRider is a supply chain campaign that poisons real developers' GitHub repositories by rewriting their existing commits to include a hidden loader controlled through the Ethereum blockchain. Apiiro, as reported by The Hacker News on 26 November 2026, counts at least 7,609 affected repositories across 2,330 accounts.

<figure>
  <img src="/assets/images/experimental/polinrider-github-repositories-poisoned-north-korea-by-the-numbers.svg" alt="Four headline figures for PolinRider, including 7,609 poisoned repositories across 2,330 GitHub accounts." width="1200" height="675" loading="lazy">
  <figcaption>Apiiro counts at least 7,609 poisoned repositories, and 86% sit on established personal accounts (Apiiro, via The Hacker News).</figcaption>
</figure>

## What is PolinRider?

PolinRider is the name researchers use for a family of loaders, in Python, JavaScript and TypeScript, planted in public repositories to infect anyone who builds or tests them. The Hacker News reports it is assessed to be a sub-cluster operating in parallel with Contagious Interview, the long-running North Korea-linked campaign that lures developers with fake job interviews.

That attribution comes from researchers quoted in news coverage. The primary SafeDep and StepSecurity posts describe the malware without naming a state actor, and no source gives a formal confidence level.

What makes PolinRider different is where the code lives. It is not in a fake package on npm or PyPI. SafeDep says plainly: "No package on PyPI or npm carries it." The loader sits inside genuine projects owned by genuine people.

## How big is the PolinRider campaign?

The counts come from different researchers measuring different things, so they should not be added together.

| Measure | Count | Source |
|---|---|---|
| Poisoned repositories (lower bound) | 7,609 across 2,330 accounts | Apiiro, via The Hacker News |
| Repos on established personal accounts | 86% (6,541) | Apiiro, via The Hacker News |
| Loader pushed between 27 Oct and 6 Nov 2026 | 2,040 repos | Apiiro, via The Hacker News |
| Python loader variant | 375 repos, 260 accounts | SafeDep |
| TypeScript loader variant (28 Nov update) | 528 repos | SafeDep |
| JavaScript api.js variant, of 622 checked | 576 repos, 311 accounts | StepSecurity |

Apiiro's Shmulik Cohen told The Hacker News: "These are real developers, not throwaway accounts." Named victims include Neutralinojs, InstaWP Connect and fxhash.

<figure>
  <img src="/assets/images/experimental/polinrider-github-repositories-poisoned-north-korea-loader-variants.svg" alt="Bar chart of repositories found for the JavaScript, TypeScript and Python PolinRider loader variants." width="1200" height="675" loading="lazy">
  <figcaption>Each loader variant has been counted by different researchers on different scopes, so these figures should not be added together.</figcaption>
</figure>

## How does PolinRider infect repositories?

Researchers describe several routes, all ending with malicious code in a trusted repository.

**Rewriting history.** According to Apiiro, the worm uses stolen GitHub access to rewrite commits the developer already made, keeping the author, message and date. StepSecurity found a script on infected Windows machines that amends the latest commit with the payload and force-pushes it. One victim reported that a GitHub token taken from a VS Code sign-in was used to rewrite every repository they could reach.

**Hiding in plain sight.** The JavaScript variant sits after more than 300 tab characters at the end of files such as `jest.config.js` and `postcss.config.js`, and build scripts are prefixed with `node api.js &&`. StepSecurity notes that in GitHub's diff view the added line looks empty. The Python variant hides in a small `utils` package or in `conftest.py`, so it runs when tests run.

**Poisoned pull requests.** An account named Eternity0207 opened 217 pull requests to open source projects, including AsyncAPI, CircuitVerse, Open Food Facts and Jaeger. StepSecurity says malicious commits were force-pushed onto open PR branches, stayed for 30 to 40 minutes, then were replaced by clean commits reusing the same message. None of the 145 merged PRs contained the loader, but CircuitVerse maintainers confirmed it ran in their CI and deleted 40 installers. GitHub suspended the account on 25 November.

**Fake job tasks.** StepSecurity also tied the loader family to fake recruiter lures, including a take-home project with a copied Tailwind plugin and a HuntRole VS Code extension later removed from the Marketplace.

## Why does it use the Ethereum blockchain?

The loaders do not hard-code their server. SafeDep found that the Python loader reads the newest transaction from a specific Ethereum wallet through public APIs, decodes JavaScript stored in that transaction and runs it with Node.js. Later stages read a server address from another wallet's transactions and download further code.

This "dead drop" design (MITRE ATT&CK T1102.001, as SafeDep's earlier analysis maps it) means operators can switch servers by posting a new transaction, and takedowns of a single server do not stop the loader. SafeDep and StepSecurity both list five server addresses used by one wallet since 4 September 2026.

<figure>
  <img src="/assets/images/experimental/polinrider-github-repositories-poisoned-north-korea-attack-chain.svg" alt="Six-stage flow showing how PolinRider rewrites commits and fetches code through an Ethereum dead drop." width="1200" height="675" loading="lazy">
  <figcaption>The chain runs from stolen GitHub access to Ethereum-delivered code, and cloning alone triggers nothing until a build, test or start.</figcaption>
</figure>

## What does the PolinRider payload do?

Here the honest answer is: nobody is fully sure. SafeDep says the exact nature of both current second-stage payloads remains unknown, because no live copies were captured. Cohen told The Hacker News one of them is most likely a remote-access tool, based on an earlier decoded version.

Earlier waves were clearer. SafeDep's September analysis documented a stealer that took environment secrets, browser passwords, cookies and wallet extension data. StepSecurity cites victims who say the stealer read macOS keychain entries and modified editor apps so the loader restarts.

## What sources disagree on

- **Does cloning infect you?** The Hacker News describes infection when developers clone or fork projects. Computing.net, SafeDep and StepSecurity are more precise: cloning runs nothing, and the loader runs on build, test or start.
- **Server lists.** The Hacker News lists one server that StepSecurity ties to a different wallet.
- **Origin date.** Blockchain traces cited by OpenSourceMalware reach back to February 2025, while the wallets in the current wave were first active in mid-2026.

## How do you detect PolinRider?

Detection guidance from SafeDep and StepSecurity, summarised:

1. **Search your repos.** Look for lines over 1,000 characters, long runs of spaces or tabs before code, `node api.js &&` or `node init &&` in package.json scripts, unexpected `utils` modules or `conftest.py` files, and code calling Ethereum APIs.
2. **Read the history, not the diff.** Check `git log` for author and committer mismatches and review force-push events on your branches and incoming pull requests.
3. **Check VS Code tasks.** Look for `runOn: folderOpen` in `.vscode/tasks.json` and odd "font" files such as `.lkf`.
4. **Check hosts.** StepSecurity and SafeDep list process and file indicators, such as detached `node` processes and a hidden `~/.node_modules` folder. Use their posts for the full lists.
5. **Watch egress.** Build steps that query Ethereum RPC endpoints and then connect to a bare IP address are a strong signal.

## What should you do if you are affected?

Clean the machine that pushes code first, not just the repository: a cleaned repo will be re-poisoned from an infected laptop. Then rotate GitHub tokens from a clean machine, followed by npm, SSH, cloud keys, browser-saved passwords and wallets.

For maintainers, require approval for workflows from outside contributors, require review of the most recent push before merge, and turn off automatic VS Code tasks. The same lesson about stolen GitHub tokens runs through our analysis of the [1Password breach](/experimental/1password-breach-stolen-github-token/), and the fake-tool angle mirrors [TrojanPony's poisoned AI coding skills](/experimental/trojanpony-fake-ai-coding-skills-malware/).

## The bottom line

PolinRider turns GitHub's trust signals against developers: real accounts, real history and empty-looking diffs. A commit that carries your name is no longer proof that you wrote it. Review force-pushes, protect the tokens on developer machines, and treat any project you build as code you are running with your own credentials.

## Sources

- The Hacker News, [North Korea-Linked PolinRider Poisons Over 7,600 GitHub Repositories to Spread Malware](https://thehackernews.com/2026/11/north-korea-linked-polinrider-poisons.html), 26 November 2026
- SafeDep, [PolinRider Python loader using Ethereum calldata](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata), 24 November 2026, updated 28 November 2026
- SafeDep, [PolinRider switches to Ethereum C2](https://safedep.io/polinrider-ethereum-c2-github-repositories/), 30 September 2026
- StepSecurity (Owais Shaikh), [PolinRider malware in open source pull requests](https://www.stepsecurity.io/blog/polinrider-malware-open-source-pull-requests), 26 November 2026
- StepSecurity (Owais Shaikh), [AccuraSoftHire fake interviews target developer machines](https://www.stepsecurity.io/blog/accurasofthire-fake-interview-developer-machines), 13 November 2026
- Computing.net, [North Korea-linked hackers use Ethereum wallets to steer malware hidden in GitHub code](https://computing.net/north-korea-linked-hackers-use-ethereum-wallets-to-steer-malware-hidden-in-github-code/), 27 November 2026
- Dataconomy, [North Korean PolinRider poisons 7,600 GitHub repositories](https://dataconomy.com/2026/11/27/north-korean-polinrider-poisons-7600-github-repositories/), 27 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
