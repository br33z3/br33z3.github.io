---
title: "Air Force Cloud One Breach: Hackers Hit the Control Plane"
short_title: "Cloud One Breach"
description: "The Air Force Cloud One breach reached the platform's control plane, per Reuters, freezing updates and migrations. What is known, what is not, and what to fix."
date: 2026-11-29
order: 91
image: /assets/images/experimental/air-force-cloud-one-breach-control-plane.png
image_alt: "Air Force Cloud One breach: hackers reached the control plane of the US Air Force's main cloud platform"
tags: [Air Force Cloud One breach, cloud security, control plane, US Air Force, Cyber Command, government cloud, incident response]
tldr:
  - "Reuters reported on 27 November 2026 that hackers breached Cloud One, the US Air Force's flagship cloud platform, citing five unnamed people familiar with the matter."
  - "One source said the intruders used a software vulnerability to reach the control plane, the management layer that runs the whole platform. The specific flaw has not been identified."
  - "The discovery froze updates to applications already on Cloud One, paused migrations of back-office systems and led to some users losing administrator rights. Cyber Command was reportedly called in."
  - "Nobody has publicly named the attackers or confirmed whether data was stolen. The Air Force declined to comment on specific systems."
faq:
  - q: "Was the US Air Force Cloud One platform hacked?"
    a: "According to Reuters, yes. On 27 November 2026 Reuters reported, citing people familiar with the matter, that hackers breached Cloud One and that the intrusion was discovered within the previous month or so during upgrade work. The Air Force has not confirmed or denied it."
  - q: "What is Air Force Cloud One?"
    a: "Cloud One is the Air Force's central cloud platform, started in 2017 as a one-stop shop for its IT needs. Reuters says it combines services from Microsoft, Amazon, Oracle and Alphabet and runs applications for personnel data, pay, logistics and maintenance."
  - q: "Who hacked Cloud One?"
    a: "It is not known. Reuters said it could not establish who was responsible, and no government agency or security company has publicly attributed the intrusion."
  - q: "Was data stolen in the Cloud One breach?"
    a: "That has not been established. Reuters could not determine the full scope of the intrusion or whether any data was taken."
  - q: "What is a cloud control plane?"
    a: "The control plane is the management layer of a cloud platform: the consoles, APIs and automation that create, change and delete resources, identities and permissions. Whoever controls it can usually change everything running on top of it."
  - q: "Which systems run on Cloud One?"
    a: "Reuters named two: the Cloud-Based Command and Control system, which pulls together air defence radar and other data feeds across North America, and the Theater Integrated Combat Munitions System, which tracks bombs and missiles at more than 200 Air Force locations."
  - q: "Who runs Cloud One for the Air Force?"
    a: "Reuters reports that SAIC was the prime contractor until 2025, when Leidos took over. In March 2026 Leidos announced a $454.9 million contract to modernise the platform across AWS, Azure, Google Cloud and Oracle Cloud Infrastructure."
  - q: "What should organisations learn from the Cloud One breach?"
    a: "Treat cloud management tooling as the most critical asset you own: patch it first, remove standing admin access, log every control plane action to a place an intruder cannot reach, and plan how to contain an intrusion without freezing all patching."
---

The US Air Force's main cloud platform was breached, and the intruders reportedly reached the one layer that controls everything else. Reuters reported on 27 November 2026 that the discovery has frozen updates and paused migrations across Cloud One.

In short: the Air Force Cloud One breach, as reported by Reuters, involved attackers exploiting a software vulnerability to reach the platform's control plane, found during upgrade work within the past month or so. Who did it, how long they were inside and whether data left the platform are all still unknown.

* TOC
{:toc}

## What happened in the Air Force Cloud One breach?

Reuters journalists Mike Stone and Raphael Satter reported the intrusion on 27 November 2026, citing five people familiar with the matter, none of them named. Their story is the only primary reporting so far. Other outlets, including Military Times, The Defense Watch and The CyberSec Guru, repeat the Reuters account rather than adding independent sourcing.

According to two of those sources, the intrusion was discovered within roughly the past month while engineers were upgrading the system. Reuters says the discovery has caused disruption across the platform.

The concrete effects, as Reuters' sources describe them:

- Migration of back-office applications onto Cloud One, which Reuters calls a longstanding military priority, has been paused.
- Updates to applications already on Cloud One were blocked, so staff could not apply fixes as new serious vulnerabilities were disclosed.
- Some users had their administrator rights revoked.
- Investigators called in US Cyber Command to assess the damage, according to one source.

One source said the intruders exploited a software vulnerability to reach the control plane and compared that access to a "universal remote." Reuters could not identify which vulnerability was used. It was also unclear, the report says, whether the attackers used their access to look at aircraft status or the movement of spare parts.

<figure>
  <img src="/assets/images/experimental/air-force-cloud-one-breach-control-plane-what-happened.svg" alt="Five-step flow from a software flaw to control plane access, discovery, revoked admin rights and frozen work." width="1200" height="675" loading="lazy">
  <figcaption>What Reuters' sources describe: a single flaw led to the management layer, and the response froze normal operations. Data: Reuters.</figcaption>
</figure>

### What the Air Force and contractors said

The Air Force told Reuters it does not comment on the security posture, vulnerabilities or operational status of specific networks and systems, and that it continuously takes measures to protect its information and systems. Cyber Command did not respond. SAIC did not respond, and Leidos referred questions to the Air Force.

No cloud provider has commented publicly, and nothing in the reporting says the flaw was in any provider's own service rather than in software the Air Force or its contractors run.

## What is Air Force Cloud One?

Cloud One is the Air Force's central cloud environment. Reuters says it was started in 2017 to act as a one-stop shop for the service's IT needs, and that two of its sources describe it as among the biggest cloud platforms in the US military.

It is multi-cloud. Reuters says it stitches together four commercial providers (Microsoft, Amazon, Oracle and Alphabet) and runs scores of applications for personnel data, pay, logistics and maintenance.

### Which systems run on it?

Reuters named two mission systems hosted on Cloud One:

| System | What it does (per Reuters) |
|---|---|
| Cloud-Based Command and Control | Collates air defence radar and other data feeds from across North America |
| Theater Integrated Combat Munitions System | Tracks bombs and missiles across more than 200 Air Force locations worldwide |

That list explains why one source told Reuters that a breach here is a big deal. These are not test workloads; they feed air defence and munitions logistics.

### Who builds and runs Cloud One?

Reuters reports that SAIC was the prime contractor until 2025, when Leidos took over. In March 2026 Leidos announced a $454.9 million contract to modernise Cloud One, according to The Defense Post and The Defense Watch. The stated scope was to strengthen cybersecurity, increase automation of cloud operations and streamline management across Amazon Web Services, Microsoft Azure, Google Cloud Platform and Oracle Cloud Infrastructure.

There is no public evidence connecting the modernisation contract to the intrusion. The CyberSec Guru makes the same point in its write-up. The only overlap is timing: the intrusion was found during upgrade work, and upgrade work is what the contract pays for.

<figure>
  <img src="/assets/images/experimental/air-force-cloud-one-breach-control-plane-timeline.svg" alt="Timeline of Air Force Cloud One from its 2017 start to the November 2026 breach report." width="1200" height="675" loading="lazy">
  <figcaption>Cloud One spent nine years becoming the Air Force's main platform before the intrusion surfaced during an upgrade. Data: Reuters, The Defense Post.</figcaption>
</figure>

## What is a control plane, and why does access to it matter?

A cloud control plane is the management layer of a platform: the consoles, APIs, automation pipelines and identity systems that create, change and delete resources and permissions. The data plane, by contrast, is where workloads actually run and data is stored.

The distinction matters because an attacker in one application can usually only touch that application. An attacker in the control plane can, in principle, change who has access to every application, deploy new code, read configuration secrets or switch off logging. That is the meaning behind the "universal remote" comparison.

### Why the response froze updates

Reuters' account of the response fits a control plane compromise. If you suspect the management layer is compromised, every privileged change becomes suspect, including legitimate patching. Revoking admin rights and blocking updates stops an intruder from using normal change channels, but it also stops defenders from fixing anything.

That trade-off is the uncomfortable part of the story. According to Reuters' sources, staff could not apply fixes while new serious vulnerabilities were being disclosed. A frozen platform is safer from the intruder and more exposed to everyone else.

## Who is affected, and how do you check your exposure?

Directly, the affected parties are the Air Force units and programmes whose applications run on Cloud One, and the people whose personnel and pay data those applications hold. Reuters could not say whether any of that data was accessed.

For everyone else, the useful question is whether your own environment has the same shape: a shared platform that many teams depend on, run by a contractor or central team, with a management layer that is reachable through software you have to patch.

Questions worth answering this week:

1. Which tools can change identities, policies or deployments across more than one cloud account or subscription? That set is your control plane, and it is usually larger than the cloud provider's console.
2. Which of those tools are self-hosted or vendor-hosted software (CI/CD servers, infrastructure-as-code runners, remote support tools, management portals) rather than the provider's own service?
3. Who holds standing administrator rights to them, and how many of those accounts belong to contractors?
4. Where do control plane logs go, and could an administrator on the platform delete or stop them?

Earlier articles here cover two common routes into a cloud management layer: [stolen Entra ID app credentials used against managed service providers](/experimental/key-eater-entra-id-app-credentials-msp-attack/) and [secrets exposed through Azure API Management](/experimental/azure-api-management-vulnerability-apim-classic/).

## How do you detect a cloud control plane intrusion?

Reuters' sources have not published indicators of compromise or MITRE ATT&CK techniques for this intrusion, and none should be inferred from the story. What follows is general detection guidance for the class of attack described, not a reconstruction of what happened at Cloud One.

### Log sources that matter

- **Provider audit logs**: AWS CloudTrail, Azure Activity Log and Microsoft Entra audit logs, Google Cloud Audit Logs and OCI Audit. These record control plane API calls.
- **Identity provider sign-in logs**: new sign-ins to admin roles, unusual locations, token use without an interactive sign-in.
- **Management software logs**: CI/CD systems, infrastructure-as-code pipelines, remote support tools and any self-hosted portal with cloud credentials.
- **Expanded workload logs**: CISA's Microsoft Expanded Cloud Logs Implementation Playbook (revised 1 May 2026) explains how to enable and use newer Purview audit logs, such as mail items accessed and searches, that were once limited to premium licences.

### Behaviours to alert on

- Creation of new admin roles, service principals, access keys or federated trust relationships, especially outside change windows.
- Changes to logging configuration: trails stopped, diagnostic settings deleted, retention shortened.
- Control plane API calls from a management server's identity that do not match its normal automation pattern.
- Exploitation attempts against internet-facing management software, followed by new outbound connections from that host.

### ATT&CK techniques to map

These are the techniques defenders would typically map for this class of intrusion. They are an analytical mapping, not techniques published by any source about Cloud One: Exploit Public-Facing Application (T1190), Valid Accounts: Cloud Accounts (T1078.004), Account Manipulation (T1098), Cloud Infrastructure Discovery (T1580) and Impair Defenses: Disable or Modify Cloud Logs (T1562.008).

## How to defend a cloud control plane

The steps below are ordered by how much risk they remove for the effort. None of them depends on knowing which vulnerability was used at Cloud One.

1. **Patch management tooling first.** Anything that can change identities or deployments across accounts goes to the front of the patch queue, ahead of ordinary workloads.
2. **Remove standing administrator access.** Use just-in-time elevation with approval and short expiry, so a stolen session or account has a narrow window.
3. **Send control plane logs somewhere the platform's admins cannot delete them.** A separate account, tenant or provider, with alerts when log delivery stops.
4. **Inventory and rotate keys.** Signing keys, API keys and long-lived service credentials for management tools should have owners, expiry dates and a tested rotation runbook.
5. **Separate management networks.** Management interfaces should not be reachable from the internet or from ordinary workload networks.
6. **Rehearse containment that still lets you patch.** Decide in advance how you will freeze privileged change during an investigation while keeping a clean, verified path for urgent security fixes.

<figure>
  <img src="/assets/images/experimental/air-force-cloud-one-breach-control-plane-defender-priorities.svg" alt="Five control plane defence priorities, from patching management tools to rehearsing lockdown." width="1200" height="675" loading="lazy">
  <figcaption>The first five steps above, drawn from lessons in earlier government cloud incidents rather than from Cloud One specifics.</figcaption>
</figure>

## How does it compare with earlier government cloud breaches?

Two earlier incidents are useful reference points because both involved the layer that manages access rather than a single application.

| | Storm-0558 (2023) | Treasury via BeyondTrust (2024) | Air Force Cloud One (2026) |
|---|---|---|---|
| Entry | Stolen Microsoft consumer signing key used to forge tokens | Stolen key for a vendor's cloud remote support service | Software vulnerability, per one Reuters source |
| Layer reached | Identity tokens for Exchange Online mail | Remote access to Treasury workstations | Platform control plane |
| Scope | Email accounts at 22 organisations | Several workstations, unclassified documents | Not established |
| Attribution | China-based actor, per the CSRB | China state-sponsored APT, per Treasury | None public |
| Detected by | A US government customer using enhanced logs | The vendor, which noticed anomalies on 2 December | Air Force staff during upgrade work |

### Storm-0558

The US Cyber Safety Review Board's report on the 2023 Exchange Online intrusion, covered by TechTarget, found that the attacker forged authentication tokens with a stolen Microsoft consumer signing key and read mail at 22 organisations. The board concluded the intrusion should never have happened and called Microsoft's security culture inadequate. Detection came from a government customer whose licence included enhanced logging, the same gap CISA's expanded cloud logs playbook now addresses.

### Treasury and BeyondTrust

In December 2024 Treasury told Congress that an attacker had obtained a key used by BeyondTrust to secure a cloud remote support service, then accessed several Treasury workstations and unclassified documents, as reported by TechCrunch and CyberScoop. BeyondTrust said it noticed anomalous activity on 2 December and notified Treasury on 8 December. Treasury attributed the incident to a China state-sponsored actor.

### What the three have in common

Each case turned on a component that grants or manages access, not on a single server. Each was found by someone watching the management layer rather than by perimeter controls. Cloud One differs in that nothing about the attacker, the timeline or the data has been made public.

<figure>
  <img src="/assets/images/experimental/air-force-cloud-one-breach-control-plane-key-numbers.svg" alt="Four figures that frame the Cloud One breach, from cloud providers to other recent incidents." width="1200" height="675" loading="lazy">
  <figcaption>Cloud One spans four providers and feeds munitions tracking at over 200 sites, and it is one of several recent US government incidents. Data: Reuters, The Defense Post.</figcaption>
</figure>

## Is this part of a wider wave of US government breaches?

Reuters places Cloud One alongside at least six other recently disclosed incidents affecting the US government: two at the FBI, an earlier hack of Pentagon data, a recent leak of DHS personnel information, a breach affecting at least two intelligence agencies and a hack at the Treasury Department. The report also notes rising concern about AI-assisted intrusions against cloud networks.

That context is not evidence that the incidents are linked, and Reuters does not suggest they are. Readers following AI-driven attacks on cloud infrastructure can compare this case with the [Kubernetes AI agent attacks on Amazon EKS](/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks/) and the [NotC2 command channel built from AWS services](/experimental/notc2-aws-bedrock-c2-detection/), but no source connects either to Cloud One.

### The 2023 claim that has aged badly

Reuters recalls a 2023 FedScoop commentary in which Cloud One leadership claimed a 100% success rate against a very large number of intrusion attempts. Blocking attempts at the edge says little about what happens once a flaw in management software is found. A record measured in blocked attempts is a record of the front door, not the control plane.

## What is still unknown about the Cloud One breach?

Almost everything a defender would want to know:

- **Who**: no attribution has been published by Reuters, the Air Force, Cyber Command or any security vendor.
- **How**: the vulnerability, the affected product and whether it was in provider, contractor or Air Force software.
- **How long**: when the intruders first got in, as opposed to when they were found.
- **What**: whether data was read or taken, and whether mission systems were touched.
- **Status**: whether the intruders have been removed and when updates and migrations will resume.

All of the operational detail rests on anonymous sources quoted by a single news organisation. It is credible reporting, but it has not been confirmed by any named official, and some details, such as the role of Cyber Command, come from one source.

## The bottom line

According to Reuters, attackers reached the control plane of the US Air Force's flagship cloud platform through a software flaw, and the response froze updates and migrations across it. The attacker, the flaw and the data impact are all unknown. For every other organisation, the lesson is to treat cloud management tooling as the most critical system you run: patch it first, strip standing admin rights and keep its logs out of its own reach.

## Sources

- [Reuters via Military Times: Hackers breach US Air Force flagship Cloud One computing platform](https://www.militarytimes.com/news/your-military/2026/11/27/hackers-breach-us-air-force-flagship-cloud-one-computing-platform/)
- [The Defense Watch: Hackers breach US Air Force Cloud One platform, Cyber Command assesses damage](https://thedefensewatch.com/cyber-space-defense/us-air-force-cloud-one-cyberattack/)
- [The CyberSec Guru: Air Force Cloud One breach and the control plane](https://thecybersecguru.com/news/air-force-cloud-one-breach-control-plane/)
- [The Defense Post: Leidos to modernize US Air Force Cloud One platform](https://thedefensepost.com/2026/03/13/leidos-us-air-force-cloud/)
- [TechTarget: Cyber Safety Review Board slams Microsoft security failures](https://www.techtarget.com/cybersecurity/news/366577765/Cyber-Safety-Review-Board-slams-Microsoft-security-failures)
- [TechCrunch: US Treasury says China stole documents in major cyberattack](https://techcrunch.com/2024/12/30/us-treasury-says-china-stole-documents-in-major-cyberattack)
- [CyberScoop: Treasury workstations hacked via BeyondTrust](https://www.cyberscoop.com/treasury-workstations-hacked-china-beyondtrust-identity-access-management)
- [CISA: Microsoft Expanded Cloud Logs Implementation Playbook](https://www.cisa.gov/resources-tools/resources/microsoft-expanded-cloud-logs-implementation-playbook)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
