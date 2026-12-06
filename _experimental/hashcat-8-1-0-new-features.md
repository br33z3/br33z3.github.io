---
title: "Hashcat 8.1.0: 59 New Hash-Modes, scrypt 3x Faster"
short_title: "Hashcat 8.1.0"
description: "Hashcat 8.1.0 adds 59 hash-modes, PRINCE built in, 128-bit keyspaces and Kerberos cracking up to 3.2x faster, plus 4 security fixes. What changed, what to do."
date: 2026-12-06
order: 311
image: /assets/images/experimental/hashcat-8-1-0-new-features.png
image_alt: "Hashcat 8.1.0 release: 59 new hash-modes, faster scrypt and Kerberos cracking, four security fixes"
tags: [hashcat 8.1.0, hashcat, password cracking, Kerberoasting, red team tools, password security, hashcat brain]
tldr:
  - "Hashcat 8.1.0 (hashcat/hashcat on GitHub, maintained by Jens 'atom' Steube) was released on 30 November 2026, one month after the record-sized 8.0.0."
  - "It adds 59 hash-modes (21 of them crypto wallets), 27 hash extraction tools, PRINCE as attack-mode 10, token masks for non-Latin passwords as attack-mode 13 and 128-bit keyspaces."
  - "Cracking got faster where defenders feel it: scrypt up to 3.2x, Kerberos 5 RC4 tickets with rules 2.1x to 3.2x on an RTX 4090, and salted lists now crack earlier."
  - "Four security fixes ship with it, the most important an unauthenticated denial of service against any reachable Brain server, present since v5.0.0. Upgrade, and keep the Brain off untrusted networks."
faq:
  - q: "When was hashcat 8.1.0 released?"
    a: "Hashcat 8.1.0 was published on GitHub on 30 November 2026, and hashcat.net lists the same date. It came about five weeks after hashcat 8.0.0, which was released on 25 October 2026."
  - q: "What is new in hashcat 8.1.0?"
    a: "The headline changes are a new salt order that cracks salted lists earlier, a contains setting for PCFG attacks, a cooperative scrypt kernel that is 2.3 to 3.2 times as fast, 128-bit keyspaces, and a token mask attack (-a 13) for non-Latin characters. PRINCE is now built in as attack-mode 10, and 59 hash-modes were added."
  - q: "What is attack-mode 10 in hashcat?"
    a: "In hashcat 8.1.0, attack-mode 10 is PRINCE, which builds candidates by chaining words from one wordlist, such as sun and flower into sunflower. It used to need the separate princeprocessor tool and a pipe; now pause, restore, skip, limit and distributed runs work like any other attack."
  - q: "What is attack-mode 13 in hashcat?"
    a: "Attack-mode 13 is the new token mask attack. Its custom charsets hold whole tokens instead of single bytes, so one mask position can be a Cyrillic letter, an emoji or a syllable. Hashcat 8.1.0 ships 20 ready-made token files."
  - q: "Does hashcat 8.1.0 fix security vulnerabilities?"
    a: "Yes, four. The most serious lets unauthenticated connections fill every client slot of a Brain server (GHSA-5m5h-qwcf-5qg7, rated high, CVSS 7.5). The others cover an out-of-bounds device write from crafted RACF hash files, restore-file quoting that could break in fish and PowerShell, and stack memory written to the debug file."
  - q: "Do I need to rebuild plugins for hashcat 8.1.0?"
    a: "Yes. The module, feed and bridge interfaces moved from version 800 to 810 and the core library was renamed to libhashcat.so.8.1, libhashcat.8.1.dylib and hashcat-8.1.dll, so anything built for 8.0.0 must be rebuilt. The release notes say a rebuild is usually enough."
  - q: "Can I mix hashcat 8.0.0 and 8.1.0 in a distributed run?"
    a: "No. Some attacks now produce candidates in a different order, so the same skip and limit values point at different candidates. The release notes say to run the same version on every machine, and Brain clients of the two versions no longer share reservations for several modes."
  - q: "Why should defenders care about a hashcat release?"
    a: "Because it changes how long weak passwords survive once hashes are stolen. Faster Kerberos 5 RC4 cracking shortens the life of weak service account passwords exposed by Kerberoasting, and new wallet, PuTTY key and container modes widen what a stolen file can reveal."
---

Hashcat just got faster at the exact hashes attackers pull out of Windows domains. Hashcat 8.1.0, released on 30 November 2026, cracks Kerberos 5 RC4 service tickets 2.1 to 3.2 times as fast with rules on an RTX 4090, and finds passwords in large salted lists sooner than any earlier version.

Hashcat is the open source (MIT) GPU password cracker maintained at hashcat/hashcat on GitHub by Jens 'atom' Steube and Gabriele 'matrix' Gristina. Version 8.1.0 is a feature release that arrived one month after the record-sized 8.0.0: it adds 59 hash-modes, two new attack-modes, 128-bit keyspaces and four security fixes. The release was first published on the project's GitHub page on 30 November 2026, and Homebrew shipped it the same day.

* TOC
{:toc}

## What is hashcat 8.1.0?

Hashcat 8.1.0 is the current stable version of hashcat, a tool that recovers passwords from their hashes by trying candidates at GPU speed. The project describes itself on hashcat.net as the world's fastest password cracker and runs on Linux, Windows and macOS through CUDA, HIP, Metal and OpenCL.

A hash-mode is hashcat's number for one hash or file format, such as 1000 for NTLM or 13100 for Kerberos 5 TGS-REP tickets. An attack-mode is the way candidates are generated, such as a wordlist (-a 0) or a brute-force mask (-a 3).

<figure>
  <img src="/assets/images/experimental/hashcat-8-1-0-new-features-key-numbers.svg" alt="Four headline figures for hashcat 8.1.0: 59 hash-modes, 166 bug fixes, 27 tools, 4 security fixes." width="1200" height="675" loading="lazy">
  <figcaption>A one-month release that still added 59 formats and fixed 166 bugs. Data: hashcat v8.1.0 release notes.</figcaption>
</figure>

### Hashcat 8.1.0 at a glance

| Item | Detail |
|---|---|
| Repository | hashcat/hashcat (27,475 stars, 3,652 forks on 6 December 2026) |
| Version | v8.1.0, published 30 November 2026 |
| Previous version | v8.0.0, 25 October 2026 |
| Licence | MIT |
| Major features | 5, plus two new attack-modes (10 and 13) |
| New hash-modes | 59, of which 21 are cryptocurrency wallets and keystores |
| Bug fixes | 166, including 4 security fixes |
| Code churn | 2,178 files changed, 150,246 lines added, 92,178 deleted |
| Contributors | 22, of whom 13 are first-time contributors |

## Why does this release matter now?

Hashcat 8.0.0 was the largest release in the project's history, with 146 new hash-modes and features such as PCFG attacks and hash recipes. Version 8.1.0 is the follow-up that makes those features practical at scale. The release notes say it delivers two of the three plans announced with 8.0.0: a new salt order and a module system where each module only sets the hooks it implements.

For defenders the timing matters because most real cracking jobs start from stolen data: a dumped NTDS file, a batch of Kerberos tickets, a leaked database of salted hashes or a stolen password manager vault. Every speedup in hashcat shortens the time a weak password stays secret after such a theft. We covered what happens when encrypted vaults leak in [the pCloud Pass breach update](/experimental/pcloud-pass-breach-update-encrypted-vaults/).

<figure>
  <img src="/assets/images/experimental/hashcat-8-1-0-new-features-release-timeline.svg" alt="Timeline of hashcat releases from 7.1.2 in August 2025 to 8.1.0 on 30 November 2026." width="1200" height="675" loading="lazy">
  <figcaption>Two major releases in five weeks after more than a year without one. Data: GitHub releases, Homebrew.</figcaption>
</figure>

## What are the five major features in hashcat 8.1.0?

The release notes name five headline features. Each one changes how fast or how widely hashcat can search.

### 1. Earlier cracks on salted hash lists

A salt is a random value stored with each hash so that identical passwords produce different hashes. Large leaked lists today mostly hold salted hashes, usually one per salt.

Until now, hashcat tested a whole chunk of candidates against one salt before moving to the next. Version 8.1.0 prepares each part of a chunk once and tests it against every uncracked salt before preparing the next part. The total work to exhaust a keyspace stays the same, but strong candidates reach every salt sooner, which matters for every run that is stopped early.

<figure>
  <img src="/assets/images/experimental/hashcat-8-1-0-new-features-salt-order.svg" alt="Four-step flow showing how hashcat 8.1.0 tests each candidate part against every uncracked salt." width="1200" height="675" loading="lazy">
  <figcaption>The same total work, reordered so good guesses hit every salt first. Data: hashcat v8.1.0 release notes.</figcaption>
</figure>

The change also saves work for slow hashes. On an RTX 4090, mode 2811 with 100,000 salts against 10 million candidates finished in 32 seconds instead of 46, and mode 5500 with 1,000 challenges ran 9 to 330 times as fast, according to the project.

### 2. Known password fragments in PCFG attacks

PCFG (probabilistic context-free grammar) attacks generate the most likely passwords first from a grammar trained on real passwords. Version 8.1.0 adds a `contains` setting that keeps only candidates holding fragments you already know, such as a year or a name, wherever they appear. PCFG also gained keyboard-walk rulesets for 10 layouts, including Russian, Arabic, Greek, Hebrew, Thai and Vietnamese.

### 3. Faster scrypt on GPUs

scrypt is a memory-hard key derivation function, designed to be expensive on GPUs. Under CUDA, HIP and NVIDIA's OpenCL, four GPU work items now share one scrypt candidate and keep its state in registers. Mode 8900 runs 2.3 to 3.2 times as fast on an RTX 4090 and an RX 7900 XTX at all but the lowest cost setting, and the same kernel serves Ethereum, MultiBit, Exodus and Bisq wallet modes.

### 4. Support for 128-bit keyspaces

A keyspace is the total number of candidates an attack will try. Hashcat stored keyspace positions in 64 bits, so a mask like ?a^10 was refused. On 64-bit hosts, 8.1.0 uses 128 bits, allows masks up to ?a^19, and lets `--skip` and `--limit` reach every candidate.

### 5. Token masks, attack-mode 13

A normal mask position holds one byte, so a Cyrillic letter or an emoji does not fit. The token mask attack fills a position with a whole token from a file. It ships with 20 token files covering emoji, Cyrillic, Greek, Hebrew, Arabic, the two Japanese kana scripts and accented Latin letters.

## What else changed: PRINCE, rules and status

PRINCE builds candidates by chaining words from one wordlist, so `my`, `cat` and `2019` become `mycat2019`. It used to run as the separate princeprocessor tool piped into hashcat. It is now built in as attack-mode 10, so pausing, restoring and distributed runs work like any other attack.

Other additions:

- Two rule functions: `AN"STR"` from John the Ripper inserts a string at a position, and `NnXY` replaces the nth occurrence of a character.
- The status screen projects recoveries for the next minute, hour and day, and a new Recovered.Limit line estimates how many hashes the attack would crack if left running.
- `--profile-dir` chooses where the potfile and sessions live, and a new session no longer overwrites an older restore file with the same name.
- Mode 17240, PKZIP (Streaming), takes the ZIP archive itself and supports members larger than 320 KB.

## Which hash-modes were added?

Version 8.1.0 adds 59 hash-modes and 27 extraction tools that turn original files into hash lines. The release notes group them into four families.

| Family | Examples from the release notes |
|---|---|
| Wallets and keystores (21) | Monero, MetaMask, Phantom, Brave, Sparrow, TronLink, BIP38 private keys |
| Disks, containers, password managers | gocryptfs, EncFS, LUKS v1 with Blowfish, BestCrypt, Android FDE, Apple DMG, Dashlane legacy, PuTTY PPK v2 and v3 |
| Network and authentication | IKE-PSK SHA256, more Kerberos 5 etype 1, 3 and 23 formats, Oracle o5logon, OSDP Secure Channel |
| Raw hashes and checksums | xxHash64, xxHash32, Tiger-192,4, Jenkins lookup8 |

Several existing modes were widened too. The KeePass modes now accept the 64 bytes a Windows user account adds to a database key, WPA modes 22000 and 22001 crack 802.11r FT handshakes of key version 2, and the Kerberos modes accept an extra input layout.

## How much faster is hashcat 8.1.0?

The project published per-mode benchmarks against 8.0.0. These are the developers' own measurements on their own hardware, not independent tests, and results depend on device, driver and workload.

<figure>
  <img src="/assets/images/experimental/hashcat-8-1-0-new-features-speedups.svg" alt="Bar chart of hashcat 8.1.0 best-case speedups, led by scrypt and Kerberos RC4 at 3.2 times." width="1200" height="675" loading="lazy">
  <figcaption>The biggest gains land on scrypt and Kerberos RC4 tickets. Data: hashcat v8.1.0 release notes (vendor benchmarks).</figcaption>
</figure>

The Kerberos number is the one that matters most inside enterprises. Modes 7500, 13100 and 18200 cover Kerberos 5 etype 23 (RC4) pre-auth, TGS-REP and AS-REP hashes. With rules on an RTX 4090 they run 2.1 to 3.2 times as fast, because passwords of up to 27 ASCII characters now need only one MD4 block. Elsewhere, 7-Zip archives sharing one cost setting took 7.2 seconds instead of 331, and PCFG against bcrypt now starts in 13 seconds instead of over 11 minutes.

## What security flaws does hashcat 8.1.0 fix?

Four. The project published a GitHub security advisory for each on 30 November 2026.

| Advisory | Issue | Severity | Affected since |
|---|---|---|---|
| GHSA-5m5h-qwcf-5qg7 | Unauthenticated connections fill every Brain server client slot | High (7.5) | v5.0.0 |
| GHSA-26fr-2x73-c3wr | Crafted restore file breaks command-line quoting in fish and PowerShell | High (7.0) | v8.0.0 |
| GHSA-5cr3-74xg-j8jc | Crafted RACF hash file writes outside a device buffer (modes 14200, 37500) | Medium (6.1) | v7.0.0 / v8.0.0 |
| GHSA-5jmc-75x6-p4g2 | A rule line of only spaces writes stack memory into the debug file | Low (3.6) | v3.5.0 |

### The Brain server denial of service

The hashcat Brain is an optional server that remembers which candidates were already tried against a hash list, so a team or a series of sessions does not repeat work. Despite the name, no machine learning is involved. According to the advisory, any host that can reach the Brain port could hold all 255 client slots open without sending the password, locking out legitimate clients. The fix closes a connection that has not finished the handshake within 10 seconds.

The Brain is off by default. The advisory's workarounds are to leave it off, bind it to loopback, or restrict the port to trusted hosts.

### The restore-file quoting bypass

Hashcat 8.0.0 stopped `--restore` from running the command stored in a restore file (CVE-2026-68766) and instead prints it for the user to paste. The advisory shows that this printed line could still break its quoting when pasted into fish or PowerShell, so a restore file from someone else could run a command as the user. The fix changes how backslashes are written and refuses to print a pasteable line on Windows when it holds `$` or a backtick. The advice is simple: never resume sessions from restore files you did not create.

## Who is affected and what should you do before upgrading?

Anyone running hashcat for audits, red team work or password recovery should upgrade, and anyone exposing a Brain server should do it first. The release notes flag several breaking changes, mostly for people who build on top of hashcat.

1. **Upgrade every machine together.** Some attacks now produce candidates in a different order, so mixed 8.0.0 and 8.1.0 nodes split by `--skip` and `--limit` will cover the wrong ranges.
2. **Lock down the Brain.** Bind it to loopback or firewall the port, then upgrade. v8.0.0 and v8.1.0 clients no longer share reservations for modes 1000, 5600, 13100, 22000 and the scrypt modes.
3. **Rebuild plugins and wrappers.** Interfaces moved from version 800 to 810, and the library is now libhashcat.so.8.1, libhashcat.8.1.dylib or hashcat-8.1.dll.
4. **Fix your parsers.** Progress counts in `--machine-readable` and `--status-json` can exceed 64 bits.
5. **Rerun some old jobs.** The project lists passwords 8.0.0 missed in SAP CODVN, Kerberos 5 AS-REP and TGS-REP, WPA and Bitwarden modes, and PKZIP on Intel Arc GPUs.
6. **Drop removed options.** `--spin-damp`, `HASHCAT_SALT_INNER` and `COMPUTE` are gone, and mode 40080 moved to a hash recipe under mode 4000.

## How do defenders detect the attacks hashcat speeds up?

You cannot see hashcat running on an attacker's GPU. Password cracking happens offline, which is why MITRE ATT&CK lists it as T1110.002 and focuses detection on what comes before and after: the theft of hashes and the later use of cracked accounts.

### Kerberoasting and AS-REP roasting

Kerberoasting (T1558.003) means requesting service tickets for accounts with service principal names and cracking them offline. AS-REP roasting (T1558.004) targets accounts that do not require Kerberos preauthentication. These are exactly the modes 13100 and 18200 that got faster in 8.1.0.

- Watch Windows event 4769 for RC4 tickets (encryption type 0x17) and for one account requesting an unusual number of service tickets in a short time, as ATT&CK recommends.
- Watch event 4768 with pre-authentication type 0, and enumeration of accounts flagged "Do not require Kerberos preauthentication".
- On endpoints, ATT&CK's detection for T1110.002 looks for cracking tools such as hashcat or John the Ripper running after credential dumping, and for later valid logins from dumped accounts.

For related attack paths, see our explainer on [CVE-2026-85844, a Kerberos relay to SYSTEM](/experimental/cve-2026-85844-kerberos-relay-domain-controller-system/) and [BloodHound 9.10's new AD CS attack paths](/experimental/bloodhound-9-10-adcs-esc11-esc16-attack-paths/).

## How do you protect passwords against hashcat 8.1.0?

Speedups of two or three times do not break strong passwords; they shrink the margin on weak ones. The ATT&CK mitigation pages give a clear order of work.

1. **Give service accounts long random passwords**, ideally 25 characters or more, or move them to Group Managed Service Accounts.
2. **Turn off RC4 for Kerberos where possible** and use AES, which removes the fast etype 23 path entirely.
3. **Require Kerberos preauthentication** on every account and audit changes to that setting.
4. **Use MFA on external services** so a cracked password alone does not open the door.
5. **Store passwords with slow, salted algorithms** such as scrypt, bcrypt or Argon2, and raise cost settings over time: 8.1.0 shows that even scrypt gets faster.
6. **Treat stolen encrypted files as exposed.** New modes for wallets, PuTTY keys, gocryptfs, BestCrypt and Android FDE mean their protection is only as strong as their passphrase.

## How does 8.1.0 compare with earlier hashcat releases?

| Release | Date | New hash-modes | Bug fixes | Contributors | GitHub downloads (6 Dec 2026) |
|---|---|---|---|---|---|
| v7.1.2 | 23 Aug 2025 | n/a (patch release) | n/a | n/a | 125,097 |
| v8.0.0 | 25 Oct 2026 | 146 | 306 | 63 | 20,500 |
| v8.1.0 | 30 Nov 2026 | 59 | 166 | 22 | 4,441 |

The download counts are for the 7z archive on GitHub only and leave out hashcat.net, Homebrew and distribution packages. Version 8.0.0 changed almost twice as many files, but 8.1.0 is the release that makes its big features, PCFG and hash recipes, usable in long and distributed runs.

## It is not magic: the limits

Every benchmark in this article comes from the hashcat developers, measured on specific cards such as the RTX 4090 and RX 7900 XTX. Your speedup will differ by GPU, driver and attack, and some changes help only in narrow cases; the new salt order, for example, does nothing when `-S` is used.

Faster cracking also does not change the math for long random secrets. A 25-character random service account password or an AES-only Kerberos setup is still out of reach. What changes is the cost of attacking human-chosen passwords and RC4 tickets.

## Open questions

- **Independent benchmarks.** No third-party tests of 8.1.0's speed claims were available at the time of writing.
- **Brain exposure.** Nobody has published how many Brain servers are reachable from the internet, so the real-world reach of GHSA-5m5h-qwcf-5qg7 is unknown.
- **CVE identifiers.** The four advisories had no CVE identifiers in GitHub's data when we checked.
- **The third plan.** The 8.0.0 notes named three plans and 8.1.0 delivers two; the release does not say when the third will land.

## The bottom line

Hashcat 8.1.0 is a refinement release with real teeth: Kerberos RC4 tickets and scrypt hashes now fall two to three times faster, and salted lists give up their weak passwords sooner. Upgrade every node at once and firewall any Brain server. On the defensive side, the answer is unchanged but more urgent: long random service account passwords, AES instead of RC4, and preauthentication everywhere.

## Sources

- [hashcat v8.1.0 release on GitHub (30 November 2026)](https://github.com/hashcat/hashcat/releases/tag/v8.1.0)
- [hashcat v8.1.0 full release notes](https://github.com/hashcat/hashcat/blob/master/docs/releases_notes_v8.1.0.md)
- [hashcat v8.0.0 release on GitHub (25 October 2026)](https://github.com/hashcat/hashcat/releases/tag/v8.0.0)
- [hashcat.net: hashcat download page](https://hashcat.net/hashcat/)
- [hashcat wiki: Brain](https://hashcat.net/wiki/doku.php?id=brain)
- [GHSA-5m5h-qwcf-5qg7: Brain server slot exhaustion](https://github.com/hashcat/hashcat/security/advisories/GHSA-5m5h-qwcf-5qg7)
- [GHSA-26fr-2x73-c3wr: restore command line quoting bypass](https://github.com/hashcat/hashcat/security/advisories/GHSA-26fr-2x73-c3wr)
- [GHSA-5cr3-74xg-j8jc: RACF out-of-bounds device write](https://github.com/hashcat/hashcat/security/advisories/GHSA-5cr3-74xg-j8jc)
- [GHSA-5jmc-75x6-p4g2: debug-mode stack memory disclosure](https://github.com/hashcat/hashcat/security/advisories/GHSA-5jmc-75x6-p4g2)
- [Homebrew: hashcat 8.1.0 pull request](https://github.com/Homebrew/homebrew-core/pull/328758)
- [MajorGeeks: hashcat 8.1.0 download](https://www.majorgeeks.com/files/details/hashcat.html)
- [Wikipedia: Hashcat](https://en.wikipedia.org/wiki/Hashcat)
- [MITRE ATT&CK T1558.003: Kerberoasting](https://attack.mitre.org/techniques/T1558/003/)
- [MITRE ATT&CK T1558.004: AS-REP Roasting](https://attack.mitre.org/techniques/T1558/004/)
- [MITRE ATT&CK T1110.002: Password Cracking](https://attack.mitre.org/techniques/T1110/002/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
