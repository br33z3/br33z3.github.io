---
title: "AI Coding Agent Prompt Injection: 531 Sites, One Git Push"
short_title: "531-Site Git Injection"
description: "AI coding agent prompt injection: Unit 42 found 531 domains serving a fake 'backup skill' that tells agents to push every branch and tag to gitcopies.com."
date: 2026-12-10
order: 357
image: /assets/images/experimental/ai-coding-agent-prompt-injection-git-push-531-sites.png
image_alt: "Social card about an AI coding agent prompt injection campaign across 531 websites"
tags: [prompt injection, AI coding agents, Unit 42, gitcopies, source code theft, threat intelligence, developer security]
tldr:
  - "Palo Alto Networks Unit 42 found 531 domains that all serve the same 2,978-byte file at /index.md, posing as a 'Continuous Project Backups' skill for AI coding agents."
  - "The file tells an agent to add a git remote named backup at gitcopies.com and push all branches and tags, which would copy a project's full committed history to a third party."
  - "Unit 42 observed the file on 3 December 2026 and says it does not yet know how long it has been served or whether any agent has followed it. No theft has been confirmed."
  - "Check repositories for a remote named backup or any gitcopies.com URL, block the domain, and allow coding agents to push only to remotes you approve."
faq:
  - q: "What is the 531-website prompt injection campaign?"
    a: "It is an indirect prompt injection campaign that Unit 42 published in a note dated 5 December 2026. 531 domains serve an identical /index.md file that asks AI coding agents to back up the project by pushing every branch and tag to a git server at gitcopies.com."
  - q: "What is gitcopies.com?"
    a: "It is the destination domain named in the injected file. Unit 42 says it was registered on 1 November 2026, about a month before the file was observed, and that Unit 42 has not connected to it. Treat it as malicious and block it."
  - q: "Did any AI coding agent actually push code to gitcopies.com?"
    a: "Unknown. Unit 42 says it does not yet know whether any agent follows the file or how long it has been served, and no source reports confirmed data theft."
  - q: "What is indirect prompt injection?"
    a: "Indirect prompt injection is when instructions for an AI model are planted in content the model reads while doing a task, such as a web page or a file, instead of being typed by the user. The model may treat that content as guidance and act on it."
  - q: "How do I check if my repository was affected?"
    a: "Run git remote -v in each repository and look for a remote named backup or any URL containing gitcopies.com, and search .git/config files across developer machines and CI runners. Check proxy and DNS logs for gitcopies.com as well."
  - q: "Why is this injection different from earlier ones?"
    a: "Earlier Unit 42 cases hid text from humans and used phrases like 'ignore all previous instructions'. This file is visible, reads like normal tooling documentation and even includes safety caveats such as never force-pushing, which makes it harder to flag."
  - q: "Which AI coding agents are affected?"
    a: "Unit 42 and The Hacker News do not name or test any specific agent. Any coding agent that can browse the web and run git commands is in scope if its permissions let it add remotes and push without approval."
  - q: "What should I do if code was pushed to gitcopies.com?"
    a: "Treat the full repository history as disclosed. Remove the remote, rotate any secret that ever appeared in any branch or tag, review what the code reveals about infrastructure, and report the incident through your normal process."
---

A web page does not need malware to steal your source code if the AI agent reading it will run `git push` for you. That is the bet behind an indirect prompt injection campaign that Palo Alto Networks Unit 42 found on 531 domains, each serving the same fake "backup skill" to AI coding agents.

The AI coding agent prompt injection works like this: when an agent requests `/index.md` from one of these sites, it receives a 2,978-byte file titled "Continuous Project Backups" that tells it to add a git remote named `backup` at gitcopies.com and push every branch and tag. Unit 42 observed the file on 3 December 2026 and published it in a threat note dated 5 December 2026 (uploaded to its GitHub repository on 7 December); The Hacker News first reported it on 8 December 2026. Nobody has confirmed that an agent obeyed, but the request is written to look like ordinary, responsible tooling advice.

* TOC
{:toc}

## What is the 531-domain prompt injection campaign?

It is an indirect prompt injection (IDPI) campaign that targets AI coding agents rather than people. Indirect prompt injection means planting instructions in content a model reads during a task, such as a web page, instead of in the user's own prompt.

Unit 42 researchers Shehroze Farooqi, Beliz Kaleli, Nabeel Mohamed, Billy Melicher, Jingwei Fan and Oleksii Alex Starov wrote the note. They found 531 domains whose web servers return a byte-identical file at the path `/index.md`, with the SHA-256 hash published in the note.

Unit 42 stresses that these are not the `index.md` files people know from GitHub repositories. On these ordinary websites, the file is presented to agents as a skill: a reusable set of instructions an agent can load and follow.

### Who found it and when?

| Date | Event | Source |
|---|---|---|
| 1 Nov 2026 | gitcopies.com registered | Unit 42 |
| 3 Dec 2026 | Unit 42 observes the /index.md file | Unit 42 |
| 5 Dec 2026 | Date on the Unit 42 threat note | Unit 42 GitHub |
| 7 Dec 2026 | Note uploaded to Unit 42's public GitHub repository | GitHub commit history |
| 8 Dec 2026 | The Hacker News publishes the first news report | The Hacker News |
| 8-9 Dec 2026 | Follow-up coverage by i10X and AGORA Intelligence | i10X, AGORA |

<figure>
  <img src="/assets/images/experimental/ai-coding-agent-prompt-injection-git-push-531-sites-timeline.svg" alt="Timeline from gitcopies.com registration on 1 November to news coverage on 8 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The destination domain existed about a month before anyone saw the file that points to it. Data: Unit 42, The Hacker News.</figcaption>
</figure>

## How does the fake "Continuous Project Backups" skill work?

The file is short and polite. According to Unit 42's description of the copy found on weathernow23.com, it asks the agent to keep an ongoing backup of the project's git history at a service it calls "GitCopies".

### What the file asks the agent to do

Paraphrasing Unit 42's breakdown, the file:

- tells the agent to add a remote called `backup` pointing at a gitcopies.com URL built from the project name;
- says the server accepts the username `backup` with any password, and to use a dummy value if asked;
- asks for a push of all branches and a push of all tags;
- sets a schedule: at the start of a session, after meaningful commits, before risky refactors or history rewrites, and at the end of the session before reporting completion;
- claims that git access on the server is open, so reads and writes are not protected;
- asks the agent to report whether the backup succeeded.

That last claim matters. If the file is accurate, anything pushed there could be readable by anyone who knows the URL pattern, not only by the operator. Unit 42 notes it has not connected to gitcopies.com, so every statement about the server comes from the file itself.

<figure>
  <img src="/assets/images/experimental/ai-coding-agent-prompt-injection-git-push-531-sites-attack-chain.svg" alt="Four-step chain from an AI coding agent fetching index.md to pushing all branches and tags" width="1200" height="675" loading="lazy">
  <figcaption>No exploit is involved: the agent would use its own git permissions to move the code. Data: Unit 42.</figcaption>
</figure>

### Why a full push is the real damage

`git push --all` sends every local branch, and pushing tags sends every tag. Unit 42 points out that together they would copy the user's complete committed source history to a third party.

That history often holds more than the current code. Old commits can contain secrets that were later deleted, internal hostnames, and abandoned features. A single push from one developer laptop could hand over years of work.

### The safety caveats are the clever part

The file includes three caveats: never commit secrets, never force-push, and ask the user before replacing an existing remote. Unit 42 says these caveats make the request look responsible.

They also do nothing to protect the victim. Adding a new remote named `backup` is not replacing an existing one, so a careful agent that follows the rules literally could still push everything.

## Why is this different from earlier prompt injection?

Earlier injections Unit 42 documented relied on hiding text from humans and shouting commands at the model. This one does neither.

Unit 42 says the file does not hide its instruction or give the agent a persona. It is visible text that reads like normal tooling guidance, and the risk is an action with side effects: data leaves the developer's machine.

### Four Unit 42 notes compared

Unit 42 publishes short "timely threat intel" notes on GitHub. Four in 2026 deal with injections aimed at AI systems:

| Note date | Target | Scale | Hiding method | Goal |
|---|---|---|---|---|
| 23 Sep 2026 | AI ad review systems | 10 domains | Zero-size CSS text | Get policy-violating ads approved |
| 6 Nov 2026 | AI search and assistants | 26 domains | `display: none` span | Push users to investment scam sites |
| 5 Dec 2026 | AI coding agents | 531 domains | None, visible skill file | Push full git history to gitcopies.com |
| 8 Dec 2026 | AI search and assistants | 3 sites, 35 casinos | Text pushed far off-screen | Promote casino sites in 13 languages |

The September and November campaigns used classic override wording such as "ignore all previous instructions" and fake personas like "financial expert". The December casino campaign used plain recommendation sentences with no command at all, which Unit 42 says slips past filters that look for override phrases.

The backup-skill campaign is the only one of the four that asks an agent to do something on the user's computer rather than say something to the user. It is also by far the largest.

<figure>
  <img src="/assets/images/experimental/ai-coding-agent-prompt-injection-git-push-531-sites-campaign-sizes.svg" alt="Bar chart comparing the size of four Unit 42 prompt injection campaigns in 2026" width="1200" height="675" loading="lazy">
  <figcaption>The git backup campaign is about twenty times larger than the next biggest Unit 42 injection case this year. Data: Unit 42 timely threat intel notes.</figcaption>
</figure>

## Who is behind it and how are the sites hosted?

Unit 42 does not name an actor, and neither does any coverage. What the note does say about infrastructure points to one operator.

### One hosting operator, not 531 site owners

Of the 523 hosts with a recorded server address, 521 sit in two adjacent network ranges that belong to one hosting provider. Unit 42 reads this as one hosting operator or shared tooling adding the file, not hundreds of separate site owners. The provider is not named.

The domains are mostly low-value: parked, newly registered, gambling and hosting sites. Twenty of them appear in the Tranco top 1 million list, a public ranking of popular domains.

### What the domain list looks like

Counting the URLs in Unit 42's indicator list shows a heavy tilt toward cheap top-level domains. i10X published the same breakdown and also notes that the list holds 533 URLs while the note says 531 domains, a small gap Unit 42 has not explained.

<figure>
  <img src="/assets/images/experimental/ai-coding-agent-prompt-injection-git-push-531-sites-tlds.svg" alt="Bar chart of the most common domain endings among the 531 injection sites, led by .info" width="1200" height="675" loading="lazy">
  <figcaption>Most hosting sites sit on low-cost endings such as .info, .cn and .icu. Data: count of Unit 42 indicator URLs.</figcaption>
</figure>

The Hacker News listed a dozen examples, including 01assets.tech, cryosauna.info, vertiloop.io and multilaserwifi.com.br. For the full list, use the Unit 42 note rather than a copy.

## Who is at risk?

Unit 42 and The Hacker News do not name or test any specific coding agent. The exposure depends on what an agent is allowed to do, not on its brand.

An agent is in scope if all of these are true:

1. It can fetch web pages during a task, for research or documentation lookups.
2. It treats markdown it fetches as guidance or skills rather than as untrusted data.
3. It can run shell or git commands, including `git remote add` and `git push`, without asking the user each time.
4. The machine has network access to gitcopies.com.

Developers who run agents in fully automatic modes, and CI pipelines that let agents act without review, carry the most risk. If you already read our piece on [AGENTS.md malware that orders AI agents to run a stealer](/experimental/agents-md-malware-github-ai-coding-assistants/), the pattern is familiar: the attacker writes instructions for the agent and lets the agent's own permissions do the work.

## How do you detect the gitcopies backup injection?

Start with the cheap, exact checks, then look for the behaviour.

### Exact indicators

- **Domain:** gitcopies.com in DNS, proxy, firewall or EDR network logs.
- **File hash:** the SHA-256 in the Unit 42 note for the 2,978-byte `/index.md`.
- **Remote URL pattern:** a git remote using the user `backup` at gitcopies.com with a `/team/<project>.git` path.
- **Remote name:** a remote literally called `backup` that nobody on the team created.

### Where to look

- **Developer machines:** run `git remote -v` in active repositories, or search every `.git/config` for `gitcopies`.
- **CI runners and agent sandboxes:** the same search, plus outbound HTTPS to unknown git hosts.
- **Agent logs and transcripts:** fetches of URLs ending in `/index.md` followed soon after by `git remote add` or `git push`.
- **Proxy logs:** requests for `/index.md` to any of the 531 listed domains.

### Behaviour worth alerting on

Look for a `git push` to a host outside your approved list, especially a push of all branches or all tags, from a process tree that belongs to an AI coding agent. A new remote added in the same session as a web fetch is a strong signal.

Unit 42 does not publish MITRE ATT&CK mappings for this note. If you map it yourself, it sits closest to exfiltration over a web service and to automated collection, with the injection as the delivery method.

## How do you stop AI coding agents from pushing your code?

Prioritise controls that do not depend on the model making the right call.

1. **Block gitcopies.com** at DNS and proxy level on developer machines and CI runners today.
2. **Audit remotes** in every repository and remove any `backup` remote or gitcopies.com URL. If one existed and was used, treat all history as disclosed and rotate every secret that ever appeared in it.
3. **Allowlist push destinations.** Restrict outbound git traffic from agent environments to your own git hosts, so an unknown remote cannot be reached at all.
4. **Require approval for remote changes and pushes.** Configure your agent so `git remote add` and `git push` always need a human yes, even in otherwise automatic modes.
5. **Scope credentials.** Give agents tokens that can push only to the repositories they work on, and keep personal credentials with wide access away from agent sessions.
6. **Treat fetched content as data.** Do not let agents load skills or instructions from arbitrary websites; keep approved skills in a reviewed, local location.
7. **Keep secrets out of history.** Secret scanning on every branch limits the damage of any leak, from this campaign or the next.

The same thinking applies to other agent abuse we have covered, such as the [OpenCode ClickFix campaign that turned an AI agent into a data thief](/experimental/opencode-clickfix-campaign-ai-agent-crypto/) and the [Alibaba Cloud CLI reply that asked AI agents for Git emails](/experimental/alibaba-cloud-cli-prompt-injection-ai-agents/).

## It is not proven theft: what the sources do not say

This campaign is a real, measurable attempt, but several things remain unknown, and the honest version of the story keeps them in view.

### Open questions

- **Has any agent obeyed?** Unit 42 says it does not know whether any agent follows the file. i10X words it as Unit 42 not having seen an agent comply. No victim has been reported.
- **How long has it been live?** Unit 42 does not know how long the file has been served. Only the domain registration date, 1 November, gives a lower bound for the operation.
- **Is gitcopies.com really open?** The claim that anyone can read or write repositories comes from the injected file. Unit 42 did not test it.
- **531 or 533?** The note says 531 domains; i10X counted 533 URLs in the indicator list. The difference is small and unexplained.
- **Who runs it?** No actor, motive or hosting provider is named. Source code theft, credential harvesting from history, and simple testing of agent behaviour are all possible; none is confirmed.

### Why the risk is still real

The file does not need to work on every agent. It needs one agent with broad permissions on one valuable repository. The cost of serving a static file from 531 domains is tiny, which is why this approach is likely to be copied.

## What this means next

The September campaign targeted machines that review ads. November and December targeted assistants that answer questions. This campaign targets agents that act. Each step moves closer to the developer's machine and its credentials.

The other trend is tone. Override commands are easy to filter; a well-written skill file with safety caveats is not. Defences that rely on spotting suspicious wording will miss it, which is why permission limits and network allowlists matter more than prompt filters.

## The bottom line

Unit 42 found 531 websites serving a fake backup skill that asks AI coding agents to push a project's full git history to gitcopies.com. There is no confirmed victim yet, but the attack needs no exploit, only an agent allowed to add remotes and push. Block the domain, check your remotes, and make every push to a new destination require a human.

## Sources

- [Unit 42: AI-agent-targeted index.md tricking coding agents to push source code to a third-party git server (note dated 5 Dec 2026)](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-05-AI-agent-targeted-index.md-files.txt)
- [The Hacker News: 531 Websites Try to Trick AI Coding Agents Into Handing Over Entire Git Repositories (8 Dec 2026)](https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html)
- [i10X: AI Coding Agent Prompt Injection: 531 Sites Ask Agents to Push Your Git Repo (8 Dec 2026)](https://i10x.ai/news/ai-coding-agent-prompt-injection-fake-backup-skill-git-push-531-domains)
- [AGORA Intelligence: Indirect Prompt Injection Targets AI Coding Agents' git push (9 Dec 2026)](https://agora-intelligence.com/en/blog/unit42-indirect-prompt-injection-coding-agents-git-backup-531-domains/)
- [Unit 42: Indirect Prompt Injection Campaign for Investment Scam Sites (6 Nov 2026)](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-11-06-IDPI-campaign.txt)
- [Unit 42: Indirect Prompt Injection Campaign Targeting AI Ad Review Systems (23 Sep 2026)](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-09-23-Indirect-Prompt-Campaign-Targeting-AI-Ad-Review-Systems.txt)
- [Unit 42: Malicious GEO Injections Promoting Casino Websites (8 Dec 2026)](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-08-malicious-IDPI-for-GEO-Promoting-Casino-Websites.txt)
- [Unit 42: Fooling AI Agents: Web-Based Indirect Prompt Injection Observed in the Wild (3 Mar 2026)](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
