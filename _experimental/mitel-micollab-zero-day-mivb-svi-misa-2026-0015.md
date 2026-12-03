---
title: "Mitel MiCollab Zero-Day: MiVB SVI Hit, No Patch Yet"
short_title: "Mitel MISA-2026-0015"
description: "Mitel MiCollab zero-day warning: MISA-2026-0015 says MiCollab 10.3.0.18 and MiVB SVI R2.1.0.9-2 are exploited, with no CVE, no patch and only hardening scripts."
date: 2026-12-03
order: 258
image: /assets/images/experimental/mitel-micollab-zero-day-mivb-svi-misa-2026-0015.png
image_alt: "Mitel MiCollab zero-day advisory MISA-2026-0015 covering MiCollab and MiVB SVI with no patch available"
tags: [Mitel MiCollab zero-day, MISA-2026-0015, MiVB SVI, Mitel MiCollab, vulnerability management, unpatched vulnerability]
tldr:
  - "On 2 December 2026 Mitel published MISA-2026-0015, saying vulnerabilities in MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited."
  - "Affected: MiCollab 10.3 (10.3.0.18) and earlier, and MiVB SVI R2.1.0.9-2 and earlier. Mitel lists no CVE IDs and no fixed versions: security updates are still in development."
  - "The only protection today is Mitel's hardening guidance and scripts in KB000129466, which restrict access to the affected services and which Mitel warns are service impacting."
  - "This comes two weeks after the MISA-2026-0012 MiCollab flaws were exploited before their patch, so a fully patched MiCollab 10.3.0.18 server is still listed as affected."
faq:
  - q: "What is Mitel MISA-2026-0015?"
    a: "MISA-2026-0015 is a Mitel security advisory first issued on 2 December 2026, titled MiCollab and MiVB SVI Critical Security Update. It says vulnerabilities in both products are being actively exploited and rates the issue critical."
  - q: "Is there a patch for the Mitel MiCollab zero-day?"
    a: "Not yet. Mitel says security updates are in development. Until they ship, Mitel offers hardening configuration guidance and scripts in knowledge base article KB000129466."
  - q: "Which Mitel versions are affected by MISA-2026-0015?"
    a: "Mitel lists MiCollab 10.3 (10.3.0.18) and earlier, and MiVoice Business Solution Virtual Instance (MiVB SVI) R2.1.0.9-2 and earlier. Products past end of support are excluded from the advisory, which does not mean they are safe."
  - q: "What is the CVE for the Mitel MiVB SVI vulnerability?"
    a: "There is none yet. The advisory lists no CVE IDs, weakness types or affected components, and SecurityOnline reported that the flaws were not in CISA's KEV catalog when it covered them on 3 December."
  - q: "Is MISA-2026-0015 the same as CVE-2026-133323?"
    a: "Nobody has said so. CVE-2026-133323 is one of five MiCollab flaws in the earlier advisory MISA-2026-0012, patched on 16 November. Mitel's new advisory does not mention them, and it still lists the patched MiCollab 10.3.0.18 as affected."
  - q: "Do the Mitel hardening scripts break anything?"
    a: "Mitel says plainly that the mitigations are service impacting to MiCollab and MiVB SVI functionality. Plan a change window and tell users which features may stop working."
  - q: "Who is exploiting Mitel MiCollab and MiVB SVI?"
    a: "Mitel has not named an attacker, a campaign or victims for MISA-2026-0015. For the earlier November attacks, Accenture APEX Labs linked the activity to no named group and called it consistent with data-theft extortion."
---

Mitel says attackers are exploiting its MiCollab and MiVoice Business servers right now, and it has no patch to give you. The new advisory has no CVE number, names no vulnerable component, and lists even the fully patched MiCollab build as affected.

In short: the Mitel MiCollab zero-day warning, advisory MISA-2026-0015, was first published by Mitel on 2 December 2026. It covers MiCollab 10.3 (10.3.0.18) and earlier and MiVoice Business Solution Virtual Instance (MiVB SVI) R2.1.0.9-2 and earlier, both under active exploitation, with only service-impacting hardening scripts available until fixes ship.

* TOC
{:toc}

## What is the Mitel MiCollab zero-day in MISA-2026-0015?

It is a set of vulnerabilities that Mitel has not described, in two products, that Mitel itself says attackers are using. The advisory is titled "MiCollab and MiVB SVI Critical Security Update", carries revision 1.0, and its first issue date and last update are both 2 December 2026.

A zero-day is a flaw that attackers exploit before the vendor has a fix available. That is exactly the position here: Mitel's advisory states that security updates are in development.

The advisory is short. It gives a summary, an affected-products table, a mitigation pointer and a revision history. It does not give:

- CVE identifiers
- CVSS scores (only an overall rating of critical)
- weakness types or the affected component
- indicators of compromise
- any detail on who is exploiting the flaws or how

SecurityOnline, which covered the advisory on 3 December, confirmed the same gaps and noted that no public proof of concept had been reported.

<figure>
  <img src="/assets/images/experimental/mitel-micollab-zero-day-mivb-svi-misa-2026-0015-by-the-numbers.svg" alt="Four figures from MISA-2026-0015: two exploited products, zero CVE IDs, zero fixed builds, one KB article." width="1200" height="675" loading="lazy">
  <figcaption>On day one, defenders got a warning and a hardening article, but no CVE and no fixed build. Data: Mitel.</figcaption>
</figure>

## Which Mitel products and versions are affected?

Mitel lists two products. MiCollab is Mitel's unified communications suite, and MiVB SVI is MiVoice Business deployed as a Solution Virtual Instance.

| Product | Affected versions (Mitel) | Fixed version | Interim action |
|---|---|---|---|
| MiCollab | 10.3 (10.3.0.18) and earlier | None yet | Hardening guidance and scripts, KB000129466 |
| MiVoice Business Solution Virtual Instance (MiVB SVI) | R2.1.0.9-2 and earlier | None yet | Hardening guidance, KB000129466 |

Two details in that table matter more than they look.

### The patched MiCollab build is still affected

MiCollab 10.3.0.18 is the release that Mitel told customers to run, with patch KB000129195, to fix the five flaws in advisory MISA-2026-0012 in November. The new advisory lists 10.3.0.18 and earlier as affected. SecurityOnline reads this as meaning the November patches do not close the new gap. Mitel's table is also internally odd: it tells customers to update to the current version while listing that same version as affected.

### End-of-support releases are simply left out

Mitel says products that have reached end of support are not covered. That is a scoping statement, not a statement that they are immune. If you run an older MiCollab or MiVoice Business release, assume you are at least as exposed and have no fix coming.

## How does this relate to the November MiCollab attacks?

This is the second Mitel exploitation story in under three weeks, and the first one shows why the second one deserves urgency. We covered the earlier campaign in detail in [Mitel MiCollab CVE-2026-133323: Root in 30 Minutes](/experimental/mitel-micollab-cve-2026-133323-awv-exploited/).

Here is the short version, from Mitel, Accenture APEX Labs and Field Effect:

- Mitel published MISA-2026-0012 on 16 November 2026, fixing five flaws in MiCollab's Audio, Web and Video Conferencing (AWV) component, including CVE-2026-133323, rated 10.0.
- Accenture APEX Labs assesses with high confidence that the flaws were exploited before that advisory, after finding a web shell on a victim server before 23:00 UTC on 15 November.
- A second organisation's MiCollab server had kept a persistent HTTPS channel to the same attacker infrastructure since 9 November.
- According to Field Effect, CISA added all five flaws to its Known Exploited Vulnerabilities (KEV) catalog on 25 November. KEV is CISA's list of flaws with confirmed exploitation, which US federal agencies must fix by a deadline.

<figure>
  <img src="/assets/images/experimental/mitel-micollab-zero-day-mivb-svi-misa-2026-0015-timeline.svg" alt="Timeline from the 9 November tunnel to the 2 December MISA-2026-0015 warning and the NHS alert." width="1200" height="675" loading="lazy">
  <figcaption>Two Mitel advisories, both tied to live exploitation, landed 16 days apart. Data: Accenture, Mitel, CISA via Field Effect, NHS England.</figcaption>
</figure>

### Is MISA-2026-0015 the same bug?

Nobody has said so, and the evidence points both ways. The new advisory has a different number, adds a second product (MiVB SVI), and is Mitel's first statement that exploitation is happening. SecurityOnline reported that Mitel has not said whether the new flaws relate to the November attacks. Until Mitel publishes CVEs, treat it as a separate, unpatched problem on the same servers.

## What did attackers do with MiCollab last time?

Mitel gives no attack details for MISA-2026-0015. The November case is the best public guide to what an attacker can do after taking over a Mitel server, so it is worth walking through at a conceptual level.

Accenture APEX Labs reconstructed one intrusion minute by minute. The attacker:

1. Checked the MiCollab version, then bypassed authentication about one minute later.
2. Uploaded files and ran the first web shell command at around 12 minutes. A web shell is a small script on a web server that lets an attacker run commands through ordinary web requests.
3. Reached root between 15 and 30 minutes in, which reset the system logs as a side effect.
4. Recovered the stored LDAP connector credentials at about 32 minutes and used them to bind to a domain controller over LDAPS.
5. Filtered web shell requests out of the local logs.
6. Ran a Kerberoasting script at around 90 minutes. Kerberoasting is requesting Kerberos service tickets for service accounts and cracking them offline to recover passwords.
7. Moved to backup and database servers 20 to 23 hours later, dumped databases and sent the data out over HTTPS.

<figure>
  <img src="/assets/images/experimental/mitel-micollab-zero-day-mivb-svi-misa-2026-0015-attack-chain.svg" alt="Six-stage MiCollab attack chain from AWV exploit and web shell to LDAP credential reuse and data theft." width="1200" height="675" loading="lazy">
  <figcaption>In the November case a phone and collaboration server became the door to Active Directory. Data: Accenture APEX Labs.</figcaption>
</figure>

Accenture assesses with moderate confidence that AI-assisted tooling drove parts of that intrusion, without naming the services. It links the activity to no named group and calls it consistent with a data-theft extortion operation.

<figure>
  <img src="/assets/images/experimental/mitel-micollab-zero-day-mivb-svi-misa-2026-0015-minutes-to-domain.svg" alt="Bar chart of minutes from first request to root, domain controller bind and Kerberoasting in the November case." width="1200" height="675" loading="lazy">
  <figcaption>The attacker had root in 30 minutes and a domain login two minutes later. Data: Accenture APEX Labs.</figcaption>
</figure>

The lesson for MISA-2026-0015 is about speed and reach. A Mitel server often holds directory credentials, so a compromise is an identity problem, not an appliance problem. We have seen the same pattern with [the LDAP signing bypass CVE-2026-70229](/experimental/ldap-signing-bypass-cve-2026-70229-ntlm-relay/), where one foothold leads straight to the domain.

## Who is affected and how do you check exposure?

You are in scope if you run either product at or below the listed versions, and especially if any part of it is reachable from the internet. Mitel's advisory singles out customers connected to unsecured networks.

### Quick exposure checklist

- **Inventory:** find every MiCollab and MiVB SVI instance, including lab, disaster-recovery and partner-managed ones. Record the exact build.
- **Version:** MiCollab 10.3.0.18 or earlier, or MiVB SVI R2.1.0.9-2 or earlier, means affected.
- **Reachability:** check what your firewall, reverse proxy and MiVoice Border Gateway (MBG) publish to the internet. Field Effect and Accenture both point at paths published through MBG as part of the November exposure.
- **History:** if the MiCollab server was internet-facing before 16 November and you never hunted for the November indicators, do that first.

## How do you detect exploitation?

Mitel published no indicators for MISA-2026-0015, so detection has to rest on behaviour. The November case shows which behaviours matter, and they are generic enough to catch a new bug used the same way.

### Log sources that still work after the attacker cleans up

Accenture's key finding was that local logs were reset and filtered. Hunt upstream instead:

- reverse proxy, WAF and load balancer logs in front of MiCollab
- firewall and NetFlow data for outbound traffic from the Mitel servers
- domain controller security logs for logons by the MiCollab LDAP connector account
- Kerberos service ticket logs on domain controllers

### Behaviours to alert on

| Signal | Why it matters | Source |
|---|---|---|
| New files under a /pictures/ path, or shell.asp or shell.jsp | Web shell location in the November case | Accenture, Field Effect |
| Requests to /awcuser/cgi-bin/ from unknown sources | AWV paths used in the November case | Field Effect |
| Round-the-clock HTTPS from the Mitel server | Data staging and exfiltration | Accenture |
| IP-echo lookups such as api.ipify.org from the server | Attacker checking its egress address | Accenture |
| LDAP connector account authenticating to many DCs | Stolen stored credentials in use | Accenture |
| Bursts of RC4 Kerberos service tickets | Kerberoasting | Accenture |
| Cloudflare quick tunnel traffic | Covert access channel | Accenture |

### MITRE ATT&CK techniques to map

Accenture lists 15 techniques for the November intrusion. The most useful for detection engineering are T1190 (exploit public-facing application), T1505.003 (web shell), T1068 (privilege escalation), T1070.002 (clear Linux or Mac system logs), T1552.001 (credentials in files), T1558.003 (Kerberoasting) and T1572 (protocol tunneling). Use [Accenture's report](https://accenture.github.io/cyber-intelligence/micollab-exploitation/) for the full indicator list rather than copying it.

## What should defenders do now?

The order matters, because the mitigation can break features and there is no patch to fall back on.

1. **Read KB000129466 and apply Mitel's hardening scripts** on MiCollab 10.3 and the hardening guidance on MiVB SVI. It is the only protection Mitel offers today.
2. **Plan for service impact.** Mitel warns that the mitigations are service impacting. Agree a change window and tell users what may stop working.
3. **Remove internet exposure** of MiCollab and MiVB SVI wherever the business can live without it, including paths published through MBG.
4. **Confirm the November fixes are in place:** MiCollab 10.3.0.18 with KB000129195, plus the earlier MISA-2026-0006 fixes. They do not fix MISA-2026-0015, but they close the known holes.
5. **Image exposed servers before changing them**, so evidence survives, as Accenture advised for the November case.
6. **Hunt upstream** using the behaviours above, back to early November.
7. **Rotate the LDAP connector and service account credentials** if you find any sign of compromise, and treat it as a possible Active Directory compromise.
8. **Watch the advisory** for revision 2.0. With MISA-2026-0012, Mitel added the CVE IDs in a later revision eight days after first publication.

NHS England Digital issued alert CC-4908 on 3 December, strongly encouraging affected organisations to review the advisory and apply the mitigations, according to search results describing the alert. We could not open the alert page itself.

## How does this compare with other unpatched, exploited flaws?

An exploited flaw with no patch is rare but not new this year. The response pattern is the same: cut exposure, harden, hunt, and wait for the fix.

| Case | Exploited? | Patch at disclosure? | CVE at disclosure? | Interim fix |
|---|---|---|---|---|
| Mitel MISA-2026-0015 (Dec 2026) | Yes, per Mitel | No | No | Hardening scripts, service impacting |
| Mitel MISA-2026-0012 (Nov 2026) | Yes, before patch (Accenture) | Yes, KB000129195 | Added on 24 Nov | Restrict AWV access |
| [Danfoss AK-SM 800A](/experimental/danfoss-ak-sm-800a-vulnerabilities-kev/) | Three older flaws in KEV | CVE-2026-129713 fix due in 5.5.x, no date | Yes | Take controllers off the internet |
| [Idunno.AntiCsrf CVE-2026-131914](/experimental/idunno-anticsrf-cve-2026-131914-aspnet-rce/) | Yes, per Mandiant | No, and none coming | Yes | Remove the module |

The Mitel case stands out for one reason: defenders get less to work with than usual. No CVE means vulnerability scanners will not flag it, and no component name means you cannot narrow the hardening to a single feature.

## What is still unknown?

Several basic questions have no public answer yet:

- **Which vulnerabilities?** No CVE, weakness type or component is named.
- **Same attacker or new one?** Mitel has not linked the activity to the November campaign or named any actor.
- **How many victims?** No victims or counts have been disclosed.
- **When will a fix ship?** Mitel gives no date.
- **Will CISA add it to KEV?** SecurityOnline reported it was not in the KEV catalog on 3 December, and there is no CVE to list yet.
- **Which features do the scripts break?** The advisory says the mitigations are service impacting but leaves the detail to KB000129466, which was not publicly readable when we checked.

## The bottom line

Mitel's MISA-2026-0015 says MiCollab and MiVB SVI are being exploited and that no patch exists, and even a fully patched MiCollab 10.3.0.18 server is on the affected list. Apply the KB000129466 hardening now, take the servers off the internet where you can, and hunt upstream logs, because the last attacker through a Mitel server reached Active Directory in about half an hour.

## Sources

- Mitel, [MISA-2026-0015: MiCollab and MiVB SVI Critical Security Update](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015), first issued 2 December 2026
- SecurityOnline, [Mitel MiCollab and MiVB SVI Zero-Day Exploited in the Wild](https://securityonline.info/mitel-micollab-mivb-svi-zero-day-exploited/), 3 December 2026
- Mitel, [MISA-2026-0012: MiCollab Multiple Vulnerabilities](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012), issued 16 November 2026, updated 24 November 2026
- Accenture APEX Labs, [MiCollab exploitation report](https://accenture.github.io/cyber-intelligence/micollab-exploitation/), November 2026
- Field Effect, [Active exploitation of Mitel MiCollab](https://fieldeffect.com/blog/active-exploitation-micollab), 1 December 2026
- NHS England Digital, [Cyber alert CC-4908](https://digital.nhs.uk/cyber-alerts/2026/cc-4908), 3 December 2026 (page not reachable from our tools; described in search results)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
