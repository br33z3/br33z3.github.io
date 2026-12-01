---
title: "Synology NAS Ransomware: Which DSM Flaw Is C3RB3R Using?"
short_title: "Synology C3RB3R"
description: "Synology NAS ransomware: C3RB3R is encrypting outdated DSM boxes. Synology and CISA blame a 2024 flaw; Qihoo 360 points to two bugs fixed in September 2026."
date: 2026-12-01
order: 177
image: /assets/images/experimental/synology-nas-ransomware-c3rb3r-dsm-flaw.png
image_alt: "Synology NAS ransomware C3RB3R encrypting files on outdated DSM devices"
tags: [Synology NAS ransomware, C3RB3R, Cerber ransomware, Synology DSM, CVE-2024-10441, CISA KEV, NAS security]
tldr:
  - "Synology warned on 29 October 2026 that attackers are encrypting NAS devices running outdated DSM. Victims report the C3RB3R (Cerber) ransomware, .L0CK3D file extensions and a read-me3.txt ransom note."
  - "Synology and CISA point to CVE-2024-10441, a 9.8 CVSS flaw fixed in late 2024. CISA added it to the KEV catalogue on 18 November with known ransomware use and a three-day federal deadline."
  - "Qihoo 360's analysis says the entry point is two different 9.8 flaws, CVE-2026-13639 and CVE-2026-13684, fixed on 18 September 2026. A box patched only for the 2024 bugs is still exposed to those."
  - "The safe answer covers both: update to the September 2026 DSM builds, take DSM management off the internet, and keep backups the NAS cannot reach."
faq:
  - q: "Is there a Synology NAS ransomware attack right now?"
    a: "Yes. Synology said on 29 October 2026 that threat actors are exploiting old vulnerabilities to encrypt data on NAS devices running outdated DSM versions. BleepingComputer reported a large wave of victim reports starting more than two weeks earlier."
  - q: "What ransomware is attacking Synology NAS devices?"
    a: "Victims and researchers identify it as C3RB3R, a variant of the Cerber family also tracked as CerberImposter. Synology's own statement does not name the ransomware family."
  - q: "Which Synology vulnerability is being exploited?"
    a: "Synology pointed reporters to advisory Synology-SA-24:20, and CISA lists CVE-2024-10441 as exploited by ransomware. Qihoo 360 says the attacks use CVE-2026-13639 and CVE-2026-13684, fixed in September 2026. The sources disagree, so patch both."
  - q: "How do I know if my Synology NAS has been hit by C3RB3R?"
    a: "Encrypted files are renamed with a .L0CK3D extension, and a ransom note called read-me3.txt appears in each affected folder. Mass file renames in the DSM log center are an earlier warning sign."
  - q: "Which DSM version fixes the C3RB3R ransomware flaws?"
    a: "For the September 2026 flaws, Synology lists DSM 7.4-90075, 7.3.2-86009-4, 7.2.2-72806-9 and 7.2.1-69057-12 or later. Those builds are newer than the fixes for the 2024 flaws, so they cover both advisories on those branches."
  - q: "Can I decrypt .L0CK3D files without paying?"
    a: "No source used for this article reports a free decryptor. Qihoo 360 describes per-file ChaCha8 keys protected with RSA-2048, which cannot be broken by brute force. Restore from snapshots or offline backups instead."
  - q: "Should I pay the C3RB3R ransom?"
    a: "Qihoo 360 and other responders advise against paying. The note pushes victims to buy a C3rb3r Decryptor from a dark web portal for what BleepingComputer describes as thousands of dollars, with no guarantee it works."
  - q: "How many Synology NAS devices are exposed to the internet?"
    a: "The Shadowserver Foundation tracks more than 380,000 internet-reachable Synology NAS devices, according to BleepingComputer. That figure does not say how many are unpatched or vulnerable."
---

Synology's warning about this ransomware wave never says which bug the attackers use. Ask the company, and it points to a flaw fixed in late 2024. Ask Qihoo 360, the Chinese security firm that analysed the samples, and it names two different flaws that were fixed in September 2026.

In short: the Synology NAS ransomware campaign is C3RB3R, a Cerber variant that encrypts files on DSM devices that were never updated. Synology and CISA tie it to CVE-2024-10441, while Qihoo 360 ties it to CVE-2026-13639 and CVE-2026-13684. Patching only the 2024 bug may not be enough.

This article explains what C3RB3R is, how the attack works, why the sources disagree, how to check your own NAS, and what to fix first.

* TOC
{:toc}

## What happened with the Synology NAS ransomware attacks?

On 29 October 2026, Synology published a short statement from Taipei. It said threat actors were exploiting a vulnerability patched in December 2024 to break into devices running outdated versions of DSM (DiskStation Manager, the operating system on Synology NAS boxes), with the goal of encrypting data and extorting a ransom.

The statement urged every user on a vulnerable version to update immediately and to turn on automatic updates. It named no CVE, no ransomware family and no indicators.

The details came from victims. BleepingComputer reported on 2 November that a large wave of customers had found their data encrypted, with the first reports appearing on its forum and on Reddit more than two weeks earlier. Files were renamed with a `.L0CK3D` extension, and a ransom note named `read-me3.txt` sat in each affected folder.

### When did it start?

Qihoo 360 published its own warning on the same day as Synology, 29 October. It said its anti-ransomware service had received multiple reports of attacks on Synology NAS devices since the start of October 2026.

<figure>
  <img src="/assets/images/experimental/synology-nas-ransomware-c3rb3r-dsm-flaw-timeline.svg" alt="Timeline from the 2024 Synology DSM advisory to the November 2026 CISA KEV listing" width="1200" height="675" loading="lazy">
  <figcaption>The ransomware wave sits between two Synology advisories, which is why the sources disagree on the entry point. Data: Synology, Qihoo 360, BleepingComputer, CISA.</figcaption>
</figure>

CISA added CVE-2024-10441 to its Known Exploited Vulnerabilities (KEV) catalogue on 18 November 2026. The KEV catalogue is CISA's list of flaws with confirmed exploitation, and US federal agencies must patch entries by a set date. This entry was given a deadline of 21 November, three days later, and is marked as known to be used in ransomware campaigns.

## What is C3RB3R ransomware?

C3RB3R is a member of the Cerber ransomware family, also tracked as CerberImposter. BleepingComputer says it was first seen in December 2021, when it hit internet-facing Confluence and GitLab servers through CVE-2021-26084 and CVE-2021-22205. BleepingComputer also lists CVE-2023-22518, a later Confluence flaw, among its past entry points.

The pattern is consistent: C3RB3R goes after servers that face the internet and have fallen behind on patches. A NAS running a two-year-old DSM build fits that profile exactly.

### What does the ransom note say?

According to BleepingComputer, the note warns that any third-party recovery attempt will destroy the files and claims the only safe route is to buy a "C3rb3r Decryptor". It links to a dark web page with payment instructions and offers to decrypt one file free as proof. BleepingComputer describes the price as thousands of dollars.

Qihoo 360 adds that the note includes a six-digit ID for the infected device, which the operators use to match victims to keys.

## How does the C3RB3R attack work?

Qihoo 360's analysis is the only technical write-up of the Synology samples among the sources used here. It describes a short, simple chain once the attacker has code running on the NAS.

<figure>
  <img src="/assets/images/experimental/synology-nas-ransomware-c3rb3r-dsm-flaw-attack-chain.svg" alt="Six-stage attack chain from exposed DSM interface to C3RB3R ransom demand" width="1200" height="675" loading="lazy">
  <figcaption>C3RB3R needs no lateral movement on a NAS: one unpatched, exposed device is the whole attack surface. Data: Qihoo 360, BleepingComputer.</figcaption>
</figure>

### Step 1: initial access

The attacker reaches the DSM management interface over the internet and exploits an unpatched flaw that allows remote file writes or code execution. Which flaw is the open question covered below.

### Step 2: file discovery

The malware walks the whole file system. Qihoo 360 says it skips 27 system directories so the NAS keeps running, and skips executables, scripts and files it has already encrypted.

### Step 3: encryption

Each file gets its own random 256-bit key and 64-bit nonce and is encrypted with ChaCha8, a fast stream cipher. The per-file key and metadata are then encrypted with an RSA-2048 public key embedded in the sample and appended to the end of the file. This hybrid design means only the holder of the RSA private key can recover the file keys.

Qihoo 360 says the sample carries a list of 187 priority extensions, such as documents and databases, that are encrypted in full. Other files are only partly encrypted, which is faster and still makes them unusable.

### Step 4: extortion

Encrypted files are renamed to `.L0CK3D` and `read-me3.txt` is written into every affected directory.

## Which DSM flaw is C3RB3R exploiting?

This is where the sources split. Nobody has published a full intrusion analysis from a victim device, so each claim rests on different evidence.

### Synology and CISA: the 2024 Pwn2Own bugs

When BleepingComputer asked which bug was involved, a Synology spokesperson pointed to advisory Synology-SA-24:20. That advisory, first published on 5 November 2024, covers three DSM bugs disclosed at Pwn2Own 2024. Credited researchers include Pumpkin Chang and Orange Tsai of DEVCORE, Ryan Emmons and Team Smoking Barrels.

The serious one is CVE-2024-10441, an output encoding flaw in the system plugin daemon rated 9.8 on the CVSS scale (the standard 0 to 10 severity score). It allows remote code execution with no login. The other two are lower: CVE-2024-50629 (5.3) lets an attacker read limited files, and CVE-2024-10445 (4.3) lets an attacker on the adjacent network write limited files through the update mechanism.

CISA's KEV entry names only CVE-2024-10441. Synology itself has not said publicly which of the three is being used.

### Qihoo 360: two flaws from September 2026

Qihoo 360 says the attackers use CVE-2026-13639 and CVE-2026-13684, two remote one-day vulnerabilities (bugs that are already patched but still unpatched on many devices). Both are in Synology-SA-26:13, published on 18 September 2026, which fixed eight DSM bugs in one release.

Synology rates both at 9.8. CVE-2026-13684 is an encoding flaw in the SCGI component, and CVE-2026-13639 is an insufficient-entropy flaw in the login logic. Either can let a remote attacker read or write arbitrary files with no login.

<figure>
  <img src="/assets/images/experimental/synology-nas-ransomware-c3rb3r-dsm-flaw-cvss.svg" alt="Bar chart comparing CVSS scores of five Synology DSM flaws linked to C3RB3R" width="1200" height="675" loading="lazy">
  <figcaption>Three of the candidate flaws score 9.8, and two of them are from the September 2026 advisory, not the 2024 one. Data: Synology-SA-24:20 and SA-26:13.</figcaption>
</figure>

### Why the difference matters

The two advisories need different DSM builds. A device on DSM 7.2.2-72806-1 is fixed for the 2024 bugs but not for the September 2026 ones, which need 7.2.2-72806-9 or later.

| | Synology-SA-24:20 | Synology-SA-26:13 |
|---|---|---|
| Published | 5 November 2024 | 18 September 2026 |
| Key CVEs | CVE-2024-10441 (9.8) | CVE-2026-13684 (9.8), CVE-2026-13639 (9.8) |
| Bug class | Output encoding in system plugin daemon | SCGI encoding flaw, weak login entropy |
| Impact | Unauthenticated code execution | Unauthenticated arbitrary file read and write |
| Linked by | Synology spokesperson, CISA KEV | Qihoo 360 |
| DSM 7.2.2 fix | 7.2.2-72806-1 | 7.2.2-72806-9 |
| DSM 7.2.1 fix | 7.2.1-69057-6 | 7.2.1-69057-12 |
| Other branches | 7.2, 7.1 and 6.2 fixes listed | 7.4 and 7.3 fixes listed |

Both claims can be true at once. Different crews, or the same crew, may use whichever bug a given box is missing. Until Synology says more, treat both advisories as live.

## Who is affected?

Anyone running a Synology NAS on a DSM build older than the fixes above, with the management interface reachable from the internet, is in scope. Home users, small offices and small businesses are the most likely victims, because these boxes are often set up once and left alone.

The Shadowserver Foundation tracks more than 380,000 Synology NAS devices reachable online, according to BleepingComputer. That count includes patched devices and honeypots, so it is an upper bound on exposure, not a victim count. No source gives a number of encrypted devices.

<figure>
  <img src="/assets/images/experimental/synology-nas-ransomware-c3rb3r-dsm-flaw-stats.svg" alt="Key figures for the Synology NAS ransomware campaign including exposed devices and CVSS score" width="1200" height="675" loading="lazy">
  <figcaption>The 2024 fix had been out for almost two years before the ransomware warning, and hundreds of thousands of boxes are still reachable. Data: Shadowserver via BleepingComputer, CISA, Synology.</figcaption>
</figure>

### How to check your exposure

1. In DSM, open Control Panel, then Update and Restore, and note the exact build number.
2. Compare it with both rows of the table above. Being past the 2024 fix is not enough on 7.2.1 and 7.2.2.
3. Check your router for port forwards to the NAS, usually ports 5000 and 5001 unless you changed them, and check whether QuickConnect or a reverse proxy publishes the login page.
4. If you run DSM 7.1, 7.2 or 6.2, note that SA-26:13 lists no fix for those branches. Plan an upgrade to a supported branch.

## How do you detect a C3RB3R attack?

The sources publish few indicators. Qihoo 360 lists one MD5 hash for the sample, `a1375e0f82ae86df528876c049b5a23c`. See its report for context. No IP addresses or domains are public in the sources used here.

### Behaviours to watch for

- **Mass file renames to `.L0CK3D`** in the DSM log center or in file-change monitoring. This is the loudest signal, but it comes late.
- **`read-me3.txt` files** appearing in many shared folders at once.
- **Unusual logins or web requests** to the DSM interface from unfamiliar IP addresses, especially just before the renames. Qihoo 360 recommends reviewing the log center for abnormal logins and mass changes.
- **New or modified files in system areas** written through the web interface, which is what the file-write bugs allow.
- **Snapshots deleted or changed**, if you use Btrfs snapshots. No source says C3RB3R does this, but it is the next thing a ransomware operator would try.

### ATT&CK mapping

None of the sources publishes a MITRE ATT&CK mapping. Based on the behaviour described, the closest techniques are T1190 (Exploit Public-Facing Application), T1083 (File and Directory Discovery) and T1486 (Data Encrypted for Impact). This mapping is ours, not the vendors'.

### If you are already hit

Disconnect the NAS from the network, but do not wipe it. Keep the ransom note and logs for investigation, as Red Tiger Security, citing HKCERT, advises. BreachNews recommends contacting Synology support. Do not run unknown "decryptors" from forums.

## How do you protect a Synology NAS from ransomware?

In priority order:

1. **Update DSM to the September 2026 builds.** On 7.4 that is 7.4-90075, on 7.3 it is 7.3.2-86009-4, on 7.2.2 it is 7.2.2-72806-9 and on 7.2.1 it is 7.2.1-69057-12, or later. Synology says there is no workaround for either advisory.
2. **Take DSM management off the internet.** Remove port forwards and use a VPN or Synology's relay service for remote access. Qihoo 360, BreachNews and BleepingComputer all give this advice.
3. **Turn on automatic updates,** as Synology recommends, so the next fix does not wait two years.
4. **Keep a backup the NAS cannot reach.** RAID is not a backup, and TechRadar notes built-in backups may not survive ransomware. Use an offline or immutable copy.
5. **Enable snapshots with tamper protection** on shared folders, as Qihoo 360 recommends.
6. **Harden accounts.** Disable the default admin account, use strong passwords, enable two-factor authentication and auto block for repeated failed logins.
7. **Close what you do not use.** Remove old share links and unused packages, and enable the DSM firewall with only the ports you need.
8. **Patch PHP too.** Red Tiger notes that Synology also shipped PHP updates for the PHP2Shell flaws. Synology has not linked them to this campaign, but they are worth applying.

## How does this compare with earlier NAS ransomware?

NAS boxes have been a ransomware target for years, and C3RB3R itself is not new.

| Campaign | Year | Target | Entry point | Source |
|---|---|---|---|---|
| eCh0raix (QNAPCrypt) | 2019 | QNAP NAS | Not stated in our sources | The Hacker News |
| StealthWorker warning | 2021 | Synology NAS | Password brute force | BleepingComputer, The Hacker News |
| eCh0raix variant | 2021 | QNAP and Synology | CVE-2021-28799 mentioned for QNAP | The Hacker News, citing Unit 42 |
| C3RB3R | 2021 and 2023 | Confluence, GitLab | CVE-2021-26084, CVE-2021-22205, CVE-2023-22518 | BleepingComputer |
| C3RB3R | 2026 | Synology NAS | DSM flaws, disputed | Synology, Qihoo 360, CISA |

The difference this time is the entry point. The 2021 Synology warning was about stolen or guessed passwords. This wave uses unauthenticated flaws, so a strong password alone does not protect an unpatched box.

The same story keeps repeating across the site: a fix exists, and devices stay unpatched. Our articles on [Zyxel GS1900 switches hacked after the patch](/experimental/zyxel-gs1900-cve-2026-107441-patched-switches-hacked/) and [GPUStack exploited months after its fix](/experimental/gpustack-cve-2026-102895-auth-bypass-exploited/) show the same gap, and [React2Keys](/experimental/react2keys-react2shell-credential-theft/) shows how long a year-old flaw can keep paying off for attackers.

## What we still do not know

- **The real entry point.** Synology and CISA point to 2024 flaws, Qihoo 360 to September 2026 flaws. Synology has not said publicly which is used.
- **Victim count.** No source gives a number of encrypted devices.
- **Data theft.** No source says whether files are stolen before encryption.
- **Older branches.** SA-26:13 lists no fixes for DSM 7.2, 7.1 or 6.2, and the advisory does not say whether those branches are affected.
- **Who runs it.** No source names the operators, and Synology says nothing about the threat actors.
- **Warning history.** BleepingComputer says Synology's last such warning was in August 2019, while its own archive and The Hacker News describe a Synology warning about the StealthWorker botnet in August 2021.

## The bottom line

The Synology NAS ransomware wave is not a zero-day story. Every flaw in play has a fix, some for almost two years. The catch is that the sources disagree on which fix matters, so "I patched the 2024 bug" is not the same as "I am safe": update to the September 2026 DSM builds, pull the login page off the internet, and keep one backup the NAS cannot touch.

## Sources

- [Synology: Synology urges users to update DSM following ransomware attacks on outdated DSM versions](https://www.synology.com/en-global/company/news/article/C3RB3R)
- [Synology-SA-24:20 DSM (PWN2OWN 2024)](https://www.synology.com/en-global/security/advisory/Synology_SA_24_20)
- [Synology-SA-26:13 DSM](https://www.synology.com/en-global/security/advisory/Synology_SA_26_13)
- [Qihoo 360: Cerber ransomware attacks Synology NAS (Chinese)](https://news.safe.360.cn/n/13055.html)
- [BleepingComputer: Synology warns of C3RB3R ransomware attacks targeting NAS devices](https://www.bleepingcomputer.com/news/security/synology-warns-customers-of-ongoing-c3rb3r-ransomware-attacks/)
- [CISA Known Exploited Vulnerabilities catalogue (JSON feed)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)
- [The Hacker News: Synology NAS devices targeted in ransomware attacks exploiting patched DSM flaw](https://thehackernews.com/2026/11/synology-nas-devices-targeted-in.html)
- [BreachNews: Synology warns of C3RB3R ransomware attacks on outdated NAS devices](https://breachnews.com/ransomware/synology-warns-of-c3rb3r-ransomware-attacks-on-outdated-nas-devices/)
- [Red Tiger Security: Synology NAS C3RB3R ransomware advisory](https://www.redtigersecurity.com/advisory/synology-nas-c3rb3r-ransomware)
- [TechRadar: Synology NAS devices could be under attack from new ransomware threat](https://www.techradar.com/pro/security/synology-nas-devices-could-be-under-attack-from-new-ransomware-threat-so-update-now)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
