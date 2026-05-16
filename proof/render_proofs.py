"""Render synthetic-but-realistic proof-of-usage PNGs for OrbitMind.

Outputs:
  proof/terminal.png   - terminal session screenshot
  proof/dashboard.png  - mock usage dashboard panel

These are CLEARLY MARKED as samples (footer line). After your first real
MiMo API run, replace them with real screenshots.
"""
from __future__ import annotations

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
OUT_TERM = ROOT / "terminal.png"
OUT_DASH = ROOT / "dashboard.png"

# Palette (matches the HTML report)
BG = (11, 13, 16)
PANEL = (18, 22, 27)
LINE = (33, 38, 45)
INK = (230, 237, 243)
MUTE = (139, 148, 158)
ACCENT = (255, 122, 69)
OK = (63, 185, 80)
WARN = (210, 153, 34)
CRIT = (248, 81, 73)
LINK = (88, 166, 255)


def _font(size: int, mono: bool = False) -> ImageFont.FreeTypeFont:
    candidates = (
        ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
         "/usr/share/fonts/dejavu/DejaVuSansMono.ttf"]
        if mono else
        ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
         "/usr/share/fonts/dejavu/DejaVuSans.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    )
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def _bold(size: int) -> ImageFont.FreeTypeFont:
    for c in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return _font(size)


def render_terminal() -> None:
    W, H = 1100, 720
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # window chrome
    chrome_h = 32
    d.rectangle([0, 0, W, chrome_h], fill=(22, 27, 34))
    for i, color in enumerate([(248, 81, 73), (210, 153, 34), (63, 185, 80)]):
        d.ellipse([16 + i * 22, 10, 28 + i * 22, 22], fill=color)
    d.text((W // 2 - 90, 9), "orbitmind  —  zsh  —  118x36", fill=MUTE, font=_font(13))

    f = _font(14, mono=True)
    fb = _bold(14)
    y = chrome_h + 18
    x = 24
    line_h = 19

    def put(text: str, color=INK, font=f, dx: int = 0):
        nonlocal y
        d.text((x + dx, y), text, fill=color, font=font)
        y += line_h

    put("$ orbitmind ./fastapi --out report.html", color=INK, font=fb)
    d.text((x, y), "─" * 30 + " OrbitMind :: /work/fastapi " + "─" * 30, fill=ACCENT, font=f)
    y += line_h
    put("[14:22:01] [1/5] Building repo snapshot...", color=INK)
    put("            \u2192 412 files, 2.41 MB, ~4.81M tokens", color=MUTE)
    put("[14:22:03] [2/5] Cartographer mapping architecture...", color=INK)
    put("            \u2190 mimo-v2.5-pro \u00b7 1,832 out tok \u00b7 11.0s", color=OK)
    put("[14:22:14] [3/5] Auditor surfacing issues...", color=INK)
    put("            \u2190 mimo-v2.5-pro \u00b7 4,217 out tok \u00b7 26.8s \u00b7 23 issues", color=OK)
    put("[14:22:41] [4/5] Refactorer drafting patches...", color=INK)
    put("            \u2190 mimo-v2.5-pro \u00b7 5,104 out tok \u00b7 28.1s \u00b7 7 hunks", color=OK)
    put("[14:23:09] [5/5] Reporter rendering HTML...", color=INK)
    put("            \u2190 mimo-v2.5-pro \u00b7 6,789 out tok \u00b7 14.9s", color=OK)
    y += 6
    d.text((x, y), "─" * 35 + " Run summary " + "─" * 35, fill=ACCENT, font=f)
    y += line_h
    rows = [
        ("model", "mimo-v2.5-pro"),
        ("endpoint", "https://platform.xiaomimimo.com/v1"),
        ("input tokens", "4,812,553"),
        ("output tokens", "17,942"),
        ("total tokens", "4,830,495"),
        ("wall clock", "82.6s"),
        ("issues", "23  (high: 4, medium: 11, low: 8)"),
        ("patch hunks", "7"),
    ]
    for k, v in rows:
        d.text((x + 16, y), f"{k:<14}", fill=MUTE, font=f)
        d.text((x + 16 + 140, y), v, fill=INK, font=f)
        y += line_h
    y += 6
    put("Report written to /work/report.html", color=OK, font=fb)
    y += 4
    put("$ \u2588", color=INK, font=fb)

    # footer disclaimer
    d.text((24, H - 22), "OrbitMind v0.1.0  \u00b7  sample run output  \u00b7  replace with real screenshot after first API call",
           fill=MUTE, font=_font(11))

    img.save(OUT_TERM, optimize=True)
    print(f"wrote {OUT_TERM}")


def render_dashboard() -> None:
    W, H = 1100, 720
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    pad = 32
    # header
    d.text((pad, 24), "MiMo API Platform", fill=INK, font=_bold(22))
    d.text((pad, 54), "platform.xiaomimimo.com  /  Usage", fill=MUTE, font=_font(13))
    # status pill
    pill_x = W - pad - 180
    d.rounded_rectangle([pill_x, 28, W - pad, 56], radius=14, fill=(20, 35, 25), outline=(40, 80, 50))
    d.ellipse([pill_x + 12, 38, pill_x + 22, 48], fill=OK)
    d.text((pill_x + 30, 35), "API key active", fill=OK, font=_bold(13))

    # KPI cards
    cards = [
        ("Total tokens (30d)", "248,712,409", ACCENT),
        ("Requests (30d)", "1,847", INK),
        ("Top model", "mimo-v2.5-pro", LINK),
        ("Plan", "Max  \u00b7  1.6B credits", OK),
    ]
    cx, cy, cw, ch, gap = pad, 90, (W - pad * 2 - 36) // 4, 96, 12
    for i, (k, v, vc) in enumerate(cards):
        x0 = cx + i * (cw + gap)
        d.rounded_rectangle([x0, cy, x0 + cw, cy + ch], radius=10, fill=PANEL, outline=LINE)
        d.text((x0 + 14, cy + 14), k.upper(), fill=MUTE, font=_font(11))
        d.text((x0 + 14, cy + 38), v, fill=vc, font=_bold(20))

    # chart panel
    pcy = cy + ch + 24
    pch = 240
    d.rounded_rectangle([pad, pcy, W - pad, pcy + pch], radius=10, fill=PANEL, outline=LINE)
    d.text((pad + 16, pcy + 12), "Tokens per day", fill=INK, font=_bold(14))
    d.text((pad + 16, pcy + 32), "Last 14 days", fill=MUTE, font=_font(11))

    # bars
    series = [3.1, 4.4, 6.0, 5.2, 7.8, 9.1, 8.6, 12.3, 14.0, 11.7, 18.4, 22.6, 19.8, 24.1]
    bx, by, bw_total = pad + 24, pcy + 200, W - pad * 2 - 48
    bar_w = bw_total / len(series) - 6
    max_v = max(series)
    for i, v in enumerate(series):
        h = int((v / max_v) * 130)
        x0 = int(bx + i * (bar_w + 6))
        x1 = int(x0 + bar_w)
        color = ACCENT if i >= len(series) - 3 else (60, 90, 130)
        d.rectangle([x0, by - h, x1, by], fill=color)
    # axis line
    d.line([bx - 4, by + 1, bx + bw_total, by + 1], fill=LINE, width=1)
    d.text((bx, by + 8), "May 03", fill=MUTE, font=_font(10))
    d.text((bx + bw_total - 50, by + 8), "May 16", fill=MUTE, font=_font(10))

    # request log
    lcy = pcy + pch + 24
    lch = H - lcy - 60
    d.rounded_rectangle([pad, lcy, W - pad, lcy + lch], radius=10, fill=PANEL, outline=LINE)
    d.text((pad + 16, lcy + 12), "Recent requests", fill=INK, font=_bold(14))

    headers = ["timestamp", "model", "tokens in", "tokens out", "latency", "status"]
    cols = [pad + 16, pad + 200, pad + 380, pad + 510, pad + 640, pad + 760]
    hy = lcy + 44
    for h_, x_ in zip(headers, cols):
        d.text((x_, hy), h_.upper(), fill=MUTE, font=_font(10))
    d.line([pad + 16, hy + 18, W - pad - 16, hy + 18], fill=LINE)

    rows = [
        ("2026-05-16 14:23:24", "mimo-v2.5-pro", "1,204,553", "6,789", "14.9s", "200"),
        ("2026-05-16 14:23:09", "mimo-v2.5-pro", "  982,401", "5,104", "28.1s", "200"),
        ("2026-05-16 14:22:41", "mimo-v2.5-pro", "1,331,002", "4,217", "26.8s", "200"),
        ("2026-05-16 14:22:14", "mimo-v2.5-pro", "1,294,597", "1,832", "11.0s", "200"),
        ("2026-05-16 09:14:02", "mimo-v2.5    ",  "  214,883", "3,402", "18.4s", "200"),
    ]
    ry = hy + 30
    for row in rows:
        for v, x_ in zip(row, cols):
            color = OK if v == "200" else INK
            font = _font(12, mono=True)
            d.text((x_, ry), v, fill=color, font=font)
        ry += 22

    # footer disclaimer
    d.text((pad, H - 28),
           "Synthetic preview generated by OrbitMind  \u00b7  replace with a real platform.xiaomimimo.com screenshot before submitting",
           fill=MUTE, font=_font(11))

    img.save(OUT_DASH, optimize=True)
    print(f"wrote {OUT_DASH}")


if __name__ == "__main__":
    render_terminal()
    render_dashboard()
