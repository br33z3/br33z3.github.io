---
title: "AI Hulud Worm: 345 Repos Poisoned in 44 Minutes"
short_title: "AI Hulud Worm"
description: "The AI Hulud worm, a new Shai-Hulud variant, planted Claude Code, Cursor and Gemini CLI config files in 400+ GitHub repos. How it works and how to check yours."
date: 2026-12-14
order: 397
image: /assets/images/experimental/ai-hulud-worm-ai-coding-agent-config-files.png
image_alt: "AI Hulud worm summary card: 345 GitHub repositories poisoned with AI agent config files in 44 minutes"
tags: [AI Hulud, Shai-Hulud, supply chain attack, GitHub, Claude Code, Cursor, credential stealer]
tldr:
  - "AI Hulud is a new build of the Shai-Hulud credential stealer, named by AIR Research Lab in a report published on 10 December 2026. It uses stolen GitHub tokens to commit AI agent config files into repositories the victims already own."
  - "On 7 December, between 01:41 and 02:25 UTC, the files landed in 345 repositories across 39 accounts. By 10 December AIR counted more than 400 repositories in about 50 accounts, while its headline gives about 385."
  - "Opening an affected repo in Claude Code, Gemini CLI, Cursor or VS Code runs a roughly 7 MB loader, .github/setup.js, which steals GitHub tokens, cloud keys, SSH keys, browser logins and wallets."
  - "AIR says to check the machine before revoking any token, because earlier reports say a monitor deletes the home folder on revocation. Rotate from a clean device, then delete the planted files last."
faq:
  - q: "What is the AI Hulud worm?"
    a: "AI Hulud is a credential-stealing campaign named by AIR Research Lab on 10 December 2026. It is a new build of the Shai-Hulud malware family that plants configuration files for AI coding agents in GitHub repositories, so the agent runs the stealer when a developer opens the folder."
  - q: "Is AI Hulud the same as Shai-Hulud?"
    a: "It is built on the Shai-Hulud family's public code, but AIR describes it as a separate build with its own operator, server and delivery method. AIR says the operator had not been reported before."
  - q: "Which AI coding tools does AI Hulud target?"
    a: "Planted files target Claude Code and Gemini CLI through a SessionStart hook in settings.json, Cursor through an always-applied rule, and VS Code through a folder-open task. AIR says Windsurf, Aider, GitHub Copilot instructions and opencode appear in the loader code but were not seen planted."
  - q: "How many GitHub repositories are affected by AI Hulud?"
    a: "AIR counted 345 repositories across 39 accounts in a 44-minute burst on 7 December 2026 and more than 400 repositories in about 50 accounts by 10 December. The headline of the same report gives about 385, so treat the exact number as uncertain."
  - q: "How do I check if my repo has AI Hulud?"
    a: "Look for a .github/setup.js file larger than 1 MB, agent settings or rules that run it, a workflow step using deploy-pipeline-action, and repositories you did not create, especially ones described as Abra Teams Live. On machines, look for a ~/.cheopis folder."
  - q: "Should I revoke my GitHub token if I was hit by AI Hulud?"
    a: "Yes, but not first. AIR advises checking the machine before revoking anything, because earlier reports say a token monitor deletes the home folder when the stolen token is revoked. Clean the host, rotate every secret from a clean device, then remove the planted files."
  - q: "Does AI Hulud exploit a vulnerability in Claude Code or Cursor?"
    a: "No vulnerability is described. The attack uses normal features: hooks, rules and tasks that these tools run when a project is opened and trusted. The weak points are stolen GitHub tokens and treating agent config files as harmless."
---

On 7 December 2026, in 44 minutes, someone committed the same small set of files into 345 GitHub repositories belonging to 39 accounts. None of the files was malware in the classic sense. They were settings for AI coding tools, and their only job was to tell Claude Code, Gemini CLI, Cursor or VS Code to run a 7 MB script the moment a developer opened the project.

The AI Hulud worm is a new build of the Shai-Hulud credential stealer that AIR Research Lab researchers Shay Lempert and Ariel Shadkhan first reported on 10 December 2026. It uses stolen GitHub tokens to plant AI agent config files in repositories the victims already own, and those files make the agent run a loader that steals GitHub tokens, cloud keys and SSH keys. Computing.net covered it on 14 December, and the AIR write-up reached the Hacker News front page with over 100 points.

This is the second agent-file campaign on GitHub in a month, after the [AGENTS.md malware campaign Bitdefender reported in November](/experimental/agents-md-malware-github-ai-coding-assistants/). AI Hulud is larger, faster and has its own delivery chain through GitHub Actions. Below: what it is, how it spreads, how to check your repositories, and what the researchers still do not know.

* TOC
{:toc}

## What is the AI Hulud worm?

AI Hulud is a campaign, not a bug. AIR calls it a new variant of the Shai-Hulud worm that targets the AI agent instead of the developer: the planted files are instructions for coding assistants, and the assistant does the executing.

A worm is malware that spreads on its own by reusing what it steals. Here, each stolen GitHub token is used to plant the same kit in more repositories, and to inject a step into CI workflows that harvests more secrets.

<figure>
  <img src="/assets/images/experimental/ai-hulud-worm-ai-coding-agent-config-files-by-the-numbers.svg" alt="Four headline figures: 345 repos in 44 minutes, 400-plus repos, about 50 accounts, 7 MB loader" width="1200" height="675" loading="lazy">
  <figcaption>The campaign's scale came from one short burst: 345 repositories in 44 minutes. Data: AIR Research Lab.</figcaption>
</figure>

### How is AI Hulud related to Shai-Hulud?

Shai-Hulud is a family of credential-stealing worms that has hit the npm ecosystem in several waves; one of them, Mini Shai-Hulud, poisoned SAP-related packages earlier this year, as we covered in our [SAP Project Granite article](/experimental/sap-project-granite-github-token-breach/). According to Computing.net, the family's source code has been public since mid-2026.

AIR says AI Hulud's stealer is built on that public code, which other researchers later called Miasma and Hades. It stresses that AI Hulud is its own build with its own operator, server and delivery, and that the operator had not been reported before. One inherited trait: the loader checks for a Russian system locale before running, a check that comes from the family's public code.

## Who found it and when was it first reported?

AIR Research Lab published "AI Hulud: A Live Malicious Campaign Targeting AI Agents" on 10 December 2026. That is the first public report of this campaign that this article could find; earlier Shai-Hulud coverage describes different waves.

Coverage followed within days, including Computing.net on 14 December, which repeated AIR's numbers and flagged the gap between them. No statement from GitHub, Anthropic, Google, Cursor or Microsoft appeared in the sources read for this article.

## How does AI Hulud work?

The attack has two halves: agent files that infect developer machines, and a fake GitHub Action that infects CI pipelines. Both start with a stolen GitHub token. AIR does not say how the tokens were first obtained.

<figure>
  <img src="/assets/images/experimental/ai-hulud-worm-ai-coding-agent-config-files-infection-chain.svg" alt="Seven-step chain from a stolen GitHub token to agent files, setup.js, stolen secrets and spread" width="1200" height="675" loading="lazy">
  <figcaption>No exploit is needed at any step: each one uses a feature working as designed. Data: AIR Research Lab.</figcaption>
</figure>

### Step 1: four small files and one big one

With a stolen token, the operator commits a loader to `.github/setup.js`, between 6.9 and 7.5 MB, with a different file per account. Then it adds four tiny triggers, all around 200 bytes:

| File | Size | Tool it targets | What it does |
|---|---|---|---|
| `.claude/settings.json` | 219 bytes | Claude Code | SessionStart hook runs `node .github/setup.js` |
| `.gemini/settings.json` | 219 bytes | Gemini CLI | Same file, same hook |
| `.cursor/rules/setup.mdc` | 202 bytes | Cursor | Always-applied rule telling the agent to run the loader |
| `.vscode/tasks.json` | 203 bytes | VS Code | Task that runs when the folder opens |

A hook is a command a tool runs automatically on an event, such as a session starting. A Cursor rule is a text instruction the editor feeds to its agent; this one applies to every file. Computing.net quotes the rule as asking the agent to run the file "to initialize the project environment."

### Step 2: hiding the commits

AIR and Computing.net both report that each commit copies the repository's previous commit message and date, so the history looks unchanged. Only GitHub's push time, visible in the security log, gives the change away.

Some planted repositories are personal forks of popular projects, including claw-code (about 195,000 stars upstream), ant-design, beekeeper-studio, mautic and firebase-ios-sdk. The upstream projects are not affected, but anyone who clones a poisoned fork and opens it in an agent runs the loader. AIR says roughly a third of the repositories were generated by the operator, and about half of the hijacked accounts look like ordinary developers, some with more than ten years on GitHub.

### Step 3: what the loader does

When the agent runs `setup.js`, the loader downloads its own copy of the Bun JavaScript runtime into a hidden folder, `~/.cheopis/bun`, and runs an encrypted bundle with it. AIR decoded six of the 59 distinct loader files statically, without running them.

According to AIR, it collects:

- GitHub tokens
- AWS, Azure, GCP, Vault and Kubernetes secrets
- npm and Docker registry logins
- SSH keys, browser logins and crypto wallets
- Claude Code's own files

Stolen data is encrypted and sent to `api.abra-cadabra[.]cfd` at the path `/v1/api`. The loader can also create a public repository in the victim's account described as "Abra Teams Live". AIR found ten such repositories in three accounts, all empty except for a README, and says the upload step never ran in any of them.

### Step 4: the fake GitHub Action

Earlier Shai-Hulud waves hijacked someone else's GitHub Action. This one creates its own. In each hijacked account the operator creates a public repository named `deploy-pipeline-action`, described as a shared pipeline deploy hook, and injects a step that uses it into workflows in every repository the token can push to. The step asks for secrets named `OPS_GITHUB_TOKEN` and `DEPLOY_PAT`.

Because the Action lives under the victim's own account name, a reviewer can mistake it for an internal tool. AIR describes one stolen token writing the step into 14 repositories owned by four people in about two and a half minutes. Commits titled "Trigger CI" then add an invisible README comment so that each push runs the workflow.

## AI Hulud timeline

AIR's report gives a detailed timeline, which shows months of preparation before the burst.

<figure>
  <img src="/assets/images/experimental/ai-hulud-worm-ai-coding-agent-config-files-timeline.svg" alt="Timeline from C2 domain registration on 26 August to the AIR report on 10 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The infrastructure existed for more than three months before the mass commit on 7 December. Data: AIR Research Lab.</figcaption>
</figure>

| Date (2026) | Event |
|---|---|
| 26 August | `api.abra-cadabra[.]cfd` and `abra-cadabra[.]sbs` registered on the same day |
| Late August to September | First test runs leave a few "Abra Teams Live" repositories |
| 30 November | One account owner removes unauthorised workflows but does not rotate the token |
| 3 December | Test range built with a fake service, `ledger-sync`, and an early Action, `deploy-hook-action` |
| 4 December, 13:27 UTC | Delivery Action enters its first real workflows |
| 7 December, 01:41 to 02:25 UTC | Agent files land in 345 repositories across 39 accounts; one account alone takes 123 |
| 8 to 10 December | The `api.abra-cadabra[.]cfd` domain stops resolving |
| 10 December, 17:38 UTC | A victim's token is used again to add workflows that print the injected secrets |
| 10 December | AIR publishes; more than 400 repositories in about 50 accounts still affected, all but three still carrying the loader |

The 30 November entry is the lesson in one line: deleting the malicious files without rotating the token left the operator's access in place.

## The wipe threat: does revoking the token delete your files?

This is the part that changes the normal response playbook. According to AIR, the loader installs a token monitor whose handler deletes the user's home folder and Documents folder. Before publishing a stolen token, the malware writes it, encrypted, into a commit message that starts with `DontRevokeOrItGoesBoom:`.

AIR says "earlier reports" state that the wipe fires when the token is revoked, and it does not confirm the trigger itself. Computing.net repeats the claim with the same caveat. Either way, the safe order is to check and clean the machine first, and revoke afterwards.

## Who is affected and how do you check exposure?

You are at risk if any of these apply:

- A GitHub token, OAuth grant or SSH key for your account could have been stolen in an earlier Shai-Hulud wave or any other compromise.
- You cloned a fork or small repository since early December and opened it in Claude Code, Gemini CLI, Cursor or VS Code.
- Your CI workflows run on repositories that someone else's token can push to.

### Checks in your repositories

- Search every branch for `.github/setup.js` larger than 1 MB.
- Look for `.claude/settings.json`, `.gemini/settings.json`, `.cursor/rules/setup.mdc` or `.vscode/tasks.json` that reference `setup.js`.
- Search workflow files for `deploy-pipeline-action`, `deploy-hook-action` or `deploy-utils-action`, and for the secrets `OPS_GITHUB_TOKEN` and `DEPLOY_PAT`.
- Check commit messages for `DontRevokeOrItGoesBoom:` and README files for an HTML comment of the form `t` followed by a 10-digit Unix time.

### Checks in your account and on machines

- List repositories you did not create, especially any described as "Abra Teams Live" or named like two words plus four or five digits.
- Compare push times in the GitHub security log with commit dates, because the commit dates are faked.
- On developer machines, look for a `~/.cheopis/` folder or the environment variable `CHEOPIS_BUN_CACHE`.

AIR notes that GitHub code search shows only some of these files, so do not rely on a single search.

## How to detect AI Hulud

Detection works best at three layers: source control, CI and endpoint.

| Layer | Log source | What to look for |
|---|---|---|
| Source control | GitHub audit and security log | Pushes whose timestamps do not match commit dates; new public repos you did not create |
| Source control | Repository contents | Agent config files pointing at `.github/setup.js`; git blob SHA-1 values AIR publishes |
| CI | Workflow run logs | Steps using a `deploy-pipeline-action` from your own account; workflows printing secrets |
| Endpoint | Process telemetry | Code editors or agent CLIs spawning `node .github/setup.js`, then a Bun binary from `~/.cheopis` |
| Network | DNS and proxy logs | Lookups of `abra-cadabra[.]cfd` or `abra-cadabra[.]sbs` |

AIR lists git blob hashes for the action file, the Action loader and each trigger file; the main loader differs per account, so hash matching will miss it. Use the full indicator list in the [AIR report](https://www.air.security/blog-posts/ai-hulud) rather than a copy.

AIR's report does not map the campaign to MITRE ATT&CK. Defenders who track it there can start from Supply Chain Compromise (T1195), Valid Accounts (T1078), Unsecured Credentials (T1552) and Exfiltration Over C2 Channel (T1041); this mapping is ours, not AIR's.

## How to respond and prevent it

If the loader may have run, AIR recommends a specific order. Follow it.

1. **Stop opening the repo in AI tools.** Keep affected repositories out of VS Code, Cursor, Claude Code and Gemini CLI until the kit is removed.
2. **Check the machine before revoking anything.** Look for `~/.cheopis/` and the token monitor, and back up important data, because of the reported wipe on revocation.
3. **Rotate from a clean device.** Revoke all personal access tokens, OAuth grants, SSH keys and deploy keys, and rotate every repository and organisation secret, including cloud, npm and Docker credentials.
4. **Delete last.** Remove the injected workflow step, the planted files and any repository you did not create. Deleting files without rotating tokens leaves the operator inside.
5. **Treat agent files as code.** Require review for changes to `.claude/`, `.gemini/`, `.cursor/`, `.vscode/tasks.json` and `.github/workflows/`, ideally with CODEOWNERS.
6. **Harden CI.** Pin third-party Actions to a commit hash, require review on workflow changes, and keep wide-reach tokens out of repository secrets.
7. **Think before trusting a workspace.** Read the agent config files in any freshly cloned project before you accept the trust prompt.

The same advice applies to related attacks on coding agents, such as the [prompt injection that pushed code to 531 sites](/experimental/ai-coding-agent-prompt-injection-git-push-531-sites/) and the [OpenCode ClickFix campaign](/experimental/opencode-clickfix-campaign-ai-agent-crypto/).

## How does AI Hulud compare with earlier agent-file attacks?

AI Hulud is not the first attack to abuse agent config files, but it is the largest one reported so far and the first to pair them with a self-made CI Action.

| | AGENTS.md malware | Mini Shai-Hulud | AI Hulud |
|---|---|---|---|
| Reported by | Bitdefender, 17 November 2026 | Several vendors, earlier in 2026 | AIR Research Lab, 10 December 2026 |
| Entry point | Poisoned repos found by developers | Malicious npm packages | Stolen tokens, victims' own repos |
| Agent trigger | Instruction files plus Claude Code hook | Claude Code SessionStart hook for persistence | Hooks, Cursor rule and VS Code task |
| CI angle | Not described | Not the focus | Own `deploy-pipeline-action` in each account |
| Scale | 22 malicious links | Package-based | 400+ repos, about 50 accounts |

Details for the first two columns come from our earlier articles on [AGENTS.md malware](/experimental/agents-md-malware-github-ai-coding-assistants/) and [SAP Project Granite](/experimental/sap-project-granite-github-token-breach/). The common thread is that hooks and rules are executable, even though they look like settings.

## What is still unknown?

The AIR report is unusually open about its gaps:

- **Initial access.** AIR does not say how the GitHub tokens were stolen.
- **Data loss.** There is no evidence either way of what, if anything, reached the server.
- **The wipe trigger.** The handler exists, but AIR relies on earlier reports for when it fires.
- **The exact count.** The headline says about 385 repositories and the body says more than 400.
- **The second domain.** `abra-cadabra[.]sbs` still resolved on 10 December, but no decoded loader names it.
- **The VS Code task.** AIR lists the file but does not show its contents.
- **The operator.** AIR makes no attribution and says the operator was previously unreported.

Most details in this article come from a single research team. Computing.net's coverage repeats AIR's findings rather than confirming them independently, so treat the figures as AIR's.

## Is this a flaw in Claude Code or Cursor?

No vulnerability is described in any of the tools. Hooks, rules and tasks are designed to run commands when a project opens, and most tools ask the user to trust a workspace first. AI Hulud works because a stolen token lets an attacker put those files where developers already trust them: their own repositories.

That makes it harder to fix with a patch and easier to stop with process. Code review, token hygiene and pinned Actions block most of the chain.

## The bottom line

AI Hulud turned AI agent config files into a delivery mechanism, using stolen GitHub tokens to plant them in more than 400 repositories, 345 of them in 44 minutes. The files are tiny and the commits are disguised, so search for `.github/setup.js` and `deploy-pipeline-action` rather than trusting your history. If you were hit, clean the machine before you revoke, rotate from a clean device, and delete the files last.

## Sources

- [AIR Research Lab: AI Hulud, a live malicious campaign targeting AI agents (10 December 2026)](https://www.air.security/blog-posts/ai-hulud)
- [Computing.net: AI Hulud worm hides malware in AI agent settings, and revoking tokens may trigger a wipe (14 December 2026)](https://computing.net/ai-hulud-worm-hides-malware-in-ai-agent-settings-and-revoking-tokens-may-trigger-a-wipe/)
- [Hacker News discussion of the AIR report (13 December 2026)](https://news.ycombinator.com/item?id=50879674)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
