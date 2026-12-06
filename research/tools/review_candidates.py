#!/usr/bin/env python3
"""Measure candidate fixes for the Ember Reader review.

Read-only: loads the applied theme, evaluates candidate tokens and CSS measures,
and prints before/after numbers. Never writes to the theme.
"""
import json
import math
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "/private/var/folders/xb/q_vj67h53vgb0pmrvw4j9gfh0000gn/T/opencode/ft")
from palette_audit import (  # noqa: E402
    Palette, composite, hexof, oklch_to_srgb, parse_oklch, wcag, apca,
    wcag_verdict, apca_verdict,
)

NEW = "PATH/TO/ember-reader.json"
data = json.load(open(NEW))
LP = Palette(data["colors"])
DP = Palette(data["variants"]["dark"])


def pair(pal, fg_rgb, bg_rgb, cls="body"):
    return (round(wcag(fg_rgb, bg_rgb), 2), round(apca(fg_rgb, bg_rgb), 1),
            wcag_verdict(wcag(fg_rgb, bg_rgb), cls), apca_verdict(apca(fg_rgb, bg_rgb), cls))


def hexrgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def show(name, pal, fg, bg, cls="body"):
    cr, lc, wv, av = pair(pal, pal[fg], pal[bg], cls)
    print(f"{name:<48} {pal.hex[fg]} on {pal.hex[bg]}  WCAG {cr:>5.2f} {wv:<9} APCA {lc:>6.1f} {av}")
    return cr, lc


print("### 1. app-fixed link colours (--info-foreground, blue) ################")
for mode, blue in (("light", "#1d4ed8"), ("dark", "#60a5fa")):
    pal = LP if mode == "light" else DP
    print(f"-- {mode}: link {blue}")
    for bg in ("canvas", "sidebar", "messageSurface", "surfaceOverlay", "surfaceRaised", "accentSurface"):
        cr, lc, wv, av = pair(pal, hexrgb(blue), pal[bg])
        print(f"   link / {bg:<16} {blue} on {pal.hex[bg]}  WCAG {cr:>5.2f} {wv:<9} APCA {lc:>6.1f} {av}")

print("\n### 2. work-row opacity: body ink vs muted ink ########################")
for mode, pal in (("light", LP), ("dark", DP)):
    for alpha in (0.72, 0.85, 1.0):
        for ink in ("text", "textMuted", "mutedForeground"):
            c = composite(pal.rgb[ink], pal.rgb["canvas"], alpha)
            cr, lc = wcag(c, pal.rgb["canvas"]), apca(c, pal.rgb["canvas"])
            print(f"{mode} {ink:<16} @{alpha:<4} {hexof(c)}  WCAG {cr:>5.2f}  APCA {lc:>6.1f}")
    print()

print("### 3. dark sidebar row states: shift with the lifted sidebar ########")
cands = {
    "sidebarRowHover": ["oklch(0.398 0.048 50)", "oklch(0.400 0.048 50)"],
    "sidebarRowActive": ["oklch(0.439 0.054 50)", "oklch(0.442 0.055 50)"],
    "sidebarRowSelected": ["oklch(0.458 0.058 50)", "oklch(0.462 0.060 50)"],
}
for k, vals in cands.items():
    old = DP.oklch[k]
    print(f"{k}: now {DP.raw[k]} {DP.hex[k]}  (sidebar sep {wcag(DP[k], DP['sidebar']):.2f})")
    for v in vals:
        p = Palette({"x": v})
        print(f"   -> {v} {p.hex['x']}   sidebar sep {wcag(p['x'], DP['sidebar']):.2f}"
              f"   sci-fg {wcag(DP['sidebarForeground'], p['x']):.2f}/{apca(DP['sidebarForeground'], p['x']):.1f}"
              f"   muted {wcag(DP['sidebarMutedForeground'], p['x']):.2f}/{apca(DP['sidebarMutedForeground'], p['x']):.1f}")

print("\n### 4. dark muted text on overlay (dialog) ###########################")
for v in ["oklch(0.790 0.011 55)", "oklch(0.815 0.011 55)", "oklch(0.825 0.011 55)", "oklch(0.835 0.010 55)"]:
    p = Palette({"x": v})
    cr = wcag(p["x"], DP["surfaceOverlay"]); lc = apca(p["x"], DP["surfaceOverlay"])
    cr2 = wcag(p["x"], DP["canvas"]); lc2 = apca(p["x"], DP["canvas"])
    print(f"textMuted {v} {p.hex['x']}  on overlay {cr:.2f}/{lc:.1f}   on canvas {cr2:.2f}/{lc2:.1f}")

print("\n### 5. dark status foregrounds ######################################")
for key, bg, vals in [
    ("errorForeground", "errorSurface", ["oklch(0.780 0.185 23)", "oklch(0.800 0.180 23)", "oklch(0.830 0.170 23)", "oklch(0.860 0.155 23)"]),
    ("updateForeground", "updateSurface", ["oklch(0.860 0.075 54)", "oklch(0.880 0.070 54)", "oklch(0.900 0.065 54)"]),
    ("warningForeground", "warningSurface", ["oklch(0.850 0.150 81)", "oklch(0.880 0.140 82)"]),
]:
    print(f"{key} / {bg}: now {DP.hex[key]}  {wcag(DP[key], DP[bg]):.2f}/{apca(DP[key], DP[bg]):.1f}")
    for v in vals:
        p = Palette({"x": v})
        print(f"   -> {v} {p.hex['x']}  {wcag(p['x'], DP[bg]):.2f}/{apca(p['x'], DP[bg]):.1f}")

print("\n### 6. light terminal selection #####################################")
for v in ["oklch(0.899 0.023 49)", "oklch(0.880 0.033 55)", "oklch(0.865 0.040 55)", "oklch(0.855 0.045 58)"]:
    p = Palette({"x": v})
    print(f"terminalSelection {v} {p.hex['x']}  vs canvas {wcag(p['x'], LP['canvas']):.2f}"
          f"  terminalFg on it {wcag(LP['terminalForeground'], p['x']):.2f}/{apca(LP['terminalForeground'], p['x']):.1f}")

print("\n### 7. gamut excess for clipped tokens ##############################")
def max_chroma(L, H):
    lo, hi = 0.0, 0.4
    for _ in range(40):
        mid = (lo + hi) / 2
        _, clipped = oklch_to_srgb(L, mid, H)
        if clipped:
            hi = mid
        else:
            lo = mid
    return lo

for mode, pal, cols in (("light", LP, data["colors"]), ("dark", DP, data["variants"]["dark"])):
    for k in pal.clipped:
        if pal.clipped[k]:
            L, C, H = parse_oklch(cols[k])
            mc = max_chroma(L, H)
            print(f"{mode} {k:<24} declared C {C:.4f}  max in-gamut {mc:.4f}  excess {C - mc:+.4f}"
                  f"  rendered {pal.hex[k]}")

print("\n### 8. font metrics: 68ch at 19px ##################################")
sys.path.insert(0, "/private/var/folders/xb/q_vj67h53vgb0pmrvw4j9gfh0000gn/T/opencode/ft")
from fontTools.ttLib import TTFont  # noqa: E402

SAMPLE = ("The quick brown fox jumps over the lazy dog, and then it reads a long "
          "chat reply with inline code, lists, and citations for an hour.")
FONTS = {
    "New York (ui-serif on macOS)": "/System/Library/Fonts/NewYork.ttf",
    "Georgia (fallback)": "/System/Library/Fonts/Supplemental/Georgia.ttf",
}
for name, path in FONTS.items():
    f = TTFont(path)
    upem = f["head"].unitsPerEm
    cmap = f.getBestCmap()
    hmtx = f["hmtx"]
    zero = hmtx[cmap[ord("0")]][0]
    adv = sum(hmtx[cmap[ord(ch)]][0] for ch in SAMPLE if ord(ch) in cmap) / len(SAMPLE)
    for px in (19.0,):
        ch_px = zero / upem * px
        avg_px = adv / upem * px
        print(f"{name}: upem {upem} zero {zero} adv {adv:.0f} "
              f"-> ch {ch_px:.2f}px, avg glyph {avg_px:.2f}px at {px}px")
        for n in (56, 58, 60, 62, 64, 66, 68, 70):
            width = n * ch_px
            print(f"   {n}ch = {width:6.1f}px -> {width / avg_px:5.1f} chars/line")
        print(f"   reply column 728px -> {728 / avg_px:.1f} chars/line; "
              f"68ch fills {68 * ch_px / 728 * 100:.0f}% of it")
