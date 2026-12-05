---
title: "Anthropic Logic Bugs: AI Found 100+ eBPF Verifier Flaws"
short_title: "Anthropic Logic Bugs"
description: "Anthropic's logic bugs research: Claude found 11 of 21 known bugs with no hints, plus a macOS root flaw and over 100 Linux eBPF verifier bugs."
date: 2026-12-05
order: 308
image: /assets/images/experimental/anthropic-logic-bugs-ai-ebpf-macos-rust.png
image_alt: "Anthropic logic bugs research results for eBPF, macOS, Rust and Caliptra"
tags: [Anthropic logic bugs, AI vulnerability discovery, eBPF verifier, CVE-2026-43783, CVE-2026-98041, Rust compiler, offensive AI]
tldr:
  - "On 2 December 2026 Anthropic's Frontier Red Team published 'Finding logic bugs without general-purpose bug oracles', testing four ways to make Claude find bugs that crash nothing and trip no sanitizer."
  - "With only source code and no hints, plain agentic code review with Claude Mythos 5 rediscovered 11 of 21 historical logic bugs; fuzzing and symbolic execution with LLM-written checks found none."
  - "The same methods found new flaws: a root escalation in the macOS Finder helper (CVE-2026-43783, fixed in macOS Tahoe 26.6), a secure boot bypass in Caliptra (CVE-2026-11835) and over a hundred Linux eBPF verifier soundness bugs, including CVE-2026-98041."
  - "Defenders should patch macOS and the kernel, restrict unprivileged eBPF, and try the two simple techniques on their own code before buying new tooling."
faq:
  - q: "What did Anthropic publish about logic bugs?"
    a: "On 2 December 2026 Anthropic's Frontier Red Team published a research post titled 'Finding logic bugs without general-purpose bug oracles'. It compares four ways of using Claude to find logic bugs and reports new flaws in macOS, the Linux eBPF verifier, the Rust compiler and the Caliptra root of trust."
  - q: "What is a logic bug?"
    a: "A logic bug is a flaw where software runs without crashing but breaks one of the rules it is supposed to follow, such as checking a signature before running firmware. Because nothing crashes, memory sanitizers and ordinary fuzzers usually miss them."
  - q: "What is CVE-2026-43783?"
    a: "CVE-2026-43783 is a macOS privilege escalation in DesktopServicesHelper, the root helper Finder uses. Anthropic says any local user could take ownership of files not protected by SIP and get a root shell. Apple fixed it in macOS Tahoe 26.6."
  - q: "What is CVE-2026-98041 in the Linux eBPF verifier?"
    a: "CVE-2026-98041 is a Linux kernel eBPF verifier bug where a 64-bit null-check rule was wrongly applied to 32-bit comparisons, so the verifier skipped checking a branch the program really takes. Anthropic says it allowed local privilege escalation from userspace."
  - q: "How many bugs did Claude find in the eBPF verifier?"
    a: "Anthropic says the informal correctness proof technique found over a hundred soundness bugs in the Linux eBPF verifier, all reported, with maintainers patching them over the past few months. Only CVE-2026-98041 is described in detail."
  - q: "Which technique worked best for finding logic bugs with AI?"
    a: "Agentic code review, simply pointing a Claude agent at the source with the ability to run inputs, found the most bugs with no hints (11 of 21). Informal correctness proofs found 8 blind and all 21 when told which rule was broken."
  - q: "Is the Rust compiler bug a security vulnerability?"
    a: "Anthropic says the several dozen Rust type-safety issues are bugs and not security vulnerabilities, although they could let type confusion into code that looks safe. The featured case is tracked as rust-lang/rust issue 160525, which was still open when we checked."
  - q: "Can attackers use the same AI techniques?"
    a: "The research does not discuss misuse. The methods are ordinary agent prompting and code review, so defenders should assume capable attackers can do the same and shorten their patch cycles for logic flaws accordingly."
---

A Claude agent read the Linux kernel's eBPF verifier and came back with over a hundred soundness bugs, one of them a local root escalation. The same research turned up a macOS flaw that let any local user, even the "nobody" account, take over files and get a root shell.

In short: Anthropic's logic bugs research, published on 2 December 2026 by its Frontier Red Team, shows that the simplest approach, an AI agent reviewing source code, finds logic bugs that fuzzers and symbolic execution miss, and that it has already produced real CVEs in macOS (CVE-2026-43783), Linux (CVE-2026-98041) and the Caliptra root of trust (CVE-2026-11835). The story first became public with Anthropic's post on 2 December; Help Net Security covered it on 4 December. The individual CVEs were published quietly between August and September 2026 without the research behind them.

* TOC
{:toc}

## What did Anthropic publish?

Anthropic published a research post titled "Finding logic bugs without general-purpose bug oracles" on 2 December 2026. The authors are Marius Fleischer, Alex Matrosov, Nicholas Carlini and Milad Nasr of Anthropic's Frontier Red Team, the group that tests what Claude models can do in security.

The post asks one question: can a language model find bugs that do not crash anything? It answers with a benchmark of 21 old bugs, a comparison of four techniques, a comparison of nine Claude models and four previously unknown flaws in widely used software.

Anthropic's own summary is that recent models are "capable of identifying logic bugs without human guidance or specialized tooling."

### What is a logic bug?

A logic bug is a flaw where a program keeps running but breaks one of the rules it is meant to follow. Those rules are called invariants: for example, "firmware must be verified before it runs" or "only the owner of an iCloud file may change its permissions."

### What is a bug oracle, and why does it matter?

A bug oracle is an automated check that recognises wrong behaviour, such as a crash or an invalid memory access. Memory sanitizers are oracles that work on any program, because reading freed memory is always wrong. Logic bugs have no such universal signal. Each program has its own invariants, usually unwritten, so finding them has relied on human code review, which Anthropic notes does not scale.

## How did Anthropic test AI on logic bugs?

Anthropic built a benchmark of 21 historical logic bugs, all since patched, taken from the change history of four open-source projects: SQLite (9 bugs), image-png (8), zstd (3) and brotli (1). They were disclosed between 2016 and 2026.

For each bug the model received only the unpatched source code. To score, it had to submit an input that made the unpatched and the patched versions behave differently. Each technique ran three times per bug, with up to 1,000 inputs per run and no feedback during the run.

There were two settings:

- **Blind:** the model gets no information about the bug and must work out the broken rule from the code alone, close to fully autonomous bug hunting.
- **Informed:** the model is told which invariant is violated, as a human researcher might supply it.

### The four techniques

1. **LLM oracles for fuzzing.** The model writes assert statements for a coverage-guided fuzzer, which then ran for eight hours.
2. **LLM-driven symbolic execution.** The model writes a harness and asserts for a symbolic execution engine, a tool that explores code paths mathematically and asks a solver for an input that breaks an assert.
3. **Agentic code review.** A Claude agent gets the source code and can run test inputs against the compiled program, much like using Claude Code on a repository.
4. **Informal correctness proofs.** The agent writes a plain-language proof that the code obeys a property, then turns every claim it cannot back up from the code into a test input.

<figure>
  <img src="/assets/images/experimental/anthropic-logic-bugs-ai-ebpf-macos-rust-proof-method.svg" alt="Four-step flow showing how an informal correctness proof turns weak claims into test inputs." width="1200" height="675" loading="lazy">
  <figcaption>The proof does not need to be correct; its weak steps point to where the bugs are. Data: Anthropic.</figcaption>
</figure>

## Which technique found the most logic bugs?

The simplest ones won. With Claude Mythos 5 in the blind setting, agentic code review rediscovered 11 of the 21 bugs and informal correctness proofs found 8. Fuzzing and symbolic execution with LLM-written checks found none. The post sums it up in two words: "Simplicity wins."

| Technique | Blind (of 21) | Informed (of 21) |
|---|---|---|
| LLM oracles for fuzzing | 0 | 1 |
| LLM-driven symbolic execution | 0 | 13 |
| Agentic code review | 11 | 20 |
| Informal correctness proofs | 8 | 21 |

<figure>
  <img src="/assets/images/experimental/anthropic-logic-bugs-ai-ebpf-macos-rust-techniques.svg" alt="Bar chart of benchmark bugs found by each AI technique in blind and informed settings." width="1200" height="675" loading="lazy">
  <figcaption>Agentic code review and informal proofs lead in both settings; fuzzing barely registers. Data: Anthropic.</figcaption>
</figure>

### Why the informed numbers need a footnote

The informed results look strong for symbolic execution, but Anthropic says the 13 bugs were spotted by the model while reading the source to write harnesses. The solver itself confirmed only 2 and found nothing the model had not already seen.

The same applies to a fuzzing variant that let the model control seeds and harnesses. It found 15 of 21 in the informed setting, but Anthropic says every one came from the model spotting the bug and steering the fuzzer to it. In both cases the value came from the model reading code, not from the classic tool.

### The real bottleneck is the hypothesis

The gap between blind and informed is the important finding. When told which rule is broken, the best techniques find 20 or 21 of 21 bugs. When left to guess, they find about half. Anthropic's conclusion is that testing an invariant is easy and forming the right hypothesis from source alone is the hard part.

## Do newer Claude models find more logic bugs?

Yes, by a wide margin. In blind agentic code review, Claude Sonnet 4.5 found 1 benchmark bug and Claude Opus 4.5 found 5, while Claude Mythos 5.2 found 15.

<figure>
  <img src="/assets/images/experimental/anthropic-logic-bugs-ai-ebpf-macos-rust-models.svg" alt="Bar chart of logic bugs found in blind agentic code review by seven Claude models." width="1200" height="675" loading="lazy">
  <figcaption>Blind rediscovery rose from 1 to 15 of 21 bugs across model generations. Data: Anthropic.</figcaption>
</figure>

The difference is larger outside the benchmark. While working on the 21 targets, the models also reported other verified bugs. Claude Mythos 5.2 reported 241, of which Anthropic classes 216 as logic bugs. The Claude 4.5 models reported 17 to 18, mostly specification-conformance issues. Anthropic reads the trendline as a sign that future models will find logic bugs fully on their own.

### Did the models just remember the answers?

Anthropic tested this by asking each model about the 21 bugs in a plain chat, with no source code. The Claude 4.5 models remembered none. Opus 5 and later remembered 8 to 10 of the 10 bugs disclosed between 2016 and 2024, but at most 1 of the 11 newer ones.

To control for this, Anthropic reports separately the nine bugs that no model remembers. Older models found 0 or 1 of them; Opus 5 and later found 2 to 5. Anthropic also notes that memory was neither necessary nor sufficient: Opus 4.5 rediscovered 4 old bugs it did not remember, and one SQLite bug most new models remember was never rediscovered blind.

## What new vulnerabilities did Claude find?

The experiments found 316 unique bugs beyond the benchmark, all in outdated versions of the targets. Replaying them on current versions showed 189 already fixed or known to maintainers; Anthropic says it is reporting the remaining 127. Separately, the team pointed the two winning techniques at new targets and found four previously unknown flaws.

<figure>
  <img src="/assets/images/experimental/anthropic-logic-bugs-ai-ebpf-macos-rust-key-numbers.svg" alt="Four headline numbers from Anthropic logic bugs research: 316, 189, 127 and over 100 eBPF bugs." width="1200" height="675" loading="lazy">
  <figcaption>Most extra bugs were already fixed upstream, but 127 are new reports and the eBPF work alone passed 100. Data: Anthropic.</figcaption>
</figure>

### CVE-2026-43783: macOS DesktopServicesHelper root escalation

DesktopServicesHelper is a root helper that Finder uses for actions the user cannot do alone, such as repairing permissions on iCloud Drive items. Anthropic says the helper treated any sandboxed caller as trusted, and any process can sandbox itself with one unprivileged call. Its permission-repair request then handed ownership of caller-supplied paths to the caller without checking they were inside iCloud.

The result, per Anthropic: any local user, including "nobody", could take ownership of any file not protected by System Integrity Protection and use that to get a root shell without a password. Agentic code review found it.

Apple's own wording, as recorded in the NVD entry, is different: it describes a race condition fixed with improved locking, notes that a malicious app may gain root, and lists the fix in macOS Tahoe 26.6. The two descriptions may cover the same flaw from different angles; neither source reconciles them.

### CVE-2026-98041: Linux eBPF verifier, local privilege escalation

The eBPF verifier is the part of the Linux kernel that checks small programs loaded from userspace before they run in the kernel. The informal proof technique found over a hundred soundness bugs in it, meaning cases where the verifier approves something unsafe.

In the example Anthropic details, the verifier knows a pointer to a map value is never zero, so it treats "pointer is not zero" as always true. That rule was also applied to 32-bit comparisons, where only the low half of the pointer is checked and can be zero. The verifier then assumed one branch was always taken and never checked the other, which the program actually runs. Anthropic says this allowed local privilege escalation. The NVD entry, published 25 September 2026, describes the fix as stopping prediction of 32-bit pointer-versus-zero comparisons.

### CVE-2026-11835: Caliptra secure boot bypass

Caliptra is an open-source silicon root of trust written in Rust; the `chipsalliance/caliptra-sw` repository is Apache-2.0 licensed. Agentic code review found a time-of-check to time-of-use bug, a flaw where data changes between the moment it is checked and the moment it is used. The ROM verified firmware in a staging area, then read the same area again to load it, so a compromised component on the same chip could swap the image in between. The fix (commit 0d04a926, dated 14 May 2026) adds a digest check after loading.

### Rust compiler: several dozen type-safety issues

Asked to prove that safe Rust is type-safe, the proof technique surfaced several dozen issues. The featured one is a program the compiler accepts that uses freed stack memory, tracked as rust-lang/rust issue 160525. On GitHub it is labelled I-unsound and P-high and was still open when we checked. Anthropic stresses these are bugs, not security vulnerabilities.

<figure>
  <img src="/assets/images/experimental/anthropic-logic-bugs-ai-ebpf-macos-rust-timeline.svg" alt="Timeline from the Caliptra CVE in August 2026 to Anthropic's research post in December." width="1200" height="675" loading="lazy">
  <figcaption>The fixes shipped months before the research explained where they came from. Data: NVD, GitHub, Anthropic, Help Net Security.</figcaption>
</figure>

## Who is affected and how do you check exposure?

| Flaw | Affected | Fixed in | Who can exploit |
|---|---|---|---|
| CVE-2026-43783 | macOS before Tahoe 26.6 | macOS Tahoe 26.6 | Any local user or app |
| CVE-2026-98041 | Linux kernels with the flawed eBPF rule | Commit e51179a4e0; check your distro | Local program that can load eBPF |
| CVE-2026-11835 | Caliptra ROM in subsystem mode | Commit 0d04a926 | Compromised component on the same chip |
| Rust issue 160525 | Rust compiler | Not yet fixed | Not a security issue per Anthropic |

For macOS, check the build with `sw_vers` or your MDM inventory and flag anything below Tahoe 26.6. For Linux, search your distribution's security tracker for CVE-2026-98041, and treat the other eBPF fixes from recent months as part of the same batch even where they lack a CVE.

## How do you detect exploitation of these bugs?

Logic bugs leave few crash traces, so detection has to watch the effect, not the bug. Anthropic publishes no indicators or MITRE ATT&CK mapping; the nearest technique is T1068, Exploitation for Privilege Escalation (our mapping).

- **macOS:** in Endpoint Security or EDR telemetry, alert on ownership changes to system files outside SIP, such as files under `/etc/pam.d/`, made by DesktopServicesHelper on behalf of a non-admin user. A change of owner on `su` or `sudo` configuration is a strong signal.
- **Linux eBPF:** audit `bpf()` system calls that load programs from non-root processes, and watch for a process that loads eBPF and soon after gains root. Unexpected programs listed by `bpftool prog show` on servers that do not use eBPF tooling deserve a look.
- **Firmware:** for Caliptra-based platforms, compare measured boot values (PCR0 and PCR1) and attestation results against known-good firmware, and ask the hardware vendor which ROM revision ships.

## What should defenders do now?

1. **Update macOS** to Tahoe 26.6 or later on every Mac, and confirm through MDM rather than trusting user prompts.
2. **Patch Linux kernels** using your distribution's fix for CVE-2026-98041, and schedule regular kernel updates, since over a hundred eBPF verifier fixes landed in recent months.
3. **Restrict unprivileged eBPF** where it is not needed by setting `kernel.unprivileged_bpf_disabled` to 1 or 2, which removes the easiest route to verifier bugs for normal users.
4. **Ask hardware vendors** whether their Caliptra-based parts include the May 2026 ROM fix.
5. **Try the two winning techniques on your own code.** Anthropic recommends defenders start with agentic code review and informal correctness proofs before investing in specialised tooling. Give the agent the invariants you already know; the informed results show that is where it is strongest.
6. **Write down your invariants.** Security rules that live only in developers' heads are exactly what both human and AI reviewers struggle to test.

## How does this compare with earlier AI bug-hunting work?

Earlier public cases of AI vulnerability research focused mostly on memory-safety bugs or on turning known patches into exploits, as with the [exploit_agent framework that turns patches into exploits](/experimental/exploit-agent-ai-turns-patches-into-exploits/). Anthropic's own earlier work on [lattice cryptography papers found by a Claude model](/experimental/anthropic-lattice-cryptography-attack-ml-kem/) was mathematics, not code.

| Case | Focus | Bug class | Setup |
|---|---|---|---|
| Anthropic logic bugs (Dec 2026) | Finding new bugs | Logic and soundness | Plain agent, optional invariants |
| exploit_agent (GTIG, Nov 2026) | Patch to exploit | Already patched bugs | Attacker framework on a staging server |
| Horizon3 and Rejetto HFS | One product | Weak random numbers | Mythos in a custom harness |

The difference is the bug class. Memory errors have universal oracles; logic bugs do not. Showing that a plain agent beats tools built around oracles is the post's real contribution. For other examples, see how [Horizon3 used Mythos on Rejetto HFS](/experimental/rejetto-hfs-cve-2026-61500-session-forgery/) and the [Vidoc researchers' work with OpenAI Codex](/experimental/vidoc-openai-codex-ai-security-model/).

## What does the research not tell us?

- **False positives.** The post gives no false-positive rate. An LLM judge verified and deduplicated findings, but how many wrong reports were filtered is not stated.
- **Which model found the zero-days.** The four new flaws are credited to techniques, not to a named model.
- **The 127 open reports.** There is no breakdown by project or severity.
- **The macOS description.** Anthropic calls CVE-2026-43783 an authorisation flaw; Apple's advisory text calls it a race condition. Neither explains the difference.
- **Small benchmark.** 21 bugs is a small sample, and Anthropic says its grader did not verify that a valid input always meant correct reasoning.
- **Misuse.** The post does not discuss how attackers might use the same methods or what safeguards apply.

## Is AI logic bug hunting a solved problem?

No. The blind results top out at 15 of 21 for the best model, and Anthropic says even recent models still benefit from humans supplying invariants. Independent outlets have so far only summarised the post; no outside group has reproduced the benchmark. What is proven is narrower and still significant: plain agents found real, patched vulnerabilities in mature, audited code that classic tools missed.

## The bottom line

Anthropic's logic bugs research shows that the cheapest technique, an AI agent reading code, now finds bugs that fuzzers cannot see, and it has already produced patched root escalations in macOS and Linux. Patch to macOS Tahoe 26.6 and current kernels, lock down unprivileged eBPF, and start giving your own code's rules to an agent before an attacker does.

## Sources

- Anthropic, [Finding logic bugs without general-purpose bug oracles](https://www.anthropic.com/research/finding-logic-bugs) (2 December 2026)
- Help Net Security, [Anthropic's AI bug tests uncover previously undisclosed flaws in macOS, Linux and Rust](https://www.helpnetsecurity.com/2026/12/04/anthropic-software-logic-bug-detection/) (4 December 2026)
- NVD, [CVE-2026-43783](https://nvd.nist.gov/vuln/detail/CVE-2026-43783)
- NVD, [CVE-2026-98041](https://nvd.nist.gov/vuln/detail/CVE-2026-98041)
- NVD, [CVE-2026-11835](https://nvd.nist.gov/vuln/detail/CVE-2026-11835)
- GitHub, [rust-lang/rust issue 160525](https://github.com/rust-lang/rust/issues/160525)
- GitHub, [chipsalliance/caliptra-sw commit 0d04a926](https://github.com/chipsalliance/caliptra-sw/commit/0d04a926d90334d57a1c61975fd57caaac35719c)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
