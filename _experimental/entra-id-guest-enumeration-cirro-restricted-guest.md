---
title: "Entra ID Guest Enumeration: Locked Down, Still 343 Apps"
short_title: "Entra Guest Enumeration"
description: "Entra ID guest enumeration still works at the strictest guest setting: Bishop Fox's Cirro 1.4.0 read 343 service principals as a restricted guest. What to do."
date: 2026-12-01
order: 171
image: /assets/images/experimental/entra-id-guest-enumeration-cirro-restricted-guest.png
image_alt: "Entra ID guest enumeration with Bishop Fox Cirro under the most restrictive guest access setting"
tags: [Entra ID guest enumeration, Cirro, Bishop Fox, Microsoft Entra ID, Microsoft Graph, red team tools, identity security]
tldr:
  - "Microsoft's most restrictive Entra ID guest setting blocks guests from listing users, groups and apps, but Microsoft's own documentation still lets them read individual registered and enterprise applications."
  - "Bishop Fox's Cirro 1.4.0, released on 5 November 2026, turns that gap into a collector: starting from well-known app IDs, a restricted guest in a demo tenant read 343 service principals with 0 requests blocked."
  - "The data includes app role assignments, delegated grants and redirect URIs. Bishop Fox shows how a redirect URI pointing at an unclaimed hostname could become a takeover risk, though its demo stopped short of an attack."
  - "Bishop Fox reported the behaviour to MSRC on 30 July 2026 and says it received no update. Defenders should baseline guest Microsoft Graph traffic and alert on guests reading many distinct apps."
faq:
  - q: "What is Entra ID guest enumeration?"
    a: "It is the collection of directory information, such as users, groups and applications, by an external B2B guest account in a Microsoft Entra ID tenant. Guest settings limit how much a guest can see, but they do not remove every read permission."
  - q: "What is the most restrictive Entra ID guest access level?"
    a: "Microsoft calls it Restricted access, with guestUserRoleId 2af84b1e-32c8-42b7-82bc-daa82404023b. Guests can see their own profile but not other users or the membership of any group, including groups they belong to."
  - q: "Can a restricted guest still read applications in Entra ID?"
    a: "Yes. Microsoft's default permissions table says restricted guests can read properties of registered and enterprise applications and list permissions granted to them. They cannot list all apps, but they can read one when they know its ID."
  - q: "What is Cirro?"
    a: "Cirro is an open-source Rust tool from Bishop Fox, licensed under GPL-3.0, that collects Azure and Entra ID data and loads it into a Neo4j graph to show attack paths across the management plane and the data plane."
  - q: "What does Cirro's --restricted-guest mode do?"
    a: "Added in version 1.4.0, it collects Microsoft Graph data as a restricted guest by reading known applications by ID and following their role assignments to further service principals, instead of calling list endpoints that guests are denied."
  - q: "Is Entra ID guest enumeration a vulnerability?"
    a: "Bishop Fox says the behaviour is documented and therefore not a classic vulnerability, but it still filed a case with MSRC. Reading an app does not grant access to it; the risk comes from what the data reveals, such as stale redirect URIs."
  - q: "How do I detect restricted guest enumeration?"
    a: "Enable Microsoft Graph activity logs, which are off by default, and baseline what guest accounts normally request. Bishop Fox recommends alerting when one account reads many distinct app IDs or service principal object IDs."
  - q: "Should I just block guest access?"
    a: "Removing unused guests and tightening guest settings helps, but even the strictest setting allows application reads. The practical fixes are guest lifecycle hygiene, monitoring Graph activity and cleaning up redirect URIs that point at hostnames you no longer own."
---

Microsoft's strictest guest setting is meant to leave an external guest seeing little more than their own profile. In a test tenant locked to that setting, Bishop Fox's open-source tool Cirro still read 343 service principals, their role assignments and app redirect URIs, and not one request was blocked.

The short answer: Entra ID guest enumeration still works at the most restrictive guest access level, because guests may read individual applications by ID even though they cannot list them. Cirro 1.4.0 automates that, and defenders should treat a guest reading hundreds of apps as a signal worth alerting on.

* TOC
{:toc}

## What is Entra ID guest enumeration?

Entra ID guest enumeration is the gathering of directory information by a B2B guest: an account from another organisation invited into your Microsoft Entra ID tenant to use Teams, SharePoint or a shared app. Enumeration here means reading objects, not breaking into them.

Every tenant has guests. Partners, contractors and auditors get invited and are rarely removed. Microsoft lets administrators decide how much of the directory those guests can see, and many security teams set the strictest level and treat guest visibility as solved.

Bishop Fox's research, published on 12 November 2026 by red team consultant Leron Gray, shows that the strictest level still leaves one category readable: applications. Cirro, the firm's Azure attack-path tool, now has a mode that collects exactly that.

## What do the three Entra ID guest access levels allow?

Microsoft documents three guest access levels, each identified by a `guestUserRoleId`. The table below summarises Microsoft Learn's description and its default permissions comparison.

| Level | guestUserRoleId | Other users | Groups | Applications |
|---|---|---|---|---|
| Same as member users | a0b1b346-4d3e-4e8b-98f8-753987be4970 | Same as members | Same as members | Same as members |
| Limited access (default) | 10dae51f-b6af-4016-8d66-8c2a99b929b3 | Basic profile fields, lookup by object ID if allowed | Membership of non-hidden groups | Read registered and enterprise apps |
| Restricted access | 2af84b1e-32c8-42b7-82bc-daa82404023b | Not even by UPN or object ID | No membership, even of own groups | Read registered and enterprise apps |

Two lines in Microsoft's documentation matter most. First, guests cannot enumerate the full list of users, groups or other directory objects at any level. Second, the restricted guest column still includes reading properties of registered and enterprise applications and listing the permissions granted to them.

Limited access is the default, and Microsoft's FAQ says the setting does not change automatically. A tenant is only at Restricted access if an administrator chose it.

### What is a service principal?

An application object (App registrations in the portal) defines an app: its sign-in audience, redirect URIs, credentials and exposed permissions, and it has a global `appId`. A service principal (Enterprise applications) is the local copy of that app inside one tenant, with its own object ID, its own permission grants and its own user assignments. A multitenant app has one `appId` but a different service principal in every customer tenant.

## How does Cirro's restricted guest mode work?

Cirro's restricted guest mode starts from application IDs that are public and present in most tenants, reads each matching service principal directly, and follows its role assignments to discover more principals. It never calls the list endpoints a guest is denied.

Standard Entra collectors such as AzureHound and ROADtools page through list endpoints for users, applications and service principals, according to Bishop Fox. A restricted guest gets refused on those calls, so those tools return nothing useful. Cirro instead uses the one door Microsoft left open: reading a single object when you already know its ID.

<figure>
  <img src="/assets/images/experimental/entra-id-guest-enumeration-cirro-restricted-guest-traversal-chain.svg" alt="Five-stage diagram of how a restricted guest walks from a known app ID to a graph of service principals." width="1200" height="675" loading="lazy">
  <figcaption>The traversal never lists the directory; it reads known objects and follows the links they expose. Data: Bishop Fox.</figcaption>
</figure>

### Seeds: where the first IDs come from

The starting IDs are called seeds. Cirro offers three options, documented in its collection guide and release notes:

- The default: 18 well-known Microsoft app IDs, including Microsoft Graph, Exchange Online, SharePoint Online, Teams, Azure CLI, Azure PowerShell and Azure Key Vault.
- `--restricted-appids`: the tester supplies their own app IDs, typically third-party SaaS apps the organisation is known to use.
- `--restricted-guest-msapps`: a catalog of 1,753 well-known Microsoft apps, which Bishop Fox says it took from the third-party EntraScopes project. Cirro asks for confirmation before using it.

### Following the links

App roles are permissions an application defines for users or other apps. Assignments of those roles live in a relationship called `appRoleAssignedTo`, and reading it returns the principals that hold a role, with display name, ID and type. Service principals named there can then be read by object ID, and their own assignments followed in turn. Users that appear in an assignment are visible only to the extent the assignment response shows them; Bishop Fox says it found no other path to user data.

The output goes into Cirro's normal pipeline: a local SQLite file, ingested into a Neo4j graph database with the same command used for full Azure collections.

## What could a restricted guest see?

In Bishop Fox's demo tenant, set to Restricted access and queried from a guest account, the catalog run read 343 service principals, 2 application objects, 11 delegated OAuth grants and 6 app role assignments, with 0 requests blocked.

<figure>
  <img src="/assets/images/experimental/entra-id-guest-enumeration-cirro-restricted-guest-key-numbers.svg" alt="Headline numbers from a Cirro restricted guest run: 1,753 seeds tried, 341 found, 343 service principals." width="1200" height="675" loading="lazy">
  <figcaption>The strictest guest setting did not block a single read in Bishop Fox's demo. Data: Bishop Fox.</figcaption>
</figure>

The two collection runs compare as follows:

| Run | Seeds tried | Seeds found | Service principals | App objects | OAuth grants | Role assignments | Blocked |
|---|---|---|---|---|---|---|---|
| Default seeds | 18 | 12 | 14 | 2 | 3 | 6 | 0 |
| Microsoft app catalog | 1,753 | 341 | 343 | 2 | 11 | 6 | 0 |

The two application objects in both runs were test apps the author created for the demo. The service principals carried properties such as display name, `appOwnerOrganizationId` (which separates in-house apps from vendor apps), app roles, whether the account is enabled, its creation date and the app that created it. Application objects exposed their authentication flow type and redirect URIs. One role assignment pointed to a user named "Global Admin".

<figure>
  <img src="/assets/images/experimental/entra-id-guest-enumeration-cirro-restricted-guest-seed-comparison.svg" alt="Bar chart comparing service principals and grants found with default seeds versus the Microsoft catalog." width="1200" height="675" loading="lazy">
  <figcaption>A bigger seed list finds far more service principals, but the role assignments stayed the same. Data: Bishop Fox demo runs.</figcaption>
</figure>

### What a guest still could not see

Bishop Fox does not claim that user profiles, group memberships or secrets came back. Reading an application is not the same as being able to use it, a point the write-up makes itself. The value is reconnaissance: knowing which apps exist, who holds privileged roles on them and where they send sign-in responses.

## Why redirect URIs are the real risk

A redirect URI, also called a reply URL, is the address where Entra ID sends the sign-in response for an app. If that address points at a hostname the owner no longer controls, whoever claims the hostname could receive responses intended for the app.

In the demo, the test app's redirect URI used an Azure App Service-style hostname that no longer resolved, and Bishop Fox says the name was available to register. The write-up explains that the impact depends on the app's delegated permissions, the token types in its sign-in flow and tenant controls such as MFA and Conditional Access, and that in the worst case it could expose a user's session in that app with one click or none. The demo did not show such an attack, and the article does not say the name was claimed.

This is the same class of problem as a dangling DNS record: a forgotten pointer to infrastructure someone else can now own. What Cirro changes is who can find it. A guest who was meant to see nothing can now list the reply URLs of apps they can reach.

## Who is behind Cirro, and how did Microsoft respond?

Cirro is a Bishop Fox project created by Leron Gray, a senior red team consultant who previously worked on Microsoft's Azure Red Team, according to his Bishop Fox profile. The repository went public on 31 March 2026, is written in Rust and is licensed under GPL-3.0. On 1 December 2026 the GitHub API showed 73 stars, 7 forks and two contributors.

Bishop Fox's April write-up describes Cirro's aim as tracing attack paths across both the management plane (identities, role-based access control and resources) and the data plane (secrets and certificates inside services). Its data plane coverage was then limited to Key Vault secrets and certificates.

<figure>
  <img src="/assets/images/experimental/entra-id-guest-enumeration-cirro-restricted-guest-disclosure-timeline.svg" alt="Timeline from the MSRC case in July 2026 to the Cirro 1.4.0 release and write-up in November." width="1200" height="675" loading="lazy">
  <figcaption>Bishop Fox asked MSRC for updates twice before releasing the feature. Data: Bishop Fox, GitHub.</figcaption>
</figure>

Bishop Fox submitted a case to MSRC on 30 July 2026 and asked for updates on 21 September and 27 October, receiving none, according to its timeline. Cirro 1.4.0 shipped on 5 November. Bishop Fox says that because the behaviour is documented it saw no need for formal responsible disclosure. We found no Microsoft statement on the research.

## How does Cirro compare with AzureHound?

AzureHound is SpecterOps' Go collector for BloodHound, and Unit 42 reported in October 2025 that threat actors use it. Unit 42 names Curious Serpens (Peach Sandstorm), and cites Microsoft's reporting on Void Blizzard and the ransomware operator Storm-0501, as having used AzureHound for Entra ID discovery.

| | AzureHound | Cirro 1.4.0 |
|---|---|---|
| Maintainer | SpecterOps | Bishop Fox |
| Language and licence | Go | Rust, GPL-3.0 |
| Graph backend | BloodHound | Neo4j, with the CirroDash dashboard |
| Collection method | Lists via Microsoft Graph and Azure Resource Manager | Same, plus direct-by-ID traversal for restricted guests |
| Works as a restricted guest | No, list calls are denied (per Bishop Fox) | Yes, for apps and service principals |
| Data plane context | Not its focus | Key Vault secrets and certificates |
| Known use by threat actors | Yes, reported by Unit 42 and Microsoft | None reported in the sources we read |

The comparison is about collection, not quality. Bishop Fox itself lists AzureHound, BloodHound OpenGraph, Cartography and ROADtools as tools to consider alongside Cirro. For how BloodHound keeps extending its graph, see our piece on [BloodHound 9.10 adding ESC11 and ESC16](/experimental/bloodhound-9-10-adcs-esc11-esc16-attack-paths/).

## Who is affected, and how do I check exposure?

Any Entra ID tenant that has guest accounts is in scope, at every guest access level. Restricted access narrows what guests see but, by Microsoft's design, not application reads.

To judge your own exposure:

- Check your guest access level in External Identities settings, and remember the default is Limited access, which allows more than the restricted level discussed here.
- Count your guest accounts and when they last signed in. Every stale guest is a credential an outsider controls.
- Review redirect URIs on your app registrations for hostnames you no longer own, especially cloud default domains for retired App Service, storage or CDN resources.
- Look at which users hold app roles on sensitive enterprise apps. If a guest could read those assignments, so could an attacker who phished any guest.

## How to detect Entra ID guest enumeration

Detection has to come from Microsoft Graph telemetry, because the guest is using legitimate read calls with a real token.

### Log sources

- **Microsoft Graph activity logs.** Unit 42 notes these became generally available in April 2024 and are not enabled by default; they need to be exported to your SIEM through diagnostic settings.
- **Entra ID sign-in logs**, including non-interactive sign-ins, to see which guest accounts obtained Graph tokens and from where.
- **Entra ID audit logs**, for follow-on changes such as new credentials on an app or new role assignments.

### Behaviours worth alerting on

- **Breadth per account.** Bishop Fox recommends thresholds on distinct app IDs or service principal object IDs read by one account. Hundreds of distinct apps from a guest is not normal; one app read many times usually is.
- **Guest baselines.** Build a baseline of what guests normally request in Graph, then alert on guests reading `servicePrincipals` and `appRoleAssignedTo` at volume.
- **Failed list calls followed by direct reads.** A guest that is denied a list endpoint and then switches to per-object reads fits this pattern.

### MITRE ATT&CK mapping

Unit 42 maps AzureHound-style collection to Discovery techniques. The ones that fit restricted guest traversal are T1087.004 (Account Discovery: Cloud Account) and T1526 (Cloud Service Discovery), with T1078.004 (Valid Accounts: Cloud Accounts) for the guest identity itself. This mapping is ours, built on the technique IDs Unit 42 uses.

## How to reduce the risk

1. **Remove guests you do not need.** Run access reviews on guest accounts and delete those with no recent sign-in. This shrinks the pool of identities that can enumerate at all.
2. **Fix dangling redirect URIs.** Remove reply URLs that point at hostnames you no longer control, and do not delete a cloud resource before removing every redirect URI that references it.
3. **Turn on Graph activity logging.** Without it you cannot see this enumeration, or AzureHound's.
4. **Apply Conditional Access to guests.** Unit 42 notes Conditional Access can block collection tools even with valid credentials; require MFA and compliant conditions for guest sign-ins.
5. **Set guest access to Restricted where it fits.** It does not stop app reads, but it removes user and group visibility. Microsoft lists Forms, Project Online, Viva Engage and Planner in SharePoint as not yet supported with it, so test first.
6. **Audit app role assignments on sensitive apps.** Assume an outsider can learn who holds them and plan phishing protection for those users.

For a related identity attack that abuses Entra app consent rather than reads, see [BluePhishing and Entra Agent ID](/experimental/bluephishing-entra-agent-id-consent-phishing/). For stolen app secrets used across tenants, see [Key Eater](/experimental/key-eater-entra-id-app-credentials-msp-attack/).

## The catch: what this does not prove

The results come from one demo tenant built by the researcher, with two test apps of its own. Bishop Fox does not measure how many real tenants have dangling redirect URIs or privileged role assignments visible to guests.

The 1,753-app catalog is a third-party list and will miss custom and third-party apps; in the demo, 1,412 of its entries were not present. And enumeration is not access. A guest who reads an app learns about it; using that knowledge still requires a second weakness, such as a claimable redirect hostname or a phishable privileged user.

There is no indication of Cirro's restricted guest mode in real intrusions in any source we read.

## Open questions

- **Will Microsoft change the permission?** Microsoft had not answered Bishop Fox's MSRC case by the time of release, and its documentation still lists application reads for restricted guests.
- **How common are dangling redirect URIs?** The research shows the risk conceptually with one demo app, not with prevalence data.
- **Will other collectors copy the technique?** The method relies on documented behaviour, so nothing stops AzureHound, ROADtools or attacker tooling from adding it.
- **Do Graph activity logs capture every call Cirro makes?** Neither source tests detection coverage against this mode directly.

## The bottom line

Restricted guest access in Entra ID limits what guests see about people, not about applications. Cirro 1.4.0 shows that a single guest can map hundreds of service principals, their privileged assignments and their redirect URIs without a single blocked request. Clean up guests and stale reply URLs, and switch on Graph activity logging so you can see who is reading.

## Sources

- [Bishop Fox: Inside Cirro, Enumeration as a Restricted Guest](https://bishopfox.com/blog/inside-cirro-enumeration-as-a-restricted-guest)
- [Bishop Fox: Inside Cirro, Attack Paths, Cloud Graphs and Extensible Schemas](https://bishopfox.com/blog/inside-cirro-attack-paths-cloud-graphs-and-extensible-schemas)
- [Bishop Fox: Cirro tool page](https://bishopfox.com/tools/cirro)
- [GitHub: BishopFox/cirro repository and collection guide](https://github.com/BishopFox/cirro)
- [GitHub: Cirro v1.4.0 release notes](https://github.com/BishopFox/cirro/releases/tag/v1.4.0)
- [Microsoft Learn: Restrict guest access permissions in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-restrict-guest-permissions)
- [Microsoft Learn: Default user permissions in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/users-default-permissions)
- [Unit 42: Cloud Discovery With AzureHound](https://unit42.paloaltonetworks.com/threat-actor-misuse-of-azurehound/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
