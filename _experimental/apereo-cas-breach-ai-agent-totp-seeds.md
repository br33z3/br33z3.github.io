---
title: "Apereo CAS Breach: AI Agent Stole 9,000 MFA Seeds"
short_title: "Apereo CAS Breach"
description: "Apereo CAS breach explained: CrowdStrike says an LLM-guided operator hit three firms in five days and copied about 9,000 TOTP seeds. Patch to 7.3.8.3 now."
date: 2026-12-08
order: 330
image: /assets/images/experimental/apereo-cas-breach-ai-agent-totp-seeds.png
image_alt: "Apereo CAS breach: an LLM-guided operator stole about 9,000 MFA seeds from single sign-on servers"
tags: [Apereo CAS, AI-assisted attack, CrowdStrike, single sign-on, MFA, TOTP, threat intelligence]
tldr:
  - "CrowdStrike reported on 7 December 2026 that an unnamed operator using a human-guided LLM agent breached Apereo CAS single sign-on servers at three organisations between 4 and 9 October 2026."
  - "The likely way in was an unauthenticated SpEL injection in Apereo CAS 7.3.x that has no CVE. Apereo fixed it in 7.3.8.3 on 8 September 2026, almost a month before the first break-in."
  - "At a multinational insurer the operator copied about 9,000 TOTP seeds plus Kerberos keytabs and SAML, OAuth and JWT signing material in roughly ten minutes of activity."
  - "Patching does not undo the theft. Any exposed CAS 7.3.x server should be treated as compromised until MFA is re-enrolled and every key and password it held is rotated."
faq:
  - q: "What happened in the Apereo CAS breach?"
    a: "CrowdStrike Counter Adversary Operations says an unknown operator, using an LLM agent with human guidance, compromised Apereo CAS single sign-on servers at a US logistics company, a multinational insurer and a US insurer between 4 and 9 October 2026, stealing MFA seeds, signing keys and credentials."
  - q: "Which Apereo CAS versions are vulnerable?"
    a: "Apereo's 8 September 2026 disclosure lists the CAS 7.3.x line as affected. The fix is CAS 7.3.8.3, which Apereo describes as a drop-in replacement. CERT-FR lists 7.3.x versions before 7.3.8.3 as vulnerable."
  - q: "Does the Apereo CAS vulnerability have a CVE?"
    a: "Not as of CrowdStrike's 7 December 2026 report. CrowdStrike says the SpEL injection had no assigned CVE, which made it harder for scanners to flag, and that it asked Apereo to request one."
  - q: "How do we know the attacker used AI?"
    a: "CrowdStrike points to commands issued in sub-second bursts, systematic fallbacks such as seven different tunnelling methods in quick succession, tooling that changed in every case, and live reverse engineering of a custom class. It calls the use of an LLM agent almost certain, with human steering between phases."
  - q: "Which AI model did the Apereo CAS attacker use?"
    a: "Nobody knows. CrowdStrike assesses with moderate confidence that it was a custom or fine-tuned model with capabilities comparable to uncensored open models such as GLM-5.3, based partly on the absence of any refusal text, but it says that absence is not proof."
  - q: "Who was behind the Apereo CAS attacks?"
    a: "CrowdStrike does not attribute the activity to a named group. Turkish-language strings appear in commands, but the working hours fit UTC+7 to UTC+10 or UTC-8 to UTC-6, and the follow-on activity is consistent with an initial access broker."
  - q: "Is upgrading Apereo CAS to 7.3.8.3 enough?"
    a: "No, not if the server was exposed before the upgrade. Upgrading closes the hole but does not invalidate TOTP seeds, signing keys, keytabs, certificates or passwords that may already have been copied, so those need to be rotated and users re-enrolled in MFA."
  - q: "What indicators did CrowdStrike publish?"
    a: "The C2 IP address 84.75.40[.]95 and the SHA256 hash of a container escape binary dropped as /tmp/poc. The report also describes an SSH key with the comment root@blackfyre and a token containing KANAL-TEST-blackfyre."
---

An intruder broke into the single sign-on servers of three companies in five days and, at one of them, copied the secret seeds behind about 9,000 authenticator-app codes in roughly ten minutes. CrowdStrike says most of the commands were written and fired by an AI agent, with a human stepping in only between phases.

The Apereo CAS breach, first reported by CrowdStrike Counter Adversary Operations on 7 December 2026, hit Apereo CAS 7.3.x servers through a likely unauthenticated Spring Expression Language injection that has no CVE and was patched in CAS 7.3.8.3 on 8 September 2026. The victims were a US logistics company, a multinational insurer and a US insurer, attacked on 4, 5 and 9 October. No group has been named.

* TOC
{:toc}

## What is the Apereo CAS breach?

The Apereo CAS breach is a series of three intrusions into Apereo Central Authentication Service, an open-source single sign-on (SSO) server, carried out by one unnamed operator with what CrowdStrike calls LLM assistance. SSO is the system that checks a user's password and MFA once and then vouches for them to every connected application, which makes it one of the most valuable servers in a network.

CrowdStrike's report opens with a summary that captures the arc: three intrusions, five days, each faster and more technically complex than the last. The operator stole credentials and the keys that sign login tokens, then tried to move deeper. CrowdStrike says this pattern fits an initial access broker, a criminal who breaks in and pre-positions access for others such as ransomware crews. The report does not say the access was sold or used.

<figure>
  <img src="/assets/images/experimental/apereo-cas-breach-ai-agent-totp-seeds-key-numbers.svg" alt="Four headline figures from the Apereo CAS intrusions: 9,000 seeds, 3 victims, 6 minutes, 74 minutes." width="1200" height="675" loading="lazy">
  <figcaption>The scale and speed of the campaign in four numbers; the encryption was cracked in under six minutes. Data: CrowdStrike.</figcaption>
</figure>

### What is Apereo CAS?

Apereo CAS is Apache v2 licensed open-source software sponsored by the Apereo Foundation, and CrowdStrike describes it as widely deployed across enterprise environments. In the insurer case, one CAS server held SAML identity provider keys, OAuth and OIDC service registrations and Kerberos keytabs, so a single server effectively held the keys to every application that trusts it.

### Why it matters now

The vulnerability is three months old, but its exploitation was not public until CrowdStrike's report. Because it has no CVE, CrowdStrike says scanners and patch programs had a harder time flagging it, so teams that patch by CVE may still run an affected 7.3.x build.

## Which Apereo CAS versions are affected?

Apereo's disclosure, published on 8 September 2026, lists the 7.3.x line as affected and the fix as version 7.3.8.3. France's CERT-FR repeated this on 10 September in advisory CERTFR-2026-AVI-1150, which lists CAS 7.3.x versions before 7.3.8.3 and rates the risk as remote code execution.

Apereo's advisory is blunt about exposure: you are affected if you simply run CAS. The flaw does not depend on a custom theme, an optional module or any special configuration.

### How the vulnerability works, conceptually

Spring Expression Language (SpEL) is a small scripting language built into the Spring framework for evaluating expressions at runtime. Apereo explains that a crafted theme header sent to the public login page ends up inside a Thymeleaf view name, where it is evaluated as an unrestricted Spring expression. The result is command execution as the CAS service account.

Apereo says the attacker needs no credentials, user interaction, optional modules, writable files or outbound connection.

### An AI-found bug, then an AI-driven attack

Apereo says the issue was reported on 4 September 2026 by anonymous researchers and that the research was almost entirely driven by AI analysis. It was fixed four days later. About four weeks after that, according to CrowdStrike, an operator with an AI agent was using a bug with matching characteristics against real companies.

<figure>
  <img src="/assets/images/experimental/apereo-cas-breach-ai-agent-totp-seeds-timeline.svg" alt="Timeline from the Apereo CAS flaw report in September to CrowdStrike's December report." width="1200" height="675" loading="lazy">
  <figcaption>The patch was available almost four weeks before the first intrusion. Data: Apereo, CrowdStrike.</figcaption>
</figure>

## How did the attacker get in?

CrowdStrike did not see the first exploit in any of the three cases. What it did see is that every command the operator ran was a child process of the CAS Java process, which means the attacker came in through CAS itself.

In one case the operator came back and re-exploited the same server through a SpEL injection in CAS theme resolution. CrowdStrike says its characteristics closely match the 8 September disclosure and that this strongly suggests it was the entry point in all three incidents. That is an inference, not an observed fact, and the report words it that way.

## What happened at each victim?

### Case 1: US logistics company, 4 October

The first attack began at 02:26 UTC against a containerised CAS server running on a minimal Alpine image. The operator opened an encrypted reverse shell using a BusyBox tool already present in the container, pulled down a custom Java toolkit, dumped the LDAP directory with stolen admin credentials, overwrote the passwords of four accounts and generated SSO tickets for six downstream applications.

The operator then tried to escape the container. Between 04:02 and 04:13 UTC it ran a modified public exploit for CVE-2026-52910, a Linux kernel privilege escalation, three times, reading its log file in between. CrowdStrike found no sign it worked. The session lasted about three hours.

### Case 2: multinational insurer, 5 October

The second attack ran from 03:48 to 04:57 UTC on two neighbouring Tomcat servers. Within ten minutes the operator reached its main goal: a bulk dump of about 9,000 TOTP seeds from the Oracle database behind the insurer's MFA. A TOTP seed is the shared secret an authenticator app uses to generate six-digit codes; whoever holds it can generate valid codes forever.

The operator also took Kerberos keytabs, SAML identity provider private keys, OAuth and JWT signing material and JMX credentials. CrowdStrike notes these are exactly the materials needed to forge authentication tokens and bypass MFA on every system that CAS federates.

<figure>
  <img src="/assets/images/experimental/apereo-cas-breach-ai-agent-totp-seeds-attack-chain.svg" alt="Seven-stage attack chain of the Apereo CAS intrusion at a multinational insurer, from entry to cleanup." width="1200" height="675" loading="lazy">
  <figcaption>At the insurer, the MFA database was emptied before persistence was even attempted. Data: CrowdStrike.</figcaption>
</figure>

After a pause the operator planted an SSH key labelled root@blackfyre and tried seven structurally different ways to tunnel out through the corporate HTTP proxy. It left a private key to its own infrastructure on disk, an OPSEC failure in CrowdStrike's words. About 13 minutes later it ran almost 80 cleanup commands, ending by deleting the tomcat account's whole .ssh directory.

### Case 3: US insurer, 9 October

The third attack hit three load-balanced CAS servers between 01:22 and 02:36 UTC, a single 74-minute session. A token in one command reused the blackfyre identifier from Case 2, and Turkish-language strings appeared again, which is how CrowdStrike linked the cases.

Because the load balancer sent each request to a random node, the operator mapped the cluster with 27 id commands and then wrote every command to be fully self-contained. It used no C2 server, dropped no custom binaries and set up no persistence. In that session it decrypted a stored LDAP bind password, pivoted into Active Directory, read a LAPS local admin password, Kerberoasted six service accounts, stole a wildcard TLS certificate with its private key and tried to log in to VMware vCenter.

Kerberoasting is requesting Kerberos service tickets for accounts with service names, then cracking them offline to recover those accounts' passwords. LAPS is Microsoft's tool for giving each machine a unique local administrator password stored in Active Directory.

| | Case 1 | Case 2 | Case 3 |
|---|---|---|---|
| Victim | US logistics company | Multinational insurer | US insurer |
| Date | 4 Oct 2026 | 5 Oct 2026 | 9 Oct 2026 |
| Target | 1 containerised CAS | 2 Tomcat CAS hosts | 3 load-balanced CAS nodes |
| Session | About 3 hours | 69 minutes | 74 minutes |
| C2 server | Yes | Yes | None |
| Persistence | Attempted via kernel exploit | SSH key, later removed | None |
| Main loot | LDAP dump, 4 passwords reset, 6 SSO tickets | About 9,000 TOTP seeds, signing keys, keytabs | LAPS password, 6 Kerberoasted accounts, TLS key |

<figure>
  <img src="/assets/images/experimental/apereo-cas-breach-ai-agent-totp-seeds-session-length.svg" alt="Bar chart comparing the length of the three Apereo CAS intrusion sessions in minutes." width="1200" height="675" loading="lazy">
  <figcaption>Each intrusion was shorter and more focused than the first. Data: CrowdStrike; Case 1 is approximate.</figcaption>
</figure>

## How did the attacker crack a custom encryption class in six minutes?

This is the detail that makes the report stand out. At the US insurer, the CAS configuration files held passwords encrypted with a proprietary class. The operator listed the JAR files inside the CAS web archive, used seven short Python commands in 60 seconds to find the right class, extracted its readable strings, and from those built a JShell script.

JShell is the interactive Java shell that ships with modern JDKs. The script loaded the victim's own encryption class straight from the web archive into memory and called it to decrypt the LDAP bind password, writing nothing to disk. CrowdStrike says the reverse engineering took under six minutes and the reflective decryption about four.

CrowdStrike's key point: the class was custom code with a misspelled name inside a proprietary JAR, so the final payload could only have been crafted and tested live on the victim's server. General training data about CAS would not have been enough.

## How do we know an AI agent was involved?

CrowdStrike says the operator almost certainly relied on an LLM-enabled agent framework to generate and run most commands. The evidence it lists:

- **Speed and rhythm.** Commands came in tight sub-second clusters, separated by longer gaps, which CrowdStrike describes as a staccato rhythm.
- **Systematic fallback.** The seven tunnelling methods in quick succession look like an agent exhausting options against a goal, not a human improvising.
- **Bespoke tooling every time.** Status tokens, C2 ports, shells and exfiltration methods differed in each case.
- **Learning across cases.** Each intrusion was more refined, which CrowdStrike reads as a harness that carries lessons from one attack to the next.

A human was still present. The longest pauses ran 8 to 21 minutes and were followed by complete changes of objective. In Case 1 the operator typed clear before major phases, a sign someone was watching a live terminal. If you want the broader picture of how these timing signals are used, our guide to [detecting AI agent attacks from command timing](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers the same idea with other vendors' data.

### Which model was it?

CrowdStrike assesses with moderate confidence that the operator used a custom or fine-tuned model with cyber skills comparable to uncensored open models, naming GLM-5.3 from Zhipu AI and an uncensored MiMo variant as examples. The reasons are the error-free CAS, Spring and Oracle commands and the absence of any refusal text. CrowdStrike itself notes that a missing refusal does not prove a frontier model was not used.

## Who was behind it?

Nobody has named a group. Turkish-language artifacts suggest a Turkish-speaking operator, but CrowdStrike says the activity fell in a time zone between UTC+7 and UTC+10, or possibly UTC-8 to UTC-6, and on Monday, Friday and Sunday outside Turkish business hours. Treat both clues as weak.

CrowdStrike adds that when an agent builds new tooling for each target, attribution by reused tools largely stops working.

## Who is affected and how do you check your exposure?

Anyone running Apereo CAS 7.3.x older than 7.3.8.3 with the login page reachable by an attacker is exposed. To check:

1. Look at the `cas.version` property in the `gradle.properties` file of your CAS overlay, which Apereo names as the place to set the version.
2. If you ran an affected build at any point after early September, assume exposure and move to the detection steps below, even if you have since upgraded.
3. List every system that trusts CAS: SAML service providers, OAuth and OIDC clients, apps using CAS tickets and the LDAP or AD directories CAS reads.

## How to detect an Apereo CAS compromise

CrowdStrike notes that living-off-the-land activity made signature and IOC detection largely ineffective, so behaviour comes first.

### Behaviours to hunt

- **Child processes of the CAS Java or Tomcat process.** Shells, `python3`, `jshell`, `jar`, `unzip`, `nc`, `openssl s_client` or BusyBox `ssl_client` spawned by CAS are the strongest signal. CrowdStrike lists this as a core recommendation.
- **Unusual theme header values** reaching the login endpoint in web server, proxy or load balancer logs.
- **Changes to authorized_keys** for root and the CAS service account, including deleted `.ssh` directories.
- **Bulk queries to the MFA database**, unexpected password resets, and SSO tickets issued without matching user logins.
- **Kerberos service ticket bursts** for several service accounts from a CAS host, and LAPS attribute reads from an account that has never read them.
- **Outbound connections from CAS hosts** to unusual ports, including SSH over 443 through the corporate proxy.

### Published indicators

CrowdStrike published two indicators: the C2 IP address 84.75.40[.]95, seen on ports 8443 and 8444 in Case 1 and as the SSH tunnel target in Case 2, and the SHA256 hash of the escape binary written to `/tmp/poc` (`a69d65015a03d12c92875baf311ff000f7937089aeda55165d17fc1208dacc6b`). Also search for `/tmp/poc.log`, the SSH key comment `root@blackfyre` and the string `KANAL-TEST-blackfyre`. CrowdStrike does not publish ATT&CK IDs; the behaviours above map to well-known techniques such as exploitation of a public-facing application, SSH authorized keys persistence and Kerberoasting.

## What should defenders do?

In priority order:

1. **Upgrade to Apereo CAS 7.3.8.3 or later today.** Apereo says it is a drop-in replacement for most deployments.
2. **Hunt before you rotate.** Search logs back to early September for the behaviours and indicators above, so you know the scope.
3. **If exposure is possible, re-enrol MFA.** Stolen TOTP seeds stay valid until users get new ones.
4. **Rotate every secret CAS held:** SAML and OAuth or JWT signing keys, Kerberos keytabs, LDAP bind and service account passwords, and TLS certificates with new private keys.
5. **Restrict egress from CAS hosts** to an allowlist, as CrowdStrike recommends.
6. **Shrink the runtime.** Run CAS in minimal containers and remove or restrict interpreters such as JShell and Python where they are not needed.
7. **Track advisories, not just CVEs.** Subscribe to Apereo's disclosure feed; this flaw shows that an identity provider patch without a CVE can still be critical.

## What is still unknown?

- **The initial exploit.** CrowdStrike never saw it directly; the SpEL link is a strong inference.
- **The CVE.** As of 7 December there was none, and Apereo had not publicly commented on CrowdStrike's findings according to BreachNews.
- **The model and the harness.** The model attribution is moderate confidence and based on comparison, not recovered artefacts.
- **What happened next.** The report does not say whether the stolen seeds and keys were sold or used, or whether other CAS users were hit.
- **Victim names.** None of the three organisations has been identified.

## How this compares with other AI-assisted intrusions

This is one of several AI-assisted intrusions reported this autumn, such as the [Interac breach that its owner called AI-assisted](/experimental/interac-data-breach-ai-assisted-reporting-tools/) and the [UAT-10147 operation that Cisco Talos tied to AI-built attack files](/experimental/uat-10147-ai-attack-chain-talos/). What sets the Apereo CAS case apart is the level of detail: minute-by-minute timelines for three victims, live reverse engineering of custom code and a clear target choice. The attacker went for the identity provider, where one server holds the keys to everything else.

## The bottom line

An unpatched SSO server is no longer a slow-burn risk: CrowdStrike watched an AI-guided operator turn one into 9,000 MFA seeds in about ten minutes. If you run Apereo CAS 7.3.x, upgrade to 7.3.8.3, hunt for child processes of CAS, and if there is any doubt, re-enrol MFA and rotate every key the server held.

## Sources

- CrowdStrike, [LLM-Assisted Campaign Against Apereo CAS Demonstrates Iterative AI Capabilities](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/), 7 December 2026
- Apereo Community Blog, [CAS Vulnerability Disclosure](https://apereo.github.io/2026/09/08/vuln/), 8 September 2026
- CERT-FR, [CERTFR-2026-AVI-1150: Vulnérabilité dans Apereo CAS](https://cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1150/), 10 September 2026
- HOL, [An AI-guided intruder broke into three companies' login systems](https://hol.org/blog/apereo-cas-spel-intrusions), 7 December 2026
- BreachNews, [AI-Assisted Hacker Breaches Apereo CAS SSO Servers, Steals MFA Secrets](https://breachnews.com/cyber-attacks/apereo-cas-ai-assisted-sso-intrusions/), 7 December 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
