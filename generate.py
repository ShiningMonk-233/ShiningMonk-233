#!/usr/bin/env python3
"""Draws the retro terminal SVGs in assets/. Edit the text below, then run: python3 generate.py"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent / "assets"
NAME = "SHININGMONK"
BOOT = [  # (label, value)
    ("USER", "ShiningMonk-233"),
    ("STATUS", "building"),
    ("HARDWARE", "Verilog / FPGA / UART"),
    ("SOFTWARE", "C / C++ / Python / ROS 2"),
]
PROJECTS = [  # (file, title, tag, description)
    ("terminal_to_verilog", "TERMINAL_TO_VERILOG", "VERILOG", "Type in a serial terminal, an FPGA parses it and replies"),
    ("pico_ws", "PICO_WS", "ROS 2", "Workspace for the e-Yantra Krishi Drone"),
    ("lam_research", "LAM_RESEARCH_2025", "SIMULATION", "DC traction motor with PWM control and fault feedback"),
]
BG, GREEN, DIM, AMBER = "#07130b", "#4dff88", "#2f9e57", "#ffb84d"
W = 860

FONT = {  # 5x7 pixel letters
    "S": "01111 10000 10000 01110 00001 00001 11110", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "11111 00100 00100 00100 00100 00100 11111", "N": "10001 11001 10101 10101 10011 10001 10001",
    "G": "01111 10000 10000 10111 10001 10001 01111", "M": "10001 11011 10101 10101 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110", "K": "10001 10010 10100 11000 10100 10010 10001",
}


def pixels(text, x, y, s):
    d = "".join(
        f"M{x + (i * 6 + c) * s} {y + r * s}h{s - 1}v{s - 1}h-{s - 1}z"
        for i, ch in enumerate(text)
        for r, row in enumerate(FONT[ch].split())
        for c, bit in enumerate(row) if bit == "1")
    return f'<path d="{d}" fill="{GREEN}"/>'


def page(h, title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img">
<title>{escape(title)}</title>
<style>
text{{font-family:ui-monospace,Menlo,Consolas,"DejaVu Sans Mono",monospace;font-size:20px;fill:{GREEN};white-space:pre}}
.dim{{fill:{DIM}}} .amber{{fill:{AMBER}}}
@keyframes show{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes blink{{50%{{opacity:0}}}}
.line{{animation:show .01s both}}
.cursor{{animation:blink 1.1s steps(1) infinite}}
@media (prefers-reduced-motion:reduce){{.line,.cursor{{animation:none}}}}
</style>
<defs><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern></defs>
<rect x="2" y="2" width="{W - 4}" height="{h - 4}" rx="12" fill="{BG}" stroke="{DIM}" stroke-width="2"/>
{body}
<rect x="2" y="2" width="{W - 4}" height="{h - 4}" rx="12" fill="url(#scan)"/>
</svg>
'''


def header():
    size = 11
    x = (W - (len(NAME) * 6 - 1) * size) // 2
    out = ['<text class="dim" x="66" y="48">ROM CHECK ........ OK</text>', pixels(NAME, x, 78, size)]
    y = 210
    for i, (label, value) in enumerate(BOOT):
        out.append(f'<g class="line" style="animation-delay:{.5 + i * .45:.2f}s"><text class="dim" x="66" y="{y}">{escape(label)}</text>'
                   f'<text x="206" y="{y}">{escape(value)}</text></g>')
        y += 34
    out.append(f'<g class="line" style="animation-delay:{.5 + len(BOOT) * .45:.2f}s"><text class="amber" x="66" y="{y + 14}">READY.</text>'
               f'<rect class="cursor" x="146" y="{y - 3}" width="12" height="21" fill="{AMBER}"/></g>')
    return page(y + 44, "ShiningMonk-233, building", "\n".join(out))


def card(n, title, tag, desc):
    return page(100, title, f'''<text class="amber" x="28" y="43">{n:02}</text>
<text x="72" y="43" font-weight="bold">{escape(title)}</text>
<text class="amber" x="{W - 28}" y="43" text-anchor="end">[{escape(tag)}]</text>
<text class="dim" x="72" y="74" style="fill:#7fd69c">{escape(desc)}</text>''')


OUT.mkdir(exist_ok=True)
(OUT / "header.svg").write_text(header())
for n, (file, *rest) in enumerate(PROJECTS, 1):
    (OUT / f"{file}.svg").write_text(card(n, *rest))
