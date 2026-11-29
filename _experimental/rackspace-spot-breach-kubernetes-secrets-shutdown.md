---
title: "Rackspace Spot Breach: 22 Hours, Then a Full Shutdown"
short_title: "Rackspace Spot Breach"
description: "Rackspace Spot breach: one leaked credential gave attackers 22 hours inside customer Kubernetes clusters. A week later Rackspace shut Spot down. What to rotate."
date: 2026-11-29
order: 111
image: /assets/images/experimental/rackspace-spot-breach-kubernetes-secrets-shutdown.png
image_alt: "Rackspace Spot breach exposing customer Kubernetes Secrets before the platform shutdown"
tags: [Rackspace Spot breach, Kubernetes security, Kubernetes Secrets, cloud security, credential rotation, Platform9, incident response]
tldr:
  - "On 17 November 2026, from about 00:20 to 22:00 UTC, an attacker used a leaked credential to act as legitimate users inside some Rackspace Spot customer organisations, create pods and read Kubernetes Secrets."
  - "Rackspace only learned of it on 18 November, from a customer. Platform9, which co-developed Spot, says the entry point was an observability system breached with a compromised credential."
  - "After a console outage that lasted until 21 November, Rackspace announced on 24 November that Spot will be permanently shut down on 8 December 2026 at 5 PM Central Time."
  - "Every Spot user should treat API tokens, refresh tokens, kubeconfigs and every Kubernetes Secret as exposed, rotate them at the service that issued them, and check downstream logs from 16 November onward."
faq:
  - q: "What happened in the Rackspace Spot breach?"
    a: "An unauthorised party used leaked credentials to access parts of Rackspace Spot on 17 November 2026 for almost 22 hours. In some customer organisations the attacker could act as a legitimate user, create pods, read Kubernetes Secrets and list nodes and storage volumes."
  - q: "How did attackers get into Rackspace Spot?"
    a: "Platform9's Sirish Raghuram wrote on GitHub on 20 November that an observability system was breached using a compromised credential. Neither Rackspace nor Platform9 has said whose credential it was or how it leaked."
  - q: "Is Rackspace Spot shutting down?"
    a: "Yes. Rackspace told customers on 24 November 2026 that it is winding down Spot. Remaining workloads will be terminated and data will no longer be accessible after 8 December 2026 at 5 PM Central Time (2300 UTC)."
  - q: "How many Rackspace Spot customers were affected?"
    a: "Rackspace has not disclosed a number. TechRadar reports that Rackspace confirmed multiple customers were affected, and BleepingComputer and The Register both say their questions about the count went unanswered."
  - q: "Was customer data stolen in the Rackspace Spot breach?"
    a: "Rackspace's notices say the attacker could have or may have read Secrets and files on storage volumes; they do not confirm exfiltration. TechRadar describes user information as stolen, which goes further than Rackspace's own wording."
  - q: "What should Rackspace Spot customers do now?"
    a: "Reissue Spot API tokens and refresh tokens, download fresh kubeconfig files, rotate every credential stored in cluster Secrets at its source, review logs of databases, registries, Git and cloud storage for misuse, and migrate workloads and data before 8 December."
  - q: "What are the Rackspace Spot breach indicators of compromise?"
    a: "Rackspace's notice, as quoted by BleepingComputer, lists the IP address 23.224.79.106, the range 23.224.0.0/15, and suspicious Kubernetes pod and object name prefixes i1, glm- and probe."
  - q: "Does shutting down Spot make leaked secrets safe?"
    a: "No. A database password or third-party API key copied out of a cluster keeps working after the cluster is deleted. Only rotating the credential at the system that issued it closes that exposure."
---

For about 22 hours on 17 November 2026, an attacker could read the Kubernetes Secrets of Rackspace Spot customers, and nobody at Rackspace noticed until a customer called it in the next day. One week later, Rackspace announced it would shut the entire Spot platform down.

In short: the Rackspace Spot breach was an intrusion through a leaked credential that let an attacker act as real users in some customer organisations, create pods and read every Secret in their clusters. Rackspace revoked tokens and rotated keys, then decided on 24 November to end the service on 8 December 2026.

This article covers what Spot was, how the intrusion worked as far as the sources describe it, who is exposed, how to detect misuse, and why turning the platform off does not fix the leaked secrets.

* TOC
{:toc}

## What is Rackspace Spot?

Rackspace Spot is a cloud platform for running containerised applications on managed Kubernetes. Its selling point, as The Register puts it, was cheap compute: customers bid for spare capacity in an auction, and Rackspace advertised savings of up to 90% compared with on-demand pricing.

The trade-off, as TechRadar notes, is that workloads must tolerate interruptions.

Spot was co-developed with Platform9, a Kubernetes management company. Platform9 co-founder Sirish Raghuram has described himself as instrumental in creating Spot, and he became the most visible voice of the incident on Reddit and GitHub. The public `rackerlabs/spot` GitHub repository, created in March 2024, serves as the product's roadmap and discussion board.

### Two Kubernetes terms you need

A Kubernetes **Secret** is an object that stores sensitive values such as database passwords, API keys and TLS keys so that pods can use them. A **pod** is the smallest unit Kubernetes runs: one or more containers scheduled together on a node.

Anyone who can read Secrets in a cluster can usually read every credential that cluster's applications use. Anyone who can create pods can run their own code inside the cluster.

## What happened in the Rackspace Spot breach?

According to Rackspace's customer notice, quoted by BleepingComputer, an unauthorised party "used leaked credentials to access parts of Rackspace Spot" on 17 November 2026, between about 00:20 and 22:00 UTC. The Register describes the window as almost 22 hours.

<figure>
  <img src="/assets/images/experimental/rackspace-spot-breach-kubernetes-secrets-shutdown-timeline.svg" alt="Timeline of the Rackspace Spot breach from 17 November access to the 8 December shutdown" width="1200" height="675" loading="lazy">
  <figcaption>Eight days separated the intrusion from the shutdown announcement, and two more weeks remain before Spot goes dark. Data: Rackspace notices via BleepingComputer and The Register.</figcaption>
</figure>

Rackspace did not catch it. All four outlets reviewed for this article agree that Rackspace learned of the intrusion on 18 November from a customer report, and BleepingComputer adds that Rackspace confirmed that customer's organisation was affected the same day.

### What could the attacker do inside customer clusters?

Rackspace says the attacker was able to act as a legitimate user in some customer organisations. With that access the attacker could:

- create pods in Kubernetes clusters;
- read Kubernetes Secrets;
- list nodes and storage volumes.

The Register quotes Rackspace saying the attacker could have read any Secret in an affected user's clusters, plus any Spot API token or refresh token that user held. A later notice, reported by BleepingComputer on 24 November, widened this to files on storage volumes.

### What was the root cause?

The clearest statement comes from Platform9, not Rackspace. On 20 November, replying to customers in the `rackerlabs/spot` GitHub discussion titled "Update On Spot Outage", Raghuram wrote that an observability system "was breached using a compromised credential". He called it "obviously a critical error on our part" and apologised.

An **observability system** collects logs, metrics and traces from infrastructure. It often needs broad read access across clusters to do that job, which is why a credential for it can be so valuable.

<figure>
  <img src="/assets/images/experimental/rackspace-spot-breach-kubernetes-secrets-shutdown-attack-chain.svg" alt="Six-stage chain from a leaked credential to Kubernetes Secrets being read in Rackspace Spot clusters" width="1200" height="675" loading="lazy">
  <figcaption>A single compromised credential for a monitoring component turned into user-level access inside customer clusters. Data: Rackspace and Platform9 statements as reported.</figcaption>
</figure>

Neither company has said whose credential it was, how it leaked, or exactly how access to the observability system translated into acting as customer users. Those are the most important gaps in the public record.

## How did Rackspace respond?

Rackspace says it revoked affected Spot tokens and sessions, removed the pods the attacker created, rotated platform and storage keys, and strengthened access controls and monitoring. Rackspace also says the Spot environment is segmented from its core infrastructure and that it found no evidence of access to core systems.

### Why was Spot offline for days?

After discovery, Rackspace disabled the administration console while it secured the platform. In the GitHub thread, a customer complained on 20 November that Spot had been offline for 24 hours with no update. Raghuram replied that the team had to make several intrusive changes to the underlying infrastructure clusters, missed an afternoon target, and moved the restoration estimate to 9am Pacific on 21 November. BleepingComputer reports full service was restored on 21 November after multiple delays.

<figure>
  <img src="/assets/images/experimental/rackspace-spot-breach-kubernetes-secrets-shutdown-key-numbers.svg" alt="Three headline figures from the Rackspace Spot breach: 22 hours, one day and 8 December" width="1200" height="675" loading="lazy">
  <figcaption>The attacker had most of a day, detection took another, and customers got two weeks to leave. Data: BleepingComputer, The Register, TechRadar.</figcaption>
</figure>

### Why is Rackspace shutting Spot down?

Three days after restoring service, on 24 November, Rackspace sent a new notice saying it had decided to wind down Spot to give customers a clear path forward. Service ends on 8 December 2026 at 5 PM Central Time (2300 UTC). After that, remaining workloads are terminated and data is no longer accessible.

The Register notes that Rackspace has not explained why it chose closure over recovery, and that Rackspace did not respond to its questions. On Reddit, per BleepingComputer, Raghuram said the team was disappointed and decided that shutting off all access and sanitising the entire environment was what it could do. Customer threads on the Spot subreddit asked Rackspace to reconsider.

## Who is affected and how do you check exposure?

Rackspace has not said how many customers were affected. TechRadar reports Rackspace confirmed multiple customers were hit. BleepingComputer, in its 24 November article, says Rackspace told customers to treat API tokens, refresh tokens, kubeconfigs and Secrets as potentially compromised even if they did not receive a breach notice.

That is the practical answer: if you ran anything on Spot, assume exposure. Check in this order:

1. **Did you get a breach notice?** If yes, Rackspace has confirmed your organisation was affected.
2. **What Secrets lived in your Spot clusters?** List every Secret in every namespace and record which external system issued each value.
3. **Where were Spot API and refresh tokens used?** Rackspace says these tokens may be exposed, so find every pipeline and script that held one.
4. **What was on your storage volumes?** The later notice says files on volumes may have been read.

A **kubeconfig** is the file that tells `kubectl` and other tools which cluster to talk to and which credentials to use. Rackspace told customers to download fresh ones, which means old ones should be considered dead or compromised.

## How to detect misuse after the Rackspace Spot breach

The cluster itself is going away, so detection has to happen in two places: in Spot's logs while you can still reach them, and in every system whose credentials sat in your Secrets.

### Inside your Spot clusters, before 8 December

Rackspace's notice, as quoted by BleepingComputer, published these indicators:

| Indicator type | Value | Where to look |
|---|---|---|
| IP address | 23.224.79.106 | API server audit logs, ingress logs |
| IP range | 23.224.0.0/15 | API server audit logs, ingress logs |
| Pod or object name prefix | i1 | Pod and object lists, audit events |
| Pod or object name prefix | glm- | Pod and object lists, audit events |
| Pod or object name prefix | probe | Pod and object lists, audit events |

Look for `create` events on pods and `get` or `list` events on Secrets from identities or IPs you do not recognise on 17 November. Export whatever audit and application logs you can before the shutdown, because after 8 December you lose them.

### Downstream, in the systems your Secrets unlock

BleepingComputer reports Rackspace told customers to review logs for abuse of exposed credentials across databases, container registries, Git repositories, cloud storage and third-party services. The start date differs by source: most say 17 November, while BleepingComputer's 24 November article says to look back to 16 November. Use the earlier date.

Signals worth hunting:

- database logins from new IP ranges or at unusual hours;
- container registry pulls or pushes by a Spot-held token after 17 November;
- Git clones of private repositories by deploy keys stored in Spot;
- cloud storage list or read calls by keys that normally only write.

### ATT&CK techniques to map

The sources do not publish MITRE ATT&CK mappings. Based on the behaviour Rackspace describes, our own mapping would be T1078 (Valid Accounts) for the leaked credential, T1610 (Deploy Container) for the created pods, T1552.007 (Unsecured Credentials: Container API) for reading Secrets, and T1613 (Container and Resource Discovery) for listing nodes and volumes. Treat this as a starting point for hunting, not as Rackspace's analysis.

## What should Spot customers do now?

In priority order:

1. **Rotate every credential that lived in a Spot Secret at the system that issued it.** Database passwords, cloud keys, registry tokens, webhook secrets and third-party API keys all keep working after the cluster disappears.
2. **Reissue Spot API tokens and replace refresh tokens** used in automation, then download fresh kubeconfigs for anything you still need to run until migration.
3. **Export logs now.** Pull Kubernetes audit logs and application logs covering 16 to 18 November before 8 December.
4. **Hunt downstream** using the indicators and signals above, starting with the systems whose credentials had the widest access.
5. **Migrate workloads and data off Spot before 8 December at 5 PM Central.** Rebuild on the new platform with newly issued credentials rather than copying old Secrets across.
6. **Fix the pattern, not just the incident.** Where you can, replace long-lived static secrets with short-lived, workload-bound credentials so that the next leaked cluster yields less.

We covered the same rotate-at-source lesson after the [Todoist breach, where one credential reached production in 27 hours](/experimental/todoist-breach-stolen-credential-production-access/), and after [Key Eater's theft of Entra app secrets across 27 organisations](/experimental/key-eater-entra-id-app-credentials-msp-attack/).

## How does the Rackspace Spot breach compare with Radware and KARTE?

The same week brought another provider breach with a similar shape. As reported by BleepingComputer from a Radware root cause analysis shared by an anonymous source, on 19 November 2026 an unauthorised party reached an internal Cloud WAF management API that was exposed to the internet without authentication. Radware detected it about ten hours later.

<figure>
  <img src="/assets/images/experimental/rackspace-spot-breach-kubernetes-secrets-shutdown-radware-comparison.svg" alt="Bar chart comparing reported attacker access time at Rackspace Spot and Radware Cloud WAF" width="1200" height="675" loading="lazy">
  <figcaption>Radware caught its intruder in about ten hours on its own; Rackspace Spot's window ran most of a day and a customer found it. Data: Rackspace and Radware notices as reported by BleepingComputer.</figcaption>
</figure>

| | Rackspace Spot | Radware Cloud WAF | PLAID KARTE |
|---|---|---|---|
| Date | 17 Nov 2026 | 19 Nov 2026 | Detected 13 Nov 2026 |
| Entry point | Observability system, compromised credential | Internal API exposed without authentication | Vulnerability on a public route |
| Who detected | A customer, next day | Radware, about 10 hours in | See our KARTE analysis |
| What leaked | Kubernetes Secrets, Spot tokens, possibly volume files | Contact details, log-export keys for S3, Azure Blob, SFTP | Integration keys of 754 companies, customer data |
| Customer count disclosed | No | No (Radware has more than 12,500 customers) | Yes |
| Service outcome | Permanently shut down 8 Dec | WAF kept running | Offline, restart targeted mid-January 2027 |

The common thread is that a provider breach leaks keys to systems the provider never controlled. Radware's log-export keys open customer storage buckets, and BleepingComputer reports some Radware customers saw AWS alerts for an unfamiliar IP trying to reach those buckets. Our [KARTE breach analysis](/experimental/karte-breach-plaid-integration-keys-754-companies/) showed the same problem at larger scale.

Spot is different in one way: it is the rare case where the provider ended the product entirely. That removes the vulnerable platform but does nothing for the secrets that already left it. For a look at how attackers go after Kubernetes directly, see our piece on [AI agents hitting seven EKS clusters in four days](/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks/).

## Is the shutdown the right call?

It is tempting to read the shutdown as proof the breach was catastrophic. The sources do not support that or rule it out. Rackspace's notices use "could have" and "may have" for Secret access, have not confirmed exfiltration, and give no customer count. TechRadar's description of stolen user data goes beyond what Rackspace has said.

What the sources do show is a platform that missed a day-long intrusion, needed days of intrusive changes to restore service, and then chose closure. Raghuram's own description, sanitising the entire environment, suggests the operators were not confident they could prove a clean state. For customers, the honest conclusion is narrower: the outcome for your secrets is the same whether the platform lives or dies.

## What is still unknown?

- **Whose credential leaked, and how.** Rackspace says leaked credentials; Platform9 says a compromised credential for an observability system. Neither says whether it belonged to staff, a vendor or a customer.
- **How monitoring access became user access.** The sources do not explain how breaching an observability system let the attacker act as users in customer organisations.
- **How many customers were affected.** Not disclosed.
- **Whether data left the platform.** Rackspace has not confirmed exfiltration; TechRadar says data was stolen; no data had surfaced on the dark web as of 25 November, per TechRadar.
- **Who did it.** No source names an actor or claim of responsibility, and this article does not speculate.
- **The log review start date.** 16 November in one BleepingComputer article, 17 November elsewhere.
- **A full root cause analysis.** A customer in the GitHub thread asked for one; none has been published in the sources reviewed.

## The bottom line

The Rackspace Spot breach turned one compromised monitoring credential into a day of access to customer Kubernetes Secrets, and a customer, not Rackspace, raised the alarm. Shutting Spot down on 8 December removes the platform but not the risk: every credential that lived in a Spot cluster has to be rotated at its source, and the logs to prove what happened have to be exported before the lights go out.

## Sources

- [BleepingComputer: Rackspace Spot breach let hackers access customer Kubernetes secrets](https://www.bleepingcomputer.com/news/security/rackspace-spot-breach-let-hackers-access-customer-kubernetes-secrets/)
- [BleepingComputer: Rackspace shuts down Spot cloud platform after security breach](https://www.bleepingcomputer.com/news/security/rackspace-shuts-down-spot-cloud-platform-after-security-breach/)
- [The Register: Rackspace pulls plug on Spot cloud service after security breach](https://www.theregister.com/cyber-crime/2026/11/26/rackspace-pulls-plug-on-spot-cloud-service-after-security-breach/5312352)
- [TechRadar: Rackspace forced to shut down Spot cloud platform following security breach](https://www.techradar.com/pro/security/rackspace-forced-to-shut-down-spot-cloud-platform-following-security-breach)
- [GitHub, rackerlabs/spot discussion 510: Update On Spot Outage](https://github.com/rackerlabs/spot/discussions/510)
- [BleepingComputer: Radware discloses breach exposing customer cloud access keys](https://www.bleepingcomputer.com/news/security/radware-discloses-breach-exposing-customer-cloud-access-keys/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
