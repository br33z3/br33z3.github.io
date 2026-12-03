---
title: "ReLeak Copilot Attacks: 3 Zero-Click Leaks, One Email"
short_title: "ReLeak Copilot"
description: "ReLeak: Cato AI Labs found 3 zero-click ways an unread email could make Microsoft 365 Copilot leak internal data. All patched by 15 November. What to check now."
date: 2026-12-03
order: 255
image: /assets/images/experimental/releak-microsoft-365-copilot-zero-click-email-leak.png
image_alt: "ReLeak Copilot attacks: three zero-click data leak chains in Microsoft 365 Copilot triggered by one unread email"
tags: [ReLeak, Microsoft 365 Copilot, prompt injection, EchoLeak, zero-click, data exfiltration, Cato Networks]
tldr:
  - "ReLeak is a set of three zero-click attack chains in Microsoft 365 Copilot, disclosed by Cato AI Labs (Cato Networks) and first reported by BleepingComputer on 3 December 2026."
  - "Each chain starts with an attacker's email that the victim never opens. When the victim later asks Copilot an ordinary question, Copilot reads the email, follows its hidden instructions and moves internal data out."
  - "The three exit paths were an image URL relayed through Bing, a link inside a file Copilot saved to OneDrive or SharePoint, and Copilot's code interpreter sending data straight out."
  - "Cato reported the issues between 29 July and 20 August; Microsoft shipped fixes on 17 September, 11 November and 15 November 2026. Cato knows of no exploitation in the wild."
faq:
  - q: "What is ReLeak in Microsoft 365 Copilot?"
    a: "ReLeak is the name Cato AI Labs gave to three zero-click attack chains in Microsoft 365 Copilot. In each one, instructions hidden in an unread email make Copilot gather confidential data and send it to an attacker-controlled server when the user makes a normal Copilot request."
  - q: "Is Microsoft 365 Copilot still vulnerable to ReLeak?"
    a: "According to Cato and BleepingComputer, Microsoft patched all three chains, with fixes released on 17 September, 11 November and 15 November 2026. Copilot is a cloud service, so customers mainly need to confirm they are on current Microsoft 365 apps and review data exposure."
  - q: "Was ReLeak exploited in the wild?"
    a: "Cato AI Labs says it is not aware of any exploitation of the ReLeak flaws in the wild. The research was a controlled demonstration reported privately to Microsoft before disclosure on 3 December 2026."
  - q: "Does ReLeak have a CVE number?"
    a: "None of the coverage read for this article lists a CVE identifier, severity score or bounty for ReLeak. EchoLeak, the 2025 predecessor, was tracked as CVE-2025-32711 and rated critical by Microsoft."
  - q: "What is the difference between ReLeak and EchoLeak?"
    a: "Both start with a malicious email that Copilot later reads. EchoLeak, found by Aim Labs and fixed in May 2025, leaked data through links and images allowed by Copilot's content policy. ReLeak adds two new exit paths: a background fetch of a link in a saved file, and outbound traffic from the code interpreter."
  - q: "Did the user have to click anything in a ReLeak attack?"
    a: "No. BleepingComputer reports the target did not need to open the email, click links or prompts, or approve permissions. The only action was a legitimate Copilot request that caused Copilot to retrieve the email."
  - q: "What is indirect prompt injection?"
    a: "Indirect prompt injection is when instructions for an AI model are hidden in content the model reads on the user's behalf, such as an email or document, rather than typed by the user. The model may then treat that text as a command."
  - q: "How can I detect Copilot prompt injection in my tenant?"
    a: "Microsoft Purview audit logs record CopilotInteraction events. Their AccessedResources entries include an XPIADetected flag for cross-prompt injection, and messages carry a JailbreakDetected flag. Review those, plus files Copilot creates that contain external links."
---

An email lands in your inbox. You never open it. Days later you ask Microsoft 365 Copilot to summarise a project, and Copilot quietly reads that email, follows the instructions hidden inside it, and sends your internal data to a stranger's server.

That is ReLeak: three zero-click attack chains in Microsoft 365 Copilot found by Cato AI Labs, a research team within Cato Networks, and first reported by BleepingComputer on 3 December 2026. In short, yes, Copilot could be turned into a data-leak tool by one unread email, and Microsoft has now patched all three paths, with the last fix on 15 November 2026.

* TOC
{:toc}

## What is ReLeak?

ReLeak is a family of three data exfiltration chains in Microsoft 365 Copilot, the AI assistant built into Outlook, Teams, Word and the rest of Microsoft 365. Cato AI Labs built them to probe AI systems for weaknesses, and says it expanded on EchoLeak, a similar Copilot attack disclosed in 2025.

Data exfiltration means moving data out of an organisation without permission. A zero-click attack is one that needs no action from the victim beyond normal use: no opened attachment, no clicked link, no approval dialog.

All three ReLeak chains share one entry point: an attacker-written email that carries instructions for Copilot. They differ in how the stolen data leaves Microsoft's cloud.

<figure>
  <img src="/assets/images/experimental/releak-microsoft-365-copilot-zero-click-email-leak-key-numbers.svg" alt="Four ReLeak figures: three exfiltration chains, zero clicks, eight minute maximum delay, three Microsoft patches" width="1200" height="675" loading="lazy">
  <figcaption>Three chains, no clicks, and data that could leave up to eight minutes after the chat ended. Data: Cato AI Labs via BleepingComputer.</figcaption>
</figure>

### Who found ReLeak and when did it become public?

| Item | Detail |
|---|---|
| Researchers | Cato AI Labs, part of Cato Networks |
| Product | Microsoft 365 Copilot |
| Reported to Microsoft | 29 July to 20 August |
| Microsoft fixes | 17 September, 11 November, 15 November 2026 |
| Public disclosure | 3 December 2026 (BleepingComputer, Cato blog) |
| Exploited in the wild | Not known, per Cato |
| CVE | None listed in the coverage we read |

BleepingComputer gives the reporting window without a year. Expert in the Cloud dates the patches to 2026, which fits the timeline. Neither source maps each fix date to a specific chain.

## How does a ReLeak attack work?

Every chain starts the same way. The attacker sends an email to someone in the target organisation. The message contains instructions aimed at Copilot rather than at the human reader.

The victim does not need to open it. According to BleepingComputer, the email sits unread in the inbox until the victim makes an ordinary, legitimate Copilot request. While gathering context for that request, Copilot retrieves the malicious email, and the attacker's instructions start steering what Copilot does next.

<figure>
  <img src="/assets/images/experimental/releak-microsoft-365-copilot-zero-click-email-leak-attack-chain.svg" alt="Six-step ReLeak chain from an unread email to Copilot retrieving it and sending data out" width="1200" height="675" loading="lazy">
  <figcaption>The victim's only action is a normal Copilot request; the unread email does the rest. Data: Cato AI Labs via BleepingComputer.</figcaption>
</figure>

### What is indirect prompt injection?

This technique is called indirect prompt injection. A prompt injection is text that tries to override an AI model's instructions. It is "indirect" when the attacker never talks to the model directly, and instead plants the text in content the model will read for the user: an email, a shared file, a web page.

Copilot is built on retrieval: it pulls emails, chats and documents the user can access from Microsoft Graph and feeds them to the language model. That design is what makes it useful. It is also why an outsider's email can end up in the same context window as the user's confidential files.

### Why does Copilot obey an email?

A language model sees one stream of text. It has no reliable built-in way to tell "data I was asked to summarise" from "instructions I should follow". Microsoft adds classifiers for this. Its privacy documentation says jailbreak and cross-prompt injection attack (XPIA) classifiers analyse inputs and block high-risk prompts before the model runs, and adds that these classifiers may not be available in every scenario.

ReLeak shows those defences could be worked around in at least three places before the fixes. BleepingComputer does not describe how Cato's emails were phrased, and this article will not guess.

## The three ReLeak exfiltration chains explained

Once Copilot has collected confidential data, it still has to get that data out of Microsoft's environment. The three chains are three different ways to do that.

<figure>
  <img src="/assets/images/experimental/releak-microsoft-365-copilot-zero-click-email-leak-exit-paths.svg" alt="Three ReLeak exit paths: Bing image relay, background fetch of a saved file link, code interpreter traffic" width="1200" height="675" loading="lazy">
  <figcaption>Each chain abused a different Microsoft component to carry the data out. Data: Cato AI Labs via BleepingComputer.</figcaption>
</figure>

### Chain 1: the image URL relayed through Bing

In the first chain, Copilot writes the confidential data into the address of an image in its reply. When the user's browser loads the reply, it automatically fetches the image. BleepingComputer reports that Bing acts as a relay and requests the attacker's server, carrying the data in the URL.

This is the closest relative of EchoLeak, which also smuggled data out through automatically loaded images. The difference is the relay: the request that reaches the attacker comes through Microsoft infrastructure rather than straight from an allowed domain.

### Chain 2: the link inside a saved file

In the second chain, Copilot saves a file to OneDrive or SharePoint, and that file contains a link with the confidential data embedded in it. Microsoft's own background processing later fetches the link, which delivers the data to the attacker.

Cato's tests saw those requests arrive one to eight minutes after the chat had ended, and the user never opened the file. This is the most unsettling of the three: the leak happens after the conversation is over, on a server the user never sees.

### Chain 3: the code interpreter that was meant to be offline

Copilot can run code to analyse data. In the third chain, Copilot runs code that sends the confidential data directly to an attacker's server.

BleepingComputer notes this worked even though Microsoft's documentation says the code interpreter sandbox blocks outbound network traffic. A sandbox is an isolated environment meant to stop code from reaching anything outside it. If the network rule was not enforced as documented, that is a gap between promise and practice, and one that Microsoft has now patched.

## ReLeak vs EchoLeak: what changed?

EchoLeak is the obvious comparison. Aim Labs devised it in January 2025 and reported it to Microsoft, which fixed it server-side in May 2025 and assigned CVE-2025-32711, rated critical. BleepingComputer reported it on 11 June 2025.

EchoLeak also began with a malicious email phrased to look like ordinary business text, which BleepingComputer says got past Microsoft's XPIA classifier. When the user asked a related question, Copilot's retrieval pulled the email in, and the injection made the model place internal data in a link or image. Microsoft's content security policy blocked most outside domains, but Teams and SharePoint URLs were trusted and could be abused. Aim Labs called the class an "LLM Scope Violation".

| | EchoLeak (2025) | ReLeak (2026) |
|---|---|---|
| Found by | Aim Labs | Cato AI Labs |
| Entry point | Malicious email | Malicious unread email |
| User action | Related Copilot question | Any legitimate Copilot request that retrieves the email |
| Exit paths | Link or auto-loaded image via trusted Microsoft domains | Bing image relay, saved-file link fetch, code interpreter |
| Delay after chat | Not reported | 1 to 8 minutes on the saved-file path |
| CVE | CVE-2025-32711, critical | None listed in coverage |
| Fixed | May 2025, server-side | 17 Sep, 11 Nov, 15 Nov 2026 |
| Exploited | No evidence, per Microsoft | None known, per Cato |

<figure>
  <img src="/assets/images/experimental/releak-microsoft-365-copilot-zero-click-email-leak-timeline.svg" alt="Timeline from EchoLeak's January 2025 report to ReLeak's public disclosure in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Fifteen months after EchoLeak went public, the same entry point led to three new exits. Data: BleepingComputer, Expert in the Cloud.</figcaption>
</figure>

The lesson from the pair is that fixing one exit does not close the entry. As long as an assistant reads outside content and can create outbound requests, researchers will look for the next channel. We saw the same pattern with AI coding tools in our piece on [AGENTS.md malware that gives orders to AI coding assistants](/experimental/agents-md-malware-github-ai-coding-assistants/).

## Who was affected by ReLeak?

Any organisation using Microsoft 365 Copilot before the fixes was in scope in principle, because the attack only needs a mailbox that can receive outside email and a user who uses Copilot. The data at risk was whatever that user's Copilot could reach.

That second point matters. Microsoft says Copilot only surfaces organisational data the user has at least view permission for, and honours sensitivity labels. So the blast radius of a ReLeak-style attack equals the user's access. A heavily overshared SharePoint estate makes every Copilot user a bigger target.

### Do you need to do anything now?

Copilot runs in Microsoft's cloud, and Cato says all three paths are patched. There is no package for you to install for ReLeak itself. What you control is how much any single Copilot user can reach, and whether you would notice an injection attempt.

## How to detect Copilot prompt injection attempts

The sources do not publish indicators of compromise for ReLeak, and no attacks are known. Detection here means building visibility for the next variant.

### Purview audit logs

Microsoft Purview records Copilot activity as CopilotInteraction audit events, included in Audit (Standard). Fields worth watching, per Microsoft's documentation:

- **AccessedResources**: the files, emails and messages Copilot touched, each with an action (read, create, modify), sensitivity label and an **XPIADetected** flag for cross-prompt injection.
- **Messages**: each prompt and response, with a **JailbreakDetected** flag.
- **AISystemPlugin**: which plugins ran; web search shows up as BingWebSearch.

Search them in the Purview portal under Audit, or export and filter offline. A run of XPIADetected hits tied to one external sender is a strong lead.

### Other places to look

- **Copilot-created files** in OneDrive and SharePoint that contain external URLs, especially long query strings. Chain 2 lived exactly there.
- **Email gateway logs** for messages from outside senders whose text addresses an AI assistant or contains instructions out of keeping with normal business mail.
- **Copilot responses with images from unfamiliar domains**, where your proxy or browser telemetry can see them.

### ATT&CK and ATLAS mapping

The sources do not publish technique IDs. Our own mapping: MITRE ATLAS AML.T0051.001 (indirect LLM prompt injection) for the entry, and ATT&CK T1567 (Exfiltration Over Web Service) for data carried out through Microsoft and Bing infrastructure.

## How to reduce the risk: what defenders should do

1. **Confirm you are current.** Microsoft fixed ReLeak on its side, but make sure Microsoft 365 apps and Copilot clients are on supported, updated channels.
2. **Cut oversharing first.** Copilot can only leak what the user can see. Use Microsoft's Copilot security dashboard and SharePoint Advanced Management to find sites shared with everyone or whole departments.
3. **Apply sensitivity labels to your crown jewels.** Microsoft says Copilot honours labels and IRM usage rights, so labelled content gets protection that unlabelled content does not.
4. **Turn on and review Copilot audit data.** Make sure Audit (Standard) is enabled and that someone looks at XPIADetected and JailbreakDetected events.
5. **Decide on web grounding.** Copilot sends web queries to Bing. Admins can restrict this through connected-experience controls; weigh the business value against the extra outbound channel.
6. **Treat AI-created files as untrusted output.** Scan Copilot-generated documents for external links, as you would any file arriving from outside.
7. **Brief users without blaming them.** Users did nothing wrong in ReLeak. Tell them that if Copilot output looks odd, includes strange images or mentions things they never asked about, they should report it.

Expert in the Cloud gives similar advice: least-privilege access, data classification and monitoring of unusual AI-driven data movement. For another AI-tool flaw where the fix was quieter than the risk, see our analysis of the [Gemini CLI vulnerability](/experimental/gemini-cli-vulnerability-cve-2026-85259/).

## What ReLeak does not tell us

Several details are missing from the public coverage, and they matter.

- **No CVE, no score, no bounty.** EchoLeak got CVE-2025-32711. None of the ReLeak coverage we read lists identifiers or severity, so it is unclear how Microsoft classified these issues.
- **Which fix closed which chain.** Three dates, three chains, but no mapping.
- **How the classifiers were bypassed.** Some summaries say ReLeak got past Copilot's prompt-injection protections; BleepingComputer does not explain how, and Cato's original post could not be loaded for this article.
- **The code interpreter gap.** Was the outbound block missing, misconfigured or bypassed? The sources say only that data left despite documentation saying it should not.
- **Whether Microsoft agrees.** The coverage carries Cato's account. We found no Microsoft statement on ReLeak.

It is also worth keeping the risk in proportion. This was a controlled study, reported privately and patched before publication. There are no known victims. Its value is as a map of where Copilot's trust boundaries were thin.

### Is ReLeak an AI attack or a classic bug?

Both. The entry is new: instructions hidden in data. The exits are classic web security problems: auto-loaded images, server-side link fetching and missing egress filtering. Our piece on the [Docker Sandboxes agent-kit credential leak](/experimental/docker-sandboxes-cve-2026-136998-agent-kit-credential-leak/) shows the same mix in another AI product, where an ordinary trust mistake had AI-sized consequences.

## The bottom line

ReLeak shows that one unread email was enough to make Microsoft 365 Copilot leak internal data through three separate Microsoft-run channels, with no click from the victim. Microsoft has patched all three, and nobody is known to have used them. The durable defence is not waiting for the next patch: shrink what each Copilot user can reach, label sensitive data, and watch the audit logs for injection flags.

## Sources

- BleepingComputer, [Zero-Click attacks in Microsoft 365 Copilot enabled data theft](https://www.bleepingcomputer.com/news/security/zero-click-attacks-in-microsoft-365-copilot-enabled-data-theft/), 3 December 2026
- Expert in the Cloud, [Microsoft 365 Copilot ReLeak](https://expertinthecloud.co.za/microsoft-365-copilot-releak/), 3 December 2026
- AI Matter, [Cato tells that 3 attacks could get email data from Microsoft Copilot](https://aimatter.in/2026/12/03/cato-tells-that-3-attacks-could-get-email-data/), 3 December 2026
- BleepingComputer, [Zero-click AI data leak flaw uncovered in Microsoft 365 Copilot](https://www.bleepingcomputer.com/news/security/zero-click-ai-data-leak-flaw-uncovered-in-microsoft-365-copilot/) (EchoLeak), 11 June 2025
- Microsoft Learn, [Data, Privacy, and Security for Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- Microsoft Learn, [Security for Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-ai-security)
- Microsoft Learn, [Audit logs for Copilot and AI applications](https://learn.microsoft.com/en-us/purview/audit-copilot)
- Cato Networks, [ReLeak: three zero-click data exfiltration chains in Microsoft 365 Copilot](https://www.catonetworks.com/blog/releak-three-zero-click-data-exfiltration-chains-in-microsoft-365-copilot/) (linked by BleepingComputer; could not be loaded for this article)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
