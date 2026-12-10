---
title: "HCP Terraform Breach: HashiCorp Shuts Down Its Own Cloud"
short_title: "HCP Terraform Breach"
description: "HCP Terraform breach: HashiCorp found unauthorized access on 9 December 2026 and suspended the service. It is still a full outage. What it means and what to do."
date: 2026-12-10
order: 364
image: /assets/images/experimental/hcp-terraform-breach-hashicorp-suspends-service.png
image_alt: "HCP Terraform breach: HashiCorp suspended its hosted Terraform service after finding unauthorized access"
tags: [HCP Terraform breach, HashiCorp, Terraform Cloud, HCSEC-2026-64, cloud security, secrets rotation, supply chain attack]
tldr:
  - "On 9 December 2026 at 16:13 UTC, HashiCorp updated bulletin HCSEC-2026-64 to say it had found unauthorized access inside HCP Terraform, the hosted service formerly called Terraform Cloud, and had suspended the service to contain it."
  - "HashiCorp's status page lists HCP Terraform and HCP Waypoint as a full outage. As of 10 December there is no restoration date, and customers on HashiCorp's forum say they cannot reach their state files."
  - "HashiCorp has not said how the attacker got in, when it started, what data was touched, or whether it is linked to the CI intrusion it found on 5 December."
  - "Self-managed Terraform, Vault, Consul, Nomad, Packer and Boundary are out of scope. HCP Terraform customers should inventory every secret the service holds now so they can rotate fast if customer data turns out to be exposed."
faq:
  - q: "Was HCP Terraform hacked?"
    a: "Yes, by HashiCorp's own account. On 9 December 2026 the company said it had identified unauthorized access within the HCP Terraform environment and suspended the service to contain the activity. It has not yet said what the attacker accessed."
  - q: "Why is HCP Terraform down?"
    a: "HashiCorp suspended HCP Terraform on purpose as a containment step after finding unauthorized access. Its status page marks HCP Terraform and HCP Waypoint as a full outage, and HashiCorp has promised regular updates on when service will resume."
  - q: "Is Terraform Cloud the same as HCP Terraform?"
    a: "Yes. HashiCorp's status page describes HCP Terraform as the service previously known as Terraform Cloud and Terraform SaaS. If you log in at app.terraform.io, you are an HCP Terraform customer and this incident applies to you."
  - q: "Is self-hosted Terraform Enterprise affected by the HCP Terraform breach?"
    a: "HashiCorp says no. Its bulletin states that self-managed Vault, Terraform, Packer, Boundary, Consul and Nomad are out of scope, and that Terraform Self Hosted and Vault Self Hosted customers are not impacted based on the investigation so far."
  - q: "Should I rotate my HCP Terraform secrets now?"
    a: "HashiCorp has not asked customers to rotate yet, and Aikido Security says it has not confirmed that customer secrets were stolen. The safe move is to prepare: list every credential in workspace variables, variable sets, state and tokens so you can rotate within hours if HashiCorp confirms exposure."
  - q: "Is the HCP Terraform breach linked to the HashiCorp CI breach?"
    a: "Unknown. HashiCorp reports both in the same bulletin, HCSEC-2026-64, but has not said whether the 5 December CI intrusion and the HCP Terraform access are connected or whether stolen CI credentials were used."
  - q: "Are Terraform providers and HashiCorp downloads safe to use?"
    a: "HashiCorp says it has verified releases on releases.hashicorp.com and IBM Passport Advantage, and the HashiCorp-maintained AWS, Azure and Google Cloud providers and Vault plugins. It still advises pinning versions with lock files and avoiding automated upgrades for now."
  - q: "When will HCP Terraform be back?"
    a: "HashiCorp has not given a date. Its bulletin and status page only promise regular updates on resumption of services, and as of 10 December the incident was still marked as investigating."
---

HashiCorp has switched off one of the most widely used infrastructure services on the internet to stop an intruder. On 9 December 2026 the company said it had found unauthorized access inside HCP Terraform, the hosted Terraform service, and suspended it, four days after it caught attackers stealing secrets from its own build pipeline.

The short answer: the HCP Terraform breach is a confirmed intrusion into HashiCorp's hosted Terraform platform (formerly Terraform Cloud), first disclosed by HashiCorp at 16:13 UTC on 9 December 2026 in an update to bulletin HCSEC-2026-64. The service is in a full outage with no restoration date, and HashiCorp, an IBM subsidiary, has not yet said whether customer secrets or state files were accessed. If your Terraform runs at app.terraform.io, start preparing to rotate credentials today.

* TOC
{:toc}

## What happened in the HCP Terraform breach?

HashiCorp posted the news as a new entry at the top of its existing security bulletin, HCSEC-2026-64, on its community forum. The entry says the company found unauthorized access within the HCP Terraform environment while investigating the earlier CI incident, and that it contained the activity, "including suspending HCP Terraform services."

HCP Terraform is HashiCorp's software-as-a-service version of Terraform. It stores Terraform state, holds the variables and credentials that Terraform runs need, connects to customers' Git repositories, and executes plans and applies against their cloud accounts. Terraform state is the file that records what infrastructure Terraform manages, and it often contains resource attributes such as generated passwords.

HashiCorp's status page lists the incident as "Investigating" with a "Full outage" label, and names two affected components: HCP Terraform and HCP Waypoint. HashiCorp's bulletin does not explain why HCP Waypoint, another hosted HCP product, is included.

<figure>
  <img src="/assets/images/experimental/hcp-terraform-breach-hashicorp-suspends-service-timeline.svg" alt="Timeline from the first CI probe on 5 December to the HCP Terraform suspension on 9 December 2026." width="1200" height="675" loading="lazy">
  <figcaption>Four days separate the first malicious CI push from the HCP Terraform suspension. Data: HashiCorp HCSEC-2026-64, Aikido Security.</figcaption>
</figure>

### What did HashiCorp actually say?

The 9 December entry is short. It confirms the unauthorized access and the suspension, promises "regular status updates related to resumption of services," and says HashiCorp will notify clients if it determines any impact on them or their data. It does not name an attacker, an entry point, a start date, a list of affected customers or any accessed data.

Help Net Security, which reported the suspension on 10 December, and Aikido Security, which has tracked the incident since 7 December and covered the suspension on 9 December, both point out the same gaps. The Korean trade outlet The Elec, reporting the same day, adds that HashiCorp did not say how many customers might be affected.

## What is HCP Terraform, and is it the same as Terraform Cloud?

Yes. HashiCorp's own status page describes HCP Terraform as the service "previously known as Terraform Cloud, Terraform SaaS." People searching for "Terraform Cloud down" or "Terraform Cloud breach" are looking for this incident.

It matters which Terraform you use:

| Product | Where it runs | Affected, per HashiCorp |
|---|---|---|
| HCP Terraform (formerly Terraform Cloud) | HashiCorp's cloud, app.terraform.io | Yes, suspended |
| HCP Waypoint | HashiCorp's cloud | Listed in the outage |
| Terraform Enterprise / Terraform Self Hosted | Your own infrastructure | Not impacted, based on investigation so far |
| Terraform CLI (open source) | Your laptop or CI | Out of scope |
| Vault, Consul, Nomad, Packer, Boundary (self-managed) | Your own infrastructure | Out of scope |

## How does this connect to the HashiCorp CI breach?

Nobody outside HashiCorp knows yet. The company reports both incidents in the same bulletin but has not said whether they are related, and Help Net Security, Aikido and The Elec all flag that question as open.

The background is the HashiCorp CI breach first found on 5 December, which we covered in [HashiCorp Breach: 2 Bot Accounts, 12 Repos, Keys at Risk](/experimental/hashicorp-breach-ci-release-keys-hcsec-2026-64/). In short, Aikido researcher Oliver Smith documented two HashiCorp GitHub automation accounts pushing short-lived branches to 12 HashiCorp repositories starting at 13:59 UTC that day. The branches ran GitHub Actions workflows and Go tests that collected CI secrets and sent them out.

### What was stolen from HashiCorp's CI?

Aikido says credentials left CI in at least six repositories: Vault, Packer, the developer portal and the AWS, Google and Azure Terraform providers. The secret names it lists include production and staging release keys, Signore signing client credentials, GitHub tokens, Azure and AWS CI credentials, an HCP Vault OIDC token, an HCP service principal and a Vercel API token.

An HCP service principal is a machine identity for HashiCorp's own cloud platform. That is the item most likely to raise eyebrows now, but no source has linked it to the HCP Terraform access, and it would be speculation to assume it.

### What has HashiCorp ruled out?

HashiCorp's 8 December update, posted at 21:49 UTC, says it found no evidence that its "Signore1" signing key was compromised or exfiltrated, and no successful unauthorized release signing between 4 and 8 December. On 9 December it added that releases on releases.hashicorp.com and IBM Passport Advantage, plus the HashiCorp-maintained AWS, Azure and Google Cloud providers and Vault plugins, were verified.

There is a gap here. Aikido names HC_RELEASES_KEY_PROD and HC_RELEASES_KEY_STAGING among stolen secrets, while HashiCorp's update only addresses the Signore1 key by name. HashiCorp also notes that finishing those forensic checks does not mean the overall investigation is complete.

<figure>
  <img src="/assets/images/experimental/hcp-terraform-breach-hashicorp-suspends-service-key-numbers.svg" alt="Four figures: two services in outage, 12 probed repositories, six or more leaking repositories, no restore date." width="1200" height="675" loading="lazy">
  <figcaption>What is known so far is mostly about HashiCorp's CI; what happened inside HCP Terraform is still undisclosed. Data: HashiCorp, Aikido Security.</figcaption>
</figure>

## Why does an HCP Terraform intrusion matter so much?

Because of what the service holds. A hosted Terraform platform is a single place where many organisations keep the keys to change their production infrastructure.

### What could an attacker reach inside HCP Terraform?

Aikido's guidance lists the categories customers should account for, which also describe the potential blast radius:

- **Workspace variables and variable sets.** These often contain cloud access keys, database passwords and API tokens marked as sensitive.
- **Terraform state.** State can hold secrets such as initial database passwords or API tokens that a resource returned when it was created.
- **API tokens.** User, team, organisation and agent tokens, each of which can call the HCP Terraform API.
- **Dynamic provider credentials.** These let a workspace obtain short-lived cloud credentials through OIDC trust, a federation method where the cloud provider trusts tokens issued by HCP Terraform. The trust policy decides what the workspace can do.
- **VCS connections.** The Git repositories that the HCP Terraform connection can read.

Aikido stresses that it has not confirmed customer secrets were stolen. The point of the list is to prepare, not to panic.

### What are customers seeing right now?

Customers on HashiCorp's community forum describe being cut off. One user wrote on 10 December that their account was "completely locked out" and that they needed access to their Terraform state files. Another asked whether workspaces and state remain intact, and noted around midday on 10 December that there had been no update for about 20 hours.

The original HCSEC-2026-64 thread had passed 210,000 views on HashiCorp's forum by 10 December, a rough measure of how many teams are watching.

## Who is affected, and how do you check your exposure?

You are in scope if your organisation uses HCP Terraform or HCP Waypoint. The quickest check is whether your Terraform configuration has a `cloud` block or a `remote` backend pointing at app.terraform.io, or whether your team logs in there to run plans.

You are not in scope for the hosted intrusion, per HashiCorp, if you run Terraform Enterprise yourself or use only the open source CLI with your own state backend such as S3 or Azure Storage. You may still be affected by the separate CI incident if you install HashiCorp releases and providers, so the pinning advice below applies to everyone.

<figure>
  <img src="/assets/images/experimental/hcp-terraform-breach-hashicorp-suspends-service-exposure-check.svg" alt="Six-step checklist for HCP Terraform customers to prepare credential rotation during the outage." width="1200" height="675" loading="lazy">
  <figcaption>Use the outage to build the rotation list, so that a confirmed exposure takes hours to fix instead of days. Based on Aikido Security and HashiCorp guidance.</figcaption>
</figure>

## How do you detect misuse of HCP Terraform credentials?

You cannot see inside HashiCorp's environment, so detection happens where the stolen credentials would be used: your cloud accounts, your Git hosting and your secrets stores.

### Log sources to watch

1. **Cloud audit logs.** AWS CloudTrail, Azure Activity Log and Google Cloud Audit Logs. Aikido recommends looking for actions taken with Terraform credentials that do not match your own runs. Since HCP Terraform is suspended, any activity from its credentials during the outage deserves a close look.
2. **OIDC role assumptions.** If you use dynamic provider credentials, review AssumeRoleWithWebIdentity events in AWS, or federated sign-ins in Azure and Google Cloud, that trace to HCP Terraform workspaces.
3. **Git provider audit logs.** Check for clones, new deploy keys or webhook changes by the HCP Terraform VCS integration.
4. **Database and SaaS logs** for any credential that lives in Terraform state.
5. **HCP Terraform audit trails**, for plans that include them, once the service returns.

### Indicators HashiCorp has published

HashiCorp's bulletin lists indicators tied to the CI activity, not to the HCP Terraform access: the IP addresses 154.192.25[.]245, 32.197.127[.]15 and 84.75.40[.]249, and the domains euploading[.]com and app.lhr[.]life. Aikido's post carries a longer list, including branch name patterns, workflow file hashes and webhook.site addresses. Search proxy, DNS and cloud logs for them, and use the source pages for the full list rather than copies.

HashiCorp and the other sources have not published MITRE ATT&CK mappings for the HCP Terraform access, and no indicators specific to it have been released.

## What should HCP Terraform customers do now?

In priority order:

1. **Inventory every secret HCP Terraform holds.** Export or reconstruct the list of workspace variables, variable sets, team and organisation tokens and agent tokens, with an owner and a rotation procedure for each. Do this while you wait, not after a confirmation.
2. **Find secrets in state.** Review recent state snapshots you have locally or in backups for passwords and tokens. Plan to rotate those too, since state may be part of what was exposed.
3. **Map your trust relationships.** List every cloud role that trusts HCP Terraform through OIDC and tighten trust policies to the exact organisation, project and workspace claims you need.
4. **Watch cloud audit logs now** for activity from Terraform credentials outside your own runs, and keep watching after rotation for use of old credentials.
5. **Rotate in the right order if exposure is confirmed.** Aikido advises rotating cloud credentials that can change infrastructure first, then tokens and secrets stored in state.
6. **Pin HashiCorp software.** HashiCorp still recommends using lock files (.terraform.lock.hcl), downloading providers only from official channels such as the Terraform Registry and temporarily avoiding automated upgrades.
7. **Plan for the outage.** If you must change infrastructure urgently, decide whether to run Terraform locally against a copy of state. That carries its own risk of state conflicts, so treat it as a controlled break-glass step.

## How does this compare with the CircleCI breach?

The closest precedent is the CircleCI incident of January 2023, when a hosted CI/CD platform that held customer secrets was breached. The response playbook defenders built then applies almost directly.

| | CircleCI (2023) | HCP Terraform (2026) |
|---|---|---|
| Type of platform | Hosted CI/CD | Hosted infrastructure as code |
| Customer data at risk | Environment variables, tokens, keys | Workspace variables, state, tokens |
| Entry point | Malware on an engineer's laptop stole a 2FA-backed SSO session | Not disclosed |
| Data confirmed stolen | Yes, encrypted data plus keys taken from a running process | Not confirmed |
| Customer instruction | Rotate all secrets immediately | Prepare; no rotation order yet |
| Service status | Stayed online | Suspended, full outage |

CircleCI told every customer on 4 January 2023 to rotate "any and all secrets" stored on its platform. Its later report says the attacker extracted encryption keys from a running process, which meant encryption at rest did not protect the stolen data. CircleCI said fewer than five customers reported unauthorized access to third-party systems at the time it published.

The difference this time is the shutdown. HashiCorp chose to take the whole service offline, which limits ongoing access but leaves customers without their tooling and without an answer on data. Supplier compromises that spill into customers' keys are a recurring pattern, as in [the KARTE breach that leaked 754 companies' integration keys](/experimental/karte-breach-plaid-integration-keys-754-companies/), and CI secret theft is getting more common, as the [wfx-loot campaign against 4,837 GitHub accounts](/experimental/wfx-loot-github-actions-secret-stealer/) showed.

## What is still unknown?

- **How the attacker got into HCP Terraform**, and whether credentials stolen from HashiCorp's CI on 5 December were used. HashiCorp has not said.
- **When the access began.** A forum user asked HashiCorp for a UTC timestamp of the original compromise; there was no public answer when we checked.
- **Whether customer data was touched**, including sensitive variables and state. HashiCorp says it will notify clients if it finds impact.
- **How many organisations are affected.** No figure has been published.
- **Why HCP Waypoint is in the outage.** The status page lists it, but the bulletin only discusses HCP Terraform.
- **The fate of the release keys** that Aikido says left CI, since HashiCorp's update names only the Signore1 key.
- **When service returns.** No date has been given.

## The bottom line

HashiCorp has confirmed an intruder inside HCP Terraform and shut the service down, but it has not said what was taken. For customers, the right response is not to wait for that answer: build the full list of secrets, tokens and cloud trust that HCP Terraform holds today, so you can rotate within hours if exposure is confirmed. Everyone else who uses HashiCorp software should keep pinning versions until the CI investigation is closed.

## Sources

- HashiCorp, [HCSEC-2026-64: Security Update Regarding HashiCorp CI Systems (updated 9 December 2026)](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844), first posted 7 December 2026
- HashiCorp status page, [Unauthorized access within the HCP Terraform environment](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W), 9 December 2026
- Help Net Security (Sinisa Markovic), [HCP Terraform breached, HashiCorp suspends service to contain intrusion](https://www.helpnetsecurity.com/2026/12/10/hashicorp-hcp-terraform-breach-service-suspended/), 10 December 2026
- Aikido Security, [HashiCorp suspends HCP Terraform after finding unauthorized access](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access), 9 December 2026
- Aikido Security (Oliver Smith), [Stolen HashiCorp release keys put Terraform and Vault users at risk](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk), 7 December 2026
- The Elec (Hyun-Seon Park), [HashiCorp Suspends HCP Terraform After Confirming Security Breach](https://www.thelec.net/news/articleView.html?idxno=16353), 10 December 2026
- HashiCorp Discuss, [Status on the incident](https://discuss.hashicorp.com/t/status-on-the-incident/78872) and [question on the compromise timestamp](https://discuss.hashicorp.com/t/is-there-a-known-utc-timestamp-of-the-original-compromise-in-hcsec-2026-64/78871), 9 and 10 December 2026
- CircleCI, [CircleCI Jan 4, 2023 security incident report](https://circleci.com/blog/jan-4-2023-incident-report/), 12 January 2023

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
