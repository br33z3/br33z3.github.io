"""Render a dark-theme SVG diagram for an article from a JSON spec.

Usage: python scripts/new-diagram.py spec.json [spec2.json ...]

Spec: {"file": "<slug>-attack-chain", "type": "flow|timeline|bars|stats",
       "title": "...", "note": "Data: ...", "items": [...]}
  flow     items: {"label": "...", "detail": "..."}            2-8 items
  timeline items: {"when": "...", "label": "..."}              2-6 items
  bars     items: {"label": "...", "value": 12.5, "display": "12.5%"}  2-7 items
  stats    items: {"value": "4,200", "label": "..."}           2-4 items
Text that does not fit raises an error: shorten it and run again.
"""
import json
import os
import sys
import textwrap
from xml.sax.saxutils import escape

W, H = 1200, 675
BG, GREEN, WHITE, GREY, LINE, BOX = "#0d0d0d", "#b5e853", "#f0f0f0", "#969696", "#3a3a3a", "#161616"
FONT = "Segoe UI, Arial, sans-serif"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "images", "experimental")


class Fit(Exception):
    pass


def chars(width, size):
    return max(1, int(width / (0.56 * size)))


def wrap(text, width, size, max_lines, what):
    for word in text.split():
        if len(word) > chars(width, size):
            raise Fit(f"{what}: word '{word}' is too long")
    lines = textwrap.wrap(text, chars(width, size)) or [""]
    if len(lines) > max_lines:
        raise Fit(f"{what}: '{text}' needs {len(lines)} lines, only {max_lines} fit; shorten it")
    return lines


def text(x, y, s, size, fill=WHITE, weight="normal", anchor="start"):
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(s)}</text>')


def lines(x, y, rows, size, fill=WHITE, weight="normal", anchor="start"):
    return [text(x, y + i * size * 1.25, r, size, fill, weight, anchor) for i, r in enumerate(rows)]


def flow(items):
    n = len(items)
    if not 2 <= n <= 8:
        raise Fit("flow needs 2-8 items")
    if n <= 4:
        try:
            return flow_at(items, 190, 520)
        except Fit:
            pass
    return flow_at(items, 120, 600)


def flow_at(items, top, bottom):
    n = len(items)
    cols = n if n <= 4 else (n + 1) // 2
    rows = 1 if n <= 4 else 2
    gap = 36
    bw = (W - 80 - gap * (cols - 1)) / cols
    bh = (bottom - top - (rows - 1) * 30) / rows
    out = []
    for i, it in enumerate(items):
        r, c = divmod(i, cols)
        x, y = 40 + c * (bw + gap), top + r * (bh + 30)
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="10" fill="{BOX}" stroke="{LINE}" stroke-width="2"/>')
        out.append(text(x + 18, y + 40, f"{i + 1:02d}", 24, GREEN, "bold"))
        lab = wrap(it["label"], bw - 36, 25, 3, f"item {i + 1} label")
        out += lines(x + 18, y + 78, lab, 25, WHITE, "bold")
        dy = y + 78 + len(lab) * 25 * 1.25 + 8
        room = int((y + bh - 14 - dy) / (20 * 1.25)) + 1
        if it.get("detail"):
            det = wrap(it["detail"], bw - 36, 20, max(room, 0), f"item {i + 1} detail")
            out += lines(x + 18, dy, det, 20, GREY)
        if c < cols - 1 and i < n - 1:
            ax, ay = x + bw + 6, y + bh / 2
            out.append(f'<path d="M{ax:.0f} {ay:.0f} h{gap - 16} m-9 -8 l9 8 l-9 8" fill="none" stroke="{GREEN}" stroke-width="3"/>')
    return out


def timeline(items):
    n = len(items)
    if not 2 <= n <= 6:
        raise Fit("timeline needs 2-6 items")
    top, bottom = 130, 600
    step = (bottom - top) / n
    out = [f'<line x1="300" y1="{top:.0f}" x2="300" y2="{bottom - step / 2 + 10:.0f}" stroke="{LINE}" stroke-width="3"/>']
    for i, it in enumerate(items):
        y = top + i * step + 14
        if len(it["when"]) > 16:
            raise Fit(f"item {i + 1} when: max 16 characters")
        out.append(text(272, y + 8, it["when"], 24, GREEN, "bold", "end"))
        out.append(f'<circle cx="300" cy="{y:.0f}" r="9" fill="{GREEN}"/>')
        max_lines = max(1, int((step - 10) / (25 * 1.25)))
        out += lines(336, y + 8, wrap(it["label"], W - 336 - 40, 25, max_lines, f"item {i + 1} label"), 25)
    return out


def bars(items):
    n = len(items)
    if not 2 <= n <= 7:
        raise Fit("bars needs 2-7 items")
    top, bottom = 125, 600
    step = (bottom - top) / n
    bh = min(46, step - 18)
    peak = max(float(it["value"]) for it in items) or 1
    out = []
    for i, it in enumerate(items):
        y = top + i * step + (step - bh) / 2
        if len(it["label"]) > 24:
            raise Fit(f"item {i + 1} label: max 24 characters")
        disp = str(it.get("display", it["value"]))
        if len(disp) > 14:
            raise Fit(f"item {i + 1} display: max 14 characters")
        bw = max(6, 560 * float(it["value"]) / peak)
        out.append(text(40, y + bh / 2 + 8, it["label"], 24))
        out.append(f'<rect x="390" y="{y:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="4" fill="{GREEN if i == 0 or it.get("accent") else "#5f7a2c"}"/>')
        out.append(text(390 + bw + 14, y + bh / 2 + 8, disp, 24, WHITE, "bold"))
    return out


def stats(items):
    n = len(items)
    if not 2 <= n <= 4:
        raise Fit("stats needs 2-4 items")
    gap = 36
    bw = (W - 80 - gap * (n - 1)) / n
    size = 84 if n <= 3 else 64
    out = []
    for i, it in enumerate(items):
        x = 40 + i * (bw + gap)
        if len(str(it["value"])) > chars(bw - 40, size):
            raise Fit(f"item {i + 1} value: too long for the tile")
        out.append(f'<rect x="{x:.0f}" y="150" width="{bw:.0f}" height="400" rx="10" fill="{BOX}" stroke="{LINE}" stroke-width="2"/>')
        out.append(text(x + bw / 2, 310, str(it["value"]), size, GREEN, "bold", "middle"))
        out += lines(x + bw / 2, 390, wrap(it["label"], bw - 40, 24, 5, f"item {i + 1} label"), 24, WHITE, "normal", "middle")
    return out


def render(path):
    with open(path, encoding="utf-8") as f:
        spec = json.load(f)
    name = spec["file"]
    if not name.replace("-", "").isalnum() or name != name.lower():
        raise Fit("file: lowercase letters, digits and hyphens only")
    title = spec["title"]
    if len(title) > 58:
        raise Fit("title: max 58 characters")
    note = spec.get("note", "")
    if len(note) > 80:
        raise Fit("note: max 80 characters")
    for s in json.dumps(spec):
        if ord(s) > 126:
            raise Fit("plain ASCII only")
    body = {"flow": flow, "timeline": timeline, "bars": bars, "stats": stats}[spec["type"]](spec["items"])
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" role="img">',
        f"<title>{escape(title)}</title>",
        f'<rect width="{W}" height="{H}" fill="{BG}"/>',
        f'<rect width="14" height="{H}" fill="{GREEN}"/>',
        text(40, 78, title, 36, WHITE, "bold"),
        *body,
        text(40, 648, note, 20, GREY),
        f'<text x="{W - 40}" y="648" font-size="22" fill="{GREEN}" font-weight="bold" text-anchor="end" font-family="Consolas, monospace">./br33z3</text>',
        "</svg>",
    ]
    out = os.path.normpath(os.path.join(OUT, name + ".svg"))
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(svg) + "\n")
    return out


if __name__ == "__main__":
    failed = False
    for p in sys.argv[1:]:
        try:
            print("ok", render(p))
        except (Fit, KeyError, ValueError) as e:
            failed = True
            print(f"ERROR {p}: {e}")
    sys.exit(1 if failed else 0)
