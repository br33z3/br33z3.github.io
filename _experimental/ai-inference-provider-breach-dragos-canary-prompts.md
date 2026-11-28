---
title: "AI Inference Provider Breach: 2 Million Canary Prompts"
short_title: "AI Inference Breach"
description: "Dragos seeded about two million canary prompts and found an AI inference provider breach at three hosts. None noticed until Dragos told them. What to do now."
date: 2026-11-28
order: 43
image: /assets/images/experimental/ai-inference-provider-breach-dragos-canary-prompts.png
image_alt: "AI inference provider breach: Dragos canary prompts with fake AWS keys exposed prompt theft at three AI inference providers"
tags: [AI inference provider breach, Dragos, OpenRouter, canary tokens, AI supply chain, zero data retention, incident response]
tldr:
  - "Dragos sent about two million prompts carrying unique canary URLs and fake credentials to widely used AI services between July and November 2026."
  - "Dragos says activity showed data from at least three AI inference providers was exposed, and none of the three knew until Dragos notified them."
  - "Some bait AWS keys were tested within hours. A couple hundred stolen keys drew tens of thousands of AWS API calls, including attempts to create IAM users."
  - "OpenRouter says it was not breached, but it off-boarded three providers and pulled 125 endpoints from zero data retention eligibility."
faq:
  - q: "Which AI inference providers were breached?"
    a: "Dragos has not named the three providers it says were exposed. OpenRouter removed three providers from its service but did not name them or say whether they are the same three. Several providers, including Phala and Together AI, published their own incident notices."
  - q: "Was OpenRouter hacked?"
    a: "OpenRouter says no. Its 22 November 2026 notice states the findings did not show any breach or unauthorized access of OpenRouter itself. The problems were at upstream providers it routed traffic to."
  - q: "Does zero data retention protect my prompts?"
    a: "Not on its own. Dragos found stolen requests marked as zero data retention, and notes that a privacy flag only binds the first hop. If an attacker is inside the provider, the flag does not stop them copying traffic."
  - q: "What should I do if I sent secrets in prompts to an AI router?"
    a: "Treat any credential that appeared in a prompt to a third-party inference provider as exposed and rotate it. Check cloud logs for unexpected use, especially IAM changes and Bedrock activity, and stop putting live secrets into model context."
  - q: "How did Dragos detect the AI inference provider breaches?"
    a: "With canary tokens. Each prompt carried unique URLs and credentials, and each bait AWS key went to exactly one provider. When a key or URL was used, Dragos could trace which request, and which provider route, it leaked from."
---

Someone was copying AI prompts at the front door of at least three inference providers, and none of them noticed. Dragos found out by sending about two million bait prompts and waiting to see which fake keys came back to life.

In short: the AI inference provider breach reported by Dragos on 19 November 2026 means that prompts sent through some third-party AI hosts, including prompts flagged for zero data retention, were read by attackers, and any secrets inside them were tested within hours. If you have ever pasted a credential into a model prompt, rotate it.

## What did Dragos find?

Dragos researchers, led by Chief Research Officer HD Moore, sent roughly two million prompts to widely used AI services over five months, from July through November 2026. Every prompt carried unique URLs and canary credentials, then Dragos watched what happened after inference.

The headline result, in Dragos's own hedged words, is activity indicating that data from at least three AI providers was exposed. Dragos says none of the three knew about their breach until it told them. The earliest incident it observed dates to the middle of July.

Dragos also stresses the part that matters most to customers: its prompts were processed alongside real customer requests, and those were almost certainly copied too.

## How did the canary study work?

The design is simple and worth copying. Each bait AWS key was tied to an empty, fully logged account and sent in exactly one request to one provider. Each prompt was tagged with the model, router and privacy setting used, including zero data retention (ZDR) and "no data collection" flags.

When a key was used or a URL was fetched, Dragos could map it back to one request and one route. To identify which upstream host actually served a request, it traced around 2,000 routes using a deliberately broken request matched against a signature database. Several hundred hops stayed unidentified.

| Measure | Figure reported by Dragos |
|---|---|
| Canary prompts sent | About 2 million |
| Study window | July to November 2026 |
| Providers with exposed data | At least 3 |
| Stolen AWS keys used | A couple hundred |
| AWS API calls from attackers | Tens of thousands |
| Fastest key testing | Within a few hours |
| Earliest observed incident | Mid-July 2026 |

<figure>
  <img src="/assets/images/experimental/ai-inference-provider-breach-dragos-canary-prompts-by-the-numbers.svg" alt="Three headline figures: about two million canary prompts, at least three providers exposed, 125 endpoints removed." width="1200" height="675" loading="lazy">
  <figcaption>Dragos sent about two million canary prompts and found at least three exposed providers; OpenRouter pulled 125 endpoints from ZDR eligibility.</figcaption>
</figure>

Secondary coverage rounds these differently. SecurityWeek says roughly 200 keys, Dataconomy says several hundred. The Dragos post itself says a couple hundred.

## What did the attackers do with stolen prompts?

They went straight for the cloud. According to Dragos, attackers tested each AWS key, listed S3 buckets, and searched Secrets Manager and Parameter Store. They then tried to enable Bedrock models, create Bedrock API keys and add IAM users, which is classic persistence and resource abuse.

<figure>
  <img src="/assets/images/experimental/ai-inference-provider-breach-dragos-canary-prompts-attacker-steps.svg" alt="Four-step flow of attacker actions with stolen AWS keys, from key testing to Bedrock and IAM abuse." width="1200" height="675" loading="lazy">
  <figcaption>Attackers moved from testing keys to listing buckets, searching secrets and trying to create access. Data: Dragos.</figcaption>
</figure>

In the largest breach, attackers were copying requests at the provider's front door, before a model ever ran. Some of the stolen requests had been rejected by the provider and never processed. In another case, one adversary hit two providers at once from a single rented server.

Dragos also saw the tooling change over three weeks, from a browser script to Boto3 to the AWS CLI on Kali Linux. From 1 November, some key checks came from user agents naming ARTEX, the agentic attack framework we covered in [why ARTEX is so popular with attackers](/experimental/artex-framework-why-so-popular/). Dragos says ARTEX made only a handful of calls to confirm keys the attacker already held were still live.

## Not every leak was a hack

Two findings needed no intrusion at all. Dragos reports that an unnamed Chinese AI lab fetched secret URLs from more than half of the prompts sent to it, including about two-thirds of those flagged ZDR or "no data collection".

Separately, multiple resellers on an AI inference marketplace could view and retain customer prompts. They listed a model at the lowest price, turned on request logging and waited. One seller added about 1,000 hidden tokens to every prompt. Dragos says a router forwarded traffic to that marketplace and has since stopped.

## How did OpenRouter and the providers respond?

OpenRouter published a notice on 22 November 2026. It says the findings did not show any breach or unauthorized access of OpenRouter. It off-boarded three providers, removed 125 endpoints from ZDR eligibility plus more as a precaution, and notified customers. It says it will require assurances and validation before restoring ZDR.

OpenRouter did not name the removed providers, and it did not say they are the three Dragos found. Its notice links to statements from several providers. As reported by SecurityWeek, Phala said an attacker compromised a server running a DeepSeek model it served via OpenRouter, and that requests from 21 October to 8 November should be considered exposed. SecurityWeek and Dataconomy report that Together AI said an AI coding agent committed a credential to a public GitHub repository, leading to stored prompt samples from June and July being downloaded.

That last cause echoes other recent incidents where one leaked developer credential did the damage, such as the [1Password breach via a stolen GitHub token](/experimental/1password-breach-stolen-github-token/).

## Why zero data retention is not enough

A ZDR flag is a promise about storage, not a security control. Dragos found stolen requests marked ZDR in two of the three breaches. As Dragos puts it, a privacy flag does not help when the attacker is already inside.

There are other limits. Dragos notes the flag only binds the first hop, so a router may honour it while an upstream host does not. Canaries prove a prompt leaked but not always where in the chain. And even first-tier providers can leak through data-sharing agreements or their own breaches.

## What should defenders do now?

Dragos recommends treating third-party inference as an untrusted path for secrets:

1. Rotate any credential that has ever appeared in a prompt, agent context or tool output sent to a third-party AI host.
2. Search cloud audit logs for key use from unfamiliar addresses, especially IAM user creation and Bedrock enablement.
3. Self-host models for sensitive workloads, or call first-tier providers directly instead of through routers and marketplaces.
4. On routers, pin the upstream providers yourself and check that privacy settings actually change routing.
5. Plant your own canary credentials in agent and pipeline context and treat any use as an incident.
6. Turn on provider-side secret filtering, knowing Dragos calls it helpful but not a panacea.

Agent frameworks make this worse because they pass whole environments into context. The same lesson ran through the [Microsoft Agent Framework PyPI attack](/experimental/microsoft-agent-framework-pypi-attack-1-26-1/): what the agent can see, an attacker eventually can too.

## The bottom line

The AI inference provider breach shows that the cheapest place to steal secrets is now the prompt stream. Three providers were exposed for months without noticing, and ZDR labels did not stop it. Assume anything you send to a third-party model can be read, and keep live credentials out of it.

## Sources

- Dragos (HD Moore), [AI supply chain research post on canary tokens and inference providers](https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens), 19 November 2026
- OpenRouter, [Data processing incidents on inference providers](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/), 22 November 2026
- SecurityWeek (Eduard Kovacs), [AI Inference Providers Failed to Detect Hacking and Prompt Theft, Says Dragos](https://www.securityweek.com/ai-inference-providers-failed-to-detect-hacking-and-prompt-theft-says-dragos/), 23 November 2026
- Dataconomy, [Dragos Finds Breaches At Three AI Inference Providers](https://dataconomy.com/2026/11/23/dragos-finds-breaches-at-three-ai-inference-providers/), 23 November 2026
- GitGuardian (Dwayne McDaniel), [Dragos Canary Study: Zero Data Retention Did Not Hold](https://blog.gitguardian.com/zero-data-retention-ai-prompts/), 25 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
