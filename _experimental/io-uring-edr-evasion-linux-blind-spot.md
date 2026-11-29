---
title: "io_uring EDR Evasion: The Linux Blind Spot, Explained"
short_title: "io_uring EDR Evasion"
description: "io_uring EDR evasion lets Linux malware read files and open sockets with no syscall trail. DeepSec 2026 research adds fileless loading. How to detect it."
date: 2026-11-29
order: 106
image: /assets/images/experimental/io-uring-edr-evasion-linux-blind-spot.png
image_alt: "io_uring EDR evasion routes Linux file and network activity around syscall-based monitoring"
tags: [io_uring EDR evasion, Linux security, EDR, eBPF, red team tools, threat detection, DeepSec 2026]
tldr:
  - "io_uring is a Linux kernel interface for asynchronous I/O that works through memory rings shared with the kernel. Work submitted through it does not show up as the usual per-action system calls, so EDR tools that watch syscalls can miss it."
  - "At DeepSec 2026 on 19 November, Massimo Bertocchi presented a chain of hook mapping, a fileless ELF packer and io_uring-only post-exploitation that, according to his abstract, leaves no syscall traces for ptrace, seccomp-bpf audit or tracepoint monitors."
  - "The idea is not new. ARMO's 2025 Curing rootkit ran entirely on io_uring and, in ARMO's tests, went undetected by Falco and Microsoft Defender for Endpoint on Linux, while SentinelOne told ARMO it was not affected."
  - "Defenders can restrict io_uring with the kernel.io_uring_disabled sysctl or seccomp, alert on unexpected ring creation, and prefer sensors built on LSM hooks (KRSI) over pure syscall hooks."
faq:
  - q: "What is io_uring EDR evasion?"
    a: "It is a technique where malware performs file and network operations through Linux's io_uring interface instead of individual system calls. Security tools that only watch system calls see the ring being set up but not the reads, writes and connections that follow."
  - q: "What is io_uring?"
    a: "io_uring is a Linux kernel API for asynchronous I/O, present since Linux 5.1. An application places requests in a submission ring shared with the kernel and collects results from a completion ring, which avoids a system call per operation."
  - q: "Which security tools miss io_uring activity?"
    a: "In ARMO's April 2025 tests, Falco and Microsoft Defender for Endpoint on Linux did not detect its io_uring rootkit. Tetragon can see it only if users write policies on the right kernel hooks, and SentinelOne told ARMO its agent was not affected. Results for other products were not published."
  - q: "What was the DeepSec 2026 io_uring talk about?"
    a: "Massimo Bertocchi's talk 'The Linux Evasion Stack' chained three techniques against Linux EDR: mapping which library functions are hooked, loading a packed ELF payload in memory, and routing all later activity through io_uring. He also presented an eBPF detection framework for the same techniques."
  - q: "Is the DeepSec io_uring toolkit public?"
    a: "The talk abstract says both the offensive toolkit and the detection framework are released as open source. A GitHub search on 29 November 2026 did not find a public repository, so its release could not be confirmed."
  - q: "How do I disable io_uring on Linux?"
    a: "Set the kernel.io_uring_disabled sysctl to 2 to block new io_uring instances for all processes, or to 1 to allow only privileged processes or members of io_uring_group. Existing rings keep working, so set it early at boot."
  - q: "Do containers block io_uring by default?"
    a: "Docker's default seccomp profile blocks the io_uring system calls since a change merged in November 2023, which synced it with containerd's default profile. Containers run with custom or unconfined seccomp profiles may still allow it."
  - q: "How can defenders detect io_uring-based malware?"
    a: "Alert when processes that never used io_uring start creating rings, use sensors that attach to LSM hooks through KRSI rather than only syscalls, and watch outcomes such as memfd-backed executions, mass file changes and new outbound connections."
---

A Linux program can open a file, read it, write it back encrypted and talk to a server without making the system calls most Linux EDR products watch. That is not a bug in one product: it is how the kernel's io_uring interface is designed, and offensive researchers keep showing what it means for detection.

In short: io_uring EDR evasion means doing an attack's file and network work through Linux's shared-memory I/O rings, so syscall-based sensors never see the individual actions. At DeepSec 2026, researcher Massimo Bertocchi chained it with in-memory ELF loading to make, in his words, ransomware invisible to the three pillars Linux EDR relies on.

This article explains what io_uring is, how the evasion chain works at a conceptual level, which tools were shown to miss it, and the practical controls that close most of the gap.

* TOC
{:toc}

## What is io_uring?

io_uring is a Linux kernel API for asynchronous input and output, available since Linux 5.1. Asynchronous means a program submits work and carries on, collecting the result later instead of waiting for each operation.

The name comes from two ring buffers, a submission queue and a completion queue, that are shared between the program and the kernel. The program writes requests into one ring and reads results from the other. Because the memory is shared, the kernel can pick up many requests without a separate system call for each one.

### Why was it built?

Speed. Classic Linux I/O makes one system call per read, write or network operation, and each call costs a switch into the kernel. Databases, storage engines and high-throughput servers use io_uring to cut that overhead.

### How much can it do?

A lot more than disk I/O. ARMO counted 61 supported operations in April 2025, including file and network operations. That breadth is what turns a performance feature into a security problem: if enough of an attacker's work fits into the ring, the attacker rarely needs a conventional system call.

## Why does io_uring EDR evasion work?

Most Linux EDR and runtime security tools learn what a process is doing by watching system calls. A system call is the formal request a program makes to the kernel, such as openat to open a file or connect to reach a server.

When work flows through io_uring, the kernel performs the operations on the program's behalf from the shared rings. A sensor attached to the openat or connect system call entry never fires, because those calls are never made. ARMO summarised the effect bluntly: tools relying on syscall monitoring are blind to a rootkit working solely through io_uring.

### The three pillars of Linux EDR

Bertocchi's DeepSec abstract describes Linux EDR as resting on three pillars:

| Pillar | What it watches | How the chain avoids it |
|---|---|---|
| Syscall monitoring | Kernel tracepoints on system calls | Activity goes through io_uring rings instead |
| Library interposition | Hooks placed in shared libraries such as libc | Direct syscall stubs skip the hooked functions |
| Static analysis | Executables written to disk | Payload is unpacked and run from memory only |

Library interposition means the security tool inserts its own code in front of common library functions, often through mechanisms like LD_PRELOAD, so it sees each call before the real function runs. Static analysis means scanning a binary file on disk before or after it runs.

The point of the talk is that each pillar has a known bypass on its own, and chaining all three leaves a sensor with very little to see.

## How does the DeepSec 2026 evasion chain work?

The talk, titled "The Linux Evasion Stack: Breaking All Three EDR Pillars with io_uring and ELF Packing", ran on Thursday 19 November 2026 in the Tech Track at DeepSec 2026. The description below is a conceptual summary of the published abstract, not a recipe.

<figure>
  <img src="/assets/images/experimental/io-uring-edr-evasion-linux-blind-spot-evasion-chain.svg" alt="Four-stage io_uring EDR evasion chain from hook mapping to io_uring-only activity." width="1200" height="675" loading="lazy">
  <figcaption>The chain removes one detection pillar at each stage, ending with activity that never touches a monitored syscall. Data: DeepSec 2026 talk abstract.</figcaption>
</figure>

### Stage 1: mapping the hooks

First, a reconnaissance tool works out which functions the EDR has hooked. According to the abstract, it walks the GOT and PLT of loaded libraries and compares function code in memory against clean copies on disk.

The GOT (global offset table) and PLT (procedure linkage table) are the lookup structures a Linux program uses to find functions in shared libraries. If the code in memory differs from the file on disk, something has patched it, and on a protected host that something is usually the security agent.

### Stage 2: fileless loading with an ELF packer

Next, a custom packer runs the payload without writing a normal executable to disk. ELF is the standard Linux executable format, and a packer wraps a program so its real code only appears when it runs.

The abstract names memfd_create and fexecve. memfd_create gives a process an anonymous file that lives only in memory, and fexecve runs a program from a file descriptor rather than a path. Together they defeat scanners that only inspect files on disk.

### Stage 3: direct syscalls past userland hooks

The packer uses direct syscall stubs, small pieces of code that enter the kernel without going through libc. Any hook placed in a library function is simply never reached.

### Stage 4: everything else through io_uring

Finally, all post-execution work is routed through the io_uring submission and completion rings. The abstract claims this produces zero syscall traces visible to ptrace, seccomp-bpf audit or kernel tracepoint-based monitors, and frames the demonstration around ransomware.

That claim is the author's own, from a conference abstract. No independent test results or vendor names were published alongside it.

## Where did the idea come from?

io_uring evasion has a four-year public history. The DeepSec talk is the latest and most complete chain, not the first discovery.

<figure>
  <img src="/assets/images/experimental/io-uring-edr-evasion-linux-blind-spot-timeline.svg" alt="Timeline of io_uring security research from a 2022 bypass post to the DeepSec 2026 talk." width="1200" height="675" loading="lazy">
  <figcaption>Platform owners started restricting io_uring in 2023, but endpoint tools were still shown missing it in 2025. Data: ARMO, Google, moby/moby, DeepSec.</figcaption>
</figure>

### 2022: the first public bypass

ARMO credits a 6 June 2022 blog post by Daniel Teixeira, a senior red team operator, with showing that io_uring could be used to sidestep syscall monitoring on Linux.

### 2023: Google limits io_uring

In June 2023, Google published lessons from its kCTF vulnerability reward program. It said 60% of exploit submissions in the previous year targeted io_uring, that it paid around 1 million USD for io_uring bugs alone, and that io_uring was used in every submission that bypassed its mitigations.

Google then disabled io_uring on ChromeOS, made it unreachable to Android apps through seccomp, and disabled it on its production servers. That decision was about kernel exploits, not EDR evasion, but it shaped how the rest of the industry treats the interface.

### 2023: containers follow

In November 2023, Docker merged a change that blocks the io_uring system calls in its default seccomp profile, syncing with an earlier containerd change. The pull request quotes the containerd discussion, which cited Google's decision.

### 2025: ARMO's Curing rootkit

On 24 April 2025, ARMO head of security research Amit Schendel published Curing, a proof-of-concept rootkit that performs all of its operations through io_uring, including pulling commands from a C2 server. C2, short for command and control, is the server an attacker uses to send instructions to compromised machines. The GitHub repository had 262 stars and 32 forks on 29 November 2026.

### 2026: the full evasion stack

The DeepSec talk adds the parts Curing did not focus on: automatic hook mapping, fileless loading and direct syscalls, plus a matching detection framework.

## Which security tools miss io_uring activity?

The only published product test is ARMO's from April 2025. Nothing comparable has been published for the DeepSec chain.

| Product | Result in ARMO's 2025 test |
|---|---|
| Falco | Did not detect Curing with default or custom syscall rules; maintainers said they were working on an LSM plugin |
| Tetragon | Sample policies missed it; can detect it if users hook kprobes or LSM points themselves |
| Microsoft Defender for Endpoint on Linux | No detection of the tested actions; ARMO says Microsoft did not respond |
| SentinelOne | Told ARMO its agent was not affected |
| Others | ARMO says several vendors did not respond, so it did not publish their results |

Two details in ARMO's report are easy to miss. First, ARMO says Defender also failed to flag several of its test actions without io_uring, apart from file integrity monitoring alerts. Second, a senior vice president at an unnamed major vendor told ARMO the technique bypassed all of their file system visibility.

Those results are 19 months old and come from a vendor that sells a competing runtime product, so treat them as a snapshot rather than the current state of every agent.

<figure>
  <img src="/assets/images/experimental/io-uring-edr-evasion-linux-blind-spot-key-figures.svg" alt="Four figures about io_uring: 61 operations, 60% of kCTF exploits, about 1 million USD, three EDR pillars." width="1200" height="675" loading="lazy">
  <figcaption>io_uring is both a large attack surface for kernel exploits and a broad toolkit for evasion. Data: ARMO (2025), Google kCTF VRP (2023).</figcaption>
</figure>

## How does it compare with other EDR evasion techniques?

io_uring evasion belongs to a family of techniques that avoid the exact signals a sensor depends on, instead of attacking the sensor directly.

| Technique | Platform | Approach | Breaks the EDR? |
|---|---|---|---|
| io_uring evasion | Linux | Does work without monitored syscalls | No, works around it |
| [Process Parameter Poisoning](/experimental/process-parameter-poisoning-p3-edr-evasion/) | Windows | Delivers shellcode without remote memory writes | No, works around it |
| [GodDamn EDR killer](/experimental/goddamn-edr-killer-61-vulnerable-drivers/) | Windows | Loads vulnerable drivers to kill security tools | Yes, disables it |
| Direct syscalls | Windows and Linux | Skips hooked library functions | No, works around it |

The pattern is the same as on Windows a decade ago. ARMO points out that Windows security vendors once hooked the system call table directly, until Microsoft provided supported callback routines that every relevant code path is guaranteed to trigger. Linux is still partway through that transition.

Cloud-side techniques follow the same logic. The [NotC2 channel built from AWS services](/experimental/notc2-aws-bedrock-c2-detection/) hides command traffic inside legitimate API calls, just as io_uring hides file and network actions inside legitimate kernel I/O.

## Who is affected?

Any Linux system where untrusted code can create an io_uring instance and where the security tooling relies mainly on syscall hooks. That includes many cloud servers and Kubernetes nodes.

### How to check your exposure

1. Check the setting with `sysctl kernel.io_uring_disabled`. A value of 0, the default, means every process can create rings.
2. Ask your EDR vendor directly whether its Linux sensor sees file, exec and network actions performed through io_uring, and whether it uses LSM hooks. Bertocchi's own advice is to ask whether you actually know how your EDR works on Linux.
3. Review container seccomp profiles. Docker's default blocks io_uring, but workloads running unconfined or with custom profiles may not.
4. Inventory which legitimate applications use io_uring, so you know what normal looks like before you alert on it.

### Is anyone using this in real attacks?

None of the sources reviewed for this article reports io_uring evasion in a real intrusion. ARMO's Curing and the DeepSec chain are research demonstrations. The concern is that both are designed to be reproducible.

## How do you detect io_uring EDR evasion?

Detection has to move from watching syscalls to watching ring creation, kernel security hooks and outcomes.

<figure>
  <img src="/assets/images/experimental/io-uring-edr-evasion-linux-blind-spot-detection-layers.svg" alt="Four layers where Linux defenders can still observe io_uring activity, from ring creation to outcomes." width="1200" height="675" loading="lazy">
  <figcaption>Even when individual reads and writes are invisible, ring creation, LSM hooks and the results of an attack still leave evidence. Data: ARMO, DeepSec abstract, kernel docs.</figcaption>
</figure>

### Signal 1: unexpected ring creation

Setting up a ring still requires the io_uring_setup system call. ARMO suggests alerting when a process that has never used io_uring suddenly starts. Expect false positives from new or updated software, so baseline first.

### Signal 2: LSM hooks through KRSI

LSM, the Linux Security Modules framework, places checks inside the kernel's own enforcement logic for file access, program execution and networking. KRSI (Kernel Runtime Security Instrumentation) lets eBPF programs attach to those hooks. ARMO calls this the most robust long-term approach, because io_uring operations still pass through these checks. Not every distribution enables it by default.

### Signal 3: io_uring internals

The DeepSec detection framework hooks io_uring at kernel level, watching submission queue entries and completion events. Research tooling such as uringscope, an eBPF observability tool for io_uring described on arXiv in June 2026, shows that tracing these internals is feasible: its author reports 0.7% to 9.9% throughput overhead in aggregate mode on NVMe workloads.

### Signal 4: outcomes and fileless execution

The chain still has effects. Watch for programs executed from memfd-backed file descriptors, processes with no backing file on disk, bursts of file modifications that look like encryption, and new outbound connections from unexpected processes. File integrity monitoring caught file changes in ARMO's Defender test even when nothing else fired.

### What the sources do not provide

Neither the DeepSec abstract nor ARMO's report publishes MITRE ATT&CK mappings or indicators of compromise. Detection here is behavioural, not signature-based.

## What should defenders do?

1. **Disable io_uring where nothing needs it.** Set `kernel.io_uring_disabled=2` on hosts with no io_uring users, or `1` with a dedicated `io_uring_group` where specific services need it. Existing rings keep working, so apply it at boot.
2. **Keep seccomp defaults in containers.** Do not run workloads unconfined, and check that custom profiles still deny the io_uring calls.
3. **Press vendors for LSM coverage.** Ask for test evidence against Curing or equivalent io_uring activity, not a yes on a questionnaire.
4. **Tune your own rules.** If you run Falco or Tetragon, add policies on LSM hooks or kprobes rather than relying only on syscall rules.
5. **Alert on io_uring_setup from unusual processes,** after baselining legitimate users such as databases.
6. **Hunt for fileless execution,** including memfd-backed processes and binaries with no file on disk.
7. **Patch kernels promptly.** Google's data shows io_uring is also a major source of kernel privilege escalation bugs, a separate reason to keep it locked down.

## What is still unknown?

- **Whether the toolkit is public.** The abstract says both tools are released as open source, but a GitHub search on 29 November 2026 found no repository.
- **Which products were tested.** The DeepSec abstract claims complete EDR blindness but names no products and publishes no results.
- **Current vendor status.** ARMO's product results date from April 2025. Some vendors may have added io_uring or LSM coverage since then.
- **The author's affiliation.** DeepSec's schedule lists Bertocchi under Elastic, while his biography says he works in threat detection and hunting at SIX Group in Zurich.
- **Performance cost of full coverage.** Kernel-level io_uring monitoring has measurable overhead, and how vendors balance it is not public.

## The bottom line

io_uring lets Linux programs do real work without the system calls most Linux sensors watch, and researchers have now shown a full chain that pairs it with fileless loading. The fix is known: restrict io_uring where it is not needed and judge EDR products by whether they see actions through kernel security hooks, not just syscalls.

## Sources

- [DeepSec blog: The Linux Evasion Stack talk by Massimo Bertocchi](https://blog.deepsec.net/deepsec-2026-talk-the-linux-evasion-stack-breaking-all-three-edr-pillars-with-io_uring-and-elf-packing-massimo-bertocchi/)
- [DeepSec 2026 schedule](https://deepsec.net/schedule.html)
- [DeepSec 2026 speakers](https://deepsec.net/speaker.html)
- [ARMO: io_uring Is Back, This Time as a Rootkit](https://www.armosec.io/blog/io_uring-rootkit-bypasses-linux-security/)
- [GitHub: armosec/curing](https://github.com/armosec/curing)
- [Google Security Blog: Learnings from kCTF VRP's 42 Linux kernel exploits submissions](https://security.googleblog.com/2023/06/learnings-from-kctf-vrps-42-linux.html)
- [Linux kernel documentation: kernel sysctl, io_uring_disabled](https://docs.kernel.org/admin-guide/sysctl/kernel.html)
- [moby/moby pull request 46762: block io_uring syscalls in default seccomp profile](https://github.com/moby/moby/pull/46762)
- [arXiv: uringscope, Portable, Low-Overhead Observability for io_uring](https://arxiv.org/abs/2606.15137)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
