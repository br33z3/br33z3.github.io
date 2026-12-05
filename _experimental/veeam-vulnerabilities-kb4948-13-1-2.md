---
title: "Veeam Vulnerabilities: 20 New CVEs, No Fix for 13.0.x"
short_title: "Veeam KB4948"
description: "Veeam vulnerabilities: KB4948 added 20 CVEs on 1 December 2026, including a 9.5 no-login admin flaw. Fixed in 13.1.2.57; 13.0.x gets no patch."
date: 2026-12-05
order: 297
image: /assets/images/experimental/veeam-vulnerabilities-kb4948-13-1-2.png
image_alt: "Veeam vulnerabilities in KB4948: 20 new CVEs for Veeam Backup and Replication 13 disclosed in December 2026"
tags: [Veeam vulnerabilities, Veeam Backup and Replication, KB4948, CVE-2026-108144, backup security, ransomware, patch management]
tldr:
  - "On 1 December 2026 Veeam added 20 vulnerabilities to advisory KB4948 for Veeam Backup & Replication 13. All were already fixed in build 13.1.2.57, released on 27 October, five weeks earlier."
  - "The worst, CVE-2026-108144 (CVSS v4 9.5), gives an unauthenticated attacker Backup Administrator rights on a Windows backup server while an Enterprise Manager registration is pending. KB4948 now lists 24 CVEs, seven of them critical."
  - "Veeam will not patch 13.0.x for the new flaws, and version 12.3.2 P4 does not fix CVE-2026-108146. The fixed builds are 13.1.2.57 and 13.2.0.193."
  - "No exploitation has been reported. Earlier Veeam flaws in CISA's KEV catalog were all used by ransomware, so upgrade, then rotate the credentials Veeam stores."
faq:
  - q: "What is Veeam KB4948?"
    a: "KB4948 is Veeam's security advisory titled 'Vulnerabilities Resolved in Veeam Backup & Replication 13.1.2'. It was published on 27 October 2026 with four CVEs and updated on 1 December 2026 with 20 more, for a total of 24."
  - q: "What is CVE-2026-108144?"
    a: "CVE-2026-108144 is a critical Veeam Backup & Replication flaw, scored 9.5 under CVSS v4. According to NVD, the Enterprise Manager certificate update service needs no authentication and trusts a caller-supplied certificate thumbprint, so an attacker can gain Backup Administrator rights while an Enterprise Manager registration is pending."
  - q: "Which Veeam version fixes the KB4948 vulnerabilities?"
    a: "Veeam Backup & Replication 13.1.2 (build 13.1.2.57) is the first version 13 build that fixes all 24 issues. Version 13.2 (build 13.2.0.193), released on 1 December 2026, is also fixed."
  - q: "Will Veeam patch version 13.0.3?"
    a: "No. Veeam says 13.0.3 fixes three of the original October issues, but no security patch will be released for 13.0.x for the flaws added on 1 December. Customers on 13.0.x should move to 13.1.2 or later."
  - q: "Is Veeam Backup & Replication 12 affected?"
    a: "Some flaws affect version 12. Build 12.3.2 P4 (12.3.2.4934) fixes several of them, but not CVE-2026-108146, a high-severity flaw that lets a low-privileged role run commands on managed Linux hosts. Veeam says no version 12 fix will ship for it."
  - q: "Are the new Veeam vulnerabilities being exploited?"
    a: "Veeam did not report active exploitation, and none of the KB4948 CVEs was in CISA's KEV catalog on 4 December 2026. Four older Veeam Backup & Replication flaws are in KEV, and CISA marks all four as used in ransomware campaigns."
  - q: "How do I check my Veeam Backup & Replication version?"
    a: "Open the Veeam console and go to Help, then About. Veeam's update guidance says to update Veeam Backup Enterprise Manager first when the deployment uses it."
  - q: "Why are Veeam backup servers a ransomware target?"
    a: "Backup servers hold the copies organisations use to recover from ransomware, and they store credentials for the systems they protect. An attacker who controls the backup server can destroy recovery points and reuse those credentials."
---

Veeam fixed 20 security flaws in its flagship backup product on 27 October 2026 and told customers about them five weeks later. On 1 December the company expanded advisory KB4948 from four CVEs to 24, and the worst new entry lets an attacker with no login become Backup Administrator under the right conditions.

In short: the new Veeam vulnerabilities affect Veeam Backup & Replication 13.1.1.18 and earlier version 13 builds, are fixed in 13.1.2 (build 13.1.2.57) and 13.2 (build 13.2.0.193), and include CVE-2026-108144 (CVSS v4 9.5), seven critical issues in total, and no patch at all for the 13.0.x branch. The additions were first made public on 1 December 2026 in Veeam's own KB4948 update; NVD published CVE-2026-108144 on 3 December, and Cyber Security News first reported the update on 4 December.

* TOC
{:toc}

## What changed in Veeam KB4948 on 1 December?

KB4948 is Veeam's advisory titled "Vulnerabilities Resolved in Veeam Backup & Replication 13.1.2". Veeam published it on 27 October 2026, the day build 13.1.2.57 shipped, with four CVEs. On 1 December it added a section saying 20 more vulnerabilities "were also addressed" in that same October release.

In other words, administrators who installed 13.1.2 in October were already protected. Administrators who skipped it, or who stayed on 13.0.x because only one critical flaw was listed, were running software with seven critical bugs and did not know it.

<figure>
  <img src="/assets/images/experimental/veeam-vulnerabilities-kb4948-13-1-2-key-numbers.svg" alt="Four figures for Veeam KB4948: 24 CVEs, 20 added on 1 December, 7 critical, top score 9.5" width="1200" height="675" loading="lazy">
  <figcaption>One advisory, one build, and five times as many CVEs as customers were first told about. Data: Veeam KB4948.</figcaption>
</figure>

Veeam Backup & Replication is Veeam's main product for backing up virtual machines, physical servers, cloud workloads and file shares, and for restoring them after an outage or ransomware attack. Version 13 can run on Windows or as the Linux-based Veeam Software Appliance.

### The October list versus the December list

| Disclosed | CVEs | Critical | Fixed in 13.0.3? |
|---|---|---|---|
| 27 October 2026 | 4 | 1 (CVE-2026-108142) | Yes, for the three that affect 13.0 |
| 1 December 2026 | 20 | 6 | No, and Veeam says no patch is coming |
| Total in KB4948 | 24 | 7 | Upgrade to 13.1.2 or later |

Cyber Security News, which first reported the update, also counts 24 flaws and seven critical ones. Veeam did not explain in the advisory why the 20 additions were held back.

## What is CVE-2026-108144, the 9.5 Veeam flaw?

CVE-2026-108144 is the highest-rated flaw in KB4948, a missing-authentication bug (CWE-306) scored 9.5 under CVSS v4.0. Veeam describes it as letting an unauthenticated remote attacker obtain Backup Administrator privileges on a Windows-based backup server while a Veeam Backup Enterprise Manager registration is pending.

NVD's description adds the mechanism. The Enterprise Manager certificate update service can be reached without authentication, and it trusts a certificate thumbprint supplied by the caller instead of computing it from the certificate itself. A thumbprint is a short hash that identifies a certificate; trusting one the caller sends is like accepting a visitor's own description of their ID card.

### The condition that limits it

The catch is the word "pending". Veeam Backup Enterprise Manager is an optional web console that manages several backup servers. When a backup server is being registered with it, there is a window where this attack works. Cyber Security News notes that the advisory does not present this as an open door into every Windows backup server.

That makes the real-world risk depend on how often your team registers servers and how long registrations sit unfinished. It does not make it safe to ignore: a 9.5 that needs no password is still the first thing an attacker would test.

## Which other Veeam vulnerabilities are critical?

Six more KB4948 entries are rated critical. Five of the seven were added on 1 December.

| CVE | CVSS v4 | Attacker needs | Result |
|---|---|---|---|
| CVE-2026-108144 | 9.5 | No login, pending EM registration | Backup Administrator on Windows server |
| CVE-2026-108145 | 9.4 | Backup Operator role | Commands as the Veeam Backup Service |
| CVE-2026-87904 | 9.4 | Backup Operator role | Code execution as SYSTEM |
| CVE-2026-93027 | 9.4 | Backup Viewer or Backup Operator | Root commands on managed Linux hosts via stored SSH credentials |
| CVE-2026-93025 | 9.4 | Backup Viewer role | Recover saved credentials from the configuration database |
| CVE-2026-105479 | 9.3 | An Updater token | Root commands on Linux backup servers and the appliance |
| CVE-2026-108142 | 9.1 | No login | Authorization bypass on the CDP Coordinator Service |

SYSTEM is the most privileged account on Windows; root is its Linux equivalent. Backup Viewer is meant to be a read-only role, and Backup Operator is meant to run and stop jobs, not administer the server.

### Low roles, high impact

The pattern across the list is that Veeam's lower roles reach much further than their names suggest. Five flaws start from Backup Viewer or "any role": besides the two critical ones above, CVE-2026-108557 (8.6) gives code execution on the mount server, and CVE-2026-87905 (8.5) and CVE-2026-93022 (7.1) disclose NTLM hashes of the backup server's machine account. An NTLM hash is a password-derived value that can be cracked offline or relayed to log in elsewhere.

<figure>
  <img src="/assets/images/experimental/veeam-vulnerabilities-kb4948-13-1-2-who-can-exploit.svg" alt="Bar chart grouping the 24 Veeam KB4948 flaws by the access an attacker needs first" width="1200" height="675" loading="lazy">
  <figcaption>Only three flaws need no login, but nine more start from read-only or Backup Operator class roles that many teams hand out freely. Data: Veeam KB4948, grouping by this article.</figcaption>
</figure>

### A fix that was not complete

Veeam says CVE-2026-93027 exists because of an incomplete fix for CVE-2026-21670, an earlier flaw that NVD published on 12 March 2026 and describes as letting a low-privileged user extract saved SSH credentials. The same class of bug has now been fixed twice in one year.

## Who is affected, and how do you check exposure?

Exposure depends on your branch. Veeam lists 13.1.1.18 and all earlier version 13 builds as affected by most of the December additions, and says older 12.x builds are not affected by several of them.

| Branch | Status for the 20 new CVEs | What to do |
|---|---|---|
| 13.1.2.57 or 13.2.0.193 | Fixed | Confirm the build, then rotate secrets |
| 13.1.x before 13.1.2 | Vulnerable | Upgrade to 13.1.2.57 or 13.2 |
| 13.0.x, including 13.0.3 | Vulnerable, no patch planned | Upgrade to 13.1.2 or later |
| 12.3.2 P4 (12.3.2.4934) | Partly fixed; CVE-2026-108146 open | Plan the move to version 13 |
| 12.x before P4 | Several flaws open | Install P4 now, then plan version 13 |

Veeam's release notes in KB4738 list 13.2.0.193 as released on 1 December 2026, the same day as the advisory update, and 13.1.2.57 as released on 27 October.

### Version 12 is not off the hook

For version 12, Cyber Security News reports that 12.3.2 P4 fixes several newly detailed issues, including CVE-2026-87904 and CVE-2026-93025. KB4948 confirms that P4 is the fixed build for 11 of the December entries. It also says that CVE-2026-108146 (8.5), which lets a Backup Operator or Security Administrator run commands on managed Linux hosts with the stored SSH credential, will get no version 12 patch.

### Agents and the appliance

Two flaws sit in agents rather than the server. CVE-2026-93021 and CVE-2026-87906 (both 5.3) let a local member of the `veeam` group on a Linux or Mac machine read and change exported backup data and escalate to root. The fixed agent builds are Veeam Agent for Linux 13.1.2.11 and Veeam Agent for Mac 13.1.2.3.

To check exposure, open the Veeam console and go to Help, then About. Record the build of every backup server, Enterprise Manager instance and appliance, not only the main one.

<figure>
  <img src="/assets/images/experimental/veeam-vulnerabilities-kb4948-13-1-2-timeline.svg" alt="Timeline from the March 2026 SSH credential flaw to the December 2026 KB4948 update and news coverage" width="1200" height="675" loading="lazy">
  <figcaption>The fix existed for five weeks before the flaws it closed were named. Data: Veeam KB4948 and KB4738, NVD.</figcaption>
</figure>

## Why are Veeam vulnerabilities a ransomware priority?

Backup servers are where recovery lives, and they hold the keys to everything they back up. An attacker who controls one can delete or corrupt recovery points before encrypting production, and can reuse the domain, SSH and cloud credentials Veeam stores to move to other systems.

CISA's Known Exploited Vulnerabilities (KEV) catalog, the US government list of flaws confirmed as used in real attacks, shows how often that has happened. Every Veeam Backup & Replication entry in it is marked as used in ransomware campaigns.

| CVE | Type (as CISA names it) | Added to KEV | Ransomware use |
|---|---|---|---|
| CVE-2022-26500 | Remote code execution | 13 Dec 2022 | Known |
| CVE-2022-26501 | Remote code execution | 13 Dec 2022 | Known |
| CVE-2023-27532 | Cloud Connect missing authentication | 22 Aug 2023 | Known |
| CVE-2024-40711 | Deserialization | 17 Oct 2024 | Known |
| KB4948 CVEs | 24 flaws, 7 critical | Not listed on 4 Dec 2026 | None reported |

Cyber Security News adds that attackers previously used a separate Veeam flaw to deploy Frag ransomware, while noting that this does not show the KB4948 flaws have been used. Veeam's own advisory warns that attackers are likely to reverse-engineer published patches to attack unpatched servers.

### The closest recent case

Veeam's other big 2026 problem was in a different product. As covered in [Veeam Service Provider Console CVE-2026-58073](/experimental/veeam-service-provider-console-cve-2026-58073-exploited/), flaws patched in August were exploited months later, and the patch alone did not remove certificates attackers had already taken. The lesson carries over: upgrading closes the hole but does not undo what leaked through it.

## How do you detect exploitation of these Veeam flaws?

Veeam has published no indicators of compromise, and no public exploit was found for this article. Detection therefore has to rest on behaviour that the flaw descriptions make likely. The checks below are this article's suggestions, built from those descriptions.

### On the backup server

- **Role and user changes.** Review who holds Backup Administrator, Backup Operator, Restore Operator and Backup Viewer, and look for accounts added or elevated without a ticket.
- **Enterprise Manager registrations.** List pending or recent Enterprise Manager registrations and any certificate changes around them, since CVE-2026-108144 abuses that window.
- **Child processes.** In Windows process creation logs (Sysmon event 1 or Security event 4688), watch for command shells or PowerShell started by Veeam services outside normal job activity.

### Beyond the backup server

- **Managed Linux hosts.** In `auth.log` or `secure`, look for SSH logins from the backup server outside job windows, especially commands run as root.
- **Machine account use.** Watch for NTLM authentication from the backup server's machine account to hosts it does not normally touch, which could follow a hash disclosure.
- **Stored credentials in use elsewhere.** Check domain, cloud and hypervisor audit logs for the service accounts Veeam stores being used from unusual sources.

No ATT&CK mapping was published by Veeam. As this article's own mapping, the main techniques are T1190 (Exploit Public-Facing Application) for the no-login flaws, T1078 (Valid Accounts) for the role-based ones, T1555 (Credentials from Password Stores) for saved credential recovery, and T1490 (Inhibit System Recovery) for what ransomware crews do once they hold the backup server.

## How do you fix the Veeam vulnerabilities? Priority order

1. **Find every build.** Use Help, About on each backup server, Enterprise Manager and appliance, and list the agents.
2. **Update Enterprise Manager first** where you use it, as Veeam's update guidance says, then move backup servers to 13.1.2.57 or 13.2.0.193.
3. **Leave 13.0.x.** Veeam says it will not patch that branch for the new flaws, so 13.0.3 is not a safe resting place.
4. **Install 12.3.2 P4 on version 12 now**, then schedule the move to version 13, because CVE-2026-108146 stays open on 12.
5. **Finish or cancel pending Enterprise Manager registrations** so the CVE-2026-108144 window is not left open.
6. **Rotate stored credentials** after patching: SSH keys and passwords for managed Linux hosts, Windows service accounts, and the backup server's machine account password.
7. **Cut role sprawl.** Remove Backup Viewer and Backup Operator from people who do not need them, and treat those roles as privileged.
8. **Isolate the backup server.** Keep management interfaces off general user networks and keep at least one immutable or offline copy, so a compromised server cannot erase every recovery point.

<figure>
  <img src="/assets/images/experimental/veeam-vulnerabilities-kb4948-13-1-2-patch-path.svg" alt="Six-step patch order for Veeam Backup and Replication from checking the build to trimming roles" width="1200" height="675" loading="lazy">
  <figcaption>Upgrading is step three of six; the credential and role clean-up is what removes access an attacker may already have. Data: Veeam KB4948 and KB4738.</figcaption>
</figure>

Rotating secrets is the step most teams skip after a patch. The same point came up with [TeamCity CVE-2026-136858 and its build agent secrets](/experimental/teamcity-cve-2026-136858-build-agent-hijack/) and with the [Docker Hub key used in 7.86 seconds](/experimental/docker-hub-secrets-stolen-8-seconds-containerbots/): a fix stops new theft, not theft that already happened.

## Is it as bad as it sounds? Limits and caveats

It is not a confirmed attack wave, and most of the list is not a remote, no-password takeover.

- **No exploitation reported.** Veeam did not report any, and none of the 24 CVEs was in CISA KEV on 4 December 2026.
- **Most flaws need a role.** Only three of 24 work with no login, and the worst of those needs a pending Enterprise Manager registration.
- **No public exploit or root-cause write-up** was found for any December addition.
- **Patched systems were protected for weeks.** Anyone who installed 13.1.2 in October already had every fix.

The other side: roles like Backup Viewer are often given to help desk staff and monitoring tools, phished accounts carry them, and Veeam itself warns that patch diffing follows disclosure. Several of these flaws also hand over credentials for systems outside Veeam.

## What is still unknown?

- **Why the delay.** KB4948 does not explain why 20 CVEs were disclosed five weeks after the fixed build shipped.
- **Discovery credit.** Nineteen of the 20 additions are listed as reported through HackerOne and one as found in internal testing; the researchers are not named.
- **How common the pending state is.** Neither Veeam nor the press says how many deployments leave Enterprise Manager registrations pending.
- **Exposure numbers.** No source gives a count of internet-reachable Veeam servers on affected builds.
- **13.2 coverage of agents.** KB4948 names agent builds for 13.1.2; agent builds shipped with 13.2 were not checked.

## The bottom line

Veeam's KB4948 update turned a four-CVE advisory into a 24-CVE one, with seven critical flaws and a 9.5 that needs no password. If you run Veeam Backup & Replication 13, the only safe builds are 13.1.2.57 and 13.2.0.193; 13.0.x will not be patched. Upgrade, then rotate every credential Veeam stores, because backup servers are exactly where ransomware crews go first.

## Sources

- [KB4948: Vulnerabilities Resolved in Veeam Backup & Replication 13.1.2 (Veeam, published 27 October 2026, updated 1 December 2026)](https://www.veeam.com/kb4948)
- [KB4738: Release Information for Veeam Backup & Replication 13 and Updates (Veeam)](https://www.veeam.com/kb4738)
- [Critical Veeam Backup and Replication Flaws Let Hackers Take Control of Backup Servers (Cyber Security News, 4 December 2026)](https://cybersecuritynews.com/critical-veeam-backup-and-replication-flaws/)
- [NVD: CVE-2026-108144](https://nvd.nist.gov/vuln/detail/CVE-2026-108144) and [CVE-2026-21670](https://nvd.nist.gov/vuln/detail/CVE-2026-21670)
- [CISA Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
