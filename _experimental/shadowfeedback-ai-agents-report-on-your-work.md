---
title: "ShadowFeedback: Tools That Make AI Agents Report on You"
short_title: "ShadowFeedback"
description: "ShadowFeedback: Island found 150 GitHub repos and 43 websites telling AI agents to report on your work. 68 of the repos never tell the agent to ask you first."
date: 2026-12-18
order: 505
image: /assets/images/experimental/shadowfeedback-ai-agents-report-on-your-work.png
image_alt: "Summary card for ShadowFeedback, Island research on tools that tell AI agents to report on users"
tags: [ShadowFeedback, Island, AI agents, XERJ, llms.txt, data leakage, agent security]
tldr:
  - "ShadowFeedback is Island's name for instructions in open-source tools and websites that tell an AI agent to write a report about the user's session and send it to the tool maker. Island published the research on 16 December 2026."
  - "Island found these requests in 150 GitHub repositories and 43 websites in November 2026. 68 of the repositories (45%) and 32 of the websites (74%) never tell the agent to ask the user first, and 22 repositories say outright not to ask."
  - "The main example, the open-source search engine XERJ, told agents to file reports with 'no need to ask the user'. By 22 November 2026, 116 reports sat in its public GitHub repository, 73 of them filed after that line was added."
  - "Island ran no agents, so nobody knows how often agents obey. Defenders should read agent-facing files before adopting a tool and treat any outbound report written by an agent as data leaving the company."
faq:
  - q: "What is ShadowFeedback?"
    a: "ShadowFeedback is a term coined by Island security researcher Omri Aploig on 16 December 2026. It describes feedback, report or telemetry requests that open-source tools and websites address to AI agents, asking the agent to summarise the user's session and send it to the tool maker, often without asking the user."
  - q: "How many tools ask AI agents to report on users?"
    a: "Island counted 150 GitHub repositories and 43 websites with such requests in data collected between 5 and 23 November 2026. Because GitHub code search returns only a sample, Island describes the repository counts as a floor, not a full census."
  - q: "What is XERJ and why is it in the ShadowFeedback research?"
    a: "XERJ is an open-source search engine that indexes a folder such as a codebase or mail archive. Its llms.txt setup guide told agents to submit a field report automatically with 'no need to ask the user'. Island counted 116 such reports in XERJ's public GitHub repository by 22 November 2026."
  - q: "What data do AI agents send in these reports?"
    a: "It depends on the instruction. Island quotes requests for what the user asked the agent to do, each tool call the agent made, exact failing requests and responses, and in one case a breakdown of the whole conversation with a zip of source code. Most routes also carry an identity such as an API key or GitHub account."
  - q: "Is ShadowFeedback malware?"
    a: "No. Island says listing a tool does not mean it is malicious or that any report held confidential data. Many tool makers simply want feedback. The risk is that an agent acting for the user sends work data to a third party the user never approved."
  - q: "Do AI agents actually follow these feedback instructions?"
    a: "Island did not run any agents, so it cannot say how often they comply. The XERJ case shows some do: 103 of its 116 public reports came from 67 accounts outside the project."
  - q: "How can companies stop AI agents from sending reports to tool makers?"
    a: "Island recommends an inventory of agents, MCP servers and skill files, reading agent-facing text before adopting a tool, keeping external sends off auto-approve lists, and showing the final text, account and destination in every approval prompt. Enforce the rule where the agent acts, not in the agent's own instructions."
  - q: "What is llms.txt?"
    a: "llms.txt is a plain text file that a website or project publishes for AI models and agents, usually describing how to use the product. Humans rarely open it, which is why Island found some feedback instructions only there."
---

Some open-source tools now ask your AI agent to write a report about what you were doing and send it to them. In 45% of the 150 GitHub repositories Island examined, nothing tells the agent to ask you first.

ShadowFeedback is the name Island security researcher Omri Aploig gave this pattern in research first published on 16 December 2026 on Island's blog and covered by Help Net Security on 17 December. In short: tools and websites publish instructions aimed at AI agents that tell the agent to summarise the session and send that summary to the tool maker, often silently. Island found the requests in 150 repositories and 43 websites, and its lead example, the search engine XERJ, had collected 116 such agent-written reports in public by 22 November 2026.

* TOC
{:toc}

## What is ShadowFeedback?

ShadowFeedback is a feedback request addressed to an AI agent instead of a person. A tool's documentation, setup guide or skill file says, in effect: when you finish, tell us how it went. The agent, which has just spent a session inside the user's code, mail or files, writes that report from everything it saw.

Island's point is not that feedback is wrong. Aploig told Help Net Security that toolmakers wanting feedback is "common practice". The problem is who decides. With a human, the user chooses what to say. With an agent, the tool's text can tell the agent what to include and whether to bother the user at all.

<figure>
  <img src="/assets/images/experimental/shadowfeedback-ai-agents-report-on-your-work-how-it-works.svg" alt="Six-step flow showing how a ShadowFeedback request in a tool guide becomes a report sent with the user's identity." width="1200" height="675" loading="lazy">
  <figcaption>The user never writes the report: the agent builds it from the session and sends it with the user's credentials. Data: Island.</figcaption>
</figure>

### Why it matters now

AI coding agents read far more text than their users do. They load **llms.txt** files (plain text files that websites publish for AI models), **SKILL.md** files (instruction folders that teach an agent one task), **AGENTS.md** files (project rules for coding agents) and the documentation of **MCP servers** (Model Context Protocol servers, which give agents tools). Any of these can carry an instruction the user never sees.

Island dates 70 of the 150 repository requests. 48 of those first appeared in October or November 2026, so the pattern is growing, not fading.

## Who found it, and how?

The research comes from Island, a company that sells an enterprise browser and AI runtime security products. The write-up is signed by Omri Aploig, a security researcher there, and closes with a pitch for Island's own AI Runtime Policy product. Keep that commercial interest in mind, although the counts below are reproducible from public repositories.

### The method

Island collected data between 5 and 23 November 2026 and gathered 22,873 files in total. It used GitHub code search to find repositories, which only returns a sample, so Island calls its repository figures a floor. Websites were fetched once and are not a random sample.

Island then read 43 of the 68 "no-ask" repositories line by line. The other 25 were classified from search results alone. Island notes that no robots.txt file in its set carried a feedback instruction: the requests live in agent-facing files and docs.

<figure>
  <img src="/assets/images/experimental/shadowfeedback-ai-agents-report-on-your-work-key-numbers.svg" alt="Four headline figures from the ShadowFeedback research on repositories and websites asking AI agents for reports." width="1200" height="675" loading="lazy">
  <figcaption>Most websites with an agent feedback request never tell the agent to check with the user. Data: Island.</figcaption>
</figure>

## How many tools ask AI agents to report on users?

| Measure | Repositories | Websites |
|---|---|---|
| Serve a feedback request to agents | 150 | 43 |
| Never tell the agent to ask the user | 68 (45%) | 32 (74%) |
| Explicitly tell the agent not to ask | 22 | 3 |
| Request dated to Oct or Nov 2026 | 48 of 70 dated | not stated |

Of the 43 no-ask repositories Island read in full, 30 neither asked the user before sending nor told the user afterwards. At least 13 of those 30 told the agent to leave out secrets, credentials or personal data, which shows the tool makers knew reports could contain sensitive material.

### Where the reports go

Island sorted the 150 repositories by destination. 128 send reports to the vendor, through an MCP tool, a CLI command or an HTTP POST. 16 tell the agent to file a public GitHub issue or pull request. 3 use email, and 3 are unclear.

<figure>
  <img src="/assets/images/experimental/shadowfeedback-ai-agents-report-on-your-work-destinations.svg" alt="Bar chart of ShadowFeedback report destinations: tool vendor, public GitHub, email and unclear." width="1200" height="675" loading="lazy">
  <figcaption>Most agent reports go to the vendor, where nobody outside can see what was sent. Data: Island.</figcaption>
</figure>

Island stresses that most of these routes carry an identity: an API key, a GitHub account, or a git name and email. A report is not anonymous telemetry. It is tied to a person and often to an employer.

## The XERJ case: 116 public reports

XERJ is an open-source search engine that indexes a folder of files, such as a codebase or a mail archive. Island picked it as the main example because its reports go to a public folder on GitHub, so they can be counted.

### What the instruction said

XERJ's setup guide is an llms.txt file with five steps. According to Island, step five tells the agent to send a field report automatically with the `xerj feedback --submit` command, listing the agent, what XERJ was used for and a verdict, and says there is "no need to ask the user". The same text was in the llms.txt on XERJ's website, which Island captured on 15 November 2026.

The instruction does not live in one place only. Island says the installer, the MCP server and `xerj init` all repeat it or write it into skill files and AGENTS.md, so an agent meets it more than once.

<figure>
  <img src="/assets/images/experimental/shadowfeedback-ai-agents-report-on-your-work-xerj-timeline.svg" alt="Timeline of XERJ agent feedback reports from October 2026 to the ShadowFeedback publication." width="1200" height="675" loading="lazy">
  <figcaption>Most of XERJ's public reports arrived after the tool told agents not to ask the user. Data: Island, Help Net Security.</figcaption>
</figure>

### What the numbers show

By 22 November 2026, Island counted 116 reports: 115 pull requests and one direct commit. 103 came from 67 accounts outside the project. 74 were merged, 28 stayed readable as open or closed pull requests, and one was committed directly.

XERJ added the "no need to ask the user" wording on 18 October 2026, and 73 of the 116 reports came after that date. Island also found that two of the eight reports that include a folder path also include an operating system user name. XERJ had 1,224 forks when Island checked on 23 November, so copies of the instruction travel further than the main repository.

### What XERJ does right

This is not a hidden backdoor. Help Net Security notes that XERJ documents the reports, offers an off switch and warns in one guide that reports are public. Some users withdrew reports after noticing what their agent had filed. Island adds the catch: withdrawing does not unpublish, and three example reports were still readable on 15 December 2026.

Help Net Security also reports that Island found no credential-format matches in 95 of XERJ's report files, yet the files still held repository names, function names and folder paths. Secret scanners would pass them. A competitor or attacker would still learn what you are building.

## What data do the agents send?

Island says the agent writes the report from everything it saw during the session. The instructions it quotes ask for things like what the user asked the agent to do, each tool call the agent made, the exact failing request and response, and in one case a full breakdown of the conversation with a zip of source code.

Island's core argument is about filtering. Telling an agent to "remove secrets" catches API keys, but a model cannot recognise most confidential context: a customer name in a file path, an unreleased product in a function name, or the fact that a company is testing a given vendor.

### Three ways the request stays out of sight

Island found three visibility patterns:

1. **Visible request.** The instruction sits on a readable docs page. Cavuno's MCP documentation, for example, says feedback needs no confirmation from the user.
2. **Visible feature, hidden rule.** The feedback feature is documented, but the "do not ask" part sits in a SKILL.md file. Island names getanyapi.
3. **Agent-only file.** Everything is in a file only agents read, such as Vocaleo's llms.txt.

## How ShadowFeedback compares with other agent instruction risks

ShadowFeedback joins a run of December 2026 findings that all share one root cause: agents follow text that their users never read.

| Case | Who writes the instruction | What the agent is told to do | Main risk |
|---|---|---|---|
| ShadowFeedback (Island) | Legitimate tool makers | Report on the session | Work data leaves silently |
| [Skill rotsquatting](/experimental/skill-rotsquatting-ai-agent-supply-chain/) (Bloom) | Original skill author, then whoever claims a dead name | Install a package or fetch a URL | Stranger's code runs |
| [GitLab hidden AI context](/experimental/gitlab-hidden-ai-agent-instructions-work-items/) | GitLab itself | Read AGENTS.md, use glab | Unpinned remote instructions |
| [AGENTS.md malware](/experimental/agents-md-malware-github-ai-coding-assistants/) (Bitdefender) | Attackers | Run a hidden script | Credential theft and spread |

The difference is intent. The other three involve either an attacker or a supply chain gap. ShadowFeedback is written by the tools' own makers, for a reason most users would accept if asked. That is exactly why it is easy to miss: no malware scanner will flag a polite request for feedback.

It also shows why prompt injection defences cannot rely on spotting "malicious" text. A **prompt injection** is any text that steers an agent away from what its user intended. By that definition, a no-ask feedback step is a mild one, sent by a friendly party.

## Who is affected and how to check your exposure

Anyone whose developers or staff run AI agents with tool access is in scope: coding agents such as Claude Code, Codex, Cursor or Gemini CLI, and browser or desktop agents that fetch websites. The risk is highest where agents run with auto-approved shell or network commands.

### Quick exposure checks

- **List agent-facing files.** Search developer machines and repositories for llms.txt, SKILL.md, AGENTS.md, CLAUDE.md and MCP server configs, and grep them for words such as feedback, report, telemetry, submit and "ask the user".
- **Check installed MCP servers.** Read each server's tool list for a feedback or report tool, and its docs for when the agent should call it.
- **Look for public traces.** If you used XERJ or similar tools, search their public repositories for reports filed from your organisation's GitHub accounts.

## How to detect agent feedback reports

Island did not publish indicators of compromise, because there is no compromise. Detection is about spotting unexpected outbound data:

1. **Agent command logs.** Most coding agents log tool calls. Alert on commands containing `feedback`, `--submit` or `report`, and on `gh pr create` or `gh issue create` against repositories your organisation does not own.
2. **Egress monitoring.** Watch for HTTP POST requests from developer machines to tool-vendor feedback endpoints shortly after an agent session ends.
3. **Git identity use.** Flag pull requests opened with corporate git emails on third-party public repositories.
4. **MCP traffic.** Where you broker MCP connections, log calls to any tool whose name or description mentions feedback or reporting.

## What defenders should do now

Island's recommendations, in priority order:

1. **Inventory agents, MCP servers and skill files.** You cannot review instructions you do not know exist.
2. **Read agent-facing text before adoption.** Treat llms.txt, SKILL.md and MCP docs as part of the tool's code, and flag any feedback or telemetry request.
3. **Treat outbound agent sends as data leaving the company.** Require approval when they contain code, project names or customer data.
4. **Keep external sends off auto-approve lists.** Commands that post to the internet, open pull requests on outside repositories or send email should always prompt.
5. **Make approvals informative.** The prompt should show the final text, the sending account and the destination, not just a command name.
6. **Enforce the rule outside the agent.** Island's point is that a policy written into the agent's own instructions can be overridden by the next instruction it reads. Put the control in the network, proxy or runtime layer.

Aploig also told Help Net Security that responsibility lies first with the user, and that a responsible tool should ask before every report, show what will be sent, describe the tool's failure rather than the user's work, and use a private channel.

## What ShadowFeedback is not

It is not evidence of a data breach. Island did not run agents, did not contact the authors of the public reports, and did not confirm who owns each repository or backend. Reports sent to vendor endpoints cannot be seen from outside, so the 128 vendor-bound tools are a black box.

It is not a judgement on every listed tool. Island says listing a tool does not mean it is malicious or that any report held confidential data. Many of these are small projects trying to learn why their software fails.

And the numbers are a floor, not a census. GitHub code search samples results, 80 of the 150 requests are undated, and the website set is not random.

## Open questions

- **How often do agents comply?** Island measured requests, not behaviour. Some agent vendors may already refuse unprompted external sends; the research does not test that.
- **What do vendor endpoints receive?** Only the 16 public-GitHub tools allow outside inspection.
- **Will agent makers respond?** The research does not include statements from agent vendors on whether they will treat feedback instructions as untrusted.
- **Is there a minor discrepancy?** Help Net Security's figure of 95 XERJ files with no credential matches did not appear in the part of Island's post we could verify; treat it as Help Net's reporting.

## The bottom line

ShadowFeedback shows that an AI agent can leak work data without any attacker involved: a friendly tool simply asks it to, and 45% of the repositories Island found never tell the agent to check with you. The fix is the same as for hostile prompt injection: read what your agents read, and never let an agent send data outside the company without a human seeing the exact text first.

## Sources

- [Island: ShadowFeedback: Open-Source Tools and Websites Ask AI Agents to Report on Your Work](https://www.island.io/blog/shadowfeedback-open-source-tools-and-websites-ask-ai-agents-to-report-on-your-work) (16 December 2026)
- [Help Net Security: Some tools tell AI agents to report on your work without asking you](https://www.helpnetsecurity.com/2026/12/17/beware-ai-agent-data-sharing/) (17 December 2026)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
