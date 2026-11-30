---
title: "Windows Hello PIN Brute Force: 69 Days Cut to 40 Hours"
short_title: "Hello Again Attack"
description: "Windows Hello PIN brute force made practical: TU Berlin's Hello Again attack resets the TPM lockout, so a 4-digit PIN falls in 40 hours, not 69 days."
date: 2026-11-30
order: 125
image: /assets/images/experimental/windows-hello-pin-brute-force-tpm-lockout-bypass.png
image_alt: "Windows Hello PIN brute force research showing a TPM lockout reset through the SPI flash chip"
tags: [Windows Hello PIN brute force, Hello Again, TPM, BitLocker, RPMC, hardware security, CVE-2026-43613]
tldr:
  - "Six researchers at Technische Universität Berlin showed at ACM CCS 2026 that the TPM lockout behind Windows Hello and BitLocker PINs can be reset by tampering with the PC's SPI flash chip."
  - "In their tests a 4-digit Windows Hello PIN fell after 236 guesses in 57 minutes on an AMD laptop, and a 6-digit BitLocker PIN fell after 236 guesses in 6 minutes 55 seconds on an Intel laptop."
  - "Worst case, extrapolated by the authors: 40 hours for any 4-digit Hello PIN instead of 69 days, and 20 days for a 6-digit BitLocker PIN instead of 19 years."
  - "AMD issued CVE-2026-43613 with firmware targets from November 2026 to February 2027. Intel says no Intel component is vulnerable. The fix everyone can apply today is a PIN at least two digits longer."
faq:
  - q: "What is the Hello Again attack?"
    a: "Hello Again is research from Technische Universität Berlin, presented at ACM CCS 2026, that rolls back the firmware TPM's stored state so its lockout counter never builds up. That turns the TPM's anti-hammering protection off and makes brute forcing short Windows Hello and BitLocker PINs practical."
  - q: "Can a Windows Hello PIN be brute forced?"
    a: "Normally no, because the TPM locks after repeated wrong guesses. The Hello Again researchers showed that with physical access and a custom board on the flash chip, a 4-digit Hello PIN can be guessed in at most about 40 hours on an affected AMD laptop."
  - q: "Does the Hello Again attack need physical access?"
    a: "Yes. The attacker must open the PC, connect a custom interposer board to the SPI flash chip and run a guessing loop at the login screen. It cannot be done over the network or by malware."
  - q: "Which PCs are affected by the TPM lockout bypass?"
    a: "According to the researchers, AMD-based systems with or without RPMC flash, and systems that rely on Winbond RPMC flash for their firmware. Intel systems without RPMC-style flash detected simple rollbacks in their tests."
  - q: "Is there a CVE for the Hello Again attack?"
    a: "AMD assigned CVE-2026-43613, rated CVSS 4.0 base score 5.1, for its firmware not verifying RPMC counter increments. Microsoft and Intel issued no CVE. Winbond has not committed to a fix."
  - q: "How long should a Windows Hello PIN be?"
    a: "The researchers recommend adding at least two digits: six or more for Windows Hello and eight or more for BitLocker startup PINs. In their worst-case model that moves a Hello PIN from 40 hours to 168 days and a BitLocker PIN from 20 days to 6 years."
  - q: "How do I check if my AMD PC uses RPMC?"
    a: "From a Linux live system, the ccp driver exposes rpmc_spirom_available and rpmc_production_enabled under /sys/bus/pci/drivers/ccp. The researchers note that missing files do not prove a system has no RPMC."
  - q: "Is BitLocker broken by the Hello Again attack?"
    a: "The encryption itself is not broken. What fails is the TPM's limit on PIN guesses, so a short startup PIN can be guessed far faster than designed. Long or alphanumeric PINs remain strong."
---

The rule that keeps a four-digit Windows Hello PIN safe is simple: the TPM stops accepting guesses after a few wrong tries. Researchers at Technische Universität Berlin found that, on many PCs, that rule lives on a flash chip an attacker can reach with a screwdriver and a $5 microcontroller board.

In short: the Hello Again attack lets someone with physical access reset the TPM's lockout counter between guesses, which turns Windows Hello PIN brute force from a 69-day job into a worst case of 40 hours for a 4-digit PIN. BitLocker startup PINs are hit too: a default 6-digit PIN drops from 19 years to 20 days. The fix most organisations can apply today is a longer PIN.

* TOC
{:toc}

## What is the Hello Again attack?

Hello Again is the name of a paper by Christian Werling, Matti Finder, Hans Niklas Jacob, Julian Prein, Niclas Kühnapfel and Jean-Pierre Seifert of TU Berlin. It was published at ACM CCS 2026, the ACM Conference on Computer and Communications Security held 15 to 19 November in The Hague, and posted to arXiv on 13 November.

The paper's full title promises exactly what it does: exploiting Replay Protected Monotonic Counters to brute-force Windows Hello PINs. The authors call it the first practical security analysis of RPMC in shipping x86 PCs.

It is offensive hardware research, not an in-the-wild attack. Nobody has reported criminals using it. But it changes the assumption behind every policy that allows short PINs on laptops that can be lost or stolen.

### Why a short PIN was considered safe

A PIN is only four to six digits, far weaker than a password. Microsoft's design relies on the TPM, the Trusted Platform Module, a security chip or firmware component that holds keys and refuses to release them without the right PIN.

Microsoft documents that Windows configures the TPM to lock after 32 failed attempts and to forget one failure every 10 minutes. With that limit in place, trying all 10,000 four-digit PINs takes weeks. That rate limit is called anti-hammering.

## How does the TPM lockout bypass work?

The weak point is where the TPM remembers how many wrong guesses it has seen.

### Firmware TPMs keep their memory on the flash chip

Most modern laptops do not have a separate TPM chip. They use a firmware TPM (fTPM), TPM logic that runs inside the processor's security coprocessor: the AMD Platform Security Processor, Intel's CSME, or Microsoft Pluton.

An fTPM has no private storage of its own. Its non-volatile state, including the failed-guess counter, is stored encrypted on the same SPI flash chip that holds the PC's firmware. If an attacker saves a copy of that state and writes it back later, the TPM forgets every wrong guess made in between. That is called a rollback.

### RPMC was supposed to stop rollbacks

RPMC, short for Replay Protected Monotonic Counter, is a JEDEC standard from 2021 (JESD260) that adds counters to the flash chip which can only go up. Commands to the counter are authenticated with HMAC-SHA256 keys. The processor bumps the counter every time the TPM state changes, so an old copy of the state no longer matches and is rejected.

The researchers found two separate ways to defeat it, plus a simpler problem on older AMD machines.

<figure>
  <img src="/assets/images/experimental/windows-hello-pin-brute-force-tpm-lockout-bypass-attack-chain.svg" alt="Five-stage diagram showing how the Hello Again attack keeps the TPM lockout counter from growing." width="1200" height="675" loading="lazy">
  <figcaption>The attack never breaks the PIN check itself; it stops the TPM from remembering failed guesses. Data: Werling et al., TU Berlin.</figcaption>
</figure>

### Flaw 1: AMD never checks the counter went up

On AMD systems the firmware sends the increment command to the flash chip but never reads the counter back to confirm it changed. A small interposer board, a circuit placed between processor and flash, can let the command through without its payload and then report success. The counter stays where it was, and the old TPM state stays valid.

The researchers built the board around a Raspberry Pi Pico 2W, which the paper prices at about $5, plus a multiplexer and level shifter. AMD tracks this as CVE-2026-43613.

### Flaw 2: Winbond flash leaks its key under a voltage glitch

Winbond's RPMC flash chips can be made to reveal their HMAC key with a voltage glitch, a deliberately timed, very short drop in supply voltage. With the best settings the researchers extracted the key in about one second. Holding the key, the board can forge any counter value the processor asks for.

On Intel platforms the paper says this is worse than it sounds: Intel firmware feeds the chip the same key data on every boot, so the key only has to be stolen once. Intel's security team classified that reuse as a weakness, not a vulnerability.

### The simpler problem: AMD PCs without RPMC

After the paper was finalised, the researchers tested more machines. On two AMD desktops without RPMC-capable flash, a Zen 2 ASUS board and a Zen 5 MSI board, writing an old flash image back with an ordinary SPI programmer reset the lockout counter. No custom board was needed. The Intel systems without RPMC they tested detected the same naive rollback.

## How fast can a Windows Hello PIN be cracked?

The team ran two end-to-end demonstrations on locked, encrypted laptops. A script read the login screen, typed guesses through a KVM switch, restarted the PC and restored the old TPM state each cycle.

| Test | Target | Platform | Flaw used | Guesses | Time |
|---|---|---|---|---|---|
| Windows Hello PIN | HP OmniBook 3 (Ryzen AI 5 330) | AMD | Unverified increment | 236 | 57 minutes |
| BitLocker startup PIN | Framework Laptop 13 (Core Ultra 5 125H) | Intel with Winbond flash | HMAC key leak | 236 | 6 minutes 55 seconds |

The Hello run tried PINs from 1000 upward and hit 1235. The BitLocker run started at 123222 and hit 123457. Both demos were deliberately short. The authors call their setup unoptimised; a later tweak to the guessing loop cut the BitLocker run from 8 minutes 40 seconds to 6 minutes 55 seconds.

<figure>
  <img src="/assets/images/experimental/windows-hello-pin-brute-force-tpm-lockout-bypass-key-numbers.svg" alt="Four headline figures from the Hello Again research on Windows Hello and BitLocker PIN cracking." width="1200" height="675" loading="lazy">
  <figcaption>Each demo needed only 236 guesses because the test PINs were chosen near the start of the search. Data: Werling et al.</figcaption>
</figure>

### Worst-case crack times

From the measured guessing speeds, the paper calculates how long it would take to try every possible PIN. These are extrapolations, not measured end-to-end runs, and each speed comes from one laptop.

| PIN length | Lockout working, 10-minute heal | Rollback, Windows Hello | Rollback, BitLocker |
|---|---|---|---|
| 4 digits | 69 days | 40 hours | 5 hours (only if an admin lowers the minimum) |
| 6 digits | 19 years | 168 days | 20 days |
| 8 digits | 1,903 years | 46 years | 6 years |

BitLocker is faster to attack because its pre-boot prompt has no guess limit of its own, so each rollback buys a fresh batch of tries. The paper also found that on some test laptops the TPM's heal time silently became two hours after a Hello PIN was set up, which it says contradicts Microsoft's documentation. Under that setting a working lockout makes a 4-digit PIN take 833 days.

<figure>
  <img src="/assets/images/experimental/windows-hello-pin-brute-force-tpm-lockout-bypass-crack-times.svg" alt="Bar chart comparing worst-case hours to crack a 4-digit PIN with and without the TPM lockout." width="1200" height="675" loading="lazy">
  <figcaption>With the lockout gone, the worst case for a 4-digit PIN shrinks from weeks or years to hours. Data: Werling et al., Table 3.</figcaption>
</figure>

## What can an attacker do with a cracked PIN?

The researchers argue the PIN is the key to much more than the desktop. A recovered Hello PIN unlocks the device-bound keys Windows Hello protects, can enable Hello-based enterprise single sign-on and, in some setups, satisfies an MFA check. Those further steps are the authors' claims; they were not part of the measured demos.

For BitLocker, a cracked startup PIN unlocks the drive. That matters because Microsoft's own advice for several 2026 BitLocker bypasses, such as the YellowKey issue reported by The Hacker News and the Narrator trick in our [FastUnlock lock screen bypass explainer](/experimental/fastunlock-windows-11-lock-screen-bypass-narrator/), has been to add a pre-boot PIN. Hello Again weakens exactly that defence when the PIN is short.

## Which PCs are affected?

According to the researchers' repository, two groups of systems are exposed to the end-to-end attacks:

1. **AMD-based PCs**, with or without RPMC flash. RPMC systems are hit by the unverified increment; systems without it may allow naive rollbacks with only an SPI programmer.
2. **PCs whose firmware relies on Winbond RPMC flash**, regardless of processor maker.

The paper tested nine systems from 2015 to 2025. Seven detected naive rollback, including the Intel machines without RPMC. The authors expect AMD PCs that use Microsoft Pluton as their TPM to be affected by the AMD flaw, but did not test one. They did not test discrete TPM chips or ARM laptops.

### How to check your exposure

- **AMD**: the researchers point out that AMD systems can report RPMC status to software. From a Linux live system (kernel 5.19 or later), the ccp driver exposes `rpmc_spirom_available` and `rpmc_production_enabled` under `/sys/bus/pci/drivers/ccp/`. The paper also mentions fwupd's security report. Missing attributes do not prove there is no RPMC.
- **Intel**: there is no comparable software check. RPMC presence has to be inferred from the board, for example a Winbond W25R-series flash chip. Intel advises asking the PC maker about updates.

## What did AMD, Intel, Microsoft and Winbond say?

The vendors do not agree on whose problem this is.

<figure>
  <img src="/assets/images/experimental/windows-hello-pin-brute-force-tpm-lockout-bypass-disclosure-timeline.svg" alt="Timeline of the Hello Again disclosure from the first Winbond report to vendor responses in November 2026." width="1200" height="675" loading="lazy">
  <figcaption>Disclosure ran for almost two years before the paper went public. Data: Werling et al.; AMD SB-7079; Intel announcement.</figcaption>
</figure>

| Vendor | Response |
|---|---|
| AMD | Bulletin AMD-SB-7079 assigns CVE-2026-43613, CVSS 4.0 base score 5.1, with physical access in the vector. AMD says physical attacks are outside its product threat model but lists firmware mitigation targets from November 2026 (for example several Ryzen desktop and EPYC 4004/4005 families) to February 2027 (Ryzen Embedded and EPYC Embedded). |
| Intel | Announcement 2026-11-16-001 says the research did not show a vulnerability in an Intel component, and that the attack needs physical access, special equipment and a vulnerable third-party flash chip. |
| Microsoft | Per the paper, rated the Hello report moderate severity, below its bar for immediate servicing, with no CVE. It committed to raising its recommended minimum Hello PIN to six digits. |
| Winbond | Per the paper, first told in January 2025 and again in April 2026. Evaluating a possible silicon revision, with no commitment or date. |

One disagreement is worth noting. The paper says AMD had not committed to a fix at the time of writing, while AMD's bulletin, published around the same week, now lists target dates. The bulletin covers RPMC-equipped systems; it does not say whether it addresses AMD systems without RPMC.

## How does Hello Again compare with other PIN and BitLocker attacks?

| Attack | Access needed | What it defeats | Status |
|---|---|---|---|
| Hello Again (TU Berlin, 2026) | Open the case, board on flash chip | TPM lockout for Hello and BitLocker PINs | AMD firmware fixes rolling out; longer PINs work |
| FastUnlock (Nightmare Eclipse, 2026) | At the keyboard, no tools | Windows 11 lock screen via Narrator | No patch as of 21 November, per our coverage |
| Discrete TPM bus sniffing (earlier research cited by the paper) | Probe on the TPM bus | Passive sniffing or active resets on the exposed bus | A design trait of discrete chips |

The comparison shows the pattern. Discrete TPM chips were attacked through their exposed bus, firmware TPMs removed that bus, and RPMC put an external bus back between processor and flash. The authors call the flash chip the weak point of the whole design.

## How do you detect a Hello Again attack?

There is little to detect from software, because the attack happens offline with the PC in an attacker's hands. Defenders should focus on custody and on what the device shows after it comes back.

- **Physical tamper evidence.** The attack needs the case opened and, in the demos, the flash chip removed and fitted to a socket. Tamper-evident seals or screws on high-value laptops make that visible. AMD's own interim advice is to keep physical control and watch for tampering.
- **Lost-and-recovered devices.** Treat any laptop that was lost, seized or out of custody for hours as potentially compromised. Look for unexplained runs of failed sign-ins and repeated restarts in its logs before trusting it again.
- **Identity signals.** Because a cracked Hello PIN can unlock device-bound keys and SSO, watch sign-in logs for that device's credentials being used after it was reported missing, and revoke them as soon as a device is reported lost.

The paper publishes no ATT&CK mapping. Our own mapping for hunting and reporting is Brute Force: Password Guessing (T1110.001) for the PIN loop and Hardware Additions (T1200) for the interposer.

## How do you protect Windows Hello and BitLocker PINs?

In priority order:

1. **Lengthen PINs by at least two digits.** This is the researchers' headline advice. Six or more digits for Windows Hello moves the worst case from 40 hours to 168 days; eight or more for BitLocker moves it from 20 days to 6 years. Set it with the Windows Hello for Business PIN complexity policy and the BitLocker "Configure minimum PIN length for startup" policy.
2. **Allow enhanced PINs for BitLocker.** Letters and symbols multiply the search space far beyond what any of these speeds can cover, as The Hacker News notes in its coverage.
3. **Install AMD firmware updates.** Track AMD-SB-7079 and your OEM's BIOS releases; most fixes arrive through the PC maker, not AMD directly. Note the authors' warning that updates must also block downgrades to old firmware.
4. **Keep using a pre-boot PIN.** A short PIN is weaker than it was, but TPM-only BitLocker gives no guess barrier at all. Hello Again is a reason to lengthen the PIN, not drop it.
5. **Tighten device-loss response.** Revoke the device's credentials and Hello keys as soon as it is reported missing, so a PIN cracked over the following days opens nothing useful.
6. **Prefer hardware with verified rollback protection** for high-risk users, and ask vendors directly whether their RPMC flash and firmware are affected.

Device trust is a recurring weak spot this year: our [Pass-the-Device analysis](/experimental/pass-the-device-sase-vpn-trust-code-blue-2026/) shows how VPN and SASE trust can be lifted off a compromised laptop once an attacker is in.

## What it is not

Hello Again is serious, but it is not remote and it is not fast to set up.

- **It needs hours with the device.** The flash chip has to be reached and, in the demos, desoldered and mounted in a socket. The repository says reproduction "is not plug-and-play" and assumes the team's own board.
- **The worst-case times are calculations.** They come from measured guessing rates on one laptop each, not full runs.
- **It breaks the guess limit, not the cryptography.** A long or alphanumeric PIN is still out of reach.
- **Hardware can be damaged.** During the research, the Framework laptop's RPMC flash failed and, because the processor would not accept a new root key, the board was effectively bricked.

## Open questions

- **How many AMD systems allow naive rollback?** The researchers tested two desktops and say the result may not be representative.
- **Does AMD's fix cover non-RPMC systems?** The bulletin addresses RPMC-equipped platforms only.
- **Pluton.** The authors expect AMD Pluton systems to be affected but did not test one. The paper also notes Microsoft added a phase-out notice for Pluton's fTPM function on AMD and Qualcomm in July 2026.
- **Winbond silicon.** No fix or date has been committed, and the paper says a firmware change cannot fix the key leak.
- **Microsoft's PIN defaults.** Microsoft committed to a six-digit recommendation. The Hacker News reports a Windows Insider build that requires six digits for personal-account Hello PINs, but that change may never ship broadly.

## The bottom line

On many PCs the TPM lockout that protects short Windows Hello and BitLocker PINs can be rolled back by anyone with a few hours, an open case and a cheap board on the flash chip. Firmware fixes are partial and slow, so the defence that works today is policy: make PINs at least two digits longer, keep the pre-boot PIN, and treat any laptop that leaves your custody as untrusted.

## Sources

- [Werling et al.: Hello Again: Exploiting Replay Protected Monotonic Counters to Brute-Force Windows Hello PINs (arXiv, 13 November 2026)](https://arxiv.org/abs/2611.18126v1)
- [mattifinder/rpmc_attacks: research artifacts and updates on GitHub](https://github.com/mattifinder/rpmc_attacks)
- [AMD Product Security Bulletin AMD-SB-7079](https://www.amd.com/en/resources/product-security/bulletin/amd-sb-7079.html)
- [Intel Security Announcement 2026-11-16-001: Hello Again](https://www.intel.com/content/www/us/en/security-center/announcement/intel-security-announcement-2026-11-16-001.html)
- [Microsoft Learn: TPM fundamentals (anti-hammering defaults)](https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/tpm-fundamentals)
- [The Hacker News: New Attack Bypasses TPM Lockout to Crack Windows Hello and BitLocker PINs (18 November 2026)](https://thehackernews.com/2026/11/flash-chip-attack-bypasses-tpm-lockout.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
