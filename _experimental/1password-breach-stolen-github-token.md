---
title: "1Password Breach: What a Stolen GitHub Token Exposed"
short_title: "1Password Breach"
description: "The 1Password breach began with a stolen employee GitHub token used to push code to backend services and copy customer data. Vaults stayed out of reach."
date: 2026-11-28
order: 32
image: /assets/images/experimental/1password-breach-stolen-github-token.png
image_alt: "1Password breach: a stolen employee GitHub token used to push malicious code to backend services and copy customer account data"
tags: [1Password breach, GitHub security, CI/CD security, supply chain attack, password managers, incident response]
tldr:
  - "1Password disclosed on 25 November 2026 that an attacker took over an employee's corporate GitHub account. The company began investigating on 19 November."
  - "The attacker copied private source code, reached the CI/CD system and pushed malicious code to backend services that downloaded customer account data."
  - "Taken for a subset of customers: names, emails, account and user IDs, sign-in times, public keys, SRP parameters and tokens from invitation and recovery email links."
  - "1Password says vault contents, vault keys and account recovery keys were never reachable, and customers do not need to change anything. Phishing is the main follow-on risk."
faq:
  - q: "Was 1Password hacked in November 2026?"
    a: "Yes. On 25 November 2026 1Password disclosed that an attacker used an employee's corporate GitHub account to copy source code, reach its CI/CD system and push malicious code to backend services that downloaded customer account data."
  - q: "Were 1Password vaults or passwords stolen?"
    a: "No, according to 1Password. The company says vault contents were never accessed by or available to the attacker, and that it does not store account passwords or Secret Keys. Account recovery keys were also not affected."
  - q: "What customer data was exposed in the 1Password breach?"
    a: "For a subset of customers: names, email addresses, account and user identifiers, account creation and last sign-in times, public keys, SRP protocol parameters, tokens from invitation, provisioning and recovery email links, and non-secret internal identifiers."
  - q: "Do I need to change my 1Password password or Secret Key?"
    a: "1Password says no account changes are needed. It advises caution with unexpected emails, texts or calls about 1Password, invitations or account recovery, and says it will never ask for your account password or Secret Key."
  - q: "How did the attacker get into 1Password's GitHub?"
    a: "1Password has not said. Its disclosure confirms a stolen token was revoked but does not explain how the account or token was compromised. A root cause analysis is promised once the investigation is complete."
---

A password manager's customers just learned that someone pushed their own code into its backend. The 1Password breach did not touch a single vault, but it shows how far one stolen developer credential can travel before anyone notices.

In short: an attacker used a stolen token for a 1Password employee's corporate GitHub account to copy private source code, reach the CI/CD system and push malicious code to backend services that pulled customer account data. 1Password disclosed it on 25 November 2026 and says vault contents, vault keys and recovery keys were never exposed.

## What happened in the 1Password breach?

On 19 November 2026, 1Password began investigating signs that an attacker had access to an employee's corporate GitHub account. Its public disclosure followed on 25 November.

According to 1Password's own post, the attacker used that access to read source code and push malicious code to backend services. Those services then downloaded administrative data about customers. The attacker also copied code from private repositories and got into the CI/CD system, which 1Password says holds infrastructure secrets.

That makes this an integrity incident as well as a data theft, a point the Cloud Security Alliance stresses in its research note. Someone outside the company changed what production code did.

<figure>
  <img src="/assets/images/experimental/1password-breach-stolen-github-token-attack-chain.svg" alt="Diagram of the attack path from a stolen GitHub token through CI/CD and backend code to customer account data." width="1200" height="675" loading="lazy">
  <figcaption>One stolen developer token led to code in production that pulled customer data, as described by 1Password.</figcaption>
</figure>

## Timeline

| Date | Event |
|------|-------|
| Before 19 Nov 2026 | Attacker gains use of an employee's GitHub account and a token. Dwell time not disclosed. |
| 19 Nov 2026 | 1Password starts investigating. |
| 25 Nov 2026 | 1Password publishes its disclosure; BleepingComputer reports the same day. |
| 26 Nov 2026 | Help Net Security and the Cloud Security Alliance publish analyses. |
| "Coming weeks" | 1Password promises a root cause analysis. |

<figure>
  <img src="/assets/images/experimental/1password-breach-stolen-github-token-timeline.svg" alt="Timeline from the 19 November investigation start to the promised root cause analysis." width="1200" height="675" loading="lazy">
  <figcaption>Six days passed between the start of the investigation and the public disclosure. Dates as reported by 1Password.</figcaption>
</figure>

## What data was taken, and what was not?

The 1Password breach exposed account metadata for "a subset" of customers. No count has been published. Here is the split, as 1Password describes it.

| Taken | Not taken |
|-------|-----------|
| Names and email addresses | Vault contents |
| Account and user IDs, creation and last sign-in times | Keys that protect vaults |
| Public keys (public by design) | Account passwords and Secret Keys (not stored by 1Password) |
| SRP protocol parameters | Account recovery keys |
| Tokens in invitation, provisioning and recovery email links | Apps and browser extensions |
| Non-secret internal IDs and private source code | Service availability |

The tokens are the item to watch. 1Password says each one works only together with an SSO sign-in or a six-digit code sent to the user's registered email, so a token alone cannot open an account. As a precaution it lengthened those codes to ten alphanumeric characters and says it has specifically notified the small number of users affected by the token exposure.

1Password also says it found no internal evidence of account takeovers using the exposed provisioning tokens.

## Why were the vaults safe?

Vaults stayed out of reach because 1Password never holds the keys. Encryption happens on the customer's device, using the account password and a Secret Key that 1Password says it does not store.

The Cloud Security Alliance notes that no independent validation of the vault claim has been published yet, but that the claim fits this client-side design. An attacker who controls backend code can read what the backend holds. Under this model, that does not include anything that decrypts a vault.

## How did the attacker get in?

Nobody outside the company knows yet. 1Password confirms that it revoked "the stolen token" but has not said how the GitHub account or token was compromised, what type of token it was, or how long the attacker had access.

Any theory about phishing or reused passwords is speculation for now. Until the root cause analysis arrives, treat the entry point as unknown. No actor has been named, and the CSA explicitly says nothing in the public record ties this intrusion to any known campaign.

## What has 1Password changed?

Per its disclosure, 1Password:

- Disabled the GitHub account, revoked the stolen token and removed access the attacker created.
- Rotated or revoked every internal credential that may have been exposed, including CI/CD secrets.
- Restored a clean version of the affected service.
- Tightened GitHub, CI/CD and endpoint controls and added new detections.
- Brought in independent cybersecurity experts to validate containment.

## The catch: the code path is the real story

Most password manager breach coverage asks one question: were vaults stolen? Here the answer is no, and that is reassuring. It is not the whole picture.

The attacker went from one developer identity to code running in production that read customer data. That path, from a source control account through CI/CD to a deployed service, is the same one that hurts companies with far weaker encryption. Two details are still missing: how long the malicious code ran, and which review or deployment gate it passed through. Those answers will matter more than the customer data list.

We saw a related pattern from the other side in [TrojanPony](/experimental/trojanpony-fake-ai-coding-skills-malware/), where developer machines and their GitHub tokens were the prize. And the lesson from the [Azure API Management incident](/experimental/azure-api-management-vulnerability-apim-classic/) applies here too: fixing the hole does not retire credentials that already left.

## What should defenders do?

**If you use 1Password:**

1. No password or Secret Key change is required, according to 1Password.
2. Treat any unexpected email, text or call about invitations or account recovery as phishing. Open the app or type the address yourself instead of clicking links.
3. Never give your account password, Secret Key or a verification code to anyone. 1Password says it will never ask for them.
4. Business admins: the CSA suggests reviewing pending invitations and recovery requests for anything you did not start.

**If you run engineering infrastructure**, the CSA's general advice from this incident is worth applying now:

1. Audit GitHub personal access tokens and OAuth apps. Remove long-lived and unused tokens.
2. Require reviews and deployment gates, so one account cannot push code that reaches production alone.
3. Use short-lived CI credentials instead of static secrets stored in the pipeline.
4. Treat developer identities as production identities, with the same monitoring and strong authentication.
5. Alert on unusual repository clones and on pushes to deployment branches outside normal patterns.

## The bottom line

The 1Password breach is a near miss for customers and a clear warning for every software company. The encryption design kept vaults safe, but one stolen GitHub token was enough to change production code and pull customer data. The root cause analysis will show whether the gap was the token, the review gate or both; check your own pipeline before you find out the hard way.

## Sources

- 1Password, [Update on a security incident involving 1Password's backend systems](https://1password.com/blog/update-on-nov-2026-security-incident), 25 November 2026
- BleepingComputer (Lawrence Abrams), [1Password customer data stolen after employee GitHub account breach](https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/), 25 November 2026
- Help Net Security, [1Password breached through hijacked employee GitHub account, customer names and emails stolen](https://www.helpnetsecurity.com/2026/11/26/1password-breach-github-customer-records/), 26 November 2026
- Cloud Security Alliance, [1Password Backend Breach: When the Secrets Broker Is the Target](https://labs.cloudsecurityalliance.org/research/csa-research-note-1password-github-backend-compromise-202611/), 26 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
