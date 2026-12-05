---
title: "node-tar Vulnerabilities: 35 Advisories, npm Still on tar 7"
short_title: "node-tar Advisories"
description: "node-tar vulnerabilities: 35 advisories and 26 CVEs in 8 days, fixed only in tar 8, while npm 11 and 12 still bundle tar 7.5.22. What to patch and check."
date: 2026-12-05
order: 306
image: /assets/images/experimental/node-tar-vulnerabilities-tar-8-npm-advisories.png
image_alt: "node-tar vulnerabilities: 35 security advisories for the npm tar package, fixed only in tar 8"
tags: [node-tar, npm, CVE-2026-140238, JavaScript security, supply chain security, path traversal, vulnerability management]
tldr:
  - "Between 28 November and 5 December 2026 the node-tar project (the npm package tar, maintained at isaacs/node-tar) published 35 security advisories, 26 of them with CVE IDs, and shipped ten releases from tar 8.0.0 to 8.1.3."
  - "Almost all fixes exist only in tar 8, which needs Node.js 22 or later and replaces callbacks and Node.js streams with promises and web streams. Only one of the batch, CVE-2026-140242, was fixed in the 7.x line, in tar 7.5.24."
  - "The worst issues let a crafted archive write files or symlinks outside the extraction folder. CVE-2026-140238 was shown overwriting package.json in an installed npm package and running a postinstall script on Windows."
  - "npm 11.21.3 and 12.2.3 still bundle tar 7.5.22, and a 4 December test showed that swapping tar 8 into a released npm breaks it. No exploitation in the wild has been reported."
faq:
  - q: "What are the node-tar vulnerabilities disclosed in November 2026?"
    a: "They are a batch of 35 GitHub security advisories for node-tar, the npm package tar, published between 28 November and 5 December 2026. They cover symlink escapes from the extraction folder, PAX header parsing flaws that forge file paths, parser differences with GNU tar and Python, and denial of service bugs."
  - q: "Which tar version fixes the node-tar CVEs?"
    a: "The 26 CVEs are fixed in tar 8.0.2, and the later advisories without CVE IDs are fixed up to tar 8.1.3, released on 5 December 2026. Only CVE-2026-140242 was also fixed in the 7.x line, in tar 7.5.24."
  - q: "Is there a tar 7 backport for CVE-2026-140238?"
    a: "No. The GitHub advisory for CVE-2026-140238 lists every version below 8.0.0 as affected and 8.0.0 as the fix. Ostorlab warns that staying on the 7.x line is not a fix for 25 of the 26 CVEs."
  - q: "Does npm itself use a vulnerable tar version?"
    a: "Yes, as of 5 December 2026. An npm/cli issue opened on 2 December reports that npm 11.21.3 and 12.2.3 bundle tar 7.5.22, directly and through pacote, node-gyp and libnpmdiff. The npm team had not shipped a tar 8 release when this article was written."
  - q: "Can I force tar 8 with npm overrides?"
    a: "Not safely for packages built on the tar 7 API. tar 8 removes callbacks and Node.js streams, and a tester on 4 December found that putting tar 8.1.2 inside npm 11.21.3 made npm pack fail with a TypeError and npm install exit with an error."
  - q: "Are the node-tar vulnerabilities exploited in the wild?"
    a: "No in-the-wild exploitation had been reported as of early December 2026, and none of the CVEs was in the CISA Known Exploited Vulnerabilities catalog. Several advisories include proof-of-concept archives, and CISA enrichment data marks CVE-2026-140238 as having a public proof of concept."
  - q: "How do I check if my project uses a vulnerable node-tar?"
    a: "Run npm ls tar and npm explain tar in each project to see every copy and which package pulls it in. Any version below 8.0.2 is affected by at least one CVE in this batch, and versions below 8.1.3 are affected by at least one advisory."
  - q: "Why does tar 8 need Node.js 22?"
    a: "tar 8.0 is a new API. Its changelog says it drops support for Node.js versions below 22 and returns promises and web ReadableStream objects instead of using callbacks and Node.js streams, so it relies on newer runtime features."
---

On 28 November 2026 a package downloaded about 129 million times a week published 28 security advisories in a single day, and it has not stopped since. By 5 December, node-tar, the npm package called `tar`, had 35 advisories, 26 CVE IDs and ten new releases, and npm itself was still shipping the old, unfixed version.

In short: the node-tar vulnerabilities are a batch of path traversal, symlink escape, PAX parsing and denial of service flaws in `tar`, the archive library maintained at **isaacs/node-tar** that npm uses to unpack every package. Almost all of them are fixed only in **tar 8** (current version 8.1.3), a breaking release that needs Node.js 22. The batch first became public on 28 November 2026 with the release of tar 8.0.0 and the matching GitHub advisories; this article covers the week since, including the advisories published up to 5 December.

* TOC
{:toc}

## What is node-tar?

node-tar is the JavaScript library behind the npm package `tar`. It reads and writes tar archives, the format npm uses for every package tarball, so it sits inside npm itself and in thousands of build tools that unpack downloads.

Its reach is huge. The npm download API counted 128,804,672 downloads of `tar` in the week from 28 November to 4 December 2026. The GitHub repository, `isaacs/node-tar`, had 935 stars on 5 December, which shows how little attention a critical dependency can get compared with its use.

<figure>
  <img src="/assets/images/experimental/node-tar-vulnerabilities-tar-8-npm-advisories-key-numbers.svg" alt="Four headline figures: 35 node-tar advisories, 26 CVE IDs, 10 releases and 129 million weekly downloads" width="1200" height="675" loading="lazy">
  <figcaption>One week of node-tar security work, on a package with about 129 million weekly downloads. Data: GitHub advisories, npm registry.</figcaption>
</figure>

## What happened between 28 November and 5 December?

The short version: a long list of reports landed at once, the maintainer fixed them in a new major version, and fixes kept coming.

### The release timeline

The npm registry records each publish time. tar 7.5.24 came out on 26 November, then tar 8.0.0 at 03:49 UTC on 28 November, followed by 8.0.1 and 8.0.2 within about two hours. Releases 8.0.3 and 8.0.4 followed on 30 November, 8.0.5 and 8.1.0 on 2 December, 8.1.1 and 8.1.2 on 3 December, and 8.1.3 at 01:30 UTC on 5 December.

<figure>
  <img src="/assets/images/experimental/node-tar-vulnerabilities-tar-8-npm-advisories-timeline.svg" alt="Timeline of node-tar security releases and npm reactions from 26 November to 5 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The fixes moved fast; the downstream upgrade path did not. Data: npm registry, GitHub advisories, npm/cli issue 10404.</figcaption>
</figure>

### The advisories

GitHub's advisory list for the repository shows 28 advisories published on 28 November, 2 on 30 November, 3 on 2 December, 1 on 3 December and 1 on 5 December. Of those 35, 26 carry CVE IDs; the rest are later reports, mostly about parser differences, that had no CVE when we checked.

For comparison, the same repository published 11 advisories in the whole of 2026 before this, between January and July. More than three times that number arrived in eight days.

<figure>
  <img src="/assets/images/experimental/node-tar-vulnerabilities-tar-8-npm-advisories-advisories-per-day.svg" alt="Bar chart of node-tar advisories per day: 28 on 28 November, then one to three per day" width="1200" height="675" loading="lazy">
  <figcaption>Most of the batch arrived in one day, but new reports kept landing all week. Data: GitHub security advisories.</figcaption>
</figure>

### Who found the bugs?

The advisories credit about 22 different GitHub accounts. The most prolific are `manus-use` with 7 credited advisories, `w116tjb` with 5, and `eros938`, `hash3liZer` and `president-xd` with 4 each. The sources do not explain why so many reports arrived together, and we do not speculate about how they were found.

## How severe are the node-tar CVEs?

They are mostly rated high by GitHub's reviewed database, but the project's own repository rates them lower. That gap matters if your scanner reads one source and your team reads the other.

| Source | How it rates the batch |
|---|---|
| GitHub Advisory Database (reviewed) | 20 entries High, CVSS v4 7.1 to 7.2; 1 Medium (CVE-2026-140237, 6.9) |
| isaacs/node-tar repository advisories | 28 Medium, 7 Low |
| Ostorlab analysis, 2 December | 25 of the 26 CVEs High, 1 Medium |
| CISA enrichment for CVE-2026-140238 | Exploitation: proof of concept |

None of the advisories reaches critical. The impact depends heavily on how you use the library, which is the subject of the next section.

## What kinds of bugs are in the batch?

The 35 advisories fall into four groups. A **PAX header** is an extended header in the POSIX tar format that can override an entry's name, link target, size and owner; several of the bugs live there.

### Symlink escapes from the extraction folder

This is the largest group, including CVE-2026-140243 through CVE-2026-140250. A **symlink escape** happens when an archive creates a symbolic link whose target resolves outside the folder you extracted into, so later reads or writes through it touch other files.

The advisory for CVE-2026-140250 (GHSA-3wwj-8j6r-q339) explains the root cause. With default options, `tar.x()` checked link targets by tidying the path text, collapsing `..` before considering that an earlier entry in the same archive had already created a real symlink on disk. The operating system follows that symlink first and then applies `..`, so a link that looks safe on paper resolves outside the folder.

The same advisory calls it a regression. tar 7.5.3 and 7.5.4 rejected such chains, and a change in 7.5.5 (pull request 450, meant to allow valid link paths) reopened the hole for every release from 7.5.5 to 8.0.0.

### PAX parsing flaws that forge file paths

CVE-2026-140235, CVE-2026-140238 and CVE-2026-140239 share a root cause: node-tar split PAX records on newline characters instead of reading each record by its declared byte length. The project's own source code carried a comment admitting that values containing newlines would fail.

### Parser differentials

A **parser differential** is when two programs read the same archive differently. Several advisories show node-tar seeing different file names or entries than GNU tar or Python's `tarfile`. The 5 December advisory, GHSA-9pfw-68pj-348w, is an example: a PAX key with a leading space is ignored by node-tar but trimmed and used by GNU tar 1.35.

This matters when one tool scans an archive and a different tool unpacks it. A security scanner built on node-tar could approve a name that GNU tar then writes somewhere else.

### Denial of service

Another group crashes or stalls the process. Examples in the reviewed database include memory exhaustion through decompression without backpressure (CVE-2026-140231), quadratic memory use from deep symlink paths (CVE-2026-140230), a crash on a four-byte zstd header on runtimes without native zstd (CVE-2026-140241), and extraction that deadlocks or never finishes (CVE-2026-140251 and CVE-2026-140252).

## How does CVE-2026-140238 lead to code execution?

CVE-2026-140238 is the headline bug because its report goes all the way to running code. GitHub rates it high with a CVSS v4 score of 7.2 and classes it as path traversal and improper neutralisation of line delimiters (CWE-22 and CWE-93).

<figure>
  <img src="/assets/images/experimental/node-tar-vulnerabilities-tar-8-npm-advisories-pax-newline-chain.svg" alt="Six-step chain showing how a newline in a PAX value forges a path and leads to a postinstall script running" width="1200" height="675" loading="lazy">
  <figcaption>A single hidden newline lets an archive lie about where a file goes. Data: GitHub advisory GHSA-mpg7-vg3p-wc3m.</figcaption>
</figure>

At a conceptual level, the advisory describes two halves. On extraction, a newline inside a PAX value is treated as the start of a new record, so an attacker can add a fake `path` record that overrides the real one. On creation, node-tar wrote file names into PAX headers without escaping newlines, so even an archive that node-tar built itself could carry forged records if a directory contained a booby-trapped file name.

The reporter says they verified the full chain on a real Windows machine: the forged path overwrote `package.json` inside an installed npm package, and the injected `postinstall` script ran. Ostorlab says the chain was shown on Windows Server 2022 with Node.js 22.14.0 and npm 10.9.2. A second write-up, from Khalid Aboubakr's engineering news desk, notes that the advisory text limits the npm code execution chain to Windows; the path overwrite itself is not Windows-only.

## Who is affected and how do you check?

Anyone whose code, or whose tools, unpack archives they do not fully control with tar below 8.0.2. That includes package managers, CI systems that unpack build artefacts, upload handlers that accept `.tar` or `.tgz` files, and container build steps.

### The npm problem

The most uncomfortable finding is about npm itself. The npm CLI's `package.json` declares `tar: ^7.5.22`, and an npm/cli issue opened on 2 December (number 10404) says npm 11.21.3 and 12.2.3 bundle tar 7.5.22, directly and through `pacote`, `node-gyp` and `libnpmdiff`. The latest npm releases on GitHub date from 19 November, before the batch.

A commenter on 3 December found tar 7.5.22 inside the npm bundled with the official `node:24.23.0-alpine3.24` and `node:26.14.0-alpine3.24` images. The issue author says scanners now report the advisories against every npm install.

### How to check exposure

1. Run `npm ls tar` and `npm explain tar` in each project to list every copy and the package that pulls it in.
2. Check the npm bundled with each Node.js runtime and container base image separately, because `npm ls` in your project does not show it.
3. Search your own code for direct calls to `tar.x`, `tar.extract` or `tar.t` on archives that come from users, the internet or other teams.
4. Treat any version below 8.0.2 as affected by at least one CVE, and below 8.1.3 as affected by at least one advisory.

## Why is upgrading to tar 8 hard?

Because tar 8 is a different library from tar 7. The changelog lists the breaking changes: support for Node.js below 22 is dropped, callbacks and Node.js streams are removed, every command returns a promise, and `create()` without a file returns a web `ReadableStream`. Ostorlab adds that the `sync` option is replaced by functions such as `extractSync`.

The 8.1 release brought more behaviour changes, including new stop-with-error cases for GNU sparse headers and for PAX keys with leading spaces. Code that depended on node-tar quietly accepting odd archives may now see `TAR_BAD_ARCHIVE` errors.

### The override trap

A tempting shortcut is to force tar 8 everywhere with `overrides` or `resolutions`. On 4 December a tester in the npm issue replaced the tar inside npm 11.21.3 with tar 8.1.2. `npm pack` then failed with a `TypeError`, and `npm install` exited with an error and installed nothing.

The same tester reports that Trivy 0.77.0 showed zero tar findings for that broken setup. In other words, a forced override can make the scanner happy while breaking the tool. The proposed real fix runs through three pull requests: pacote 549, node-gyp 3396, then npm/cli.

## How does this compare with earlier package tool flaws?

Archive extraction keeps producing the same bug classes. The comparison below uses figures from this article and our earlier coverage.

| Case | Period | Advisories | Main bug class | Fix path |
|---|---|---|---|---|
| node-tar, earlier 2026 | Jan to Jul 2026 | 11 | Path and symlink handling | Patch releases on tar 7 |
| node-tar wave | 28 Nov to 5 Dec 2026 | 35 (26 CVEs) | Symlink escape, PAX forgery, DoS | Breaking upgrade to tar 8 |
| Vite dev server | 2026 | At least 10 | File-serving bypass, one RCE | Patch releases per branch |

The difference this time is the fix path. Earlier node-tar fixes were drop-in patch releases; this wave asks every consumer to migrate to a new API. Our report on the [Vite CVE-2026-140097 dev server RCE](/experimental/vite-cve-2026-140097-dev-server-rce/) shows the more common pattern, with fixes backported to each supported line. The [Composer2Shell Composer vulnerability](/experimental/composer2shell-composer-vulnerability/) is another reminder that package manager internals are an attack surface, and the [Hex.pm breach](/experimental/hex-pm-breach-cve-2026-129514/) shows what is at stake when a registry tool fails.

## How do you detect abuse?

No vendor has published indicators of compromise for these CVEs, and the sources do not map them to MITRE ATT&CK. The closest techniques are T1195.002 (Compromise Software Supply Chain) for poisoned packages and T1499 (Endpoint Denial of Service) for the crash bugs; that mapping is ours.

### Behaviours and log sources

- **File integrity monitoring** on build agents and servers that unpack archives: writes outside the intended extraction directory, and unexpected changes to `package.json` files inside `node_modules`.
- **Archive inspection** before extraction: PAX header values that contain newline characters, symlink entries whose targets include `..`, and GNU sparse entries, all of which tar 8 now rejects or warns about.
- **Process telemetry**: `node` processes that crash, run out of memory or hang during an install or upload, especially when the input came from outside.
- **Install logs on Windows CI**: lifecycle scripts running from packages that were not expected to have any.

### What the scanners will show

Expect a large number of findings against the bundled npm, which you cannot fix yourself until npm ships tar 8. Track them as one known item tied to the npm release, rather than letting them bury other alerts.

## How to fix and mitigate the node-tar vulnerabilities

In priority order:

1. **Fix direct uses first.** Any service that calls node-tar on untrusted archives should move to tar 8.1.3, after moving to Node.js 22 or later. Test the migration: promises, web streams, sync functions and the new error cases.
2. **Isolate extraction you cannot upgrade.** Unpack untrusted archives in a fresh, empty, low-privilege directory or container, and check the extracted tree afterwards rather than trusting a listing from another parser. Both Ostorlab and the Aboubakr write-up recommend this.
3. **Do not force tar 8 under tar 7 consumers.** Overrides can break npm and other tools while silencing scanners, as the 4 December test showed.
4. **Watch npm releases.** Upgrade npm, and rebuild Node.js container images, as soon as a release bundles tar 8.0.2 or later. Follow npm/cli issue 10404.
5. **Reduce install script risk on Windows CI.** Use `--ignore-scripts` where the build allows it, as one layer of defence against the CVE-2026-140238 chain.
6. **Pin and verify dependencies.** Install from a lockfile with integrity checks, so a tampered tarball is caught before it is unpacked.

## Open questions

- **Severity.** GitHub's reviewed database rates most of the CVEs high, while the repository advisories rate them medium or low. Neither side has explained the gap.
- **npm timing.** The npm maintainers have not said which npm 11 and 12 releases will move to tar 8, and the issue author says that decision is theirs.
- **Windows, macOS and npm 11 testing.** The issue thread notes that the tar 8 integration runs so far did not cover Windows, macOS or the npm 11 line.
- **Is the wave over?** A new advisory arrived on 5 December. Parser differentials are easy to find once people start comparing implementations, so more may follow.
- **Why now?** The sources do not say what triggered dozens of reports in one week.

## The bottom line

node-tar went from a handful of advisories a year to 35 in eight days, and nearly all the fixes require a breaking move to tar 8 on Node.js 22. Upgrade code that unpacks untrusted archives now, isolate what you cannot upgrade, and treat the npm-bundled copy as a known gap until npm ships tar 8. Do not paper over it with overrides that make the scanner quiet and the build broken.

## Sources

- [GitHub security advisories for isaacs/node-tar](https://github.com/isaacs/node-tar/security/advisories)
- [GitHub advisory GHSA-mpg7-vg3p-wc3m (CVE-2026-140238)](https://github.com/advisories/GHSA-mpg7-vg3p-wc3m)
- [GitHub advisory GHSA-3wwj-8j6r-q339 (CVE-2026-140250)](https://github.com/advisories/GHSA-3wwj-8j6r-q339)
- [GitHub advisory GHSA-9pfw-68pj-348w](https://github.com/isaacs/node-tar/security/advisories/GHSA-9pfw-68pj-348w)
- [node-tar CHANGELOG](https://github.com/isaacs/node-tar/blob/main/CHANGELOG.md)
- [npm registry: tar package](https://www.npmjs.com/package/tar)
- [npm/cli issue 10404: Move to tar 8](https://github.com/npm/cli/issues/10404)
- [Ostorlab: node-tar 8 fixes 26 CVEs, including npm RCE (CVE-2026-140238)](https://blog.ostorlab.co/node-tar-26-cves-including-npm-rce-cve-2026-140238.html)
- [Khalid Aboubakr: node-tar CVE-2026-140238 and CVE-2026-140237, fix only in tar 8.0.0](https://khalidaboubakr.com/news/node-tar-8-pax-newline-injection-smuggling)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
