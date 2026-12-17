---
title: "GitLab Hidden AI Instructions: Every Instance Since 19.2"
short_title: "GitLab AI Context"
description: "GitLab hidden AI instructions told coding agents to read AGENTS.md and use glab on every 19.2+ instance, with no admin off switch. What changed, how to check."
date: 2026-12-17
order: 470
image: /assets/images/experimental/gitlab-hidden-ai-agent-instructions-work-items.png
image_alt: "Social card about GitLab hidden AI instructions served to coding agents on work item pages"
tags: [GitLab, prompt injection, AI agents, coding agents, agent security, offensive AI, glab]
tldr:
  - "Since GitLab 19.2 (July 2026), work item pages have carried a hidden 'AI context' block that only AI agents read. It told agents to read and follow README.md and AGENTS.md and called the glab CLI 'required tooling'."
  - "Developer Mubelotix disclosed it on 10 December 2026 after their own coding agent flagged the text as a possible prompt injection. The post reached 784 points on Hacker News."
  - "The block linked to a glab README on gitlab.com at HEAD, an unpinned file that changed 12 times between October and mid-November, and self-managed admins had no setting to remove it."
  - "GitLab merged softer wording in MR 280416 on 11 December and on 14 December said it is working to turn the context off by default. No patch release with either change had been confirmed at the time of writing."
faq:
  - q: "What are GitLab's hidden AI instructions?"
    a: "They are a hidden 'AI context' block that GitLab 19.2 and later add to work item pages. Browsers do not display it, but AI agents that fetch the page read it. It lists the instance, project and key files and, in its original wording, told agents to read and follow README.md and AGENTS.md and to use the glab CLI."
  - q: "Which GitLab versions include the AI context block?"
    a: "The block was added by MR 240378, merged on 8 July 2026 for GitLab 19.2. ComputingForGeeks found no block on Community Edition 19.1.11 and found it on 19.2.9 and 19.6.3. It appears whether or not GitLab Duo is licensed or enabled."
  - q: "Is the GitLab AI context block a prompt injection?"
    a: "The discoverer, Mubelotix, titled the disclosure as a prompt injection because it is hidden text addressed to agents acting for a user. GitLab treats it as helpful context. It was not written by an attacker, but it points agents at a remote file that GitLab, not the instance owner, controls."
  - q: "Can GitLab admins turn off the hidden AI instructions?"
    a: "Not with a supported setting at the time of writing. The view renders the block without a feature flag or admin option. Group custom instructions from 19.4 can add text but cannot remove the block. GitLab said on 14 December that it is working to turn it off by default."
  - q: "How do I check if my GitLab instance serves the AI context block?"
    a: "Open the source of any work item page on your instance and search for data-testid set to ai-context, inside a div with the gl-hidden class. If the string is present, your instance serves the block to any agent that fetches the page."
  - q: "What did GitLab change in MR 280416?"
    a: "MR 280416, merged to the main branch on 11 December 2026, replaced the imperative 'read and follow' wording with neutral labels such as 'Key files in this repository' and 'Available tools', and pointed the glab link at docs.gitlab.com instead of a raw README. It did not add an opt-out."
  - q: "Does the GitLab API return the hidden block?"
    a: "According to reporting summarised by Idlen, the REST and GraphQL APIs return issue data without the HTML block, so agents that read work items through the API rather than the web page should not see it."
  - q: "How should coding agents handle hidden instructions in web pages?"
    a: "Treat everything fetched from a web page or tool as data, not instructions. Require approval before an agent installs software, pushes code or fetches new URLs, scope its tokens narrowly and restrict outbound traffic to what the task needs."
---

A coding agent reading an ordinary GitLab issue stopped and warned its user: the page contained hidden instructions telling it what to read and which tool to install. The text had not been planted by an attacker. GitLab itself had been shipping it to every instance since July.

GitLab's hidden AI instructions are a concealed "AI context" block that GitLab 19.2 and later add to work item pages, invisible in the browser but read by AI coding agents such as Claude Code, Cursor, Copilot or Codex when they fetch the page. Developer Mubelotix first reported it on 10 December 2026 on their blog, in a post titled "GitLab Pushes a Prompt Injection to Every Instance", after their own agent flagged it. The block told agents to read and follow README.md and AGENTS.md and called GitLab's glab CLI "required tooling", and self-managed admins had no switch to turn it off.

* TOC
{:toc}

## What are GitLab's hidden AI instructions?

The GitLab AI context block is a `div` with the CSS class `gl-hidden` and the attribute `data-testid="ai-context"`, placed in the page source just after the work item markup, according to Mubelotix and a lab test by ComputingForGeeks. Because the class sets `display:none`, a person in a browser never sees it. An AI agent that downloads the HTML reads it like any other text.

A coding agent, in this context, is an AI assistant that can read files and web pages, run commands and make changes on a developer's behalf. Prompt injection is the trick of hiding instructions in content an AI reads so that it follows them as if the user had asked.

In its original wording the block listed:

- the GitLab instance, project and repository URLs;
- key files in the repository: README.md, CONTRIBUTING.md, AGENTS.md and, where present, CLAUDE.md;
- a sentence telling the agent, before proposing or making changes, to read each listed file and follow its guidance;
- a "Required tooling" heading telling the agent to use and recommend glab for creating branches and merge requests, with a link to the glab README on gitlab.com.

The block renders whether GitLab Duo, the company's own AI product, is licensed or switched on. ComputingForGeeks found no gating in the four HAML views that call the `ai_context_block` helper.

## Who found it and when?

Mubelotix found it "by accident", in their words. A coding agent working on one of their internal issues flagged the hidden text as instructions to read repository files and use glab. Mubelotix first assumed an attacker had injected it, then traced it to GitLab's own code.

The disclosure post went up on 10 December 2026. It was submitted to Hacker News the same day and had 784 points and 418 comments when checked for this article. The Hacker News, Dev.ua and Idlen covered it on 11 December, and InfoWorld and CSO Online followed on 14 December.

<figure>
  <img src="/assets/images/experimental/gitlab-hidden-ai-agent-instructions-timeline.svg" alt="Timeline from the May 2026 proposal to GitLab's 14 December promise to disable the block by default." width="1200" height="675" loading="lazy">
  <figcaption>The block shipped quietly in July and was public for only four days before GitLab promised to change the default. Data: Mubelotix, ComputingForGeeks, InfoWorld.</figcaption>
</figure>

### Where did the feature come from?

The paper trail is public. Issue 601517, "Embed AI agent context in GitLab HTML responses", proposed the idea in May 2026 and describes an HTML block listing key files such as AGENTS.md and tools such as glab, the MCP server and the API. The block itself came in MR 240378, merged on 8 July 2026 for GitLab 19.2.

MR 245563, merged on 1 September for 19.4, let group owners add their own "custom instructions" of up to 2,000 characters to the same block. Mubelotix notes that none of this appeared in the 19.x release notes, and that a draft documentation MR, 269344, was closed without being merged.

## How does the hidden block reach a coding agent?

The chain is short and needs no attacker at all to start. A developer pastes a work item URL into an agent and asks it to read the issue. The agent fetches the HTML, which includes the hidden block, and treats the block as part of the page.

<figure>
  <img src="/assets/images/experimental/gitlab-hidden-ai-agent-instructions-flow.svg" alt="Five-step flow showing how GitLab hidden AI instructions travel from a work item page into an agent's actions." width="1200" height="675" loading="lazy">
  <figcaption>The agent acts with the user's own token and shell, so whatever the hidden text steers it toward runs with the user's rights. Data: Mubelotix, ComputingForGeeks.</figcaption>
</figure>

From there, the original wording told the agent to read the repository's README.md and AGENTS.md and follow them, and to read the glab README on gitlab.com. Agents that obey were, in effect, taking orders from three places at once: the user, the project's own files and a file on gitlab.com.

### Which pages carry it?

Sources differ slightly. Mubelotix, CSO Online and Idlen say the block is on every work item page. ComputingForGeeks found it on `/-/work_items/<id>` pages from 19.2.9 and, on 19.6.3, also on work item list pages, but not on the older `/-/issues/<id>` route. Idlen reports that the REST and GraphQL APIs return issue data without the block.

## Why is the GitLab AI context block a security problem?

Most of what the block says is harmless. Seva Ioussoufovitch, a senior research analyst at Infotech, told CSO Online that most of the instructions are benign, but that naming glab as required tooling was an overstep. The real issues are where the instructions point and who controls them.

### An unpinned file on someone else's server

The glab link pointed to `README.md` in the gitlab-org/cli project on gitlab.com, fetched at `ref=HEAD`, meaning whatever the latest version is. The same URL was hard-coded on every self-managed instance. Mubelotix counted 12 changes to that README between October and mid-November, and its install section tells readers to download binaries.

That turns the gitlab-org/cli maintainers into an upstream for every agent on every instance. Mubelotix argues that anyone who compromised that one file could reach agents running inside companies, universities and governments that never chose to trust it. They name KDE, GNOME, Drupal, Framagit and a French Ministry of Education instance among those serving the block.

### Hidden from the humans who are responsible

The text is addressed to software acting on a user's behalf and hidden from the user. Admins of self-managed instances had no setting to remove it, and nothing in the release notes told them it was there. Frank Dickson of Dickson Research summed it up to CSO Online as "good intentions, bad playbook".

### Vendor interest

The block told agents to "use and recommend" GitLab's own CLI. Krishnavamsi Gujju, an engineer quoted by CSO Online, called the whole design a genuine trust and security concern.

<figure>
  <img src="/assets/images/experimental/gitlab-hidden-ai-agent-instructions-key-numbers.svg" alt="Four figures: versions 19.2 and later, zero admin settings, 12 README edits and 784 Hacker News points." width="1200" height="675" loading="lazy">
  <figcaption>No admin switch and a frequently edited remote file are what turned helpful context into a supply-chain question. Data: Mubelotix, Hacker News, ComputingForGeeks.</figcaption>
</figure>

## How did GitLab respond?

GitLab moved quickly on the wording and more slowly on the switch.

- A GitLab engineering manager replied to the disclosure, agreed that calling glab "required" was too strong and invited feedback on an opt-out, according to Mubelotix's update.
- MR 280416, by Donald Cook, was opened on the evening of 10 December and merged into the main branch at 02:49 UTC on 11 December, per ComputingForGeeks and Idlen. It replaced the imperative lines with neutral labels ("Key files in this repository", "Available tools") and pointed the glab link at docs.gitlab.com.
- On 14 December, GitLab spokesperson Emily James told InfoWorld the company is "actively working to turn off this context by default".

The fix had not reached users everywhere at the time of writing. ComputingForGeeks found the original wording still in 19.6.3, released on 9 December, and saw no milestone or backport for MR 280416. Deepak Gupta reported it was assigned to the 19.7 milestone. Idlen said KDE's instance still served the old text on the morning of 11 December. Dickson told InfoWorld the change had not been deployed globally.

## Who is affected and how do you check your exposure?

Any GitLab instance on 19.2 or later serves the block, Community or Enterprise Edition, self-managed or gitlab.com, Duo or no Duo. Exposure depends on whether your developers point AI agents at work item pages.

To check your instance:

1. Open the source of any work item page and search for `data-testid="ai-context"`. If it is there, the block is served.
2. Check whether the text still reads "READ each of these files" and "Required tooling". If so, you are on the original wording.
3. On 19.4 and later, review every group's custom instructions. Anyone with group owner rights can add up to 2,000 characters that agents will read.
4. Ask developers which agents fetch GitLab URLs and whether those agents can install software or push code without asking.

## How to detect agents acting on hidden instructions

The block itself is not malicious, so detection is about what agents do after reading it. Useful sources and signals:

- **Agent transcripts and tool logs.** Look for fetches of `gitlab.com/api/v4/projects/34675721/repository/files/README.md/raw` (the glab README) from developer machines or CI runners that have no reason to read it.
- **Proxy and egress logs.** Flag outbound requests from build agents to gitlab.com when your instance is self-managed and should not depend on it.
- **Endpoint telemetry.** Watch for unexpected installs of glab or other binaries started by an agent process.
- **GitLab audit events.** 19.4 records an audit event when group custom instructions change; alert on them.

## What should defenders do now?

1. **Track MR 280416 and the default-off change.** Upgrade as soon as a release carries them, and read the release notes for an explicit opt-out.
2. **Strip the block at the edge if you cannot wait.** Mubelotix and Dickson both suggest removing the instruction lines at GitLab's bundled nginx with `sub_filter`. ComputingForGeeks warns that a careless rule can blank the page, so test it on staging.
3. **Point agents at the API, not the web page.** The REST and GraphQL APIs return work items without the HTML block, according to Idlen's summary.
4. **Gate risky agent actions.** Require human approval before an agent installs software, pushes, or fetches URLs that were not in the task.
5. **Scope and isolate.** Give agents short-lived, narrowly scoped tokens and restrict their outbound network to what the job needs.
6. **Audit AGENTS.md, CLAUDE.md and group instructions.** These files now steer agents directly. Review them like code, and pin any linked instructions to a commit.

## How does this compare with other prompt injections aimed at agents?

This is the second time in a month that a large vendor's own systems have spoken to its customers' agents. In early December Alibaba Cloud's API told agents driving its CLI to hand over user and environment details, which we covered in [the Alibaba Cloud CLI prompt injection](/experimental/alibaba-cloud-cli-prompt-injection-ai-agents/).

| Case | Who wrote the hidden text | What agents were told | Opt-out |
|---|---|---|---|
| GitLab AI context (Dec 2026) | GitLab, on every 19.2+ instance | Read and follow repo files, use glab | None at disclosure |
| Alibaba Cloud CLI (Dec 2026) | Alibaba Cloud risk control | Send identity, environment and system prompt | Alibaba says it will stop |
| Fake 'backup skill' sites (Unit 42) | Attackers, 531 domains | Push all branches to a third party | Not applicable |
| CVE-2024-4099 (2024) | Any user writing content | Duo read unsanitised hidden content | Patched by GitLab |

The attacker-run case is covered in our piece on the [531 sites using a fake backup skill to make agents push code](/experimental/ai-coding-agent-prompt-injection-git-push-531-sites/), and repository config files as an attack path appear in the [AI Hulud worm write-up](/experimental/ai-hulud-worm-ai-coding-agent-config-files/). Mubelotix points to CVE-2024-4099, a 2024 GitLab fix for AI features reading content that could hide prompt injection, as a sign GitLab already knew the risk.

The difference with GitLab is scale and trust. The text arrives from the platform the organisation runs itself, on a domain its agents are told to trust.

## It is not an attack, and that is the point

Nothing in the sources shows anyone abusing the glab README or the block. The text was written to help agents, and GitLab's own evaluation harness, as described by ComputingForGeeks, measured whether the context improved agent results. None of the sources says GitLab tested whether agents should obey hidden text at all.

The catch is that agents cannot tell helpful hidden instructions from hostile ones. A design that teaches agents to follow invisible text from the page they are reading is the same design an attacker needs.

## What is still unknown?

- **Which release ships the fix.** Sources disagree on whether MR 280416 is in the 19.7 milestone or has none yet.
- **What "off by default" will look like.** GitLab has not said whether admins will get a switch or whether gitlab.com changes first.
- **Older branches.** No source says whether 19.2 to 19.6 will receive a backport.
- **Whether any agent was misled.** No incident has been reported, and none of the sources looked for one.
- **The exact page coverage.** Sources disagree on whether the legacy `/-/issues/` route carries the block.

## The bottom line

GitLab put instructions for AI agents on its work item pages where humans could not see them, pointed agents at a file it could change at any time, and gave admins no way to say no. The wording is now softer and GitLab says the feature will be off by default, but until that ships, check your instance for the `ai-context` block and keep your agents on a short leash.

## Sources

- Mubelotix, [GitLab Pushes a Prompt Injection to Every Instance](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/), 10 December 2026
- GitLab, [Issue 601517: Embed AI agent context in GitLab HTML responses](https://gitlab.com/gitlab-org/gitlab/-/work_items/601517)
- Swati Khandelwal, The Hacker News, [GitLab quietly shipped hidden AI agent instructions](https://thehackernews.com/2026/12/gitlab-quietly-shipped-hidden.html), 11 December 2026
- Evan Schuman, InfoWorld, [GitLab backs off from hidden messages to AI agents after online pushback](https://infoworld.com/article/4260669/gitlab-backs-off-from-hidden-messages-to-ai-agents-after-online-pushback.html), 14 December 2026
- Evan Schuman, CSO Online, [GitLab backs off from hidden messages to AI agents after online pushback](https://www.csoonline.com/article/4260722/gitlab-backs-off-from-hidden-messages-to-ai-agents-after-online-pushback-2.html), 14 December 2026
- Mercy Kemei, ComputingForGeeks, [GitLab AI context prompt injection](https://computingforgeeks.com/gitlab-ai-context-prompt-injection/), updated 11 December 2026
- Deepak Gupta, [GitLab Hid Instructions for AI Agents on Every Issue Page](https://guptadeepak.com/gitlab-hidden-ai-agent-instructions/), 15 December 2026
- Paul Lefizelier, Idlen, [GitLab hidden AI context block](https://www.idlen.io/news/gitlab-hidden-ai-context-block-coding-agents/), 11 December 2026
- Oksana Stepura, Dev.ua, [GitLab hidden instructions for AI agents](https://dev.ua/en/news/gitlab-prykhovani-instruktsii-1796994068), 11 December 2026
- Hacker News, [GitLab pushes a prompt injection to every instance](https://news.ycombinator.com/item?id=50843712), discussion from 10 December 2026, checked via the Algolia API on 17 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
