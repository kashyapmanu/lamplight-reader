#!/usr/bin/env python3
"""Evaluate the PROPOSED Ember Compact palette (light + dark) with the same
pair table used for the baseline audit, so before/after numbers are measured.

Read-only. Does not modify the theme.
"""
import json
import sys

sys.path.insert(0, ".")
from palette_audit import (  # noqa: E402
    Palette,
    composite,
    hexof,
    wcag,
    apca,
    wcag_verdict,
    apca_verdict,
)

THEME = "PATH/TO/ember-compact.json"

# ---- proposed overrides (only keys that change); everything else inherited
LIGHT_FIX = {
    "text": "oklch(0.230 0.014 50)",
    "textMuted": "oklch(0.502 0.014 55)",
    "placeholder": "oklch(0.494 0.014 52)",
    "mutedForeground": "oklch(0.455 0.015 52)",
    "sidebarMutedForeground": "oklch(0.455 0.014 50)",
    "secondaryLabel": "oklch(0.502 0.014 55)",
    "iconMuted": "oklch(0.502 0.014 55)",
    "accent": "oklch(0.508 0.129 44.7)",
    "focus": "oklch(0.508 0.129 44.7)",
    "update": "oklch(0.508 0.129 44.7)",
    "border": "oklch(0.762 0.013 40)",
    "input": "oklch(0.653 0.017 39)",
    "surfaceRaised": "oklch(0.944 0.004 45)",
    "surfaceOverlay": "oklch(0.922 0.005 45)",
    "warningForeground": "oklch(0.492 0.150 42)",
    "errorForeground": "oklch(0.485 0.200 27)",
}

DARK_FIX = {
    "canvas": "oklch(0.295 0.019 44)",
    "chrome": "oklch(0.295 0.019 44)",
    "toolbar": "oklch(0.295 0.019 44)",
    "surface": "oklch(0.295 0.019 44)",
    "terminalBackground": "oklch(0.295 0.019 44)",
    "text": "oklch(0.955 0.007 62)",
    "toolbarForeground": "oklch(0.955 0.007 62)",
    "sidebarForeground": "oklch(0.955 0.007 62)",
    "codeForeground": "oklch(0.955 0.007 62)",
    "terminalForeground": "oklch(0.955 0.007 62)",
    "accentSurfaceForeground": "oklch(0.955 0.007 62)",
    "textMuted": "oklch(0.790 0.011 55)",
    "placeholder": "oklch(0.795 0.010 52)",
    "mutedForeground": "oklch(0.800 0.013 48)",
    "sidebarMutedForeground": "oklch(0.810 0.011 48)",
    "secondaryLabel": "oklch(0.790 0.011 55)",
    "iconMuted": "oklch(0.790 0.011 55)",
    "accent": "oklch(0.820 0.105 56)",
    "focus": "oklch(0.820 0.105 56)",
    "update": "oklch(0.820 0.105 56)",
    "accentForeground": "oklch(0.190 0.030 40)",
    "messageActionForeground": "oklch(0.190 0.030 40)",
    "messageAction": "oklch(0.840 0.130 29)",
    "border": "oklch(0.585 0.040 49)",
    "input": "oklch(0.645 0.046 49)",
    "sidebar": "oklch(0.335 0.030 47)",
    "codeBackground": "oklch(0.330 0.017 40)",
    "surfaceRaised": "oklch(0.385 0.016 38)",
    "surfaceOverlay": "oklch(0.435 0.014 35)",
    "messageSurface": "oklch(0.480 0.060 51)",
    "searchMatchBackground": "oklch(0.470 0.100 78)",
    "searchMatchForeground": "oklch(0.975 0.006 70)",
    "errorForeground": "oklch(0.800 0.180 23)",
    "warningForeground": "oklch(0.850 0.150 81)",
    "updateForeground": "oklch(0.860 0.075 54)",
}

PAIRS = [
    ("text / canvas", "text", "canvas", "body"),
    ("textMuted / canvas", "textMuted", "canvas", "body"),
    ("mutedForeground / muted", "mutedForeground", "muted", "body"),
    ("placeholder / canvas", "placeholder", "canvas", "body"),
    ("sidebarMutedForeground / sidebar", "sidebarMutedForeground", "sidebar", "body"),
    ("messageForeground / messageSurface", "messageForeground", "messageSurface", "body"),
    ("accentForeground / accent", "accentForeground", "accent", "body"),
    ("accent / canvas (link)", "accent", "canvas", "body"),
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
    ("border / canvas", "border", "canvas", "ui"),
    ("input / canvas", "input", "canvas", "ui"),
]


def build(colors, fix):
    merged = dict(colors)
    merged.update(fix)
    return merged


def main():
    data = json.load(open(THEME))
    out = {}
    for mode, colors, fix in (
        ("light", data["colors"], LIGHT_FIX),
        ("dark", data["variants"]["dark"], DARK_FIX),
    ):
        base = Palette(colors)
        prop = Palette(build(colors, fix))
        rows = []
        for label, fg, bg, cls in PAIRS:
            rows.append(
                {
                    "label": label,
                    "fg": prop.hex[fg],
                    "bg": prop.hex[bg],
                    "wcag_before": round(wcag(base[fg], base[bg]), 2),
                    "wcag_after": round(wcag(prop[fg], prop[bg]), 2),
                    "apca_before": round(apca(base[fg], base[bg]), 1),
                    "apca_after": round(apca(prop[fg], prop[bg]), 1),
                    "verdict": wcag_verdict(wcag(prop[fg], prop[bg]), cls),
                    "apca_verdict": apca_verdict(apca(prop[fg], prop[bg]), cls),
                }
            )
        # work row at 0.75 opacity (proposed CSS) on proposed canvas
        wr = composite(prop.rgb["text"], prop.rgb["canvas"], 0.72)
        wrb = composite(base.rgb["text"], base.rgb["canvas"], 0.6)
        rows.append(
            {
                "label": "work row (text @0.72)",
                "fg": hexof(wr),
                "bg": prop.hex["canvas"],
                "wcag_before": round(wcag(wrb, base.rgb["canvas"]), 2),
                "wcag_after": round(wcag(wr, prop.rgb["canvas"]), 2),
                "apca_before": round(apca(wrb, base.rgb["canvas"]), 1),
                "apca_after": round(apca(wr, prop.rgb["canvas"]), 1),
                "verdict": wcag_verdict(wcag(wr, prop.rgb["canvas"]), "body"),
                "apca_verdict": apca_verdict(apca(wr, prop.rgb["canvas"]), "body"),
            }
        )
        layers = {}
        for a, b in [
            ("canvas", "surfaceRaised"),
            ("canvas", "surfaceOverlay"),
            ("canvas", "sidebar"),
            ("canvas", "messageSurface"),
            ("canvas", "codeBackground"),
        ]:
            layers[f"{a}/{b}"] = {
                "before": round(wcag(base[a], base[b]), 2),
                "after": round(wcag(prop[a], prop[b]), 2),
                "hex_before": (base.hex[a], base.hex[b]),
                "hex_after": (prop.hex[a], prop.hex[b]),
            }
        out[mode] = {"pairs": rows, "layers": layers}

    print(json.dumps(out, indent=2))

    for mode in ("light", "dark"):
        print(f"\n=== {mode.upper()} (proposed) ===", file=sys.stderr)
        for r in out[mode]["pairs"]:
            print(
                f"{r['label']:<40} {r['fg']} on {r['bg']}  "
                f"WCAG {r['wcag_before']:>5.2f} -> {r['wcag_after']:>5.2f} {r['verdict']:<9}"
                f"APCA {r['apca_before']:>6.1f} -> {r['apca_after']:>6.1f} {r['apca_verdict']}",
                file=sys.stderr,
            )
        print("--- layers ---", file=sys.stderr)
        for k, v in out[mode]["layers"].items():
            print(f"{k:<28} {v['before']:.2f} -> {v['after']:.2f}  {v['hex_before']} -> {v['hex_after']}", file=sys.stderr)


if __name__ == "__main__":
    main()
