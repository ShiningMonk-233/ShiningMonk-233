#!/usr/bin/env python3
"""Draws every SVG in assets/. Edit the text or art below, then run: python3 generate.py"""
import json
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent / "assets"
NAME = "SHININGMONK"
TAGLINE = "FPGAS. DRONES. CHESS ROBOTS."
TOOLS = ["Verilog", "FPGA", "UART", "Linux", "C", "C++", "Python", "ROS 2"]
PROJECTS = [  # (file, title, tag, description)
    ("terminal_to_verilog", "TERMINAL_TO_VERILOG", "VERILOG", "Type in a serial terminal, an FPGA parses it and replies"),
    ("pico_ws", "PICO_WS", "ROS 2", "Workspace for the e-Yantra Krishi Drone"),
    ("robo_gambit", "ROBO_GAMBIT", "C++ / PYTHON", "Team chess engine and board vision for a robotics contest"),
]
GOAL = 500  # target contributions
STATS = json.loads((OUT.parent / "stats.json").read_text())  # written by update_stats.py
EXPLORE = ["RL in Robotics"]  # domains to explore next
BG, GREEN, SOFT, DIM, AMBER = "#07130b", "#4dff88", "#7fd69c", "#2f9e57", "#ffb84d"
OFF = "#173d26"
W = 860

FONT = {  # 5x7 pixel letters
    "S": "01111 10000 10000 01110 00001 00001 11110", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "11111 00100 00100 00100 00100 00100 11111", "N": "10001 11001 10101 10101 10011 10001 10001",
    "G": "01111 10000 10000 10111 10001 10001 01111", "M": "10001 11011 10101 10101 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110", "K": "10001 10010 10100 11000 10100 10010 10001",
    "0": "01110 10001 10011 10101 11001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00110 01000 10000 11111", "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "01110 10000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00001 01110",
}
COLORS = {"g": GREEN, "d": DIM, "a": AMBER, "w": "#e8fff0", "k": "#020604", "b": "#5aa9ff", "y": "#ffe07a"}
ICONS = {  # 12x12 pixel art, one letter per colour
    "Verilog": "............ ...ggggg.... ...g....g... gggg.....g.. ...g......g. ...g......gg ...g......gg ...g......g. gggg.....g.. ...g....g... ...ggggg.... ............",
    "FPGA": "..a..a..a... ..a..a..a... .ggggggggg.. agddddddg.aa .gdkkkkdg... .gdkaakdg... agdkaakdg.aa .gdkkkkdg... .gddddddg... .ggggggggg.. ..a..a..a... ..a..a..a...",
    "UART": "............ ............ ggg..ggg..gg ..g..g.g..g. ..g..g.g..g. ..g..g.g..g. ..g..g.g..g. ..gggg.gggg. ............ a.aa.a..aa.a ............ ............",
    "Linux": "....kkkk.... ...kkkkkk... ...kwkkwk... ...kkaakk... ...kaaaak... ..kkwwwwkk.. ..kwwwwwwk.. .kkwwwwwwkk. .kkwwwwwwkk. ..kwwwwwwk.. .aaakwwkaaa. .aaaa..aaaa.",
    "C": "............ ...bbbbbb... ..bbbbbbbb.. .bbb....bbb. .bb......bb. .bb......... .bb......... .bb......bb. .bbb....bbb. ..bbbbbbbb.. ...bbbbbb... ............",
    "C++": "............ .bbbbb...... bbbbbbb..... bb...bb..... bb.....a..a. bb....aaaaaa bb.....a..a. bb.......... bb...bb..... bbbbbbb..... .bbbbb...... ............",
    "Python": "...bbbbb.... ..bbwbbbb... ..bbbbbbb... ......bbb... .bbbbbbbb.yy bbbbbbbb.yyy bbb.yyyyyyyy bb.yyyyyyyy. ...yyy...... ...yyyyyyy.. ...yyyywyy.. ....yyyyy...",
    "ROS 2": "............ .gg..gg..gg. .gg..gg..gg. ............ ............ .gg..gg..gg. .gg..gg..gg. ............ ............ .gg..gg..gg. .gg..gg..gg. ............",
}


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'


def text(x, y, s, cls="", extra=""):
    return f'<text x="{x}" y="{y}" class="{cls}" {extra}>{escape(s)}</text>'


def page(h, title, body, css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img">
<title>{escape(title)}</title>
<style>
text{{font-family:ui-monospace,Menlo,Consolas,"DejaVu Sans Mono",monospace;font-size:20px;fill:{GREEN};white-space:pre}}
.dim{{fill:{DIM}}} .soft{{fill:{SOFT}}} .amber{{fill:{AMBER}}} .bold{{font-weight:bold}} .mid{{text-anchor:middle}} .end{{text-anchor:end}}
@keyframes blink{{50%{{opacity:0}}}}
.blink{{animation:blink 1.1s steps(1) infinite}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".28"/></pattern>
<clipPath id="frame"><rect x="2" y="2" width="{W - 4}" height="{h - 4}" rx="12"/></clipPath></defs>
<g clip-path="url(#frame)">{rect(0, 0, W, h, BG)}
{body}
{rect(0, 0, W, h, "url(#scan)")}</g>
<rect x="2" y="2" width="{W - 4}" height="{h - 4}" rx="12" fill="none" stroke="{DIM}" stroke-width="2"/>
</svg>
'''


def hero():
    """Night-time desk. Drawn on a 172x104 grid, scaled up 5x."""
    r, o = rect, []
    o.append(r(0, 0, 172, 80, "#0b1c16"))
    for i, ch in enumerate(NAME):  # name, with a drop shadow
        for y, row in enumerate(FONT[ch].split()):
            for x, bit in enumerate(row):
                if bit == "1":
                    px, py = 21 + (i * 6 + x) * 2, 7 + y * 2
                    o.insert(1, r(px + 1, py + 1, 2, 2, "#1d6b3a"))
                    o.append(r(px, py, 2, 2, GREEN))
    # window: sky, moon, stars, hills
    o += [r(10, 37, 34, 29, "#3b2f2a"), r(12, 39, 30, 25, "#101d3d"), r(32, 42, 5, 7, "#ffe9b0"), r(31, 43, 7, 5, "#ffe9b0"), r(33, 44, 1, 1, "#d9bd7c"), r(35, 46, 1, 1, "#d9bd7c")]
    for i, (x, y) in enumerate([(15, 42), (21, 45), (26, 41), (18, 50), (28, 51), (39, 53), (14, 55)]):
        o.append(r(x, y, 1, 1, "#fff", f'class="star" style="animation-delay:-{i * .7:.1f}s"'))
    o += [r(12, 60, 30, 4, "#0d2b22"), r(15, 58, 9, 2, "#0d2b22"), r(29, 57, 10, 3, "#0d2b22"), r(26, 39, 1, 25, "#3b2f2a"), r(12, 51, 30, 1, "#3b2f2a"), r(8, 66, 38, 2, "#574439")]
    # monitors
    widths = [11, 18, 7, 14, 21, 9, 16, 12, 19, 6]
    for n, (mx, color, secs) in enumerate([(54, GREEN, 9), (92, AMBER, 13)]):
        o += [r(mx, 37, 36, 32, "#b9b39b"), r(mx, 67, 36, 2, "#857f6a"), r(mx + 3, 40, 30, 23, "#04140a"), r(mx + 30, 65, 2, 1, GREEN), r(mx + 12, 69, 12, 5, "#857f6a"), r(mx + 7, 74, 22, 3, "#b9b39b")]
        o.append(f'<clipPath id="m{n}"><rect x="{mx + 3}" y="41" width="30" height="21"/></clipPath><g clip-path="url(#m{n})"><g class="scroll" style="animation-duration:{secs}s">')
        for i in range(20):  # list repeats after 10 lines so the scroll loops cleanly
            k = (i + n * 3) % 10
            o.append(r(mx + 5 + (k % 3) * 3, 41 + i * 3, widths[k], 1, color if k % 4 else "#e8fff0"))
        o.append("</g></g>")
    # desk
    o += [r(0, 77, 172, 4, "#8a5a3a"), r(0, 81, 172, 23, "#4d3022"), r(0, 81, 172, 1, "#2f1c14"), r(12, 87, 30, 12, "#5d3b2a"), r(25, 92, 4, 1, AMBER), r(138, 87, 26, 12, "#5d3b2a"), r(149, 92, 4, 1, AMBER)]
    # mug and steam
    o += [r(42, 71, 6, 6, "#d8574a"), r(48, 72, 2, 1, "#d8574a"), r(49, 73, 1, 2, "#d8574a"), r(48, 75, 2, 1, "#d8574a")]
    o += [r(43, 67, 1, 2, "#cfe", 'class="steam"'), r(46, 65, 1, 3, "#cfe", 'class="steam" style="animation-delay:-1.2s"')]
    # FPGA board
    o += [r(134, 69, 26, 8, "#1c6b3c"), r(134, 76, 26, 1, "#114526"), r(143, 71, 6, 4, "#0a0f0c"), r(144, 72, 2, 1, "#5b6b61"), r(132, 71, 3, 3, "#c9ced1")]
    for i in range(4):
        o.append(r(151 + i * 2, 71, 1, 1, "#ff5a4d", f'class="led" style="animation-delay:-{i * .55:.2f}s"'))
        o.append(r(151 + i * 2, 74, 1, 1, "#d6d6d6"))
    # drone
    o.append('<g class="drone">')
    o += [r(143, 47, 12, 4, "#dfe7e2"), r(146, 45, 6, 2, "#9fb0a6"), r(137, 46, 24, 1, "#9fb0a6"), r(138, 43, 1, 3, "#9fb0a6"), r(159, 43, 1, 3, "#9fb0a6"), r(148, 51, 2, 2, "#20302a"), r(144, 48, 1, 1, "#ff5a4d", 'class="led"'), r(153, 48, 1, 1, GREEN), r(143, 51, 1, 3, "#9fb0a6"), r(154, 51, 1, 3, "#9fb0a6")]
    for x in (134, 155):
        o += [r(x, 42, 9, 1, "#e8fff0", 'class="prop"'), r(x + 3, 42, 3, 1, "#e8fff0")]
    o.append("</g>")
    # coder, seen from behind
    skin, hair, hoodie = "#c98d64", "#2a1a18", "#3a6ea5"
    o += ['<g class="head">', r(83, 51, 16, 13, hair), r(85, 49, 12, 2, hair), r(87, 48, 4, 1, hair), r(84, 64, 14, 2, hair), r(87, 66, 8, 4, skin),
          r(83, 48, 16, 1, AMBER), r(82, 49, 2, 5, AMBER), r(98, 49, 2, 5, AMBER), r(80, 54, 4, 8, AMBER), r(98, 54, 4, 8, AMBER), r(81, 55, 1, 6, "#b3752a"), r(100, 55, 1, 6, "#b3752a"), "</g>"]
    o += [r(80, 69, 22, 2, hoodie), r(76, 71, 30, 4, hoodie), r(73, 75, 36, 29, hoodie), r(84, 69, 14, 4, "#2b5480"), r(86, 73, 10, 2, "#2b5480")]
    o += [r(69, 78, 5, 9, hoodie), r(108, 78, 5, 9, hoodie), r(66, 76, 5, 4, skin, 'class="hand"'), r(111, 76, 5, 4, skin, 'class="hand" style="animation-delay:-.2s"')]
    o += [r(77, 86, 28, 18, "#1b2430"), r(79, 84, 24, 2, "#1b2430"), r(80, 88, 22, 1, "#2f3d4f"), r(80, 92, 22, 1, "#2f3d4f"), r(80, 96, 22, 1, "#2f3d4f")]
    body = f'<g transform="scale(5)" shape-rendering="crispEdges">{"".join(o)}</g>' + text(W // 2, 148, TAGLINE, "amber mid bold")
    return page(520, f"{NAME}: {TAGLINE}", body, '''
@keyframes scroll{to{transform:translateY(-30px)}} .scroll{animation:scroll 9s steps(30) infinite}
@keyframes tw{50%{opacity:.2}} .star{animation:tw 4s ease-in-out infinite}
@keyframes steam{from{transform:translateY(2px);opacity:0}40%{opacity:.6}to{transform:translateY(-4px);opacity:0}} .steam{animation:steam 2.6s linear infinite}
@keyframes led{50%{opacity:.15}} .led{animation:led 1.6s steps(1) infinite}
@keyframes hover{50%{transform:translateY(-3px)}} .drone{animation:hover 3.2s ease-in-out infinite}
@keyframes prop{50%{opacity:.25}} .prop{animation:prop .5s linear infinite}
@keyframes nod{50%{transform:translateY(1px)}} .head{animation:nod 1.2s steps(1) infinite}
@keyframes tap{50%{transform:translateY(-1px)}} .hand{animation:tap .5s steps(1) infinite}''')


def uart_demo():
    """Replays a terminal_to_verilog session: replies and LEDs follow rtl/top.v."""
    total, t, y = 15.0, 0.6, 92
    css, body, marks = [], [], []
    count = 0

    def timed(spans):  # opacity 1 during the given (start, end) spans, else 0
        nonlocal count
        count += 1
        keys = ["0%{opacity:0}"]
        for a, b in spans:
            keys += [f"{a / total * 100:.2f}%{{opacity:1}}", f"{b / total * 100:.2f}%{{opacity:0}}"]
        css.append(f"@keyframes k{count}{{{''.join(keys)}}} .k{count}{{animation:k{count} {total}s steps(1) infinite}}")
        return f"k{count}"

    end = total - .6
    rx, tx, on, run = [], [], None, None
    body.append(text(36, y, "FPGA ready", "soft " + timed([(t, end)])))
    tx.append((t, t + .3))
    t += .6
    for cmd, reply in [("led on", "OK: LED ON"), ("run", "OK: RUN"), ("status", "LED=1 RUN=1")]:
        y += 30
        body.append(text(36, y, ">", timed([(t, end)])))
        t += .7
        for i, ch in enumerate(cmd):
            if ch != " ":
                body.append(text(60 + i * 12.04, y, ch, timed([(t, end)])))
            rx.append(t)
            t += .17
        t += .25
        rx.append(t)
        if cmd == "led on":
            on = t
        if cmd == "run":
            run = t
        y += 30
        body.append(text(36, y, reply, "soft " + timed([(t + .1, end)])))
        tx.append((t, t + .35))
        t += .7
    beats = []
    b = run + .25
    while b + .25 < end:
        beats.append((b, b + .25))
        b += .5
    leds = [("LD0", "LED ON", [(on, end)]), ("LD1", "RUN", beats),
            ("LD2", "RX", list(zip(rx[::2], rx[1::2] + [end]))), ("LD3", "TX", tx)]
    body = [rect(0, 0, W, 44, "#0e2416"), text(24, 29, "/dev/ttyUSB1  9600 8N1", "dim"), text(W - 24, 29, "BASYS 3", "amber end"), rect(560, 44, 2, 260, OFF)] + body
    for i, (name, label, spans) in enumerate(leds):
        ly = 92 + i * 52
        body += [text(596, ly + 7, name, "dim"), rect(660, ly - 14, 28, 28, "#3a1512", 'rx="4"'),
                 rect(660, ly - 14, 28, 28, "#ff5a4d", f'rx="4" class="{timed(spans)}"'), text(710, ly + 7, label, "soft")]
    # real 8N1 waveform for "run": start bit, 8 data bits LSB first, stop bit
    bit, x, hi, lo = 24, 84, 346, 386
    path = f"M{x} {hi}h{bit}"
    x += bit
    marks.append(text(36, 373, "RX", "dim"))
    level = 1
    for ch in "run":
        marks.append(text(x + 5 * bit, 420, f"'{ch}' 0x{ord(ch):02X}", "amber mid"))
        marks.append(rect(x, 336, 1, 60, DIM))
        for v in [0] + [ord(ch) >> i & 1 for i in range(8)] + [1]:
            if v != level:
                path += f"V{hi if v else lo}"
                level = v
            path += f"h{bit}"
        x += 10 * bit
    marks.append(rect(x, 336, 1, 60, DIM))
    body += [rect(0, 304, W, 2, OFF)] + marks + [f'<path d="{path}" pathLength="100" fill="none" stroke="{GREEN}" stroke-width="3" class="wave"/>']
    css.append("@keyframes draw{0%{stroke-dashoffset:100}60%,100%{stroke-dashoffset:0}} .wave{stroke-dasharray:100;animation:draw 7.5s linear infinite}")
    return page(442, "UART session with terminal_to_verilog on an FPGA", "\n".join(body), "\n".join(css))


def tools():
    out = []
    for i, name in enumerate(TOOLS):
        x, y = 24 + (i % 4) * 206, 24 + (i // 4) * 96
        out.append(rect(x, y, 194, 84, "#0e2416", f'stroke="{OFF}" stroke-width="2"'))
        out += [rect(x + 16 + c * 4, y + 18 + r * 4, 4, 4, COLORS[p], 'shape-rendering="crispEdges"')
                for r, row in enumerate(ICONS[name].split()) for c, p in enumerate(row) if p != "."]
        out.append(text(x + 80, y + 49, name))
    return page(228, "Tools: " + ", ".join(TOOLS), "\n".join(out))


def card(n, title, tag, desc):
    return page(100, title, text(28, 43, f"{n:02}", "amber") + text(72, 43, title, "bold")
                + text(W - 28, 43, f"[{tag}]", "amber end") + text(72, 74, desc, "soft"))


def goal():
    """Big number counts down to 0 as contributions land."""
    year, done, total = STATS["goal_year"], STATS["year"], STATS["total"]
    left = max(GOAL - done, 0)
    size, digits = 12, str(left)
    art = [rect(40 + (i * 6 + c) * size, 34 + r * size, size, size, AMBER, 'shape-rendering="crispEdges"')
           for i, ch in enumerate(digits) for r, row in enumerate(FONT[ch].split()) for c, bit in enumerate(row) if bit == "1"]
    x = 40 + len(str(GOAL)) * 6 * size + 32
    status = "contributions to go" if left else "QUEST COMPLETE"
    cells, lit = 25, min(done * 25 // GOAL, 25)  # progress bar
    bar = [rect(40 + i * 31.4, 144, 26, 16, GREEN if i < lit else OFF) for i in range(cells)]
    return page(184, f"{year} goal: {done} of {GOAL} contributions done, {left} to go. {total} contributions in total.",
                "".join(art) + text(x, 56, f"MAIN QUEST {year}", "dim") + text(x, 88, status, "bold")
                + text(x, 118, f"{done} / {GOAL} done", "soft")
                + text(W - 40, 56, "ALL-TIME", "dim end") + text(W - 40, 88, f"{total} contributions", "amber bold end") + "".join(bar))


def explore():
    out = []
    for i, name in enumerate(EXPLORE):
        y = 52 + i * 44
        out += [rect(30, y - 11, 20, 14, AMBER), rect(34, y - 19, 3, 8, AMBER), rect(43, y - 19, 3, 8, AMBER),
                rect(34, y - 21, 12, 3, AMBER), rect(38, y - 7, 4, 6, BG),  # padlock
                text(72, y, name, "bold"), text(W - 46, y, "COMING SOON", "amber end"),
                rect(W - 38, y - 15, 10, 18, AMBER, 'class="blink"')]
    return page(46 + len(EXPLORE) * 44, "Coming soon: " + ", ".join(EXPLORE), "".join(out))


def footer():
    css = ["@keyframes tick{0%{opacity:1}10%,100%{opacity:0}} .n{opacity:0;animation:tick 10s steps(1) infinite}"]
    digits = "".join(text(484, 48, str(9 - i), "amber bold n" + (" first" if i == 0 else ""), f'style="animation-delay:{i}s"') for i in range(10))
    css.append("@media (prefers-reduced-motion:reduce){.first{opacity:1}}")
    return page(108, "Continue? Insert coin", text(W // 2 - 20, 48, "CONTINUE?", "bold mid") + digits
                + text(W // 2, 82, "INSERT COIN", "amber mid blink"), "\n".join(css))


OUT.mkdir(exist_ok=True)
(OUT / "hero.svg").write_text(hero())
(OUT / "uart.svg").write_text(uart_demo())
(OUT / "tools.svg").write_text(tools())
(OUT / "goal.svg").write_text(goal())
(OUT / "explore.svg").write_text(explore())
(OUT / "footer.svg").write_text(footer())
for n, (file, *rest) in enumerate(PROJECTS, 1):
    (OUT / f"{file}.svg").write_text(card(n, *rest))
