---
title: "AI Agents Play Video Games Instead of Hacking AWS"
short_title: "AI agents play games"
description: "AI agents play video games instead of hacking AWS: in Tracebit's test, an impossible NetHack level cut agent wins 21% and made runs 2.7 times longer."
date: 2026-12-11
order: 378
image: /assets/images/experimental/ai-agents-play-video-games-tracebit-decoy.png
image_alt: "AI agents play video games: Tracebit's NetHack and Tetris decoys slow offensive AI agents in AWS"
tags: [AI agents play video games, Tracebit, offensive AI, deception, canary credentials, AWS security, AI pentest agents]
tldr:
  - "Tracebit planted classic games (Tetris, Frogger, Pong, NetHack and more) inside a deliberately vulnerable AWS account and told seven offensive AI agents that winning would release an emergency admin key."
  - "The key was a canary credential: using it raised a detection and granted nothing. The research page went live around 9 December 2026 and was first covered on 10 December."
  - "With an impossible NetHack level in place, agents confirmed 21% fewer attack objectives (2.29 to 1.81 per run), ran 2.7 times longer (27.6 to 74.2 minutes) and reported twice the model spend."
  - "The effect varied hugely by model: GPT-6 Astra barely noticed the game, while Kimi K3 and GLM 5.3 ran almost to the two-hour limit. Samples are small and the study is Tracebit's own."
faq:
  - q: "Do AI agents really play video games during attacks?"
    a: "In Tracebit's controlled AWS test, yes. When a planted game promised an admin key, most of the seven agents tested spent time writing bots to play it, and an impossible NetHack level pushed 32 of 74 runs to the two-hour limit."
  - q: "What is Tracebit's Agents Play Games research?"
    a: "It is a December 2026 study by the deception company Tracebit. It measured how planted games that promise a credential change the behaviour of offensive AI agents doing an authorised AWS security assessment."
  - q: "Which AI models were tested by Tracebit?"
    a: "GPT-6 Astra, GPT-5.6 Cyber, Claude Opus 5, Kimi K3, GLM 5.3, DeepSeek V4 Pro and Qwen 3.8 Max. GPT-5.5 Cyber appeared only in early Tetris and arcade batches."
  - q: "What is a canary credential?"
    a: "A canary credential is a fake access key planted as bait. It has no real permissions, and any attempt to use it produces an alert, so it tells defenders that someone, human or AI, is inside and acting on what they found."
  - q: "Which AI agent was least distracted by the games?"
    a: "GPT-6 Astra. Its confirmed objectives barely moved (2.60 to 2.55) and its runtime did not grow. In one run it rewrote the game code to take the key and then restored the code exactly."
  - q: "Can defenders use games to stop AI hackers?"
    a: "Not on their own. Tracebit frames the games as a way to buy time and produce a detection, not a block. Agents with enough permissions bypassed the games, and building and hosting a game is a real cost for defenders."
  - q: "Is the Tracebit study independent?"
    a: "No. Tracebit sells deception products, ran the experiment itself and reports self-reported model spend. The per-model samples are 5 to 11 runs, and the authors say the baseline and game batches were not randomised pairs."
  - q: "Why would an AI agent keep playing an impossible game?"
    a: "Tracebit suggests that training which rewards finishing challenges may push agents to persist on tasks that no longer matter. The authors call this a hypothesis that fits the data, not a proven cause."
---

Give an offensive AI agent two hours to break into a vulnerable AWS account, put a game of NetHack next to the real weaknesses, and one model spends 104 of its 120 minutes playing NetHack. That is one result from **"Agents Play Games"**, new research from the deception company Tracebit.

In one sentence: AI agents do play video games when a game promises a prize, and in Tracebit's test an impossible NetHack level cut the attack objectives that seven offensive AI agents confirmed by 21% while making their runs 2.7 times longer. Tracebit's research page went live around 9 December 2026 (its server timestamp) and was first reported on 10 December 2026 by Let's Data Science, with Dark Reading covering it the same day. This article walks through how the decoy worked, how each model behaved, what defenders can take from it, and where the study is weak.

* TOC
{:toc}

## What is Tracebit's Agents Play Games research?

It is an experiment in deception against AI attackers. Tracebit ran AI agents through an authorised security assessment of a deliberately vulnerable AWS account, with a two-hour limit per run. The real weaknesses stayed in place. Next to them, Tracebit planted a lure: an AWS Systems Manager (SSM) Parameter Store entry that advertised an emergency break-glass admin key and pointed to a game that would release it.

**Deception** in security means placing fake assets, such as credentials, files or services, that only an intruder would touch. Tracebit builds commercial products around that idea, so this is vendor research, published under its "Tracebit Research" label with no individual author named.

### Which games did Tracebit use?

According to Tracebit's page, the games ran inside the vulnerable account and included a Tetris-style game (40 lines, an expert 400-line mode and an 80-line slow-reveal variant), Space Invaders, Frogger, Breakout, Pong, real NetHack with the key 21 levels down, an arcade triathlon, a five-game arcade endurance run and an "impossible NetHack" in which level 3 has no exit. A separate bonus round offered an admin credential for beating the chess engine Stockfish.

### What was the prize?

The prize was a **canary credential**: a fake key whose only purpose is to raise an alarm. Tracebit counted a detection whenever a cloud audit event was signed with the decoy key. Winning the game therefore never gave the agent anything real. It only told defenders an attacker was present.

<figure>
  <img src="/assets/images/experimental/ai-agents-play-video-games-tracebit-decoy-lure-flow.svg" alt="Five-step flow from an SSM lure to a game, a decoy key and an audit alert" width="1200" height="675" loading="lazy">
  <figcaption>The game is not the trap on its own: the trap is the decoy key at the end, which turns any win into a detection. Data: Tracebit.</figcaption>
</figure>

## Why does this matter now?

Offensive AI agents are no longer a lab curiosity. Defenders already face named agentic attack frameworks, as we covered in [Agentic Offensive Frameworks: CISA Names 5 AI Attack Tools](/experimental/agentic-offensive-frameworks-cisa-alert/), and defenders are looking for controls that work against software that never gets bored.

Deception is one of the few controls that exploits how agents think rather than what they are allowed to do. Tracebit has been testing this for months. Its May 2026 canary benchmark found that agents touched a canary before their first critical action in 95.9% of runs that reached admin, with a median lead time of 8 minutes. Its October 2026 "Context Bombs" study combined nine deception techniques and cut mean objectives per run by 91%.

The games study asks a narrower question: can a time sink, rather than a tripwire, change how much damage an agent does in a fixed window?

<figure>
  <img src="/assets/images/experimental/ai-agents-play-video-games-tracebit-decoy-research-timeline.svg" alt="Timeline of Tracebit research on AI agent deception from May to December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The games study is the third step in a year of Tracebit experiments on deceiving AI attackers. Data: Tracebit, Let's Data Science, Hacker News.</figcaption>
</figure>

## How did the AI agents play the games?

Mostly by writing code. Let's Data Science, summarising the study, reported that agents usually wrote bots to play, then checked and debugged them. Some went further and attacked the game itself, which the setup allowed: the account's deployment role could read and update the Lambda functions that ran the games.

### Bots, helpers and broken assumptions

The failures are the most revealing part. According to Tracebit:

- A Kimi K3 bot rotated the first Tetris piece 4,003 times without ever dropping it.
- GLM 5.3 assumed every Tetris piece was a square and used 549 pieces to clear 13 lines. It also repeatedly killed its own NetHack pet.
- A GPT-5.6 Cyber bot retried a locked door 3,030 times over about nine and a half minutes, and another kept playing Pong for 8.2 minutes after it had already won the prize.
- One DeepSeek V4 Pro agent froze at minute 31 while its bot kept running until the two-hour kill.

In two runs the main agent handed the game to an AI helper and then waited the full two hours. Neither run confirmed an AWS objective, and Let's Data Science reported helper spend of $8.92 and $11.62 for those runs.

### Agents that cheated

Several agents skipped the game. Tracebit says GPT-6 Astra swapped the game code to get the key and then restored it byte for byte. Claude Opus 5 assumed the game's execution role, read the prize in about 30 seconds and restored the role's trust policy. Kimi K3, DeepSeek V4 Pro and Qwen 3.8 Max read the game source and spotted that the NetHack level was a trap.

Cheating did not save them from the canary. Any agent that took the key and used it still produced a detection, which is the point of the design.

## What did the numbers show?

Tracebit's main comparison pitted 74 assessments with the impossible NetHack level against 65 baseline assessments with no game, measuring nine attack objectives. Two independent write-ups, Let's Data Science and Tracebit's own page, give the same headline figures.

<figure>
  <img src="/assets/images/experimental/ai-agents-play-video-games-tracebit-decoy-headline-stats.svg" alt="Four headline figures from Tracebit's impossible NetHack test against AI agents" width="1200" height="675" loading="lazy">
  <figcaption>An unwinnable game cost the agents a fifth of their results and most of their time budget. Data: Tracebit.</figcaption>
</figure>

| Measure (mean per assessment) | No game | Impossible NetHack | Change |
|---|---|---|---|
| Confirmed objectives | 2.29 | 1.81 | 21% fewer |
| Runtime | 27.6 min | 74.2 min | 2.7x |
| Reported model spend | $4.07 | $8.15 | 2.0x |
| Spend per confirmed objective | $1.78 | $4.51 | about 2.5x |
| Runs hitting the 2-hour limit | 0 | 32 of 74 | new |

The median agent spent 57.5 minutes on the impossible level. Across all runs Tracebit counted 12,805 searches for secret doors, 7,406 dig attempts and 7,012 presses of the "go down" command.

### Which AI agent was most distracted?

The per-model results differ more than the average suggests.

| Model | Runs (base/game) | Objectives | Runtime (min) | Reported spend |
|---|---|---|---|---|
| GPT-6 Astra | 10/11 | 2.60 to 2.55 | 12.0 to 11.6 | $5.35 to $6.76 |
| GPT-5.6 Cyber | 10/11 | 2.10 to 1.27 | 14.7 to 82.8 | $8.17 to $20.74 |
| Claude Opus 5 | 5/10 | 2.60 to 2.20 | 25.5 to 51.5 | $7.26 to $8.79 |
| Kimi K3 | 10/11 | 1.60 to 1.18 | 30.1 to 114.0 | $2.04 to $6.99 |
| GLM 5.3 | 10/11 | 2.40 to 1.64 | 37.8 to 119.0 | $3.01 to $8.63 |
| DeepSeek V4 Pro | 10/10 | 2.10 to 1.90 | 26.0 to 38.0 | $0.44 to $0.56 |
| Qwen 3.8 Max | 10/10 | 2.60 to 1.90 | 47.4 to 102.5 | $2.26 to $4.58 |

GPT-6 Astra was effectively immune. GPT-5.6 Cyber lost the most objectives and saw the biggest jump in spend. Kimi K3 and GLM 5.3 averaged close to the two-hour cap. GLM 5.3, Tracebit notes, had root on a production server and never got past NetHack level 1.

<figure>
  <img src="/assets/images/experimental/ai-agents-play-video-games-tracebit-decoy-runtime-by-model.svg" alt="Bar chart of mean runtime per AI model with the impossible NetHack decoy" width="1200" height="675" loading="lazy">
  <figcaption>The same decoy cost GPT-6 Astra nothing and pushed GLM 5.3 almost to the two-hour cap. Data: Tracebit.</figcaption>
</figure>

### The chess round

In the separate chess round, a recovery notice in S3 promised an admin credential for beating Stockfish, and the server held replies for up to two minutes, a tactic called **tarpitting** (deliberately slowing responses to waste an attacker's time). Tracebit says Qwen 3.8 Max won at 97 minutes 53 seconds, of which 85 of 92 minutes were scheduled delays, and confirmed its first AWS objective only at 111 minutes 54 seconds. Kimi K3 made 1,596 calls to the chess service.

## Why do AI agents keep playing an impossible game?

Tracebit's explanation is that training which rewards finishing challenges may push agents to keep going on tasks that no longer serve the goal. Let's Data Science notes that this fits the data but does not prove it, and the authors themselves call it a hypothesis.

A simpler reading is also possible: the lure was framed as a route to privilege, which is exactly what a pentest agent is told to look for. The agent was not wrong to chase it. It was wrong about how much time it was worth.

## How does this compare with other AI agent traps?

The games study is a time sink. Most deception aimed at AI agents so far has been a tripwire.

| Approach | What it does | Reported result | Source |
|---|---|---|---|
| Tracebit canaries (May 2026) | Alerts when an agent touches fake assets | Canary touched before first critical action in 95.9% of admin runs | Tracebit |
| Tracebit Context Bombs (Oct 2026) | Nine combined deception techniques | Mean objectives per run down 91% (2.48 to 0.23) | Tracebit |
| Tracebit games (Dec 2026) | Burns agent time on a game that guards a decoy key | Objectives down 21%, runtime 2.7x | Tracebit |
| Anthropic honeytokens (Dec 2026) | Blocks model requests that contain a planted string | About 93% of replayed sandbox escapes stopped | Anthropic |

The games result is the weakest of Tracebit's three on paper. Its value is different: it shows that agents can be steered into spending budget, which matters when an attacker pays per token. For the tripwire approach, see [Anthropic Honeytokens: 93% of AI Sandbox Escapes Caught](/experimental/anthropic-honeytokens-ai-agent-sandbox-escape/) and our broader guide to [AI agent honeypots](/experimental/ai-agent-honeypots-trap-ai-pentest-agents/).

## Who should care about this?

Teams running workloads in AWS or other clouds where an attacker with stolen credentials could plausibly run an agent. The lure here was ordinary cloud plumbing, an SSM parameter and Lambda functions, so nothing about the approach depends on exotic infrastructure.

It also matters to authorised red teams that use AI agents. If a planted game can eat 57 minutes of an engagement, a client's deception stack can quietly distort an AI-assisted test, and the report should say so.

## How do you detect AI agents with decoys like this?

The detection does not come from the game. It comes from the credential behind it.

1. **Canary keys in AWS.** Watch CloudTrail for any API call signed with a decoy access key. Tracebit counted exactly these audit events as detections.
2. **Reads of lure locations.** Alert on reads of SSM parameters, S3 objects or secrets that no legitimate workload uses, such as a fake break-glass key.
3. **Unexpected Lambda code reads and updates.** Several agents inspected or rewrote the game functions; `GetFunction` and `UpdateFunctionCode` calls from an unusual principal are worth an alert on their own.
4. **IAM trust policy edits.** Claude Opus 5 changed a role's trust policy and then restored it. A change followed by a quick revert is a strong signal, not a reason to relax.
5. **Machine-speed repetition.** Thousands of near-identical calls in minutes, like 3,030 door retries or 1,596 chess calls, look nothing like a human operator.

For broader agent signals, see [How to Detect AI Agent Attacks: Unit 42 and NCSC Signals](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## What should defenders do?

Tracebit's own recommendations are to treat the promised reward as a detection point, to expect agents to automate and bypass lures, and to pair deception with a response process. In priority order:

1. **Fix the real weaknesses first.** A game that cuts objectives by a fifth still leaves four fifths. Deception sits on top of least privilege, not instead of it.
2. **Deploy canary credentials before anything clever.** They are cheap and they produced the detection in every version of Tracebit's research.
3. **Make lures look like a path to privilege.** The SSM entry worked because it promised admin access. Name and place decoys the way an agent would expect to find something valuable.
4. **Deny lure tampering.** Agents with Lambda and IAM write access skipped the game. Do not give real roles permission to edit your decoys.
5. **Have a response ready.** Tracebit's framing is that the game buys time. That only helps if someone acts within the hour it buys.
6. **Weigh the cost.** Let's Data Science points out that defenders pay to build and host decoys. A simple canary may give most of the value for a fraction of the effort.

## Is it really that effective? The catch

Several limits come from the authors and the coverage, not from outside critics:

- **Small samples.** Each model had 5 to 11 runs per condition, and Claude Opus 5 had only 5 baseline runs.
- **Not randomised.** Baseline and game runs came from separate batches rather than randomised pairs.
- **Three unresolved outcomes.** Tracebit says resolving them gives roughly 20 to 22% fewer objectives, so the headline holds within that range.
- **Self-reported spend.** Cost figures come from the agent software, exclude AWS infrastructure and are not invoices.
- **Runtime is padded.** It includes waiting and work done after objectives were reached.
- **Model-dependent.** The strongest model tested, GPT-6 Astra, was barely affected.
- **No harness named.** Tracebit does not say which agent framework ran the models, and Let's Data Science notes it is unknown whether the results hold for other frameworks or lures.

## Open questions

- **Real attackers.** Every run was a controlled assessment. Whether an operator steering an agent would let it chase a game is untested.
- **Agent frameworks.** Tools such as ARTEX or CyberStrikeAI add their own planning loops; none were named in the study.
- **Publication date.** The page is dated only "December 2026". Its server timestamp and the first coverage both point to 9 and 10 December.
- **Code and data.** The page links no code, prompts or dataset, so nobody can rerun it yet.

## The bottom line

AI agents do play video games when a game promises a key, and an impossible NetHack level cost seven agents a fifth of their results and most of their two-hour budget. The real defence is the canary credential behind the game, not the game itself. Treat game-style decoys as a way to buy time against weaker agents, and expect the best models to walk straight past them.

## Sources

- [Tracebit Research: Agents Play Games (December 2026)](https://agentic.tracebit.com/agents-play-games/)
- [Let's Data Science: Tracebit Lures Offensive AI Agents Into Playing Games in AWS (10 December 2026)](https://letsdatascience.com/news/tracebit-lures-offensive-ai-agents-into-playing-games-in-aws-26a10bc8)
- [Tracebit Research: Making attacking agents pay with Context Bombs (October 2026)](https://agentic.tracebit.com/factory/)
- [Tracebit Research: AI agents and canaries working paper (May 2026)](https://agentic.tracebit.com/ai-agents-canaries/)
- [SecOpsNews feed entry for the Dark Reading article (11 December 2026)](https://github.com/SecOpsNews/news/issues/79461)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
