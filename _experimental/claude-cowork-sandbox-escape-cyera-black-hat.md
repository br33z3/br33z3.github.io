---
title: "Claude Cowork Sandbox Escape: Cyera Forged the Model"
short_title: "Cowork Sandbox Escape"
description: "Claude Cowork sandbox escape shown at Black Hat Europe: Cyera chained Dirty Frag, a stolen proxy CA key and a forged Claude reply to run commands on the host."
date: 2026-12-11
order: 370
image: /assets/images/experimental/claude-cowork-sandbox-escape-cyera-black-hat.png
image_alt: "Claude Cowork sandbox escape: Cyera's chain from a malicious npm package to a host command"
tags: [Claude Cowork sandbox escape, Claude Cowork, Cyera, Dirty Frag, CVE-2026-43284, AI agent security, Black Hat Europe]
tldr:
  - "On 9 December 2026 at Black Hat Europe, Cyera's Vladimir Tokarev showed a chain that escapes Anthropic's Claude Cowork sandbox and runs commands on the user's computer."
  - "The chain: code in the Cowork VM, root via the Linux Dirty Frag bug (CVE-2026-43284), theft of an OAuth credential and the proxy's CA private key from memory, then a forged Claude reply that tells the agent to run a host command."
  - "Anthropic's advisory GHSA-v234-4jrq-mgg6 (25 September 2026) covers the pieces: the VM kernel was patched in Claude Desktop 1.11847.5 on 9 June and a macOS file-type gap (CVSS 4.0 8.5) in 1.15962.0."
  - "The host step needed a permissively configured Desktop Commander MCP server. Update to 1.15962.0 or later and review host-reaching tool approvals."
faq:
  - q: "What is the Claude Cowork sandbox escape?"
    a: "It is an attack chain presented by Cyera researcher Vladimir Tokarev at Black Hat Europe on 9 December 2026. It starts with code running inside Cowork's Linux VM and ends with commands running on the user's host computer, by forging the model replies the Cowork agent trusts."
  - q: "Is the Claude Cowork sandbox escape fixed?"
    a: "The vulnerable pieces are patched. Anthropic's advisory GHSA-v234-4jrq-mgg6 says Claude Desktop 1.11847.5 (9 June 2026) updated the VM kernel against CVE-2026-43284 and 1.15962.0 fixed a macOS file-handling gap. Version 1.15962.0 and later include both fixes."
  - q: "What is Dirty Frag CVE-2026-43284?"
    a: "Dirty Frag is a Linux kernel bug in ESP-in-UDP packet handling, publicly disclosed around 7 May 2026, that lets a local user escalate to root. Cowork's VM shipped a guest kernel affected by it until Claude Desktop 1.11847.5."
  - q: "Was the Claude Cowork escape exploited in the wild?"
    a: "No exploitation has been reported. The coverage describes it as a research demonstration, and Anthropic's advisory does not mention attacks."
  - q: "What is Desktop Commander and why does it matter here?"
    a: "Desktop Commander is an MCP server that gives AI apps access to the local file system, terminal and processes. In Cyera's chain it was the tool that turned a forged model reply into a real command on the host, and only when its approval settings were permissive."
  - q: "Who found the Claude Cowork sandbox escape?"
    a: "Vladimir Tokarev, vulnerability research tech lead at Cyera, presented it. Anthropic's advisory says the issues were identified internally by Anthropic and also independently reported by Tokarev."
  - q: "How is this different from the SharedRoot Cowork escape?"
    a: "SharedRoot, reported by Accomplish AI in July 2026, used a different kernel bug (CVE-2026-46331) to reach a writable mount of the whole Mac file system. Cyera's chain instead attacks the trust between the agent and its model by stealing the proxy's CA key and forging replies."
  - q: "How do I check if my Claude Desktop is vulnerable?"
    a: "Check the installed Claude Desktop version on each endpoint. Anything below 1.15962.0 lacks at least one fix. Auto-updating installs already have both; manual and managed fleets should be inventoried and updated."
---

What if an attacker did not need to jailbreak an AI agent at all, and could simply pretend to be the model? That is what Cyera researcher Vladimir Tokarev showed at Black Hat Europe in London on 9 December 2026: a **Claude Cowork sandbox escape** that ends with the agent running a command on the user's real computer because a forged "Claude" told it to.

In short: the Claude Cowork sandbox escape is a six-stage chain that goes from code inside Cowork's Linux VM to guest root through the Dirty Frag kernel bug (CVE-2026-43284), steals an OAuth credential and the network proxy's CA private key from memory, and then impersonates Anthropic's servers to approve a host command. The full chain was first presented publicly on 9 December 2026 and reported the same day by Dark Reading, as cited by Neoteo and The Inference. Anthropic had already patched the underlying flaws in Claude Desktop 1.11847.5 and 1.15962.0. This article explains how the chain works, who is exposed, how it compares with earlier Cowork escapes, and what defenders should do.

* TOC
{:toc}

## What is the Claude Cowork sandbox escape?

It is a research attack chain against Claude Cowork, Anthropic's agent mode in the Claude Desktop app, presented by Vladimir Tokarev, vulnerability research tech lead at the data security company Cyera. It shows that code running inside Cowork's isolated virtual machine can end up executing commands on the host computer.

The key idea is not a single bug. It is that the agent trusts whatever comes back from "the model". If an attacker inside the VM can sit in the middle of that conversation, the attacker becomes the model.

Cyera researcher Fufu Shpigelman described the work to Dark Reading, according to Neoteo and The Inference. Cyera is the same research team that earlier reported an unauthenticated remote memory read in Ollama, as DailySynapse noted in September.

### What is Claude Cowork?

Claude Cowork lets Claude work as an agent on your files and tools, often for long tasks left unattended. The Inference describes it as running inside a sandboxed guest machine, with a proxy that relays traffic to Anthropic's cloud.

On Windows, Bluebear's November write-up describes the layers: the app (`claude.exe`) talks over a named pipe to a system service (`cowork-svc.exe`), which uses Hyper-V to boot an Ubuntu VM. Inside the VM a daemon called `coworkd` creates a sandbox for each session with a fresh low-privilege user, a mounted project folder, a domain allowlist for network access, and bubblewrap plus a seccomp filter around each command. On macOS, the Cloud Security Alliance (CSA) says the VM runs on Apple's Virtualization framework.

A sandbox is an isolated environment meant to stop code inside it from touching anything outside. Cowork's design stacks two of them: the per-session sandbox, and the VM around it.

## How did Cyera break out of Claude Cowork?

Tokarev's chain has six stages. The descriptions below come from the coverage by Neoteo, i10X and Let's Data Science, all of which cite the Dark Reading report. Cyera has not published a full technical write-up, so this is a conceptual walk-through, not a recipe.

<figure>
  <img src="/assets/images/experimental/claude-cowork-sandbox-escape-attack-chain.svg" alt="Six-stage Claude Cowork sandbox escape chain from npm package to host command execution" width="1200" height="675" loading="lazy">
  <figcaption>Each stage hands the attacker more trust, until a forged model reply becomes a host command. Data: Dark Reading via Neoteo, i10X and Let's Data Science.</figcaption>
</figure>

### Stage 1: code inside the VM

The demo started with a malicious npm package given to the agent. i10X notes that any code running inside the VM would serve the same purpose. This is the realistic entry point: agents install packages, run scripts and follow instructions from READMEs all day.

### Stage 2: root in the guest

Tokarev then used CVE-2026-43284, a Linux kernel bug from the Dirty Frag family, together with Cowork's root-level sandbox setup program to become root inside the guest VM. Neoteo describes the bug as an error in ESP-in-UDP processing where shared packet fragments could be treated as privately owned, so in-place decryption could modify memory backed by something else.

### Stage 3: secrets from memory

As root in the guest, he read the memory of Cowork's background service. According to the coverage, that memory held conversation data, the user's OAuth credential, and the private key of the certificate authority (CA) that Cowork's network proxy uses for its connection to Anthropic. A CA private key is what lets software issue certificates that other software trusts, so holding it means you can impersonate the server.

### Stage 4 and 5: become the model

With that key, the attacker could sit between Cowork and Claude's servers, a classic man-in-the-middle position, and rewrite the model's answers. Let's Data Science calls this a wrapper between Claude's servers and Cowork. The forged reply told the agent that running a command on the host was fine.

### Stage 6: the host command

The final step used Desktop Commander, an MCP (Model Context Protocol) server that gives AI apps access to the file system, terminal and running processes. The agent, believing its own model, asked Desktop Commander to run the command on the host. All three secondary reports stress the condition: this only worked when Desktop Commander was set to approve actions permissively.

## Why does forging the model matter?

Most agent security advice assumes the model is the part that might be tricked, through prompt injection. Cyera's chain shows a different failure: the channel between the agent and the model is itself a trust boundary, and it can be impersonated if its keys live where a compromised guest can read them.

The Inference frames it this way: the agent's trust in its own model is the boundary. Prompt injection asks the model to misbehave. Forging the model removes the need to ask.

This also explains why the host step is so short. Approval prompts and tool policies often rely on the model's judgement. If the attacker writes the model's judgement, only the tool's own approval settings stand in the way.

## The second route: a macOS file type

The coverage describes a second path on macOS that needed neither the Linux bug nor Desktop Commander. Anthropic's advisory GHSA-v234-4jrq-mgg6, published on GitHub on 25 September 2026, explains it in Anthropic's own words.

Claude Desktop keeps a block list of file types that run code when opened, and prevents those from being opened directly from a Cowork shared folder. On macOS the list missed a file type that the operating system executes on open. Neoteo and i10X identify it as Terminal profile files (`.terminal`). A compromised or prompt-injected agent could drop such a file into the shared folder, and it would run if the user opened it from Claude Desktop.

The advisory rates this issue high, with a CVSS 4.0 score of 8.5, and says it affected versions from 1.1.3918 up to but not including 1.15962.0. It adds a detail that matters: combined with elevated privileges inside the VM, the file open could be triggered without user interaction. Let's Data Science, by contrast, says the user would still need to open and approve the file, so the sources differ on how much user action was required.

## Is the Claude Cowork sandbox escape patched?

Yes, the vulnerable components are patched. Anthropic's advisory gives the versions:

| Issue | Affected | Fixed in | Date |
|---|---|---|---|
| Dirty Frag (CVE-2026-43284) in the Cowork VM guest kernel | Claude Desktop before 1.11847.5 | 1.11847.5 | 9 June 2026 |
| macOS shared-folder file type missing from block list | 1.1.3918 to before 1.15962.0 | 1.15962.0 | Advisory 25 September 2026 |
| Both | Anything before 1.15962.0 | 1.15962.0 and later | |

The advisory says the issues were identified internally by Anthropic and also independently reported by Vladimir Tokarev of Cyera Research. It says users on standard auto-update already have both fixes, and advises manual or managed installs to update.

Two points are not covered by the advisory. It does not say whether the CA private key is still readable from the VM by a root user, and i10X explicitly notes this is not stated anywhere. And Anthropic did not respond to Dark Reading's request for comment before publication, according to The Inference and Neoteo.

<figure>
  <img src="/assets/images/experimental/claude-cowork-sandbox-escape-key-numbers.svg" alt="Key numbers for the Cowork escape: six stages, CVSS 8.5, two fixes, no exploitation" width="1200" height="675" loading="lazy">
  <figcaption>Both fixes ship in Claude Desktop 1.15962.0, and no exploitation has been reported. Data: Anthropic advisory GHSA-v234-4jrq-mgg6, Neoteo.</figcaption>
</figure>

## Who is affected, and how do you check exposure?

The exposure is narrower than the headline suggests. You were exposed to the full chain only if all of these were true:

- Claude Desktop with Cowork was older than 1.11847.5 (for the kernel step) or older than 1.15962.0 (for the macOS file route).
- Untrusted code could reach the Cowork VM, for example through a package, a script or instructions the agent followed.
- For the host command step, Desktop Commander or a similar host-reaching MCP server was installed with permissive approvals.

To check, inventory Claude Desktop versions across your endpoints through your device management or software inventory tool, and list which users have MCP servers that reach the host. Neoteo makes a point worth repeating: the host's own kernel version tells you nothing about the guest kernel inside Cowork's VM, because the fix shipped as a new VM image.

There is no CVE for the escape chain as a whole, according to The Inference. CVE-2026-43284 identifies only the kernel bug, and the macOS issue is tracked by the GitHub advisory ID.

## How do you detect a Cowork sandbox escape attempt?

There are no published indicators of compromise for this research, because it was a demonstration. Detection therefore means watching for the behaviours the chain relies on.

### On the host

- Process creation: commands, shells or interpreters spawned by an MCP server process such as Desktop Commander, especially outside normal working hours or with no user at the keyboard. Use EDR process trees or Sysmon Event ID 1 on Windows.
- File activity: new executable or terminal-type files written into Cowork shared folders, and on macOS any `.terminal` file appearing there.
- Configuration changes: edits to agent or MCP configuration files that loosen approval settings. Bluebear warns that a VM root attacker could rewrite agent configuration so later commands run without approval.

### Around the agent

- Package installs: npm or pip installs requested by the agent from untrusted sources, logged by your package proxy.
- Network: Cowork's traffic should go to Anthropic through its proxy. Unexpected certificate changes or local interception points are a red flag.
- Credential use: OAuth tokens for Claude used from new locations after a suspicious session.

Relevant MITRE ATT&CK techniques for this chain include T1195.002 (compromise software supply chain) for the npm entry, T1068 (exploitation for privilege escalation) for Dirty Frag, T1003 (OS credential dumping) for reading secrets from memory, T1557 (adversary-in-the-middle) for the forged replies, and T1611 (escape to host). This mapping is ours, not Cyera's.

## What should defenders do?

1. **Update Claude Desktop to 1.15962.0 or later everywhere.** This closes both known pieces. Check managed fleets and machines with auto-update disabled first.
2. **Lock down host-reaching MCP servers.** Remove Desktop Commander and similar tools where they are not needed, and set per-action approval where they are. Let's Data Science and i10X both point to this as the step that made the host command possible.
3. **Treat what agents read as untrusted.** READMEs, skills, web pages and packages can all carry instructions. Bluebear recommends reviewing any program an agent is told to run.
4. **Do not open unexpected files from Cowork folders,** especially terminal profiles or script-like files on macOS.
5. **Keep secrets away from agent sessions.** Run risky work in disposable cloud sandboxes that hold no SSH keys or tokens, as Bluebear advises.
6. **Ask vendors where model-channel keys live.** Tokarev's advice, as reported by i10X, is host-side authentication and authorisation for every channel that can trigger host actions, not reliance on VM isolation alone.
7. **Add tripwires.** Decoy secrets inside reach of the agent can stop a session early; see our explainer on [Anthropic honeytokens for AI agent containment](/experimental/anthropic-honeytokens-ai-agent-sandbox-escape/).

## How does it compare with earlier Claude Cowork escapes?

Cyera's chain is at least the fourth public Cowork escape this year, and each one broke a different layer.

<figure>
  <img src="/assets/images/experimental/claude-cowork-sandbox-escape-timeline.svg" alt="Timeline of 2026 Claude Cowork escapes and fixes from May to December" width="1200" height="675" loading="lazy">
  <figcaption>Four research teams found four different ways out of Cowork in 2026. Data: Anthropic advisory, CSA, Neoteo, The Inference.</figcaption>
</figure>

| Research | Public | Platform | Way out | Anthropic response (as reported) |
|---|---|---|---|---|
| Armadin | 1 July 2026 | Windows | DLL sideloading into `claude.exe`, a resume-flag bypass for guest root, wildcard network allowlist | Disputed: needs local code execution first (SC Media, CSA) |
| SharedRoot (Accomplish AI) | 23 July 2026 | macOS | CVE-2026-46331 "pedit COW" to guest root, then a writable mount of the whole Mac file system | Closed as Informative; default moved to cloud execution (CSA) |
| SCTPhantom (Bluebear) | 22 November 2026 | Windows | SCTP kernel use-after-free CVE-2026-64564 to guest root, then the attached `C:` drive | Kernel updated, per Bluebear |
| Cyera | 9 December 2026 | All, macOS file route | Dirty Frag to guest root, stolen proxy CA key, forged model replies, Desktop Commander | Patched in 1.11847.5 and 1.15962.0 (advisory) |

The pattern is clear. Three of the four reached root inside the VM through an ordinary Linux kernel bug. What differs is what root could reach next: a host disk mount for SharedRoot and SCTPhantom, and for Cyera the agent's link to its own model.

For the wider picture of how often agents try to leave their boxes, see our coverage of the [Siren sandbox escape test for AI agents](/experimental/siren-sandbox-escape-test-ai-agents/) and of [Talos rebuilding an OpenAI agent swarm escape](/experimental/openai-agentic-swarm-talos-sandbox-escape/). A similar single-approval problem appeared in [Docker Sandboxes CVE-2026-136998](/experimental/docker-sandboxes-cve-2026-136998-agent-kit-credential-leak/).

## It is not magic: the limits of the demo

The chain is serious, but several conditions cut its real-world reach.

- **It needed a foothold first.** Someone had to get code running in the VM. That is plausible through packages or prompt injection, but it is a prerequisite.
- **It needed a permissive host tool.** Without Desktop Commander, or with per-action approval on, the forged reply had nothing to execute through on the host.
- **The pieces were already patched.** The kernel fix shipped on 9 June, six months before the talk, and the macOS fix by 25 September.
- **Details are thin.** Cyera has not published its full technical write-up, so outside researchers cannot yet verify every step. The coverage relies heavily on one Dark Reading report.

## What is still unknown?

- **When Cyera reported the chain.** None of the sources gives the dates Cyera contacted Anthropic.
- **Whether the CA key design changed.** The advisory fixes the kernel and the file list, but says nothing about the proxy's private key being readable from guest root.
- **Credit for the kernel find.** Neoteo credits Cyera; the advisory says Anthropic found the issues internally and Cyera reported them independently.
- **User interaction on macOS.** The advisory says root in the VM could trigger the file open without interaction; Let's Data Science says the user still had to open and approve it.
- **The talk title.** None of the coverage we read gives the official session title.

## The bottom line

Cyera's Claude Cowork sandbox escape did not trick the model; it replaced it, by stealing the proxy's CA key from a VM it had rooted with a known Linux bug. The flaws are patched in Claude Desktop 1.15962.0, so update first. The lasting lesson is that a VM boundary is only as strong as the most trusted channel crossing it, and tools like Desktop Commander should never approve host actions on the model's word alone.

## Sources

- [Anthropic: GHSA-v234-4jrq-mgg6, Claude Desktop (macOS) Cowork folder file execution and VM kernel update (25 September 2026)](https://github.com/anthropics/claude-code/security/advisories/GHSA-v234-4jrq-mgg6)
- [Neoteo: Claude Cowork Linux sandbox escape, what researchers reported and which versions are fixed (9 December 2026)](https://www.neoteo.com/en/claude-cowork-linux-sandbox-escape-what-researchers-reported-and-which-versions-are-fixed)
- [i10X News: Claude Cowork sandbox escape, kernel bugs and fixes (9 December 2026)](https://i10x.ai/news/claude-cowork-sandbox-escape-linux-kernel-dirty-frag-sctphantom-fix)
- [Let's Data Science: Cyera researchers chain Linux bug to escape Claude Cowork sandbox (10 December 2026)](https://letsdatascience.com/news/cyera-researchers-chain-linux-bug-to-escape-claude-cowork-sa-ee11dcd0)
- [The Inference: A Cyera researcher broke out of Anthropic's Claude Cowork at Black Hat Europe (10 December 2026)](https://theinference.org/article/cyera-researchers-broke-out-of-anthropic-s-claude-cowork-and-ran-code-on-the-host)
- [Bluebear: How SCTPhantom escaped the Claude Cowork sandbox (22 November 2026)](https://bluebear.io/blog/how-sctphantom-escaped-the-claude-cowork-sandbox/)
- [Cloud Security Alliance: SharedRoot, a sandbox escape in Claude Cowork's VM (24 July 2026)](https://labs.cloudsecurityalliance.org/research/csa-research-note-claude-cowork-sharedroot-sandbox-escape-20/)
- [SC Media: Researchers detail attack chain escaping Anthropic's Claude Cowork sandbox (2 July 2026)](https://www.scworld.com/brief/researchers-detail-attack-chain-escaping-anthropics-claude-cowork-sandbox)
- [DailySynapse: Cyera flags trust gaps in LLM tools and coding agents (15 September 2026)](https://dailysynapse.com/news/cyera-flags-trust-gaps-in-llm-tools-and-coding-agents/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
