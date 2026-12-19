---
title: "LiteLLM Proxy Vulnerabilities: Any Key Can Become Admin"
short_title: "LiteLLM Proxy Flaws"
description: "LiteLLM proxy vulnerabilities: five advisories let any virtual key steal the master key. Patch to 1.108.33, 1.112.9, 1.113.7 or 1.114.1 and rotate keys."
date: 2026-12-19
order: 509
image: /assets/images/experimental/litellm-proxy-vulnerabilities-admin-takeover.png
image_alt: "LiteLLM proxy vulnerabilities let any virtual key reach proxy admin and steal provider keys"
tags: [LiteLLM, LiteLLM proxy vulnerabilities, AI gateway security, GHSA-6g5v-v6mm-qqfv, LLMjacking, patch management, MCP security]
tldr:
  - "On 18 December 2026 BerriAI published five GitHub security advisories for the LiteLLM proxy, rated 9.9, 9.8, 8.8, 8.2 and 7.5 under CVSS 3.1. None has a CVE identifier yet."
  - "The worst one, GHSA-6g5v-v6mm-qqfv, lets a caller with any valid virtual key, even one limited to a single model, read the proxy's environment, including the master key, by writing the form Content-Type header in mixed case."
  - "A second chain turns any key into proxy_admin through a spend-log query injection, then into command execution inside the container through a custom_code guardrail. An unauthenticated path to the same bug was closed earlier."
  - "Upgrade to 1.108.33, 1.112.9, 1.113.7 or 1.114.1, then rotate the master key and provider keys and audit proxy_admin users. No source reports exploitation in the wild so far."
faq:
  - q: "What are the LiteLLM proxy vulnerabilities disclosed in December 2026?"
    a: "They are five GitHub security advisories BerriAI published for the LiteLLM proxy on 18 December 2026. They cover credential theft through a Content-Type parsing mismatch, a spend-log query injection that grants proxy_admin, a sandbox escape in custom_code guardrails, forged spend records, and server-side request forgery through MCP OAuth discovery."
  - q: "Which LiteLLM versions fix the December 2026 advisories?"
    a: "The fixed releases are 1.108.33, 1.112.9, 1.113.7 and 1.114.1. Version 1.114.0 is still affected. Private registry images v1.108.23-lts-enterprise.1 and v1.112.1-enterprise.1 or later already carried the fixes during the embargo."
  - q: "Is GHSA-6g5v-v6mm-qqfv exploited in the wild?"
    a: "The advisories do not say any of the five flaws were exploited, and The Hacker News and Phoenix Security report no confirmed attacks as of 18 December 2026. Earlier LiteLLM flaws were exploited quickly after disclosure, so treat that as a reason to patch now, not later."
  - q: "Do the LiteLLM December 2026 advisories have CVE numbers?"
    a: "Not at publication. The five issues are tracked only by GitHub advisory IDs, such as GHSA-6g5v-v6mm-qqfv and GHSA-w3rf-r5cc-8jcg. Without a CVE, scanners that match on CVE identifiers and the CISA KEV catalog will not flag them."
  - q: "How do I mitigate the LiteLLM Content-Type bug if I cannot upgrade?"
    a: "BerriAI's workaround is to reject, at a reverse proxy or load balancer in front of LiteLLM, any request whose Content-Type media type is not written in lowercase. Upgrading is still the real fix."
  - q: "Do I need to rotate keys after upgrading LiteLLM?"
    a: "If the proxy was reachable by anyone holding a virtual key you do not fully trust, yes. The bugs expose the master key, salt key, database URL and provider credentials, and an upgrade does not change secrets that were already read."
  - q: "Who found the LiteLLM proxy vulnerabilities?"
    a: "The advisories credit jakored1 for the Content-Type issue, shino-337 and ongteckwu for the forged spend issue, allenxdNZ for the MCP OAuth issue, and Paul with Claude, Anthropic for the spend-log escalation and its unauthenticated path."
  - q: "What is a LiteLLM virtual key?"
    a: "A virtual key is a key the LiteLLM proxy issues to users and applications so they can call models without seeing the real provider API keys. Each one can be restricted to certain models, budgets and routes."
---

Any LiteLLM virtual key, even one locked to a single cheap model, could read the gateway's master key. The trick was not a clever payload but capital letters: write the form `Content-Type` header in mixed case, and the proxy's security checks saw an empty request while the route handler saw everything.

In short: the LiteLLM proxy vulnerabilities disclosed by BerriAI on 18 December 2026 are five GitHub advisories, led by GHSA-6g5v-v6mm-qqfv (CVSS 9.9), that let low-privilege key holders take over the LiteLLM proxy before versions 1.108.33, 1.112.9, 1.113.7 and 1.114.1. The issues were first made public on 18 December 2026 at about 07:15 UTC in the BerriAI/litellm GitHub security advisories, and The Hacker News covered them the same day. No CVE numbers were assigned at publication, and no source reports exploitation yet.

* TOC
{:toc}

## What is LiteLLM and why does a proxy bug matter?

LiteLLM is an open-source AI gateway from BerriAI, published on GitHub as `BerriAI/litellm`, that puts one OpenAI-style API in front of many model providers. The repository had 65,318 stars and 14,216 forks when we checked the GitHub API on 19 December 2026.

An AI gateway is a proxy that holds the real provider API keys and hands out its own keys instead. Teams use it so that hundreds of apps and developers never see the OpenAI, Anthropic, Azure or Bedrock credentials directly.

That design concentrates value. A LiteLLM proxy typically holds every provider key the organisation pays for, a database URL, cloud credentials and the master key. Break the gateway and you get all of them at once.

### What is a virtual key?

A virtual key is a credential the LiteLLM proxy issues to a user, team or application. Admins can restrict each one to certain models, budgets and routes, and many organisations hand them out freely, to interns, CI jobs, internal chatbots and partners.

That is the real story here. Four of the five advisories assume an attacker who holds only a low-value virtual key, or nothing at all. The people you gave limited keys to were never supposed to be able to become admin.

<figure>
  <img src="/assets/images/experimental/litellm-proxy-vulnerabilities-admin-takeover-key-numbers.svg" alt="Four figures: five advisories, top CVSS score 9.9, zero CVE IDs and 65K GitHub stars" width="1200" height="675" loading="lazy">
  <figcaption>Five advisories, a 9.9 at the top and no CVE numbers, on a gateway with about 65,000 GitHub stars. Data: BerriAI advisories, GitHub API.</figcaption>
</figure>

## The five LiteLLM advisories at a glance

BerriAI published the five advisories within two minutes of each other on 18 December 2026, between 07:15 and 07:16 UTC. The fixed releases had shipped a few hours earlier: 1.108.33 at 02:45 UTC and 1.114.1 at 05:02 UTC, according to the GitHub releases API.

| Advisory | CVSS 3.1 | What it allows | Credentials needed |
|---|---|---|---|
| GHSA-6g5v-v6mm-qqfv | 9.9 | Read provider keys, environment variables and the master key | Any virtual key |
| GHSA-pr9m-xfj5-j534 | 9.8 | Unauthenticated path to the spend-log escalation | None |
| GHSA-w3rf-r5cc-8jcg | 8.8 | Spend-log injection to proxy_admin, then container command execution | Any virtual key |
| GHSA-9wxp-g93x-vmcv | 8.2 | Add any amount to the spend ledger, can lock out every key | None |
| GHSA-p8hg-wgxh-3m7x | 7.5 | SSRF to internal hosts and cloud metadata via MCP OAuth | None, but needs a hostile MCP server |

Two days earlier, on 16 December, BerriAI had already published ten lower-severity advisories (CVSS 4.3 to 6.5), mostly about users seeing data from other teams or bypassing model lists. Those are worth patching, but they are not the takeover bugs.

<figure>
  <img src="/assets/images/experimental/litellm-proxy-vulnerabilities-admin-takeover-cvss-scores.svg" alt="Bar chart of CVSS scores for the five LiteLLM proxy advisories, from 9.9 down to 7.5" width="1200" height="675" loading="lazy">
  <figcaption>Two critical and three high-severity issues, all fixed in the same four releases. Data: BerriAI GitHub advisories.</figcaption>
</figure>

## How does GHSA-6g5v-v6mm-qqfv work?

GHSA-6g5v-v6mm-qqfv is a parsing mismatch between two parts of the proxy that read the same request body. BerriAI classes it as CWE-436, interpretation conflict, which means two components disagree about what the same input means.

### Two reads of one request

The proxy reads each request body twice: once during authentication, where it applies the key's restrictions and rejects fields a caller may not set, and again in the route handler. According to the advisory, the two reads treated the `Content-Type` header differently.

For a form content type written in mixed case, the authentication step treated the body as empty. The route handler then parsed the same body as JSON and used every field in it. The checks ran against nothing, and the handler acted on everything.

### What an attacker gets

BerriAI lists two outcomes for a caller with any valid virtual key:

- The proxy can be made to send a provider request to an address the caller picks, carrying the provider API key configured for that model, so the caller receives the key. The same trick reaches internal hosts that only the proxy can see.
- The caller can read environment variables of the proxy process, including the master key, the database URL and cloud credentials.

With the master key, the advisory says, the caller has full admin access. Only routes that read the body again in the handler were affected.

<figure>
  <img src="/assets/images/experimental/litellm-proxy-vulnerabilities-admin-takeover-escalation-chain.svg" alt="Four-step chain from a single-model virtual key to the LiteLLM master key and full admin access" width="1200" height="675" loading="lazy">
  <figcaption>A key meant for one model ends with the master key because the auth check and the handler read the body differently. Data: BerriAI advisories.</figcaption>
</figure>

### The fix, and the switch that undoes it

The fix makes authentication read the body the same way the route handler does. BerriAI also added a setting, `general_settings.parse_request_body_like_route`, and warns that setting it to `false` brings the bug back. Phoenix Security advises leaving it unset. Check that nobody on your team flipped it to silence a compatibility complaint.

## How does the spend-log escalation reach command execution?

GHSA-w3rf-r5cc-8jcg (CVSS 8.8) is a two-step chain from any virtual key to code running inside the LiteLLM container, on any proxy with a database configured.

### Step one: query injection in spend logs

Spend logs are the proxy's records of who called which model and what it cost. The advisory says the proxy wrote some request fields into those logs without checking their types, and a crafted value in one field could change the database query. That let the caller create a new `proxy_admin` user and a virtual key for it. BerriAI tags it CWE-943, improper neutralisation of special elements in a data query.

### Step two: a guardrail that escapes its sandbox

A guardrail in LiteLLM is a check that inspects prompts or responses as they pass through. The `custom_code` type lets an admin supply their own code, which runs in a sandbox. The advisory says a `proxy_admin` could write guardrail code that escaped that sandbox and ran commands as the proxy process.

If that sounds familiar, it should. CVE-2026-40217, which we covered in [the LiteLLM guardrail sandbox escape added to CISA KEV](/experimental/litellm-cve-2026-40217-guardrail-sandbox-escape/), was also a `custom_code` guardrail escape. This is a second escape in the same feature, now reachable from a low-privilege key instead of an admin credential.

BerriAI says the resulting access stays within the LiteLLM container, but the container holds the master key, salt key, database URL and provider credentials.

### The 9.8 that is not a separate bug

GHSA-pr9m-xfj5-j534 carries the higher score, 9.8, but the advisory states plainly that it is not a separate vulnerability. It describes an unauthenticated route into the same spend-log injection, reachable by a request that failed authentication. BerriAI closed it first and separately, in 1.108.21 and 1.111.1, before the full fix. Both of these advisories credit "Paul with Claude, Anthropic".

## The two remaining flaws: forged spend and MCP SSRF

### GHSA-9wxp-g93x-vmcv: a denial of service through billing

When a request fails, LiteLLM bills any guardrail cost recorded for it. For requests rejected at authentication, the proxy read that cost from the request body. A caller with no key could therefore add any amount to the spend ledger with one request that returned HTTP 401.

The impact depends on configuration. If a proxy-wide budget is set with `litellm_settings.max_budget`, the forged amount counts against it, and once exceeded the proxy rejects requests from every key, including the master key, until the budget period resets. Proxies without a database are not affected.

### GHSA-p8hg-wgxh-3m7x: SSRF through MCP OAuth discovery

MCP, the Model Context Protocol, is a standard for connecting AI models to external tools and servers. When an MCP server is registered with OAuth and its endpoints are not set explicitly, LiteLLM reads them from the server's discovery document.

Server-side request forgery (SSRF) means making a server send requests on your behalf to places you cannot reach yourself. Here, the advisory says the proxy did not check where the discovered token and registration endpoints pointed, so a hostile MCP server could name an internal address or the cloud metadata service. Those OAuth routes need no LiteLLM key, and the proxy returned the response to the caller. A metadata response can contain cloud credentials for the instance role.

The catch is the precondition: an attacker needs an OAuth MCP server on your proxy that relies on discovery and that they run or have compromised. MCP trust problems are a recurring theme, as in [the MCP server DNS rebinding flaws we covered earlier](/experimental/mcp-server-vulnerabilities-pluto-dns-rebinding/).

## Who is affected and how do you check?

You are affected if you run the LiteLLM proxy server, not just the Python library as a client, on a version below the fixed releases.

| Release line | Affected | Fixed in |
|---|---|---|
| 1.108 and earlier | below 1.108.33 | 1.108.33 |
| 1.109 to 1.112 | 1.109.0 to below 1.112.9 | 1.112.9 |
| 1.113 | 1.113.0 to below 1.113.7 | 1.113.7 |
| 1.114 | 1.114.0 | 1.114.1 |

The unauthenticated path in GHSA-pr9m-xfj5-j534 has its own, earlier range: below 1.108.21 and 1.109.0 to below 1.111.1.

Enterprise customers on BerriAI's private registry got the fixes during a two-week embargo. The advisories say `v1.108.23-lts-enterprise.1`, `v1.112.1-enterprise.1` or later private images already contain them. Those tags are not public releases.

To check, run `pip show litellm` inside the proxy container, or read the image tag your deployment pulls. Phoenix Security notes that litellm had about 126.5 million PyPI downloads in the month before disclosure, but that figure counts library use as well, so it says nothing about how many proxies are exposed. No source has published an internet-exposure count.

<figure>
  <img src="/assets/images/experimental/litellm-proxy-vulnerabilities-admin-takeover-timeline.svg" alt="Timeline from a 7 October report to the fixed LiteLLM releases and public advisories on 18 December" width="1200" height="675" loading="lazy">
  <figcaption>Fixes shipped a few hours before the advisories, after a two-week private embargo. Data: The Hacker News, BerriAI advisories, GitHub releases.</figcaption>
</figure>

## How to detect exploitation of the LiteLLM proxy vulnerabilities

The advisories publish no indicators of compromise and no MITRE ATT&CK mapping, so detection rests on behaviour. These are the places to look.

### Edge and reverse-proxy logs

- Requests to LiteLLM routes whose `Content-Type` is a form media type written with any uppercase letters. Legitimate clients almost always send lowercase.
- Unauthenticated (HTTP 401) requests that carry guardrail cost fields in their metadata.
- Calls to MCP OAuth registration and token routes, especially from clients that never use MCP.

### LiteLLM's own database and logs

- New `proxy_admin` users or virtual keys that no administrator created. This is the clearest sign of the spend-log escalation.
- New or changed `custom_code` guardrails.
- Spend log entries with odd types or strings in fields that should be numbers, and sudden spend spikes on failed requests.
- According to The Hacker News, Vero Security suggests reviewing spend logs for unexpected `api_base` values and call types, which would show provider requests redirected to an attacker's address.

### Provider and cloud side

- Provider API usage from IP addresses that are not your gateway. A stolen provider key gets used elsewhere, which is the classic LLMjacking pattern.
- Requests from the proxy's host to the cloud instance metadata service, and use of the instance role's credentials from outside your network.

### Our ATT&CK mapping

This mapping is ours, not BerriAI's: Exploit Public-Facing Application (T1190), Unsecured Credentials in environment variables (T1552), Create Account (T1136) for the rogue proxy_admin, and Valid Accounts (T1078) for later use of stolen keys.

## What should defenders do now?

1. **Upgrade the proxy** to 1.108.33, 1.112.9, 1.113.7 or 1.114.1, depending on your release line. Do not stop at 1.114.0.
2. **Rotate secrets** if any untrusted party held a virtual key: the master key, the salt key, every provider API key, the database password and any cloud credentials in the container environment. Upgrading does not un-read a stolen key.
3. **Audit admin accounts** and remove any `proxy_admin` users and keys you cannot account for. Sources disagree on whether an account created before the upgrade keeps working, so assume it does.
4. **Review guardrails**: delete `custom_code` guardrails you do not need. BerriAI recommends avoiding them as a workaround.
5. **Pin MCP OAuth endpoints** explicitly for every OAuth MCP server, and remove MCP servers you do not operate or trust.
6. **Add edge rules** if you cannot patch today: reject non-lowercase `Content-Type` media types at the reverse proxy. If you can accept losing the logs, set `disable_spend_logs: true` and `disable_error_logs: true` under `general_settings` to remove the escalation's write path.
7. **Restrict egress** from the LiteLLM container to the provider endpoints it needs, and block the metadata service unless the proxy requires its instance role.
8. **Track GHSA IDs, not only CVEs.** Until CVE numbers appear, CVE-based scanners and the CISA KEV catalog will not raise these.

## How does this compare with earlier LiteLLM flaws?

This is not LiteLLM's first bad year. The comparison below uses dates from our earlier coverage and from Phoenix Security's write-up.

| Issue | Disclosed | Access needed | Outcome | Exploited? |
|---|---|---|---|---|
| CVE-2026-42208 | April 2026 | None | Pre-auth SQL injection | Yes, within about 36 hours per Phoenix; in CISA KEV |
| CVE-2026-40217 | April 2026 | proxy_admin | custom_code guardrail escape | Yes, added to CISA KEV on 18 November 2026 |
| GHSA-6g5v-v6mm-qqfv | 18 Dec 2026 | Any virtual key | Master key and provider keys | Not reported |
| GHSA-w3rf-r5cc-8jcg | 18 Dec 2026 | Any virtual key | proxy_admin, then container commands | Not reported |

Phoenix Security also lists two supply-chain incidents this year: a March compromise of litellm 1.82.7 and 1.82.8 that shipped credential stealers, and a backdoored 1.107.0 release in October. The Hacker News mentions the October compromise too and says it is unrelated to these advisories.

The pattern matters. Attackers already hunt exposed LiteLLM servers for keys, as Amazon's honeypot data showed in [our piece on ARTEX agents stealing LLM keys](/experimental/artex-ai-agents-steal-llm-api-keys/). A bug that turns any key into the master key fits that playbook exactly.

## What is still unknown?

- **Exploitation.** The advisories do not say whether any flaw was exploited, and none of the three news sources we read reports attacks. That can change quickly.
- **CVE numbers.** None were assigned at publication, according to The Hacker News and Phoenix Security.
- **Persistence after upgrade.** Let's Data Science cites one report saying an admin account created through the escalation could survive the upgrade, while The Hacker News says the advisories do not address the point. Treat rogue accounts as persistent until you remove them.
- **Timeline.** The Hacker News reports that Vero Security says it reported the 9.9 issue on 7 October. The advisory credits a different handle, jakored1, so the two may be separate reports of the same bug. The sources do not say.
- **Exposure.** Nobody has published a count of internet-facing LiteLLM proxies on vulnerable versions.

## Is the fix enough?

It is a real fix, not a band-aid: authentication now parses the body exactly like the handler. But two things in these advisories should worry teams running AI gateways.

First, the `custom_code` guardrail sandbox has now been escaped twice in one year. Code-execution features with a homemade sandbox tend to keep breaking, and the safest setting is off.

Second, the threat model shifted. Many teams treat virtual keys as low-risk tokens they can hand to anyone. These advisories show a virtual key was, until this week, one header away from the master key.

## The bottom line

The LiteLLM proxy vulnerabilities let any holder of a virtual key, and in two cases nobody at all, reach the gateway's master key or its admin role. Upgrade to 1.108.33, 1.112.9, 1.113.7 or 1.114.1 today, rotate every secret the proxy holds, and hunt for `proxy_admin` accounts you did not create. Track these by GHSA ID, because there is no CVE to alert you.

## Sources

- [BerriAI/litellm GitHub security advisories](https://github.com/BerriAI/litellm/security/advisories) (GHSA-6g5v-v6mm-qqfv, GHSA-pr9m-xfj5-j534, GHSA-w3rf-r5cc-8jcg, GHSA-9wxp-g93x-vmcv, GHSA-p8hg-wgxh-3m7x and the 16 December advisories)
- [BerriAI/litellm releases](https://github.com/BerriAI/litellm/releases) and repository metadata via the GitHub API
- [The Hacker News: Critical LiteLLM Proxy Flaws Enable Admin Takeover and AI Provider API Key Theft](https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html)
- [Phoenix Security: LiteLLM Proxy Takeover GHSA-6g5v-v6mm-qqfv](https://phoenix.security/litellm-proxy-takeover-ghsa-6g5v-v6mm-qqfv-master-key-theft/)
- [Let's Data Science: LiteLLM Proxy Flaws Let Any Valid Key Seize Admin Control](https://letsdatascience.com/news/litellm-proxy-flaws-let-any-valid-key-seize-admin-control-5297c200)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
