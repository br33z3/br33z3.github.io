---
title: "Re-Sent Email Phishing: 90% Slipped Past the Gateway"
short_title: "Re-Sent Email Phishing"
description: "Re-sent email phishing: Unit 42 found 90% of hidden-text lures redirected from personal to work inboxes passed secure email gateways. How to detect and stop it."
date: 2026-12-05
order: 296
image: /assets/images/experimental/resent-email-phishing-redirect-rules.png
image_alt: "Re-sent email phishing path from a personal inbox redirect rule to a corporate mailbox"
tags: [re-sent email phishing, Resent-From header, email redirect rules, secure email gateway, hidden text salting, Unit 42, phishing detection]
tldr:
  - "On 3 December 2026 Palo Alto Networks Unit 42 reported that personal email redirect rules let consumer phishing reach corporate inboxes through a path most gateways do not inspect closely."
  - "Across 37 organisations, Unit 42 found 380 of more than 7,000 re-sent emails carried hidden phishing text, and 90% of those passed the corporate secure email gateway."
  - "A redirect keeps the original From, Subject and DKIM signature and adds Resent-* headers, so SPF, DKIM and DMARC can all pass and the message shows no forwarded label."
  - "About 15% of the mailboxes receiving re-sent mail (40) were dormant, some disabled for over five years. Unit 42 warns AI tools that index mailboxes could ingest these lures with no human ever reading them."
faq:
  - q: "What is re-sent email phishing?"
    a: "It is phishing that reaches a corporate inbox because an employee set their personal email account to redirect, or re-send, incoming mail to their work address. A lure aimed at the personal account is passed through intact and lands in the work mailbox looking as if it was sent there directly."
  - q: "What is the difference between forwarding and redirecting an email?"
    a: "Forwarding creates a new message from the forwarding account and puts the original inside it, usually with a forwarded label. Redirecting, or re-sending, passes the original message on unchanged and only prepends Resent-* header fields, so the original sender, subject and signatures stay as they were."
  - q: "What is the Resent-From header?"
    a: "Resent-From is a header field defined in RFC 5322 that records who reintroduced a message into the mail system. When a personal account redirects mail to a work address, Resent-From typically holds the employee's personal address, which makes it a useful detection signal."
  - q: "Why do redirected phishing emails pass SPF, DKIM and DMARC?"
    a: "The redirect leaves the body, From header and DKIM signature untouched, so DKIM still validates. The relaying provider rewrites the envelope sender with the Sender Rewriting Scheme, so SPF passes for its servers, and with DKIM aligned to the From domain, DMARC passes too."
  - q: "How many re-sent phishing emails bypassed secure email gateways in the Unit 42 study?"
    a: "Unit 42 found 380 re-sent emails with hidden phishing text among more than 7,000 re-sent messages from 37 organisations, and 90% of those 380 reached corporate inboxes. The figure describes that sample, not phishing in general."
  - q: "What is hidden text salting?"
    a: "Hidden text salting is a phishing evasion technique where attackers hide irrelevant text in an email with CSS, for example with zero opacity or collapsed visibility. Filters that read the raw text see harmless content while the reader only sees the visible lure."
  - q: "How do I find employees who redirect personal email to work?"
    a: "You cannot see rules inside personal accounts, so Unit 42 recommends using inbound telemetry. Look for messages carrying Resent-From or Resent-Sender headers from consumer email domains, find recurring flows to the same recipient, then confirm them with the employee."
  - q: "Should we block all emails with Resent-From headers?"
    a: "No. Unit 42 says Resent-* headers are not malicious by themselves because legitimate business workflows and shared mailboxes also use redirection. Use them to flag consumer-to-corporate flows, first-seen senders and deliveries to dormant mailboxes instead."
---

Nine out of ten phishing emails in one dataset walked past the corporate email gateway, and no attacker targeted those companies at all. On 3 December 2026, Palo Alto Networks Unit 42 showed that the lures came in through rules employees had set on their own personal mailboxes.

Re-sent email phishing works like this: an employee tells a consumer email account to redirect incoming mail to their work address, and the personal provider passes each message through unchanged, original sender, signatures and all, adding only `Resent-*` header fields. In a sample of 37 organisations, Unit 42 found 380 re-sent emails with hidden phishing text, and 90% of them reached work inboxes. The technique needs no exploit, only a trusted relay and a few lines of invisible text.

* TOC
{:toc}

## What did Unit 42 find?

Unit 42 published its research, titled "The Risk of Consumer-to-Corporate Re-Sent Emails", on 3 December 2026. It is the first public report of this specific exposure that we found; MLQ.ai covered it the next day, citing only Unit 42.

The study draws on Palo Alto Networks email telemetry. Unit 42 identified 37 organisations across industries and regions in which a small minority of mailboxes, under 6.5% or 270 mailboxes, received mail through automated re-send rules. That produced more than 7,000 re-sent messages to analyse.

<figure>
  <img src="/assets/images/experimental/resent-email-phishing-redirect-rules-key-numbers.svg" alt="Four figures from the Unit 42 study: 37 organisations, over 7,000 re-sent emails, 380 lures, 90% delivered." width="1200" height="675" loading="lazy">
  <figcaption>A small slice of re-sent mail was phishing, but almost all of that slice got through. Data: Palo Alto Networks Unit 42.</figcaption>
</figure>

| Metric | Value reported by Unit 42 |
|---|---|
| Organisations in the sample | 37 |
| Mailboxes receiving re-sent mail | 270 (under 6.5% of mailboxes) |
| Re-sent messages analysed | More than 7,000 |
| Re-sent messages with hidden phishing text | 380 |
| Share of those that passed the secure email gateway | 90% |
| Dormant mailboxes receiving re-sent mail | 40 (nearly 15%) |

Two cautions apply to the headline number. The 90% bypass rate covers the 380 hidden-text messages in this sample only, not phishing in general. And Unit 42 sells an email security product that it says detects these flows, so the study is vendor research, not an independent benchmark.

## Forwarding vs redirecting: why the difference matters

Most people treat "forward" and "redirect" as the same setting. At the protocol level they are different operations, and that difference is the whole story.

### What is a redirect, or re-send?

A redirect, which RFC 5322 calls resending, reintroduces the original message into the mail system without rewriting it. The standard, published in October 2008, says the purpose of resent fields is to make the message appear to the final recipient as if the original sender had sent it directly, with all original fields unchanged. Each redirect prepends a block of `Resent-*` fields; `Resent-From` and `Resent-Date` are mandatory, and `Resent-Message-ID` is recommended.

RFC 5322 also says resent fields are informational only and must not be used for replies. That is why, as Unit 42 notes, replying to a re-sent phish goes straight back to the original sender, the attacker, instead of to the employee's personal account.

In Microsoft Outlook the consumer setting is labelled "Redirect to". Unit 42 says many employees who pick it do not realise it works differently from forwarding.

### Forward vs redirect at a glance

| Property | Automatic forward | Redirect (re-send) |
|---|---|---|
| Message sent | A new message containing the original | The original message, passed through |
| Visible "forwarded" cue | Usually present | None |
| Sender shown | The forwarding account | The original sender |
| Original sender's DKIM signature | Wrapped inside a new message | Preserved on the message and still valid |
| Reply goes to | The forwarding account | The original sender |
| Header fingerprint | Forwarding account as sender | `Resent-From`, `Resent-To`, `Resent-Date` |

Unit 42 assesses that re-send rules carry more risk than standard forwarding for exactly these reasons: no forwarding artefacts, the original sender's identity intact, and two-way contact with the attacker.

## How re-sent phishing gets past the email gateway

A secure email gateway (SEG) is the filter that inspects inbound mail before it reaches mailboxes. Unit 42 says it cannot see every vendor's proprietary scoring, but its analysis shows re-sent mail frequently clears these filters because it satisfies the signals they lean on: sender IP, authentication results and the Return-Path, or envelope sender.

<figure>
  <img src="/assets/images/experimental/resent-email-phishing-redirect-rules-attack-path.svg" alt="Six-step path of a re-sent phishing email from a personal inbox to a reply reaching the attacker." width="1200" height="675" loading="lazy">
  <figcaption>No step needs the attacker to know the victim's employer; the employee's own rule carries the lure inside. Data: Palo Alto Networks Unit 42.</figcaption>
</figure>

### Step by step

1. A consumer-targeted lure lands in the employee's personal mailbox. If the attacker sent it from a domain with a valid DKIM signature, that signature travels with it.
2. The redirect rule fires and the personal provider re-sends the message to the work address.
3. The provider prepends `Resent-*` fields. From, To, Subject, Date and the signed content are not changed.
4. Authentication passes. DKIM still matches the From domain because nothing signed was altered. SPF passes because the provider rewrites the envelope sender with the Sender Rewriting Scheme. With DKIM aligned, DMARC passes as well.
5. The gateway sees mail arriving from the infrastructure of a major public email provider, which Unit 42 says may count as a positive reputation signal. The indirect route also muddies sender-history analysis.
6. The employee sees a normal-looking message with no forwarded label, and any reply goes to the attacker.

### What is the Sender Rewriting Scheme?

The Sender Rewriting Scheme (SRS) rewrites the envelope sender, also called the MAIL FROM or 5321.MailFrom address, when a provider forwards or redirects mail, so SPF checks the forwarder's servers instead of failing. Microsoft documents that its SRS rewrites addresses into a pattern containing `+SRS=` and that it does not touch the From address users see. Since August 2023 Microsoft 365 applies SRS to all its forwarding methods, including inbox rule redirection.

Microsoft also notes that SRS alone does not make DMARC pass for forwarded mail; DMARC needs either aligned SPF or a DKIM signature from the From domain that survives transit. A redirect is precisely the case where that DKIM signature survives.

## Hidden text salting: beating the content filter too

Passing authentication only gets a message past the transport checks. The 380 lures in the study also beat content inspection, and Unit 42 says they consistently did it with hidden text salting.

Hidden text salting means hiding irrelevant text inside an email with CSS so that automated filters read harmless content while the human sees only the lure. Cisco Talos, which Unit 42 cites, monitored the technique from March 2024 to July 2025 and found salt in the preheader, header, attachments and, most often, the body. Talos also showed it being used to confuse language detection, with hidden French words added to an English phishing email.

### The Netflix-themed example

Unit 42 describes one re-sent lure that impersonated Netflix. The visible email was a single branded image, hyperlinked in its entirety to a credential-harvesting page. Hidden inside a `span` styled with `visibility: collapse` was a long, ordinary-looking business email thread, the kind of text a classifier would score as normal for the organisation. Unit 42 found no evidence that Netflix's brand or infrastructure was compromised.

Unit 42 argues the combination is what makes this chain effective: the trusted relay defeats transport-level checks, and the hidden benign text defeats content-level and AI language scoring. Readers who track AiTM kits will recognise the same idea in [DOM mirroring phishing](/experimental/dom-mirroring-phishing-domdiffer-aitm/): show the human one thing, show the scanner another.

## Who is affected and how to check your exposure

Any organisation is exposed if even one employee redirects a personal account to a work address, and Unit 42 stresses that this is true whatever email platform the company runs, because the rule lives in the personal account.

<figure>
  <img src="/assets/images/experimental/resent-email-phishing-redirect-rules-mailbox-exposure.svg" alt="Bar chart of mailboxes receiving re-sent mail: 270 with re-send rules, 40 of them dormant." width="1200" height="675" loading="lazy">
  <figcaption>Forgotten redirects keep feeding mailboxes nobody reads; in one tenant half of the affected accounts were dormant. Data: Palo Alto Networks Unit 42.</figcaption>
</figure>

### The dormant mailbox problem

Nearly 15% of mailboxes receiving re-sent mail in the study, 40 in total, were dormant, including accounts disabled for more than five years. In one tenant, four of the eight accounts with `Resent-*` traffic were inactive.

An unread mailbox used to be considered harmless. Unit 42 argues that changes when AI assistants, search indexes and workflow automation read mailboxes on their own: a lure in a dormant inbox could be summarised, copied into a knowledge base or used to trigger an automated process without a person ever opening it. That risk is Unit 42's assessment; the report does not describe a case where it happened. It connects to the zero-click concerns in our piece on [ReLeak Copilot attacks](/experimental/releak-microsoft-365-copilot-zero-click-email-leak/), where a single email was enough to reach an AI assistant.

### Quick exposure check

- Search inbound mail logs or message headers for `Resent-From` or `Resent-Sender` values on consumer email domains.
- Count recurring flows per recipient; a steady stream from one personal address usually means a standing rule.
- Cross-check recipients against disabled and departed accounts.
- Note that Unit 42 excluded organisational and service mailboxes that redirect for business reasons, so expect legitimate hits from those.

## How to detect re-sent email phishing

Unit 42 does not publish indicators of compromise or MITRE ATT&CK mappings for this research, because it describes an exposure rather than a single campaign. The detection work is in header and flow analysis.

### Log sources and signals

- **Message headers.** Inspect `Resent-From`, `Resent-Sender`, `Resent-To` and `Resent-Date`, together with the SMTP envelope sender, the authentication results and the full Received chain, as Unit 42 recommends.
- **Consumer-to-corporate direction.** Flag cases where a consumer-domain resender delivers to a corporate recipient, especially when the pattern is persistent or high volume.
- **First-seen original senders.** A re-sent message whose original From domain has never written to your organisation deserves a closer look.
- **Rewritten envelope senders.** An envelope sender rewritten with SRS, for example one containing `+SRS=` in Microsoft's format, is another sign the mail was relayed rather than sent directly.
- **Hidden content.** Compare rendered content with extracted text and flag CSS that hides text, such as `visibility: collapse`, zero opacity or tiny font sizes. Talos lists these properties among the ones attackers abuse.
- **Delivery to dormant mailboxes.** Alert on any inbound delivery or automated access to disabled or retired accounts.

### Related ATT&CK techniques

As our own mapping, not Unit 42's, the lures fit T1566.002 (Phishing: Spearphishing Link) and the hidden text fits T1027 (Obfuscated Files or Information). Note the contrast with T1114.003 (Email Collection: Email Forwarding Rule): defenders usually hunt for attacker-made rules that push corporate mail out. Here the rule is employee-made and pulls outside mail in, so the usual forwarding-rule hunts on corporate mailboxes will not find it.

## How to stop it: mitigation priorities

Unit 42's recommendations, ordered here by how quickly they cut exposure:

1. **Close dormant delivery paths.** Delete inactive mailboxes or block external delivery to them, and add mail routing, aliases, delegates and downstream integrations to the offboarding checklist.
2. **Keep AI ingestion away from retired mailboxes.** Make sure assistants and indexing pipelines exclude disabled accounts.
3. **Find the flows.** Use inbound telemetry to identify recurring consumer-to-corporate re-sends, because a corporate mailbox audit cannot see rules inside personal accounts.
4. **Talk to the people behind them.** Validate each flow with the employee and ask them to remove the redirect; policy that keeps personal and work email separate is still the best control.
5. **Treat Resent-* mail as a risk signal, not a verdict.** Raise scrutiny for first-seen senders and consumer resenders instead of blocking all re-sent mail, which would break legitimate business redirects.
6. **Inspect rendered content.** Use filters that compare what the user sees with the raw text and flag hidden elements, so salting cannot hide a lure behind benign text.

<figure>
  <img src="/assets/images/experimental/resent-email-phishing-redirect-rules-timeline.svg" alt="Timeline from the 2008 RFC 5322 resent fields to the December 2026 Unit 42 study." width="1200" height="675" loading="lazy">
  <figcaption>The mechanism is 18 years old; what is new is measuring how often it carries phishing past modern filters. Data: IETF, Microsoft, Cisco Talos, Unit 42.</figcaption>
</figure>

## How this compares with other phishing bypasses

Re-sent phishing belongs to a family of techniques that borrow trust instead of breaking it. The table compares it with cases we have covered.

| Technique | Trust borrowed | Needs targeting? | Main control |
|---|---|---|---|
| Re-sent email phishing | Big consumer provider relay plus original DKIM | No, the employee's rule does it | Find and remove consumer-to-corporate redirects |
| [Microsoft 365 outage phishing](/experimental/microsoft-365-outage-phishing-held-messages-lure/) | A real incident ID and timing | Yes, aimed at Microsoft 365 users | User awareness, link inspection |
| [Device code phishing](/experimental/device-code-phishing-rogue-entra-devices-305-tenants/) | Microsoft's own sign-in page | Yes | Block device code flow where unused |
| Attacker-made forwarding rule (T1114.003) | A compromised corporate mailbox | Yes, needs an account takeover first | Audit and restrict external forwarding |

The defining difference is in the third column. Every other technique in the table needs an attacker who has picked a target. Re-sent phishing turns untargeted consumer spam into corporate phishing through a setting the company never approved.

## Open questions

- **Gateway behaviour.** Unit 42 says it could not see every vendor's proprietary scoring and does not name which gateways were bypassed, so the 90% figure cannot be broken down by product.
- **Sample bias.** The 37 organisations came from Palo Alto Networks telemetry, which may not represent companies on other platforms.
- **Which providers.** The report names Outlook's "Redirect to" as an example but does not list which consumer services produced the 7,000 messages or how each handles SRS.
- **Real harm.** The report counts delivered lures, not clicks, credential losses or downstream AI misuse. The dormant-mailbox AI risk is a forward-looking assessment.
- **Overlap with forwarding.** Unit 42 says standard automatic forwarding does not present the same risk, but it does not publish comparable bypass numbers for forwarded phishing.

## The bottom line

Re-sent email phishing is not a vulnerability; it is a standard from 2008 doing what it was designed to do, carrying a message onward as if the original sender had sent it. Unit 42's data shows that when an employee points a personal inbox at a work address, consumer phishing arrives with valid signatures, no forwarded label and, in this sample, a 90% chance of beating the gateway. Find the `Resent-From` flows from consumer domains, shut off mail to dormant accounts, and keep AI tools out of mailboxes nobody watches.

## Sources

- [Palo Alto Networks Unit 42: The Risk of Consumer-to-Corporate Re-Sent Emails](https://unit42.paloaltonetworks.com/resent-email-phishing-bypass/)
- [MLQ.ai: Unit 42 finds 90% of re-sent phishing emails bypass corporate gateways](https://mlq.ai/news/unit-42-finds-90-of-re-sent-phishing-emails-bypass-corporate-gateways/)
- [IETF RFC 5322: Internet Message Format, section 3.6.6 Resent Fields](https://www.rfc-editor.org/rfc/rfc5322)
- [Microsoft Learn: Sender Rewriting Scheme (SRS) in Microsoft 365](https://learn.microsoft.com/en-us/exchange/reference/sender-rewriting-scheme)
- [Cisco Talos: Too salty to handle, exposing cases of CSS abuse for hidden text salting](https://blog.talosintelligence.com/too-salty-to-handle-exposing-cases-of-css-abuse-for-hidden-text-salting/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
