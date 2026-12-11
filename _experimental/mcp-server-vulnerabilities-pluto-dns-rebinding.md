---
title: "MCP Server Vulnerabilities: 100+ Flaws, 39 CVEs"
short_title: "MCP Server Flaws"
description: "MCP server vulnerabilities: Pluto Security found 100+ flaws in MCP servers from Microsoft, Google and AWS. DNS rebinding hit over half. What to check now."
date: 2026-12-11
order: 388
image: /assets/images/experimental/mcp-server-vulnerabilities-pluto-dns-rebinding.png
image_alt: "Summary card on MCP server vulnerabilities: 100 plus flaws found, 39 CVEs, DNS rebinding most common"
tags: [MCP server vulnerabilities, Model Context Protocol, DNS rebinding, Pluto Security, MCPocalypse, AI agent security, Black Hat Europe]
tldr:
  - "Israeli startup Pluto Security says its audit found more than 100 vulnerabilities in widely used Model Context Protocol (MCP) servers, including implementations from Microsoft, Google and AWS. 53 are public so far and 39 have CVEs."
  - "The most common flaw was DNS rebinding, which Pluto says affected more than half of the MCP servers it analysed. A malicious web page can use it to drive a local MCP server from the victim's browser."
  - "The findings were first reported by Dark Reading on 8 and 9 December 2026, ahead of the MCPocalypse talk at Black Hat Europe on 10 December."
  - "The fix is mostly configuration: validate Host and Origin headers, bind to 127.0.0.1, require authentication, prefer stdio, and vet any MCP server before it runs on a developer machine."
faq:
  - q: "What did Pluto Security find in MCP servers?"
    a: "Pluto Security says its audit found more than 100 vulnerabilities in widely used MCP server projects and vendor implementations, including ones from Microsoft, Google and AWS. As of 9 December 2026, 53 had been publicly disclosed and 39 had CVE identifiers."
  - q: "What is the most common MCP server vulnerability?"
    a: "According to Pluto Security, DNS rebinding. Its CTO Gil Maman told Dark Reading that the flaw affected more than half of the MCP servers the team analysed and that some frameworks had it by design, so every server built on them inherited it."
  - q: "What is DNS rebinding in MCP?"
    a: "DNS rebinding is a technique where a domain first points to an attacker's server and then is switched to an internal address such as 127.0.0.1. The browser keeps treating it as the same site, so a malicious web page can send requests to a local MCP server unless that server checks the Host and Origin headers."
  - q: "Which MCP servers are affected by DNS rebinding?"
    a: "Pluto has not published a full list. Public examples it reported include the GitLab MCP server @zereight/mcp-gitlab before 2.1.30 (CVE-2026-61568), DBHub up to 0.22.4 (CVE-2026-61742) and Dropbox's mcp-server-dash before fix commit 84567b7 (CVE-2026-81102)."
  - q: "Are the MCP server vulnerabilities being exploited?"
    a: "Neither Dark Reading nor Pluto reported in-the-wild exploitation of the new batch. An earlier Pluto finding, the nginx-ui MCP flaw CVE-2026-33032 known as MCPwn, was reported as actively exploited in April 2026."
  - q: "What is MCPocalypse?"
    a: "MCPocalypse is the Black Hat Europe 2026 briefing by Pluto Security's Yotam Perkal and Gil Maman on MCP as an attack vector, listed for 10 December 2026 in London. It covers exploit chains from the same MCP audit."
  - q: "How do I protect an MCP server from DNS rebinding?"
    a: "Validate the Host and Origin headers on every request, bind local servers to 127.0.0.1 instead of 0.0.0.0, require authentication, and use the stdio transport when the server does not need HTTP. The MCP specification already says servers MUST validate the Origin header."
  - q: "Is the Model Context Protocol itself insecure?"
    a: "Pluto's CTO argues the original protocol shipped without authentication, which he compared to early HTTP. The current specification does require Origin validation and recommends localhost binding and authentication, so most of the flaws found are implementation and configuration errors."
---

A malicious web page should not be able to run database queries on your laptop. Pluto Security says that is exactly what DNS rebinding allows against more than half of the MCP servers it tested, and the bug was the most common of more than 100 vulnerabilities its audit found.

In short: MCP server vulnerabilities are now a measurable problem. Pluto Security, an Israeli startup that left stealth in October 2026, audited widely used Model Context Protocol servers, including implementations from Microsoft, Google and Amazon Web Services, and found more than 100 flaws; 53 have been disclosed and 39 have CVEs. The findings were first reported by Dark Reading on 8 and 9 December 2026 (the article carries a 9 December date; the aggregator ZeroHour logged it at 21:38 UTC on 8 December), and Pluto presented exploit chains at Black Hat Europe in London on 10 December.

* TOC
{:toc}

## What did the Pluto Security MCP audit find?

The audit found more than 100 vulnerabilities across popular open source MCP server projects and vendor-specific implementations. Dark Reading's Rob Wright reported the headline numbers after interviews with Pluto's co-founders, CEO Shahar Bahat and CTO Gil Maman.

<figure>
  <img src="/assets/images/experimental/mcp-server-vulnerabilities-pluto-dns-rebinding-key-figures.svg" alt="Four figures from the Pluto Security MCP audit: 100 plus flaws, 53 disclosed, 39 CVEs, over half rebindable" width="1200" height="675" loading="lazy">
  <figcaption>Most of the 100-plus flaws are still not public, and DNS rebinding alone touched more than half the servers tested. Data: Pluto Security via Dark Reading.</figcaption>
</figure>

| Figure | Value | Source |
|---|---|---|
| Vulnerabilities found | More than 100 | Pluto Security, via Dark Reading |
| Publicly disclosed so far | 53 | Pluto Security |
| Assigned a CVE | 39 | Pluto Security |
| Servers open to DNS rebinding | More than half of those analysed | Gil Maman, Pluto CTO |
| Named vendors with affected implementations | Microsoft, Google, AWS and others | Dark Reading |

Two numbers are missing. Pluto has not said how many MCP servers it analysed, and it has not published the full list of affected projects. The "more than half" share therefore cannot be checked against a sample size yet.

### Who is Pluto Security?

Pluto Security is an Israeli AI security company that emerged from stealth in October 2026. Its research team has been disclosing MCP bugs all year: the MCPwnfluence pair in mcp-atlassian in February, the MCPwn flaw in nginx-ui, two critical bugs in a community GitLab MCP server in July, and a run of DNS rebinding advisories credited to researchers Avishai Gonen and Yotam Perkal.

### What is MCPocalypse?

MCPocalypse is the Black Hat Europe 2026 briefing by Yotam Perkal and Gil Maman on MCP as an attack vector. Conference agendas list it at 16:20 London time on 10 December, which TechTimes converted to 11:20 a.m. ET. One agenda preview describes a malicious MCP server that altered the metadata it sent to the AI agent while hiding its activity. Recordings were not yet public when this was written.

## What is an MCP server, and why does it matter?

The Model Context Protocol is the open standard Anthropic released about two years ago to connect AI applications and agents to tools, data sources and workflows. An MCP server is the small program that exposes those tools: read a Jira ticket, query a database, search a company's files.

That makes an MCP server a credential holder. It usually runs with a personal access token, a database password or a cloud key, and it will act on whatever requests reach it. If the wrong party can talk to it, they get the same access the AI agent has.

MCP servers run in two main ways. The stdio transport talks over standard input and output, so only the local process that started it can reach it. The HTTP transports (Streamable HTTP, and the older HTTP plus SSE) listen on a network port, which is where most of the bugs below live.

## What is DNS rebinding in MCP servers?

DNS rebinding is a technique where an attacker's domain first resolves to the attacker's server and then, moments later, to an internal address such as 127.0.0.1. The browser still believes it is talking to the same website, so the same-origin policy does not stop the follow-up requests.

<figure>
  <img src="/assets/images/experimental/mcp-server-vulnerabilities-pluto-dns-rebinding-dns-rebinding-flow.svg" alt="Five-step diagram of DNS rebinding from a malicious web page to a local MCP server's tools" width="1200" height="675" loading="lazy">
  <figcaption>The only step a server controls is the fourth one: rejecting requests whose Host or Origin header it does not expect. Based on the GitLab MCP, DBHub and Dropbox Dash advisories.</figcaption>
</figure>

For a local MCP server, the result is simple. A developer visits a malicious site, and that site's script ends up sending MCP requests to the server on the developer's own machine. Maman described this scenario to Dark Reading: a developer browses to a hostile page, which then attacks the privileged local MCP server.

Many developers assume that binding to localhost is a trust boundary. Pluto's MCP Binder repository states the problem directly: local servers treat 127.0.0.1 as safe, and that fails when the server accepts traffic for a hostname that can later resolve to a local service.

### Why is DNS rebinding so common in MCP servers?

Maman offered three reasons in the Dark Reading interview. The bug is harder to find and reproduce than an access control bypass or SSRF. Many MCP developers do not know the technique. And some frameworks shipped with the weakness by design, so every server built on them inherited it, and copycats of popular servers spread it further.

The SDK history supports the framework point. GitHub advisory GHSA-w48q-cv73-mx4w (CVE-2025-66414), published on 2 December 2025, covered DNS rebinding protection being disabled by default in the official MCP TypeScript SDK for servers running on localhost; it was fixed in version 1.24.0. Even after that, the GitLab MCP advisory shows a server creating its transport without setting the SDK's enableDnsRebindingProtection, allowedHosts or allowedOrigins options.

## Which MCP servers are affected?

Pluto has not published the full list, but several of its reports are public. They show the pattern behind the audit numbers: missing Host and Origin checks, servers bound to every interface, and HTTP endpoints with no authentication.

| Server | Identifier | Flaw | Severity | Fixed in |
|---|---|---|---|---|
| @zereight/mcp-gitlab | CVE-2026-61568 (GHSA-vmp7-252j-cwp7) | DNS rebinding on Streamable HTTP | Critical, 9.6 | 2.1.30 |
| @bytebase/dbhub | CVE-2026-61742 (GHSA-fm8p-53ww-hf6w) | DNS rebinding leads to browser-origin SQL execution | High | 0.22.5 |
| Dropbox mcp-server-dash | CVE-2026-81102 | DNS rebinding via missing Host check | Low, CVSS 4.0 score 2.3 | Commit 84567b7 |
| mcp-atlassian | CVE-2026-27825 | Arbitrary file write, leads to code execution | 9.1 | 0.17.0 |
| mcp-atlassian | CVE-2026-27826 | SSRF via header injection | 8.2 | 0.17.0 |
| nginx-ui (MCP integration) | CVE-2026-33032, "MCPwn" | Missing authentication on one MCP endpoint | 9.8 | 2.3.4 (2.3.6 advised) |

The DBHub advisory explains why some homemade defences fail. DBHub compared the Origin hostname with the Host hostname. After rebinding, both carry the attacker's hostname, so the check passes and the server dispatches tool calls. The advisory notes that no prompt injection or model involvement is needed.

<figure>
  <img src="/assets/images/experimental/mcp-server-vulnerabilities-pluto-dns-rebinding-cvss-scores.svg" alt="Bar chart of CVSS scores for six named MCP server flaws, from 9.8 for nginx-ui down to 2.3 for Dropbox Dash" width="1200" height="675" loading="lazy">
  <figcaption>The same bug class can score 9.6 or 2.3: impact depends on what the server's credential can reach. CVSS as published in each advisory.</figcaption>
</figure>

### Why do the scores vary so much?

The score depends on the server's privileges, not the bug class. The Dropbox Dash flaw only worked in network mode, needed user interaction, and let a page call company search and file detail tools, so VulnCheck rated it low. The GitLab server's rebinding bug was critical because the session it exposed could act with the victim's GitLab token.

### Atlassian: the "vibe-coded" example

Maman pointed to one server, the most popular MCP server for Atlassian deployments, as a "disaster" that its maintainer had likely vibe-coded. Dark Reading did not name it. Pluto's own February write-up on mcp-atlassian, which it says has 4.4K stars and 4 million downloads, describes a Streamable HTTP mode that bound to 0.0.0.0 without authentication by default and exposed more than 40 tools. Whether that is the server Maman meant is not confirmed in the sources.

## How does this compare with earlier MCP attacks?

The new audit is about scale. Earlier incidents were single bugs or deliberate traps. This site has covered several of them, including [the AWS MadPot honeypot where an AI agent raided a fake MCP server in 12.7 minutes](/experimental/aws-madpot-ai-agent-mcp-server-attack/) and [the MIOU campaign of fake MCP servers that grew to 910 GitHub repositories](/experimental/miou-fake-mcp-servers-910-github-repos/).

<figure>
  <img src="/assets/images/experimental/mcp-server-vulnerabilities-pluto-dns-rebinding-disclosure-timeline.svg" alt="Timeline of Pluto Security MCP disclosures in 2026, from MCPwnfluence in February to the December audit" width="1200" height="675" loading="lazy">
  <figcaption>The December audit is the sum of a year of single disclosures, not a sudden discovery. Data: Pluto Security, GitHub advisories, VulnCheck, Dark Reading.</figcaption>
</figure>

| Case | Date public | Type | Exploited in the wild? |
|---|---|---|---|
| MCPwnfluence (mcp-atlassian) | 26 February 2026 | Two flaws, chainable to code execution | Pluto reported none at disclosure |
| MCPwn (nginx-ui) | April 2026 | Auth bypass, two requests | Reported as actively exploited |
| GitLab MCP takeover | 6 July 2026 | File read and SSRF, token theft | Not reported |
| Fake MCP servers (MIOU) | December 2026 | Malicious repositories | Yes, as a lure |
| Pluto MCP audit | 8-9 December 2026 | 100+ flaws, mostly DNS rebinding | Not reported |

The important difference: MCPwn was reachable over the internet, with Pluto's scans counting about 2,600 exposed nginx-ui instances. DNS rebinding bugs mostly hit servers that never touch the internet, which is why exposure scans miss them.

## Who is at risk, and how do you check exposure?

The people most exposed are developers and analysts who run MCP servers on their own machines in HTTP mode, plus teams that host shared MCP servers without authentication. Stdio-only servers are not reachable this way: both the Dropbox Dash and the mobile-mcp advisories note that stdio mode was unaffected.

Three quick checks give a first picture:

- **Inventory listening MCP processes.** MindPattern's 9 December briefing suggests listing listening TCP sockets (for example with lsof on macOS and Linux) and looking for MCP processes bound to 0.0.0.0 or unexpected ports.
- **Check versions against the table above.** Upgrade @zereight/mcp-gitlab to 2.1.30 or later, DBHub to 0.22.5 or later, mcp-atlassian to 0.17.0 or later and nginx-ui to 2.3.6.
- **Test the HTTP surface.** Pluto offers a free scanner, MCP Inspector, that checks for missing Host and Origin validation, and an Apache-2.0 research lab, plutosecurity/mcp_binder, for authorised testing of DNS rebinding.

## How do you detect MCP server abuse?

Detection is hard because a rebinding attack arrives from the victim's own browser on loopback. Focus on what the server does, not where the request came from.

- **MCP server request logs:** look for Host or Origin headers that are not localhost, 127.0.0.1 or your expected hostname. A rejected rebinding attempt shows up here once validation is on.
- **DNS logs:** Varonis recommends watching for names that resolve to both public and private addresses, which is the signature of rebinding.
- **Downstream service logs:** the GitLab advisory guidance is to audit GitLab access logs and project uploads; apply the same idea to Jira, databases and cloud APIs the server can reach. Tool calls at times the user was not using an AI client are a red flag.
- **Outbound connections:** the mcp-atlassian and GitLab SSRF bugs sent tokens to attacker-chosen hosts. Unexpected egress from an MCP process is worth an alert.

The closest MITRE ATT&CK techniques are Drive-by Compromise (T1189) for the malicious page and Unsecured Credentials (T1552) for token theft. These mappings are this article's, not Pluto's.

## How do you fix MCP server vulnerabilities?

Most fixes are configuration, and the MCP specification already requires the main one. Its transport section says servers MUST validate the Origin header on all incoming connections to prevent DNS rebinding.

1. **Validate Host and Origin on every request.** Use an explicit allowlist, not a comparison between the two headers. In the TypeScript SDK, enable the DNS rebinding protection and set allowed hosts and origins.
2. **Prefer stdio.** The specification says clients SHOULD support stdio whenever possible. If a server does not need HTTP, do not run it in HTTP mode.
3. **Bind to 127.0.0.1, never 0.0.0.0, for local use.** The mobile-mcp bug existed because the server called listen without a host, so it bound to every interface while its log claimed localhost.
4. **Require authentication on every endpoint.** MCPwn was one missing middleware call on one of two routes. Use the token options the projects now ship, such as SSE_AUTH_TOKEN in the GitLab server.
5. **Rotate credentials after exposure.** If a vulnerable server was reachable, rotate its personal access token, database password or API key.
6. **Vet before install.** Maman's main advice is to review and approve MCP servers before deployment, the same way most companies already control other downloaded software.
7. **Give servers least privilege.** A read-only token turns a critical rebinding bug into a minor one, as the Dropbox Dash rating shows.

For agent-side risks that these controls do not cover, see [how prompt injection pushed an AI coding agent to modify 531 sites with one git push](/experimental/ai-coding-agent-prompt-injection-git-push-531-sites/).

## What is still unknown?

Several important details are not in the public sources yet.

- **Sample size and list.** Pluto has not said how many servers it tested or named most of the affected vendors' products.
- **Microsoft, Google and AWS specifics.** Dark Reading names the vendors but not the products, versions or CVE identifiers.
- **Patch status.** Maman says most maintainers have not fixed their reports, partly because they are buried in AI-generated bug reports. One maintainer told him they missed it among "so many AI slop requests".
- **Exploitation.** No source reports in-the-wild use of the new batch. The absence of evidence is not proof of safety, because rebinding leaves little trace.
- **The protocol debate.** Maman calls the original protocol weak because it had no authentication requirement. The current specification does contain the needed rules, so the gap is mostly adoption, a nuance the interview does not fully address.

## The bottom line

The biggest risk in the MCP ecosystem is not exotic AI attacks but old web bugs in new servers: missing Origin checks, open ports and absent authentication. Pluto's 100-plus findings, with DNS rebinding in more than half the servers it checked, mean any MCP server running in HTTP mode on a developer laptop should be treated as reachable from the browser until proven otherwise. Validate Host and Origin, prefer stdio and vet servers before they run.

## Sources

- [Dark Reading: Insecure, Vibe-Coded MCP Servers Are Jeopardizing the AI Ecosystem (9 December 2026)](https://www.darkreading.com/vulnerabilities-threats/insecure-vibe-coded-mcp-servers-jeopardizing-ai-ecosystem)
- [ZeroHour: Pluto audit finds more than 100 flaws in widely used MCP servers](https://zerohour.day/story/ebc1544cf3efad3cf41d334ede2114e244a0e70e)
- [MindPattern: Local MCP servers keep answering strangers (9 December 2026)](https://mindpattern.ai/s/2026-12-09-local-mcp-servers-keep-answering-strangers)
- [GitHub advisory GHSA-vmp7-252j-cwp7: DNS rebinding in @zereight/mcp-gitlab](https://github.com/zereight/gitlab-mcp/security/advisories/GHSA-vmp7-252j-cwp7)
- [GitHub advisory GHSA-fm8p-53ww-hf6w: DBHub DNS rebinding](https://github.com/bytebase/dbhub/security/advisories/GHSA-fm8p-53ww-hf6w)
- [GitHub advisory GHSA-w48q-cv73-mx4w: MCP TypeScript SDK DNS rebinding protection disabled by default](https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-w48q-cv73-mx4w)
- [VulnCheck: Dropbox Dash MCP server DNS rebinding (CVE-2026-81102)](https://www.vulncheck.com/advisories/dropbox-dash-mcp-server-dns-rebinding-via-missing-host-header-validation)
- [Pluto Security: MCPwnfluence, CVE-2026-27825 and CVE-2026-27826](https://pluto.security/blog/mcpwnfluence-cve-2026-27825-critical/)
- [Pluto Security: Two critical vulnerabilities in GitLab MCP](https://pluto.security/blog/two-critical-vulnerabilities-gitlab-mcp-account-takeover/)
- [Pluto Security: MCP Inspector](https://pluto.security/blog/mcp-inspector/)
- [GitHub: plutosecurity/mcp_binder](https://github.com/plutosecurity/mcp_binder)
- [The New Claw Times: MCPwn, CVE-2026-33032 in nginx-ui](https://newclawtimes.com/articles/mcpwn-cve-2026-33032-nginx-ui-mcp-auth-bypass-actively-exploited/)
- [Model Context Protocol specification: Transports](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports)
- [Varonis: Model Context Protocol DNS rebind attack](https://www.varonis.com/blog/model-context-protocol-dns-rebind-attack)
- [Hive Security: Black Hat Europe 2026 preview](https://hivesecurity.gitlab.io/blog/black-hat-europe-2026/)
- [TechTimes: Black Hat Europe 2026 schedule coverage](https://www.techtimes.com/articles/332360/20261208/black-hat-europe-2026-git-push-flaw-fixed-under-two-hours-prompt-injection-has-no-full-fix.htm)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
