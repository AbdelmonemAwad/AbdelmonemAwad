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

I'm an independent Egyptian software developer based in the United Arab Emirates. I write drivers and self-hosted software for hardware that is meant to look after itself, and almost all of it ships in Arabic as well as English.

<!-- buttons starts -->
<p align="center">
<a href="https://npuforge.org"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/go-npuforge-org-dark.svg"><img src="assets/tiles/go-npuforge-org-light.svg" width="136" alt="npuforge.org"></picture></a>
<a href="https://npuforge.org/build/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/go-ready-images-dark.svg"><img src="assets/tiles/go-ready-images-light.svg" width="136" alt="Ready images"></picture></a>
<a href="https://npuforge.org/docs/guide/step-by-step/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/go-user-guide-dark.svg"><img src="assets/tiles/go-user-guide-light.svg" width="136" alt="User guide"></picture></a>
<a href="https://www.youtube.com/@npuforge"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/go-youtube-dark.svg"><img src="assets/tiles/go-youtube-light.svg" width="136" alt="YouTube"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-xgs-npu/discussions"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/go-discussions-dark.svg"><img src="assets/tiles/go-discussions-light.svg" width="136" alt="Discussions"></picture></a>
<a href="https://github.com/sponsors/AbdelmonemAwad"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/go-sponsor-dark.svg"><img src="assets/tiles/go-sponsor-light.svg" width="136" alt="Sponsor"></picture></a>
</p>
<!-- buttons ends -->

## os-xgs-npu

Install OPNsense on a Sophos XGS and it boots with **no network interfaces at all**, because every front port belongs to a coprocessor whose maker documents none of it. **[os-xgs-npu](https://github.com/AbdelmonemAwad/os-xgs-npu)** is the FreeBSD drivers and the OPNsense plugin that hand those ports back, and then let the coprocessor carry the firewall's own connections and IPsec. Good hardware goes back to work before it becomes e-waste.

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

The project is in beta. Nine of the ten models it has a driver for have run it, two here and seven at their owners', [each with a link to the owner's words](https://github.com/AbdelmonemAwad/os-xgs-npu#every-model). The driver for the large enterprise models is being written and is in no release yet.

**[Where each appliance stands](https://npuforge.org/status/)** · [How it works](https://npuforge.org/docs/guide/how-it-works/) · [Releases](https://github.com/AbdelmonemAwad/os-xgs-npu/releases) · [The story](https://npuforge.org/story/) · [The site in Arabic](https://npuforge.org/ar/) · [Tell me how yours goes](https://github.com/AbdelmonemAwad/os-xgs-npu/issues/new?template=appliance.yml)

## Watch and support

<!-- videos starts -->
<p align="center">
<a href="https://www.youtube.com/watch?v=dABSIGbQ5IE"><img src="assets/tiles/video-evenings.svg" width="276" alt="Video: Two years of evenings, the story of the project"></a>
<a href="https://www.youtube.com/watch?v=7RAb6eiNvtw"><img src="assets/tiles/video-first-beta.svg" width="276" alt="Video: The first beta of OPNsense on Sophos XGS, and OPNsense in Arabic"></a>
<a href="https://www.youtube.com/watch?v=uOoiefU1Il4"><img src="assets/tiles/video-user-guide.svg" width="276" alt="Video: The user guide, every page explained"></a>
</p>
<!-- videos ends -->

<!-- support starts -->
<p align="center">
<a href="https://www.youtube.com/@npuforge?sub_confirmation=1"><picture><source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/tiles/subscribe-dark.svg"><source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/tiles/subscribe-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/subscribe-narrow-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/tiles/subscribe-narrow-light.svg"><img src="assets/tiles/subscribe-light.svg" width="416" alt="Follow along on YouTube. Guides, releases and real measurements. Subscribing is free and supports the work."></picture></a>
<a href="https://github.com/AbdelmonemAwad?tab=repositories"><picture><source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/tiles/star-dark.svg"><source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/tiles/star-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/star-narrow-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/tiles/star-narrow-light.svg"><img src="assets/tiles/star-light.svg" width="416" alt="Star what helped you. If one of these projects was useful to you, a star helps others find it."></picture></a>
</p>
<!-- support ends -->

<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/thanks-narrow-dark.svg"><img src="assets/thanks-narrow-light.svg" width="416" alt="With thanks to the OPNsense project and Deciso, for OPNsense itself, the open firewall this whole project is built on, and for the openness and advice they have given it along the way. os-xgs-npu is an independent project, not affiliated with or endorsed by OPNsense, Deciso or Sophos."></picture>
<a href="https://www.holistec.co.nz"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsor-narrow-dark.svg"><img src="assets/sponsor-narrow-light.svg" width="416" alt="Proudly sponsored by Holistec Systems (www.holistec.co.nz) - mike@holistec.co.nz"></picture></a>
</p>

## OPNsense plugins

Twenty-three plugins under BSD-2-Clause. Each works on its own, and beside os-xgs-npu they join its section of the menu and are kept current by its updates.

<p align="center">
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/tiles/key-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/tiles/key-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/tiles/key-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/tiles/key-narrow-light.svg">
  <img src="assets/tiles/key-light.svg" alt="Four groups: on the appliance, protection, people and guests, traffic and reports">
</picture>
</p>

<!-- plugins starts -->
<p align="center">
<a href="https://github.com/AbdelmonemAwad/os-linkhealth"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-linkhealth-dark.svg"><img src="assets/tiles/os-linkhealth-light.svg" width="136" alt="os-linkhealth: spots a failing cable before the link drops"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-fanctl"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-fanctl-dark.svg"><img src="assets/tiles/os-fanctl-light.svg" width="136" alt="os-fanctl: fan control and every temperature sensor"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-frontpanel"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-frontpanel-dark.svg"><img src="assets/tiles/os-frontpanel-light.svg" width="136" alt="os-frontpanel: the appliance&#x27;s LCD and its buttons"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-watchdog"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-watchdog-dark.svg"><img src="assets/tiles/os-watchdog-light.svg" width="136" alt="os-watchdog: resets a hung host, and reads why"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-kernelfollow"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-kernelfollow-dark.svg"><img src="assets/tiles/os-kernelfollow-light.svg" width="136" alt="os-kernelfollow: rebuilds a driver for the new kernel"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-fallbackcrypto"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-fallbackcrypto-dark.svg"><img src="assets/tiles/os-fallbackcrypto-light.svg" width="136" alt="os-fallbackcrypto: the kernel&#x27;s crypto driver for IPsec"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-theme-xgs"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-theme-xgs-dark.svg"><img src="assets/tiles/os-theme-xgs-light.svg" width="136" alt="os-theme-xgs: a light, a dark and an automatic theme"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-blocklists"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-blocklists-dark.svg"><img src="assets/tiles/os-blocklists-light.svg" width="136" alt="os-blocklists: IP, DNS, country, JA4 and web categories"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-appcontrol"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-appcontrol-dark.svg"><img src="assets/tiles/os-appcontrol-light.svg" width="136" alt="os-appcontrol: names an application and blocks it"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-filetypes"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-filetypes-dark.svg"><img src="assets/tiles/os-filetypes-light.svg" width="136" alt="os-filetypes: logs or blocks files by their type"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-portguard"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-portguard-dark.svg"><img src="assets/tiles/os-portguard-light.svg" width="136" alt="os-portguard: blocks a device by its MAC address"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-modsecurity"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-modsecurity-dark.svg"><img src="assets/tiles/os-modsecurity-light.svg" width="136" alt="os-modsecurity: a web application firewall for your sites"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-configaudit"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-configaudit-dark.svg"><img src="assets/tiles/os-configaudit-light.svg" width="136" alt="os-configaudit: 26 checks and a score for the configuration"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-useridentity"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-useridentity-dark.svg"><img src="assets/tiles/os-useridentity-light.svg" width="136" alt="os-useridentity: who is behind an address, as pf tables"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-whoisonline"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-whoisonline-dark.svg"><img src="assets/tiles/os-whoisonline-light.svg" width="136" alt="os-whoisonline: everyone connected, in one table"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-hotspotpolicy"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-hotspotpolicy-dark.svg"><img src="assets/tiles/os-hotspotpolicy-light.svg" width="136" alt="os-hotspotpolicy: one policy for each captive portal zone"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-quota"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-quota-dark.svg"><img src="assets/tiles/os-quota-light.svg" width="136" alt="os-quota: volume and time limits per host"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-clientless"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-clientless-dark.svg"><img src="assets/tiles/os-clientless-light.svg" width="136" alt="os-clientless: browser access to Apache Guacamole"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-trafficpriority"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-trafficpriority-dark.svg"><img src="assets/tiles/os-trafficpriority-light.svg" width="136" alt="os-trafficpriority: priority classes for chosen traffic"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-netreport"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-netreport-dark.svg"><img src="assets/tiles/os-netreport-light.svg" width="136" alt="os-netreport: scheduled reports and alerts"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-sflow"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-sflow-dark.svg"><img src="assets/tiles/os-sflow-light.svg" width="136" alt="os-sflow: port counters for sFlow collectors"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-pimd"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-pimd-dark.svg"><img src="assets/tiles/os-pimd-light.svg" width="136" alt="os-pimd: multicast routing between networks"></picture></a>
<a href="https://github.com/AbdelmonemAwad/os-openwisp"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/os-openwisp-dark.svg"><img src="assets/tiles/os-openwisp-light.svg" width="136" alt="os-openwisp: the access points of an OpenWISP server"></picture></a>
<a href="https://npuforge.org/plugins/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/all-plugins-dark.svg"><img src="assets/tiles/all-plugins-light.svg" width="136" alt="All plugins: a page for each one, on npuforge.org"></picture></a>
</p>
<!-- plugins ends -->

Two more are planned, [TLS inspection](https://github.com/AbdelmonemAwad/os-tlsinspect) and [sandbox submission](https://github.com/AbdelmonemAwad/os-sandbox).

## Arabic, printers, Odoo and the NAS

<p align="center">
<a href="https://github.com/AbdelmonemAwad/opnsense-arabic"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/turned-narrow-dark.svg"><img src="assets/turned-narrow-light.svg" width="416" alt="An OPNsense page that turns round, from left to right to right to left: the menu, the tables and the switches change sides. 13,010 strings of OPNsense in Arabic."></picture></a>
<a href="https://github.com/filamind-app"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/printing-narrow-dark.svg"><img src="assets/printing-narrow-light.svg" width="416" alt="FilaMind, a self-hosted suite for Klipper and Moonraker, in six pieces: a 3D printer lays a vase layer by layer."></picture></a>
</p>

**[opnsense-arabic](https://github.com/AbdelmonemAwad/opnsense-arabic)** is the Arabic of the whole OPNsense web interface, also handed to [OPNsense's own translation project](https://github.com/opnsense/lang/issues/83). **[opnsense-rtl](https://github.com/AbdelmonemAwad/opnsense-rtl)** turns its layout round for Arabic and Persian, [proposed to OPNsense itself](https://github.com/opnsense/core/issues/11481).

<p align="center">
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/tiles/key-others-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/tiles/key-others-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/tiles/key-others-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/tiles/key-others-narrow-light.svg">
  <img src="assets/tiles/key-others-light.svg" alt="Three groups: Klipper printers, Synology NAS, Odoo">
</picture>
</p>

<!-- others starts -->
<p align="center">
<a href="https://github.com/filamind-app"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-dark.svg"><img src="assets/tiles/filamind-light.svg" width="136" alt="FilaMind: the open suite for Klipper and Moonraker"></picture></a>
<a href="https://github.com/filamind-app/filamind-core"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-core-dark.svg"><img src="assets/tiles/filamind-core-light.svg" width="136" alt="filamind-core: the TypeScript base, with 19 locales"></picture></a>
<a href="https://github.com/filamind-app/filamind-flow"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-flow-dark.svg"><img src="assets/tiles/filamind-flow-light.svg" width="136" alt="filamind-flow: the control panel, flashing and tuning"></picture></a>
<a href="https://github.com/filamind-app/filamind-screen"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-screen-dark.svg"><img src="assets/tiles/filamind-screen-light.svg" width="136" alt="filamind-screen: the touch interface on the printer"></picture></a>
<a href="https://github.com/filamind-app/filamind-3d"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-3d-dark.svg"><img src="assets/tiles/filamind-3d-light.svg" width="136" alt="filamind-3d: the control page in the browser"></picture></a>
<a href="https://github.com/filamind-app/filamind-setup"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-setup-dark.svg"><img src="assets/tiles/filamind-setup-light.svg" width="136" alt="filamind-setup: one installer for the whole suite"></picture></a>
<a href="https://github.com/filamind-app/filamind-ai"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-ai-dark.svg"><img src="assets/tiles/filamind-ai-light.svg" width="136" alt="filamind-ai: private AI on a Synology NAS"></picture></a>
<a href="https://github.com/AbdelmonemAwad/cadenza"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/cadenza-dark.svg"><img src="assets/tiles/cadenza-light.svg" width="136" alt="cadenza: finds real duplicates in a music library"></picture></a>
<a href="https://github.com/AbdelmonemAwad/nas-mediacontrol"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/nas-mediacontrol-dark.svg"><img src="assets/tiles/nas-mediacontrol-light.svg" width="136" alt="nas-mediacontrol: films, series and music on one page"></picture></a>
<a href="https://github.com/deltafabs/filamind-iot"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-iot-dark.svg"><img src="assets/tiles/filamind-iot-light.svg" width="136" alt="filamind-iot: an IoT gateway for Odoo 19"></picture></a>
<a href="https://github.com/deltafabs/filamind-iotbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-iotbox-dark.svg"><img src="assets/tiles/filamind-iotbox-light.svg" width="136" alt="filamind-iotbox: an Odoo IoT Box that takes your server URL"></picture></a>
<a href="https://github.com/deltafabs/filamind-iot-proxy"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/filamind-iot-proxy-dark.svg"><img src="assets/tiles/filamind-iot-proxy-light.svg" width="136" alt="filamind-iot-proxy: pairing, certificates and a reverse tunnel"></picture></a>
</p>
<!-- others ends -->

## What I use

Python, C for the kernel side, TypeScript and Vue 3, PHP and Volt for OPNsense, and Rust where Tauri needs it, on FreeBSD, Synology DSM, Docker, FastAPI and GitHub Actions. Mobile apps and client work in Odoo stay in private repositories.

## Recently merged

<!-- merged starts -->
- [XGS: Offloaded Flows on an XGS 87 to 138: the protocol of a connection, and the port it arrives on](https://github.com/AbdelmonemAwad/os-xgs-npu/pull/1617) — **os-xgs-npu**, 01 Jan
- [Arabic for Link Health: a port whose broken frames nobody counts](https://github.com/AbdelmonemAwad/opnsense-arabic/pull/138) — **opnsense-arabic**, 01 Jan
- [The site on a narrow phone: the front page and the news no wider than the screen](https://github.com/AbdelmonemAwad/os-xgs-npu/pull/1616) — **os-xgs-npu**, 01 Jan
- [A file name with damaged letters does not stop the look at the torrents (0.9.2)](https://github.com/AbdelmonemAwad/nas-mediacontrol/pull/18) — **nas-mediacontrol**, 01 Jan
<!-- merged ends -->
