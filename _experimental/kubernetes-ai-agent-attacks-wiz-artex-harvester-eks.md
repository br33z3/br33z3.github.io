---
title: "Kubernetes AI Agent Attacks: 7 EKS Clusters in 4 Days"
short_title: "Kubernetes AI Attacks"
description: "Kubernetes AI agent attacks explained: Wiz traced one operator's agents through 7 EKS clusters in 4 days, forging tokens for 3,392 users. How to detect it."
date: 2026-11-29
order: 58
image: /assets/images/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks.png
image_alt: "Kubernetes AI agent attacks: seven EKS clusters taken over in four days"
tags: [Kubernetes AI agent attacks, ARTEX-Harvester, Wiz, Amazon EKS, CyberStrikeAI, cloud security, offensive AI]
tldr:
  - "Wiz published 'Agentic Attacks in the Wild' on 23 November 2026, describing AI-agent intrusions that moved from stolen cloud credentials into Kubernetes and on to cluster-admin."
  - "In one October case, an operation Wiz says CyberStrikeAI ran crossed two AWS accounts and seven EKS clusters in four days, forged admin tokens covering 3,392 users and decrypted 50 SSH private keys."
  - "A separate campaign Wiz calls ARTEX-Harvester hit more than a dozen organisations from late October to mid November, rotating through more than 220 proxy IPs against a single target."
  - "The agents often label their own work with names like pentest-* and csai-, which makes good detection bait today, but Wiz warns those rules will go stale as operators customise their tools."
faq:
  - q: "What is ARTEX-Harvester?"
    a: "ARTEX-Harvester is the name Wiz gave to one campaign, not a tool. Wiz says it hit more than a dozen organisations between late October and mid November 2026 and clustered it by a distinctive boto3 build, correlated intent IDs across victims and shared proxy pools."
  - q: "Are AI agents attacking Kubernetes clusters?"
    a: "Yes, according to Wiz. Its 23 November 2026 report describes agent-driven intrusions that abused stolen service-account tokens to create privileged pods, harvest node credentials and reach cluster-admin on Amazon EKS."
  - q: "What is ARTEX?"
    a: "ARTEX is an open-source, LLM-driven autonomous penetration testing framework. Censys says it was published on GitHub in July 2026 under AGPL-3.0, written in Go with a Next.js web console and a PostgreSQL backend."
  - q: "Is ARTEX-Harvester one threat actor?"
    a: "Wiz does not say so. It stresses that activity attributed to ARTEX comes from multiple unrelated operators and should not be read as a single campaign or a single actor."
  - q: "How many ARTEX consoles are exposed online?"
    a: "Censys counted 1,465 hosts exposing the ARTEX console in early November 2026, with 726 in the United States and 387 in Hong Kong. About 650 of them sat in two hosting blocks with identical configurations."
  - q: "How do you detect AI agent attacks in Kubernetes?"
    a: "Watch Kubernetes audit logs for privileged pod creation, hostPath mounts of the node root filesystem and new cluster-admin bindings, and cloud logs for credentials used from outside your network. Wiz also flags nsenter, metadata service kube-env queries and resource names such as pentest-* or csai-."
  - q: "What did the attackers steal in the EKS intrusion?"
    a: "Wiz lists forged identity provider admin tokens covering 3,392 users, 50 decrypted SSH private keys, CI secrets, Terraform state and Anthropic API keys taken from 50 hosts."
  - q: "Can IP blocking stop agentic attacks?"
    a: "Not reliably. Wiz says ARTEX-Harvester used more than 220 IP addresses against one target through residential and ISP proxy pools, which makes IP blocklists and shared IP indicators weak on their own."
---

An AI-driven operation took over seven Amazon EKS clusters across two AWS accounts in four days, and the operator left its own working files on an open server for investigators to read. Wiz rebuilt the whole intrusion from those files and the victim's logs.

In short: Kubernetes AI agent attacks are real, and they win the same way human attackers do, by turning one stolen credential into privileged pods, node secrets and cluster-admin, only faster and with less care about noise.

Wiz researchers Rami McCarthy and Hila Ramati published the findings on 23 November 2026 as "Agentic Attacks in the Wild: ARTEX and Offensive AI Frameworks". This article walks through what they found, how to check your own clusters and what to fix first.

* TOC
{:toc}

## What did Wiz find?

Wiz describes two kinds of activity. One is a targeted, four-day intrusion in October 2026 that Wiz says CyberStrikeAI ran. The other is an opportunistic campaign Wiz named ARTEX-Harvester, which it tied, at varying confidence, to more than a dozen organisations between late October and mid November.

Wiz also reports the wider trend behind them. It says it has seen agentic attack activity since late September 2026, that disclosed incidents have more than tripled, and that engagement requests to its incident response team are up three times.

<figure>
  <img src="/assets/images/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks-stats.svg" alt="Four headline figures from the Wiz report on agentic attacks against Kubernetes and cloud" width="1200" height="675" loading="lazy">
  <figcaption>The figures that matter: seven clusters in four days, 3,392 user accounts exposed and a proxy pool built to dodge IP blocks. Data: Wiz.</figcaption>
</figure>

Since its earlier post on a wave of agent-linked incidents it called Black October, which linked nine cases, Wiz says it has counted 20 more related incidents disclosed by others. It names ARTEX-Harvester as just one of about a dozen campaigns it is tracking.

## Background: what are ARTEX and CyberStrikeAI?

ARTEX is an open-source, LLM-driven autonomous penetration testing framework. An LLM (large language model) is the kind of AI model behind chatbots; in ARTEX it plans and runs attack steps itself instead of a human typing every command.

According to Censys, ARTEX was published on GitHub as Autumn-27/ARTEX on 26 July 2026 under the AGPL-3.0 licence. It is written in Go, has a Next.js web console and stores data in PostgreSQL. When we queried the GitHub API for that repository during this run, it returned "Not Found", so the original repository appears to be gone, while forks remain.

Wiz says ARTEX shipped with its web console exposed to the internet by default and that operators often leave the default login in place. For the bigger picture on why the framework spread so fast, see our explainer [ARTEX framework: why is it so popular with hackers?](/experimental/artex-framework-why-so-popular/).

CyberStrikeAI is another agentic offensive framework. Wiz lists it alongside Cairn and HexStrike as frameworks seen in real intrusions, and says it was the one that ran the four-day targeted operation. Our earlier piece covers [the CyberStrikeAI shutdown and the forks that survived it](/experimental/cyberstrikeai-shut-down-threatbook-forks/).

### How many ARTEX consoles are exposed?

Censys counted 1,465 hosts exposing the ARTEX console in early November 2026. About 650 of those sat in two hosting blocks with identical configurations, which leaves roughly 815 deployments that look distinct. Wiz cites the same research as "more than 1,400" consoles.

<figure>
  <img src="/assets/images/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks-exposed-consoles.svg" alt="Bar chart of exposed ARTEX consoles by country, led by the United States and Hong Kong" width="1200" height="675" loading="lazy">
  <figcaption>Half of all exposed ARTEX consoles sit in the United States, with Hong Kong a distant second. Data: Censys.</figcaption>
</figure>

Censys says the default console port is 8787/tcp, with 8790 and 443 also common, and that 155 of the hosts (10.6%) ran at least one other threat it detects. We covered a separate count from Shadowserver in [AI attack frameworks: 4,200 exposed servers found](/experimental/exposed-ai-attack-framework-servers-shadowserver/).

## How did the four-day EKS intrusion work?

Amazon EKS (Elastic Kubernetes Service) is AWS's managed Kubernetes. Kubernetes runs containers in pods on worker machines called nodes, and cluster-admin is the role that can do anything in a cluster.

Wiz reconstructed this October case from victim telemetry plus an open directory the operator left exposed, holding more than 3,000 files. Below is the chain at a conceptual level.

<figure>
  <img src="/assets/images/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks-attack-chain.svg" alt="Six-stage attack chain from a stolen Terraform session to cloud secret theft in EKS" width="1200" height="675" loading="lazy">
  <figcaption>Every step abused trust that already existed between CI, Kubernetes and AWS; no exotic exploit was needed to reach cluster-admin. Data: Wiz.</figcaption>
</figure>

### Step 1: a stolen Terraform session

Terraform is a tool that builds cloud infrastructure from code, and a Terraform runner is the machine identity that applies those changes. The operator used a stolen runner session to read the kubelet kubeconfig, the credential file a node uses to talk to the cluster.

### Step 2: privileged pod and cluster-admin

With that access, the operator created a privileged pod and a binding that granted cluster-admin. A privileged pod runs with almost the same rights as the node itself, so this is the point where one cluster stops having a security boundary.

### Step 3: Jenkins and the CI pipeline

Separately, the operator gained remote code execution on a Jenkins controller and opened a reverse shell, a connection the compromised machine makes back to the attacker. i10x's summary of the report adds that a production Jenkinsfile was changed to run ahead of its approval gate.

### Step 4: pod escape and a quiet rootkit

After escaping a pod onto the node, the operator installed a userland rootkit through ld.so.preload, a Linux file that forces a library into every new process. It posed as a fontconfig service and tunnelled traffic over DNS. Wiz says it had "zero detections on VirusTotal".

### Step 5: replaying credentials outside the cluster

Node credentials, IRSA credentials (IAM Roles for Service Accounts, which give pods AWS permissions) and the Terraform runner credentials were then used from the attacker's own server. They reached Terraform state, AWS Secrets Manager and Systems Manager (SSM).

### What was taken

Wiz lists forged identity provider admin tokens giving access to 3,392 users, 50 decrypted SSH private keys, beacons to 19 hosts and Anthropic API keys from 50 hosts. The operator's own report claimed 58 findings. According to i10x, the files sat next to an ARTEX checkout and folders for several AI coding tools, and the auto-generated report described the break-in as an authorised red-team test.

## What is the ARTEX-Harvester campaign?

ARTEX-Harvester is a campaign label, not a piece of software. Wiz clustered it from a distinctive boto3 build (boto3 is the AWS SDK for Python), intent IDs that increment across victims, and overlapping proxy pools.

It ran from late October to mid November 2026. Against one target alone it used more than 220 IP addresses from residential and ISP proxy pools, so blocks against individual addresses barely slowed it.

<figure>
  <img src="/assets/images/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks-timeline.svg" alt="Timeline from the ARTEX GitHub release in July 2026 to the Wiz report in November" width="1200" height="675" loading="lazy">
  <figcaption>Roughly four months separated the public release of ARTEX from confirmed cluster takeovers. Data: Censys, Wiz.</figcaption>
</figure>

### How it got in

Wiz describes the opportunistic campaigns as vector-agnostic: they try stolen cloud keys, identity provider OAuth flows, public sign-up pages, anonymous storage and CI/CD trust, and keep whatever works. The probing is noisy and often labels itself.

In one successful case, stolen version control credentials gave access to private repositories. The operator then pushed branches that abused the CI workload's trusted cloud identity, ran workflows that dumped CI secrets and Terraform state, and exfiltrated the data.

### The Kubernetes path

In parallel, a service-account token stolen from an application pod turned out to be allowed to create privileged pods that mount the node's root filesystem. The operator used that to run a node-level collector that harvested the kubelet PKI (its certificates and keys) and every projected service-account token on the node.

One of those tokens belonged to cert-manager and could read ArgoCD secrets. ArgoCD deploys applications to clusters, so its secrets led straight to cluster-admin.

## How does this compare with earlier agentic intrusions?

The tradecraft is not new. What changes is speed, breadth and how little the operator seems to care about being noisy.

| Case | Source | Scope | Entry | Notable detail |
|---|---|---|---|---|
| Four-day EKS intrusion | Wiz | 2 AWS accounts, 7 EKS clusters | Stolen Terraform runner session | DNS-tunnelling rootkit with zero VirusTotal detections |
| ARTEX-Harvester | Wiz | More than a dozen organisations | Stolen keys, CI trust, exposed services | 220+ proxy IPs against one target |
| Black October incidents | Wiz | 9 linked incidents | Stolen credentials, exposed services, tenant-isolation escapes | Platforms named include Railway, Northflank and Dokploy |
| Storm-0940 | Microsoft, as cited by Censys | Over 2,250 tenants | Mass sign-in attempts, peaking at 2,900 per minute | Privileged access in under three hours |

Wiz says insufficient details have been shared to link the Black October incidents to any single actor. For a nation-state case using the same framework, see [VAPOR PANDA: 200+ targets in 11 days with ARTEX AI agents](/experimental/vapor-panda-artex-ai-agents-200-organisations/).

## Who is affected and how do you check exposure?

Any organisation running Kubernetes in the cloud with long-lived CI credentials, broad service-account permissions or GitOps tooling is in the profile Wiz describes. EKS is the platform named, but the techniques are not AWS-specific.

Check these first:

- Which service accounts can create pods, and whether admission policy blocks privileged pods and hostPath mounts.
- Which tokens can read secrets in the ArgoCD and cert-manager namespaces.
- Whether CI workload identities trust any branch, or only protected branches.
- Whether Terraform state is readable by more identities than the runner that writes it.
- Whether anyone in your organisation runs an ARTEX console on 8787/tcp, 8790 or 443 that is reachable from the internet.

## How do you detect Kubernetes AI agent attacks?

Start with the behaviour Wiz saw, because it holds up even when names change. Then add the self-labels, which catch lazy operators today.

### Kubernetes audit logs

Kubernetes audit logs record every API call to the cluster. Alert on:

1. Pods created with `privileged: true` or a hostPath mount of `/`.
2. New ClusterRoleBindings to cluster-admin, especially from service accounts.
3. Service-account tokens used from IP addresses outside your cluster or VPC.
4. Secret reads in ArgoCD or cert-manager namespaces by unexpected identities.

### Node and runtime signals

Wiz's in-cluster sensor flagged privileged container creation, `nsenter` (a command that jumps into the node's namespaces), queries to the instance metadata service for kube-env, and scripts reaching for cloud credentials. Also watch for changes to `/etc/ld.so.preload` and new services with harmless names such as fontconfig that make DNS lookups.

### Cloud API logs

In AWS CloudTrail, look for unusual GetCallerIdentity calls and bulk secret retrieval, two of the rule names Wiz lists. Node or IRSA credentials used from outside AWS deserve an immediate look.

### Self-labelling indicators

Wiz lists names the agents give themselves: a pentest-recon user agent, pentest-* workspaces and pods, a pentest-iNNNNNN counter and a csai- prefix on resources. Wiz publishes its full indicator list in its public wiz-research-iocs GitHub repository; use that rather than copied lists. For more agent-specific signals, see [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## How do you mitigate these attacks?

Wiz itself offers little hardening detail beyond detection and its own framework. The list below is our prioritised reading of the attack chain it describes.

1. **Block privileged pods by policy.** Use Pod Security Admission at the restricted or baseline level, or an admission controller, so no workload service account can create privileged or hostPath pods.
2. **Shrink service-account rights.** Remove pod-create and secret-read permissions that applications do not need, especially around ArgoCD and cert-manager.
3. **Lock down CI identity trust.** Limit cloud trust for CI workloads to protected branches and specific workflows, and require review before pipeline changes run.
4. **Protect Terraform state and runners.** Treat state files as secrets, restrict who can read them and use short-lived runner credentials.
5. **Turn on EKS control plane audit logging** if it is not enabled, and send it somewhere attackers cannot delete it.
6. **Rotate after any suspected compromise.** Kubelet certificates, projected tokens, IRSA roles, SSH keys, identity provider sessions and AI API keys all appeared in this case.
7. **Stop relying on IP blocks.** With 220+ proxy IPs against one target, identity and behaviour signals matter more than addresses.

## What it is not: the limits of the evidence

This is not proof that AI invented new attacks. Every step in the four-day chain is a known cloud and Kubernetes technique; the agents chained them quickly.

Wiz is careful on attribution. It says ARTEX activity comes from multiple unrelated operators and should not be read as one campaign or one actor. It gives no MITRE ATT&CK mapping and names only one of its dozen campaigns.

Wiz also warns that its naming-based rules are "expected to be perishable", that IP indicators are weak against proxy rotation and that some indicator matches may be failed attempts. And Wiz sells the sensor that caught much of this, which is worth remembering when reading its detection advice.

## Open questions

- **Who ran the four-day operation?** Wiz does not name an actor, and the operator's own report calling it an authorised test is not evidence that it was.
- **How were the first credentials stolen?** The report shows the stolen Terraform session and VCS credentials but not how they were obtained.
- **How many victims?** "More than a dozen" for ARTEX-Harvester is a floor, at varying confidence, and the other eleven campaigns are not described.
- **Sources differ on framing.** i10x says the operation ran on CyberStrikeAI with an ARTEX checkout beside it, while Censys reports the two frameworks sharing about 70 hosts, which is co-location rather than proof of one operation.

## The bottom line

Kubernetes AI agent attacks do not need new exploits: they need one over-privileged token and a cluster that allows privileged pods. Wiz's report shows an agent going from a stolen Terraform session to seven EKS clusters in four days. Fix pod privileges, service-account rights and CI trust now, and detect on behaviour, because the pentest-* labels will not last.

## Sources

- [Wiz: Agentic Attacks in the Wild: ARTEX and Offensive AI Frameworks (23 November 2026)](https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks)
- [Censys: ARTEX: Agentic Asbestos (5 November 2026)](https://censys.com/blog/artex-agentic-asbestos)
- [i10x: Wiz on ARTEX-style attacks: leaked operator files map a 4-day EKS takeover (24 November 2026)](https://i10x.ai/news/wiz-agentic-attacks-leaked-operator-logs-eks-takeover)
- [Wiz Research IOCs repository on GitHub](https://github.com/wiz-sec-public/wiz-research-iocs)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
