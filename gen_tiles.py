"""Draw the small cards of the profile page and write their links into README.md.

Every card is a link of its own, 136 wide, so that six stand in a row on a desktop and two on a phone.
Run it after a change to the lists below, e.g. when a plugin is added:  python gen_tiles.py
"""
import base64
import html
import pathlib
import re

HERE = pathlib.Path(__file__).parent
OUT = HERE / "assets/tiles"
README = HERE / "README.md"
MINE, FILA, DELTA = "https://github.com/AbdelmonemAwad/", "https://github.com/filamind-app/", "https://github.com/deltafabs/"

THEMES = {
    "dark": dict(a="#161b22", b="#1c232c", line="#30363d", fg="#e6edf3", sub="#9aa4af", mut="#7d8590", well="#0d1117",
                 teal="#39c2c6", orange="#f08a4b", gold="#e3b341", green="#3ccb86", blue="#58a6ff"),
    "light": dict(a="#ffffff", b="#f6f8fa", line="#d0d7de", fg="#1f2328", sub="#57606a", mut="#6e7781", well="#f0f3f6",
                  teal="#0b7480", orange="#bc4c00", gold="#9a6700", green="#1a7f37", blue="#0969da"),
}
SANS = "-apple-system,BlinkMacSystemFont,Segoe UI,Inter,Helvetica,Arial,sans-serif"
CSS = (
    ".i{fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}.o{transform-box:fill-box;transform-origin:center}"
    ".s{animation:s 6s linear infinite}@keyframes s{to{transform:rotate(360deg)}}"
    ".p{animation:p 2.4s ease-in-out infinite}@keyframes p{0%,100%{opacity:1}50%{opacity:.25}}"
    ".d{stroke-dasharray:5 3;animation:d 1.2s linear infinite}@keyframes d{to{stroke-dashoffset:-16}}"
    ".g{transform-box:fill-box;transform-origin:50% 100%;animation:g 2.8s ease-in-out infinite}@keyframes g{0%,100%{transform:none}50%{transform:scaleY(.45)}}"
    ".x{animation:x 3.2s ease-in-out infinite}@keyframes x{0%,100%{transform:none}50%{transform:translateX(var(--x,4px))}}"
    ".y{animation:y 3s ease-in-out infinite}@keyframes y{0%,100%{transform:none}50%{transform:translateY(var(--y,3px))}}"
    ".h{animation:h 1.6s ease-in-out infinite}@keyframes h{0%,40%,100%{transform:none}15%{transform:scale(1.16)}28%{transform:scale(.97)}}"
    ".w{stroke-dasharray:.34 2;animation:w 7s cubic-bezier(.4,0,.6,1) infinite both}@keyframes w{0%{stroke-dashoffset:.34;opacity:0}4%{opacity:1}26%{stroke-dashoffset:-1;opacity:1}30%,100%{stroke-dashoffset:-1;opacity:0}}"
    "@media (prefers-reduced-motion:reduce){*{animation:none!important}.w{display:none}}"
)


def dot(x, y, r=1.6, cls="p", delay=0):
    return f'<circle class="{cls}" style="animation-delay:{-delay:g}s" cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>'


def bars(rows, cls="g"):
    return "".join(f'<path class="{cls}" style="animation-delay:{-i * .6:g}s" d="M{x} 20V{y}"/>' for i, (x, y) in enumerate(rows))


WIFI = '<path class="p" style="animation-delay:-.2s" d="M3 9.5a13 13 0 0 1 18 0"/><path class="p" style="animation-delay:-.6s" d="M6.3 13a8.3 8.3 0 0 1 11.4 0"/>'
# each on a field of 24 by 24, whole when nothing moves
ICONS = {
    "pulse": '<path d="M2 12h4.5l2.5-6 4.5 12 2.6-6H22" opacity=".35"/><path class="d" d="M2 12h4.5l2.5-6 4.5 12 2.6-6H22"/>',
    "fan": '<circle cx="12" cy="12" r="9.5"/><g class="s o" style="animation-duration:2.6s"><path d="M12 12C9 9 9.500 5 12 4.600c2.500.4 3 4.400 0 7.400zM12 12c4.100-1.100 7.300 1.300 6.400 3.700-1.600 2-5.300.4-6.400-3.700zM12 12c-1.100 4.100-4.800 5.700-6.400 3.700-.9-2.400 2.300-4.800 6.400-3.700z"/></g>',
    "lcd": '<rect x="2" y="5" width="20" height="10" rx="2"/><path class="p" d="M5.500 9h8"/><path class="p" style="animation-delay:-1.200s" d="M5.500 12h5"/><path d="M6 19h.01M10 19h.01M14 19h.01M18 19h.01" stroke-width="2.600"/>',
    "timer": '<circle cx="12" cy="13.500" r="8.500"/><path d="M9.500 2h5M12 2v3"/><g class="s" style="transform-origin:12px 13.500px;animation-duration:4s"><path d="M12 13.500V8.500"/></g>',
    "cycle": '<g class="s o"><path d="M20.500 10A9 9 0 0 0 5 6.300L3 8.500M3.500 14A9 9 0 0 0 19 17.700l2-2.200"/><path d="M3 4v4.500h4.500M21 20v-4.500h-4.500"/></g><rect x="9.500" y="9.500" width="5" height="5" rx="1"/>',
    "lock": '<rect x="4" y="10.500" width="16" height="10.500" rx="2"/><path d="M7.500 10.500V7a4.500 4.500 0 0 1 9 0v3.500"/>' + dot(8, 15.7) + dot(12, 15.7, delay=.5) + dot(16, 15.7, delay=1),
    "theme": '<circle cx="12" cy="12" r="4.500"/><path d="M12 7.500a4.500 4.500 0 0 1 0 9z" fill="currentColor"/><g class="s o" style="animation-duration:12s"><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.900 4.900l1.400 1.400M17.700 17.700l1.400 1.400M4.900 19.100l1.400-1.400M17.700 6.300l1.400-1.400"/></g>',
    "list": '<path d="M3 6h11M3 12h7M3 18h9"/><g class="p"><path d="M16 12l5.500 5.500M21.500 12L16 17.500"/></g>',
    "apps": '<rect x="3" y="3" width="7.500" height="7.500" rx="1.800"/><rect x="13.500" y="3" width="7.500" height="7.500" rx="1.800"/><rect x="3" y="13.500" width="7.500" height="7.500" rx="1.800"/><rect class="p" x="13.500" y="13.500" width="7.500" height="7.500" rx="1.800" fill="currentColor"/>',
    "file": '<path d="M14 2.500H6.500a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z"/><path d="M14 2.500V8h5.500"/><path class="y" style="--y:5px" d="M8 12h8"/>',
    "jack": '<path d="M3 20.500v-13a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v13z"/><path d="M8 20.500v-4h8v4"/><path class="p" d="M7.500 9v3M10.500 9v3M13.500 9v3M16.500 9v3"/>',
    "web": '<circle cx="12" cy="12" r="9.500"/><path d="M2.500 12h19"/><ellipse class="x" style="--x:0px" cx="12" cy="12" rx="4.200" ry="9.500"/><path class="d" d="M4.500 7h15M4.500 17h15"/>',
    "check": '<rect x="4" y="4" width="16" height="17.500" rx="2"/><path d="M9 2.500h6V6H9z"/><path class="p" d="M8 11l1.500 1.500L12 10"/><path class="p" style="animation-delay:-1.200s" d="M8 16.500L9.500 18l2.500-2.500"/><path d="M14.500 11.500h2.500M14.500 17h2.500"/>',
    "user": '<circle cx="12" cy="8" r="4.500"/><path d="M3.500 21a8.500 8.500 0 0 1 17 0"/><g class="p"><path d="M17.500 3.500h4M19.500 1.500v4" stroke-width="1.500"/></g>',
    "users": '<circle cx="9" cy="8.500" r="4"/><path d="M1.800 20.500a7.200 7.200 0 0 1 14.400 0M15.500 4.800a4 4 0 0 1 0 7.400M18.500 14.500a7.200 7.200 0 0 1 3.700 6"/>' + dot(20.5, 4.5, 2),
    "wifi": WIFI + '<path d="M9.600 16.400a3.600 3.600 0 0 1 4.800 0"/>' + dot(12, 19.5, 1.5, "o"),
    "gauge": '<path d="M4 18.500a9.500 9.500 0 1 1 16 0"/><g class="x" style="--x:0px"><path class="needle" d="M12 14l4-5"/></g><circle cx="12" cy="14" r="1.800"/><path class="p" d="M8 20.500h8"/>',
    "window": '<rect x="2" y="3.500" width="20" height="17" rx="2"/><path d="M2 8.500h20M5 6h.01M8 6h.01"/><path d="M6.500 12l2.500 2.500L6.500 17"/><path class="p" style="animation-duration:1.200s" d="M11.500 17h5"/>',
    "lanes": '<path class="x" style="--x:3px;animation-duration:1.500s" d="M3 6h14M14 3l3 3-3 3"/><path class="x" style="--x:2px;animation-duration:3s" d="M3 13h8M8.500 10.500L11 13l-2.500 2.500"/><path opacity=".6" d="M3 20h5"/>',
    "chart": '<path d="M2.500 20.500h19"/>' + bars(((6, 12), (11, 6), (16, 14), (20, 9))).replace("M6 20", "M6 20").replace('d="', 'stroke-width="2.600" d="'),
    "sample": '<path class="d" d="M2 8h20M2 16h20"/>' + dot(6, 8, 2.1) + dot(13, 16, 2.1, delay=.8) + dot(19, 8, 2.1, delay=1.6),
    "tree": '<path class="d" d="M6 12h4l5-7h3M10 12h8M10 12l5 7h3"/><circle cx="4" cy="12" r="2"/>' + dot(20, 5, 2) + dot(20, 12, 2, delay=.4) + dot(20, 19, 2, delay=.8),
    "ap": WIFI.replace("M3 9.5", "M3 8.5").replace("M6.3 13", "M6.300 12") + '<rect x="4" y="15.500" width="16" height="5.500" rx="1.800"/><path d="M8 18.300h.01M11 18.300h5"/>',
    "grid": '<path d="M4 4h4v4H4zM10 4h4v4h-4zM16 4h4v4h-4zM4 10h4v4H4zM10 10h4v4h-4zM16 10h4v4h-4zM4 16h4v4H4z"/><path class="x" style="--x:2.500px" d="M11 18h8M16.500 15.500L19 18l-2.500 2.500"/>',
    "spool": '<circle cx="12" cy="12" r="9.500"/><g class="s o"><circle cx="12" cy="12" r="6" stroke-dasharray="6 3.400"/></g><circle cx="12" cy="12" r="2"/>',
    "code": '<path class="x" style="--x:-1.500px" d="M8 6l-6 6 6 6"/><path class="x" style="--x:1.500px" d="M16 6l6 6-6 6"/><path d="M13.500 4.500l-3 15"/>',
    "sliders": '<path d="M3 6h18M3 12h18M3 18h18"/><circle class="x" style="--x:5px" cx="8" cy="6" r="2.300" fill="currentColor"/><circle class="x" style="--x:-5px" cx="16" cy="12" r="2.300" fill="currentColor"/><circle class="x" style="--x:4px;animation-duration:4.500s" cx="10" cy="18" r="2.300" fill="currentColor"/>',
    "touch": '<rect x="2" y="4" width="20" height="14" rx="2"/><path d="M8 21h8"/><circle cx="12" cy="11" r="1.800" fill="currentColor"/><circle class="p" cx="12" cy="11" r="4.500"/>',
    "cube": '<g class="y" style="--y:-2px"><path d="M12 2.500l8.500 4.800v9.400L12 21.500l-8.500-4.800V7.300z"/><path d="M3.500 7.300L12 12l8.500-4.700M12 12v9.500"/></g>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><path class="p" d="M9.500 2.500V6M14.500 2.500V6M9.500 18v3.500M14.500 18v3.500M2.500 9.500H6M2.500 14.500H6M18 9.500h3.500M18 14.500h3.500"/>' + dot(12, 12, 2.2, delay=1.2),
    "install": '<path d="M3 15v4.500a1.500 1.500 0 0 0 1.500 1.500h15a1.500 1.500 0 0 0 1.500-1.500V15"/><path class="y" d="M12 3v11M7.500 9.500L12 14l4.500-4.500"/>',
    "nodes": '<path class="d" d="M12 12L4.500 5.500M12 12l7.500-6.500M12 12v7.500"/><circle cx="12" cy="12" r="3"/>' + dot(4, 5, 2.1) + dot(20, 5, 2.1, delay=.8) + dot(12, 20.5, 2.1, delay=1.6),
    "box": '<path d="M5 3h10l4 4v14H5z"/><path class="p" d="M8.500 3v4M12 3v4"/><path d="M8.500 12.500h7M8.500 16.500h4"/>',
    "tunnel": '<path d="M2.500 7h7a5 5 0 0 1 0 10h-7M21.500 7h-3M21.500 17h-3"/><path class="d" d="M2.500 12h19"/>',
    "music": bars(((5, 9), (9.7, 4), (14.3, 11), (19, 6))),
    "media": '<rect x="2" y="4" width="20" height="16" rx="2.500"/><path class="h o" d="M10 8.500v7l5.500-3.500z" fill="currentColor"/>',
    "globe": '<circle cx="12" cy="12" r="9.500"/><path d="M2.500 12h19"/><ellipse class="turn o" cx="12" cy="12" rx="4.500" ry="9.500"/>',
    "disc": '<circle cx="12" cy="12" r="9.500"/><g class="s o"><path d="M12 5.500a6.500 6.500 0 0 1 6.500 6.500M12 18.500A6.500 6.500 0 0 1 5.500 12"/></g><circle cx="12" cy="12" r="2"/>',
    "book": '<path d="M12 6c-2-1.800-5-2.300-9-2v14.500c4-.3 7 .2 9 2 2-1.800 5-2.300 9-2V4c-4-.3-7 .2-9 2z"/><path d="M12 6v14.500"/><path class="p" d="M6 9h3M15 9h3M6 13h3M15 13h3"/>',
    "play": '<rect x="1.500" y="4.500" width="21" height="15" rx="4"/><path class="h o" d="M10 8.800v6.400l5.300-3.200z" fill="currentColor"/>',
    "chat": '<path d="M3 4.500h18v12H11l-5 4v-4H3z"/>' + dot(8, 10.5) + dot(12, 10.5, delay=.4) + dot(16, 10.5, delay=.8),
    "bell": '<g class="ring"><path d="M12 3a6 6 0 0 0-6 6c0 5.500-2.500 7-2.500 7h17S18 14.500 18 9a6 6 0 0 0-6-6z"/><path d="M12 1.500V3"/></g><path class="p" d="M10 19.500a2.200 2.200 0 0 0 4 0"/>',
    "star": '<path class="h o" d="M12 2.600l2.900 5.900 6.500.9-4.700 4.600 1.100 6.400L12 17.400l-5.800 3 1.100-6.400L2.600 9.400l6.500-.9z" fill="currentColor" fill-opacity=".25"/>',
    "heart": '<path class="h o" d="M12 20.500C5 15.500 2.500 12 2.500 8.300a4.800 4.800 0 0 1 9.500-1.500 4.800 4.800 0 0 1 9.500 1.500c0 3.700-2.500 7.200-9.500 12.200z" fill="currentColor" fill-opacity=".25"/>',
}
EXTRA = (".needle{transform-origin:12px 14px;animation:needle 4s ease-in-out infinite}@keyframes needle{0%,100%{transform:none}50%{transform:rotate(-70deg)}}"
         ".turn{animation:turn 4s ease-in-out infinite}@keyframes turn{0%,100%{transform:none}50%{transform:scaleX(.15)}}"
         ".ring{transform-origin:12px 2px;animation:ring 3.200s ease-in-out infinite}@keyframes ring{0%,45%,100%{transform:none}6%,22%{transform:rotate(13deg)}14%,30%{transform:rotate(-13deg)}37%{transform:rotate(5deg)}}")

GROUPS = [("On the appliance", "teal"), ("Protection", "orange"), ("People and guests", "gold"), ("Traffic and reports", "green")]
PLUGINS = [
    ("linkhealth", "pulse", 0, "spots a failing cable", "before the link drops"),
    ("fanctl", "fan", 0, "fan control and every", "temperature sensor"),
    ("frontpanel", "lcd", 0, "the appliance's LCD", "and its buttons"),
    ("watchdog", "timer", 0, "resets a hung host,", "and reads why"),
    ("kernelfollow", "cycle", 0, "rebuilds a driver for", "the new kernel"),
    ("fallbackcrypto", "lock", 0, "the kernel's crypto", "driver for IPsec"),
    ("theme-xgs", "theme", 0, "a light, a dark and an", "automatic theme"),
    ("blocklists", "list", 1, "IP, DNS, country, JA4", "and web categories"),
    ("appcontrol", "apps", 1, "names an application", "and blocks it"),
    ("filetypes", "file", 1, "logs or blocks files", "by their type"),
    ("portguard", "jack", 1, "blocks a device by", "its MAC address"),
    ("modsecurity", "web", 1, "a web application", "firewall for your sites"),
    ("configaudit", "check", 1, "26 checks and a score", "for the configuration"),
    ("useridentity", "user", 2, "who is behind an", "address, as pf tables"),
    ("whoisonline", "users", 2, "everyone connected,", "in one table"),
    ("hotspotpolicy", "wifi", 2, "one policy for each", "captive portal zone"),
    ("quota", "gauge", 2, "volume and time", "limits per host"),
    ("clientless", "window", 2, "browser access to", "Apache Guacamole"),
    ("trafficpriority", "lanes", 3, "priority classes for", "chosen traffic"),
    ("netreport", "chart", 3, "scheduled reports", "and alerts"),
    ("sflow", "sample", 3, "port counters for", "sFlow collectors"),
    ("pimd", "tree", 3, "multicast routing", "between networks"),
    ("openwisp", "ap", 3, "the access points of", "an OpenWISP server"),
]
OTHERS = [
    ("FilaMind", "spool", "orange", "the open suite for", "Klipper and Moonraker", FILA.rstrip("/")),
    ("filamind-core", "code", "orange", "the TypeScript base,", "with 19 locales", FILA + "filamind-core"),
    ("filamind-flow", "sliders", "orange", "the control panel,", "flashing and tuning", FILA + "filamind-flow"),
    ("filamind-screen", "touch", "orange", "the touch interface", "on the printer", FILA + "filamind-screen"),
    ("filamind-3d", "cube", "orange", "the control page", "in the browser", FILA + "filamind-3d"),
    ("filamind-setup", "install", "orange", "one installer for", "the whole suite", FILA + "filamind-setup"),
    ("filamind-ai", "chip", "blue", "private AI on a", "Synology NAS", FILA + "filamind-ai"),
    ("cadenza", "music", "blue", "finds real duplicates", "in a music library", MINE + "cadenza"),
    ("nas-mediacontrol", "media", "blue", "films, series and", "music on one page", MINE + "nas-mediacontrol"),
    ("filamind-iot", "nodes", "gold", "an IoT gateway", "for Odoo 19", DELTA + "filamind-iot"),
    ("filamind-iotbox", "box", "gold", "an Odoo IoT Box that", "takes your server URL", DELTA + "filamind-iotbox"),
    ("filamind-iot-proxy", "tunnel", "gold", "pairing, certificates", "and a reverse tunnel", DELTA + "filamind-iot-proxy"),
]
BUTTONS = [
    ("npuforge.org", "globe", "teal", "https://npuforge.org"),
    ("Ready images", "disc", "green", "https://npuforge.org/build/"),
    ("User guide", "book", "gold", "https://npuforge.org/docs/guide/step-by-step/"),
    ("YouTube", "play", "orange", "https://www.youtube.com/@npuforge"),
    ("Discussions", "chat", "blue", MINE + "os-xgs-npu/discussions"),
    ("Sponsor", "heart", "orange", "https://github.com/sponsors/AbdelmonemAwad"),
]
VIDEOS = [
    ("evenings", "Two years of evenings, the story of the project", "https://www.youtube.com/watch?v=dABSIGbQ5IE"),
    ("first-beta", "The first beta of OPNsense on Sophos XGS, and OPNsense in Arabic", "https://www.youtube.com/watch?v=7RAb6eiNvtw"),
    ("user-guide", "The user guide, every page explained", "https://www.youtube.com/watch?v=uOoiefU1Il4"),
]

# what a visitor can do for the work, free of charge
SUPPORT = [
    ("subscribe", "bell", "orange", "Follow along on YouTube", "Guides, releases and real measurements.", "Subscribing is free and supports the work.",
     "Subscribe", "https://www.youtube.com/@npuforge?sub_confirmation=1"),
    ("star", "star", "gold", "Star what helped you", "If one of these projects was useful", "to you, a star helps others find it.",
     "Star", "https://github.com/AbdelmonemAwad?tab=repositories"),
]


def head(w, h, label, icon=""):
    extra = EXTRA if re.search("needle|turn|ring", icon) else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{html.escape(label)}"><style>{CSS}{extra}</style>'


def text(x, y, s, size, weight, fill, anchor=""):
    return f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" fill="{fill}"{anchor}>{s}</text>'


def icon(name, x, y, size, colour):
    return f'<g transform="translate({x} {y}) scale({size / 24:.3f})" class="i" stroke="{colour}" color="{colour}">{ICONS[name]}</g>'


def tile(file, prefix, name, ic, colour, one, two, order):
    for theme, t in THEMES.items():
        c, w, h = t[colour], 136, 98
        out = head(w, h, f"{prefix}{name}: {one} {two}", ICONS[ic])
        out += f'<defs><linearGradient id="b" x2="0" y2="1"><stop stop-color="{t["b"]}"/><stop offset="1" stop-color="{t["a"]}"/></linearGradient></defs>'
        box = 'x=".75" y=".75" width="134.5" height="96.5" rx="9"'
        out += f'<rect {box} fill="url(#b)" stroke="{t["line"]}" stroke-width="1.2"/>'
        # a light that runs round each card in turn, so that it crosses the whole field
        out += f'<rect class="w" {box} pathLength="1" fill="none" stroke="{c}" stroke-width="1.6" style="animation-delay:{order * .22:g}s"/>'
        out += f'<rect x="10" y="10" width="28" height="28" rx="7" fill="{c}" fill-opacity=".13"/>' + icon(ic, 14, 14, 20, c)
        label = (f'<tspan fill="{t["mut"]}" font-weight="500">{prefix}</tspan>' if prefix else "") + name
        size = 12.4 if len(prefix + name) < 17 else 11.8
        out += text(10, 56, label, size, 700, t["fg"]) + text(10, 73, html.escape(one, quote=False), 10.8, 400, t["sub"]) + text(10, 87, html.escape(two, quote=False), 10.8, 400, t["sub"]) + "</svg>"
        (OUT / f"{file}-{theme}.svg").write_text(out, encoding="utf-8", newline="\n")


def button(file, name, ic, colour, order):
    for theme, t in THEMES.items():
        c = t[colour]
        box = 'x=".75" y=".75" width="134.5" height="34.5" rx="8"'
        out = head(136, 36, name, ICONS[ic]) + f'<rect {box} fill="{t["b"]}" stroke="{t["line"]}" stroke-width="1.2"/>'
        out += f'<rect class="w" {box} pathLength="1" fill="none" stroke="{c}" stroke-width="1.6" style="animation-delay:{order * .3:g}s"/>'
        out += icon(ic, 12, 9, 18, c) + text(39, 22.6, name, 13, 600, t["fg"]) + "</svg>"
        (OUT / f"{file}-{theme}.svg").write_text(out, encoding="utf-8", newline="\n")


def key(file, groups, wide, narrow):
    """The groups of a field of cards and their colours, over the field."""
    for theme, t in THEMES.items():
        for suffix, w, h, at, size in (("", 838, 30, wide, 14), ("-narrow", 276, 52 if len(groups) > 3 else 30, narrow, 12)):
            out = head(w, h, ", ".join(n for n, _, _ in groups))
            for i, ((n, c, count), (x, y)) in enumerate(zip(groups, at)):
                out += f'<rect class="h o" style="animation-delay:{i * .4:g}s;animation-duration:3.2s" x="{x + 1}" y="{y - 5}" width="10" height="10" rx="3" fill="{t[c]}"/>'
                out += text(x + 18, y + 4.8, f'{n} <tspan fill="{t["mut"]}" font-weight="400">{count}</tspan>', size, 600, t["fg"])
            (OUT / f"{file}{suffix}-{theme}.svg").write_text(out + "</svg>", encoding="utf-8", newline="\n")


def video(file, title, order):
    jpg = base64.b64encode((HERE / f"assets/videos/{file}.jpg").read_bytes()).decode()
    out = head(276, 156, title) + '<defs><clipPath id="c"><rect width="276" height="156" rx="9"/></clipPath></defs><g clip-path="url(#c)">'
    out += f'<image href="data:image/jpeg;base64,{jpg}" width="276" height="156" preserveAspectRatio="xMidYMid slice"/></g>'
    out += '<rect x=".75" y=".75" width="274.5" height="154.5" rx="8.500" fill="none" stroke="#6e7781" stroke-opacity=".6" stroke-width="1.5"/>'
    out += f'<rect class="w" x=".75" y=".75" width="274.5" height="154.5" rx="8.500" pathLength="1" fill="none" stroke="#f08a4b" stroke-width="2.2" style="animation-delay:{order * .9:g}s"/>'
    out += f'<g class="h" style="transform-origin:246px 126px;animation-duration:2.6s;animation-delay:{-order * .5:g}s"><circle cx="246" cy="126" r="17" fill="#0d1117" fill-opacity=".82" stroke="#fff" stroke-width="1.5"/><path d="M241 118.500v15l12-7.500z" fill="#fff"/></g></svg>'
    (OUT / f"video-{file}.svg").write_text(out, encoding="utf-8", newline="\n")


def call(file, ic, colour, title, one, two, action, order):
    """A wide card with a button, and the same card for a phone."""
    for theme, t in THEMES.items():
        c, ink = t[colour], t["well"] if theme == "dark" else "#ffffff"
        for suffix, w, h, x, y, bx, by, big in (("", 416, 96, 72, 58, 304, 15, 44), ("-narrow", 308, 138, 14, 66, 198, 15, 34)):
            box = f'x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10"'
            out = head(w, h, f"{title}. {one} {two}", ICONS[ic])
            out += f'<defs><linearGradient id="b" x2="0" y2="1"><stop stop-color="{t["b"]}"/><stop offset="1" stop-color="{t["a"]}"/></linearGradient></defs>'
            out += f'<rect {box} fill="url(#b)" stroke="{t["line"]}" stroke-width="1.2"/>'
            out += f'<rect class="w" {box} pathLength="1" fill="none" stroke="{c}" stroke-width="2" style="animation-delay:{order * 1.6:g}s"/>'
            out += f'<rect x="14" y="14" width="{big}" height="{big}" rx="9" fill="{c}" fill-opacity=".14"/>' + icon(ic, 14 + big * .2, 14 + big * .2, big * .6, c)
            if suffix:
                # the button goes under the text, where a thumb finds it
                bx, by, head_x, head_y = 14, 99, 58, 37
            else:
                head_x, head_y = 72, 34
            out += text(head_x, head_y, title, 17, 700, t["fg"]) + text(x, y, one, 13.5, 400, t["sub"]) + text(x, y + 18, two, 13.5, 400, t["sub"])
            bw = 96 if not suffix else 280
            out += f'<rect x="{bx}" y="{by}" width="{bw}" height="{28 if not suffix else 26}" rx="{14 if not suffix else 13}" fill="{c}"/>'
            out += text(bx + bw / 2, by + (18.8 if not suffix else 17.6), action, 13, 700, ink, ' text-anchor="middle"') + "</svg>"
            (OUT / f"{file}{suffix}-{theme}.svg").write_text(out, encoding="utf-8", newline="\n")


def four(file, width, alt):
    wide, end = "(min-width: 641px) and ", '">'
    rows = [f'<source media="{m}(prefers-color-scheme: {t})" srcset="assets/tiles/{file}{s}-{t}.svg{end}' for m, s in ((wide, ""), ("", "-narrow")) for t in ("dark", "light")]
    return f'<picture>{"".join(rows)}<img src="assets/tiles/{file}-light.svg" width="{width}" alt="{html.escape(alt)}"></picture>'


def pair(file, width, alt):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tiles/{file}-dark.svg">'
            f'<img src="assets/tiles/{file}-light.svg" width="{width}" alt="{html.escape(alt)}"></picture>')


def put(name, lines):
    text_ = README.read_text(encoding="utf-8")
    start, end = f"<!-- {name} starts -->", f"<!-- {name} ends -->"
    assert text_.count(start) == 1 and text_.count(end) == 1, name
    block = '<p align="center">\n' + "\n".join(lines) + "\n</p>"
    README.write_text(re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: f"{start}\n{block}\n{end}", text_, flags=re.S), encoding="utf-8", newline="\n")


def main():
    for old in OUT.glob("*.svg"):
        old.unlink()
    rows = []
    for i, (name, ic, group, one, two) in enumerate(PLUGINS):
        tile("os-" + name, "os-", name, ic, GROUPS[group][1], one, two, i % 6 + i // 6)
        rows.append(f'<a href="{MINE}os-{name}">{pair("os-" + name, 136, f"os-{name}: {one} {two}")}</a>')
    tile("all-plugins", "", "All plugins", "grid", "blue", "a page for each one,", "on npuforge.org", 8)
    rows.append(f'<a href="https://npuforge.org/plugins/">{pair("all-plugins", 136, "All plugins: a page for each one, on npuforge.org")}</a>')
    put("plugins", rows)
    key("key", [(n, c, sum(p[2] == i for p in PLUGINS)) for i, (n, c) in enumerate(GROUPS)], [(0, 15), (208, 15), (368, 15), (572, 15)], [(0, 14), (146, 14), (0, 38), (146, 38)])

    rows = []
    for i, (name, ic, colour, one, two, url) in enumerate(OTHERS):
        tile(name.lower() if name != "FilaMind" else "filamind", "", name, ic, colour, one, two, i % 6 + i // 6)
        rows.append(f'<a href="{url}">{pair("filamind" if name == "FilaMind" else name, 136, f"{name}: {one} {two}")}</a>')
    put("others", rows)
    key("key-others", [(n, c, sum(o[2] == c for o in OTHERS)) for n, c in (("Klipper printers", "orange"), ("Synology NAS", "blue"), ("Odoo", "gold"))], [(0, 15), (208, 15), (368, 15)], [(0, 15), (122, 15), (220, 15)])

    rows = []
    for i, (name, ic, colour, url) in enumerate(BUTTONS):
        file = "go-" + name.lower().replace(" ", "-").replace(".", "-")
        button(file, name, ic, colour, i)
        rows.append(f'<a href="{url}">{pair(file, 136, name)}</a>')
    put("buttons", rows)

    rows = []
    for i, (file, title, url) in enumerate(VIDEOS):
        video(file, title, i)
        rows.append(f'<a href="{url}"><img src="assets/tiles/video-{file}.svg" width="276" alt="Video: {html.escape(title)}"></a>')
    put("videos", rows)

    rows = []
    for i, (file, ic, colour, title, one, two, action, url) in enumerate(SUPPORT):
        call(file, ic, colour, title, one, two, action, i)
        rows.append(f'<a href="{url}">{four(file, 416, f"{title}. {one} {two}")}</a>')
    put("support", rows)


if __name__ == "__main__":
    main()
