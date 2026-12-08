---
title: "xrdp 0.10.7: 47 Security Fixes, 3 Pre-Login RCE Bugs"
short_title: "xrdp 0.10.7 fixes"
description: "xrdp 0.10.7 fixes 47 vulnerabilities in the Linux RDP server, including three CVSS 9.8 pre-login RCE bugs. xrdp also stops running as root. What to patch."
date: 2026-12-08
order: 334
image: /assets/images/experimental/xrdp-0-10-7-security-update-47-vulnerabilities.png
image_alt: "xrdp 0.10.7 security update social card: 47 advisories and three pre-login RCE bugs"
tags: [xrdp vulnerability, xrdp 0.10.7, Linux RDP, CVE-2026-54669, CVE-2026-54667, remote desktop security, patch management]
tldr:
  - "xrdp 0.10.7, released on 4 December 2026 by the neutrinolabs/xrdp project, links 47 security advisories: 3 critical, 7 high, 27 medium and 10 low."
  - "The three critical bugs (CVSS 9.8) allow code execution before login, but only when a 'pick your own server' section such as [vnc-any] or [neutrinordp-any] is reachable."
  - "Another advisory lets anyone log in with any password to accounts that have an empty password, including root, on PAM setups that allow it."
  - "xrdp 0.10.7 no longer runs as root, a breaking change the project says was forced by the number of bugs automated tools are finding. xrdp 0.9.x gets no fixes."
faq:
  - q: "What is xrdp 0.10.7?"
    a: "xrdp 0.10.7 is the security release of xrdp, the open-source Remote Desktop Protocol server for Linux and BSD, published on 4 December 2026. It links 47 security advisories and makes the xrdp daemon run as an unprivileged user instead of root."
  - q: "Which xrdp vulnerabilities are critical?"
    a: "Three are rated critical at CVSS 9.8: CVE-2026-54669 and CVE-2026-54667 in the NeutrinoRDP proxy module, and GHSA-8cr2-vv4g-h23f in the VNC module. All three can lead to code execution before login when a section that lets the user choose the target server is enabled."
  - q: "Which xrdp versions are affected?"
    a: "Every advisory in the release affects xrdp up to and including 0.10.6.1. Some start at 0.10.0 or 0.10.2, and the VNC bug and the empty password bug also affect the end-of-life 0.9 series, which will not be fixed upstream."
  - q: "Is the xrdp vulnerability being exploited?"
    a: "No exploitation had been reported as of 8 December 2026. None of the advisories mentions attacks, and no xrdp CVE appears in CISA's Known Exploited Vulnerabilities catalog version 2026.12.07."
  - q: "Is Ubuntu or Debian xrdp vulnerable?"
    a: "Debian's tracker lists bookworm (0.9.21.1) and trixie (0.10.1) as vulnerable and only forky and sid as fixed with 0.10.7-1. Ubuntu's USN-9714-1 of 7 December covers an earlier set of xrdp CVEs and ships fixes through Ubuntu Pro ESM."
  - q: "How do I fix the xrdp vnc-any vulnerability without upgrading?"
    a: "Remove or comment out the [vnc-any] section and any other section with ip=ask in xrdp.ini, then restart xrdp. The advisory says this blocks unauthenticated access to the vulnerable code path."
  - q: "Why does xrdp no longer run as root?"
    a: "The 0.10.7 release notes say the network-facing daemon is too large an attack surface and that many vulnerabilities are being found by automated tools. Packagers must create an xrdp:xrdp user and group or set runtime_user and runtime_group in xrdp.ini."
---

The open-source Linux RDP server xrdp just shipped a release with 47 security advisories attached. Three of them are rated 9.8 and can give an attacker code execution before anyone logs in.

In short: xrdp 0.10.7 is the security release of neutrinolabs/xrdp, the open-source Remote Desktop Protocol server for Linux and BSD, published on 4 December 2026. It fixes 47 vulnerabilities in xrdp 0.10.6.1 and earlier, including CVE-2026-54669, CVE-2026-54667 and GHSA-8cr2-vv4g-h23f, three pre-login remote code execution bugs rated CVSS 9.8. It also stops the xrdp daemon from running as root. No exploitation has been reported, and the 0.9 series that many distributions still ship will not be fixed upstream.

The release notes were the first publication of this batch on 4 December; one low-severity advisory, CVE-2026-69169, went up on 30 November and the rest on 6 December.

* TOC
{:toc}

## What is xrdp and what changed in xrdp 0.10.7?

xrdp is a server that lets Windows Remote Desktop clients, and other RDP clients, log in to a Linux or BSD desktop. The project lives at neutrinolabs/xrdp on GitHub, has about 6,800 stars and 1,800 forks, and is licensed under Apache-2.0. Debian and Ubuntu both package it, so on those systems it is one `apt install xrdp` away.

RDP, the Remote Desktop Protocol, is Microsoft's protocol for remote graphical sessions. It is complex: it carries screen updates, keyboard and mouse input, clipboard data, sound, drive and printer redirection and more, each through its own "virtual channel". Every one of those channels is code that parses data sent by someone else.

xrdp 0.10.7 is a security release first and a feature release second. Its notes list 47 advisories, two hardening changes and one major behaviour change: the main xrdp process no longer runs as root.

<figure>
  <img src="/assets/images/experimental/xrdp-0-10-7-security-update-47-vulnerabilities-key-figures.svg" alt="Four headline figures from xrdp 0.10.7: 47 advisories, 3 critical, 12 pre-auth, no 0.9 fixes" width="1200" height="675" loading="lazy">
  <figcaption>One release, 47 advisories, and nothing for the 0.9 branch many distributions still ship. Data: neutrinolabs/xrdp.</figcaption>
</figure>

### Why xrdp now refuses to run as root

The release notes describe the root change as a defensive measure forced by the large number of security vulnerabilities being found by automated tools. The xrdp process faces the network, so if it runs as root, any memory corruption bug in it is a path to full control of the host.

From 0.10.7 the daemon runs as the user and group set by `runtime_user` and `runtime_group` in `xrdp.ini`, which default to `xrdp`. Packagers or administrators must create that account. The project calls this a breaking change, so expect some upgrades to fail to start until the account exists.

## How many xrdp vulnerabilities were fixed, and how bad are they?

The 47 advisories break down as 3 critical, 7 high, 27 medium and 10 low, based on the severity field of each GitHub advisory. Forty-three have CVE identifiers; four are tracked only by GitHub advisory ID.

<figure>
  <img src="/assets/images/experimental/xrdp-0-10-7-security-update-47-vulnerabilities-severity.svg" alt="Bar chart of xrdp 0.10.7 advisories by severity: 3 critical, 7 high, 27 medium, 10 low" width="1200" height="675" loading="lazy">
  <figcaption>Most of the 47 advisories are medium-severity memory read bugs; the ten critical and high ones are what matter for patch priority. Data: neutrinolabs/xrdp advisories.</figcaption>
</figure>

### The pattern: memory bugs in channel parsing

Most of the bugs are the same kind of mistake. xrdp trusts a length, count or size field in a message and then reads or writes past the end of a buffer.

| Bug type (from advisory titles) | Count |
|---|---|
| Out-of-bounds read | 22 |
| Heap buffer overflow or heap memory corruption | 8 |
| NULL pointer dereference or write | 6 |
| Secrets left in memory or written to swap | 4 |
| Other (authentication, privilege separation, integer and allocation bugs) | 7 |

An out-of-bounds read means the program reads memory it should not; at worst it leaks small pieces of data or crashes. A heap buffer overflow means it writes past the end of a buffer on the heap, which can let an attacker run code. Twenty-six of the 47 advisories are in xrdp-chansrv, the helper that handles the clipboard, sound and drive redirection channels after login.

### Pre-login versus post-login bugs

Twelve advisories are labelled pre-auth, meaning an attacker who can reach the RDP port can trigger them without an account. Most of those are crashes or small memory reads in the graphics pipeline (EGFX), display control and dynamic virtual channel code.

The xrdp-chansrv bugs need a logged-in session. The advisories say xrdp-chansrv runs with the privileges of the logged-in user, so those bugs mainly matter on shared multi-user systems.

## Which are the critical xrdp bugs?

The three critical advisories all score CVSS 9.8, and all three share one condition: the attacker must be able to point xrdp at a server they control.

| Advisory | Component | What the advisory says | Condition |
|---|---|---|---|
| GHSA-8cr2-vv4g-h23f (no CVE yet) | VNC module | Unvalidated screen update and clipboard data from a VNC server can read and corrupt heap memory | `[vnc-any]` enabled |
| CVE-2026-54669 | NeutrinoRDP proxy | Pointer color depth not checked, heap overflow | NeutrinoRDP built and `[neutrinordp-any]` reachable |
| CVE-2026-54667 | NeutrinoRDP proxy | Integer overflow in cached bitmap size, heap overflow | NeutrinoRDP built and `[neutrinordp-any]` reachable |

### How the vnc-any bug works

The `[vnc-any]` login section turns xrdp into a proxy: the person connecting types in the address of any VNC server, and xrdp connects to it on their behalf. The advisory explains that an unauthenticated attacker can choose their own malicious VNC server, which then sends malformed data back to xrdp.

<figure>
  <img src="/assets/images/experimental/xrdp-0-10-7-security-update-47-vulnerabilities-vnc-any-path.svg" alt="Five-step flow showing how the xrdp vnc-any bug is reached from an unauthenticated RDP connection" width="1200" height="675" loading="lazy">
  <figcaption>The attacker never logs in: xrdp itself connects out to the attacker's server and trusts what comes back. Data: xrdp advisory GHSA-8cr2-vv4g-h23f.</figcaption>
</figure>

The advisory says this can lead to remote code execution before login, with the privileges of the xrdp process, which is root on some distributions. It affects xrdp 0.9.17 through 0.10.6.1. `[vnc-any]` was enabled in the default configuration from 0.9.17 to 0.10.6 and was switched off by default in 0.10.6.1, but the advisory warns that upgraded systems may still have it on.

This is the second critical vnc-any bug in five months. In July 2026, CVE-2026-41252 (GHSA-w5vg-6qmv-j63j), a heap overflow in the same mode's color map handling, was fixed in 0.10.6.1. That is why 0.10.6.1 turned the section off.

### The NeutrinoRDP proxy bugs

NeutrinoRDP is an optional module that lets xrdp proxy to another RDP server. Both NeutrinoRDP advisories say the module is not built by default and needs the `--enable-neutrinordp` configure option. The `[neutrinordp-any]` section is still present, uncommented, in the 0.10.7 sample `xrdp.ini`, so whether you are exposed depends on how your package was built.

## The empty password bug: GHSA-3rww-h298-82rx

The most practical issue may be a high-severity one rated CVSS 8.1. The advisory says xrdp-sesman, the session manager, did not ask PAM to reject accounts with an empty password.

PAM, Pluggable Authentication Modules, is the Linux framework that checks passwords. If the PAM configuration allows empty passwords (for example `pam_unix` with the `nullok` option) and any account has an empty password, the advisory says a remote attacker can log in to that account over RDP with any password. Because `AllowRootLogin` is on by default, that includes root if root has no password.

Systems where every account that can log in has a password are not affected. The 0.9 series is affected too and will not be fixed.

### Privilege separation: CVE-2026-76814

CVE-2026-76814 (high, 7.4) covers xrdp 0.10.2 to 0.10.6.1. When xrdp dropped privileges, the listening process and the per-connection processes ran as the same user, so an attacker who took over one connection could interfere with the main process. The advisory says, combined with another bug, this could let an attacker take over the RDP port or capture the credentials of users who connect later. In 0.10.7, privileges are dropped only in the per-connection process.

## Who is affected? Checking your xrdp exposure

Every advisory in the release covers xrdp up to 0.10.6.1. The question is what your distribution ships and whether it has backported fixes.

| Distribution | xrdp version | Status for the 0.10.7 advisories |
|---|---|---|
| Debian sid and forky | 0.10.7-1 | Fixed, per Debian security tracker |
| Debian 13 trixie | 0.10.1-3.1+deb13u2 | Listed as vulnerable |
| Debian 12 bookworm | 0.9.21.1-1+deb12u3 | Listed as vulnerable |
| Ubuntu 26.04 / 24.04 / 22.04 | 0.10.1 / 0.9.24 / 0.9.17 based | USN-9714-1 fixes an older set of CVEs via Ubuntu Pro ESM |

Debian tracks all the 0.10.7 advisories under Debian bug 1156377. Ubuntu's USN-9714-1, published on 7 December, covers 17 earlier xrdp CVEs, including CVE-2026-41252, and its fixed packages carry `+esm` versions, which means they come through Ubuntu Pro.

### How to check a host

1. Run `xrdp --version` or check your package manager for the installed version.
2. Look in `/etc/xrdp/xrdp.ini` for any uncommented section with `ip=ask`, especially `[vnc-any]` and `[neutrinordp-any]`.
3. Check whether the xrdp process runs as root with `ps -o user,cmd -C xrdp`.
4. Check `/etc/pam.d/` for `nullok` and look for accounts with empty passwords.
5. Confirm whether TCP 3389 is reachable from the internet or from untrusted networks.

<figure>
  <img src="/assets/images/experimental/xrdp-0-10-7-security-update-47-vulnerabilities-timeline.svg" alt="Timeline of xrdp 0.10.6.1 in July to the 0.10.7 release and Ubuntu notice in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Five months separate the first vnc-any fix from a release that fixes 47 more bugs. Data: xrdp, Debian, Ubuntu.</figcaption>
</figure>

## Is the xrdp vulnerability exploited? Is there a public exploit?

No exploitation has been reported. None of the 47 advisories mentions attacks, and CISA's Known Exploited Vulnerabilities catalog, version 2026.12.07, lists no xrdp entry. I found no public proof-of-concept exploit for the three critical bugs.

That can change fast. The advisories name the vulnerable code paths in detail, and the release notes themselves point at automated tools finding bugs at scale. Anyone who can diff 0.10.6.1 against 0.10.7 sees exactly what was fixed.

## How do you detect attacks on xrdp?

Neither the project nor the distributions publish indicators of compromise or ATT&CK mappings for these bugs. The signals below follow from how the advisories describe each bug.

### Logs and process telemetry

- **Crashes.** Most pre-auth bugs crash the xrdp process for one connection. Watch the system journal and `/var/log/xrdp.log` for segmentation faults in `xrdp` or `xrdp-chansrv`, especially repeated ones from the same source address.
- **Outbound connections from xrdp.** The vnc-any and NeutrinoRDP bugs need xrdp to connect out to an attacker's server. An xrdp process connecting to an external address on a VNC (5900-range) or RDP port is a strong signal.
- **Unexpected child processes.** A shell or download tool spawned by `xrdp` or `xrdp-sesman` is not normal behaviour.
- **Logins with empty passwords.** Review `xrdp-sesman.log` and auth logs for successful logins to accounts with no password, root in particular.

### Relevant ATT&CK techniques

My mapping, not one the sources publish: T1190 (Exploit Public-Facing Application) for the pre-login bugs, T1133 (External Remote Services) and T1021.001 (Remote Desktop Protocol) for access over RDP, T1078 (Valid Accounts) for empty-password logins, and T1068 (Exploitation for Privilege Escalation) for CVE-2026-79934, where a local user's X server can overflow a buffer in the more privileged xrdp process.

## What should defenders do now?

1. **Upgrade to xrdp 0.10.7** where your distribution offers it, or build from the official release. Create the `xrdp` user and group first so the service starts.
2. **Disable `[vnc-any]`, `[neutrinordp-any]` and any section with `ip=ask`** in `xrdp.ini` if you cannot upgrade. The advisory says this closes the unauthenticated path to the critical VNC bug.
3. **Remove `nullok`** from the PAM stack xrdp uses, set passwords on every account, and set `AllowRootLogin=false` in `sesman.ini`.
4. **Take xrdp off the internet.** Put it behind a VPN or an SSH tunnel, or restrict TCP 3389 to known addresses.
5. **Plan off xrdp 0.9.x.** The project says the 0.9 series is end of life; distribution backports are the only fix there.
6. **Keep `fork=true`**, the default. Several advisories note that with forking off, a single crash stops the whole service.
7. **Restart xrdp after patching** and confirm the daemon now runs as a non-root user.

## How does this compare with other remote access bugs?

xrdp's volume of advisories is unusual for the project. Since 2020, its busiest month was December 2022 with 10 advisories; April and July 2026 had 8 and 9.

<figure>
  <img src="/assets/images/experimental/xrdp-0-10-7-security-update-47-vulnerabilities-history.svg" alt="Bar chart of xrdp security advisories by publication month, with December 2026 far above earlier months" width="1200" height="675" loading="lazy">
  <figcaption>December 2026 alone has more xrdp advisories than the project's earlier record months combined. Data: neutrinolabs/xrdp advisories by publication month.</figcaption>
</figure>

Compared with other recent remote access bugs covered here:

| Case | Product | What an attacker gets | Condition | Exploited? |
|---|---|---|---|---|
| xrdp 0.10.7 batch | xrdp 0.10.6.1 and earlier | Possible pre-login code execution | An `ip=ask` section is enabled | Not reported |
| [TeamViewer CVE-2026-125690](/experimental/teamviewer-vulnerability-cve-2026-125690-rce/) | TeamViewer clients | Code execution, CVSS 10.0 | Unpatched client | No sign, per TeamViewer |
| [OpenSSH sshole](/experimental/openssh-sshole-cve-2026-123158-alpine-musl/) | OpenSSH on musl, no PAM | Login to locked accounts | Musl builds such as Alpine | Yes, in CISA KEV |
| [Netkit telnetd CVE-2026-141380](/experimental/netkit-telnetd-cve-2026-141380/) | Debian-built telnetd | Pre-auth root shell | One attacker-writable file | Not reported at the time |

The xrdp case stands out because the worst bugs need a non-default proxy section. That makes it less urgent than a bug in default settings, but the vnc-any section was a default for years, so upgraded machines are the ones to check.

The release also fits a wider trend. The project credits one researcher, the-deniss, on 37 of the 47 advisories, and the notes blame automated tools for the flood. That echoes the pattern in [Anthropic's AI-found logic bugs](/experimental/anthropic-logic-bugs-ai-ebpf-macos-rust/): parsers that were reviewed for years are now being searched much faster.

## What is still unknown?

- **Exploitability in practice.** The advisories say "can lead to" code execution. No public exploit shows it.
- **How many servers expose vnc-any.** No scan data has been published.
- **Distribution backports.** Debian lists stable releases as vulnerable, and Ubuntu's latest notice predates the 0.10.7 fixes. It is unclear when 0.9.x and 0.10.1 packages will get them.
- **The GHSA-only advisories.** Four advisories, including the critical VNC bug and the empty password bug, had no CVE at publication.
- **Which tools found the bugs.** The release notes mention automated tools without naming them.

## The bottom line

xrdp 0.10.7 fixes 47 vulnerabilities, and three of them allow code execution before login when xrdp is allowed to connect to a server the user chooses. Upgrade, remove every `ip=ask` section, and keep RDP off the open internet. If your distribution still ships xrdp 0.9.x, treat it as unsupported software.

## Sources

- [neutrinolabs/xrdp: Release notes for v0.10.7](https://github.com/neutrinolabs/xrdp/releases/tag/v0.10.7)
- [xrdp advisory GHSA-8cr2-vv4g-h23f: Pre-Auth Heap Memory Corruption in xrdp VNC Module](https://github.com/neutrinolabs/xrdp/security/advisories/GHSA-8cr2-vv4g-h23f)
- [xrdp advisory GHSA-4c86-mwc9-88c2 (CVE-2026-54669)](https://github.com/neutrinolabs/xrdp/security/advisories/GHSA-4c86-mwc9-88c2)
- [xrdp advisory GHSA-gg96-2xx4-74mq (CVE-2026-54667)](https://github.com/neutrinolabs/xrdp/security/advisories/GHSA-gg96-2xx4-74mq)
- [xrdp advisory GHSA-3rww-h298-82rx: Empty Passwords Accepted by xrdp-sesman](https://github.com/neutrinolabs/xrdp/security/advisories/GHSA-3rww-h298-82rx)
- [xrdp advisory GHSA-5284-rgfh-4w63 (CVE-2026-76814)](https://github.com/neutrinolabs/xrdp/security/advisories/GHSA-5284-rgfh-4w63)
- [xrdp advisory GHSA-w5vg-6qmv-j63j (CVE-2026-41252)](https://github.com/neutrinolabs/xrdp/security/advisories/GHSA-w5vg-6qmv-j63j)
- [xrdp security advisories list](https://github.com/neutrinolabs/xrdp/security/advisories)
- [Debian security tracker: xrdp](https://security-tracker.debian.org/tracker/source-package/xrdp)
- [Ubuntu USN-9714-1: xrdp vulnerabilities](https://ubuntu.com/security/notices/USN-9714-1)
- [CISA Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
