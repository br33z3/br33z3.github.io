---
title: "TheMailer Phishing Kit: AI Rewrites Until It Hits Inbox"
short_title: "TheMailer"
description: "TheMailer phishing kit plugs ChatGPT, Claude and Gemini into a loop that rewrites each email until it reaches the inbox. What Varonis found and how to defend."
date: 2026-11-28
order: 37
image: /assets/images/experimental/themailer-ai-phishing-kit-inbox-loop.png
image_alt: "TheMailer phishing kit using AI models in an Inbox Loop that rewrites phishing emails until they pass spam filters"
tags: [TheMailer, phishing kit, AI phishing, email security, Varonis, phishing-as-a-service]
tldr:
  - "TheMailer is a self-hosted phishing kit, advertised since March 2026, that connects to commercial AI models such as Claude, ChatGPT, Gemini, Grok, Mistral and DeepSeek through the buyer's own API key."
  - "Its Inbox Loop sends test emails, checks whether they land in spam, and has the AI rewrite them until a test copy reaches the inbox."
  - "Varonis says it sells for about $3,000 to $6,000 as a lifetime licence. The 24,829-email campaign and 145,133-address target list come from seller screenshots and are not independently verified."
  - "Because every recipient gets a different email and attachment, defenders should match on links, phone numbers, brands and sender behaviour, not on email text or file hashes."
faq:
  - q: "What is TheMailer?"
    a: "TheMailer is a commercial, self-hosted phishing kit described by Varonis Threat Labs in November 2026. It uses large language models to write, personalise and rewrite phishing emails, and looks like an email marketing tool from the inside."
  - q: "Which AI models does TheMailer use?"
    a: "According to Varonis, operators can pick Claude, ChatGPT, Grok, Gemini, Mistral, DeepSeek or OpenRouter and supply their own API key. Varonis says the kit's settings page tells operators to route AI traffic through proxies because some AI providers block cloud IP ranges."
  - q: "How much does TheMailer cost?"
    a: "Varonis reports a lifetime licence of roughly $3,000 to $6,000, paid in cryptocurrency through a Telegram sales bot. The price depends on the deal and on whether the AI modules are included."
  - q: "What is the TheMailer Inbox Loop?"
    a: "Inbox Loop is a feature that sends a test copy of a phishing email, checks a test mailbox over IMAP, and asks the AI to rewrite the message if it landed in spam. The cycle repeats until the test copy reaches the inbox."
  - q: "How do you defend against TheMailer phishing emails?"
    a: "Enforce SPF, DKIM and DMARC at p=reject, watch for lookalike and newly registered domains, follow full redirect chains at click time, and correlate reported emails on shared links, callback numbers and impersonated brands rather than on wording or file hashes."
---

A phishing email lands in spam. The kit notices, asks ChatGPT or Claude to reword it, and sends a new version to the same test inbox. It keeps going until one copy gets through.

TheMailer phishing kit is a commercial, self-hosted platform that connects to mainstream AI models and rewrites each phishing email until a test copy passes spam filters. Varonis Threat Labs researcher Daniel Kelley described it in a report that Cyber Press dates to 17 November 2026. It costs a few thousand dollars, and it removes the bad grammar that users have been taught to look for.

## What is TheMailer?

TheMailer is a phishing kit sold as a lifetime licence that buyers install on their own servers. Varonis says its interface resembles an email marketing tool, and it has been advertised on a cybercrime network since March 2026.

Buyers bring their own SMTP servers, proxies and target lists. The seller runs a Telegram channel and takes cryptocurrency through an automated sales bot, so a licence arrives without waiting for a human. Cyber Press adds that it is built on the commercial model behind SpamGPT, an earlier spam-as-a-service platform.

| Detail | What Varonis reports |
|---|---|
| Advertised since | March 2026 |
| Price | About $3,000 to $6,000, lifetime licence |
| Payment | Cryptocurrency via Telegram bot |
| AI providers | Claude, ChatGPT, Grok, Gemini, Mistral, DeepSeek, OpenRouter |
| Sales thread views | More than 24,000 |
| Campaign shown | 24,829 emails (seller screenshot) |
| Target list shown | 145,133 entries, mostly .co.jp and .ac.jp |

## How does the TheMailer Inbox Loop work?

Inbox Loop treats spam placement as feedback. The kit sends a test message, reads the test mailbox over IMAP, and if the message landed in spam, the AI rewrites it and the cycle starts again.

<figure>
  <img src="/assets/images/experimental/themailer-ai-phishing-kit-inbox-loop-inbox-loop.svg" alt="Five-step loop in which TheMailer tests a message, reads the mailbox and has AI rewrite it." width="1200" height="675" loading="lazy">
  <figcaption>Inbox Loop treats spam placement as feedback and repeats until a test copy reaches the inbox (Varonis).</figcaption>
</figure>

Operators can steer each rewrite with an "AI focus" field. The Varonis sample asks for a professional banking tone. A related tool, Inbox Finder, tries combinations of SMTP accounts, headers, encoding and DKIM settings against a seed mailbox until one combination reaches the inbox.

This is the part that matters. Older kits shipped one template and hoped. TheMailer runs the same trial and error a human spammer would, but without the human.

## What else does the kit do?

Most features exist to make every message look different. Varonis lists these:

- **AI Letter Builder** writes HTML emails from a short description, or imports real emails from a connected mailbox as templates.
- **AI Template Generator** rewrites text to replace spam trigger words and strip signs that a model wrote it.
- **Rotation** gives each recipient a fresh template and subject line. One sample impersonates a Robinhood "unusual activity" alert.
- **AI Autopilot** groups targets by mailbox provider, such as Gmail, Microsoft, GMX, Yandex and French ISPs, with per-provider spam notes that guide the AI.
- **File Templates** turn emails into PDFs named after the victim, with randomised metadata so every file hash is unique. It also builds SVG redirect files and calendar invites.
- **Trust redirects** hide malicious links behind Google domains, and recent changelogs add open redirect parsing.
- **Inbox Reply Manager** collects replies so the AI can sort and answer them.

Varonis also describes an AI WarmUP feature that appears to exchange messages between new sending accounts so they look established. Varonis hedges that one itself.

## Who is TheMailer targeting?

Varonis says the lures focus on financial services, account security alerts and hotel booking callbacks, with samples impersonating Robinhood and the hosting company IONOS. The kit's provider notes cover German, French and Russian-language mailbox services.

The 145,133-entry target list in one screenshot is mostly Japanese business and university domains. Cyber Press points out that a list sitting in a screenshot does not prove those organisations were attacked.

## What the numbers do not show

Most of the striking figures come from the seller, not from victims. That matters for anyone quoting them.

<figure>
  <img src="/assets/images/experimental/themailer-ai-phishing-kit-inbox-loop-seller-figures.svg" alt="Two seller-supplied TheMailer figures: a 24,829-email campaign and a 145,133-entry target list." width="1200" height="675" loading="lazy">
  <figcaption>Both figures come from seller screenshots and do not show how many emails were delivered or how many victims were hit.</figcaption>
</figure>

- More than 24,000 views on a sales thread measure curiosity, not purchases. Varonis does not give a buyer count.
- The 24,829-email campaign is a seller screenshot. It does not show how many emails reached inboxes, were opened or led to stolen credentials.
- Reaching one test inbox does not mean every recipient's filters fail. Corporate gateways add signals a seed mailbox does not.
- Varonis published no domains, IP addresses or file hashes, and no MITRE ATT&CK mapping.

So TheMailer is not proof that AI phishing now beats email security. It is proof that the tuning loop is now cheap, automated and on sale. That pattern runs through other recent cases too, from [jailbroken AI agents doing intrusion work](/experimental/babidighost-jailbroken-ai-agent-campaign/) to [malware hidden in fake AI coding skills](/experimental/trojanpony-fake-ai-coding-skills-malware/): the AI is wired into an existing criminal workflow rather than inventing a new one.

## How do you defend against TheMailer?

Stop relying on the email looking wrong. When every recipient gets a unique, grammatically clean message and a unique attachment, content matching and hash blocklists lose most of their value. Varonis and Cyber Press both point to the same shift:

1. **Lock down your own domains.** Enforce SPF, DKIM and aligned DMARC at p=reject so the kit cannot send as you. Treat a passing check as one signal, not a verdict.
2. **Watch lookalike domains.** Monitor newly registered domains close to your brand and your key suppliers.
3. **Follow the whole redirect chain at click time.** Include links behind Google and other trusted domains, and links pulled out of SVG and PDF attachments.
4. **Correlate on what stays the same.** Destination URLs, callback phone numbers, impersonated brands and sending infrastructure repeat even when the text does not. Pivot from one reported email to find the rest.
5. **Retrain users.** Bad spelling is no longer the tell. Teach staff to check unexpected account alerts through a known website or phone number, and to distrust urgency.
6. **Limit the blast radius.** Least-privilege access and data monitoring decide how much one click costs.

If you already hunt for automated intrusions, the [signals for detecting AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) make a useful companion for the post-click stage.

## The bottom line

TheMailer turns spam filter evasion into a loop: send, check, rewrite, repeat, with a commercial AI model doing the rewriting. The kit's reach is still unproven, since its biggest numbers are the seller's own screenshots. Defenders should assume clean, unique phishing emails are now cheap and move detection to links, senders and behaviour.

## Sources

- [Varonis: Meet TheMailer, An AI Phishing Kit](https://www.varonis.com/blog/themailer-ai-phishing-kit)
- [Cyber Press: Hackers Use TheMailer AI Phishing Kit to Rewrite Emails Until They Bypass Spam Filters](https://cyberpress.org/themailer-ai-phishing-kit/)
- [Check Point Research: 23rd November Threat Intelligence Report](https://research.checkpoint.com/2026/23rd-november-threat-intelligence-report/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
