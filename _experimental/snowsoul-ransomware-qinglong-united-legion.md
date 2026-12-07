---
title: "SnowSoul Ransomware: Paying May Not Get Your Files Back"
short_title: "SnowSoul Ransomware"
description: "SnowSoul ransomware, now sold with QingLong under the United Legion brand, can destroy originals before a usable copy exists. Median ask: $2,000."
date: 2026-12-07
order: 322
image: /assets/images/experimental/snowsoul-ransomware-qinglong-united-legion.png
image_alt: "SnowSoul ransomware and QingLong lockers sold under the United Legion leak site brand"
tags: [SnowSoul ransomware, QingLong ransomware, United Legion, Check Point, ransomware, data destruction]
tldr:
  - "SnowSoul is a China-focused extortion operation active since September 2025. Check Point published an analysis of six of its encryptors on 3 December 2026 and assesses SnowSoul, QingLong and United Legion as one operation."
  - "The lockers are four different implementations (.NET, a Go build derived from the public Prince-Ransomware project, and two Go QingLong generations using ECIES and then Kyber768), not one evolving codebase."
  - "Several builds destroy the original file before they have proved that a usable encrypted copy exists, so even a victim who pays may not get every file back."
  - "Check Point found no keyless decryptor for any of the six samples. The United Legion leak site lists 43 entries, 74.4% labelled China, with a median stated ransom of $2,000."
faq:
  - q: "What is SnowSoul ransomware?"
    a: "SnowSoul is a ransomware and data-extortion operation active since September 2025 that mainly targets organisations in mainland China. It publishes stolen database backups on underground forums and, since November 2026, on a bilingual leak site branded United Legion."
  - q: "Is QingLong ransomware the same as SnowSoul?"
    a: "Check Point assesses SnowSoul, QingLong and United Legion as one operation because they share victim IDs, contact addresses, a qTox ID and an onion host. The QingLong lockers are technically different code, so it is one operation selling two products, not one malware lineage."
  - q: "What is United Legion?"
    a: "United Legion is the brand of SnowSoul's dedicated data leak site, first recorded by trackers on 4 to 5 November 2026. It markets SnowSoul and QingLong as two products and offers the software to others for a 10% commission, although Check Point saw no evidence of real affiliates."
  - q: "Can SnowSoul encrypted files be decrypted for free?"
    a: "Check Point found no proven keyless decryptor for any of the six samples it analysed. A public decryptor was reported in November 2025 for one early .NET build, but it should be tested on copies before use because it was not shown to work on later builds."
  - q: "Why can SnowSoul permanently destroy files?"
    a: "The QingLong version 3 locker checks only a file marker and a minimum size of 100 bytes before destroying the original, so a broken encrypted copy can replace the only copy. The Kyber768 build writes its recovery sidecar only after overwriting the original."
  - q: "How much does SnowSoul demand?"
    a: "Across 16 incidents with a stated price, asks ranged from $500 to $7,000 with a median of $2,000. Four ransom notes demanded $3,000, $8,000, $15,000 and $30,000."
  - q: "How does SnowSoul get into networks?"
    a: "None of the six samples performs initial access. A third-party report cited by Check Point describes vulnerability exploitation or database password brute force followed by manual deployment, and posted victim data is dominated by database backups such as .bak and .mdf files."
  - q: "What file extensions does SnowSoul use?"
    a: "Check Point lists .SnowSoul, .qinglong and random five-character alphanumeric suffixes, plus .tmp and .meta intermediate files. Ransom notes are named SnowSoul.txt, qinglong.txt or Qinglong.txt."
---

Most ransomware gangs at least keep their side of the bargain: pay, and the files come back. Check Point's analysis of SnowSoul ransomware suggests that promise is shaky here, because some of its lockers destroy the original file before checking that the encrypted copy is actually usable.

In short: SnowSoul ransomware is a China-focused extortion operation, active since September 2025, that now sells two lockers, SnowSoul and QingLong, under a leak site branded United Legion. Check Point Exposure Management researcher Uriel Sigal published the analysis of six samples on 3 December 2026 (the attached full report is dated November 2026). SnowSoul itself is not new: its first public mention was on 8 September 2025. What is new is the finding that the three names are one operation, and that its encryptors can lose victim data for good. Cyber Press and other security outlets reported on it on 7 December.

* TOC
{:toc}

## What is SnowSoul ransomware?

SnowSoul is an operation that breaks into organisations, steals their database backups, encrypts files and demands payment to keep the data private. Check Point describes it as China-focused extortion that runs several technically distinct lockers under shared victim IDs and shared contact infrastructure.

A locker is the encryption program a ransomware crew runs on victim machines. A data leak site (DLS) is the website where the crew names victims and publishes stolen data to raise pressure.

The names around this group can be confusing, so here they are together:

- **SnowSoul** is the original brand and the name of the .NET and Prince-derived lockers.
- **QingLong** is a second family of Go lockers, sold alongside SnowSoul.
- **United Legion** is the umbrella brand of the leak site, which says in its own copy that it is SnowSoul and QingLong.

Check Point assesses all three as one operation, but explicitly not as one malware lineage. In its words, the code is a less reliable way to track the group than its case numbers, contact details and infrastructure.

<figure>
  <img src="/assets/images/experimental/snowsoul-ransomware-qinglong-united-legion-stats.svg" alt="Four headline figures for SnowSoul: 43 leak site entries, 74.4% China, $2K median ask, six samples" width="1200" height="675" loading="lazy">
  <figcaption>SnowSoul is a small, cheap, China-heavy operation, which is exactly why it is easy to underestimate. Data: Check Point Exposure Management.</figcaption>
</figure>

## How did SnowSoul grow from forum posts to a leak site?

SnowSoul started with ransom notes and forum threads, and only built its own leak site fourteen months later. Check Point rebuilt the timeline from dated notes, forum pages and public reports rather than compile times.

### September to December 2025: first notes and samples

The first public mention, on 8 September 2025, described a bilingual note named SnowSoul.txt, Monero payment language, three email addresses, a Discord handle and a qTox ID. A second public analysis on 19 November 2025 documented AES-CBC with RSA-2048, persistence, recovery inhibition, service stopping and destruction of original files, and reported a working decryptor for that build.

### March to June 2026: forums as a free leak site

From mid-March 2026 the operators posted Chinese victims on English-language underground forums. A post on 19 March claimed 100 GB stolen and asked $2,000. Later posts advertised about 30 GB of financial records from 25 Chinese entities, about 120 GB of .bak files, and about 50 GB of Oracle data.

Check Point calls this a distributed, low-cost proto-DLS. Each forum thread carried a case ID, a victim name, prices, database file names and download links, so existing forums did the naming and shaming for free.

### November 2026: United Legion

Trackers first recorded the United Legion onion site on 4 to 5 November 2026. It presents SnowSoul and QingLong as two products, says the price in the text note will not rise, and offers the software to others for a 10% commission.

<figure>
  <img src="/assets/images/experimental/snowsoul-ransomware-qinglong-united-legion-timeline.svg" alt="Timeline of SnowSoul ransomware from its first mention in September 2025 to the December 2026 report" width="1200" height="675" loading="lazy">
  <figcaption>The leak site is new, but the operation behind it has been extorting victims for more than a year. Data: Check Point Exposure Management.</figcaption>
</figure>

## Who does SnowSoul target?

SnowSoul mostly hits mid-sized commercial organisations in mainland China. Of the 43 entries on the leak site, 32 (74.4%) carry the actor's CN label, one carries CN-TW, and 10 (23.3%) are labelled India, the United States and Finland (two each), and Indonesia, France, Bosnia and Herzegovina and Brazil (one each).

The four entries with the highest case numbers are all outside China. Check Point reads that as tentative broadening, not a global strategy, and warns that case numbers are not reliable timestamps and the list contains numbering errors.

### Which sectors are hit?

Sector is harder to pin down because posts rarely say what a victim does. Check Point placed 35 of 51 incidents in a sector. Manufacturing and materials led with nine, followed by technology and IT services, business services, and education and research with five each.

<figure>
  <img src="/assets/images/experimental/snowsoul-ransomware-qinglong-united-legion-sectors.svg" alt="Bar chart of SnowSoul incidents by sector, with manufacturing the largest identified group" width="1200" height="675" loading="lazy">
  <figcaption>No single industry dominates; the common thread is exposed database servers, not a vertical. Data: Check Point Exposure Management.</figcaption>
</figure>

### How much does SnowSoul ask for?

The asks are small. Sixteen incidents had a stated price, from $500 (in USDT) to $7,000, with a median of $2,000; ten were $2,000 or less. The four asks above $3,000 all came from manufacturing or technology victims. Separate ransom notes demanded more: $3,000, $8,000, $15,000 and $30,000.

The posted material keeps naming database backups such as .bak, .mdf and Oracle dumps, plus financial records. Check Point assesses this as a high-volume, low-price model aimed at organisations with exposed or poorly protected database servers.

## How do the SnowSoul and QingLong lockers work?

The six samples are four coexisting implementations that share branding, victim IDs and contacts. They do not replace each other in a neat sequence. All six encrypt files with keys that only the operators hold, and most overwrite or delete the originals.

| Build | Language | Key protection | File handling |
|---|---|---|---|
| Early SnowSoul | .NET | RSA-2048 over AES-128-CBC, weak time-derived password | Encrypts, then deletes original; random five-character suffix |
| Later SnowSoul | .NET | RSA-2048 over per-file AES | Full encryption under 2 GiB, three 128 KiB regions above |
| Prince-derived SnowSoul | Go | ECIES over secp256k1, XChaCha20-based | Encrypts every third byte; skips many file types |
| QingLong v3 (two samples) | Go 1.20.14 | ECIES over secp256k1, AES-256-CTR with HMAC-SHA-256 | Writes .tmp, destroys original, publishes .qinglong |
| QingLong v4 | Go 1.20.14 | Kyber768 with AES-CTR and HMAC | Encrypts in place, then writes a .meta sidecar |

Kyber768 is a post-quantum key encapsulation scheme. ECIES is a way of wrapping a per-file key with an elliptic-curve public key. Check Point is blunt that Kyber adoption shows cryptographic experimentation, not sophistication.

### What the lockers do not do

None of the six samples steals data, even though every note threatens to leak it. None performs share discovery, credential theft or autonomous lateral movement. Reach is limited to drive letters the machine can already see, including mapped drives. Persistence through HKCU Run keys and Bitcoin clipboard substitution appear only in the two .NET builds.

That means the theft happens with separate tools Check Point did not have. Defenders should not treat the encryptor as the whole intrusion.

## Why can SnowSoul destroy files permanently?

The central finding is that the engineering around the solid cryptography is sloppy, and the sloppiness costs victims their data. Check Point says the defects raise the risk of permanent loss without giving defenders any route to decryption.

### The QingLong v3 success check

The version 3 QingLong build writes the encrypted output to a temporary file, then checks it before destroying the original. That check only confirms a magic value and a minimum size of 100 bytes. If the encrypted copy is incomplete or unreadable, it can still pass, and the original is then overwritten and truncated.

<figure>
  <img src="/assets/images/experimental/snowsoul-ransomware-qinglong-united-legion-qinglong-file-flow.svg" alt="Four-step flow showing how the QingLong v3 locker can replace a file with a broken copy" width="1200" height="675" loading="lazy">
  <figcaption>A two-condition check stands between the victim's data and its destruction. Data: Check Point Exposure Management.</figcaption>
</figure>

The same build also writes a wrong header-size field: a Go call returns -1 for a structure containing a byte slice, so the stored value is 148 instead of 219. Check Point says this misleads parsers but does not move the ciphertext.

### The Kyber768 sidecar ordering

The version 4 build encrypts in place and only afterwards writes the .meta sidecar that holds the recovery information. If anything fails between those two steps, the file is scrambled and the data needed to reverse it never lands on disk.

### Other rough edges

The early .NET build derives its password from time, the Prince-derived build skips many common file types, and several Go builds try to set wallpaper from an empty or malformed URL. The later .NET build has a truncate-before-completion path that can destroy content outright.

## Can you recover files encrypted by SnowSoul?

Not reliably. Check Point found no evidence-backed keyless decryptor for any of the six builds, and stresses that it had no victim files, memory captures or private keys, so its conclusions rest on code review and benign tests.

What may help, by branch:

- **Early .NET SnowSoul:** a public decryptor was reported for the November 2025 build. Test it on copies; it was not shown to work on the build Check Point holds.
- **Later .NET SnowSoul:** files of 2 GiB or more keep most of their bytes, because only three 128 KiB regions are encrypted. That is salvage, not decryption; a damaged database header can still make the file useless.
- **Prince-derived build:** two thirds of each file stays plaintext, and many file types were skipped.
- **QingLong v3:** the combined 64-byte key buffer is not wiped from memory. A memory image taken during or soon after encryption might hold a candidate key pair that can be checked against a file's HMAC. Check Point calls this a conditional forensic opportunity and recovered no key.
- **QingLong v4:** preserve every .meta sidecar. No recovery route was demonstrated.

## How to detect SnowSoul ransomware

Detection starts at the database servers, because that is what this crew sells. The encryptor arrives late and is noisy.

### Host and file artefacts

Check Point publishes these, among others:

- Ransom notes named SnowSoul.txt, qinglong.txt or Qinglong.txt.
- Extensions .SnowSoul, .qinglong and random five-character suffixes, plus .tmp and .meta files and zero-length remnants with random suffixes.
- The PRIN file marker: version 3 heads QingLong v3 encrypted files, version 4 appears in the .meta sidecars. Check Point warns the prefix alone is not unique.
- Run keys named UpdateTask or SnowSoul under HKCU in the .NET builds.
- Hidden PowerShell child processes from the Go builds trying to set the wallpaper from %TEMP%\Wallpaper.png.
- Go module strings for qinglong-Ransomware and Prince-Ransomware.

The full report lists SHA-256 hashes for the six executables and six standalone notes, contact emails, two qTox IDs and the onion host. Use the Check Point report linked below for the complete list. Check Point notes that the email providers involved are shared services and do not justify domain-wide blocking.

### MITRE ATT&CK techniques Check Point maps

T1486 Data Encrypted for Impact, T1485 Data Destruction, T1083 File and Directory Discovery, T1547.001 Registry Run Keys, T1115 Clipboard Data, T1059.001 PowerShell, T1564.003 Hidden Window, T1070.006 Timestomp, T1491.001 Internal Defacement, T1490 Inhibit System Recovery and T1489 Service Stop. The last two come from the sample described in November 2025, not the builds Check Point holds.

### Log sources worth watching

- Database server authentication logs for brute force against SQL Server, Oracle or MySQL accounts, the initial access a third-party report describes.
- Large outbound transfers of .bak, .mdf or dump files, since the posted material is mostly database backups.
- EDR telemetry for mass file renames to random five-character extensions and for unsigned Go binaries writing many .tmp files.

## How to protect against SnowSoul

1. **Take database servers off the internet.** Put SQL Server, Oracle and MySQL behind a VPN or allow-list and require strong, unique passwords for every database account.
2. **Patch internet-facing applications on database hosts first.** Exploitation is one of the two reported entry routes.
3. **Keep offline, tested backups of databases.** With lockers that can destroy the only copy, backups are the recovery plan, not the ransom.
4. **Alert on backup files leaving the network.** Data theft is the leverage here, and it happens outside the encryptor.
5. **If hit, preserve evidence before cleaning.** Keep encrypted files, .tmp and .meta files, zero-length remnants and, if possible, a memory image of affected hosts, as Check Point advises.
6. **Test any public decryptor on copies only.** It may apply to one build and corrupt files from another.

## How does SnowSoul compare with bigger ransomware brands?

SnowSoul sits at the bottom of the market in price and polish. Its median ask of $2,000 is tiny next to the groups that dominate quarterly leak-site counts, covered in our look at [who led Q3 2026 ransomware, Qilin or The Gentlemen](/experimental/q3-2026-ransomware-reports-qilin-gentlemen/), and in [November 2026's record month and the n0n extortion group](/experimental/november-2026-ransomware-record-n0n/).

What it shares with them is the shift to an affiliate pitch. The difference is evidence: Check Point saw no affiliate panel, no payment split and no independent affiliate, so it treats the 10% commission as a recruitment claim, not a working ransomware-as-a-service. Readers tracking how other small crews borrow trusted tooling may also want our write-up of [Citrus ransomware's fake Kaspersky group policy](/experimental/citrus-ransomware-toy-ghouls-sn00py-vless/).

## What we still do not know

- **Who runs it.** Chinese-language victim descriptions show whom the operators pressure, not where they are. The claim that QingLong was developed in China appears only in leak site marketing.
- **How they get in.** The only description of initial access comes from a third-party report on July and August activity, not from the samples.
- **Linux and ARM.** The leak site claims QingLong runs on Linux and ARM. No such binary was collected.
- **The real victim count.** Country labels and case numbers are actor claims, IDs have gaps and duplicates, and one case ID (9999) looks out of pattern.
- **Whether QingLong v3 keys survive in memory long enough to matter.** Check Point does not know how long the buffer lasts.

## The bottom line

SnowSoul is a cheap, mostly China-focused extortion crew that has just put on a more professional face as United Legion. Its lockers are uneven, and that is bad news for victims rather than good: several builds can destroy the only copy of a file before proving a usable one exists. Protect the database servers it targets, keep offline backups, and never count on the ransom to bring the data back.

## Sources

- [Check Point: SnowSoul brings multiple ransomware lockers under a new extortion brand (3 December 2026)](https://blog.checkpoint.com/security/snowsoul-brings-multiple-ransomware-lockers-under-a-new-extortion-brand/)
- [Check Point full report: SnowSoul, From China-Focused Forum Extortion to a Multi-Brand Operation (PDF)](https://l.cyberint.com/hubfs/SnowSoul_From_China-Focused_Forum_Extortion_to_a_Multi-Brand_Operation_v2.pdf)
- [Cyber Press: New SnowSoul ransomware analysis reveals risk of permanent file loss (7 December 2026)](https://cyberpress.org/snowsoul-risks-permanent-data-loss/)
- [Check Point Research: 7th December threat intelligence report](https://research.checkpoint.com/2026/7th-december-threat-intelligence-report/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
