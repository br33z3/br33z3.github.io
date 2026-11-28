---
title: "Optimizely Supply Chain Attack: 178 Brands in 19 Hours"
short_title: "OPTIMJACK Optimizely"
description: "The OPTIMJACK Optimizely supply chain attack put card skimmers and iOS exploit kits on 188 scripts of 178 brands, including BBC and Zoom, on 16 November 2026."
date: 2026-11-28
order: 23
image: /assets/images/experimental/optimjack-optimizely-supply-chain-attack.png
image_alt: "OPTIMJACK, the Optimizely supply chain attack that injected malicious JavaScript into the sites of 178 organisations"
tags: [OPTIMJACK, Optimizely, supply chain attack, card skimming, Content Security Policy, incident response, web security]
tldr:
  - "On 16 November 2026 an attacker added malicious code to Optimizely Web Experimentation projects. Report URI found it in 188 of 1,611 snippets it checked, belonging to 178 organisations including BBC, CNN, Zoom, Salesforce and HSBC."
  - "The code swapped crypto wallet addresses, skimmed card numbers typed into site forms, stole non-HttpOnly cookies and screenshots, and sent some iPhone and iPad visitors to the Coruna and DarkSword exploit kits."
  - "Optimizely says the attacker abused a flaw in a legacy free-trial sign-up flow to impersonate real customer users. It says no passwords were stolen and that under 5% of customers were affected."
  - "Of 159 affected organisations Report URI reviewed, only 24 had a Content Security Policy strict enough to stop the code from running."
faq:
  - q: "What is OPTIMJACK?"
    a: "OPTIMJACK is the name Deepwatch and others use for the 16 November 2026 supply chain attack on Optimizely Web Experimentation. An attacker inserted JavaScript into customers' Project JavaScript fields, so the code was served from Optimizely's own CDN to visitors of 178 or more organisations."
  - q: "Which companies were affected by the Optimizely hack?"
    a: "Report URI named organisations including BBC, CNN, Zoom, Salesforce, GitLab, IKEA, HSBC, Equifax, Air France-KLM, Fox News and TalkTalk. Optimizely's own login page also served the code. Report URI says the real number is likely higher than 178."
  - q: "How did the attacker get into Optimizely?"
    a: "Optimizely says the attacker created free-trial accounts, guessed the addresses of real customer users from public information, and used a legacy impersonation feature through a flaw in the trial sign-up flow. Optimizely says it shut that flow down and removed the feature. Mandiant is investigating and a final report is expected."
  - q: "Was my card or crypto stolen if I visited an affected site?"
    a: "Only if you entered a card into a site's own form, or copied a crypto address on an affected page, on 16 November 2026. Cards typed into hosted payment frames such as Stripe or Adyen were out of reach. Report URI estimated about 7,040 US dollars in crypto had been stolen by 19:25 UTC that day."
  - q: "Does Content Security Policy stop attacks like OPTIMJACK?"
    a: "A strict CSP helped. Report URI found that 24 of 159 affected organisations blocked the code from running with a restrictive script-src, and 17 more blocked data theft with connect-src. Sites with no CSP or a permissive one were fully exposed."
---

For about 19 hours on 16 November 2026, the websites of the BBC, CNN, Zoom and HSBC served a card skimmer and an iPhone exploit kit. None of those companies was hacked. The code came from Optimizely, the A/B testing service their pages already trusted.

In short: the Optimizely supply chain attack, which researchers call OPTIMJACK, let one attacker write JavaScript into customers' Optimizely projects, and Optimizely's CDN delivered it to every visitor. Report URI found the code in 188 of 1,611 snippets it checked, tied to 178 organisations.

## What is OPTIMJACK?

OPTIMJACK is a supply chain attack on Optimizely Web Experimentation. Customers load an Optimizely snippet on their pages, and a field called Project JavaScript runs on every page where that snippet loads. The attacker edited that field.

Because the payload came from cdn.optimizely.com with a valid certificate, it looked like normal site code. Report URI's Scott Helme, who published the first detailed analysis on 16 November, says this was not CDN cache poisoning: the CDN served exactly what it was given.

## Which companies were affected?

Report URI named organisations including Zoom, BBC, CNN, Salesforce, GitLab, IKEA, HSBC, Equifax, Air France-KLM, Fox News, Paychex and TalkTalk. Optimizely's own login.optimizely.com page also served the code, because its Content Security Policy was in report-only mode.

Banking and finance was the largest group in Report URI's sector count:

| Sector | Affected organisations |
|---|---|
| Banking and finance | 32 |
| Technology and SaaS | 23 |
| Retail and fashion | 20 |
| Streaming and entertainment | 12 |
| News and media | 10 |
| Airlines and travel | 9 |

<figure>
  <img src="/assets/images/experimental/optimjack-optimizely-supply-chain-attack-sectors.svg" alt="Bar chart of affected organisations by sector, led by banking and finance with 32." width="1200" height="675" loading="lazy">
  <figcaption>Banking and finance was the largest affected sector in Report URI's count, with 32 organisations.</figcaption>
</figure>

Optimizely says fewer than 5% of its customers were affected and that its other products, including Feature Experimentation and its SDKs, were not.

## What did the malicious code do?

According to Report URI, the payload grew through the day:

- **Crypto address swap.** It replaced Bitcoin, Ethereum, Solana, TRON and other wallet addresses in page text, form fields, links and the clipboard.
- **Card skimmer.** From 13:43 UTC it captured card numbers, expiry dates and CVVs typed into the site's own forms. Cards entered in hosted payment frames such as Stripe or Adyen were out of reach.
- **Cookie and screenshot theft.** Near payment or wallet wording it sent the page URL, readable cookies and a screenshot to the attacker's server.
- **iOS exploit kits.** From about 17:13 UTC it loaded a hidden iframe chain that sent older iPhones and iPads to the Coruna kit (iOS 13 to 17) and DarkSword (iOS 18.x).

Deepwatch notes that delivery does not prove exploitation succeeded. Optimizely says it has no confirmed compromise of any device. Report URI estimated about 7,040 US dollars in crypto stolen by 19:25 UTC. The number of cards, cookies and devices compromised is unknown.

## OPTIMJACK timeline

The two main timelines differ, because each side saw a different part of the attack.

| Time (UTC, 16 Nov) | Event | Source |
|---|---|---|
| 13 Nov, 18:40 | Attacker creates test accounts | Optimizely |
| 00:37 | Probing of the sign-up flaw starts | Optimizely |
| 04:21 | First injection seen in BBC's snippet | Report URI |
| 07:51 | Main attack begins | Optimizely |
| 13:34 | A customer reports a malicious script | Optimizely |
| 13:43 | Card skimmer added | Both |
| 16:10 | Flaw fixed | Optimizely |
| 22:24 | Code removed from all affected projects | Optimizely |
| 23:11 | All infected files Report URI tracked are clean | Report URI |

Optimizely says it found out from the customer report at 13:34 and closed the flaw within three hours.

<figure>
  <img src="/assets/images/experimental/optimjack-optimizely-supply-chain-attack-timeline.svg" alt="Timeline of the OPTIMJACK attack on 16 November 2026, from first injection at 04:21 to cleanup at 22:24." width="1200" height="675" loading="lazy">
  <figcaption>The two accounts differ because Report URI and Optimizely each saw a different part of the attack.</figcaption>
</figure>

## How did the attacker get in?

The explanation changed over ten days. Optimizely's first status notices said only that the attacker "exploited a vulnerability in Experimentation." Deepwatch noted on 18 November that no CVE or technical root cause was public.

On 25 November Optimizely published more detail. It says the attacker created free-trial accounts, guessed the email addresses of real customer users from public information, and impersonated them through a flaw in a legacy free-trial sign-up flow. Optimizely says impersonation was a legacy feature that it has removed, and that "this was not a credentials breach." It has engaged Mandiant and expects a final report in a few weeks.

Report URI earlier listed several possible routes and did not claim to know which one was used. No source has attributed the attack to a named group, and the attacker is unidentified.

## The catch: your own security did not matter

None of the 178 organisations had to make a mistake to be hit. They added a trusted vendor's script, and that vendor's account controls failed.

What did matter was the Content Security Policy. Report URI reviewed 159 affected organisations:

| CSP status | Organisations |
|---|---|
| No CSP | 68 |
| CSP allowed execution and data theft | 50 |
| CSP allowed execution, blocked theft via connect-src | 17 |
| CSP blocked execution via script-src | 24 |

<figure>
  <img src="/assets/images/experimental/optimjack-optimizely-supply-chain-attack-csp-status.svg" alt="Bar chart of content security policy outcomes across 159 affected organisations, with 68 having no policy." width="1200" height="675" loading="lazy">
  <figcaption>Only 24 of 159 organisations had a policy that stopped the code outright, per Report URI.</figcaption>
</figure>

Only 15% stopped the code outright. That is the same lesson as other vendor-side incidents, such as the [WorkOS breach](/experimental/workos-breach-artex-ai-agent-escaped-sandbox/): a SaaS provider's account model is part of your attack surface. And as the [Drupal Fail2Install](/experimental/drupal-fail2install-cve-2026-132165-explained/) case showed, the first public explanation is not always the final one.

## What should defenders do?

1. **Check your Optimizely projects.** Search Project JavaScript, experiments, audiences and integrations for `1688360.cc` and `atob(`, and review project history for 16 November. Optimizely's cleanup shows as "Optimizely Support".
2. **Review access.** Remove unknown users and invitations, revoke unexplained API tokens, and require SSO with MFA. Report URI and Deepwatch advise rotating credentials. Optimizely says a reset is not required, so decide based on your own audit.
3. **Block the indicators.** Report URI and Optimizely publish domains, IPs and hashes, including 1688360.cc and several .icu domains. Block them at DNS and proxy, and hunt for traffic on 16 November.
4. **Treat 16 November data as exposed.** Cards typed into your own forms and session tokens in non-HttpOnly cookies on that day should be considered compromised.
5. **Enforce a strict CSP.** Use a tight `script-src` and `connect-src`, avoid `unsafe-eval`, and move report-only policies to enforcement.
6. **Keep third-party scripts off sensitive pages.** Optimizely itself advises keeping the snippet off login and payment pages and having a kill switch to remove it quickly.
7. **Push iOS updates.** Managed Apple devices should run the latest iOS and iPadOS.

Deepwatch maps the activity to MITRE ATT&CK T1195.002 (Compromise Software Supply Chain), T1189 (Drive-by Compromise), T1056 (Input Capture), T1115 (Clipboard Data), T1113 (Screen Capture) and T1203 (Exploitation for Client Execution).

## The bottom line

OPTIMJACK turned one vendor's sign-up flaw into malware on 178 major websites in under a day. The companies hit did nothing wrong except trust a third-party script without limits. A strict Content Security Policy and a short list of who can edit that script are what separated the sites that served the skimmer from the ones that blocked it.

## Sources

- Report URI (Scott Helme), [analysis of the Optimizely snippet compromise](https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/), 16 November 2026, updated 17 November 2026
- Optimizely, [Web Experimentation security incident update (field notes)](https://www.optimizely.com/field-notes/articles/web-experimentation-security-incident-update), 25 November 2026
- Optimizely status page, [Web Experimentation incident](https://status.optimizely.com/incidents/ftw0fh9wx43z), 17 to 27 November 2026
- Deepwatch, [CA-26-048: OPTIMJACK - Optimizely Web Experimentation Supply Chain Attack](https://www.deepwatch.com/labs/ca-26-048-optimjack-optimizely-web-experimentation-supply-chain-attack/), 18 November 2026
- ITPro, [Optimizely hack: Everything we know so far](https://www.itpro.com/security/cyber-attacks/optimizely-hack-everything-we-know-so-far-as-hundreds-of-websites-found-serving-malware-to-visitors), 17 November 2026
- iTWire, [Optimizely says it has fixed flaw used to inject malicious scripts](https://itwire.com/business-it-news/security/optimizely-says-it-has-fixed-flaw-used-to-inject-malicious-scripts), 17 November 2026
- Search Engine Journal, [report on the Optimizely sign-up flaw](https://searchenginejournal.com/optimizely-signup-flaw-malware/597839), 17 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
