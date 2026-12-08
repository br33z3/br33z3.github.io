---
title: "HashiCorp Breach: 2 Bot Accounts, 12 Repos, Keys at Risk"
short_title: "HashiCorp Breach"
description: "HashiCorp breach explained: two bot accounts pushed secret-stealing CI jobs to 12 GitHub repos on 5 December. Release keys may be exposed. Pin Terraform now."
date: 2026-12-08
order: 332
image: /assets/images/experimental/hashicorp-breach-ci-release-keys-hcsec-2026-64.png
image_alt: "HashiCorp breach: bot accounts pushed CI workflows that stole release and cloud credentials from GitHub repositories"
tags: [HashiCorp breach, HCSEC-2026-64, Terraform, Vault, GitHub Actions, supply chain attack, CI/CD security]
tldr:
  - "On 5 December 2026 two HashiCorp automation accounts pushed short-lived branches to 12 GitHub repositories, including Vault, Consul, Packer and the AWS, Google and Azure Terraform providers, according to Aikido Security."
  - "The branches carried GitHub Actions workflows and Go tests that collected CI secrets and cloud tokens. Aikido says credentials left CI in at least six repositories, and variable names suggest production and staging release keys were among them."
  - "HashiCorp confirmed potentially malicious CI activity in bulletin HCSEC-2026-64 on 7 December, says it has no evidence that published releases were compromised, and has restricted new releases while it rotates credentials."
  - "Terraform, Vault and Consul users should pin versions, commit lock files, pause automated upgrades and search their logs for the published indicators until HashiCorp confirms key rotation."
faq:
  - q: "Was HashiCorp hacked in December 2026?"
    a: "HashiCorp confirmed in bulletin HCSEC-2026-64 on 7 December 2026 that it identified potentially malicious activity in its CI systems on 5 December. It is investigating possible unauthorized access to credentials used to build, sign and distribute software."
  - q: "What is HCSEC-2026-64?"
    a: "HCSEC-2026-64 is HashiCorp's security bulletin titled Security Update Regarding HashiCorp CI Systems, published 7 December 2026. It describes the 5 December activity, lists indicators of compromise and advises customers to pin Terraform dependencies and avoid automated upgrades."
  - q: "Were HashiCorp release signing keys stolen?"
    a: "Possibly. Aikido Security reports that job logs show secrets named HC_RELEASES_KEY_PROD and HC_RELEASES_KEY_STAGING leaving CI, and says they appear to include release keys. HashiCorp has not confirmed or denied key exposure and says signing credentials are being assessed."
  - q: "Is it safe to install new Terraform or Vault releases?"
    a: "HashiCorp says it has found no evidence that published releases were compromised, but it has restricted new releases during the investigation. Aikido advises staying on versions published before 5 December until HashiCorp confirms rotation and remediation."
  - q: "Which HashiCorp repositories were affected?"
    a: "Aikido names Vault, Consul, HCP, Enos, go-discover, Packer, the developer portal and the AWS, Google, Google Beta, Azure and HCP Terraform providers. It confirms credentials leaving CI in Vault, Packer, the developer portal and the AWS, Google and Azure providers."
  - q: "How did attackers get into HashiCorp's GitHub?"
    a: "Nobody has said. Aikido shows two HashiCorp bot accounts, hc-github-team-secure-vault-core and hashibot-web, doing the pushes, but neither Aikido nor HashiCorp has explained how control of those accounts was obtained."
  - q: "What indicators of compromise did HashiCorp publish?"
    a: "HCSEC-2026-64 lists the IP addresses 154.192.25.245, 32.197.127.15 and 84.75.40.249 and the domains euploading.com and app.lhr.life. Aikido adds 82.47.0.124, webhook.site URLs and branch names starting with probe- followed by four digits."
---

Someone used HashiCorp's own robots to rob it. On 5 December 2026, two HashiCorp automation accounts on GitHub pushed secret-stealing jobs into 12 repositories behind Terraform, Vault, Consul and Packer, and the loot reportedly includes the keys HashiCorp uses to sign its releases.

In short: the HashiCorp breach is a CI/CD supply chain intrusion in which two bot accounts, hc-github-team-secure-vault-core and hashibot-web, ran GitHub Actions workflows that harvested build, cloud and release credentials. It was first reported on 7 December 2026 by Aikido Security, and HashiCorp, owned by IBM, confirmed the activity the same day in bulletin HCSEC-2026-64. No malicious release has been found so far.

This article separates what HashiCorp has confirmed from what researchers found in public job logs, walks through how the attack worked, and lists what Terraform and Vault users should do while the keys are in doubt.

* TOC
{:toc}

## What happened in the HashiCorp breach?

According to Aikido Security researcher Oliver Smith, the activity started at 13:59 UTC on 5 December, when the account hc-github-team-secure-vault-core pushed a branch called probe-6223-vault-31 to hashicorp/vault. That branch held a workflow named docs-check that read eight repository secrets and sent them to a tunnel hosted on lhr.life.

Over the next three hours, the same account pushed similar probe branches to Consul, HCP, Enos, go-discover and the AWS, Google, Google Beta, Azure and HCP Terraform providers. A second bot, hashibot-web, a HashiCorp account created in 2020, joined at 14:21 UTC and later worked alone in the developer portal and Packer repositories.

A GitHub Actions workflow is a script stored in a repository that GitHub runs automatically on its build machines, called runners. Whoever can push a workflow can often make it read the secrets the repository stores for builds and releases.

<figure>
  <img src="/assets/images/experimental/hashicorp-breach-ci-release-keys-hcsec-2026-64-attack-chain.svg" alt="Six-step diagram of how bot accounts pushed probe branches whose workflows collected and sent out CI secrets." width="1200" height="675" loading="lazy">
  <figcaption>The attack ran entirely inside HashiCorp's own CI: push a branch, let the workflow run, ship the secrets out, delete the branch.</figcaption>
</figure>

### Why did the attackers use branches instead of the main branch?

The push triggers in the malicious workflows were scoped to the attacker's own branches, so nothing ran on the default branch where reviewers look. Workflow names copied routine jobs, such as docs-check and docs-link-check. Most branches were deleted and every pull request closed within minutes, Aikido says. One pull request in the HCP repository was opened and closed in about two seconds.

### What happened when the first attempts failed?

When branch workflows could not reach the secrets the attacker wanted, the same account opened pull requests that added Go test files, named zz_probe_6404_test.go and zz_probe_6582_test.go. Test code runs inside the CI job, so it can read the environment, including Azure credentials and identity tokens the workflow writes to disk.

## What has HashiCorp confirmed?

HashiCorp's bulletin, HCSEC-2026-64, was posted on its community forum on 7 December 2026. It is short and careful. HashiCorp says that on 5 December it identified potentially malicious activity in its CI systems, began investigating and took containment steps.

The company says it is investigating potential unauthorized access to credentials used to build, sign and distribute its software. It says it has not found evidence that published community or enterprise releases were compromised. As a precaution, it is restricting new software releases until the investigation and credential rotation are finished.

<figure>
  <img src="/assets/images/experimental/hashicorp-breach-ci-release-keys-hcsec-2026-64-key-numbers.svg" alt="Four headline figures: two bot accounts, 12 repositories, six or more leaking repositories and zero malicious releases." width="1200" height="675" loading="lazy">
  <figcaption>Credentials left CI in at least six repositories, yet no tampered release has been found so far.</figcaption>
</figure>

The gap between the two accounts is large:

| Claim | Source | Confirmed by HashiCorp? |
|---|---|---|
| Malicious CI activity on 5 December | HCSEC-2026-64 | Yes |
| Credentials used for build, signing and distribution under review | HCSEC-2026-64 | Yes, as possible access |
| No evidence that published releases were compromised | HCSEC-2026-64, Aikido | Yes |
| New releases restricted | HCSEC-2026-64 | Yes |
| Two named bot accounts did the pushes | Aikido | Not mentioned |
| Production and staging release keys leaked | Aikido, from variable names | Not mentioned |
| Signore signing service credentials leaked | Aikido, The Register | Not mentioned |
| Vercel token for the developer site leaked | Aikido | Not mentioned |

BleepingComputer and The Register both say HashiCorp and IBM had not answered their questions at the time of writing.

## What did the attackers steal?

Aikido says it confirmed credentials leaving CI in Vault, Packer, the developer portal and the AWS, Google and Azure Terraform providers, and rates the HCP provider as highly likely. Its list, built from public run logs, is wide:

- **terraform-provider-google:** secrets named HC_RELEASES_KEY_PROD and HC_RELEASES_KEY_STAGING, credentials for Signore, HashiCorp's signing service, release GitHub tokens and a Terraform Registry sync token.
- **vault:** AWS CI access keys, three Artifactory credentials, an elevated GitHub token and a Consul licence.
- **terraform-provider-aws:** a GitHub App private key, Slack, Jira and TeamCity credentials, and an HCP Vault identity token.
- **terraform-provider-azurerm:** an Azure service principal certificate and its password, used by tests.
- **dev-portal:** a Vercel API token and a private key used to register preview deployments.
- **packer:** AWS keys from acceptance tests.

The release key point needs care. Aikido says the stolen data appears to include HashiCorp release keys, an inference from the secret names. It has not shown the keys being used.

### Why does a Vercel token matter?

The developer portal at developer.hashicorp.com is where many people copy install commands. The Register reports Aikido's concern that a Vercel token could let an attacker change download links and install instructions. Aikido found no malicious production deploy, but it advises checking install commands against a second source.

## Timeline of the HashiCorp CI attack

<figure>
  <img src="/assets/images/experimental/hashicorp-breach-ci-release-keys-hcsec-2026-64-timeline.svg" alt="Timeline from the first probe branch on 5 December to Aikido's report and HashiCorp's bulletin on 7 December." width="1200" height="675" loading="lazy">
  <figcaption>About five hours of activity on 5 December became public two days later, first through Aikido and then through HashiCorp's bulletin.</figcaption>
</figure>

- **5 December, 13:59 UTC:** first probe branch in hashicorp/vault.
- **14:00 to about 17:00:** probe branches spread to ten more repositories.
- **14:21:** hashibot-web creates empty branches in Vault and Consul seconds before the attacker's own probes land there.
- **14:37:** the attacker tests a webhook from 82.47.0.124, according to Aikido.
- **From 18:47:** hashibot-web works alone in dev-portal and Packer.
- **7 December:** Aikido publishes its analysis; The Register and BleepingComputer follow; HashiCorp posts HCSEC-2026-64.

## How did the secrets leave HashiCorp's CI?

Aikido documents five exit routes. Using several channels at once is a common way to make sure at least one survives blocking.

1. HTTP POST requests to 32.197.127.15 on ports 8443 and 18739.
2. Two tunnels on lhr.life, a free service that exposes a local server to the internet.
3. Five webhook.site addresses, a public service that records any request sent to it.
4. Workflow artifacts kept for one day, downloadable by anyone with read access to the run.
5. Public job logs, with values base64 or hex encoded so GitHub's secret masking would not hide them.

The last route is the uncomfortable one. GitHub masks known secret values in logs, but an encoded secret is a different string, so it prints in the clear for anyone to decode.

## What stopped part of the attack?

Not everything worked, and the failures are useful for defenders. Aikido reports that:

- HashiCorp's internal CI Vault refused connections from GitHub-hosted runners, so login attempts through its GitHub JWT method failed.
- AWS rejected role assumptions from the Enos repository with an invalid identity token error.
- GitHub's suspicious workflow detection held some probe runs in the AWS, Google and Google Beta provider repositories.
- Jobs aimed at self-hosted runners were cancelled.

OIDC, or OpenID Connect, lets a workflow swap a short-lived GitHub token for cloud credentials without storing a password. The attacker requested OIDC tokens for AWS, Azure, Google Cloud and HashiCorp's CI Vault. Where trust policies were tight, that failed. Our article on [GitHub attack paths to Tier Zero](/experimental/github-attack-paths-oidc-entra-tier-zero/) explains why loose OIDC trust is so dangerous.

## Who is affected, and how do you check your exposure?

HashiCorp does not name affected products or versions. Its customer base is large: BleepingComputer, citing HashiCorp, says it has more than 4,800 customers, including 85 percent of the Fortune 500. IBM completed its 6.4 billion dollar acquisition in February 2025.

Your exposure is higher if you:

- Let Renovate, Dependabot or `terraform init -upgrade` pull new provider versions automatically.
- Use floating tags such as latest for Vault, Consul or Packer images.
- Copy install scripts from the developer portal straight into pipelines.
- Trust HashiCorp signatures as the only check before deploying a binary.

Your exposure is lower if you pin exact versions, commit `.terraform.lock.hcl` with checksums recorded before 5 December, and update by hand.

## How does this compare with earlier GitHub and CI breaches?

HashiCorp has been here before. Its 2021 bulletin HCSEC-2021-12 covered a GPG key exposure caused by the Codecov breach, and HCSEC-2023-01 was its response to the CircleCI incident. The Register also reports that HashiCorp rotated the GPG signing keys for its Linux packages in September 2026.

| | HashiCorp (Dec 2026) | [wfx-loot](/experimental/wfx-loot-github-actions-secret-stealer/) | [1Password](/experimental/1password-breach-stolen-github-token/) | [SAP Project Granite](/experimental/sap-project-granite-github-token-breach/) |
|---|---|---|---|---|
| Entry point | Two vendor bot accounts, method unknown | Hijacked GitHub accounts | Stolen employee GitHub token | Stolen employee GitHub tokens (reported) |
| Main target | CI secrets, release and cloud keys | CI secrets | Code, CI/CD, customer data | Source code |
| Self-cleaning | Branches deleted within minutes | Reverts itself in seconds | Not reported | Unknown |
| Malicious release found | No | Not applicable | Not applicable | Unknown |
| Vendor detail | Short bulletin with indicators | Not applicable | Detailed post | Short statement |

The pattern is the same each time: a GitHub identity with write access is worth more than any single server, because CI turns that write access into secrets.

## How do you detect this activity?

HashiCorp asks customers to review activity logs for its indicators. Note that the two lists differ.

### Indicators of compromise

- **HashiCorp HCSEC-2026-64:** 154.192.25[.]245, 32.197.127[.]15, 84.75.40[.]249, euploading[.]com, app.lhr[.]life.
- **Aikido, additionally:** 82.47.0[.]124, two subdomains of app.lhr[.]life, five webhook[.]site URLs, branch names matching probe- plus four digits, ci/envprobe-, ci/awsex- and ci/preview-env-, and the log marker PROBE6404B.

Only 32.197.127.15 and the lhr.life tunnel appear in both lists. See the Aikido post for file hashes and commit IDs.

### Log sources to watch in your own organisation

- **Proxy and DNS logs:** connections to the addresses above, and to lhr.life or webhook.site from build servers.
- **GitHub audit log:** pushes by bot or service accounts outside their normal repositories, branch creation followed by deletion within minutes, and pull requests closed within seconds.
- **Actions logs:** new workflow files on non-default branches, jobs requesting `id-token: write`, and long base64 or hex strings in output.
- **Cloud logs:** failed AssumeRoleWithWebIdentity calls with invalid identity tokens, a sign of someone testing OIDC trust.

### ATT&CK techniques

The sources publish no ATT&CK mapping. Based on the described behaviour, the closest fits are Valid Accounts (T1078), Steal Application Access Token (T1528), Unsecured Credentials (T1552), Exfiltration Over Web Service (T1567) and Supply Chain Compromise (T1195.002), the last as a risk rather than an observed outcome.

## What should Terraform and Vault users do now?

<figure>
  <img src="/assets/images/experimental/hashicorp-breach-ci-release-keys-hcsec-2026-64-defender-steps.svg" alt="Four priority steps for HashiCorp users: pin and lock, freeze upgrades, check releases, hunt the indicators." width="1200" height="675" loading="lazy">
  <figcaption>The first two steps cost little and remove most of the risk while HashiCorp rotates its credentials.</figcaption>
</figure>

1. **Pin and lock.** Pin exact versions of Terraform, providers, Vault, Consul and Packer, and commit `.terraform.lock.hcl`. HashiCorp and Aikido both recommend this.
2. **Freeze automated upgrades.** Pause Renovate, Dependabot and `terraform init -upgrade` for HashiCorp components, and replace floating image tags with digests.
3. **Use official channels only.** HashiCorp says to get providers from the Terraform Registry and other official channels.
4. **Do not trust a signature alone.** Before adopting any new release, check that it has a matching tag, changelog and announcement. Aikido warns that a valid signature is not enough while key exposure is possible.
5. **Verify install commands.** Compare anything copied from developer.hashicorp.com with a second source.
6. **Hunt the indicators.** Search proxy, DNS and CI logs for the addresses and domains above.
7. **Fix your own CI.** Limit which branches can run workflows that read secrets, require approval for workflows from new branches, and scope OIDC trust to specific branches and environments. HashiCorp's CI Vault blocking hosted runners is the control that worked here.

## Open questions

- **How were the bot accounts controlled?** Neither HashiCorp nor Aikido says. A stolen token is the obvious guess, but nobody has confirmed it.
- **Were the release keys really exposed, and have they been rotated?** HashiCorp only says signing credentials are being assessed. No new key IDs have been published.
- **Who did it?** No actor has been named or has claimed the attack.
- **Why do the indicator lists differ?** HashiCorp lists two IP addresses and a domain that Aikido does not, which suggests HashiCorp has visibility Aikido lacks.
- **How many repositories leaked?** Aikido's headline says 12 repositories were hit; BleepingComputer and The Register report at least six with confirmed credential theft. Both figures can be true.

## The bottom line

The HashiCorp breach is a warning about bot accounts: two automation identities with write access turned HashiCorp's own CI into a credential vacuum in an afternoon. No poisoned release has been found, but until HashiCorp confirms that its release and signing credentials are rotated, pinned versions and manual upgrades are the only safe default for Terraform and Vault users.

## Sources

- HashiCorp, [HCSEC-2026-64: Security Update Regarding HashiCorp CI Systems](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844), 7 December 2026
- Aikido Security (Oliver Smith), [Stolen HashiCorp release keys put Terraform and Vault users at risk](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk), 7 December 2026
- The Register (Carly Page), [HashiCorp's keys to the kingdom allegedly nicked in GitHub raid](https://www.theregister.com/security/2026/12/07/hashicorps-keys-to-the-kingdom-allegedly-nicked-in-github-raid/5314969), 7 December 2026
- BleepingComputer (Bill Toulas), [HashiCorp GitHub breach exposes keys used to publish software](https://www.bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software/), 7 December 2026
- Orca Security, [HashiCorp GitHub Breach Reportedly Exposes Production Signing Keys](https://orca.security/resources/blog/hashicorp-github-breach-reportedly-exposes-production-signing-keys-threatening-terraform-and-vault-supply-chain/), 7 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
