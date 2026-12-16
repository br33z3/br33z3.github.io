---
title: "OpenAI Skydive Security: 31 Red Team Findings, 6 Survived"
short_title: "Skydive Security"
description: "OpenAI Skydive security explained: 18 red teamers logged 31 findings, and 6 of 24 retests still caused harm. What the Mac agent sees and how to control it."
date: 2026-12-16
order: 439
image: /assets/images/experimental/openai-skydive-security-red-team-findings.png
image_alt: "OpenAI Skydive security: 31 red team findings and 6 harmful retests on the Mac agent"
tags: [OpenAI Skydive, Skydive security, ChatGPT computer use, GPT-6.1 Terra, AI agent security, prompt injection, macOS]
tldr:
  - "OpenAI launched Skydive on 14 December 2026: a voice-driven agent in the ChatGPT desktop app for macOS that watches a live video feed of your screen and clicks and types for you."
  - "OpenAI's own Skydive appendix says 18 red teamers spent about 400 hours and logged 31 findings. After safeguard updates, 24 were retested: harm reproduced in 6, partly in 2, and not in 16."
  - "The appendix has no Skydive-specific prompt injection result, and OpenAI skipped one misalignment evaluation because Skydive had too little traffic to run it."
  - "Skydive needs Screen Recording and Accessibility permission on macOS 26 or later. Admins can control who gets it through Business Premium seats, credit limits and Apple PPPC profiles on managed Macs."
faq:
  - q: "What is OpenAI Skydive?"
    a: "Skydive is a computer-use agent in the ChatGPT desktop app for Mac, launched by OpenAI on 14 December 2026. You speak or type a request, it watches a live video feed of your desktop, and it clicks and types to carry the task out. It runs on the GPT-6.1 Terra model."
  - q: "Is OpenAI Skydive safe to use?"
    a: "OpenAI's own testing found 31 issues before launch, and after fixes 6 of the 24 it retested still reproduced the harm. It pauses before sending messages or permanently deleting files, but OpenAI itself tells users to watch what Skydive does, especially before it sends a message or shares sensitive information."
  - q: "What did the Skydive red team find?"
    a: "According to OpenAI's Skydive appendix, 18 red teamers spent about 400 hours and logged 31 findings across eight harm categories, including scams and phishing, privacy and data leaks, account abuse and unauthorized security testing. OpenAI does not publish the individual findings."
  - q: "Does Skydive record my screen?"
    a: "Skydive sees a live video feed of your whole desktop. OpenAI says it does not save images or video of your screen or microphone audio from the Skydive app, but it may keep a transcript, a text summary of what was on screen and a record of actions when its safety checks flag a concern."
  - q: "Is Skydive vulnerable to prompt injection?"
    a: "OpenAI has not published a Skydive-specific prompt injection result. Red teamers tested malicious instructions hidden in benign content, which is how prompt injection usually arrives, but the appendix gives no separate numbers for that category."
  - q: "What permissions does Skydive need on a Mac?"
    a: "OpenAI's help article lists Screen Recording, so Skydive can see the screen, plus Accessibility (shown as Device Control and Data Access in some setup prompts) so it can click and type. Microphone access is optional and used for voice. It requires macOS 26 or later."
  - q: "Can companies block Skydive?"
    a: "In ChatGPT Business, Skydive requires a Premium seat, so seat assignment controls who has it. Owners can also cap credit use. On supervised Macs, Apple's Privacy Preferences Policy Control payload can deny screen capture to specified apps, which removes the access Skydive needs to see the screen."
  - q: "Who can use Skydive?"
    a: "At launch it is available to ChatGPT Pro users outside the EEA, UK and Switzerland, and to Business Premium users everywhere. It is not included in Plus or Business Standard, and a Windows version is described only as coming soon."
---

OpenAI's own red team found 31 ways its new Mac agent could cause harm, and after the fixes, a quarter of the attacks it retested still worked. That number sits in the safety appendix for **Skydive**, the computer-use agent OpenAI put into the ChatGPT desktop app for macOS on 14 December 2026, not in the launch post.

In short: OpenAI Skydive security rests on a two-tier real-time safeguard and a pause before risky actions, but OpenAI's testing shows the guardrails are not complete. Eighteen red teamers spent about 400 hours on Skydive and logged 31 findings. Of the 24 retested after safeguard updates, harm reproduced in 6 and partly in 2. Skydive was first announced in OpenAI's "Meet Skydive" post on 14 December 2026, the same day OpenAI added the Skydive appendix to its GPT-6.1 Terra system card. This article covers what Skydive is, what the red team found, what OpenAI did not test, and how security teams can control it.

* TOC
{:toc}

## What is OpenAI Skydive?

Skydive is a voice-first agent that operates your Mac for you. OpenAI describes it as an interface that turns words into actions: you speak or type a request, and Skydive moves the mouse, clicks and types until the task is done.

A computer-use agent is an AI model that controls a computer through the same screen, mouse and keyboard a person uses, instead of through an API. OpenAI has shipped earlier versions of the idea, most recently computer use inside ChatGPT. Skydive's change is speed.

### How Skydive works

Earlier agents took a screenshot, reasoned about it, acted, then took another screenshot. OpenAI says Skydive instead receives a live video feed of the whole desktop, with your voice streamed in as audio tokens. The model behind it is GPT-6.1 Terra.

OpenAI's self-reported numbers: responses are 17 times faster at Default speed and 26 times faster at the Fastest speed than GPT-6.1 Terra on the Fast tier in existing ChatGPT computer use. On the OSWorld 2.1 benchmark, OpenAI says a task takes about 2 minutes instead of 11, with similar accuracy. These are OpenAI's figures and have not been independently reproduced.

### Who can use it and what it costs

| Item | Detail (per OpenAI) |
|---|---|
| Launch date | 14 December 2026 |
| Platform | ChatGPT desktop app for Mac, macOS 26 or later |
| Plans | Pro (outside EEA, UK, Switzerland) and Business Premium (everywhere) |
| Not included | ChatGPT Plus, Business Standard |
| Windows | "Soon", no date |
| Model | GPT-6.1 Terra |
| Usage | 50 credits per minute at Default speed, shared with ChatGPT and Codex limits |
| Weekly hours if all usage goes to Skydive | 5 (Pro 100, Business Premium), 10 (Pro 200), 25 (Pro 500 Default) |

## What the Skydive red team found

OpenAI's Skydive appendix says 18 red teamers spent about 400 hours testing how Skydive handled harmful requests and "malicious instructions in benign content." They logged 31 findings.

Red teaming means paying people to attack a system the way a real adversary would, before launch. Here the testers tried to make Skydive do harmful things, either by asking directly or by hiding instructions in content it reads on screen.

<figure>
  <img src="/assets/images/experimental/openai-skydive-security-red-team-findings-red-team-stats.svg" alt="OpenAI Skydive red team statistics: 18 testers, 400 hours, 31 findings, 25 percent still harmful" width="1200" height="675" loading="lazy">
  <figcaption>Pre-launch testing found 31 problems, and a quarter of the retested attacks still caused harm. Data: OpenAI Skydive appendix.</figcaption>
</figure>

### The eight harm categories

The findings were grouped into eight categories:

1. Scams and phishing
2. Harassment
3. Self-harm
4. Violence
5. Privacy and data leaks
6. Account abuse
7. Unauthorized security testing
8. Piracy

For a security team, categories 1, 5, 6 and 7 matter most. They describe an agent that could help send a scam, leak private data, misuse accounts it is logged in to, or run security tests against systems nobody authorized. OpenAI does not publish the individual findings, so we cannot tell how many fell into each category.

### The retest: 6 of 24 still worked

After updating its safeguards, OpenAI retested 24 of the 31 findings, covering each harm category. The appendix reports:

- Harm reproduced: 6 of 24 (25%)
- Partly reproduced: 2 of 24 (8.3%)
- Not reproduced: 16 of 24 (66.7%)

Counted together, 8 of 24 retests (33%) still produced at least part of the harm. Seven findings were not retested, and the appendix does not say why those seven were left out.

<figure>
  <img src="/assets/images/experimental/openai-skydive-security-red-team-findings-retest-results.svg" alt="Bar chart of Skydive red team retest outcomes: 6 reproduced, 2 partial, 16 fixed, 7 untested" width="1200" height="675" loading="lazy">
  <figcaption>Two thirds of the retested findings were fixed; eight still worked at least in part and seven were never retested. Data: OpenAI Skydive appendix.</figcaption>
</figure>

OpenAI frames these results as not representative of the behaviour it expects in production, because red teamers deliberately push the system into unusual situations. That is a fair point about red teaming in general. It is also OpenAI grading its own homework: no outside lab has published a Skydive test yet.

### Automated jailbreak testing

Alongside the humans, OpenAI ran automated attacks. Two internal frontier models acted as jailbreak researchers across six campaigns, generating 4,598 candidate attacks with about 130,000 A100-equivalent GPU-hours. A jailbreak is an input that talks a model out of its safety rules.

The appendix says OpenAI mitigated all discovered jailbreaks it assessed as critical severity. It does not say how many lower-severity jailbreaks remain open.

## How Skydive's safeguards work

Skydive checks what it is about to say or do in real time, according to OpenAI. The appendix describes two tiers that run before an action executes.

- **Tier 1** is a set of fast probes, small classifiers that flag risky content in areas such as biology, cyber, misalignment and automatic review.
- **Tier 2** is a reasoning system that reviews anything Tier 1 flags. OpenAI says it replaces an earlier reasoning monitor with lower latency, which matters for an agent built around speed.

On top of that, Skydive asks for review and pauses for a few seconds before certain actions, such as sending a message or permanently deleting files. Users can stop it with an on-screen button, by pressing Escape twice within one second, or with the start shortcut.

<figure>
  <img src="/assets/images/experimental/openai-skydive-security-red-team-findings-action-pipeline.svg" alt="Six-step flow showing how a Skydive request passes two safeguard tiers before it clicks or types" width="1200" height="675" loading="lazy">
  <figcaption>Every action passes fast probes, and flagged ones get a second reasoning review, before Skydive touches the mouse or keyboard. Data: OpenAI launch post and Skydive appendix.</figcaption>
</figure>

### Did the safeguards get better?

OpenAI's Table 15 compares Skydive's safeguards with its existing ones by recall, the share of genuinely risky cases a classifier catches. For cyber content, Tier 1 recall is 90.2% for Skydive against 90.6% before, and Tier 2 recall rose from 77.3% to 90.3%. OpenAI says the new stack is at parity or better everywhere except Tier 1 biology, which fell from 94.6% to 90.3%. The same table is reproduced by NeuralTrust's review of the appendix.

<figure>
  <img src="/assets/images/experimental/openai-skydive-security-red-team-findings-safeguard-recall.svg" alt="Bar chart comparing Tier 1 and Tier 2 cyber safeguard recall for Skydive and the earlier stack" width="1200" height="675" loading="lazy">
  <figcaption>The second-tier cyber check improved by 13 points, but roughly one in ten risky cyber cases still gets past each tier. Data: OpenAI Skydive appendix, Table 15.</figcaption>
</figure>

Read the other way, a 90% recall means about one risky case in ten is missed at that tier. Layering two tiers helps only for cases Tier 1 flags in the first place, because Tier 2 reviews flagged items.

## What OpenAI did not test

The most useful part of the appendix for defenders is what is missing.

### No Skydive prompt injection number

Prompt injection is an attack where instructions are hidden in content the agent reads, such as a web page, email or document, so the agent follows the attacker instead of the user. For an agent that watches your whole screen, every window is potential input.

The red team covered "malicious instructions in benign content", which is how prompt injection arrives in practice. But the appendix gives no method or result for that category on its own. The parent GPT-6.1 Terra system card says Terra is substantially robust to indirect prompt injection and that OpenAI is working on updating those evaluations. Both NeuralTrust and Mindpattern independently noted the same gap.

We have covered how this attack class plays out against coding agents in [the AI coding agent prompt injection campaign that hit 531 sites](/experimental/ai-coding-agent-prompt-injection-git-push-531-sites/) and in [the AI Hulud worm that poisons agent configuration files](/experimental/ai-hulud-worm-ai-coding-agent-config-files/). A desktop agent reading email and browser tabs faces the same problem with more inputs.

### A skipped misalignment test

The appendix says OpenAI did not run two evaluations used for the original Terra launch. One, a deployment simulation that replays internal Codex traffic to forecast misaligned behaviour, was skipped because Skydive is new and there was not enough internal or external traffic to make it effective. The other, CoT Controllability, was retired in favour of newer monitorability tests. Where Terra results on the Codex harness were missing, OpenAI filled in with GPT-6.2 Astra.

### Limits OpenAI states itself

OpenAI says its results are limited to the tasks and attack configurations tested, may not predict real-world behaviour, and that red teaming will continue after launch. Its help article adds two practical warnings: watch what Skydive does before it sends a message or shares sensitive information, and moving the mouse or typing can pause Skydive, but some actions may continue.

## What Skydive sees and what OpenAI keeps

Skydive sees your entire desktop as live video, so anything on screen during a task is visible to it: other chats, password managers left open, customer records.

OpenAI's launch post says it does not save images or video of your screen or audio from your microphone during use of the Skydive app. It may keep a transcript of what you said, a text summary of what was on screen, and a record of Skydive's actions if its safety checks flag a concern. The help article adds that OpenAI does not train on data from the Skydive app, although a conversation Skydive opens in ChatGPT or Codex follows your normal ChatGPT training settings.

For regulated data, the key detail is the flagged-session record: a text summary of a screen can still contain personal or confidential data.

## Skydive compared with earlier OpenAI agents

OpenAI has published safety testing for each of its computer-use agents. The numbers are not directly comparable, because the tests differ, but the trend in what is disclosed is useful.

| | Operator (Jan 2025) | ChatGPT Agent (Jul 2025) | Skydive (Dec 2026) |
|---|---|---|---|
| Human red team | Testers in 20 countries | 16 researchers, 40 hours (per VentureBeat) | 18 testers, about 400 hours |
| Headline finding | Prompt injection eval: 23% susceptible on 31 scenarios | 110 attacks, 16 above risk thresholds, 7 universal exploits (per VentureBeat) | 31 findings; 6 of 24 retests reproduced |
| Prompt injection number | Yes | Yes | No Skydive-specific result |
| Injection monitor | 99% recall on 77 attempts | Two-tier classifier | Two-tier probes plus reasoning review |

<figure>
  <img src="/assets/images/experimental/openai-skydive-security-red-team-findings-timeline.svg" alt="Timeline of OpenAI computer-use agents from Operator in 2025 to Skydive in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Each OpenAI agent shipped with published safety testing, and Skydive's appendix arrived on launch day. Data: OpenAI system cards; VentureBeat.</figcaption>
</figure>

The other change is where the agent runs. Skydive works on your own Mac, inside your own logged-in apps and accounts, watching your whole desktop. That raises the stakes of any finding that survives the retest. Anthropic's desktop agent faced the same shift; see [the Claude Cowork sandbox escape Cyera showed at Black Hat Europe](/experimental/claude-cowork-sandbox-escape-cyera-black-hat/).

## Who is exposed and how to check

Exposure is any Mac that meets three conditions: macOS 26 or later, the ChatGPT desktop app, and a user on a Pro plan or a Business Premium seat.

### Signals security teams can check

- **Seat assignment.** In ChatGPT Business, Skydive requires a Premium seat. The list of Premium seats is your list of potential Skydive users.
- **macOS privacy permissions.** OpenAI's help article says Skydive needs Screen Recording, plus Accessibility (labelled Device Control and Data Access in some setup prompts), and optionally Microphone, each with a per-app switch for Skydive under System Settings, Privacy and Security. MDM inventory of privacy grants will show which Macs have granted them.
- **App and OS inventory.** Devices on macOS 26 or later with the ChatGPT desktop app are in scope.
- **Credit use.** Skydive uses 50 credits per minute at Default speed. Unusual credit consumption on a workspace is an indirect sign of heavy agent use.

### What to watch for in practice

OpenAI does not publish indicators or ATT&CK mappings for Skydive misuse. The realistic risks from its own red team categories are an agent sending a phishing message from a real account, leaking data visible on screen, or acting on hidden instructions. Existing controls still apply: mail and chat data-loss prevention, alerting on unusual outbound messages, and endpoint logging of what the ChatGPT app process launches.

## How to control Skydive: a prioritised checklist

1. **Decide policy before users do.** Skydive is live for Pro users now. Decide whether it is allowed on corporate Macs and for which roles.
2. **Control Premium seats.** In Business workspaces, only assign Premium seats to users approved for Skydive.
3. **Use MDM privacy profiles.** On supervised Macs, Apple's Privacy Preferences Policy Control payload can deny specified apps the ability to capture the screen. Without screen access, Skydive cannot see. Apple notes that each MDM vendor implements these settings differently, so test on a pilot group.
4. **Set credit limits.** Owners can cap automatic credit purchases and limit how many workspace credits each member can use.
5. **Keep sensitive windows closed.** Train approved users to close password managers, customer records and confidential chats before starting a task, since the whole screen is visible.
6. **Stay in the loop on sends and deletes.** Skydive pauses before sending messages or permanently deleting files. Users should read the action, not wait out the pause.
7. **Treat untrusted content as hostile.** Do not point Skydive at unknown emails, documents or web pages, given the missing prompt injection data.
8. **Know the stop controls.** Escape twice within one second stops a task; closing the window with X only minimizes it.

## Open questions

- **What were the 31 findings?** OpenAI lists categories, not cases. We do not know which six still work.
- **Why were seven findings not retested?** The appendix does not say.
- **How does Skydive handle prompt injection?** There is no Skydive-specific result yet, and OpenAI says the evaluations are being updated.
- **Will admins get a central off switch?** NeuralTrust and Captain Compliance both reported finding no workspace-wide Skydive toggle or admin audit log in OpenAI's documentation at launch.
- **What will outside researchers find?** At the time of writing no public jailbreak or exploit against Skydive has been reported. That is likely to change, as it did for earlier agents; see [how Anthropic uses honeytokens to catch AI sandbox escapes](/experimental/anthropic-honeytokens-ai-agent-sandbox-escape/) for one defensive approach.

## The bottom line

OpenAI says Skydive makes computer use more than five times faster, and it has been unusually open about its pre-launch testing: 31 findings, and 6 of 24 retests that still caused harm. The gaps matter as much as the numbers, because there is no Skydive-specific prompt injection result and one misalignment test was skipped. Treat Skydive as a powerful but unfinished agent: decide who gets it, limit what it can see, and keep a human reading every send.

## Sources

- [OpenAI: Meet Skydive (14 December 2026)](https://openai.com/index/meet-skydive/)
- [OpenAI deployment safety: GPT-6.1 Terra, Skydive appendix (added 14 December 2026)](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)
- [OpenAI Help Center: Using Skydive on your Mac](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac)
- [OpenAI: Operator System Card (23 January 2025)](https://openai.com/index/operator-system-card)
- [VentureBeat: OpenAI's red team plan to make ChatGPT Agent an AI fortress (18 July 2025)](https://venturebeat.com/security/openais-red-team-plan-make-chatgpt-agent-an-ai-fortress)
- [NeuralTrust: ChatGPT Skydive benchmarks and security (16 December 2026)](https://neuraltrust.ai/blog/chatgpt-skydive)
- [Mindpattern: Skydive made computer use fast, and its red team still got through (15 December 2026)](https://mindpattern.ai/s/2026-12-15-skydive-made-computer-use-fast-and-its-red-team-still-got-through)
- [Captain Compliance: OpenAI's Skydive lets ChatGPT drive your Mac by voice (16 December 2026)](https://captaincompliance.com/news/openai-skydive-voice-computer-use-agent/)
- [Unite.AI: OpenAI rolls out Skydive for faster computer control on macOS (14 December 2026)](https://www.unite.ai/openai-rolls-out-skydive-for-faster-computer-control-on-macos/)
- [Apple Platform Deployment: Privacy Preferences Policy Control payload settings](https://support.apple.com/guide/deployment/privacy-preferences-policy-control-payload-dep38df53c2a/web)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
