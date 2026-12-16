---
title: "pyxcp Supply Chain Attack: Signed, Pulled, Back in 14 Hours"
short_title: "pyxcp Attack"
description: "pyxcp supply chain attack: malicious 0.31.1 and 0.31.2 shipped with valid PyPI attestations and a Linux credential stealer. Who is affected and what to rotate."
date: 2026-12-16
order: 443
image: /assets/images/experimental/pyxcp-supply-chain-attack-pypi-credential-stealer.png
image_alt: "pyxcp supply chain attack: an automotive Python library on PyPI shipped a credential stealer"
tags: [pyxcp, PyPI, supply chain attack, Trusted Publishing, GitHub Actions, credential stealer, incident response]
tldr:
  - "pyxcp, the Python library for the XCP automotive calibration protocol, shipped malicious versions 0.31.1 and 0.31.2 on PyPI on 9 December 2026. Version 0.31.0 is the last clean release."
  - "The code was pushed straight to master from the maintainer's account, and the project's own CI published it through Trusted Publishing, so both releases carried valid PyPI attestations."
  - "Importing pyxcp on Linux x86_64 started a hidden downloader that fetched a credential stealer from deployreport[.]io. The stealer persists as a systemd user timer named pip-cache-upd."
  - "After a cleanup on the morning of 9 December, the dropper was pushed back and republished as 0.31.2 about 14 hours later. PyPI quarantined the project at 17:14 UTC."
faq:
  - q: "What is pyxcp?"
    a: "pyxcp is an open source Python implementation of ASAM MCD-1 XCP, the protocol engineers use to measure and calibrate electronic control units in cars. It is maintained in the GitHub repository christoph2/pyxcp, and Endor Labs puts its downloads at about 85,000 a month."
  - q: "Which pyxcp versions are malicious?"
    a: "Versions 0.31.1 and 0.31.2, both published on 9 December 2026. GMO Flatt Security, Upwind and Patronum treat both as malicious. Version 0.31.0, released on 7 December, is the last clean version, and 0.31.3 was never published."
  - q: "Does installing pyxcp 0.31.1 run the malware?"
    a: "No. The dropper runs when the package is imported, not when it is installed. But test suites, notebooks and tools often import pyxcp, so any host that installed a bad version should be checked as if it had imported it."
  - q: "Was Windows affected by the pyxcp malware?"
    a: "The sources disagree. Upwind says the Windows wheels of 0.31.1 contained the hook but no downloader, while the source tarball and repository did include a Windows downloader. Alphatechs advises treating Windows hosts that imported 0.31.2 as possibly compromised."
  - q: "How did the attacker publish to PyPI?"
    a: "The attacker pushed unsigned commits directly to master from the maintainer's GitHub account. The project's pythonapp.yml workflow publishes to PyPI on every push to master using Trusted Publishing, so the push alone produced a signed release. How the account was compromised has not been reported."
  - q: "What does the pyxcp credential stealer collect?"
    a: "According to Upwind's analysis of the Linux stage, it collects cloud credentials, package registry tokens, CI runner and Kubernetes secrets, SSH and TLS keys, VPN configs, shell histories, process environments and memory, and 11 kinds of cryptocurrency wallet."
  - q: "How do I know if a machine is infected?"
    a: "Look for /tmp/pyxcp-tcg.bin, ~/.local/bin/pip-http-cache, systemd user units named pip-cache-upd, a process called python3-config with a Python parent, and DNS or HTTP traffic to deployreport[.]io or 65.108.137.221 on ports 8897 and 8898."
  - q: "Who is behind the pyxcp attack?"
    a: "Nobody has been publicly identified. Endor Labs rates a possible link to the November wfx campaign as weak, and Alphatechs mentions TeamPCP only with low confidence. No vendor has made an attribution."
---

A PyPI release with a valid, cryptographically checked attestation was pulled for being malware, and about 14 hours later the same dropper came back as a new, equally valid release. That is the short story of the pyxcp supply chain attack.

pyxcp is the open source Python library for XCP, the protocol used to measure and calibrate automotive engine and vehicle control units, maintained on GitHub as christoph2/pyxcp. On 9 December 2026, malicious versions 0.31.1 and 0.31.2 were published to PyPI by the project's own CI. Importing either on Linux x86_64 downloaded and ran a credential stealer. The attack was first reported publicly on 9 December 2026 at 01:35 UTC by the Upwind security research team in GitHub issue #351; Endor Labs says its scanner had flagged 0.31.1 at 00:44 UTC, five minutes after upload.

If you use pyxcp, pin 0.31.0, and treat any host that imported 0.31.1 or 0.31.2 as compromised.

* TOC
{:toc}

## What is pyxcp and who uses it?

pyxcp is a Python implementation of ASAM MCD-1 XCP, a standard protocol for talking to embedded controllers in vehicles. Engineers use it to read measurements from an electronic control unit (ECU) and change calibration values, over CAN bus, Ethernet, USB or serial links.

Patronum notes that it runs on calibration workstations, hardware-in-the-loop (HIL) test benches and CI pipelines. Endor Labs puts its downloads at about 85,000 a month. PyPI's public statistics showed 18,708 downloads in the week to 16 December, although that figure includes mirrors and automated installs. The GitHub repository, created in 2017 and licensed under LGPL-3.0, has 283 stars and 81 forks.

That profile matters. The people who run pyxcp tend to sit inside automotive engineering networks, close to test hardware, build systems and cloud accounts used for vehicle software.

## What happened in the pyxcp supply chain attack?

In short: someone with access to the maintainer's GitHub account first stole the repository's CI secrets, then pushed a hidden dropper straight to master. The release workflow did the rest.

### Step 1: dumping CI secrets

On 2 December at 22:54 UTC, and again on 8 December at 13:35 UTC, branches named `fix/deps-audit-` followed by eight random characters appeared in several of the maintainer's repositories: pyxcp, objutils, cxcp, pydbc and, in the second round, arduino-disco. Each added a workflow called deps-audit that printed stored secrets such as PYPI_PASSWORD, encoded in base32. GitHub masks known secret values in logs, but an encoded value no longer matches the mask, so it prints in readable form. The branches were deleted within seconds, according to Upwind.

GMO Flatt Security reports earlier activity: from 24 November, throwaway branches in christoph2 and pySART repositories ran workflows that printed CI secrets and OIDC tokens. An OIDC token here is a short-lived identity token that GitHub Actions can present to services such as PyPI.

### Step 2: five unsigned commits to master

Between 23:48 UTC on 8 December and 00:27 UTC on 9 December, five unsigned commits landed directly on master from the maintainer's account, with no pull request. The first was titled "Add native DAQ timing stub for calibration measurements", a plausible name in a calibration library. Upwind points out that the code contains no calibration logic at all.

The malicious domain deployreport[.]io had been registered on 6 December at 21:07 UTC, two days earlier.

### Step 3: the project's CI publishes it

The repository's pythonapp.yml workflow publishes to PyPI on every push to master using Trusted Publishing. Trusted Publishing is PyPI's mechanism for letting a named GitHub workflow upload releases with a short-lived token instead of a stored password. At 00:39 UTC, 0.31.1 was live. Its attestation correctly named the repository, the workflow and the commit.

<figure>
  <img src="/assets/images/experimental/pyxcp-supply-chain-attack-pypi-credential-stealer-timeline.svg" alt="Timeline of the pyxcp compromise from the first secret dump on 2 December to PyPI quarantine on 9 December" width="1200" height="675" loading="lazy">
  <figcaption>From the first secret-dumping workflow to quarantine took a week; both malicious releases appeared within one day. Data: Upwind, Endor Labs, GMO Flatt Security.</figcaption>
</figure>

### Step 4: cleaned up, then put back

Upwind opened issue #351 at 01:35 UTC. A cleanup pull request, #352, was merged by 02:28 UTC and added a test that fails if the dropper is present. 0.31.1 was later removed from PyPI.

At 16:19 UTC the same day, a commit titled "Restore native DAQ timing stub, bump version to 0.31.2" was pushed to master from the maintainer's account, again unsigned and without review. Upwind says it was the exact inverse of the cleanup. The publish workflow shipped 0.31.2 while the test job, including the new dropper-removal tests, failed. The publish job did not depend on the tests.

Another researcher reported 0.31.2 in issue #353 at 17:14 UTC, noting that PyPI had quarantined the project. Flatt gives 17:14 UTC as the time both versions were removed. A 0.31.3 version bump was pushed but its CI run failed, so it was never published.

## How does the pyxcp malware work?

The malicious code runs at import time, not install time. A function added to the package's compiled C++ extension starts a detached background thread whenever Python loads the module. Every failure path is silent, so the import never breaks.

### The dropper

On Linux x86_64, the hook forks, detaches from the terminal, waits 30 to 119 seconds and then runs a bundled file, `_xcp_daq_stub.so`. Despite the name it is not a Python extension but a small static program. It starts with the process name `python3-config` and an empty environment.

The stub builds its own DNS query and sends it to 1.1.1.1, ignoring the system resolver and /etc/hosts. It then downloads a second stage from `dl.deployreport[.]io` on port 8897 over plain HTTP, writes it to `/tmp/pyxcp-tcg.bin` and runs it. There is no signature check.

The bundled header file has an include guard named `STEALER_BASE_H` and holds data structures for collecting files into a tar archive, which Upwind cites as one sign the release was not legitimate.

<figure>
  <img src="/assets/images/experimental/pyxcp-supply-chain-attack-pypi-credential-stealer-attack-chain.svg" alt="Eight-stage attack chain from abused maintainer account to stealer beacon on infected hosts" width="1200" height="675" loading="lazy">
  <figcaption>The attacker never needed a stolen PyPI token: a push to master was enough for the CI to sign and publish. Data: Upwind, Endor Labs, GMO Flatt Security.</figcaption>
</figure>

### The credential stealer

Upwind fetched both second stages over Tor in an isolated environment and analysed the Linux one by emulation without running it natively. It is a 326 KB static binary with an encrypted configuration.

What it collects, according to Upwind:

| Area | Examples |
|---|---|
| Cloud | AWS, Azure, Google Cloud, Oracle Cloud, Hetzner, DigitalOcean, Cloudflare, Terraform, Vault |
| Package publishing | .pypirc, .npmrc, Cargo, RubyGems, NuGet, Maven, git credentials, gh hosts.yml |
| CI and Kubernetes | GitHub Actions runner credentials, Jenkins keys, GitLab runner config, kubeconfigs and service-account tokens |
| System | /etc/shadow, sudoers, SSH and TLS keys, WireGuard and OpenVPN configs |
| Runtime | Every process environment and command line, process memory up to 1 GB, shell and database histories |
| Wallets | 11 wallet types including Electrum, Monero, Bitcoin, Ethereum and Solana |

It searches all users' home directories, so one infected shared host exposes everyone on it.

### Persistence, beacon and exfiltration

The stealer zips its findings and hides the archive in `~/.cache/pip/http-v2/` under a 32-character hex name, so it looks like a pip cache entry. It copies itself to `~/.local/bin/pip-http-cache` and installs a systemd user service and timer called `pip-cache-upd`, which runs 10 minutes after boot and then every 6 hours.

Each run sends a DNS TXT query for `<hostname>-<machine-id>.beacon.deployreport[.]io`. The reply tells it what to do: stay idle, upload the stashed archive to `ex.deployreport[.]io` on port 8898, or uninstall itself. On 9 December the live answer was idle. That design means a host can hold stolen data for days before anything leaves it, and the operator can erase the evidence on command.

The Windows second stage is an 857 KB packed executable that Upwind did not unpack.

## Who is affected and how do you check?

Anyone who installed pyxcp 0.31.1 or 0.31.2, or built pyxcp from master on 9 December, and then imported it on a Linux x86_64 machine is the clearest case. Flatt's guidance: a host that installed between 00:39 and 17:14 UTC on 9 December and imported the package should be treated as compromised.

The platform picture is not fully settled:

| Build | Upwind's finding |
|---|---|
| Linux x86_64 wheels (0.31.1, 0.31.2) | Armed: ship the dropper |
| Source tarball on Linux x86_64 | Armed: builds the dropper during installation |
| Windows wheels | Hook present, no stub file (Upwind); disputed by issue #353 for 0.31.2 |
| macOS and Linux aarch64 wheels | Hook present, no payload |

Quick checks, adapted from Flatt, Alphatechs and Patronum:

- Check installed versions without importing the package, for example with `pip show pyxcp`, and grep lock files and requirements for `0.31.1` and `0.31.2`.
- Search file systems for `pyxcp/native/_xcp_daq_stub`, `/tmp/pyxcp-tcg.bin` and `%TEMP%\pyxcp-tcg.exe`.
- Run `systemctl --user list-timers` for every user and look for `pip-cache-upd`.
- Check internal package mirrors and caches for the 0.31.1 and 0.31.2 files, and purge them.

Remember HIL benches and CI runners, not only developer laptops. Containers that imported the package are also in scope.

<figure>
  <img src="/assets/images/experimental/pyxcp-supply-chain-attack-pypi-credential-stealer-key-numbers.svg" alt="Key figures of the pyxcp supply chain attack: detection time, republish gap, downloads and beacon interval" width="1200" height="675" loading="lazy">
  <figcaption>Fast detection did not stop a second malicious release the same day. Data: Endor Labs, Upwind, GMO Flatt Security.</figcaption>
</figure>

## How do you detect the pyxcp stealer?

### Host signals

- A process named `python3-config` whose parent is a Python interpreter and whose environment is empty.
- `/tmp/pyxcp-tcg.bin` running as `python3-config -s`, or `pip-http-cache -b` started by a systemd user timer.
- New files in `~/.config/systemd/user/` named `pip-cache-upd.service` and `pip-cache-upd.timer`, and a symlink in `timers.target.wants`.
- Work directories named `/tmp/.` followed by eight hex characters, and unexpected files in `~/.cache/pip/http-v2/`.

### Network signals

- DNS queries for any `deployreport[.]io` name, especially TXT queries for `*.beacon.deployreport[.]io`.
- Raw UDP DNS to 1.1.1.1 from build or engineering hosts that normally use an internal resolver.
- Connections to 65.108.137.221 on TCP 8897 or 8898; HTTP requests with User-Agent `pyxcp/0.31.1`; POST requests with `Host: ex.deployreport.io` and no User-Agent.

### Repository and CI signals

- Branches matching `fix/deps-audit-*` that are created and deleted within seconds.
- Workflows that print secrets after encoding them, and pushes to default branches without a pull request.

The only MITRE ATT&CK technique the sources cite is Systemd Service persistence (T1543.002), referenced by Alphatechs. Our own mapping of the other behaviours, not taken from the sources, adds Compromise Software Supply Chain (T1195.002), Credentials In Files (T1552.001), DNS as an application-layer protocol (T1071.004) and Masquerading (T1036). The full indicator list, including hashes for every wheel, is in Upwind's issue #351 and Flatt's report.

## What should defenders do now?

1. **Pin pyxcp to 0.31.0**, by hash, and block 0.31.1 and 0.31.2 in every proxy and mirror.
2. **Isolate and rebuild affected hosts.** Flatt and Patronum advise rebuilding CI runners and workstations rather than cleaning them in place. Check every user account on each host.
3. **Rotate everything the host could reach**, starting with cloud keys, then CI and Git tokens, package registry tokens, Kubernetes and Vault credentials, SSH and TLS keys, and VPN configs. The stealer may have staged data that has not been sent yet, so rotate even if no exfiltration is visible.
4. **Block the infrastructure:** deployreport[.]io and its subdomains, 65.108.137.221, and outbound TCP 8897 and 8898.
5. **Add a release cooldown.** Flatt suggests uv's exclude-newer setting or pip's uploaded-prior-to option, so new versions wait a few days before your builds accept them.
6. **Review cloud audit logs from 9 December onward** for use of any credential that lived on an affected host.

Alphatechs also warns that the `PYXCP_TIMING_STUB=0` switch is not a fix: it is a toggle inside the attacker's own code.

### For maintainers

Endor Labs and Patronum list the changes that would have stopped the release: publish only from tags or releases, put the upload job in a protected GitHub environment with required reviewers, make publishing depend on tests, protect the default branch with required pull requests and signed commits, and delete old secrets such as a leftover PYPI_PASSWORD.

## How does it compare with other recent CI attacks?

pyxcp fits a pattern that has run through the past month: attackers going after CI secrets and release pipelines rather than registry passwords.

| Incident | First reported | Entry point | What shipped |
|---|---|---|---|
| [Microsoft Agent Framework PyPI attack](/experimental/microsoft-agent-framework-pypi-attack-1-26-1/) | 17 Nov 2026 | Malicious releases 1.26.1 and 1.26.2 | .pth stealer run on every Python start |
| [wfx-loot campaign](/experimental/wfx-loot-github-actions-secret-stealer/) | From 10 Nov 2026 | 4,837 hijacked GitHub accounts (Aikido) | Self-reverting CI secret stealer |
| [Redis GitHub hack](/experimental/redis-github-hack-ci-signing-key/) | 14 Dec 2026 | Two engineer accounts | 26 secret-dumping workflows, no packages confirmed |
| pyxcp | 9 Dec 2026 | Maintainer account, unsigned pushes | Two signed PyPI releases with a stealer |

The secret-dumping step looks a lot like the Redis case, and Endor Labs mentions wfx as a possible but weak link. What sets pyxcp apart is the end result: real releases, signed by the project's own pipeline, with a staged stealer built to wait.

## It is not proof of safety: the attestation catch

The most quoted lesson from this incident is about attestations. Endor Labs sums it up in four words: "The attestation was real."

A PyPI attestation proves that a file was built by a specific workflow in a specific repository at a specific commit. It does not prove that a human maintainer wrote or approved that commit. Patronum makes the same point: in this setup, anyone able to push to master could publish. Trusted Publishing removed the long-lived password but not the need to protect the branch it trusts.

## What is still unknown?

- **How the maintainer account was compromised.** Flatt, Endor Labs and Upwind all say they could not confirm it, and the maintainer has made no public statement in the sources reviewed.
- **Who did it.** No vendor attributes the attack. Alphatechs mentions TeamPCP at low confidence; Endor Labs rates a wfx link as weak.
- **How many hosts ran it.** No source gives an infection count, and download figures include mirrors and bots.
- **Windows impact.** Sources disagree on whether Windows wheels of 0.31.2 carried the downloader, and the Windows second stage has not been unpacked.
- **The timeline in detail.** Flatt gives the upload as around 00:27 UTC, the time of the last malicious push; Endor Labs and Upwind give 00:39 UTC for the upload itself.

## The bottom line

The pyxcp supply chain attack shows that a signed, attested PyPI release can still be malware when anyone with push access can trigger publishing. If you use pyxcp, pin 0.31.0, rebuild any host that imported 0.31.1 or 0.31.2, and rotate its secrets. If you maintain a package, make releases depend on tags, tests and a human approval, not just a push.

## Sources

- [Upwind security research team, GitHub issue #351: pyxcp 0.31.1 on PyPI is malicious (with updates)](https://github.com/christoph2/pyxcp/issues/351)
- [GitHub issue #353: Malicious dropper in pyxcp 0.31.1 and 0.31.2](https://github.com/christoph2/pyxcp/issues/353)
- [GMO Flatt Security: Software Supply Chain Attack on pyxcp, Overview and Response Guidance](https://flatt.tech/research/posts/pyxcp-pypi-supply-chain-attack/)
- [Endor Labs: pyxcp 0.31.1, a hijacked maintainer account turned a signed PyPI release into an import-time dropper](https://www.endorlabs.com/learn/pyxcp-0-31-1-a-hijacked-maintainer-account-turned-a-signed-pypi-release-into-an-import-time-dropper)
- [Alphatechs: pyxcp Supply Chain Attack, Malicious 0.31.1 and 0.31.2](https://www.alphatechs.al/post/pyxcp-pypi-supply-chain-attack)
- [Patronum: pyxcp on PyPI, hijacked maintainer account ships a credential stealer](https://patronum.si/blog/pyxcp-pypi-trusted-publishing-compromise)
- [GitHub API: christoph2/pyxcp repository](https://github.com/christoph2/pyxcp)
- [PyPI Stats: pyxcp recent downloads](https://pypistats.org/packages/pyxcp)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
