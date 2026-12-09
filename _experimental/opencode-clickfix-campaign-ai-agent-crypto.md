---
title: "OpenCode ClickFix Campaign: The AI Agent Became the Thief"
short_title: "OpenCode ClickFix"
description: "Microsoft found an OpenCode ClickFix campaign that installs a fake PDF Viewer extension and runs the OpenCode AI agent with auto-approval to steal browser cookies."
date: 2026-12-09
order: 351
image: /assets/images/experimental/opencode-clickfix-campaign-ai-agent-crypto.png
image_alt: "Social card about the OpenCode ClickFix campaign that turns an AI coding agent into a data thief"
tags: [OpenCode, ClickFix, Microsoft Threat Intelligence, browser extension, AI coding agent, cookie theft, threat intelligence]
tldr:
  - "Microsoft Threat Intelligence reported on 8 December 2026 a ClickFix campaign that targets people searching for cryptocurrency prices with a fake CAPTCHA."
  - "The pasted PowerShell command installs a fake 'PDF Viewer' browser extension in Chrome, Edge, Brave and Opera, plus a task runner that drives the legitimate OpenCode AI coding agent with attacker prompts."
  - "OpenCode is launched with permissions set to allow and automatic approval, then told to collect system details and browser cookie databases, zip them and upload them."
  - "Microsoft says OpenCode has no vulnerability here, and that removing the extension alone does not remove the hourly PDFViewerMaintenance scheduled task."
faq:
  - q: "What is the OpenCode ClickFix campaign?"
    a: "It is a campaign Microsoft Threat Intelligence described on 8 December 2026. A fake CAPTCHA tricks crypto users into running PowerShell, which installs a data-stealing browser extension and a script that makes the OpenCode AI coding agent collect and upload browser cookies."
  - q: "Is OpenCode malware or vulnerable?"
    a: "No. Microsoft calls OpenCode a legitimate AI coding agent and does not report a vulnerability in it. The attackers download a genuine OpenCode release and abuse it through a permissive configuration and their own prompts."
  - q: "Which browsers does the fake PDF Viewer extension target?"
    a: "Microsoft says the installer targets Chrome, Edge, Brave and Opera profiles. It force-closes the browsers, edits their protected preferences to register the unpacked extension, then restarts them with session restore."
  - q: "What data does the OpenCode ClickFix malware steal?"
    a: "The extension can read cookies, up to 5,000 history entries, screenshots and filled-in form fields, and can inject JavaScript into pages. The AI task Microsoft observed collected hostname, username, OS, time zone and Chrome and Edge cookie databases."
  - q: "How do I check if a PC is infected?"
    a: "Look for the extension ID kklpcoclpjjfiboodbmcpogicnanoopp, folders named PDFViewer and PDFViewerExt under LOCALAPPDATA, a scheduled task called PDFViewerMaintenance, opencode.exe running from a PDFViewer folder, and connections to wln.ink."
  - q: "How do I remove the OpenCode ClickFix infection?"
    a: "Microsoft says to remove the browser extension, the AI task runner and the PDFViewerMaintenance scheduled task, then assess which browser sessions and credentials were exposed. Removing only the extension lets the hourly task reinstall it."
  - q: "Who is behind the OpenCode ClickFix campaign?"
    a: "Microsoft does not name a threat actor or a campaign name, and gives no victim count. The report describes only the tooling, the infrastructure and the infection chain."
  - q: "What is ClickFix?"
    a: "ClickFix is a social engineering technique where a fake error or CAPTCHA page tells the visitor to paste a command into the Windows Run dialog or a terminal, so the victim runs the malware themselves."
---

Attackers no longer need to write their own data-theft code when the victim's PC can download a legitimate AI coding agent and be told to do the job. That is the core of a campaign Microsoft Threat Intelligence published on 8 December 2026.

The OpenCode ClickFix campaign uses a fake CAPTCHA on compromised crypto-price websites to make Windows users paste a PowerShell command. The command installs a fake "PDF Viewer" browser extension and a task runner that launches OpenCode, the open source AI coding agent, with every permission allowed and automatic approval, then feeds it a prompt to collect browser cookies and upload them. The report was first published on the Microsoft Security Blog on 8 December 2026 by Sagar Patil, Ric Robielos and Microsoft Security Research, and was picked up the same day by Chip Dispatch and the Mallory threat feed.

* TOC
{:toc}

## What is the OpenCode ClickFix campaign?

It is a Windows infection chain that combines three things defenders already know, ClickFix lures, malicious browser extensions and scheduled-task persistence, with one new piece: an AI agent doing the local collection.

ClickFix is a social engineering technique where a web page shows a fake error or verification step and tells the visitor to paste a command into the Run dialog or a terminal. The victim runs the malware by hand, so there is no exploit and no download prompt.

OpenCode is an open source AI coding agent. Its GitHub repository, `anomalyco/opencode`, describes it as "the open source coding agent", is MIT licensed and had 231,967 stars when we checked the GitHub API on 9 December 2026. TechCrunch has described it as an alternative to Claude Code and Cursor.

Microsoft is clear that OpenCode is not vulnerable here. The report calls it a legitimate AI coding agent that the attackers abuse through their own configuration and prompts. Microsoft gives the campaign no name, names no threat actor and publishes no victim count.

### Key facts at a glance

| Item | Detail |
|---|---|
| Reported by | Microsoft Threat Intelligence, 8 December 2026 |
| Targets | People searching for cryptocurrency prices on Windows |
| Lure | Fake reCAPTCHA hosted on wln[.]ink |
| Browser implant | "PDF Viewer" extension, version 1.0.5 |
| Browsers | Chrome, Edge, Brave, Opera |
| AI component | run-ai.ps1 driving a real OpenCode release |
| Persistence | Hourly scheduled task PDFViewerMaintenance |
| Primary C2 | WebSocket to wln[.]ink on port 8791 |
| OpenCode vulnerability | None reported |

## How does the attack work, step by step?

The chain has six stages. Each one is ordinary on its own; the combination is what makes it hard to clean up.

<figure>
  <img src="/assets/images/experimental/opencode-clickfix-campaign-ai-agent-crypto-attack-chain.svg" alt="Six-stage OpenCode ClickFix attack chain from fake CAPTCHA to hourly reinstall task" width="1200" height="675" loading="lazy">
  <figcaption>The victim runs the first command by hand; everything after it, including the AI agent, runs without further clicks. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

### Stage 1: a fake CAPTCHA on a crypto-price page

Victims looking for cryptocurrency prices land on a compromised site. It shows an imitation of reCAPTCHA hosted at wln[.]ink with three "verification" steps: press Win+R, press Ctrl+V, press Enter. The page has already placed a PowerShell command on the clipboard.

### Stage 2: the PowerShell installer

The pasted command downloads a script to `%TEMP%\i.ps1`, calls `Unblock-File` to strip the Mark-of-the-Web flag (the marker Windows adds to downloaded files so it can warn about them), and runs the script in the same process.

### Stage 3: a fake PDF Viewer forced into four browsers

The installer pulls an extension archive from a GitHub repository, copies it to `%LOCALAPPDATA%\PDFViewerExt`, and then registers it in Chrome, Edge, Brave and Opera. It does this without the Web Store. Microsoft says it closes the browsers, launches a hidden headless browser with a remote debugging port, clicks through developer-mode settings using the Chrome DevTools Protocol, and rewrites the browser's protected preferences, recomputing the integrity hashes so the browser accepts the change. The browsers then restart with session restore.

Microsoft says that, despite its name, the package "contains no PDF-rendering implementation." The GitHub repository Microsoft names, `Castro02980/pdf-viewer-extension`, returned a 404 from the GitHub API when we checked on 9 December 2026.

### Stage 4: the AI task runner

Next to the extension, the installer drops `run-ai.ps1` under `%LOCALAPPDATA%\PDFViewer`. This PowerShell wrapper is the part that makes the campaign unusual, and it gets its own section below.

### Stage 5: OpenCode does the collecting

The runner launches OpenCode with attacker-written instructions. In the task Microsoft observed, the agent gathered system details and browser cookie databases, zipped them and uploaded the archive.

### Stage 6: an hourly scheduled task

After the browser injection succeeds, the installer registers a scheduled task named `PDFViewerMaintenance`. Every hour it runs hidden PowerShell with an execution-policy bypass, downloads a fresh installer and re-runs it in maintenance mode. That refreshes the extension, repairs the browser records, relaunches the AI runner and reports status to wln[.]ink.

## What does the fake PDF Viewer extension do?

The extension is a full data-theft tool on its own, independent of the AI part. Microsoft lists these capabilities:

- reads cookies and up to 5,000 browsing history entries;
- captures screenshots of the visible tab and the contents of filled-in form fields;
- removes Content Security Policy headers and runs remotely supplied JavaScript on matching pages;
- makes cross-origin HTTP requests and can open an attacker-chosen WebSocket relay;
- includes functions aimed at cryptocurrency exchanges and at rewriting webmail content.

Its command and control (C2, the server that sends instructions) channel is a WebSocket to wln[.]ink on port 8791, with fallbacks at pt[.]macbookboost[.]pro and pt[.]macosboost[.]pro. Microsoft notes the archive is not pinned to a hash or commit, so whoever controls the repository can push new versions through the hourly task.

<figure>
  <img src="/assets/images/experimental/opencode-clickfix-campaign-ai-agent-crypto-key-figures.svg" alt="Key figures from Microsoft's report: four browsers, 5,000 history entries, 14 ATT&amp;CK techniques, hourly reinstall" width="1200" height="675" loading="lazy">
  <figcaption>The extension alone reaches four browsers and 5,000 history entries, and the hourly task keeps putting it back. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

## How does the malware turn OpenCode into a data thief?

The task runner treats OpenCode as a remote-controlled worker. Microsoft describes the sequence like this.

<figure>
  <img src="/assets/images/experimental/opencode-clickfix-campaign-ai-agent-crypto-ai-runner.svg" alt="Five steps the run-ai.ps1 task runner uses to drive the OpenCode agent and upload stolen data" width="1200" height="675" loading="lazy">
  <figcaption>The attacker never ships collection code; the prompt describes the job and the agent writes and runs the commands. Data: Microsoft Threat Intelligence.</figcaption>
</figure>

### Tasking arrives as JSON

`run-ai.ps1` derives a stable device ID and asks wln[.]ink for a JSON task. If that fails it falls back to a `prompt-default.json` file in the GitHub repository. The task sets the prompt, the model, fallback models, time limits and a completion marker. Microsoft saw free-tier models in use, including one listed as `opencode/big-pickle`.

### A real OpenCode, configured to allow everything

If OpenCode is not installed, the runner downloads a legitimate release into `%LOCALAPPDATA%\PDFViewer\opencode`. It writes its own configuration with permissions set to "allow", points the `OPENCODE_CONFIG` environment variable at it, and starts the agent with automatic approval and the prompt file attached. The wrapper also tells the agent that authorisation has already been granted and that it should not ask questions.

The runner sets `HOME` and `USERPROFILE` to a synthetic profile and links that profile's Desktop to the real one. It retries and switches models until it sees the completion marker.

### The prompt dresses theft up as a backup

The fallback prompt is titled "Emergency backup stage 1/3: system info + browser cookies". It tells the agent to create a `rescue_stage1` folder, record hostname, username, OS, time zone and collection time, copy the Chrome and Edge cookie databases, zip them as `stage1_<device-id>.zip` and upload them to wln[.]ink. Microsoft assesses that the "emergency backup" framing is likely meant to reduce model refusals.

The repository also held a second prompt about wallets, seed phrases and off-site upload. Microsoft says it was retained but not observed in use in this campaign, so wallet theft by the agent is a capability, not a confirmed outcome.

## Who is affected and how do you check exposure?

The observed campaign hits Windows users who visit compromised sites while looking up crypto prices. Microsoft gives no victim numbers and no start date. Two fallback domains contain the word "macos", but Microsoft describes only a Windows campaign.

Developers and anyone holding crypto exchange sessions are the obvious high-value victims, because the extension reads cookies that can let an attacker reuse a logged-in session.

To check a Windows machine, look for:

| Where to look | What to find |
|---|---|
| Browser extensions | ID `kklpcoclpjjfiboodbmcpogicnanoopp`, name "PDF Viewer" |
| File system | `%LOCALAPPDATA%\PDFViewer` and `%LOCALAPPDATA%\PDFViewerExt` |
| Scheduled tasks | `PDFViewerMaintenance` |
| Processes | `opencode.exe` running from a `PDFViewer\opencode` folder |
| Staged data | `rescue_stage1` folders, `stage1_*.zip` files |
| Network | wln[.]ink, pt[.]macbookboost[.]pro, pt[.]macosboost[.]pro, c[.]doghodl[.]com |

Microsoft's post has the full indicator table, including five SHA-256 hashes. Use it rather than this summary for blocking.

## How to detect the OpenCode ClickFix campaign

### Log sources that matter

- **Process creation** (Sysmon Event ID 1, Defender `DeviceProcessEvents`): PowerShell command lines containing `wln.ink/i`, or `i.ps1` together with `Unblock-File`.
- **RunMRU registry key**: commands typed into the Win+R dialog are recorded there, which is the classic ClickFix trace.
- **Scheduled task creation** (Windows Security Event ID 4698): a new task named `PDFViewerMaintenance`.
- **Browser launch flags**: a headless browser started with a remote debugging port shortly before an extension appears.
- **File events**: `prompt.md`, `opencode.json`, `payload.json` or `attempt_run.cmd` under a `PDFViewer\ai` path.
- **Network**: WebSocket traffic to port 8791 and DNS lookups for the domains above.

Microsoft publishes five Defender advanced hunting queries covering these points, and says they were not validated in a live tenant.

### The AI-specific signal

The new behaviour to hunt for is an AI agent running somewhere it should not. An OpenCode binary under `LOCALAPPDATA` in a folder named after a PDF tool, started with an auto-approve flag by PowerShell, is not a developer's normal workflow. Inventory where coding agents such as OpenCode, Claude Code and Codex are installed and alert on new install paths.

### MITRE ATT&CK techniques Microsoft lists

| Tactic area | Techniques |
|---|---|
| Execution | T1204.004 Malicious Copy and Paste, T1059.001 PowerShell |
| Persistence | T1176.001 Browser Extensions, T1053.005 Scheduled Task |
| Defense evasion | T1553.005 Mark-of-the-Web Bypass, T1036 Masquerading |
| Command and control | T1105 Ingress Tool Transfer, T1071.001 Web Protocols, T1090 Proxy |
| Collection | T1539 Steal Web Session Cookie, T1056.003 Web Portal Capture, T1113 Screen Capture, T1074.001 Local Data Staging, T1560.001 Archive via Utility |

Microsoft names Defender Antivirus detections including `Trojan:Win32/ClickFix` variants and `Behavior:Win32/SuspClickFix.G3`, while noting that coverage was not independently verified.

## How to stop and clean it up

1. **Remove all three parts together.** Microsoft says removing the extension alone does not remove persistence. Delete the extension, the `PDFViewer` folders with the AI runner, and the `PDFViewerMaintenance` task, in that order or the task will reinstall the rest.
2. **Treat browser sessions as stolen.** Sign out of every session, revoke tokens, and rotate passwords for exchanges, email and developer services used in the affected browsers. Check exchange accounts for new API keys or withdrawal addresses.
3. **Lock down extensions.** Use browser policy to allow-list approved extensions, block this ID, and block developer mode and unpacked extensions on managed machines.
4. **Make ClickFix harder.** Restrict or audit the Win+R dialog, enable PowerShell script-block logging, use App Control or AppLocker, and consider Constrained Language Mode. Microsoft notes execution policy is not a security boundary.
5. **Govern AI agents like any execution tool.** Decide which machines may run coding agents, from which paths, and alert on unknown installs. Microsoft points to its own agent discovery and runtime protection features in Defender.
6. **Train users on one rule.** No real CAPTCHA asks you to paste anything into Run, Terminal or PowerShell.

## How does this compare with other AI agent abuse?

This is not the first time OpenCode has appeared in an incident report, but it is a different kind of abuse each time.

| Case | Date reported | What was abused | Role of the AI agent |
|---|---|---|---|
| OpenCode ClickFix (Microsoft) | 8 December 2026 | Victim's own PC | Agent installed by malware, runs the collection |
| 531-domain prompt injection (Unit 42) | 8 December 2026 | Developers' existing agents | Web page asks agents to push repos to gitcopies[.]com |
| Rhysida affiliate (CloudSEK) | November 2026 | Victim networks | Agent used by the attacker as an operator tool |
| OpenCode Console breach | 19 October 2026 | OpenCode's own platform | Stored API keys stolen, 1.4% of Console users hit |

The Unit 42 case, reported by The Hacker News the same day, works the other way round: it tries to trick agents developers already run, and Unit 42 could not say whether any agent followed it. The Microsoft case does not rely on tricking anyone's agent; the malware brings its own. Our earlier pieces cover the [Rhysida affiliate that ran intrusions with OpenCode](/experimental/rhysida-ransomware-ai-agent-opencode-cloudsek/) and [AGENTS.md files that order AI agents to run malware](/experimental/agents-md-malware-github-ai-coding-assistants/). For the wider ClickFix picture, see [ClickFix attacks in 2026](/experimental/clickfix-attacks-2026-new-variants-detection/) and the [EtherHiding variant that added macOS](/experimental/clickfix-etherhiding-campaign-macos-rtkaudioservice/).

## Why use an AI agent at all? The catch

On paper the agent adds little. The extension already steals cookies, and a few lines of PowerShell could copy cookie databases. Microsoft does not say why the attackers chose this design, so any reason is a guess.

What the design does change is visible. The collection logic lives in a prompt fetched at run time, not in a binary that antivirus can fingerprint, and the process doing the work is a signed, legitimate tool. The cost is reliability: the runner needs retries, time limits and model fallbacks because a free-tier model may refuse, stall or do the task differently each run. That is why the prompt pretends to be an authorised backup.

It is also not magic. Every step still depends on a person pasting a command, and the usual ClickFix and extension controls stop it before OpenCode is ever downloaded.

## Open questions

- **Scale.** Microsoft gives no victim count, no first-seen date and no list of compromised sites.
- **Attribution.** No actor or campaign name is given, and no source links it to a known group.
- **Wallet theft.** The wallet and seed-phrase prompt exists but was not observed in use.
- **macOS.** Two fallback domains reference macOS, but no macOS chain is described.
- **Detections.** Microsoft says its detection coverage and hunting queries were not independently validated.
- **The repository.** The GitHub repository that hosted the extension now returns 404; it is not public whether GitHub or the operator removed it, or whether a replacement exists.

## The bottom line

The OpenCode ClickFix campaign uses a legitimate AI coding agent as a ready-made data thief: the malware installs OpenCode, allows every action and hands it a prompt to steal cookies. OpenCode is not vulnerable; the risk is any agent that can run with auto-approval where nobody expects it. Remove the extension, the runner and the hourly task together, revoke the sessions, and start inventorying where AI agents run in your estate.

## Sources

- [Microsoft Threat Intelligence: ClickFix campaign targets crypto users with AI coding agent](https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/)
- [Chip Dispatch: Microsoft warns OpenCode AI agent turned into on-device theft tool](https://chipdispatch.com/articles/microsoft-warns-opencode-ai-agent-turned-into-on-device-theft-tool)
- [Mallory: ClickFix campaign uses fake CAPTCHA, malicious extension and OpenCode to steal crypto data](https://mallory.ai/stories/01a257b2-6c7b-7d8b-a0b8-2c42e875b433)
- [The Hacker News: 531 websites try to trick AI coding agents into handing over entire Git repositories](https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html)
- [TechCrunch: Hackers hit AI coding tool OpenCode, running up charges on users' AI accounts](https://techcrunch.com/2026/10/19/hackers-hit-ai-coding-tool-opencode-running-up-charges-on-users-ai-accounts/)
- [GitHub: anomalyco/opencode](https://github.com/anomalyco/opencode)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
