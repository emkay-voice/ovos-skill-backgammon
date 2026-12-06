# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The backgammon board from your side: the 24 long triangles numbered 1 to
24 (1 at the bottom right, next to the tray), your white checkers and
Emkay's red, the bar in the middle, the checkers borne off, the dice, and
how far each side has left to go. One plain SVG - 800 x 500 lying,
480 x 960 standing."""
from xml.sax.saxutils import escape

from .engine import EMKAY, YOU, pips, state

BG = "#12161c"
FONT = "font-family=\"DejaVu Sans, Arial, sans-serif\""
GOLD = "#ffd23f"
WOOD, FELT = "#5b3a1e", "#14532d"
TRI = ("#e7d3a8", "#9a3412")
CHECKER = {YOU: ("#f8f5ec", "#a8a29e"), EMKAY: ("#b91c1c", "#7f1d1d")}
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
        5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def _checker(x, y, r, who, mark=False):
    fill, rim = CHECKER[who]
    out = (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{rim}" stroke-width="{r * 0.14:.1f}"/>'
           f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.6:.1f}" fill="none" stroke="{rim}" stroke-opacity="0.6" stroke-width="{r * 0.08:.1f}"/>')
    if mark:
        out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 3:.1f}" fill="none" stroke="{GOLD}" stroke-width="3"/>'
    return out


def die(x, y, size, value):
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" rx="{size * 0.18:.1f}" fill="#fbfaf6" stroke="#c9c3b4" stroke-width="2"/>']
    for dx, dy in PIPS[value]:
        out.append(f'<circle cx="{x + size / 2 + dx * size * 0.27:.1f}" cy="{y + size / 2 + dy * size * 0.27:.1f}" r="{size * 0.1:.1f}" fill="#1b1b1f"/>')
    return "".join(out)


def board(g, x0, y0, w, h):
    bar_w, tray_w = w * 0.07, w * 0.08
    pw = (w - bar_w - tray_w) / 12
    r = min(pw * 0.46, h * 0.045)
    tri = h * 0.42
    last = g.get("last") or {}
    marks = [t for _, t in last.get("moves", [])] if last.get("who") == EMKAY else []

    def column(p):
        """The left edge of point p, and whether it is on the top row."""
        if p <= 6:
            return x0 + bar_w + 6 * pw + (6 - p) * pw, False
        if p <= 12:
            return x0 + (12 - p) * pw, False
        if p <= 18:
            return x0 + (p - 13) * pw, True
        return x0 + bar_w + 6 * pw + (p - 19) * pw, True

    out = [f'<rect x="{x0 - 10}" y="{y0 - 10}" width="{w + 20}" height="{h + 20}" rx="10" fill="{WOOD}"/>',
           f'<rect x="{x0}" y="{y0}" width="{w - tray_w}" height="{h}" fill="{FELT}"/>',
           f'<rect x="{x0 + 6 * pw:.1f}" y="{y0}" width="{bar_w:.1f}" height="{h}" fill="{WOOD}"/>',
           f'<rect x="{x0 + w - tray_w + 6:.1f}" y="{y0}" width="{tray_w - 6:.1f}" height="{h}" rx="6" fill="#3f2a17"/>']
    for p in range(1, 25):
        left, top = column(p)
        colour = TRI[p % 2]
        if top:
            pts = f"{left:.1f},{y0} {left + pw:.1f},{y0} {left + pw / 2:.1f},{y0 + tri:.1f}"
            ly = y0 + h * 0.5 - 6
        else:
            pts = f"{left:.1f},{y0 + h} {left + pw:.1f},{y0 + h} {left + pw / 2:.1f},{y0 + h - tri:.1f}"
            ly = y0 + h * 0.5 + 18
        out.append(f'<polygon points="{pts}" fill="{colour}"/>')
        out.append(f'<text x="{left + pw / 2:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="{max(10, pw * 0.36):.0f}" '
                   f'font-weight="bold" fill="#d9f99d" fill-opacity="0.9" {FONT}>{p}</text>')
        n = g["pts"][p]
        if not n:
            continue
        who = YOU if n > 0 else EMKAY
        count = abs(n)
        shown = min(count, 5)
        for k in range(shown):
            cy = (y0 + r + k * 2 * r) if top else (y0 + h - r - k * 2 * r)
            mark = p in marks and k == shown - 1
            out.append(_checker(left + pw / 2, cy, r * 0.95, who, mark))
        if count > 5:
            cy = (y0 + r + 4 * 2 * r) if top else (y0 + h - r - 4 * 2 * r)
            text = "#1b1b1f" if who == YOU else "#fff"
            out.append(f'<text x="{left + pw / 2:.1f}" y="{cy + r * 0.4:.1f}" text-anchor="middle" font-size="{r:.0f}" '
                       f'font-weight="bold" fill="{text}" {FONT}>{count}</text>')
    bx = x0 + 6 * pw + bar_w / 2
    for who, sign in ((YOU, 1), (EMKAY, -1)):
        for k in range(min(g["bar"][who], 4)):
            cy = y0 + h / 2 + sign * (r * 1.6 + k * 2 * r)
            out.append(_checker(bx, cy, r * 0.9, who))
        if g["bar"][who] > 4:
            out.append(f'<text x="{bx:.1f}" y="{y0 + h / 2 + sign * r * 9:.1f}" text-anchor="middle" font-size="{r:.0f}" fill="#fff" {FONT}>{g["bar"][who]}</text>')
    tx = x0 + w - tray_w / 2 + 3
    for who, top in ((YOU, False), (EMKAY, True)):
        n = g["off"][who]
        fill, rim = CHECKER[who]
        for k in range(n):
            yy = (y0 + 6 + k * (h * 0.45 / 15)) if top else (y0 + h - 6 - (k + 1) * (h * 0.45 / 15))
            out.append(f'<rect x="{tx - tray_w * 0.32:.1f}" y="{yy:.1f}" width="{tray_w * 0.64:.1f}" height="{h * 0.45 / 15 - 1.5:.1f}" rx="2" fill="{fill}" stroke="{rim}"/>')
    return "".join(out)


def info(g, words, x, y, w, size):
    p = words.get("panel", {})
    you, me = pips(state(g))
    out = []
    dice = g.get("dice") or (g.get("last") or {}).get("dice") or []
    if dice:
        for k, v in enumerate(dice):
            out.append(die(x + w / 2 - size - 6 + k * (size + 12), y, size, v))
    rows = [(EMKAY, p.get("emkay", "Emkay"), me, g["off"][EMKAY]), (YOU, p.get("you", "You"), you, g["off"][YOU])]
    for k, (who, name, left, off) in enumerate(rows):
        yy = y + size + 60 + k * 70
        out.append(_checker(x + 16, yy - 8, 14, who))
        out.append(f'<text x="{x + 40}" y="{yy}" font-size="22" font-weight="bold" fill="#e9edf5" {FONT}>{escape(name)}</text>')
        out.append(f'<text x="{x + w}" y="{yy}" text-anchor="end" font-size="22" font-weight="bold" fill="#e9edf5" {FONT}>{left}</text>')
        out.append(f'<text x="{x + 40}" y="{yy + 24}" font-size="15" fill="#a9b7d0" {FONT}>{escape(p.get("off_n", "off: {n}").format(n=off))}</text>')
    if g.get("over"):
        text, colour = p.get(g["over"], ""), GOLD if g["over"] == "won" else "#e9edf5"
    elif g.get("left"):
        text, colour = p.get("your_move", ""), "#a9b7d0"
    else:
        text, colour = p.get("your_roll", ""), "#a9b7d0"
    out.append(f'<text x="{x + w / 2}" y="{y + size + 230}" text-anchor="middle" font-size="22" font-weight="bold" '
               f'fill="{colour}" {FONT}>{escape(text)}</text>')
    return "".join(out)


def compose(g, words, title="BACKGAMMON", portrait=False):
    def head(x, y, anchor, size):
        return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="bold" letter-spacing="3" '
                f'fill="{GOLD}" {FONT}>{escape(title.upper())}</text>')
    if portrait:
        W, H = 480, 960
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
                 f'<rect width="{W}" height="{H}" fill="{BG}"/>', head(W / 2, 60, "middle", 30),
                 board(g, 22, 120, W - 44, 330), info(g, words, 40, 500, W - 80, 64), "</svg>"]
    else:
        W, H = 800, 500
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
                 f'<rect width="{W}" height="{H}" fill="{BG}"/>', board(g, 20, 30, 560, 440),
                 head(695, 58, "middle", 22), info(g, words, 610, 90, 170, 52), "</svg>"]
    return "".join(parts)
