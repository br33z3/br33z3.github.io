---
title: "BluePhishing: One Consent Click, 250 Agent Identities"
short_title: "BluePhishing"
description: "BluePhishing abuses Microsoft Entra Agent ID consent: one approval lets an attacker mint up to 250 agent identities. How it works and how to detect it."
date: 2026-11-29
order: 92
image: /assets/images/experimental/bluephishing-entra-agent-id-consent-phishing.png
image_alt: "BluePhishing attack turning one Entra Agent ID consent into many attacker-controlled agent identities"
tags: [BluePhishing, Microsoft Entra Agent ID, consent phishing, OAuth security, Proofpoint, identity security, threat detection]
tldr:
  - "BluePhishing is a proof-of-concept technique Proofpoint published on 9 November 2026. It abuses consent to a malicious third-party agent blueprint in Microsoft Entra Agent ID."
  - "After one consent, the attacker's blueprint can create agent identities inside the victim tenant. Proofpoint, citing Microsoft limits, says one blueprint can hold up to 250 of them, against one service principal for a classic OAuth app."
  - "Permissions that agent identities inherit from a blueprint do not show in the Entra admin center or Microsoft Graph, only inside tokens at runtime, which makes auditing hard."
  - "Proofpoint has seen no in-the-wild use. The fix is the same discipline as for app consent phishing: restrict user consent, review grants, and watch the audit log for new blueprint principals and agent identities."
faq:
  - q: "What is BluePhishing?"
    a: "BluePhishing is an initial access technique described by Proofpoint on 9 November 2026. An attacker tricks a user into consenting to a malicious multi-tenant agent blueprint in Microsoft Entra Agent ID, then uses that consent to create agent identities and get tokens inside the victim's tenant."
  - q: "Is BluePhishing being used in real attacks?"
    a: "Not as far as anyone has reported. Proofpoint says it has not identified any in-the-wild activity and presents BluePhishing as a proof of concept. It notified Microsoft before publishing."
  - q: "How is BluePhishing different from OAuth consent phishing?"
    a: "Classic consent phishing gets one service principal per malicious app in each tenant. BluePhishing gets a blueprint principal that can create up to 250 agent identities, according to Proofpoint, and permissions those agents inherit are not visible in the portal or in Graph."
  - q: "What is a Microsoft Entra agent blueprint?"
    a: "An agent identity blueprint is a directory object that acts as a template for AI agent identities. It holds shared settings such as credentials, app roles and the publisher, and in multi-instance mode it has a blueprint principal in each tenant that provisions child agent identities."
  - q: "Does BluePhishing give an attacker admin access?"
    a: "Not automatically. Application permissions still need admin consent, and an ordinary user can only grant delegated permissions their consent policy allows. Microsoft also blocks some high-risk Graph permissions for agents, such as User.ReadWrite.All."
  - q: "How do I detect BluePhishing in my tenant?"
    a: "Review the Entra audit log for agent blueprint principals added through consent and for new agent identities, which Proofpoint says appear as Add application and Add service principal activities. The blueprint ID is the same in every tenant that consented, so it works as an indicator."
  - q: "How do I prevent BluePhishing?"
    a: "Limit user consent to verified publishers and low-impact permissions or turn it off, use the admin consent workflow, apply least privilege, and use Conditional Access and ID Protection for agents. Train users that agent consent prompts deserve the same care as app consent prompts."
---

A single click on a genuine Microsoft consent page can now hand an outsider a factory for AI agent identities inside your tenant. Proofpoint calls the technique BluePhishing, and one malicious blueprint can stamp out up to 250 of those identities.

In short: BluePhishing is a proof-of-concept consent phishing technique against Microsoft Entra Agent ID, published by Proofpoint on 9 November 2026, in which a user approves a malicious third-party agent blueprint and the attacker then creates agent identities and requests tokens in the victim's tenant. Nobody has reported it in real attacks yet, but the controls to stop it already exist and most tenants have not extended them to agents.

* TOC
{:toc}

## What is BluePhishing?

BluePhishing is Proofpoint's name for a new form of consent phishing aimed at the identities Microsoft now gives to AI agents. Proofpoint described it in a Threat Insight post on 9 November 2026 and frames it as the next iteration of app consent phishing.

Consent phishing means tricking someone into approving an application's access request, instead of stealing their password. The victim clicks Accept on a real Microsoft page, so there is no fake login screen and no credential to reset afterwards.

What is new is the object being approved. Instead of an ordinary app, the victim consents to an agent blueprint from an attacker's tenant, and that blueprint can create many agent identities.

<figure>
  <img src="/assets/images/experimental/bluephishing-entra-agent-id-consent-phishing-key-numbers.svg" alt="Four BluePhishing figures: 250 agent identities, one consent click, two public values, zero in-the-wild cases." width="1200" height="675" loading="lazy">
  <figcaption>One approval, two public values and up to 250 identities: the scale is what makes BluePhishing different. Data: Proofpoint, Microsoft Learn.</figcaption>
</figure>

## What is Microsoft Entra Agent ID?

Microsoft Entra Agent ID is the identity framework that extends Entra ID to AI agents. Microsoft Learn says it is available to all Entra customers, although parts of it, such as blueprint instance modes, are still marked as preview.

A few terms matter for this attack:

| Term | Plain meaning | Closest classic equivalent |
|------|---------------|----------------------------|
| Agent identity blueprint | A template object holding an agent's shared settings, credentials and publisher | App registration |
| Blueprint principal | The blueprint's presence in a given tenant; it provisions child agent identities | Service principal |
| Agent identity | One specific agent created from a blueprint | A service principal per instance |
| Sponsor | A user accountable for an agent identity; at least one is required | App owner |
| Inheritable permissions | Permissions a blueprint principal passes down to its agent identities | None |

Microsoft's documentation explains that inheritance only applies to multi-instance blueprints. A permission is inherited when the resource is listed as inheritable and the permission has been granted on the blueprint principal.

### Who can create a blueprint?

Microsoft Learn says any user can create a blueprint when the tenant setting "Users can create agent blueprints" is on; otherwise the Agent ID Developer or Agent ID Administrator role is needed. Proofpoint cites Microsoft 365 Message Center item MC1506733, which says default users would be able to create agent blueprints from November 2026. That widens who can build blueprints, though the attacker in BluePhishing builds theirs in a tenant they already control.

## How does the BluePhishing attack work?

Proofpoint's write-up describes six stages. This is the conceptual flow; the post itself has the lab detail.

<figure>
  <img src="/assets/images/experimental/bluephishing-entra-agent-id-consent-phishing-attack-chain.svg" alt="Six-stage BluePhishing attack chain from building a blueprint to querying Microsoft Graph." width="1200" height="675" loading="lazy">
  <figcaption>The victim only acts once, in stage three; everything after runs on the attacker's own credentials. Data: Proofpoint.</figcaption>
</figure>

### Stage 1: build a multi-tenant blueprint

The attacker creates a blueprint in their own tenant, adds a client secret, and lists the permissions it wants, including inheritable ones. Proofpoint notes the multi-tenant sign-in setting is not exposed in the Entra portal and has to be set through Graph, PowerShell or the manifest.

### Stage 2: send a consent link

The attacker builds a consent link that looks like a normal OAuth admin consent URL, with the blueprint ID in place of an app's client ID. TechRadar reports the lure can arrive by email, social networks or instant messaging.

### Stage 3: the victim consents

The victim sees a real Microsoft consent dialog showing the agent name, publisher and the fact that permissions are inherited by agents. Approving it creates a blueprint principal in the victim's tenant.

Proofpoint observed that this principal automatically receives the AgentIdentity.CreateAsManager application permission. In its testing, that permission could not be revoked from the principal. Proofpoint labels this an observation from testing rather than documented behaviour.

### Stage 4: create agent identities

Using only the blueprint's own client secret, the attacker requests an app-only Graph token from the victim tenant and creates agent identities there. Each needs a sponsor, so the attacker names a user from the victim tenant.

The two victim-side values needed are the tenant ID and a user's object ID. Proofpoint says neither is treated as sensitive, and both can be found through publicly documented, unauthenticated methods. SecurityOnline adds that the sponsor can be removed after the identity is provisioned.

### Stage 5 and 6: get tokens and act

The attacker then obtains tokens for the agent identities, which carry the permissions inherited from the blueprint. In Proofpoint's demonstration, the identity held User.Read.All and Group.Read.All, and a public Graph tool was used to read users and groups.

## Why is one consent worth 250 identities?

A classic malicious OAuth app gets one service principal per tenant. Proofpoint, citing Microsoft's directory service limits, says a single blueprint can be associated with up to 250 agent identities. The Microsoft Learn agent pages we read do not state a number; they say only that a multi-instance blueprint can have one or more.

<figure>
  <img src="/assets/images/experimental/bluephishing-entra-agent-id-consent-phishing-blast-radius.svg" alt="Bar chart comparing one service principal for an OAuth app with up to 250 agent identities per blueprint." width="1200" height="675" loading="lazy">
  <figcaption>A malicious blueprint can multiply into far more identities than a malicious app. Data: Proofpoint, citing Microsoft service limits.</figcaption>
</figure>

Proofpoint's Yaniv Miron, quoted by eSecurity Planet, described the result as one approval potentially turning into hundreds of trusted identities. Each agent identity is a separate object to find, investigate and remove.

### The visibility gap

The bigger problem may be what defenders cannot see. Microsoft's own documentation states that inherited permissions do not appear in the admin center or through Microsoft Graph and are visible only inside tokens at runtime.

Proofpoint observed silent inheritance only for delegated permissions granted through user consent. Permissions granted through admin consent were labelled as inherited from the parent, so the gap is narrower for admin-approved blueprints.

## What BluePhishing cannot do

This is not a skeleton key. Several limits come straight from the sources:

- **Admin consent is still required for application permissions.** A normal user can only grant delegated permissions their consent policy allows. eSecurity Planet stresses that the technique does not give unrestricted admin access on its own.
- **Delegated permissions need another step.** Proofpoint says delegated permissions cannot be redeemed through the autonomous agent flow and require the on-behalf-of flow, which needs an additional user consent.
- **Microsoft blocks the worst permissions.** Microsoft Learn lists Application.ReadWrite.All, RoleManagement.ReadWrite.All, User.ReadWrite.All and Directory.AccessAsUser.All as blocked for agents, even for administrators. Global Administrator and similar roles cannot be assigned to agents.
- **It has not been seen in the wild.** Proofpoint reports no observed activity, and no source we read describes a Microsoft fix or statement about the technique.

The realistic worst case is an administrator approving a convincing third-party agent, which hands an attacker app-level read access through many identities that blend in with legitimate agent traffic.

## How does BluePhishing compare with earlier consent attacks?

BluePhishing sits on a line of Entra abuse that relies on trust rather than vulnerabilities.

| | Classic OAuth consent phishing | OAuth client ID spoofing | BluePhishing |
|---|---|---|---|
| Reported | Long-standing technique | Proofpoint, July 2026 | Proofpoint, 9 November 2026 |
| Victim action | Consents to a malicious app | None; password spraying | Consents to a malicious agent blueprint |
| Identities created | One service principal per tenant | None | Up to 250 agent identities |
| Permission visibility | Visible in portal and Graph | Not applicable | Inherited permissions only visible in tokens |
| Seen in the wild | Yes | Yes, two named campaigns | No |

The July case, reported by ITBrief, involved Proofpoint tracking campaigns that spoofed OAuth client IDs to test passwords across nearly 4,000 tenants. It is a different technique, but it shows the same pattern: attackers studying the edges of Entra's application model.

The closest real-world cousin is Key Eater, where an operator signed in as other companies' own Entra apps with stolen secrets. Our [Key Eater breakdown](/experimental/key-eater-entra-id-app-credentials-msp-attack/) shows how far app identities can travel once trusted. Social engineering of a help desk, as in the [Com vishing attacks](/experimental/com-vishing-attacks-bling-libra-unit-42/), is the obvious delivery partner for a consent lure.

<figure>
  <img src="/assets/images/experimental/bluephishing-entra-agent-id-consent-phishing-timeline.svg" alt="Timeline from Proofpoint's July client ID spoofing report to the November BluePhishing publication." width="1200" height="675" loading="lazy">
  <figcaption>BluePhishing followed Microsoft's move to let default users create blueprints by weeks. Data: Proofpoint, ITBrief, TechRadar, SecurityOnline.</figcaption>
</figure>

## Who is affected and how do you check exposure?

Any Entra tenant where users can consent to third-party applications is in scope, because Proofpoint says user consent settings also apply to agent blueprints and agent identities. Tenants that have never looked at agent consent are the most exposed.

Check these settings now:

- **User consent settings.** Microsoft Learn says the default lets all users consent to apps for permissions that do not need admin consent. Microsoft recommends allowing user consent only for verified publishers.
- **Permission classifications.** The verified-publisher option only works with permissions you classify as low impact.
- **Existing blueprint principals and agent identities.** List what is already in the tenant and whether you recognise each publisher and sponsor.
- **Who holds admin consent rights.** Every admin who can approve tenant-wide permissions is a high-value BluePhishing target.

## How do you detect BluePhishing?

Detection relies on the Entra audit log, because the attack uses legitimate consent and token flows.

### Audit log events

Proofpoint says agent and blueprint events appear in the audit log in a similar way to app consent. Creating a blueprint shows as the activity Add application, and creating an agent identity shows as Add service principal.

Hunt for:

1. Consent to a blueprint whose publisher is outside your organisation and not on an approved list.
2. A new blueprint principal followed shortly by several new agent identities.
3. Agent identities whose sponsor is a user who never requested an agent.
4. Sponsors removed from agent identities soon after creation.

### Indicators and sign-in signals

The blueprint ID is identical in every tenant that consented to it, so Proofpoint suggests using it as a shared indicator to find or remove known malicious agents. Agent sign-in logs and ID Protection's risky agents report can also flag unusual token use.

Proofpoint does not map BluePhishing to MITRE ATT&CK or publish blueprint IDs from real attacks, since none have been observed. For broader agent behaviour signals, see our guide on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## How do you stop BluePhishing?

In priority order:

1. **Restrict user consent.** Allow consent only for verified publishers and low-impact permissions, or remove user consent entirely, as Microsoft Learn describes.
2. **Turn on the admin consent workflow** so users can request access instead of being blocked into workarounds.
3. **Train admins and users on agent consent.** Proofpoint's first recommendation is awareness of third-party agents from untrusted sources.
4. **Apply least privilege and Conditional Access for agents.** Microsoft Learn notes that Conditional Access for agents needs Microsoft 365 E7 or an Agent 365 licence with Entra P1 or M365 E3, and that a policy on a blueprint applies to all identities created from it.
5. **Use ID Protection for agents** to flag and disable risky agents.
6. **Review and revoke grants.** Microsoft Learn says user-consent grants cannot be revoked in the portal and need Graph or PowerShell, and that revoking does not stop re-consent unless consent is also restricted.
7. **Decide who may create blueprints** by reviewing the "Users can create agent blueprints" setting.

## What is still unknown?

- **Microsoft's response.** Proofpoint notified Microsoft before publishing, but no source we read reports a Microsoft statement or product change.
- **The 250 figure.** It comes from Proofpoint citing Microsoft's limits page; the agent documentation we read does not state it.
- **Revocation of CreateAsManager.** Proofpoint says the permission could not be revoked in testing, which is an observation, not documented behaviour.
- **Licensing and preview status.** Parts of Agent ID are still in preview, so behaviour may change. SecurityOnline expects existing consent-phishing groups to try blueprints, but that is the author's prediction, not Proofpoint's finding.

## The bottom line

BluePhishing is consent phishing with a multiplier: one approval of a malicious agent blueprint can become many agent identities whose inherited permissions are hard to audit. It has not been seen in the wild, and the defences are the ones that already stop app consent abuse. Extend your consent policies, audit log monitoring and admin training to agents before attackers test it for you.

## Sources

- Proofpoint (Rachel Rabin), [BluePhishing: Initial Access via Third-Party Agent Blueprint Consent](https://www.proofpoint.com/us/blog/threat-insight/BluePhishing-Initial-Access-via-Third-Party-Agent-Blueprint-Consent), 9 November 2026
- eSecurity Planet, [BluePhishing: One AI Agent Approval Could Open Microsoft Cloud Access](https://www.esecurityplanet.com/news/news-bluephishing-ai-agent-consent-attack/), 9 November 2026
- TechRadar (Sead Fadilpasic), [New 'BluePhishing' scam sees criminals spoof AI agents](https://www.techradar.com/pro/security/new-bluephishing-scam-sees-criminals-spoof-ai-agents-to-get-access-to-corporate-environments), 10 November 2026
- SecurityOnline (Do Son), [BluePhishing attack on Entra Agent ID](https://securityonline.info/bluephishing-attack-entra-agent-id/), 11 November 2026
- ITBrief UK, [Proofpoint spots Entra ID spoofing attack technique](https://itbrief.co.uk/story/proofpoint-spots-entra-id-spoofing-attack-technique), 15 July 2026
- Microsoft Learn, [What is Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-is-microsoft-entra-agent-id)
- Microsoft Learn, [Agent identity blueprints](https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint)
- Microsoft Learn, [Create an agent blueprint](https://learn.microsoft.com/en-us/entra/agent-id/create-blueprint)
- Microsoft Learn, [Inheritable permissions](https://learn.microsoft.com/en-us/entra/agent-id/concept-inheritable-permissions)
- Microsoft Learn, [Authorization in Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/authorization-agent-id)
- Microsoft Learn, [Conditional Access for agents](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id)
- Microsoft Learn, [ID Protection for agents](https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents)
- Microsoft Learn, [Configure how users consent to applications](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent)
- Microsoft Learn, [Review and revoke application permissions](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/manage-application-permissions)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
