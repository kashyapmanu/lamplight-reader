#!/usr/bin/env python3
"""Audit the Ember Compact theme palette.

Converts OKLCH -> sRGB/hex, computes WCAG 2.x contrast ratios and an
approximate APCA Lc (W3 APCA 0.1.9 / 0.98G-4g formula), for the key
foreground/background pairs in light and dark modes.

Read-only: does not touch the theme file. Outputs JSON + a text table.
"""

import json
import math
import re
import sys

THEME = "PATH/TO/ember-compact.json"


# ---------------------------------------------------------------- OKLCH -> sRGB
def oklch_to_oklab(L, C, H):
    h = math.radians(H)
    return L, C * math.cos(h), C * math.sin(h)


def oklab_to_linear_srgb(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    r = +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413186999 * s
    bl = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return r, g, bl


def gamma(x):
    if x <= 0.0031308:
        return 12.92 * x
    return 1.055 * (x ** (1 / 2.4)) - 0.055


def oklch_to_srgb(L, C, H):
    """Return (r, g, b) floats 0-255 plus boolean out-of-gamut flag."""
    lab = oklch_to_oklab(L, C, H)
    lin = oklab_to_linear_srgb(*lab)
    clipped = any(v < -0.0005 or v > 1.0005 for v in lin)
    lin = [min(1.0, max(0.0, v)) for v in lin]
    srgb = [gamma(v) * 255.0 for v in lin]
    return srgb, clipped


def hexof(rgb):
    return "#" + "".join("%02x" % int(round(min(255, max(0, c)))) for c in rgb)


# ---------------------------------------------------------------- WCAG 2.x
def rel_lum(rgb):
    def ch(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (ch(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def wcag(fg, bg):
    a, b = rel_lum(fg), rel_lum(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


# ---------------------------------------------------------------- APCA 0.1.9
def apca_y(rgb):
    r, g, b = (v / 255.0 for v in rgb)
    y = 0.2126729 * (r ** 2.4) + 0.7151522 * (g ** 2.4) + 0.0721750 * (b ** 2.4)
    if y < 0.022:
        y += (0.022 - y) ** 1.414
    return y


def apca(fg, bg):
    """Signed APCA Lc: positive = dark text on light bg."""
    txt = apca_y(fg)
    bgY = apca_y(bg)
    if abs(bgY - txt) < 0.0005:
        return 0.0
    if bgY > txt:  # normal polarity
        sapc = (bgY ** 0.56 - txt ** 0.57) * 1.14
        out = 0.0 if sapc < 0.1 else sapc - 0.027
    else:  # reverse polarity
        sapc = (bgY ** 0.65 - txt ** 0.62) * 1.14
        out = 0.0 if sapc > -0.1 else sapc + 0.027
    return out * 100.0


# ---------------------------------------------------------------- helpers
def composite(fg, bg, alpha):
    return [alpha * f + (1 - alpha) * b for f, b in zip(fg, bg)]


def parse_oklch(s):
    m = re.match(
        r"oklch\(\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*(?:/\s*([\d.]+))?\s*\)", s.strip()
    )
    if not m:
        raise ValueError("not oklch: " + s)
    L, C, H = float(m.group(1)), float(m.group(2)), float(m.group(3))
    return L, C, H


class Palette:
    def __init__(self, colors):
        self.raw = colors
        self.oklch = {}
        self.rgb = {}
        self.hex = {}
        self.clipped = {}
        for k, v in colors.items():
            L, C, H = parse_oklch(v)
            self.oklch[k] = (L, C, H)
            rgb, clipped = oklch_to_srgb(L, C, H)
            self.rgb[k] = rgb
            self.hex[k] = hexof(rgb)
            self.clipped[k] = clipped

    def __getitem__(self, k):
        return self.rgb[k]


# ---------------------------------------------------------------- pair table
def apca_verdict(lc, size="body"):
    """Rough APCA interpretation for text use."""
    v = abs(lc)
    if size == "body":
        if v >= 90:
            return "excellent"
        if v >= 75:
            return "pass (body)"
        if v >= 60:
            return "marginal (large only)"
        if v >= 45:
            return "fail for body"
        return "fail"
    if size == "large":
        if v >= 60:
            return "pass (large)"
        if v >= 45:
            return "marginal"
        return "fail"
    if size == "ui":
        if v >= 45:
            return "pass (ui)"
        if v >= 30:
            return "marginal (ui)"
        return "fail (ui)"
    return "?"


def wcag_verdict(cr, size="body"):
    if size == "body":
        return "AAA" if cr >= 7 else ("AA" if cr >= 4.5 else "fail")
    if size == "large":
        return "AAA" if cr >= 4.5 else ("AA" if cr >= 3 else "fail")
    if size == "ui":
        return "pass (3:1)" if cr >= 3 else "fail (3:1)"
    return "?"


def main():
    data = json.load(open(THEME))
    light = Palette(data["colors"])
    dark = Palette(data["variants"]["dark"])

    # (label, fg, bg, text class)
    pairs = [
        ("text / canvas", "text", "canvas", "body"),
        ("textMuted / canvas", "textMuted", "canvas", "body"),
        ("mutedForeground / muted", "mutedForeground", "muted", "body"),
        ("placeholder / canvas", "placeholder", "canvas", "body"),
        ("sidebarMutedForeground / sidebar", "sidebarMutedForeground", "sidebar", "body"),
        ("messageForeground / messageSurface", "messageForeground", "messageSurface", "body"),
        ("accentForeground / accent (button)", "accentForeground", "accent", "body"),
        ("accent / canvas (link+focus)", "accent", "canvas", "body"),
        ("focus / canvas (ring)", "focus", "canvas", "ui"),
        ("codeForeground / codeBackground", "codeForeground", "codeBackground", "body"),
        ("searchMatchFg / searchMatchBg", "searchMatchForeground", "searchMatchBackground", "body"),
        ("searchMatchActiveFg / searchMatchActiveBg", "searchMatchActiveForeground", "searchMatchActiveBackground", "body"),
        ("errorForeground / errorSurface", "errorForeground", "errorSurface", "body"),
        ("warningForeground / warningSurface", "warningForeground", "warningSurface", "body"),
        ("updateForeground / updateSurface", "updateForeground", "updateSurface", "body"),
        ("messageActionFg / messageAction", "messageActionForeground", "messageAction", "body"),
        ("accentSurfaceFg / accentSurface", "accentSurfaceForeground", "accentSurface", "body"),
        ("terminalFg / terminalBg", "terminalForeground", "terminalBackground", "body"),
        ("border / canvas (hairline)", "border", "canvas", "ui"),
        ("input / canvas (input border)", "input", "canvas", "ui"),
    ]

    layer_pairs = [
        ("canvas vs surfaceRaised", "canvas", "surfaceRaised"),
        ("canvas vs surfaceOverlay", "canvas", "surfaceOverlay"),
        ("canvas vs sidebar", "canvas", "sidebar"),
        ("canvas vs messageSurface", "canvas", "messageSurface"),
        ("canvas vs codeBackground", "canvas", "codeBackground"),
        ("canvas vs secondary", "canvas", "secondary"),
        ("sidebar vs sidebarRowSelected", "sidebar", "sidebarRowSelected"),
    ]

    out = {"light": {}, "dark": {}}

    for name, pal in (("light", light), ("dark", dark)):
        rows = []
        for label, fg, bg, cls in pairs:
            f, b = pal[fg], pal[bg]
            cr = wcag(f, b)
            lc = apca(f, b)
            rows.append(
                {
                    "label": label,
                    "fg_key": fg,
                    "bg_key": bg,
                    "fg_hex": pal.hex[fg],
                    "bg_hex": pal.hex[bg],
                    "fg_oklch": pal.raw[fg],
                    "bg_oklch": pal.raw[bg],
                    "wcag": round(cr, 2),
                    "wcag_verdict": wcag_verdict(cr, cls),
                    "apca": round(lc, 1),
                    "apca_verdict": apca_verdict(lc, cls),
                    "class": cls,
                }
            )

        # work row text at 0.6 opacity over canvas
        wr = composite(pal.rgb["text"], pal.rgb["canvas"], 0.6)
        cr = wcag(wr, pal.rgb["canvas"])
        lc = apca(wr, pal.rgb["canvas"])
        rows.append(
            {
                "label": "work row text @60% / canvas",
                "fg_key": "text@0.6",
                "bg_key": "canvas",
                "fg_hex": hexof(wr),
                "bg_hex": pal.hex["canvas"],
                "fg_oklch": "text alpha 0.6",
                "bg_oklch": pal.raw["canvas"],
                "wcag": round(cr, 2),
                "wcag_verdict": wcag_verdict(cr, "body"),
                "apca": round(lc, 1),
                "apca_verdict": apca_verdict(lc, "body"),
                "class": "body",
            }
        )

        # also the muted variant at 0.6 (what "work" rows actually use in practice)
        wr2 = composite(pal.rgb["textMuted"], pal.rgb["canvas"], 0.6)
        rows.append(
            {
                "label": "textMuted @60% / canvas (worst case work row)",
                "fg_key": "textMuted@0.6",
                "bg_key": "canvas",
                "fg_hex": hexof(wr2),
                "bg_hex": pal.hex["canvas"],
                "fg_oklch": "textMuted alpha 0.6",
                "bg_oklch": pal.raw["canvas"],
                "wcag": round(wcag(wr2, pal.rgb["canvas"]), 2),
                "wcag_verdict": wcag_verdict(wcag(wr2, pal.rgb["canvas"]), "body"),
                "apca": round(apca(wr2, pal.rgb["canvas"]), 1),
                "apca_verdict": apca_verdict(apca(wr2, pal.rgb["canvas"]), "body"),
                "class": "body",
            }
        )

        layers = []
        for label, a, b in layer_pairs:
            layers.append(
                {
                    "label": label,
                    "a_hex": pal.hex[a],
                    "b_hex": pal.hex[b],
                    "wcag": round(wcag(pal[a], pal[b]), 2),
                    "apca": round(apca(pal[a], pal[b]), 1),
                }
            )

        meta = {
            "canvas": {
                "oklch": pal.raw["canvas"],
                "hex": pal.hex["canvas"],
                "L": pal.oklch["canvas"][0],
                "C": pal.oklch["canvas"][1],
                "H": pal.oklch["canvas"][2],
            },
            "text": {
                "oklch": pal.raw["text"],
                "hex": pal.hex["text"],
                "L": pal.oklch["text"][0],
                "C": pal.oklch["text"][1],
                "H": pal.oklch["text"][2],
            },
            "surfaceRaised": {"hex": pal.hex["surfaceRaised"], "oklch": pal.raw["surfaceRaised"]},
            "sidebar": {"hex": pal.hex["sidebar"], "oklch": pal.raw["sidebar"]},
            "out_of_gamut": sorted([k for k, v in pal.clipped.items() if v]),
        }

        out[name] = {"pairs": rows, "layers": layers, "meta": meta}

    out["source"] = THEME
    print(json.dumps(out, indent=2))

    # human-readable table to stderr
    for mode in ("light", "dark"):
        print(f"\n=== {mode.upper()} ===", file=sys.stderr)
        for r in out[mode]["pairs"]:
            print(
                f"{r['label']:<42} {r['fg_hex']} on {r['bg_hex']}  "
                f"WCAG {r['wcag']:>5.2f} {r['wcag_verdict']:<9} APCA {r['apca']:>6.1f} {r['apca_verdict']}",
                file=sys.stderr,
            )
        print(f"--- layers ({mode}) ---", file=sys.stderr)
        for l in out[mode]["layers"]:
            print(f"{l['label']:<36} {l['a_hex']} vs {l['b_hex']}  WCAG {l['wcag']:.2f}", file=sys.stderr)
        print(f"canvas: {out[mode]['meta']['canvas']}", file=sys.stderr)
        print(f"text:   {out[mode]['meta']['text']}", file=sys.stderr)
        print(f"out-of-gamut: {out[mode]['meta']['out_of_gamut']}", file=sys.stderr)


if __name__ == "__main__":
    main()
