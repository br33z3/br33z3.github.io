---
title: "HelloThief: Stolen Windows Hello Keys Bypass MFA"
short_title: "HelloThief"
description: "HelloThief pulls software-stored Windows Hello for Business keys over SMB, cracks the PIN offline and mints an Entra ID token with the MFA claim."
date: 2026-12-15
order: 425
image: /assets/images/experimental/hellothief-windows-hello-for-business-key-theft.png
image_alt: "Summary card for HelloThief, TrustedSec's Windows Hello for Business key theft tool"
tags: [HelloThief, Windows Hello for Business, Entra ID, Primary Refresh Token, TrustedSec, red team]
tldr:
  - "HelloThief is a Python tool by Justin Mahon of TrustedSec, published on 15 December 2026 at OffsecPierogi/HelloThief, that steals Windows Hello for Business (WHfB) keys stored in software rather than in a TPM."
  - "With local admin rights on an Entra ID-joined PC, it copies the key material over SMB, cracks the PIN offline with no lockout, and requests a Primary Refresh Token and Microsoft Graph token as the user, with the MFA claim set."
  - "TrustedSec reports a 4-digit PIN falling in about 15 seconds and a 6-digit PIN in about 25 minutes in plain Python, or seconds on an RTX 4090."
  - "Keys protected by a TPM are skipped. The fixes are TPM-backed WHfB keys, longer alphanumeric PINs and, after an incident, disabling the device, not only revoking sessions."
faq:
  - q: "What is HelloThief?"
    a: "HelloThief is an offensive security tool written in Python by Justin Mahon of TrustedSec and published on 15 December 2026. It extracts Windows Hello for Business keys that are stored in software, recovers the PIN offline and uses the stolen key to get Entra ID tokens as the victim."
  - q: "Where is the HelloThief GitHub repository?"
    a: "The code is at github.com/OffsecPierogi/HelloThief. The README credits Justin Mahon of TrustedSec. It has no standard open-source licence; the README limits use to authorised testing and research."
  - q: "Does HelloThief work against TPM-protected Windows Hello keys?"
    a: "No. According to the README, keys backed by a TPM are detected and skipped. The attack only works when the Windows Hello for Business key was created with the Microsoft Software Key Storage Provider."
  - q: "Does HelloThief bypass MFA?"
    a: "In effect, yes. Microsoft treats a Windows Hello for Business sign-in as multifactor, so the Primary Refresh Token obtained with the stolen key carries the MFA claim, which TrustedSec says satisfies Conditional Access MFA requirements."
  - q: "What access does an attacker need to use HelloThief?"
    a: "Local administrator credentials (a password or NTLM hash) on an Entra ID-joined Windows PC, SMB access to it, at least one user enrolled in Windows Hello for Business, and keys stored in software instead of a TPM."
  - q: "Is revoking sessions enough after a Windows Hello key is stolen?"
    a: "No. TrustedSec says revoking sign-in sessions does not invalidate the Windows Hello for Business key, so the source device must also be disabled and the key registration deleted before the user re-enrolls."
  - q: "How do I detect HelloThief?"
    a: "Watch for admin accounts reading the C$ share paths of the NGC and CNG key folders (Event 5145), short-lived services that run robocopy as SYSTEM (Event 7045), remote saves of the SYSTEM and SECURITY hives, and new Entra ID device registrations from unusual IP addresses."
  - q: "Is there a CVE for HelloThief?"
    a: "No. No CVE has been assigned, TrustedSec's post does not mention a report to Microsoft, and no exploitation in the wild has been reported. It abuses how software-stored keys are protected rather than a coding bug."
---

A Windows Hello PIN is supposed to be the thing that makes a stolen password useless. TrustedSec has now shown that, on a PC where the Hello key lives in software instead of a TPM chip, an attacker with local admin rights can copy the key across the network, guess a 6-digit PIN in about 25 minutes, and walk into Microsoft 365 with a token that says MFA was passed.

HelloThief is a Python tool by Justin Mahon of TrustedSec, published on 15 December 2026 in the post "Hello and Goodbye: Extracting WHfB Keys and PINs" and on GitHub as OffsecPierogi/HelloThief. It extracts software-stored Windows Hello for Business (WHfB) keys over SMB, recovers the PIN offline and obtains an Entra ID Primary Refresh Token and Microsoft Graph token as the victim. Devices whose Hello keys sit in a TPM are not affected.

The research was first published by TrustedSec on 15 December 2026; the same day, the threat feed Threadlinqs logged it as TL-2026-8416. The repository itself carries no version number or release yet.

* TOC
{:toc}

## What is HelloThief?

HelloThief is a red team tool that turns local administrator access on one Windows laptop into a cloud identity takeover. It targets the Windows Hello for Business key of a user who has signed in to that laptop, not the laptop itself.

The tool is a single Python script, `HelloThief.py`, built on impacket, dpapick3, pycryptodome, cryptography and pyjwt. The GitHub API shows the repository was created on 17 November 2026, with nine commits on its main branch, and it had 0 stars when this article was written. It ships without an open-source licence; the README restricts use to authorised testing and research.

### What is Windows Hello for Business?

Windows Hello for Business is Microsoft's passwordless sign-in for work devices: the user unlocks a private key with a PIN or biometric, and that key proves their identity to Entra ID. Microsoft's FAQ says Hello uses the TPM to generate and protect keys wherever possible, but administrators can allow key operations in software, which Microsoft does not recommend.

### What is a Primary Refresh Token?

A Primary Refresh Token (PRT) is the Entra ID artifact that gives single sign-on across Microsoft apps on a device. Microsoft's documentation says a PRT obtained through a Windows Hello sign-in gets an MFA claim, is valid for 90 days and is renewed while the device is in use. That is why stealing the key behind it is so valuable.

## Who made HelloThief, and why now?

The README credits Justin Mahon of TrustedSec, although the repository sits under the account OffsecPierogi rather than a TrustedSec organisation account. The post is filed under Cloud Penetration Testing, Incident Response and Research, and was tested on a Windows 11 virtual machine; the README mentions Windows 10 and 11.

TrustedSec builds on earlier work that it credits by name: Dirk-jan Mollema's research on Hello keys, the Mimikatz NGC module, Synacktiv's work on Hello and Entra cache flows, and PRTremote, which it calls an inspiration. HelloThief uses roadtx, part of Mollema's ROADtools, for device registration and token exchange.

<figure>
  <img src="/assets/images/experimental/hellothief-windows-hello-for-business-key-theft-timeline.svg" alt="Timeline of 2026 Windows Hello for Business key research from August to December" width="1200" height="675" loading="lazy">
  <figcaption>HelloThief arrives four months after Mollema showed TPM-backed Hello keys could be borrowed from a live session. Data: dirkjanm.io, GitHub API, TrustedSec.</figcaption>
</figure>

## How does HelloThief work?

HelloThief works by collecting everything Windows uses to protect the Hello key, then unwrapping it layer by layer on the attacker's machine. TrustedSec describes eight stages. This is a conceptual summary; no commands are given here.

### Stage 1: copy the protected files over SMB

Using the local admin password or NTLM hash, the tool reads the C$ administrative share. It pulls the NGC container, the folder where Windows keeps Hello key data for each enrolled user, along with CNG key files, DPAPI master keys, machine certificates and the system vault.

It saves the SYSTEM and SECURITY registry hives through the Remote Registry protocol. If the NGC folder refuses access, because only SYSTEM may read it, the tool creates a temporary service that copies it with robocopy running as SYSTEM.

### Stage 2: unlock DPAPI

DPAPI, the Windows Data Protection API, encrypts secrets with master keys that are themselves protected. HelloThief extracts the 44-byte DPAPI_SYSTEM secret from the SECURITY hive and uses it to decrypt the machine's DPAPI master keys.

### Stage 3: crack the PIN offline

The PIN is never stored on disk. According to TrustedSec, the protector key is guarded by PBKDF2-SHA256 with 10,000 iterations and a per-key salt. Because the guessing happens on the attacker's computer, the TPM lockout that normally stops PIN guessing does not exist here.

### Stages 4 and 5: unwrap the real key

The protector key decrypts a 256-byte blob that holds two values, SignPIN and DecryptPIN. SignPIN then decrypts the authentication key, the one actually registered with Entra ID.

### Stages 6 to 8: become the user in the cloud

The tool registers a new, attacker-controlled device, because Entra ID encrypts the PRT session key to the original device's transport key. It then builds a nested JWT: the inner token is signed with the stolen authentication key, and the outer token carries the new device's certificate.

TrustedSec says Entra ID checks the Hello key identifier against its registered key binding, not the outer device certificate, so the stolen key works from a freshly registered device. Entra returns a PRT, which the tool exchanges for a Microsoft Graph access token whose amr claim includes "mfa". In TrustedSec's demo the victim was a Global Administrator.

<figure>
  <img src="/assets/images/experimental/hellothief-windows-hello-for-business-key-theft-attack-chain.svg" alt="Eight-stage HelloThief attack chain from SMB file copy to a Microsoft Graph token" width="1200" height="675" loading="lazy">
  <figcaption>Only the first stage touches the victim's PC; every step after it runs on the attacker's machine or against Entra ID. Data: TrustedSec.</figcaption>
</figure>

### A small disagreement between the post and the README

The blog says the outer JWT is signed with the attacker's device key. The README says it is signed with the device transport key. Both describe a key the attacker controls, so the difference does not change the risk, but it is worth knowing if you are reproducing the work.

## How fast can a stolen Windows Hello PIN be cracked?

Fast. TrustedSec reports about 15 seconds for a 4-digit PIN and about 25 minutes for a 6-digit PIN using plain Python. On an RTX 4090, a 6-digit numeric PIN fell in seconds.

For longer or alphanumeric PINs, HelloThief exports a hash in Hashcat mode 28100, and the README's examples use 8-character masks. TrustedSec gives no timings for those.

<figure>
  <img src="/assets/images/experimental/hellothief-windows-hello-for-business-key-theft-pin-cracking.svg" alt="Four figures showing how quickly 4-digit and 6-digit Windows Hello PINs are cracked offline" width="1200" height="675" loading="lazy">
  <figcaption>Once the key material is off the device, a numeric PIN offers almost no protection. Data: TrustedSec.</figcaption>
</figure>

## Who is affected by HelloThief?

You are exposed if all of the following are true, as listed by TrustedSec:

| Condition | Why it matters |
|---|---|
| Device is Entra ID-joined | The stolen key is used against Entra ID |
| A user is enrolled in Windows Hello for Business | Without an NGC container there is nothing to steal |
| Hello keys use the Software Key Storage Provider | TPM-backed keys are detected and skipped |
| Attacker has local admin credentials | Needed to read C$ and save the registry hives |
| SMB reachable from the attacker | All collection runs over the network |
| Key Trust deployment | The README says Cloud Trust is not covered |

### How to check whether your Hello keys are in software

The NGC container includes a file, 7.dat, that names the key storage provider in use, according to TrustedSec. Devices without a working TPM, older hardware and virtual machines without a virtual TPM are the obvious places to look. The cleaner check is policy: if Intune or Group Policy does not require a hardware security device for Hello, software keys are allowed.

## How does HelloThief compare with earlier Windows Hello attacks?

HelloThief is the third distinct Windows Hello attack covered here in 2026, and each one needs different access.

| Research | Needs | Key storage | What the attacker gets |
|---|---|---|---|
| Mollema, "Borrowing Windows Hello keys" (5 Aug 2026) | Code running in the user's session, no admin | TPM | PRT from the live session; no PIN needed |
| [Hello Again PIN brute force](/experimental/windows-hello-pin-brute-force-tpm-lockout-bypass/) (TU Berlin) | Physical access and a flash chip interposer | TPM, lockout reset | The PIN, in up to about 40 hours |
| HelloThief, TrustedSec (15 Dec 2026) | Local admin over SMB, remote | Software only | Key copied off the device, PIN cracked, PRT from a new device |

What makes HelloThief different is that the key leaves the device for good. Mollema's technique uses the key in place on a TPM machine; HelloThief takes a copy and can reuse it from anywhere until the registration is removed. Mollema noted that Microsoft left his technique unchanged because it follows from how Hello works.

The pattern is familiar from other identity attacks: a cloud token anchored to a device is only as strong as that device's key storage. Our write-ups on [device code phishing that registers rogue Entra devices](/experimental/device-code-phishing-rogue-entra-devices-305-tenants/) and on [pass-the-device attacks against VPN trust](/experimental/pass-the-device-sase-vpn-trust-code-blue-2026/) show the same weakness from other angles.

## How do you detect HelloThief?

Detect it in two places: the Windows endpoint during collection, and Entra ID when the token is minted. TrustedSec's post lists the following signals.

### On the Windows host

- **Event 5140 and 5145**: an admin account opening C$ outside normal IT work, especially paths under `ServiceProfiles\LocalService\AppData\Local\Microsoft\Ngc` and `...\Roaming\Microsoft\Crypto\Keys`.
- **Event 7045 or Sysmon Event 1**: a short-lived service that runs robocopy as SYSTEM.
- **Event 4656 and 4663**: the SYSTEM and SECURITY hives saved to temporary files through Remote Registry, and any non-SYSTEM access to the CNG key folder.

The 4656 and 4663 events only appear if object access auditing is configured for those folders and keys, so check that before you rely on them.

### In Entra ID

- A new device registration from an IP address the user or organisation has not used before.
- PRT requests where the Hello key identifier and the presenting device do not match.
- Privileged accounts signing in from a newly registered, unrecognised device.
- Unusual PRT-to-token exchanges shortly after a device registration.

### ATT&CK techniques

TrustedSec does not publish an ATT&CK mapping. The Threadlinqs entry maps the activity to techniques including T1021.002 (SMB/Windows Admin Shares), T1550.002 (Pass the Hash), T1003.004 (LSA Secrets), T1552.004 (Private Keys), T1110.002 (Password Cracking), T1543.003 (Windows Service), T1098.005 (Device Registration) and T1550.001 (Application Access Token). Treat that list as the aggregator's mapping, not the researcher's. Threadlinqs also publishes a free rule for the C$ access pattern; see its entry for the full set.

## How do you defend against HelloThief?

Prevention means taking the key out of software; response means killing the key, not just the session. Items 1 to 3 are TrustedSec's guidance; items 4 and 5 are standard hardening steps that address the attack's prerequisites. In priority order:

1. **Require TPM-backed Windows Hello keys.** Set the Intune or Group Policy requirement for a hardware security device so Hello never enrols in software. HelloThief skips TPM keys entirely.
2. **Enforce device compliance** in Conditional Access so a newly registered, unmanaged device cannot use a privileged token.
3. **Lengthen the PIN.** TrustedSec recommends at least 8 alphanumeric characters. That turns a 25-minute crack into a Hashcat job TrustedSec gives no timings for.
4. **Cut lateral admin paths.** The attack starts with local admin over SMB, so unique local admin passwords, blocking inbound SMB between workstations and limiting who holds admin rights all raise the bar.
5. **Restrict device registration** to the users and locations that need it, and alert on new registrations for privileged accounts.

<figure>
  <img src="/assets/images/experimental/hellothief-windows-hello-for-business-key-theft-response.svg" alt="Five-step response plan after a Windows Hello for Business key has been stolen" width="1200" height="675" loading="lazy">
  <figcaption>Revoking sessions alone leaves the stolen key valid; the device and the key registration must go too. Data: TrustedSec.</figcaption>
</figure>

### If you think a key was stolen

TrustedSec calls disabling the source device the primary containment step. It reports that once the device was disabled, a fresh attempt from a newly registered device failed with error AADSTS130007. Microsoft's PRT documentation agrees that disabling or deleting a device invalidates PRTs obtained on it.

Then delete the compromised Hello key registration, revoke the user's sessions, reset the PIN and re-enrol from a trusted device. TrustedSec stresses that revoking sign-in sessions does not invalidate the Hello key, so on its own it does not end the attack.

## What HelloThief is not

HelloThief is not a remote exploit. Without local admin credentials and SMB access, it does nothing, and an attacker with that access already has many options on the endpoint. Its real impact is on what happens next: a local admin foothold becomes a cloud identity with MFA already satisfied.

It is also not a universal Hello bypass. Most modern business laptops have a TPM, and Microsoft's own guidance favours it. The exposure is in the exceptions: devices without a usable TPM, virtual machines and tenants that quietly allowed software keys.

## Open questions

- **Microsoft's position.** Neither the post nor the README mentions a report to Microsoft or a response, and no CVE exists. Given Microsoft's handling of Mollema's work, a product change seems unlikely, but that is not confirmed.
- **How common software keys are.** No source gives a share of enterprise devices that store Hello keys in software.
- **Cloud Trust.** The README says Cloud Trust deployments are not covered. Whether the approach adapts to them is not stated.
- **In-the-wild use.** No exploitation has been reported. The tool is public, so that may change.
- **Extra features.** The README also claims cached password recovery, WAM token cache extraction and a Token Protection bypass using PoP token signing. The blog post does not walk through these, and we have not verified them.

## The bottom line

HelloThief shows that a Windows Hello key stored in software is a portable credential: copy it, crack a short PIN in minutes, and Entra ID will hand out an MFA-stamped token to a brand new device. Require TPM-backed keys, lengthen PINs, and when a key may be stolen, disable the device and delete the key registration, because revoking sessions is not enough.

## Sources

- [TrustedSec: Hello and Goodbye: Extracting WHfB Keys and PINs](https://trustedsec.com/blog/hello-and-goodbye-extracting-whfb-keys-and-pins)
- [GitHub: OffsecPierogi/HelloThief](https://github.com/OffsecPierogi/HelloThief)
- [Threadlinqs: TL-2026-8416, HelloThief](https://intel.threadlinqs.com/threat/TL-2026-8416)
- [Dirk-jan Mollema: Borrowing Windows Hello keys for authentication and persistence](https://dirkjanm.io/borrowing-windows-hello-keys/)
- [Microsoft Learn: Windows Hello for Business FAQ](https://learn.microsoft.com/en-us/windows/security/identity-protection/hello-for-business/faq)
- [Microsoft Learn: Primary Refresh Token](https://learn.microsoft.com/en-us/entra/identity/devices/concept-primary-refresh-token)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
