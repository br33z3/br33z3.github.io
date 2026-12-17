---
title: "PgBouncer Vulnerabilities: 10 CVEs and the md5 Password"
short_title: "PgBouncer 1.26.2 CVEs"
description: "PgBouncer 1.26.2 fixes 10 vulnerabilities, including CVE-2026-145678, where the password md5 logs in as an expired role. Who is exposed and what to patch."
date: 2026-12-17
order: 477
image: /assets/images/experimental/pgbouncer-vulnerabilities-1-26-2-md5-password.png
image_alt: "Summary card for the PgBouncer vulnerabilities fixed in PgBouncer 1.26.2"
tags: [PgBouncer, PostgreSQL, CVE-2026-145678, CVE-2026-145683, authentication bypass, connection pooling]
tldr:
  - "PgBouncer 1.26.2, released on 15 December 2026, fixes ten vulnerabilities, CVE-2026-145678 through CVE-2026-145687. Four are rated Critical, with scores from 9.1 to 9.9."
  - "CVE-2026-145678 lets an unauthenticated attacker log in with the literal password md5 as any role whose password has expired or is missing, when PgBouncer uses auth_query. The bug dates back to PgBouncer 1.6.0."
  - "CVE-2026-145683 (CVSS 9.9) lets a user with one valid login run SQL as a different user in a different database, but only in transaction or statement pooling mode."
  - "No exploitation or public exploit has been reported. Upgrade to 1.26.2 and restart; several distribution packages were still unpatched on release day."
faq:
  - q: "What is the PgBouncer md5 password vulnerability?"
    a: "It is CVE-2026-145678. When auth_query returned a NULL password for a role, PgBouncer 1.6.0 through 1.26.1 stored the string md5 as that role's password and accepted it at login. Anyone who knew the role name could log in with the password md5."
  - q: "Which PgBouncer versions are vulnerable?"
    a: "Every version before 1.26.2 is affected by at least some of the ten CVEs. The md5 bug covers 1.6.0 through 1.26.1, and the other flaws start at various later versions. PgBouncer 1.26.2 fixes all ten."
  - q: "What is CVE-2026-145683 in PgBouncer?"
    a: "CVE-2026-145683 is a flaw in transaction and statement pooling where PgBouncer could return a server connection to the pool while a client was still sending a packet. The rest of the packet could reach another user's connection, so one valid login could run SQL as another user. It is rated CVSS 9.9."
  - q: "Is PgBouncer session pooling affected?"
    a: "Session pooling, the default mode, is not affected by CVE-2026-145683. It does not protect against the authentication bugs such as CVE-2026-145678, which depend on how PgBouncer looks up passwords, not on the pool mode."
  - q: "Are the PgBouncer 1.26.2 vulnerabilities exploited in the wild?"
    a: "No exploitation has been reported. As of 16 December 2026 none of the ten CVEs was in the CISA Known Exploited Vulnerabilities catalog, and the CVE records list exploitation as none."
  - q: "Is a reload enough after upgrading PgBouncer?"
    a: "No. Ostorlab notes that the new binary only takes effect after a restart. Check the running version on the admin console with SHOW VERSION after restarting."
  - q: "Who found the PgBouncer 1.26.2 vulnerabilities?"
    a: "The CVE records credit Wangda Tan for CVE-2026-145678 and the Anthropic OSS program for CVE-2026-145683. The release notes do not name the reporters of the other eight bugs."
---

If a PostgreSQL role's password had expired, PgBouncer would let anyone log in as that role by typing the three letters `md5` as the password. That bug, CVE-2026-145678, had been in PgBouncer since version 1.6.0, and it is only one of ten fixed in a single release this week.

In short: PgBouncer 1.26.2, the connection pooler release published by the `pgbouncer/pgbouncer` project on 15 December 2026, fixes ten PgBouncer vulnerabilities, CVE-2026-145678 through CVE-2026-145687. The release notes were the first public report, and the PostgreSQL CNA published the CVE records on 16 December. Four flaws are Critical, two allow login without valid credentials, and one lets a single valid user run SQL as someone else. Every PgBouncer before 1.26.2 is affected by at least one of them, and no exploitation has been reported yet.

* TOC
{:toc}

## What is PgBouncer and why do these bugs matter?

PgBouncer is a lightweight connection pooler for PostgreSQL: it sits between applications and the database and reuses a small number of real database connections for many clients. The open-source project on GitHub, `pgbouncer/pgbouncer`, had 4,483 stars and 628 forks when this article was written.

A pooler is an attractive target because it handles authentication for the database behind it. If PgBouncer accepts a login, the client gets a live PostgreSQL session. A bug in how it checks passwords is a bug in the front door of the database.

The project named the release "Ten for the price of one". A Hacker News post about it reached 284 points and 87 comments within a day, mostly about the `md5` bug.

<figure>
  <img src="/assets/images/experimental/pgbouncer-vulnerabilities-1-26-2-md5-password-key-numbers.svg" alt="Four headline figures: ten CVEs, four rated Critical, top score 9.9, none known exploited." width="1200" height="675" loading="lazy">
  <figcaption>One release closed ten CVEs, four of them Critical, before any exploitation was reported. Data: PgBouncer release notes, PostgreSQL CNA records via Ostorlab.</figcaption>
</figure>

## All ten PgBouncer 1.26.2 CVEs at a glance

The table lists every CVE with its CVSS 3.1 score and affected range. Scores come from the PostgreSQL CNA records as tabulated by Ostorlab; OpenCVE confirms the 9.1 and 9.9 scores for the two headline bugs.

| CVE | What it allows | CVSS 3.1 | Affected versions |
|---|---|---|---|
| CVE-2026-145683 | SQL as another user via pooled connection | 9.9 | before 1.26.2 |
| CVE-2026-145679 | Login as any user without auth_file entry (LDAP HBA) | 9.8 | 1.25.0 to 1.26.1 |
| CVE-2026-145680 | SCRAM login with an empty password | 9.8 | before 1.26.2 |
| CVE-2026-145678 | Login with password md5 as expired or password-less role | 9.1 | 1.6.0 to 1.26.1 |
| CVE-2026-145682 | Queries run with auth_user privileges | 8.8 | before 1.26.2 |
| CVE-2026-145681 | Double free in prepared statements | 8.5 | 1.21.0 to 1.26.1 |
| CVE-2026-145684 | Use-after-free after a database is killed | 8.4 | before 1.26.2 |
| CVE-2026-145686 | Hang or crash via over-long clear-text password | 7.5 | before 1.26.2 |
| CVE-2026-145685 | Stack overflow from a malicious backend nonce | 5.9 | 1.25.2 to 1.26.1 |
| CVE-2026-145687 | Read of freed memory via long user name | 5.9 | 1.23.0 to 1.26.1 |

Sources differ on one range: Ostorlab lists CVE-2026-145685 as 1.25.2 to 1.26.1, while ComputingForGeeks lists all versions before 1.26.2. The release notes call it an incomplete fix for a 1.25.2 bug, which supports the narrower range.

## How does the PgBouncer md5 password bug work?

CVE-2026-145678 is an authentication bypass: PgBouncer treated a placeholder string as if it were a real password. It needs no credentials, only the name of a suitable role.

### The auth_query path

`auth_query` is a PgBouncer setting that lets it fetch a user's password hash from PostgreSQL at login time, instead of keeping every user in a local `auth_file`. It is common in setups where PgBouncer acts as a transparent proxy.

According to the release notes, when that query returned a NULL password, PgBouncer stored the string `md5` as the user's password and then accepted `md5` as valid. With the default `auth_query`, a NULL comes back for roles whose password has expired through `VALID UNTIL`. With any `auth_query`, it comes back for roles that have no password at all.

<figure>
  <img src="/assets/images/experimental/pgbouncer-vulnerabilities-1-26-2-md5-password-md5-login-flow.svg" alt="Four-step flow showing how an expired role password becomes a working md5 login in PgBouncer." width="1200" height="675" loading="lazy">
  <figcaption>An expired or missing password turned into a known one, because a placeholder value was kept as a real secret. Data: PgBouncer 1.26.2 release notes.</figcaption>
</figure>

### Why it undid an earlier fix

The release notes say the bug defeats the fix for CVE-2025-2291. That earlier flaw, fixed in PgBouncer 1.24.1 in April 2025, was about `auth_query` ignoring `VALID UNTIL`, so expired passwords still worked. The fix changed the default query to return NULL for expired passwords. CVE-2026-145678 meant that NULL produced a password anyone could guess.

The flaw affects `plain`, `md5` and `scram-sha-256` authentication. Ostorlab describes the root cause as a sentinel value, a special string used to mean "no real value here", being handled as a plaintext password. Hacker News commenters made the same point: magic strings in security code are a recurring source of bugs.

## How does CVE-2026-145683 let one user act as another?

CVE-2026-145683 is the highest-rated bug at CVSS 9.9, and it needs one valid login. In transaction and statement pooling, PgBouncer hands a server connection to a client only for one transaction or one statement, then returns it to the pool.

The release notes explain that PgBouncer could return a connection to the pool while the client was still forwarding a packet, for example a large `CopyData` message. The rest of the packet then went to whichever connection next used that slot. That could be a connection in another pool, authenticated as a different user, in a different database.

The CVE record's vector, `AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H`, reflects that: network reachable, low privileges needed, and a scope change, meaning the impact crosses into another security boundary. The record credits the Anthropic OSS program for finding it. That fits a wider trend we covered in [AI-found logic bugs in eBPF, macOS and Rust](/experimental/anthropic-logic-bugs-ai-ebpf-macos-rust/).

The default session pooling mode is not affected, and switching to it is the vendor workaround listed in the CVE record.

## What are the other PgBouncer authentication bypasses?

Three more bugs bypass or weaken login. Each depends on a specific configuration, which is why exposure varies so much between deployments.

### CVE-2026-145679: wrong HBA rule for replication

With `auth_type = hba` and an HBA file containing `ldap` rules for normal connections, PgBouncer 1.25.0 through 1.26.1 checked the wrong rule for replication connections. An unauthenticated client could log in as any user with no entry in `auth_file`. HBA (host-based authentication) is the rule file that decides which login method applies to which user and address.

### CVE-2026-145680: empty SCRAM passwords

With `auth_type = scram-sha-256`, PgBouncer accepted an empty password for users whose stored password was empty. The release notes list three cases: users in `auth_file` without a password, users removed from `auth_file` followed by a reload, and password-less entries such as the built-in `pgbouncer` user when `auth_user` is set and `auth_query` finds no row.

### CVE-2026-145682: borrowed auth_user privileges

`auth_user` is the account PgBouncer uses to run `auth_query`. A client that sent the rest of its login early could finish logging in while still attached to that connection, so its queries ran with `auth_user` privileges. This affects `plain`, `trust`, `cert` and `peer` authentication, not `md5`, `scram-sha-256` or `pam`.

## Memory safety and denial of service bugs

The other five CVEs are memory errors and crashes. PgBouncer is single-threaded, so a hang or crash stops service for every client and database behind it.

- **CVE-2026-145681:** an out-of-memory error during a `Parse` message could free prepared statement data twice when `max_prepared_statements` is enabled.
- **CVE-2026-145684:** killing a database with `KILL` or a config reload could leave a waiting client pointing to freed memory.
- **CVE-2026-145685:** a malicious backend sending a long SCRAM nonce could still overflow a stack buffer by up to 45 bytes, because the 1.25.2 fix for CVE-2026-6665 was incomplete.
- **CVE-2026-145686:** an unauthenticated client could hang or crash PgBouncer with an over-long clear-text password; the crash also needs `max_packet_size` raised above its default.
- **CVE-2026-145687:** with `log_connections` on, which is the default, a long user name in the startup message could make PgBouncer read freed memory.

## Who is affected and how do you check exposure?

Anyone running PgBouncer before 1.26.2 is affected by some of these bugs, but the serious ones depend on configuration. Check these four things in order.

1. **Version.** Connect to the admin console and run `SHOW VERSION`. Anything below 1.26.2 needs the update.
2. **auth_query.** If it is set, CVE-2026-145678 and CVE-2026-145682 are in play. Then list roles in PostgreSQL that can log in but have an expired `VALID UNTIL` or no password; those are the roles the md5 bug exposes.
3. **Pool mode.** `pool_mode = transaction` or `statement` exposes CVE-2026-145683. Many large deployments use transaction mode for efficiency.
4. **Authentication type.** `auth_type = hba` with `ldap` rules exposes CVE-2026-145679; `scram-sha-256` with password-less entries exposes CVE-2026-145680.

### Network exposure

PgBouncer is often reachable only from application servers, which limits who can attack it. In the Hacker News thread, one commenter cited roughly 24,000 PgBouncer endpoints visible on Shodan; we could not verify that figure. Even internal-only poolers matter, because the md5 bug turns any foothold on the network into database access.

## Is the fix available in my distribution?

The upstream fix is out, but packages lag. ComputingForGeeks checked package status on 15 December 2026.

| Source | Version seen | Status on 15 Dec |
|---|---|---|
| PGDG yum (RHEL, Rocky, Alma 8, 9, 10) | 1.26.2 | Fixed |
| PGDG apt (Ubuntu 22.04 to 26.04, Debian 12 and 13) | 1.26.2 | Fixed |
| Debian archive | 1.18.0 to 1.26.1 | Not fixed |
| Ubuntu archive | 1.22.0, 1.25.1 | Not fixed |
| EPEL 9 and 10, Fedora 46 | 1.26.1 | Not fixed |
| Alpine edge | 1.26.1 | Not fixed |
| Docker edoburu/pgbouncer | 1.26.1-p1 | Not fixed |
| Docker pgbouncer/pgbouncer | 1.25.2 | Not fixed |

Ostorlab warns that distributions sometimes backport fixes without changing the version string, so read your distribution's advisory rather than relying on the number alone. Container images are easy to forget: a sidecar PgBouncer in Kubernetes is still a PgBouncer.

## How do you detect exploitation attempts?

No source has published indicators of compromise, because no exploitation has been seen. Detection therefore means looking for the conditions and behaviours each bug would leave behind.

### Log sources to review

- **PgBouncer connection logs.** With `log_connections` on, look for successful logins by roles that should not log in: roles with expired passwords, password-less roles, the built-in `pgbouncer` user, or the `auth_user` account from unexpected addresses.
- **PostgreSQL logs.** Enable `log_connections` on the database too, and compare the user each session runs as with the user the application should be using. Queries from an application account against a database it never touches are a red flag for CVE-2026-145683.
- **Process supervision.** Unexpected PgBouncer restarts or crashes may point to the memory bugs. Keep crash logs and core dumps.

### Messages added in 1.26.2

Ostorlab notes that, after upgrading, two log lines are worth alerting on: "client disconnect in the middle of a packet" and "unexpected data from client after query completed". Both relate to the packet-handling path behind CVE-2026-145683.

### ATT&CK mapping

None of the sources map these bugs to MITRE ATT&CK. Our own mapping for hunting purposes: T1190 (Exploit Public-Facing Application) for the unauthenticated bugs, T1078 (Valid Accounts) for logins as expired or password-less roles, and T1499 (Endpoint Denial of Service) for the crash bugs.

<figure>
  <img src="/assets/images/experimental/pgbouncer-vulnerabilities-1-26-2-md5-password-timeline.svg" alt="Timeline from the 2025 CVE-2025-2291 fix to the December 2026 PgBouncer release and disclosure." width="1200" height="675" loading="lazy">
  <figcaption>The md5 bug quietly undid a 2025 fix for expired passwords; the full set became public within one day in December 2026. Data: PgBouncer releases, OpenCVE, Ostorlab, Hacker News.</figcaption>
</figure>

## How to fix the PgBouncer vulnerabilities

The only complete fix is the upgrade. Ostorlab stresses that no single setting closes all ten bugs.

1. **Upgrade to PgBouncer 1.26.2 and restart.** A reload does not load the new binary. Confirm with `SHOW VERSION`.
2. **Fix role hygiene in PostgreSQL.** Remove login rights from roles with expired or missing passwords that no longer need them. This shrinks the md5 bug's target list even after patching.
3. **If you cannot upgrade yet, filter auth_query.** Ostorlab and ComputingForGeeks both suggest a custom `auth_query` that never returns NULL passwords, so expired roles fail to log in.
4. **Switch to session pooling where you can.** `pool_mode = session` closes CVE-2026-145683, at the cost of more database connections.
5. **Remove the riskier configurations temporarily.** Drop `ldap` HBA rules or replication routing (CVE-2026-145679), set `max_prepared_statements = 0` (CVE-2026-145681), and prefer `md5`, `scram-sha-256` or `pam` over `plain`, `trust`, `cert` or `peer` when `auth_query` is used (CVE-2026-145682).
6. **Narrow network access.** Bind `listen_addr` to the interfaces applications use and firewall PgBouncer from everything else.
7. **Rotate credentials if exposure is likely.** If a vulnerable PgBouncer with `auth_query` was reachable from untrusted networks, review recent logins and rotate passwords for affected roles.

## How does this compare with earlier PgBouncer security releases?

This release is unusual for its size. The five previous security releases since April 2025 fixed twelve CVEs between them; 1.26.2 fixed ten at once.

<figure>
  <img src="/assets/images/experimental/pgbouncer-vulnerabilities-1-26-2-md5-password-cves-per-release.svg" alt="Bar chart of CVEs fixed in each PgBouncer security release from 1.24.1 to 1.26.2." width="1200" height="675" loading="lazy">
  <figcaption>PgBouncer 1.26.2 fixed nearly as many CVEs as the five security releases before it combined. Data: PgBouncer GitHub release notes.</figcaption>
</figure>

| Release | Date | CVEs | Worst issue |
|---|---|---|---|
| 1.24.1 | 16 Apr 2025 | 1 | Expired passwords accepted (CVE-2025-2291) |
| 1.25.1 | 3 Dec 2025 | 1 | SQL during authentication via search_path (CVE-2025-12819) |
| 1.25.2 | 8 May 2026 | 4 | Unauthenticated crash via SCRAM packet |
| 1.26.0 | 23 Sep 2026 | 3 | Unauthenticated crash, missing SCRAM nonce |
| 1.26.1 | 14 Oct 2026 | 3 | Login as other SCRAM users (CVE-2026-107350) |
| 1.26.2 | 15 Dec 2026 | 10 | SQL as another user; md5 password login |

The pattern is clear: most of the serious bugs sit in authentication code, especially SCRAM and `auth_query`. Several fixes in 1.26.2 repair earlier fixes. That echoes other infrastructure software this year, such as the database privilege escalations in [four engines exploitable from a read-nothing account](/experimental/database-rce-low-privilege-postgresql-mysql-clickhouse/) and the patch-to-root race in [OpenSSH sshole](/experimental/openssh-sshole-cve-2026-123158-alpine-musl/).

## Open questions

- **Who found the other eight bugs?** The CVE records credit Wangda Tan and the Anthropic OSS program for two of them; the release notes name no one else.
- **How exposed is the internet?** The Shodan figure comes from one forum comment. No scanning firm has published a count yet.
- **Will exploitation follow?** The fixes are public, and CISA's SSVC entry marks the md5 bug as automatable. That combination usually shortens the time before attackers try it.
- **When will distribution packages land?** Debian, Ubuntu, Fedora, EPEL, Alpine and the common Docker images were still unpatched on release day.

## The bottom line

PgBouncer 1.26.2 is not routine maintenance: it closes two ways to log in without valid credentials and one way for a single user to act as another. If your pooler uses `auth_query` or transaction pooling, treat this as an urgent upgrade, restart the service, and clean up expired PostgreSQL roles while you are at it. For a wider view of what is under active attack this month, see our [CISA KEV roundup for December 2026](/experimental/cisa-kev-22-known-exploited-vulnerabilities-december-2026/).

## Sources

- [PgBouncer 1.26.2 release notes on GitHub](https://github.com/pgbouncer/pgbouncer/releases/tag/pgbouncer_1_26_2)
- [PgBouncer changelog](https://www.pgbouncer.org/changelog.html)
- [PgBouncer releases (1.24.1 to 1.26.1)](https://github.com/pgbouncer/pgbouncer/releases)
- [OpenCVE: CVE-2026-145683](https://app.opencve.io/cve/CVE-2026-145683)
- [OpenCVE: CVE-2026-145678](https://app.opencve.io/cve/CVE-2026-145678)
- [Ostorlab: PgBouncer auth bypass and cross-user SQL execution](https://blog.ostorlab.co/pgbouncer-auth-bypass-cross-user-sql-cve-2026-145683.html)
- [ComputingForGeeks: PgBouncer 1.26.2 security update](https://computingforgeeks.com/pgbouncer-security-update-cves/)
- [Hacker News discussion of PgBouncer 1.26.2](https://news.ycombinator.com/item?id=50928992)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
