<!-- top starts -->
<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/new-year-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/new-year-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/new-year-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/new-year-narrow-light.svg">
  <img src="assets/new-year-light.svg" alt="Abdelmonem Awad - Self-hosted tools for machines that run unattended. os-xgs-npu turns two, December 2024 to December 2026. Thank you to everyone who tested, reported and contributed. Happy New Year 2027." width="100%">
</picture>
</p>
<!-- top ends -->

Hi, I'm Abdelmonem. I build self-hosted software for hardware that is supposed to look after itself — and, lately, drivers for hardware that refuses to be driven at all. Almost all of it ships in Arabic as well as English, because the people running this hardware do not all read English.

**[Firewalls](#os-xgs-npu--reclaiming-a-family-of-firewalls)** · **[OPNsense plugins](#opnsense-plugins)** · **[Arabic and right-to-left](#arabic-and-right-to-left)** · **[Klipper](#filamind--klipper-and-moonraker)** · **[Odoo](#odoo)** · **[Synology](#on-a-synology-nas)** · **[Recently merged](#recently-merged)**

## os-xgs-npu — reclaiming a family of firewalls

Install OPNsense on a Sophos XGS and it boots with **no network interfaces at all**: every front port belongs to a coprocessor behind PCIe, with drivers for Linux and the vendor's own OS only. **[os-xgs-npu](https://github.com/AbdelmonemAwad/os-xgs-npu)** is the FreeBSD drivers and the OPNsense plugin that hand those ports back, then give the coprocessor the firewall's own connections and IPsec, so they no longer cross the host. Two of the six coprocessor families answer now, and a third, OCTEON TX2, is in the lab while its driver is being written.

**[npuforge.org](https://npuforge.org)** · [the guide](https://npuforge.org/docs/guide/step-by-step/) · [ready-made images](https://npuforge.org/build/) · [releases](https://github.com/AbdelmonemAwad/os-xgs-npu/releases) · [the story](https://npuforge.org/story/) · [videos on YouTube](https://www.youtube.com/@npuforge) · [in Arabic](https://npuforge.org/ar/)

<p>
<a href="https://npuforge.org/docs/guide/the-pages/"><picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="https://npuforge.org/readme/tour/os-xgs-npu-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="https://npuforge.org/readme/tour/os-xgs-npu-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://npuforge.org/readme/tour/os-xgs-npu-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://npuforge.org/readme/tour/os-xgs-npu-narrow-light.svg">
  <img src="https://npuforge.org/readme/tour/os-xgs-npu-light.svg" alt="XGS in OPNsense on an XGS 3300: the Overview with its tabs, Ports, IPsec, Offloaded Flows, Updates and Boot Records, one after the other, and under each page what was measured with 1.0.0-beta.1: 38,572,883 connections in two half hours, 926,825 of them in hardware, a stopped coprocessor taken up in 87 s, thousands of connections ended at one moment and every client told within 0.31 s, 919 Mbit/s over PPPoE, an update in 71 s" width="100%">
</picture></a>
</p>

<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/measured-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/measured-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/measured-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/measured-narrow-light.svg">
  <img src="assets/measured-light.svg" alt="Measured on the bench. 9,837 Mbit/s: a thousand connections at once through an XGS 3300, its processors 7.8 % busy. 941 Mbit/s through an XGS 136 in hardware with its processors 0.4 % busy, against 19.6 % through the host. 9,019 Mbit/s: sixteen IPsec tunnels at once between two XGS 3300s. 10 frames, not 610,533: what a UDP flood cut in hardware still sent the host. 29 discoveries in the vendor’s own sources, every one measured within three days. 38,572,883 connections in two half hours under full load with the first beta, 21,108,425 through the XGS 136 and 17,464,458 through the XGS 3300." width="100%">
</picture>
</p>

<p align="center"><sub>How each was measured: <a href="https://github.com/AbdelmonemAwad/os-xgs-npu/blob/main/docs/measurements/xgs3300-many-2026-10-19.md">9,837 Mbit/s</a> · <a href="https://github.com/AbdelmonemAwad/os-xgs-npu/blob/main/docs/measurements/xgs136-hardware-2026-10-18.md">941 Mbit/s</a> · <a href="https://github.com/AbdelmonemAwad/os-xgs-npu/blob/main/docs/measurements/many-tunnels-3300-2026-10-20.md">9,019 Mbit/s</a> · <a href="https://github.com/AbdelmonemAwad/os-xgs-npu/blob/main/docs/measurements/verdict-2026-10-23.md">10 frames, not 610,533</a> · <a href="https://github.com/AbdelmonemAwad/os-xgs-npu/blob/main/docs/findings/discoveries-2026-10-22.md">29 discoveries</a> · <a href="https://npuforge.org/docs/measurements/release-check-2026-12-31/">38,572,883 connections</a></sub></p>

- **Fast, and still a firewall.** Block lists, JA4 fingerprints, IPsec policies, the Traffic Shaper and the Captive Portal still decide over a connection in hardware, and with Inspect, then hardware, Suricata sees each connection's start before the coprocessor carries the rest.
- **Two roads onto an appliance.** A ready-made image with every release, or one built to order in the browser, and a guide from nothing to the first sign-in. Updates come from its own page in OPNsense.
- **Owners run it too.** The XGS 136 and the XGS 3300 run here, and the XGS 87, 107, 107w, 116, 116w, 126, 2100, 2300 and 3100 run for their owners, [each with a link to the owner's words](https://github.com/AbdelmonemAwad/os-xgs-npu#every-model). Every other model of these two families installs and checks its own ports, untested until someone reports back. The work is still being completed, and the number of each release says the stage it is at. [Tell me how yours goes.](https://github.com/AbdelmonemAwad/os-xgs-npu/issues/new?template=appliance.yml)
- **It keeps its own score.** Every figure has a page saying how it was measured. The completion figures, on the card below, have gone down as well as up: they fell when the discoveries were found, and again when one appliance was weighed anew.

### Where each appliance stands

<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="https://npuforge.org/readme/status-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="https://npuforge.org/readme/status-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://npuforge.org/readme/status-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://npuforge.org/readme/status-narrow-light.svg">
  <img src="https://npuforge.org/readme/status-light.svg" alt="os-xgs-npu status, drawn by the project itself: the stage it is at, the same features on both appliances side by side — run, partial or not built yet — what has been measured on each, and how far along each one is" width="100%">
</picture>
</p>

### How each family is driven

<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/paths-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/paths-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/paths-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/paths-narrow-light.svg">
  <img src="assets/paths-light.svg" alt="How an XGS 3300 is driven, layer by layer: OPNsense on the host, eight virtual functions, the handshake and its facilities, eight SDP rings with an interrupt each, the CN83XX fast path with a table of two million connections, and the front ports, twelve and the module’s four. How an XGS 136 is driven, layer by layer: OPNsense on the host, the npuep kernel module, five facilities behind a PCIe window, four transmit queues and the coprocessor’s doorbells, the Marvell CN9131, and fourteen front ports" width="100%">
</picture>
</p>

### Two years of evenings

> It began in December 2024 with one XGS 136, and the repository went public on 25 September 2026.
> **[The whole story is on the site.](https://npuforge.org/story/)**

https://github.com/user-attachments/assets/34088171-7f00-4428-b6f5-7cd9e24134f1

<p align="center"><sub>The same film in full quality, with captions, <a href="https://www.youtube.com/watch?v=dABSIGbQ5IE">on YouTube</a>.</sub></p>

<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/thanks-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/thanks-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/thanks-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/thanks-narrow-light.svg">
  <img src="assets/thanks-light.svg" alt="With thanks to the OPNsense project and Deciso, for OPNsense itself, the open firewall this whole project is built on, and for the openness and advice they have given it along the way. os-xgs-npu is an independent project, not affiliated with or endorsed by OPNsense, Deciso or Sophos." width="100%">
</picture>
</p>

<p>
<a href="https://www.holistec.co.nz"><picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/sponsor-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/sponsor-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/sponsor-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/sponsor-narrow-light.svg">
  <img src="assets/sponsor-light.svg" alt="Proudly sponsored by Holistec Systems (www.holistec.co.nz) - mike@holistec.co.nz" width="100%">
</picture></a>
</p>

## OPNsense plugins

Twenty-three plugins, BSD-2 licensed and packaged as FreeBSD ports. Each works on its own. With os-xgs-npu installed, their pages join the XGS section of the menu, and the project's own update keeps them current and adds the ones that suit the appliance.

| Plugin&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | What it does |
|:---|:---|
| **On the appliance** | *the box itself, its driver and its look* |
| [os-linkhealth](https://github.com/AbdelmonemAwad/os-linkhealth) | names the cable or transceiver that is going bad, before the link drops |
| [os-fanctl](https://github.com/AbdelmonemAwad/os-fanctl) | fan control and every readable temperature sensor |
| [os-frontpanel](https://github.com/AbdelmonemAwad/os-frontpanel) | the appliance's LCD and buttons, through LCDproc |
| [os-watchdog](https://github.com/AbdelmonemAwad/os-watchdog) | arms the host's hardware watchdog, and reads why it last reset |
| [os-kernelfollow](https://github.com/AbdelmonemAwad/os-kernelfollow) | rebuilds an out-of-tree driver for the new kernel before an update's reboot |
| [os-fallbackcrypto](https://github.com/AbdelmonemAwad/os-fallbackcrypto) | chooses the kernel's crypto driver for the tunnels the host carries itself |
| [os-theme-xgs](https://github.com/AbdelmonemAwad/os-theme-xgs) | XGS Silicon: a light, a dark and an automatic theme, Arabic included |
| **Protection** | *what may pass, and what is cut in hardware* |
| [os-blocklists](https://github.com/AbdelmonemAwad/os-blocklists) | address, DNS, country, JA4 and web-category lists, command-and-control cut in hardware |
| [os-appcontrol](https://github.com/AbdelmonemAwad/os-appcontrol) | names the application behind each connection with nDPI, and blocks it, cut in hardware first |
| [os-filetypes](https://github.com/AbdelmonemAwad/os-filetypes) | programs, archives, macro documents, PDFs and more, allowed, logged or blocked by Suricata |
| [os-portguard](https://github.com/AbdelmonemAwad/os-portguard) | blocks a device by its MAC address, and can isolate one that reaches a command-and-control list |
| [os-modsecurity](https://github.com/AbdelmonemAwad/os-modsecurity) | a web application firewall for published sites: ModSecurity and the OWASP Core Rule Set |
| [os-configaudit](https://github.com/AbdelmonemAwad/os-configaudit) | 26 read-only checks of the firewall's configuration, a score, and a link to each fix |
| **People and guests** | *who is there, and how much they may use* |
| [os-useridentity](https://github.com/AbdelmonemAwad/os-useridentity) | who is behind an address, from Active Directory, RADIUS and the captive portal, as pf tables |
| [os-whoisonline](https://github.com/AbdelmonemAwad/os-whoisonline) | everyone connected by captive portal, OpenVPN, IPsec and WireGuard, in one table |
| [os-hotspotpolicy](https://github.com/AbdelmonemAwad/os-hotspotpolicy) | one policy per captive portal zone: where its clients may go, and how fast each may be |
| [os-quota](https://github.com/AbdelmonemAwad/os-quota) | volume and time quotas per host, enforced by a block at the limit |
| [os-clientless](https://github.com/AbdelmonemAwad/os-clientless) | browser access to an Apache Guacamole server for one OPNsense group |
| **Traffic and reports** | *what goes where, and what it looked like* |
| [os-trafficpriority](https://github.com/AbdelmonemAwad/os-trafficpriority) | priority classes for chosen traffic, in the coprocessor's and the switch's own queues |
| [os-netreport](https://github.com/AbdelmonemAwad/os-netreport) | scheduled reports by email or as a file, and alerts by email, webhook or ntfy |
| [os-sflow](https://github.com/AbdelmonemAwad/os-sflow) | interface counters for up to two sFlow collectors, what the coprocessor forwards included |
| [os-pimd](https://github.com/AbdelmonemAwad/os-pimd) | IPv4 multicast routing between the firewall's networks with pimd (PIM-SM) |
| [os-openwisp](https://github.com/AbdelmonemAwad/os-openwisp) | an OpenWISP server's access points: health, state of configuration and Wi-Fi clients |

Planned, opened on 16 November: [TLS inspection](https://github.com/AbdelmonemAwad/os-tlsinspect) and [sandbox submission](https://github.com/AbdelmonemAwad/os-sandbox).

They follow OPNsense's own shape, so they are backed up, upgraded and translated like every other part of the system.

### How a plugin is built

<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/stack-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-narrow-light.svg">
  <img src="assets/stack-light.svg" alt="The layers of an OPNsense plugin: the web GUI, the MVC API, configd, a Python backend and FreeBSD, a click going down through them and its answer coming back" width="100%">
</picture>
</p>

## Arabic and right-to-left

<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/turned-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/turned-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/turned-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/turned-narrow-light.svg">
  <img src="assets/turned-light.svg" alt="An OPNsense page that turns round, from left to right to right to left: the menu, the tables and the switches change sides. 13,010 strings of OPNsense in Arabic." width="100%">
</picture>
</p>

- **[opnsense-arabic](https://github.com/AbdelmonemAwad/opnsense-arabic)** — the Arabic translation of the OPNsense 26.7 web interface, the XGS plugins' strings included. The Arabic of OPNsense's own 13,010 strings has also been in [OPNsense's translation project](https://github.com/opnsense/lang/issues/83) since 30 December.
- **[opnsense-rtl](https://github.com/AbdelmonemAwad/opnsense-rtl)** — right-to-left layout for Arabic and Persian, [proposed to OPNsense itself](https://github.com/opnsense/core/issues/11481) in December.

npuforge.org has [an Arabic edition](https://npuforge.org/ar/) of its own, and every page the XGS work adds to OPNsense is [photographed in both languages](https://npuforge.org/docs/guide/the-pages/).

## FilaMind — Klipper and Moonraker

<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/printing-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/printing-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/printing-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/printing-narrow-light.svg">
  <img src="assets/printing-light.svg" alt="FilaMind, a self-hosted suite for Klipper and Moonraker, in six pieces: a 3D printer lays a vase layer by layer." width="100%">
</picture>
</p>

[FilaMind](https://github.com/filamind-app) is an open-source, self-hosted suite for makers running Klipper and Moonraker.

- **[filamind-core](https://github.com/filamind-app/filamind-core)** — the TypeScript foundation: a Moonraker client, a fail-closed write arbiter, 19 locales.
- **[filamind-flow](https://github.com/filamind-app/filamind-flow)** — the control panel: firmware flashing, input shaping, TMC tooling.
- **[filamind-screen](https://github.com/filamind-app/filamind-screen)** — the on-printer touch interface, with Tauri 2.
- **[filamind-3d](https://github.com/filamind-app/filamind-3d)** — the web control UI.
- **[filamind-ai](https://github.com/filamind-app/filamind-ai)** — private AI on a Synology NAS, in Arabic and English.
- **[filamind-setup](https://github.com/filamind-app/filamind-setup)** — one installer, as a CLI and as a widget.

## Odoo

Most of my Odoo work is client projects in private repositories. The public part is the device side:

- **[filamind-iot](https://github.com/deltafabs/filamind-iot)** — a self-hosted IoT gateway addon for Odoo 19.
- **[filamind-iotbox](https://github.com/deltafabs/filamind-iotbox)** — an Odoo IoT Box image that takes a server URL directly.
- **[filamind-iot-proxy](https://github.com/deltafabs/filamind-iot-proxy)** — pairing, certificates and a reverse tunnel, on your own machine.

## On a Synology NAS

- **[cadenza](https://github.com/AbdelmonemAwad/cadenza)** — curates music libraries: acoustic fingerprinting for real duplicates, metadata from several sources, format conversion. It never deletes anything; suspect files go to quarantine.
- **[nas-mediacontrol](https://github.com/AbdelmonemAwad/nas-mediacontrol)** — one page for the films, series and music on the NAS: finds what is incomplete or only dubbed, and controls Plex, Radarr, Sonarr, Lidarr and Transmission, in twelve languages.

## What I use

Python, C for the kernel side, TypeScript and Vue 3, PHP and Volt for OPNsense, Rust where Tauri needs it. Underneath: FreeBSD and its ports tree, Synology DSM 7, Docker, FastAPI and GitHub Actions. iOS and Android apps and the Odoo client work stay in private repositories.

Questions about the XGS drivers are best asked in [the project's Discussions](https://github.com/AbdelmonemAwad/os-xgs-npu/discussions), where the answer stays for the next person. If the XGS work is useful to you, **[sponsoring it](https://github.com/sponsors/AbdelmonemAwad)** pays for the appliances, modules and test gear the next families need.

## Recently merged

<!-- merged starts -->
- [XGS: Offloaded Flows on an XGS 87 to 138: the protocol of a connection, and the port it arrives on](https://github.com/AbdelmonemAwad/os-xgs-npu/pull/1617) — **os-xgs-npu**, 01 Jan
- [Arabic for Link Health: a port whose broken frames nobody counts](https://github.com/AbdelmonemAwad/opnsense-arabic/pull/138) — **opnsense-arabic**, 01 Jan
- [The site on a narrow phone: the front page and the news no wider than the screen](https://github.com/AbdelmonemAwad/os-xgs-npu/pull/1616) — **os-xgs-npu**, 01 Jan
- [A file name with damaged letters does not stop the look at the torrents (0.9.2)](https://github.com/AbdelmonemAwad/nas-mediacontrol/pull/18) — **nas-mediacontrol**, 01 Jan
- [The site in Arabic: seven guide pages brought up to date, dates kept whole, the contact page's width](https://github.com/AbdelmonemAwad/os-xgs-npu/pull/1614) — **os-xgs-npu**, 01 Jan
- [The first look at all torrents does not slow down with Transmission (0.9.1)](https://github.com/AbdelmonemAwad/nas-mediacontrol/pull/17) — **nas-mediacontrol**, 01 Jan
<!-- merged ends -->
