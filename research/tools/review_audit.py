#!/usr/bin/env python3
"""Review audit for the APPLIED Ember Reader theme.

Read-only. Measures the new theme file against the previous backup, using the
same OKLCH->sRGB / WCAG / APCA implementation as palette_audit.py, plus an
extended pair/layer set covering tokens the first pass did not measure.

Writes only to stdout (JSON + text table); it never touches the theme.
"""
import json
import sys

sys.path.insert(0, ".")
from palette_audit import (  # noqa: E402
    Palette,
    composite,
    hexof,
    parse_oklch,
    wcag,
    apca,
    wcag_verdict,
    apca_verdict,
)

NEW = "PATH/TO/ember-reader.json"
OLD = "ember-compact.backup.json"

# (label, fg, bg, class)
PAIRS = [
    ("text / canvas", "text", "canvas", "body"),
    ("text / sidebar", "text", "sidebar", "body"),
    ("text / surfaceRaised (popover)", "text", "surfaceRaised", "body"),
    ("text / surfaceOverlay (dialog)", "text", "surfaceOverlay", "body"),
    ("text / secondary (control)", "text", "secondary", "body"),
    ("text / accentSurface (callout)", "text", "accentSurface", "body"),
    ("textMuted / canvas", "textMuted", "canvas", "body"),
    ("textMuted / surfaceOverlay", "textMuted", "surfaceOverlay", "body"),
    ("mutedForeground / muted", "mutedForeground", "muted", "body"),
    ("placeholder / canvas", "placeholder", "canvas", "body"),
    ("sidebarMutedForeground / sidebar", "sidebarMutedForeground", "sidebar", "body"),
    ("messageForeground / messageSurface", "messageForeground", "messageSurface", "body"),
    ("messageForeground / accentSurface", "messageForeground", "accentSurface", "body"),
    ("accentForeground / accent", "accentForeground", "accent", "body"),
    ("accent / canvas (link)", "accent", "canvas", "body"),
    ("accent / messageSurface (link in bubble)", "accent", "messageSurface", "body"),
    ("accent / sidebar (link)", "accent", "sidebar", "body"),
    ("accent / surfaceOverlay (link)", "accent", "surfaceOverlay", "body"),
    ("accent / accentSurface", "accent", "accentSurface", "ui"),
    ("focus / canvas (ring)", "focus", "canvas", "ui"),
    ("focus / sidebar (ring)", "focus", "sidebar", "ui"),
    ("focus / messageSurface (ring)", "focus", "messageSurface", "ui"),
    ("focus / surfaceOverlay (ring)", "focus", "surfaceOverlay", "ui"),
    ("codeForeground / codeBackground", "codeForeground", "codeBackground", "body"),
    ("codeForeground / messageSurface", "codeForeground", "messageSurface", "body"),
    ("searchMatchFg / searchMatchBg", "searchMatchForeground", "searchMatchBackground", "body"),
    ("searchMatchActiveFg / ActiveBg", "searchMatchActiveForeground", "searchMatchActiveBackground", "body"),
    ("errorForeground / errorSurface", "errorForeground", "errorSurface", "body"),
    ("warningForeground / warningSurface", "warningForeground", "warningSurface", "body"),
    ("updateForeground / updateSurface", "updateForeground", "updateSurface", "body"),
    ("messageActionFg / messageAction", "messageActionForeground", "messageAction", "body"),
    ("messageActionFg / messageActionHover", "messageActionForeground", "messageActionHover", "body"),
    ("accentSurfaceFg / accentSurface", "accentSurfaceForeground", "accentSurface", "body"),
    ("terminalFg / terminalBg", "terminalForeground", "terminalBackground", "body"),
    ("terminalFg / terminalSelection", "terminalForeground", "terminalSelection", "body"),
    ("terminalCursor / terminalBg", "terminalCursor", "terminalBackground", "ui"),
    ("border / canvas (hairline)", "border", "canvas", "ui"),
    ("input / canvas (input border)", "input", "canvas", "ui"),
    ("toolbarBorder / toolbar", "toolbarBorder", "toolbar", "ui"),
    ("toolbarControl / toolbar", "toolbarControl", "toolbar", "ui"),
    ("sidebarBorder / sidebar", "sidebarBorder", "sidebar", "ui"),
    ("sidebarControlSurface / sidebar", "sidebarControlSurface", "sidebar", "ui"),
    ("sidebarFg / sidebarRowHover", "sidebarForeground", "sidebarRowHover", "body"),
    ("sidebarFg / sidebarRowActive", "sidebarForeground", "sidebarRowActive", "body"),
    ("sidebarFg / sidebarRowSelected", "sidebarForeground", "sidebarRowSelected", "body"),
    ("sidebarMutedFg / sidebarRowSelected", "sidebarMutedForeground", "sidebarRowSelected", "body"),
    ("iconMuted / canvas", "iconMuted", "canvas", "ui"),
    ("iconMuted / sidebar", "iconMuted", "sidebar", "ui"),
]

LAYERS = [
    ("canvas", "surfaceRaised"),
    ("canvas", "surfaceOverlay"),
    ("canvas", "sidebar"),
    ("canvas", "toolbar"),
    ("canvas", "codeBackground"),
    ("canvas", "messageSurface"),
    ("canvas", "secondary"),
    ("canvas", "accentSurface"),
    ("canvas", "sidebarControlSurface"),
    ("sidebar", "sidebarRowHover"),
    ("sidebar", "sidebarRowActive"),
    ("sidebar", "sidebarRowSelected"),
    ("messageSurface", "codeBackground"),
    ("canvas", "terminalSelection"),
]


def ptable(pal, hexes):
    rows = []
    for label, fg, bg, cls in PAIRS:
        cr = wcag(pal[fg], pal[bg])
        lc = apca(pal[fg], pal[bg])
        rows.append(
            dict(
                label=label,
                fg=fg,
                bg=bg,
                fg_hex=hexes[fg],
                bg_hex=hexes[bg],
                wcag=round(cr, 2),
                wcag_verdict=wcag_verdict(cr, cls),
                apca=round(lc, 1),
                apca_verdict=apca_verdict(lc, cls),
                cls=cls,
            )
        )
    return rows


def main():
    new = json.load(open(NEW))
    old = json.load(open(OLD))

    out = {"source": NEW, "modes": {}}

    for mode, key in (("light", "colors"), ("dark", "variants.dark")):
        nc = new[key] if key == "colors" else new["variants"]["dark"]
        oc = old[key] if key == "colors" else old["variants"]["dark"]
        npal, opal = Palette(nc), Palette(oc)

        rows = ptable(npal, npal.hex)
        orows = {r["label"]: r for r in ptable(opal, opal.hex)}

        # regressions / changes on shared labels
        deltas = []
        for r in rows:
            o = orows.get(r["label"])
            if o is None:
                continue
            d = {
                "label": r["label"],
                "old_hex": o["fg_hex"],
                "new_hex": r["fg_hex"],
                "old_bg": o["bg_hex"],
                "new_bg": r["bg_hex"],
                "wcag": [o["wcag"], r["wcag"]],
                "apca": [o["apca"], r["apca"]],
                "regressed": (r["wcag"] < o["wcag"] - 0.005) or (r["apca"] < o["apca"] - 0.05),
                "changed": (o["fg_hex"] != r["fg_hex"]) or (o["bg_hex"] != r["bg_hex"]),
            }
            deltas.append(d)

        # work row at 0.72 with body ink and with muted ink over canvas / raised
        work = {}
        for ink in ("text", "textMuted"):
            for bg in ("canvas", "surfaceRaised", "sidebar"):
                comp = composite(npal.rgb[ink], npal.rgb[bg], 0.72)
                work[f"{ink}@0.72 / {bg}"] = dict(
                    hex=hexof(comp),
                    wcag=round(wcag(comp, npal.rgb[bg]), 2),
                    apca=round(apca(comp, npal.rgb[bg]), 1),
                )

        # scrollbar thumb: CSS rgba over the background
        thumb = [135, 134, 127] if mode == "light" else [205, 195, 185]
        alpha = 0.35 if mode == "light" else 0.4
        scroll = {}
        for bg in ("canvas", "sidebar", "terminalBackground", "surfaceOverlay"):
            comp = composite(thumb, npal.rgb[bg], alpha)
            scroll[bg] = dict(
                hex=hexof(comp),
                wcag=round(wcag(comp, npal.rgb[bg]), 2),
                apca=round(apca(comp, npal.rgb[bg]), 1),
            )

        layers = []
        for a, b in LAYERS:
            layers.append(
                dict(label=f"{a} / {b}", a=opal.hex[a], b=npal.hex[b],
                     wcag=round(wcag(npal[a], npal[b]), 2),
                     wcag_old=round(wcag(opal[a], opal[b]), 2))
            )

        hues = []
        for k, v in nc.items():
            L, C, H = parse_oklch(v)
            hues.append(dict(key=k, L=L, C=C, H=H, hex=npal.hex[k],
                             clipped=npal.clipped[k],
                             off_family=(not (25 <= H <= 80)) and C > 0.004))

        out["modes"][mode] = dict(
            pairs=rows,
            deltas=deltas,
            work=work,
            scrollbar=scroll,
            layers=layers,
            hues=hues,
            out_of_gamut=sorted([k for k, v in npal.clipped.items() if v]),
        )

    print(json.dumps(out, indent=2))

    for mode in ("light", "dark"):
        m = out["modes"][mode]
        print(f"\n=== {mode.upper()} ===", file=sys.stderr)
        for r in m["pairs"]:
            print(
                f"{r['label']:<44} {r['fg_hex']} on {r['bg_hex']}  "
                f"WCAG {r['wcag']:>5.2f} {r['wcag_verdict']:<9} APCA {r['apca']:>6.1f} {r['apca_verdict']}",
                file=sys.stderr,
            )
        print("--- work rows @0.72 ---", file=sys.stderr)
        for k, v in m["work"].items():
            print(f"{k:<36} {v['hex']}  WCAG {v['wcag']:.2f}  APCA {v['apca']:.1f}", file=sys.stderr)
        print("--- scrollbar thumb ---", file=sys.stderr)
        for k, v in m["scrollbar"].items():
            print(f"{k:<20} {v['hex']}  WCAG {v['wcag']:.2f}  APCA {v['apca']:.1f}", file=sys.stderr)
        print("--- layers (old -> new) ---", file=sys.stderr)
        for l in m["layers"]:
            print(f"{l['label']:<34} {l['wcag_old']:.2f} -> {l['wcag']:.2f}   {l['a']} / {l['b']}", file=sys.stderr)
        print("--- off-family hues ---", file=sys.stderr)
        for h in m["hues"]:
            if h["off_family"]:
                print(
                    f"{h['key']:<26} {h['hex']}  L {h['L']:.3f} C {h['C']:.4f} H {h['H']:.1f}",
                    file=sys.stderr,
                )
        print(f"out-of-gamut: {m['out_of_gamut']}", file=sys.stderr)
        reg = [d for d in m["deltas"] if d["regressed"]]
        print(f"regressions: {len(reg)}", file=sys.stderr)
        for d in reg:
            print("  ", d, file=sys.stderr)


if __name__ == "__main__":
    main()
