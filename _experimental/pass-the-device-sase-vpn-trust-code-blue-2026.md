---
title: "Pass-the-Device: When VPN Trust Leaves the Laptop"
short_title: "Pass-the-Device"
description: "Pass-the-Device, a CODE BLUE 2026 talk, shows how SASE and VPN device trust can be moved off a compromised laptop, and ships Sigma and KQL rules to catch it."
date: 2026-11-28
order: 44
image: /assets/images/experimental/pass-the-device-sase-vpn-trust-code-blue-2026.png
image_alt: "Pass-the-Device: SASE and VPN device trust transplanted from a compromised laptop to an attacker host, CODE BLUE 2026"
tags: [Pass-the-Device, SASE security, VPN security, Zero Trust, CODE BLUE 2026, red team tools, threat detection]
tldr:
  - "Pass-the-Device is a CODE BLUE 2026 talk by Ruslan Sayfiev (Fujitsu Uvance Wayfinders) on moving SASE and VPN device trust from a compromised endpoint to a machine the attacker controls."
  - "The abstract names Palo Alto, Cisco, Netskope and Zscaler, and says the core techniques applied in most red team engagements involving SASE or VPN products. That is the speaker's claim, not published data."
  - "Once trust is moved, the original host's EDR no longer sees the activity, but the identity provider, PKI and VPN or SASE control plane still record it."
  - "The companion GitHub repository ships recon tools plus experimental Sigma and KQL rules for client-state reads, DPAPI key access and default OpenConnect fingerprints."
faq:
  - q: "What is Pass-the-Device?"
    a: "Pass-the-Device is a red team methodology presented at CODE BLUE 2026 for reproducing a device's SASE or VPN trust on a second machine after the original endpoint is compromised. It works either by copying the client's existing trust state or by enrolling a fresh device with the user's identity."
  - q: "Which SASE and VPN vendors does Pass-the-Device cover?"
    a: "The talk abstract names Palo Alto Networks, Cisco, Netskope and Zscaler. The companion tools target GlobalProtect, Cisco ASA and Secure Client, FortiGate SSL VPN fingerprinting, Netskope and Zscaler."
  - q: "Is Pass-the-Device a vulnerability in a specific product?"
    a: "No CVE is attached to it. The talk describes a design weakness: identity, certificates and posture checks that can be transferred rather than bound to the hardware they were issued to."
  - q: "How do you detect Pass-the-Device attacks?"
    a: "Watch for non-vendor processes reading VPN or SASE client state, certificate private keys or DPAPI master keys, and for default OpenConnect fingerprints at the gateway. The strongest signal is a join across logs: one user on two devices at once, or a new device enrollment shortly after an EDR alert."
  - q: "Where are the Pass-the-Device tools and slides?"
    a: "They are in the GitHub repository crypt0p3g/pass-the-device, published on 16 November 2026 under the MIT licence, with slides in English and Japanese and an experimental detections folder."
---

Your SASE platform trusts a laptop because the laptop passed posture checks and holds the right certificate. The Pass-the-Device talk at CODE BLUE 2026 asks what happens when that trust can be copied to a different machine, one your EDR has never seen.

In short: Pass-the-Device is a methodology for transplanting VPN and SASE device trust off a compromised endpoint, and the speaker says its core techniques worked in most red team engagements involving those products. The defence is not a patch but correlation across identity, PKI and remote-access logs.

## What is Pass-the-Device?

Pass-the-Device is a technical talk given by Ruslan Sayfiev, Principal Consultant and Red Team Architect at Fujitsu Uvance Wayfinders, on 17 November 2026 in Track 1 at CODE BLUE in Tokyo. Its full title is "Pass-the-Device: Transplanting SASE/VPN Trust After Endpoint Compromise".

The premise, as the abstract puts it, is that many SASE and VPN deployments still let trust leave the device after a compromise. Identity, certificates and posture state are often transferable rather than tied to the hardware, despite large Zero Trust investments.

The name follows the pattern of Pass-the-Hash and Pass-the-Ticket: steal a proof of trust, then present it from somewhere else.

## How does Pass-the-Device work?

According to the talk materials, there are two routes off a compromised host:

| Route | Idea | Where it shows up |
|---|---|---|
| Copy | Take the trust the client already holds (state files, device IDs, certificate keys) and reuse it elsewhere | Endpoint file and key access |
| Enroll | Use the user's identity to register a fresh device that then earns its own trust | IdP and VPN/SASE control plane |

The abstract lists the primitives involved: exporting or reissuing certificates, replaying sessions, abusing enrollment flows and rebuilding posture state. The repository's mapping document describes the talk as five steps: discover, map trust, choose a route, rebuild, validate.

<figure>
  <img src="/assets/images/experimental/pass-the-device-sase-vpn-trust-code-blue-2026-five-steps.svg" alt="Five-step flow of the Pass-the-Device methodology from discovery to validation." width="1200" height="675" loading="lazy">
  <figcaption>The mapping document describes the talk as five steps, with a copy or enroll choice in the middle.</figcaption>
</figure>

The vendors named in the abstract are Palo Alto, Cisco, Netskope and Zscaler. The talk classifies which primitives recur across them and when each one succeeds or fails. No product versions are given in the public abstract, and no CVE is attached.

## What tools were released?

The companion repository, crypt0p3g/pass-the-device, appeared on GitHub on 16 November 2026, the day before the talk, under the MIT licence. At the time of writing it had 60 stars and 3 forks from a single initial commit.

It holds slides in English and Japanese (50 talk slides plus a 24-page appendix) and five tools the README describes as reconnaissance-focused:

| Tool | Purpose |
|---|---|
| VPN Fingerprinter | Identifies GlobalProtect, Cisco ASA or FortiGate SSL VPN, the auth method, IdP and client-certificate requirements |
| Netskope Scout | Read-only enumeration of Netskope tenant configuration |
| Cisco Profile Lens | Parses the pre-auth HostScan posture profile |
| GlobalProtect Recon | Reports a portal's sign-in requirements, gateways and HIP requirements |
| SAML Bridge | Lab-only TLS-intercepting proxy for IdP sign-in |

<figure>
  <img src="/assets/images/experimental/pass-the-device-sase-vpn-trust-code-blue-2026-by-the-numbers.svg" alt="Three headline numbers: five tools, 50 talk slides and a 24-page appendix." width="1200" height="675" loading="lazy">
  <figcaption>The release is mostly slides and reconnaissance tools, with no tool that opens a tunnel.</figcaption>
</figure>

The README stresses that none of the tools establishes a tunnel, requests an enrollment certificate or generates posture data on its own. It credits earlier work, including rotarydrone's GlobalUnProtect and AmberWolf's NachoVPN research. If you track red team tooling, this sits alongside identity attack-path work such as [BloodHound's new ADCS edges](/experimental/bloodhound-9-10-adcs-esc11-esc16-attack-paths/) and the [ARES red team platform](/experimental/ares-red-team-platform-active-directory-cloud/).

## Why does this matter to defenders?

Because the attacker's second machine is not yours. The detections README states it plainly: once trust is reproduced elsewhere, the original host's EDR goes blind, but the endpoint, the IdP, the PKI and the VPN or SASE control plane still hold evidence.

That matches a broader trend this site has covered: attackers going after the trust layer rather than the perimeter, as in the [Com vishing campaigns that talk help desks into resetting MFA](/experimental/com-vishing-attacks-bling-libra-unit-42/). Device trust is one more credential, and it needs the same lifecycle as a password.

## How do you detect Pass-the-Device?

The repository ships experimental Sigma rules and Microsoft Sentinel KQL for two signals that need little infrastructure.

**On the endpoint (copy route):**
- A non-vendor process reading GlobalProtect, Zscaler, Netskope or Cisco client state files.
- Reads of the Zscaler or Netskope device ID values in the registry.
- Reads of software-backed certificate private keys or DPAPI master keys.
- Live DPAPI decryption, visible only in the Crypto-DPAPI Debug channel (event 16385), which is off by default.

These rules use either Kernel-File ETW or Security event 4663. The 4663 variants need a read-auditing SACL, and the repo includes a script that is a dry run unless you explicitly apply it.

**At the gateway (rebuild route):**
- The stock OpenConnect User-Agent in front-end web logs.
- Placeholder values from OpenConnect's bundled HIP and CSD scripts.
- GlobalProtect sessions that report client version 0.0.x or an empty HIP serial.

The mapping document ties these to ATT&CK techniques including T1550 (Use Alternate Authentication Material), T1552.004 (Private Keys), T1649 (Steal or Forge Authentication Certificates), T1555.004 (DPAPI) and T1133 (External Remote Services).

## What the release does not cover

This is the honest part, and the author says it first. Every rule is marked experimental and none has been validated against production telemetry at scale. You are told to baseline before alerting.

The enroll route and Device Registration (T1098.005) are out of scope for this release, because they live in IdP and control-plane logs that need per-tenant field mapping. The three correlations the talk treats as its strongest blue-team point are documented but not shipped as queries:

| Correlation | What to look for |
|---|---|
| One user, two hosts | Concurrent VPN or SASE sessions for one identity with different OS or client fingerprints |
| Enrollment after an EDR alert | A new device record within minutes or hours of an IR flag on that user or host |
| Concurrent transplanted session | The original host and a second session active for the same identity at once |

Also keep the main claim in proportion. "Most red team engagements" comes from the speaker's own abstract, with no published sample size or vendor breakdown.

## What should defenders do now?

1. **Inventory enrolled devices.** Compare devices registered in your SASE or VPN platform against your managed asset inventory and investigate anything that does not match.
2. **Add revocation to incident response.** When an endpoint is compromised, terminate its VPN and SASE sessions, revoke its device enrollment and rotate its client certificate, not just the user's password.
3. **Prefer hardware-bound keys.** The rules specifically look for software-backed certificate keys, which are the easiest to copy. TPM-backed or non-exportable keys raise the bar.
4. **Test the rules in a lab.** Deploy the endpoint rules in audit mode, baseline legitimate readers such as backup and EDR agents, then tune.
5. **Build the joins.** Normalise session and enrollment events from your remote-access product into one schema so the three correlations above become possible.
6. **Ask your vendor.** Ask how their client binds trust to hardware and which events they log for new enrollments and concurrent sessions.

## The bottom line

Pass-the-Device turns a familiar idea into a remote-access problem: if trust can be copied, a compromised laptop becomes a portable badge. The released detections cover the copy route on the endpoint well, but the decisive evidence sits in identity and SASE logs that most teams have not joined yet. Start there.

## Sources

- [CODE BLUE 2026: Pass-the-Device session page](https://codeblue.jp/en/program/time-table/day1-t1-09-pass-the-device/)
- [CODE BLUE 2026 timetable](https://codeblue.jp/en/program/time-table/)
- [GitHub: crypt0p3g/pass-the-device](https://github.com/crypt0p3g/pass-the-device)
- [Pass-the-Device detections README](https://github.com/crypt0p3g/pass-the-device/tree/main/detections)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
