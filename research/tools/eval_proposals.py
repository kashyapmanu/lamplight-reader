#!/usr/bin/env python3
"""Self-test APCA/WCAG against published reference values, then solve for
candidate replacement values that hit explicit contrast targets.

Run: python3 eval_proposals.py
"""
import math
import sys

sys.path.insert(0, ".")
from palette_audit import (  # noqa: E402
    oklch_to_srgb,
    hexof,
    wcag,
    apca,
    composite,
)

# ---------------------------------------------------------------- self-test
def hex2rgb(h):
    h = h.lstrip("#")
    return [int(h[i : i + 2], 16) for i in (0, 2, 4)]


print("== APCA reference checks (published -> computed) ==")
refs = [
    ("#000000", "#ffffff", 106.04),
    ("#ffffff", "#000000", -107.88),
    ("#888888", "#ffffff", 63.06),
    ("#767676", "#ffffff", 74.5),
    ("#ffffff", "#888888", -71.3),
]
for fg, bg, expected in refs:
    got = apca(hex2rgb(fg), hex2rgb(bg))
    flag = "OK" if abs(got - expected) < 1.6 else "MISMATCH"
    print(f"  {fg} on {bg}: expected ~{expected:>7.2f}  got {got:>7.2f}  {flag}")

print("\n== WCAG reference checks ==")
for fg, bg, expected in [("#000000", "#ffffff", 21.0), ("#767676", "#ffffff", 4.54)]:
    got = wcag(hex2rgb(fg), hex2rgb(bg))
    flag = "OK" if abs(got - expected) < 0.1 else "MISMATCH"
    print(f"  {fg} on {bg}: expected {expected}  got {got:.2f}  {flag}")


# ---------------------------------------------------------------- solver
def solve_L(C, H, bg_rgb, target_apca, darker_is_better=True, lo=0.05, hi=0.99):
    """Binary search OKLCH L so that |APCA| >= target against bg."""
    def metric(L):
        rgb, _ = oklch_to_srgb(L, C, H)
        return abs(apca(rgb, bg_rgb))

    # ensure achievability
    if metric(lo) < target_apca and metric(hi) < target_apca:
        return None
    a, b = lo, hi
    for _ in range(60):
        mid = (a + b) / 2
        if metric(mid) >= target_apca:
            # shrink toward the "just enough" end
            if darker_is_better:
                lo = mid
            else:
                hi = mid
            b2 = mid
        else:
            if darker_is_better:
                hi = mid
            else:
                lo = mid
    return b2 if metric(b2) >= target_apca else None


def eval_oklch(s, bg_hex, label=""):
    L, C, H = [float(x) for x in s.replace("oklch(", "").rstrip(")").split()]
    rgb, clipped = oklch_to_srgb(L, C, H)
    bg = hex2rgb(bg_hex)
    cr = wcag(rgb, bg)
    lc = apca(rgb, bg)
    print(
        f"  {label:<34} oklch({L:.3f} {C:.3f} {H:.1f}) = {hexof(rgb)}"
        f"  WCAG {cr:>6.2f}  APCA {lc:>7.1f}"
        + ("  [clipped]" if clipped else "")
    )
    return rgb, cr, lc


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "solve":
        pass
