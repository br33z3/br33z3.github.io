---
title: "BloodHound 9.10: ESC11 and ESC16 Join the Attack Graph"
short_title: "BloodHound 9.10"
description: "BloodHound 9.10 adds ADCS ESC11 and ESC16 attack paths, a Marketplace and SharpHound 2.18. What changed, what is Enterprise-only and how to fix both flaws."
date: 2026-11-28
order: 34
image: /assets/images/experimental/bloodhound-9-10-adcs-esc11-esc16-attack-paths.png
image_alt: "BloodHound 9.10 release adding ADCS ESC11 and ESC16 attack path edges"
tags: [BloodHound 9.10, ADCS, ESC11, ESC16, Active Directory, SharpHound, red team tools]
tldr:
  - "SpecterOps released BloodHound v9.10.0 on 16 November 2026 and the v9.10.1 fix release on 19 November, alongside SharpHound v2.18.0 and OpenHound v0.5.1."
  - "The headline additions are two ADCS escalation paths: ESC11 (NTLM relay to the CA's RPC interface) and ESC16 (the CA disables the SID security extension), with new edges CoerceAndRelayNTLMToADCSRPC and ADCSESC16."
  - "The release notes list ESC11 and ESC16 analysis under BloodHound Enterprise. Community Edition users get the new Marketplace page, and SharpHound v2.18.0 is required to collect the data."
  - "Both misconfigurations can be fixed with one CA registry change each, plus full strong certificate mapping enforcement on domain controllers for ESC16."
faq:
  - q: "What is new in BloodHound 9.10?"
    a: "BloodHound v9.10.0 adds ADCS ESC11 and ESC16 analysis, a Marketplace page in Community Edition for OpenGraph extensions, better GitHub and Okta collection through OpenHound, a rewritten PostgreSQL driver and graph image export in Enterprise. v9.10.1 followed three days later with configurable PostgreSQL traversal limits."
  - q: "What is ADCS ESC11?"
    a: "ESC11 is a certificate authority that does not require packet privacy on its ICPR RPC interface, because the IF_ENFORCEENCRYPTICERTREQUEST flag is missing. NTLM authentication relayed to that interface can be used to request a certificate as the relayed account. Compass Security named it in November 2022."
  - q: "What is ADCS ESC16?"
    a: "ESC16 is a certificate authority that has the SID security extension (OID 1.3.6.1.4.1.311.25.2) in its disabled extensions list, so no certificate it issues carries that extension. If domain controllers are not in full strong mapping enforcement, they fall back to weaker certificate mapping."
  - q: "Does BloodHound Community Edition detect ESC11 and ESC16?"
    a: "The 16 November release notes describe ESC11 and ESC16 support and findings as BloodHound Enterprise features. SharpHound v2.18.0 collects the underlying CA settings, but Community Edition users should not expect the new findings unless SpecterOps says otherwise."
  - q: "How do I fix ESC11 and ESC16?"
    a: "For ESC11, set IF_ENFORCEENCRYPTICERTREQUEST in the CA's InterfaceFlags and restart the certificate service. For ESC16, remove the SID extension OID from the CA's DisableExtensionList, keep the CA patched to KB5014754 or later and set StrongCertificateBindingEnforcement to 2 on domain controllers."
---

Two Active Directory Certificate Services (ADCS) misconfigurations that pentesters have been abusing for years finally show up as edges in BloodHound. Version 9.10, released on 16 November 2026, maps ESC11 and ESC16 into the attack graph, but the release notes put that analysis in the paid Enterprise product.

In short: BloodHound 9.10 adds detection of two certificate authority weaknesses that can turn a relayed login or a weak certificate mapping into domain compromise, and both can be fixed today with one registry setting each, whichever BloodHound edition you run.

## What is new in BloodHound 9.10?

BloodHound 9.10 is a feature release of SpecterOps' open-source attack path tool, shipped with matching collector updates. The GitHub API shows the BloodHound repository at 3,617 stars and 403 forks under the Apache-2.0 licence.

| Date | Release | Notes |
|---|---|---|
| 9 Nov 2026 | v9.10.0-rc1 | First release candidate |
| 12 Nov 2026 | SharpHound v2.18.0 | Collects ESC11 and ESC16 CA settings |
| 16 Nov 2026 | BloodHound v9.10.0, OpenHound v0.5.1 | Feature release |
| 19 Nov 2026 | BloodHound v9.10.1 | Configurable PostgreSQL traversal limits |

SharpHound v2.18.0 was tagged on GitHub on 12 November and listed in the 16 November release notes. AzureHound had no release.

<figure>
  <img src="/assets/images/experimental/bloodhound-9-10-adcs-esc11-esc16-attack-paths-release-timeline.svg" alt="Timeline of BloodHound 9.10 releases from the release candidate on 9 November to v9.10.1." width="1200" height="675" loading="lazy">
  <figcaption>The collector shipped four days before the 9.10.0 feature release, and the fix release followed three days later.</figcaption>
</figure>

According to the official release notes, the main changes are:

- **ADCS ESC11 support:** BloodHound ingests the CA's RPCEncryptionEnforced property and builds a new CoerceAndRelayNTLMToADCSRPC edge, with an Enterprise finding for Tier Zero accounts.
- **ADCS ESC16 support:** it ingests the CA's disabled extensions setting and builds a new ADCSESC16 edge, with a finding for non-Tier Zero principals that hold ESC16 privileges.
- **Community Edition Marketplace:** a searchable page listing OpenGraph extensions, community extensions and integrations.
- **OpenHound collection:** GitHub OIDC identity providers, enterprise GitHub App installations, and tuning for large Okta tenants.
- **PostgreSQL:** a rewrite of the graph driver, followed in v9.10.1 by configurable traversal limits.

If you track open-source red team tooling, compare this with the one-developer [ARES red team platform](/experimental/ares-red-team-platform-active-directory-cloud/), which consumes BloodHound data to plan its Active Directory attacks.

## What is ADCS ESC11?

ESC11 is NTLM relay to a certificate authority's RPC interface. Compass Security researcher Sylvain Heiniger named it in a post dated 16 November 2022, extending the ESC1 to ESC10 series from SpecterOps and Oliver Lyak.

The weakness is a CA that accepts certificate requests over the ICPR RPC interface without packet privacy. That happens when the IF_ENFORCEENCRYPTICERTREQUEST flag is missing from the CA's InterfaceFlags. Compass says the flag is on by default from Windows Server 2012, but some organisations removed it to keep old clients working.

The result, per Compass and the Certipy wiki, is that an attacker who coerces and relays NTLM authentication from a privileged machine or user can obtain a certificate as that identity. ESC8 does the same against the web enrolment endpoint; ESC11 reaches the CA over RPC.

<figure>
  <img src="/assets/images/experimental/bloodhound-9-10-adcs-esc11-esc16-attack-paths-esc11-attack-chain.svg" alt="Four-stage flow showing how ESC11 turns a relayed NTLM login into a certificate." width="1200" height="675" loading="lazy">
  <figcaption>ESC11 needs only a CA without the encryption flag and a relayed privileged login to yield a certificate.</figcaption>
</figure>

## What is ADCS ESC16?

ESC16 is a CA-wide setting that strips the SID security extension (OID 1.3.6.1.4.1.311.25.2) from every certificate the CA issues. The Certipy wiki, maintained by Oliver Lyak, documents it and dates it to May 2025. I could not find a second independent write-up, so treat the details below as the wiki's description.

That extension is what lets domain controllers tie a certificate firmly to an account after Microsoft's KB5014754 changes. The wiki says that when it is missing and domain controllers are not in full enforcement (StrongCertificateBindingEnforcement not set to 2), they fall back to weaker mapping. That reopens attacks similar to Certifried (CVE-2022-26923). A CA that predates the May 2022 updates behaves the same way, because it cannot add the extension at all.

## The catch: what Community Edition users get

The 16 November release notes label ESC11 and ESC16 support and their findings as BloodHound Enterprise features. Community Edition gets the Marketplace and the general fixes. SharpHound v2.18.0 collects the CA settings either way, but do not assume your free deployment will show the new edges until you check.

There are two smaller caveats:

- The release notes call the ESC16 setting both DisabledExtensions and DisableExtensionList in different sections. The registry value itself is DisableExtensionList.
- The notes warn that Enterprise will soon stop normalising collector values. Older AzureHound (below v3.1.0) and OpenHound (below v0.3.0) can then create duplicate nodes, so upgrade collectors first.

None of this needs BloodHound to find. Certipy's find command already flags both issues, and a plain registry check on each CA does too.

## How do defenders fix ESC11 and ESC16?

Fix the CA settings directly. Both checks take minutes, and attackers with automated tooling are moving fast: the FBI warned on 13 November that some [ARTEX framework](/experimental/artex-framework-why-so-popular/) intrusions reached privileged access in under three hours, as summarised by SpecterOps.

| Issue | Check | Fix | Watch for |
|---|---|---|---|
| ESC11 | CA InterfaceFlags lacks IF_ENFORCEENCRYPTICERTREQUEST | Set the flag, restart certsvc, test old clients | Event 4886 requests for privileged accounts; NTLM logons (4624) where source IP and name do not match |
| ESC16 | SID extension OID in policy DisableExtensionList | Remove the OID, restart certsvc, patch the CA | Domain controllers not in full enforcement |

Further steps:

1. Set StrongCertificateBindingEnforcement to 2 on every domain controller. The Certipy wiki recommends this for ESC9, ESC10 and ESC16 together.
2. Reduce NTLM and coercion paths: enforce signing, segment the network and disable NTLM where you can, as Compass recommends.
3. Upgrade to SharpHound v2.18.0 and BloodHound v9.10.1, then rerun collection so CA objects carry the new properties.
4. Treat every CA host as Tier Zero. A CA misconfiguration is a domain compromise waiting to happen.

For broader coverage of fast, automated intrusions, see our guide on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## The bottom line

BloodHound 9.10 brings two long-known ADCS escalation paths, ESC11 and ESC16, into the attack graph, which is good news for teams that live in BloodHound. But the new findings sit in the Enterprise edition, and both flaws are one registry value away from fixed. Check your certificate authorities this week rather than waiting for a graph to tell you.

## Sources

- SpecterOps, [BloodHound release notes, 2026-11-16](https://bloodhound.specterops.io/resources/release-notes/2026-11-16)
- SpecterOps, [BloodHound release summary](https://bloodhound.specterops.io/resources/release-notes/summary)
- GitHub, [SpecterOps/BloodHound releases](https://github.com/SpecterOps/BloodHound/releases) and repository data via the GitHub API, accessed 28 November 2026
- GitHub, [SpecterOps/bloodhound-docs pull request 519, Release: 2026-11-16](https://github.com/SpecterOps/bloodhound-docs/pull/519)
- Certipy wiki, [Privilege Escalation (ESC11 and ESC16)](https://github.com/ly4k/Certipy/wiki/06-%E2%80%90-Privilege-Escalation)
- Compass Security, [Relaying to AD Certificate Services over RPC](https://blog.compass-security.com/2022/11/relaying-to-ad-certificate-services-over-rpc/), 16 November 2022
- SpecterOps, [FBI ARTEX warning and attack paths](https://specterops.io/blog/2026/11/19/blog-fbi-artex-warning-attack-paths/), 19 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
