---
title: "Tailscale Backdoor: A Used 5G Router Named After Its Buyer"
short_title: "Tailscale Backdoor"
description: "Tailscale backdoor found on a used Telstra 5G Modem 2: the node joined the seller's tailnet 10 minutes after a reset, with a root shell open to it."
date: 2026-12-08
order: 342
image: /assets/images/experimental/tailscale-backdoor-used-5g-router-telstra.png
image_alt: "Social card about a Tailscale backdoor found on a second-hand Telstra 5G Modem 2 router"
tags: [Tailscale backdoor, router security, mesh VPN abuse, persistence, OpenWrt, supply chain, detection]
tldr:
  - "A Czech buyer published on 5 December 2026 that a second-hand Telstra 5G Modem 2 (Arcadyan AW1000 Ultra) bought on Bazos.cz arrived logged in to a stranger's Tailscale network, with a DNS name containing the buyer's own surname."
  - "The node joined that tailnet on 25 November at 13:59 Czech time, the day the buyer first messaged the seller and ten minutes after the router was reset. Key expiry was off and it offered itself as an exit node and a route to the home LAN."
  - "The firewall accepted all traffic arriving over Tailscale, and a telnet service gave a root shell with no password on every interface, so anyone on the seller's tailnet could have had root on the buyer's router."
  - "The buyer could not prove the access was used. Router logs do not record Tailscale logins and only the tailnet owner can see that history. The fix was a full firmware replacement, not a factory reset."
faq:
  - q: "What is the second-hand router Tailscale backdoor?"
    a: "It is a case published on 5 December 2026 by the author of blog.euhe.eu. A used Telstra 5G Modem 2 bought on Bazos.cz arrived still joined to the seller's Tailscale network, set up as an exit node and LAN route, with a passwordless root telnet shell reachable from that network."
  - q: "Can Tailscale be used as a backdoor?"
    a: "Yes. Tailscale is a legitimate mesh VPN, but a device logged in to someone else's tailnet can be reached by that tailnet's members without any open port on the internet. Attackers have used it this way before, for example in the Operation Poisson intrusion described by Cato CTRL in June 2026."
  - q: "How do I check if my router is on someone else's Tailscale network?"
    a: "On an OpenWrt-based router, log in over SSH and run tailscale status. If it lists a login or devices you do not recognise, the router is on another account. Also look for a tailscale0 interface, a tailscale start-up script and unknown keys in the dropbear authorized_keys file."
  - q: "Does a factory reset remove a Tailscale backdoor?"
    a: "Not always. On this router the Tailscale client and its LuCI app were part of the read-only system image, so the service returned after a reset. A reset only reloads the firmware the seller installed. Replacing the firmware with a trusted image is the reliable fix."
  - q: "Which router was affected?"
    a: "A Telstra 5G Modem 2, which the buyer identifies as an Arcadyan AW1000 Ultra with a MediaTek T750 chip and a Fibocom FG360 modem, running a resold, modified OpenWrt 19.07.7 system. It is one unit; nothing shows that every unit of this model is affected."
  - q: "Was the backdoor actually used?"
    a: "The buyer does not know. Firewall counters over 44 minutes after a reboot showed no traffic forwarded through Tailscale and about a dozen packets to the router itself. Only the tailnet owner can see who connected, and the seller denied knowing about Tailscale."
  - q: "Why was the Tailscale node named after the buyer?"
    a: "The node's DNS name was telstra-black followed by the buyer's surname, which the buyer believes was typed by hand. The Bazos contact form had passed the buyer's name to the seller on the same day the node was created."
  - q: "How can companies detect Tailscale used as a backdoor?"
    a: "Inventory where Tailscale is approved, then alert on tailscaled or tailscale.exe and traffic to controlplane.tailscale.com from any other host. On network gear, check for tailscale0 interfaces, unexpected exit-node or subnet-route advertisements and firewall rules that accept everything from the VPN interface."
---

A buyer in the Czech Republic plugged in a used 5G router and found it was already a member of a stranger's private network, under a name that included the buyer's own surname. The node had joined that network ten minutes after the router was reset, on the day the buyer first messaged the seller.

This Tailscale backdoor was first published on 5 December 2026 on blog.euhe.eu, in a first-person post by the buyer, who publishes the related code as GitHub user `dpusta`. In short: a second-hand Telstra 5G Modem 2 bought on Bazos.cz arrived logged in to the seller's Tailscale account, offered itself as an exit node and a route into the buyer's home network, and ran a root shell with no password that anyone on that Tailscale network could reach. The buyer found no proof the access was used, and the seller denied any knowledge of it.

* TOC
{:toc}

## What happened, in one paragraph

The router is a Telstra 5G Modem 2, which the buyer identifies as an Arcadyan AW1000 Ultra built on a MediaTek T750 chip with a Fibocom FG360 5G modem. It ran a vendor OpenWrt 19.07.7 system on Linux 4.19.190, modified by a reseller. The buyer paid 160 euros, plus 500 Czech koruna for an "O2 Connect" tweak, to a Slovak seller. Before changing anything, the buyer took a read-only copy of all 52 storage partitions and hashed it, then found the Tailscale node, the open telnet shell and the firewall rule that joined the two.

<figure>
  <img src="/assets/images/experimental/tailscale-backdoor-used-5g-router-telstra-key-numbers.svg" alt="Four figures from the case: 160 euros paid, 10 minutes to join, 8 devices, 0 passwords" width="1200" height="675" loading="lazy">
  <figcaption>A cheap used router, a ten-minute setup and a root shell with no password. Data: blog.euhe.eu.</figcaption>
</figure>

All details in this article come from the buyer's own post and the buyer's public GitHub repository, read on 8 December 2026. Other coverage we found (The Terminal, LavX News) restates the post and adds no independent checks, and no statement from Tailscale, Telstra, Arcadyan or the seller has been published. Treat the findings as one researcher's documented account.

## What is Tailscale, and why does it make a good backdoor?

Tailscale is a mesh VPN built on WireGuard. Each device logs in to an account, and all devices on that account form a private network called a tailnet that can reach each other directly, even behind NAT, without opening a port on the internet.

That is exactly what an administrator wants, and also what an intruder wants. A device logged in to an outsider's tailnet becomes reachable from that outsider's laptop as if it sat on the same LAN, and the traffic looks like ordinary encrypted VPN traffic to a well-known service.

### Three Tailscale features that matter here

- **Exit node.** Tailscale's documentation describes an exit node as a tailnet device that forwards other devices' internet traffic, so they appear to browse from its network. On a 5G router, that means from the buyer's SIM card.
- **Subnet router.** A subnet router is a tailnet device that acts as a gateway to a private network, so tailnet members can reach devices there that do not run Tailscale. Here the advertised subnet was 192.168.1.0/24, the buyer's home LAN.
- **Key expiry.** Tailscale normally makes each device re-authenticate on a schedule; new tailnets default to 180 days. When an admin disables key expiry, the device stays logged in indefinitely.

Tailscale's documentation says advertised exit nodes and subnet routes must be approved in the admin console, unless an `autoApprovers` rule in the tailnet policy approves them automatically. Whether the seller approved them is something only the tailnet owner can see.

## What did the buyer find on the router?

The buyer noticed a `tailscale0` network interface in their notes and, that evening, asked the Tailscale client what it was doing. The answer, from `tailscale status` and `tailscale debug prefs`, was clear: the client was running and logged in to a tailnet owned by a Gmail account.

### The Tailscale node

The buyer lists these settings for the node:

| Setting | Value found | What it means |
|---|---|---|
| Host name | `5G_modem_Gen2` | Tailscale's default for this firmware |
| DNS name | `telstra-black-` plus the buyer's surname | Set by hand in the admin panel, per the buyer |
| Created | 25 Nov 2026, 13:59 Czech time | Day of the buyer's first message |
| Advertised routes | 192.168.1.0/24, 0.0.0.0/0, ::/0 | Home LAN plus full exit node |
| Key expiry | None | Never needs to log in again |
| Auto-update | On | Client updates itself |
| Binary | Tailscale 1.98.2, UPX-packed | Written to the writable overlay |

The client was started at boot by an `S80tailscale` script, with its configuration in `/etc/config/tailscale`.

### The root shell

Separately, `/etc/init.d/telnetd` ran `telnetd -F -l /bin/ash`. That command starts a telnet server that drops every connection straight into a root shell without asking for a password. It listened on all interfaces, not just the local network.

The buyer also found other daemons bound to every interface instead of only to the router itself: `atcid` on TCP 17171 (the modem's AT command service), `modem_webapi` on 10240 and two Wi-Fi Alliance test agents on 8000 and 8080.

### The rule that joined them

The firewall had a rule that accepted all input arriving on `tailscale0`. Combined with the telnet server, this meant anyone on the seller's tailnet could open a root shell on the router, and from there see or reach the buyer's home network.

<figure>
  <img src="/assets/images/experimental/tailscale-backdoor-used-5g-router-telstra-access-path.svg" alt="Diagram of the path from the seller's tailnet through the router firewall to a root shell" width="1200" height="675" loading="lazy">
  <figcaption>Each setting alone is common on hobby firmware; together they handed root on the buyer's router to a stranger's network. Data: blog.euhe.eu, dpusta/telstra-5g-modem-2.</figcaption>
</figure>

## Why does the buyer think this was deliberate?

The timing is the core of the buyer's argument. The router's own files give a precise timeline for 25 November, the day the Bazos.cz contact form passed the buyer's name and email to the seller:

<figure>
  <img src="/assets/images/experimental/tailscale-backdoor-used-5g-router-telstra-timeline.svg" alt="Timeline from the router reset on 25 November to the buyer capturing the node on 30 November" width="1200" height="675" loading="lazy">
  <figcaption>The router was reset and joined to the tailnet within ten minutes, then stayed online until it shipped. Data: blog.euhe.eu.</figcaption>
</figure>

The fresh SSH host key at 13:49 shows the router was reset or set up from scratch. The Tailscale binary was written at 13:53, its configuration at 13:54, and the node joined at 13:59. On 26 November the seller offered, by email, to set up "your own VPN running on the router". On 27 November at 07:43 the router was still online at the seller's address, refreshing its Tailscale connection shortly before it was posted.

### The other routers on the same tailnet

The tailnet had seven other devices. Three were routers, and one of them was the same model with the same naming pattern: `testra-black-` followed by a different surname, created on 7 November 2026. The buyer reads the typo as a sign the names were typed by hand, which suggests at least one earlier buyer may have received a router set up the same way.

### The seller's answer

The buyer emailed the seller, who replied (in Slovak, translated by the buyer) "What? What Tailscale??" and denied that the email was his. After the buyer sent the 13:59 timestamp, the seller stopped replying. The buyer does not name who set up the node and draws no firm conclusion about intent beyond ruling out an accidental leftover test login.

## Was the access ever used?

Nobody outside the tailnet owner can say. OpenWrt does not log Tailscale logins, and Tailscale's connection history lives with the account that owns the tailnet.

What the buyer could measure was narrow: over 44 minutes after the last reboot, the firewall counter for traffic forwarded through Tailscale stayed at zero, and about a dozen packets reached the router itself. That rules out heavy use during that window and nothing more.

### What the Hacker News discussion suggested

The post reached 263 points and 118 comments on Hacker News. Several commenters suggested the most likely motive was selling the router's 5G connection as a proxy, since an exit node on a mobile SIM is the kind of address residential and mobile proxy services resell. Another commenter suggested the seller may have flashed an image that was already compromised. These are readers' theories, not findings. We covered a similar bandwidth-resale business model in [GreedyRat hijacking Android TV boxes](/experimental/greedyrat-botnet-android-tv-box-bandwidth-sharing/).

## What else was wrong with the firmware?

The buyer's repository, `dpusta/telstra-5g-modem-2` (GPL-2.0, 25 stars on 8 December), documents the firmware in a FINDINGS.md file and a separate note on the stock system. These are the parts that matter for anyone holding the same model:

- **Packed binaries with a marker.** Four programs, `modem_status`, `modem_webapi`, `tailscaled` and `xray`, carry the string `HNXYWIFI` where a packer marker would normally be.
- **A dormant remote-update hook.** `/etc/init.d/arc_antenna_switch` held settings to fetch and run a script, `back.sh`, from the public GitHub repository `HNXYWIFI/test4` every hour until a cut-off date. On the buyer's unit the start function did not call it, and the script only wrote a test file when checked.
- **Tailscale baked into the system image.** The Tailscale client and its web panel app were in the read-only system, so the service comes back after a factory reset.
- **A modified kernel.** The kernel, built on 20 April 2026, refuses to boot unless `/bin/modem_status` exists and runs an RSA activation check. The buyer reads both as locking the firmware to paid units, not as spyware.
- **Signing that proves nothing.** Every signed image uses MediaTek's public SDK test keys and secure boot is not enforced, so the signatures cannot show who built any part of the firmware.
- **Plenty of tunnelling tools.** Proxy and tunnel packages such as OpenClash, PassWall, xray and hysteria, plus WireGuard, SMS forwarding and adbd on USB, were installed, though installed does not mean enabled.

The buyer found no kernel-level spyware or data exfiltration, and stresses that the audit did not cover most compiled programs, drivers, bootloaders or the modem firmware.

## How does this compare with earlier Tailscale abuse?

This is not the first time Tailscale has served as a quiet way back in. In Operation Poisson, which Cato CTRL documented in June 2026, a low-skill attacker installed OpenSSH Server and Tailscale on a victim's Windows machine and joined it to his own tailnet. When his Havoc command-and-control server went offline on 8 April 2026, the Tailscale and SSH path kept working until the server returned on 26 April, according to Securonix's write-up of the research.

| | Used router case (Dec 2026) | Operation Poisson (Jun 2026) |
|---|---|---|
| Device | Second-hand 5G router | Compromised Windows PCs |
| How Tailscale got there | Installed before sale, per the buyer | Installed by intruder after access |
| Paired with | Root telnet with no password | OpenSSH with attacker's key |
| Extra reach | Exit node plus home LAN route | SSH reverse tunnel |
| Victim's visibility | None; router logs do not track it | Looked like IT tooling |
| Confirmed use | Not established | Yes, 339 commands over 33 days |

The pattern is the same: a legitimate, well-signed VPN client gives an outsider a path that needs no open port and survives the loss of other infrastructure. Routers are a natural home for this, as earlier cases on this site show, from [the GL.iNet GoodCloud router hack](/experimental/gl-inet-goodcloud-hack-router-kvm-malware/) to the [CJDoor backdoor hiding routers in a cjdns mesh](/experimental/cjdoor-backdoor-lapdogs-orb-network/).

## Who is affected, and how do you check?

Directly, one buyer. Indirectly, anyone who bought a resold router of this model, or any OpenWrt-based router sold as "unlocked" or "tweaked", should check it. The buyer's post gives a short checklist for the router's SSH shell:

1. Run `tailscale status` and look for an account or devices you do not own.
2. List running processes for Tailscale, ZeroTier, WireGuard, frp or xray.
3. Check whether anything listens on TCP port 23.
4. Look in `/etc/rc.d/` for an enabled telnet service.
5. Read `/etc/dropbear/authorized_keys` for SSH keys you did not add.

Save the output before you change anything; it is the only evidence you will have.

## How do you detect Tailscale used as a backdoor?

For organisations, the detection problem is the same whether Tailscale arrives on a router or a laptop: it is legitimate software, so the signal is where it runs, not that it runs.

### On endpoints and servers

- Keep a list of hosts approved to run Tailscale, and alert on `tailscaled` or `tailscale.exe` anywhere else.
- Securonix's Operation Poisson guidance adds alerts for traffic to `controlplane.tailscale.com` and `*.tailscale.io` from unapproved hosts, OpenSSH Server being installed on workstations, and `ssh.exe` run with `-R`.
- Relevant MITRE ATT&CK techniques listed in that write-up include T1219 (remote access software), T1572 (protocol tunnelling) and T1021.004 (remote services: SSH).

### On routers and network gear

- Check for a `tailscale0` interface, Tailscale start-up scripts and state files in the writable overlay.
- Look for firewall rules that accept all input from a VPN interface.
- Check listening ports on all interfaces, not just the WAN; port 23 should never be open.
- Watch your own network for a router reaching Tailscale's control plane when nobody set it up.

### In your own tailnet

If you run Tailscale, review devices with key expiry disabled and every approved exit node and subnet route, and keep `autoApprovers` narrow, so a stolen login cannot quietly add a route into a network.

## What should owners do?

In priority order, based on the buyer's steps and the firmware findings:

1. **Preserve evidence.** Save Tailscale status, settings and file lists, ideally with hashes, before touching anything.
2. **Cut the access.** Run `tailscale logout`, then stop and disable the Tailscale and telnet services.
3. **Change every password** on the router, including root.
4. **Replace the firmware.** The buyer installed official OpenWrt 25.12 with their own Linux 6.12 port. A factory reset only reloads the seller's image.
5. **Read the warnings first.** The buyer's notes say there is no proven USB recovery for this model and some stock scripts can wipe the IMEI and radio calibration.
6. **Report it.** Hacker News commenters urged reporting such cases to the police or the national CERT. Reporting the account to Tailscale also lets the one party that can see the tailnet's history act on it.

<figure>
  <img src="/assets/images/experimental/tailscale-backdoor-used-5g-router-telstra-cleanup-steps.svg" alt="Five cleanup steps the buyer took, from dumping partitions to installing official OpenWrt" width="1200" height="675" loading="lazy">
  <figcaption>The buyer collected evidence first and replaced the firmware last, because disabling services only closes the doors already found. Data: blog.euhe.eu.</figcaption>
</figure>

## What is still unknown?

- **Use.** Whether anyone connected through the tailnet, and if so, what they did.
- **Who built what.** Which parts came from the seller and which from whoever built the reseller image stamped `HNXYWIFI`.
- **Other buyers.** Whether the owner of the `testra-black` router from 7 November, or anyone else, received a router set up the same way.
- **Route approval.** Whether the exit node and LAN route were approved in the tailnet, which would show intent to use them.
- **Independent confirmation.** No vendor, platform or authority has commented publicly, and the firmware audit is one person's work, though it is published in detail.

## The bottom line

A second-hand router can arrive as someone else's device: logged in to their Tailscale network, offering them your home LAN, with a root shell waiting on the other end. A factory reset does not fix a firmware image you did not build. Treat any used, "unlocked" router as untrusted until you have checked it or flashed firmware you trust.

## Sources

- [blog.euhe.eu: My second-hand 5G router came with a Tailscale backdoor named after me](https://blog.euhe.eu/posts/second-hand-router-backdoor/), 5 December 2026
- [blog.euhe.eu: Porting Linux 6.12 to a 5G router that mainline doesn't know exists](https://blog.euhe.eu/posts/telstra-5g-modem-2-linux-6-12/)
- [GitHub: dpusta/telstra-5g-modem-2, FINDINGS.md and STOCK-FIRMWARE.md](https://github.com/dpusta/telstra-5g-modem-2)
- [Hacker News discussion](https://news.ycombinator.com/item?id=50772179)
- [The Terminal: Resold Telstra 5G Modem 2 arrived joined to a stranger's Tailscale network](https://theterminal.space/security/resold-telstra-5g-modem-2-tailscale-root-telnet)
- [Tailscale docs: Key expiry](https://tailscale.com/kb/1028/key-expiry)
- [Tailscale docs: Exit nodes](https://tailscale.com/kb/1103/exit-nodes)
- [Tailscale docs: Subnet routers](https://tailscale.com/kb/1019/subnets)
- [Securonix: Operation Poisson, how a junior cybercriminal built persistence that outlived his C2](https://connect.securonix.com/threat-research-intelligence-62/operation-poisson-how-a-junior-cybercriminal-built-persistence-that-outlived-his-c2-390)
- [SC Media: Attacker establishes persistent access to French business using OpenSSH and Tailscale](https://www.scworld.com/brief/attacker-establishes-persistent-access-to-french-business-using-openssh-and-tailscale)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
