---
title: "keytremor: MacBook Motion Sensor Reads 93% of Typing"
short_title: "keytremor"
description: "keytremor is an open-source MacBook motion sensor keylogger: any app can read the sensors with no prompt, and it recovered up to 93% of typed characters."
date: 2026-12-18
order: 500
image: /assets/images/experimental/keytremor-macbook-motion-sensor-keylogger.png
image_alt: "Social card for keytremor, the MacBook motion sensor keylogger proof of concept"
tags: [keytremor, MacBook motion sensor keylogger, side channel, BRUTUS, macOS, HIDIdleTime, red team research]
tldr:
  - "keytremor (GitHub: ds-kimi/keytremor, by Kimi Kuc, v1.0.0 released 14 December 2026) reads what you type on an Apple Silicon MacBook from its built-in accelerometer and gyroscope."
  - "On macOS 26.6.2 and 27.3, any ordinary process can read both motion sensors 800 times a second with no permission prompt, no root and nothing shown in Privacy and Security."
  - "On typing sessions the model never trained on, the release recovered 87.9% of characters; two updates on 15 and 16 December raised that to 93.0%, all from one typist on one MacBook Air M5."
  - "The attack was first described in the BRUTUS paper (arXiv, 18 September 2026) without code. keytremor is the first open implementation, and it ships a detector, whoreads, that lists every process holding the sensor open."
faq:
  - q: "What is keytremor?"
    a: "keytremor is an open-source proof of concept by Kimi Kuc, published on GitHub as ds-kimi/keytremor under the MIT licence. It infers keystrokes on an Apple Silicon MacBook from the vibrations picked up by the laptop's built-in accelerometer and gyroscope."
  - q: "Can a MacBook motion sensor really be used as a keylogger?"
    a: "In the author's tests, yes. On sessions the model had not trained on, keytremor recovered 87.9% of typed characters at release and 93.0% after later decoding updates, using a short training round of the same person's typing on the same MacBook Air M5."
  - q: "Does keytremor need any macOS permission?"
    a: "Reading the motion sensors needs none: on macOS 26.6.2 and 27.3 an ordinary process opens them with no prompt and no root. Key timing can also come without permission from the HIDIdleTime counter, though the author has not yet measured the full attack end to end with that timing."
  - q: "Which Macs are affected by the motion sensor side channel?"
    a: "keytremor was tested on a MacBook Air M5 running macOS 26.6.2 and rechecked on macOS 27.3 (build 26C62) on 15 December 2026. M1 to M4 models are untested according to the README."
  - q: "What is BRUTUS?"
    a: "BRUTUS is the attack described in the paper 'Et Tu, MacBook? Unprivileged Keystroke Inference and Context Profiling via the Built-in IMU Side Channel', posted to arXiv on 18 September 2026 by Jiaji He, Yi Shi, Junfeng Cai, Chang Liu and Yongqiang Lyu. It reported 89.1% to 97.5% character-level accuracy but released no code."
  - q: "How do I detect an app reading the MacBook accelerometer?"
    a: "keytremor's whoreads command, and the ioreg output it is built on, list processes that hold an IOHIDLibUserClient on the AppleSPUHIDDevice accelerometer or gyroscope without root. Anything other than system processes such as WindowServer is worth investigating."
  - q: "Has Apple fixed the keytremor side channel?"
    a: "No fix had been reported as of 18 December 2026. The author says both sensors still streamed at 800 Hz on macOS 27.3, and The Register said Apple did not reply to its request for comment."
  - q: "Is keytremor a working keylogger?"
    a: "Not yet in a finished sense. The author calls it a long way from a finished end-to-end keylogger: it needs training typing from the same person on the same laptop, and the headline numbers use keyboard-supplied timing on 42 scored lines of prose."
---

Every key you press on a MacBook shakes the laptop slightly, and each key shakes it in its own way. A new open-source tool, keytremor, turns that wobble into text: on typing it had never seen, it recovered up to 93% of the characters, and the sensors it reads need no permission at all.

keytremor (repository `ds-kimi/keytremor`, by researcher Kimi Kuc) is a MacBook motion sensor keylogger proof of concept, released as v1.0.0 on 14 December 2026 under the MIT licence. It reads the accelerometer and gyroscope inside Apple Silicon MacBooks, which any app can open 800 times a second on macOS 26.6.2 and 27.3, and uses a small neural network plus a language model to guess the keys. The underlying attack is not new: it was first described in the BRUTUS paper on arXiv on 18 September 2026, without code. What is new, and first public on 14 December 2026 according to the GitHub API, is a working, reproducible implementation that anyone can run, along with a detector and an experimental jammer.

* TOC
{:toc}

## What is keytremor?

keytremor is a Python and Swift research tool that infers keystrokes from a MacBook's motion sensors. The README describes it in one line: it reads what you type on a MacBook from the laptop's built-in motion sensor.

A **side channel** is any physical or timing signal that leaks information a system did not mean to expose; here, the leak is mechanical vibration. An **IMU** (inertial measurement unit) is the chip that combines an accelerometer, which measures linear acceleration, and a gyroscope, which measures rotation.

The project shipped with three parts:

- A browser game, `keytremor play`, where you teach the model your typing for a few minutes and then watch it read new text.
- A full evaluation, `keytremor eval`, with the data and scripts behind every number in the README.
- Two defences: `keytremor whoreads`, which lists processes holding the sensor open, and `keytremor shield`, an experimental jammer that buzzes the trackpad's haptic motor.

As of 18 December 2026 the repository had 721 stars and 61 forks in four days, according to the GitHub API, and a Hacker News submission about it had 472 points and 172 comments.

## Who made keytremor, and where did the idea come from?

The tool was written by Kimi Kuc and is published under the GitHub account `ds-kimi`. Kuc is clear that the attack itself is borrowed: the README states "The attack is not mine" and credits BRUTUS.

BRUTUS is the name used in the arXiv paper "Et Tu, MacBook? Unprivileged Keystroke Inference and Context Profiling via the Built-in IMU Side Channel" (arXiv:2609.21569), submitted on 18 September 2026 by Jiaji He, Yi Shi, Junfeng Cai, Chang Liu and Yongqiang Lyu. The abstract reports character-level accuracy of 89.1% to 97.5% and says the authors obtained non-root access to IMU data through an IOKit driver. No attack code was published with the paper.

Kuc's stated goal was to measure how bad the attack really is on a real laptop, and whether it can be detected or jammed. That makes keytremor a reproduction study as much as a tool.

<figure>
  <img src="/assets/images/experimental/keytremor-macbook-motion-sensor-keylogger-timeline.svg" alt="Timeline from the BRUTUS paper in September 2026 to keytremor's release and updates in December." width="1200" height="675" loading="lazy">
  <figcaption>The idea is three months old; the open code and the measured numbers arrived on 14 December. Data: arXiv, GitHub API, keytremor README, The Register.</figcaption>
</figure>

## How does a MacBook motion sensor keylogger work?

The attack chain has five conceptual stages, all described in the project's README and disclosure notes. Nothing here requires root.

### Stage 1: read the sensors with no permission

Apple Silicon MacBooks contain an accelerometer and a gyroscope exposed through a device called `AppleSPUHIDDevice`. According to Kuc's notes, an ordinary user process can open both through standard IOKit calls and stream them at about 800 Hz. There is no privacy prompt, no indicator, and nothing appears under Privacy and Security. The dev.to write-up of the project notes that no TCC check is involved. **TCC** (Transparency, Consent and Control) is the macOS framework behind permission prompts for the camera, microphone and input monitoring.

### Stage 2: know when a key went down

To classify a keystroke you first need to know when it happened. A normal keylogger would use a keyboard event tap, which on macOS requires the Input Monitoring permission. BRUTUS, and keytremor after it, use a quieter source: `HIDIdleTime`, a value in the `IOHIDSystem` registry that any process can read and that resets every time a key is pressed.

In Kuc's test of 317 keys, polling that counter found 99.7% of key presses with 99.7% precision; 84% were within 1 ms of the keyboard's own timestamp and 95% within 2.85 ms.

### Stage 3 to 5: classify and decode

For each key press, keytremor cuts a 130 ms window of vibration. A small residual convolutional network, trained on a few minutes of the target's own typing, guesses which key produced it. A language model built from public-domain books then turns the stream of guesses into words, deciding where spaces and backspaces fall.

<figure>
  <img src="/assets/images/experimental/keytremor-macbook-motion-sensor-keylogger-how-it-works.svg" alt="Five-stage diagram of how keytremor turns MacBook motion sensor data into typed text." width="1200" height="675" loading="lazy">
  <figcaption>Each stage uses data an unprivileged process can reach on macOS 26.6.2 and 27.3. Data: ds-kimi/keytremor README.</figcaption>
</figure>

## How accurate is keytremor?

On typing sessions the model never trained on, keytremor's first guess was the right key 67.9% of the time at release, and 87.9% of characters were recovered after the language model. Blind guessing across 31 keys scores 3.2%.

The numbers come from one typist on one MacBook Air M5 running macOS 26.6.2: 8,212 keystrokes across seven sessions (four on a lap, two on a desk, one on a towel), scored with a leave-one-session-out method, meaning each test session was held out from training entirely.

| Configuration | Right key, 1st guess | Characters after language model |
|---|---|---|
| Blind guessing | 3.2% | n/a |
| Accelerometer only | 38.4% | 55.4% |
| Accelerometer and gyroscope (release, 14 Dec) | 67.9% | 87.9% |
| Plus word-pair model and test-time adaptation (15 Dec) | 70.2% | 91.5% |
| Plus larger word list (16 Dec) | 70.2% | 93.0% |

The two updates added no new training data. The first made the decoder consider the previous word and re-estimated the network's normalisation statistics on the unlabelled session being read, a step called **test-time adaptation**. The second enlarged the word list using Project Gutenberg's top-100 books, after filtering out any book that shared a six-word phrase with the typing prompts. Word accuracy reached 81.8%.

<figure>
  <img src="/assets/images/experimental/keytremor-macbook-motion-sensor-keylogger-accuracy.svg" alt="Bar chart of keytremor character recovery rising from 55.4 percent to 93.0 percent." width="1200" height="675" loading="lazy">
  <figcaption>The gyroscope, not the accelerometer, does most of the work. Data: keytremor README, one typist, MacBook Air M5.</figcaption>
</figure>

### Why the gyroscope matters

Adding the gyroscope raised first-guess accuracy by 29.5 points, which Kuc found suspicious enough to audit. When the gyroscope stream was shifted 7.3 seconds out of line with the keys, or shuffled between keystrokes, accuracy fell back to about 35%. The README concludes that the gain comes from the keystrokes themselves: the chassis twists differently for each key position, and the gyroscope sees the twist.

Surface matters too. Right-key rates with both sensors were 70.8% on a desk, 70.0% on a lap and 53.5% on a towel.

## Is keytremor a real threat or a lab demo?

Both, and the README is unusually honest about the gap. Kuc writes that the numbers are a long way from a finished end-to-end keylogger.

### The limits the author lists

- **One typist, one laptop, one sitting.** All seven gyroscope sessions were recorded in about an hour. Cross-day performance has not been measured.
- **Per-person training.** The model learns from a few minutes of the target's own typing. Kuc stresses this is a limit of the demo, not a defence, because much of the signal comes from key positions that are identical on every MacBook of the same model.
- **Timing source.** The headline numbers cut windows at the real key-down time from the keyboard. The no-permission `HIDIdleTime` route matched that timing closely in a 317-key test, but the full attack has not yet been scored end to end with it.
- **Small text sample.** Character figures come from 42 lines of prose, about 2,400 characters, so one percentage point is roughly 24 characters.
- **Untested hardware.** M1 to M4 MacBooks have not been tested.

### Where coverage disagrees

Headlines vary because the project's numbers changed in its first 48 hours. The Register's 15 December story used the 87.9% release figure; LockerGnome and a dev.to post on 16 December used 93.0%. The 93.0% figure depends on test-time adaptation over a whole session, which the live game does not use. The Register's text, as mirrored on GitHub, also refers to "iOS 27.3", while the README and other coverage say macOS 27.3; the README is the primary source.

## Who is affected, and how can you check exposure?

Any Apple Silicon MacBook where untrusted code runs as the logged-in user is in scope, according to the README: an app, a script or a package dependency is enough. Kuc confirmed the sensors were still readable without a prompt on macOS 27.3 (build 26C62) on 15 December 2026.

That matters most where people type secrets on laptops that also run third-party code: developers installing packages, analysts running scripts, and anyone on a shared or loosely managed Mac. It is a confidentiality risk only: the sensors reveal what is typed, not the screen or files.

The project includes `keytremor leakcheck`, which estimates how much your own setup leaks, but it needs the Input Monitoring permission because it records ground-truth keys.

<figure>
  <img src="/assets/images/experimental/keytremor-macbook-motion-sensor-keylogger-by-the-numbers.svg" alt="Four figures on keytremor: 800 sensor reads a second, 99.7 percent timing, 8,212 keystrokes, 721 stars." width="1200" height="675" loading="lazy">
  <figcaption>The signal is fast, the timing leak is precise, and the repository spread quickly. Data: keytremor README and GitHub API, 18 December 2026.</figcaption>
</figure>

## How do you detect an app reading the motion sensor?

The most useful defensive part of keytremor is `whoreads`. Kuc's notes show that `ioreg -l -w0 -r -c AppleSPUHIDDevice` runs without root and prints every client attached to the motion sensor devices, including an `IOUserClientCreator` property that names the process and its PID.

### What to look for

- **Device identity.** The accelerometer and gyroscope are `AppleSPUHIDDevice` entries with `PrimaryUsagePage` 0xFF00 and `PrimaryUsage` 3 (accelerometer) or 9 (gyroscope).
- **Unexpected readers.** A process that opens the device directly appears as an `IOHIDLibUserClient` under it. On Kuc's machine, the baseline was only `WindowServer`; `locationd` and `audioanalyticsd` held clients on other SPU usages.
- **Behaviour.** A non-system process holding the gyroscope or accelerometer open for long periods while the user types is the signal. Pair it with a process reading `IOHIDSystem` properties at very high frequency; keytremor's own helper polls `HIDIdleTime` about 400,000 times a second.

### Limits of detection

The notes are frank here too. `whoreads` polls, by default every 2 seconds, so a reader that opens and closes between polls can be missed. Process names come from the kernel and can be spoofed by renaming a binary, so the PID is the reliable field. And a reader that receives events through the HID event system, via `WindowServer`, would not show up as its own client; Kuc did not test whether that path delivers accelerometer data.

In MITRE ATT&CK terms, the closest fit is Input Capture (T1056), and its Keylogging sub-technique (T1056.001); neither the paper nor the README maps it, so treat that as our classification.

## What should defenders do now?

There is no Apple patch to install. Until there is, the mitigations are about reducing what untrusted code can do and what typed secrets are worth.

1. **Limit untrusted code on Macs that handle secrets.** The attacker in this model is ordinary code running as the user. Application allow-listing and tighter control of developer tooling cut the opportunity.
2. **Type fewer secrets.** Password manager autofill, passkeys and hardware security keys avoid typing the secret at all, as the dev.to analysis suggests. Short one-time codes still leak, but expire.
3. **Hunt for sensor readers.** Collect `ioreg` snapshots of `AppleSPUHIDDevice` clients through your endpoint management tool and alert on non-system processes.
4. **Do not rely on the jammer.** Kuc says `shield` has not been measured against an attacker who retrains with jamming on, and should not be counted on.
5. **Ask Apple for a permission gate.** Kuc's own fix, quoted by The Register, is to put the motion sensors behind a permission prompt. Reports go to security.apple.com.

If you manage Macs, two other gaps from this same week are worth reading alongside this one: the [macOS keychain vulnerability that handed any app the System keychain master key](/experimental/macos-keychain-vulnerability-securityd-master-key/), and our breakdown of the [iOS and macOS 27.3 security update with 347 fixes](/experimental/ios-27-3-security-update-apple-347-flaws/), which did not close this sensor channel.

## How does keytremor compare with BRUTUS?

keytremor is an independent reimplementation, so the obvious comparison is the paper that came first.

| | BRUTUS paper | keytremor |
|---|---|---|
| First public | 18 September 2026 (arXiv) | 14 December 2026 (GitHub v1.0.0) |
| Authors | Jiaji He, Yi Shi, Junfeng Cai, Chang Liu, Yongqiang Lyu | Kimi Kuc (ds-kimi) |
| Code released | No | Yes, MIT licence |
| Reported character accuracy | 89.1% to 97.5% | 87.9% at release, 93.0% after updates |
| Key timing source | HIDIdleTime and CGEventSource described | Keyboard timing in evaluation; HIDIdleTime tested separately |
| Defences shipped | Not in abstract | whoreads detector, experimental shield jammer |

The two accuracy ranges are not directly comparable: they use different data, typists and scoring, and the paper's full method was not reviewed here beyond its abstract. What keytremor adds is reproducibility. Anyone with an Apple Silicon MacBook can now check the claim, which also means anyone can build on it.

That shift from paper to public code is a pattern this site has covered in other areas, such as [exploit_agent, the tool that turns patches into exploits](/experimental/exploit-agent-ai-turns-patches-into-exploits/): once a technique is packaged, the cost of using it drops sharply.

## What is still unknown?

- **Apple's position.** The Register said Apple did not respond to its request for comment, and no fix or advisory had appeared as of 18 December 2026.
- **Older Apple Silicon.** Whether M1 to M4 MacBooks leak as much is untested.
- **A general model.** Kuc argues that a model trained on many typists could read a new person with no training on them, but the README says no such model has been built or measured.
- **End-to-end, no-permission accuracy.** The `HIDIdleTime` route has been timed but not yet scored through the full pipeline.
- **Event-system readers.** Whether a process can get accelerometer data through the HID event system, invisible to `whoreads`, is open.

## The bottom line

keytremor shows that a MacBook's motion sensors, readable by any app with no prompt, can recover most of what a person types, at least for one typist on one M5 laptop. It is a proof of concept with real limits, not a finished spyware kit, but the limits are about data and effort, not about a security control. Until Apple puts the sensors behind a permission, the practical defences are controlling untrusted code, typing fewer secrets, and watching who holds the sensor open.

## Sources

- [ds-kimi/keytremor on GitHub (README, docs/disclosure.md, docs/whoreads-notes.md)](https://github.com/ds-kimi/keytremor)
- [Et Tu, MacBook? Unprivileged Keystroke Inference and Context Profiling via the Built-in IMU Side Channel (arXiv:2609.21569)](https://arxiv.org/abs/2609.21569)
- [The Register: MacBook jiggles caught on sensors let researchers log keystrokes, as mirrored on GitHub](https://github.com/SecOpsNews/news/issues/79860)
- [LockerGnome: Your MacBook Can Feel What You Type](https://lockergnome.com/keytremor-macbook-motion-sensor-keystroke-reader/)
- [DEV Community: Your MacBook's Motion Sensor Can Read What You Type](https://dev.to/alanwest/your-macbooks-motion-sensor-can-read-what-you-type-93-no-permission-prompt-17b3)
- [Hacker News Algolia search API (discussion points and comments)](https://hn.algolia.com/api/v1/search?query=keytremor&tags=story)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
