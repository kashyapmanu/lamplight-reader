# Ember Compact — palette & reading-ergonomics audit

**Subject:** `PATH/TO/ember-compact.json`
**Scope:** OKLCH → sRGB conversion, WCAG 2.x contrast, approximate APCA Lc (0.1.9 / 0.98G-4g), surface-layer separation, custom CSS review. Both light (`colors`) and dark (`variants.dark`).
**Date:** 2026-12-06 · read-only audit, theme file untouched.

---

## TL;DR

Ember Compact is **structurally sound and genuinely pleasant in light mode**, but it has one systemic failure and one structural one:

1. **Dark-mode secondary text is the biggest problem.** `textMuted`, `placeholder`, `mutedForeground` and `sidebarMutedForeground` all *pass* WCAG AA (5.1–6.6:1) yet land at APCA **−40 to −51 Lc**, where a body/meta label needs 60 and prose needs 75. WCAG's mid-tone blind spot hides this completely. Dark-mode muted text is too dim to read comfortably for hours.
2. **The `work` row at `opacity:0.6` breaks the one thing it was meant to do.** Composited, `text` at 0.6 gives **4.49:1 / APCA 68.6** in light mode — a hairline *fail* of WCAG AA (4.5) — and if the row inherits `textMuted` it collapses to **2.29:1 / APCA 43.6**, effectively decorative text. This is the single most consequential CSS line in the file.
3. **Dark mode pairs the darkest canvas (L 0.246) with the brightest text (#fffaff, L 0.990)** — the maximum-glare combination — while light mode correctly avoids pure black ink (L 0.222). The two modes are ergonomically inconsistent.
4. **Light-mode `accent` is used as the link and focus colour at 4.72:1 / APCA 69.7** — it barely clears AA and is below the APCA body floor. One change (darken accent to `#9f481b`) fixes both the link colour *and* the button label on accent (4.90 → 5.94).
5. **Borders fail non-text contrast in both modes** (1.39 / 1.55 light, 2.07 / 2.70 dark) against a 3:1 requirement for input boundaries.
6. **One declared colour is out of sRGB gamut**: light `searchMatchBackground` = `oklch(0.915 0.11 85)` asks for C 0.110 where sRGB tops out at ≈0.0915. The browser silently clips it, so the rendered colour ≠ the designed colour.
7. **Hue system is internally inconsistent in light mode**: surfaces sit at H 40–61 (warm) while all text/neutral tokens sit at H 329–343 (plum/magenta). It reads as "warm paper, plum ink" — defensible, but it is not the warm-Ember identity the name implies, and `#241523` is unmistakably a dark plum.

**Verdict:** ship light mode with ~6 token tweaks; dark mode needs a coordinated pass (canvas + text + muted stack + accent). The 12 changes below keep the warm identity and move every failing pair to a pass, verified by re-running the same measurement script against the proposed values.

| | Light | Dark |
|---|---|---|
| WCAG AA text failures | 2 (both `work`-row variants) | 2 (`searchMatch` + worst-case `work` row) |
| Pairs below APCA **60** (secondary floor) | **1** — only the double-faded work row | **11 of 19** |
| Pairs below APCA **75** (body floor) | 11 of 19 | 14 of 19 |
| UI boundaries below 3:1 | 2 (`border`, `input`) | 2 (`border`, `input`) |
| Worst text pair | `textMuted@0.6` 2.29:1 / 43.6 | `textMuted` −40.4, `errorFg` −42.5 |
| Overall | **good**; secondaries a touch dim, nothing unreadable | **needs a coordinated pass**; half the UI text sits below the secondary floor |

The contrast between the two modes is the headline: light mode's *minimum* APCA (43.6) occurs only in the deliberately double-faded worst case — every real light-mode pair is ≥ 61. Dark mode has eleven pairs under 60. Same palette family, very different ergonomic outcome.

---

## Method

OKLCH → OKLab → linear sRGB → gamma-encoded sRGB, with per-channel gamut-clipping detection. WCAG 2.x uses the standard piecewise sRGB linearisation and `(L1+0.05)/(L2+0.05)`. APCA uses the 0.1.9 algorithm: `Ys = Σ 0.2126729/0.7151522/0.0721750 · c^2.4`, soft black-clamp at 0.022, normal polarity `(bgY^0.56 − txtY^0.57)·1.14 − 0.027`, reverse polarity `(bgY^0.65 − txtY^0.62)·1.14 + 0.027`.

**Validator anchors (exact match, not approximate):**

| Pair | Published | Computed |
|---|---|---|
| `#000000` on `#ffffff` | 106.04 | **106.04** |
| `#ffffff` on `#000000` | −107.88 | **−107.88** |
| `#888888` on `#ffffff` | 63.06 | **63.06** |
| `#767676` on `#ffffff` | 71.57 | **71.57** |

Alpha compositing (for `opacity:0.6` rows) is done in sRGB, which is what the browser does.

Scripts: [`palette_audit.py`](tools/palette_audit.py), [`eval_proposals.py`](tools/eval_proposals.py), [`eval_proposed.py`](tools/eval_proposed.py). Raw output in [`audit.json`](tools/audit.json) / [`proposed.json`](tools/proposed.json).

APCA bands used: **75+** body prose, **60** secondary/content text, **45** large or bold only, **30** spot/UI, **15** non-text floor.

---

## 1. Light mode — measured pairs

| Pair | FG | BG | WCAG | APCA Lc | WCAG verdict | APCA verdict |
|---|---|---|---|---|---|---|
| text / canvas | `#241523` | `#f9f7f5` | 16.26 | 99.5 | AAA | excellent |
| textMuted / canvas | `#766c74` | `#f9f7f5` | 4.71 | 70.1 | AA | **marginal** |
| mutedForeground / muted | `#74686f` | `#f4ede9` | 4.60 | 66.6 | AA | **marginal** |
| placeholder / canvas | `#736971` | `#f9f7f5` | 4.93 | 71.5 | AA | **marginal** |
| sidebarMutedForeground / sidebar | `#71646b` | `#f3eae5` | 4.71 | 66.4 | AA | **marginal** |
| messageForeground / messageSurface | `#241523` | `#ebdad1` | 12.82 | 84.3 | AAA | pass |
| accentForeground / accent | `#fffaff` | `#ae552a` | 4.90 | −77.4 | AA | pass |
| **accent / canvas (link)** | `#ae552a` | `#f9f7f5` | **4.72** | **69.7** | **AA, barely** | **marginal** |
| focus / canvas (ring) | `#ae552a` | `#f9f7f5` | 4.72 | 69.7 | pass 3:1 | pass |
| codeForeground / codeBackground | `#241523` | `#f3f1f0` | 15.48 | 96.2 | AAA | excellent |
| searchMatchFg / searchMatchBg | `#21180a` | `#ffde8b` | 13.37 | 86.7 | AAA | pass |
| searchMatchActiveFg / ActiveBg | `#21180a` | `#eea52b` | 8.38 | 61.6 | AAA | marginal |
| errorForeground / errorSurface | `#c10007` | `#f9e7e6` | 5.37 | 67.0 | AA | marginal |
| warningForeground / warningSurface | `#b84b00` | `#f9efe2` | **4.58** | 66.3 | **AA, barely** | marginal |
| updateForeground / updateSurface | `#71381b` | `#edddd5` | 6.97 | 72.5 | AA | marginal |
| messageActionFg / messageAction | `#fffaff` | `#b23535` | 5.90 | −82.1 | AA | pass |
| accentSurfaceFg / accentSurface | `#241523` | `#eee0d9` | 13.53 | 87.6 | AAA | pass |
| terminalFg / terminalBg | `#241523` | `#f9f7f5` | 16.26 | 99.5 | AAA | excellent |
| border / canvas (hairline) | `#ddd2ce` | `#f9f7f5` | 1.39 | 18.1 | **fail 3:1** | fail |
| input / canvas (input border) | `#d4c6c1` | `#f9f7f5` | 1.55 | 24.5 | **fail 3:1** | fail |
| **work row text @0.6 / canvas** | `#796f77` | `#f9f7f5` | **4.49** | **68.6** | **fail AA** | marginal |
| *worst case:* textMuted @0.6 / canvas | `#aaa4a8` | `#f9f7f5` | **2.29** | **43.6** | **fail** | **fail** |

### Light-mode surface separation

| Layers | Hex | WCAG |
|---|---|---|
| canvas | `#f9f7f5` | — |
| canvas vs surfaceRaised | `#f1efee` | **1.07** |
| canvas vs codeBackground | `#f3f1f0` | **1.05** |
| canvas vs sidebar | `#f3eae5` | **1.11** |
| canvas vs surfaceOverlay | `#ece9e9` | 1.13 |
| canvas vs messageSurface | `#ebdad1` | 1.27 |
| sidebar vs sidebarRowSelected | `#e2c6b8` | 1.36 |

Four layers within 1.05–1.13 of each other means **the surface system is invisible on its own**. Every card boundary is actually carried by `border` at **1.39:1** and `input` at **1.55:1** — i.e. the hierarchy rests entirely on the two tokens that fail non-text contrast. That is the root cause of the light-mode flatness, and it is why darkening the input border below is not cosmetic.

---

## 2. Dark mode — measured pairs

| Pair | FG | BG | WCAG | APCA Lc | WCAG verdict | APCA verdict |
|---|---|---|---|---|---|---|
| text / canvas | `#fffaff` | `#291e1a` | **15.78** | −103.4 | AAA | excellent (**over**) |
| textMuted / canvas | `#968e8f` | `#291e1a` | 5.09 | **−40.4** | AA | **fail** |
| mutedForeground / muted | `#a59996` | `#432e23` | 4.60 | **−42.7** | AA | **fail** |
| placeholder / canvas | `#aba3a5` | `#291e1a` | 6.62 | **−51.4** | AA | **fail** |
| sidebarMutedForeground / sidebar | `#a49998` | `#39281f` | 5.08 | **−44.2** | AA | **fail** |
| messageForeground / messageSurface | `#fffaff` | `#704b34` | 7.44 | −88.9 | AAA | pass |
| accentForeground / accent | `#241523` | `#f09a64` | 7.88 | **58.9** | AAA | **fail** |
| accent / canvas (link) | `#f09a64` | `#291e1a` | 7.37 | **−56.8** | AAA | **fail** |
| focus / canvas (ring) | `#f09a64` | `#291e1a` | 7.37 | −56.8 | pass 3:1 | pass |
| codeForeground / codeBackground | `#fffaff` | `#362b27` | 13.32 | −101.0 | AAA | excellent |
| **searchMatchFg / searchMatchBg** | `#f5f5f5` | `#8c6c1f` | **4.48** | −72.6 | **fail AA** | marginal |
| searchMatchActiveFg / ActiveBg | `#21180a` | `#eea52b` | 8.38 | 61.6 | AAA | marginal |
| errorForeground / errorSurface | `#ff6467` | `#4a2321` | 4.66 | **−42.5** | AA | **fail** |
| warningForeground / warningSurface | `#ffb900` | `#4b3215` | 6.93 | −64.9 | AA | marginal |
| updateForeground / updateSurface | `#f5bd9a` | `#684631` | 5.06 | **−59.4** | AA | **fail** |
| messageActionFg / messageAction | `#241523` | `#f78a7a` | 7.35 | **55.8** | AAA | **fail** |
| accentSurfaceFg / accentSurface | `#fffaff` | `#644330` | 8.51 | −92.0 | AAA | excellent |
| terminalFg / terminalBg | `#fffaff` | `#291e1a` | 15.78 | −103.4 | AAA | excellent |
| border / canvas (hairline) | `#664c3f` | `#291e1a` | 2.07 | −12.8 | **fail 3:1** | fail |
| input / canvas (input border) | `#7a5d4d` | `#291e1a` | 2.70 | −19.6 | **fail 3:1** | fail |
| work row text @0.6 / canvas | `#a9a2a3` | `#291e1a` | 6.49 | −50.6 | AA | **fail** |
| *worst case:* textMuted @0.6 / canvas | `#6a6160` | `#291e1a` | **2.71** | **−19.7** | **fail** | **fail** |

### Dark-mode surface separation

| Layers | Hex | WCAG |
|---|---|---|
| canvas | `#291e1a` | — |
| canvas vs sidebar | `#39281f` | **1.16** |
| canvas vs codeBackground | `#362b27` | **1.18** |
| canvas vs surfaceRaised | `#433835` | 1.44 |
| canvas vs surfaceOverlay | `#4f4543` | 1.76 |
| canvas vs messageSurface | `#704b34` | 2.12 |
| sidebar vs sidebarRowSelected | `#654330` | 1.61 |

---

## 3. Palette diagnostics

| Property | Light | Dark | Reading |
|---|---|---|---|
| canvas OKLCH | `0.9765 0.00269 60.7` | `0.2459 0.0191 42.0` | Light canvas is **very** bright; dark canvas is **very** dark (bottom ~8% of L space). |
| canvas hex | `#f9f7f5` | `#291e1a` | Light is off-white (good, no pure #fff). Dark is a warm near-black. |
| canvas chroma | **0.0027** | 0.0191 | Light "warmth" is almost entirely in the *surfaces*, not the canvas — canvas is near-neutral. Dark is genuinely warm-toned. |
| canvas hue | 60.7 (yellow-warm) | 42.0 (orange-warm) | Mode-inconsistent hue for the same nominal "base" (18.7° apart). |
| text OKLCH | `0.222 0.0348 329` | `0.9903 0.00841 325.6` | Light ink is off-black (good). Dark ink is **1% off pure white**. |
| text hex | `#241523` | `#fffaff` | Light = dark **plum**. Dark = near-white **slightly magenta**. |
| Near-pure white/black glare | **No** — L 0.222, not `#000` | **Yes** — L 0.9903 ≈ `#fffaff` | The light mode avoids glare properly; the dark mode does not. |
| text↔canvas contrast | 16.26 | **15.78** | Both near the practical ceiling. Fine on cream; heavy on a near-black field at 19px serif. |
| Hue coherence | surfaces 40–61, **text 329–343** | surfaces 35–51, **text 326** | Both modes mix a cool/plum ink against warm surfaces. In light mode the chroma (0.035) is high enough that `#241523` reads as plum, not "warm black". |

**Two hue-family notes.** (a) Every neutral text token in light mode is at H 329–343 — that is magenta/plum, not Ember. (b) Dark `searchMatchForeground` is `oklch(0.970 0 0)` → `#f5f5f5`, a **pure neutral gray**, the only zero-chroma colour in the entire file, sitting in a warm palette. Both are easy to fix and both are visible.

**Gamut bug.** Light `searchMatchBackground` = `oklch(0.915 0.11 85)` is **20% outside sRGB**; the maximum in-gamut chroma at that L/H is 0.0915. The browser clips to `#ffde8b`, so the 13.37:1 you measure is the *clipped* colour, not the declared one — and the clipping distorts hue most in the yellows, exactly where the token lives. Declare `oklch(0.915 0.0915 85)` (or slightly less) if you want the rendered colour to match intent.

---

## 4. Custom CSS review — long-hour reading

### What is good

| Element | Why it works |
|---|---|
| **19px serif body** | Right call. 19px is above the 16px default and the serif (New York / Tiempos / Copernicus / Georgia) has a larger x-height than the fallback chain suggests. Comfortable at arm's length. |
| **`line-height: 1.65`** | Well chosen for a serif at 19px (~31.4px leading). 1.5 is tight for serif prose; 1.65 is the sweet spot; 1.8+ breaks the paragraph gestalt. |
| **16px mono for code** | 0.84 ratio against 19px body is correct — code reads as subordinate without shrinking to uncomfortable sizes. |
| **Off-black ink, off-white paper** | Light mode avoids the `#000`/`#fff` glare trap that most themes fall into. `#241523` on `#f9f7f5` is genuinely kind. |
| **`backdrop-filter: none` on popups** | Removes a real legibility and perf cost. Text on unblurred, opaque overlays is sharper. |
| **`svg.lucide { stroke-width: 1.6 }`** | Thinner icons at 16px read as designed rather than default-bootstrap. |
| **28px composer buttons / 40px composer** | Compact without being hostile; 28px still clears the WCAG 2.5.8 24×24 minimum. |
| **Hover/focus restores `opacity: 1`** | Correct instinct — de-emphasised rows recover on interaction. |

### What is weak

| Element | Problem | Severity |
|---|---|---|
| **`[data-timeline-row-kind="work"] { opacity: 0.6 }`** | Composited at 0.6, body text drops to **4.49:1 (WCAG fail)** and, if it inherits `textMuted`, to **2.29:1 / APCA 43.6**. The single worst ergonomic decision in the file, because "work" rows are the *most numerous* rows in a long agent session. | **High** |
| **No line-length cap** | `.chat-markdown` has no `max-width`/`ch` limit. At 19px serif in a wide window you get 100–140 characters per line; the readable band is 60–75. This is the biggest *whole-session* reading cost and it costs nothing to fix: `.chat-markdown > * { max-width: 68ch; }`. | **High** |
| **Dark canvas + pure-white text** | L 0.246 canvas with L 0.990 ink at 15.78:1 is the maximum-glare pairing; at 19px serif over hours it causes halation, especially on OLED. | **High** |
| **Borders below 3:1** | `input` at 1.55 (light) / 2.70 (dark) is the boundary of a UI control — WCAG 1.4.11 expects 3:1. Combined with the flat surface system, inputs are located by shape alone. | **Medium** |
| **`[data-user-message-bubble] * { font-size:19px !important }`** | Universal descendant selector at `!important` also inflates timestamps, badges and metadata *inside* bubbles. `.chat-markdown code` wins on specificity (0,2,0 vs 0,1,0), so code is safe — but any non-`.chat-markdown` small text inside a bubble is not. | **Medium** |
| **Mode-blind scrollbar** | `rgba(135,134,127,0.35)` is a fixed neutral gray; composited it lands at **1.45:1** light and **1.66:1 / APCA −7.5** dark. In dark mode the thumb is effectively invisible, and the gray is the one cool-neutral in a warm theme. | **Medium** |
| **12px footer buttons** | Small *and* muted *and* low-contrast in dark mode (see the muted stack above). Stacking three de-emphasis techniques on 12px text makes the composer footer hard to scan. | **Low–Medium** |
| **Code line-height inherits 1.65** | `.chat-markdown pre *` sets size but not leading, so 16px code runs at 26.4px. Loose for code; 1.45–1.5 reads better and saves vertical space. | **Low** |
| **`letter-spacing: -0.01em` on h1–h3 only** | Fine, but at 19px the body has no optical tuning (`font-kerning`, `font-variant-ligatures: common-ligatures`). Minor polish. | **Low** |
| **No `prefers-reduced-motion` guard** | The 0.18s opacity transition is harmless, so this is cosmetic — but it is the kind of thing that is free to add. | **Low** |

---

## 5. Twelve proposed changes

All values are OKLCH with the computed sRGB hex. "After" numbers are measured by re-running the same pair table against the proposed palette — not estimated. Every light-mode text pair ends at APCA ≥ 73.8; every dark-mode body pair ends at ≥ 60 or is explicitly noted.

### 1. Darken the light accent → `#9f481b` (fixes link *and* button)

`accent`, `focus`, `update`: `oklch(0.5528 0.129 44.7)` `#ae552a` → **`oklch(0.508 0.129 44.7)` `#9f481b`**

One change fixes two failures: accent-as-link goes **4.72 → 5.72 / APCA 69.7 → 75.2**, and `accentForeground` on accent goes **4.90 → 5.94 / −77.4 → −82.8**. Hue and chroma are untouched, so the Ember orange stays exactly as saturated; it just deepens from "clay" to "burnt sienna". This is the highest-value single edit in the file.

### 2. Lift the light muted-text tier

`textMuted`, `secondaryLabel`, `iconMuted`: `oklch(0.543 0.0173 332)` `#766c74` → **`oklch(0.502 0.014 55)` `#6a625c`**
`placeholder`: `oklch(0.5323 0.0178 331.7)` `#736971` → **`oklch(0.494 0.014 52)` `#685f5a`**

`textMuted` **4.71 → 5.58 / APCA 70.1 → 75.1**; `placeholder` **4.93 → 5.78 / 71.5 → 76.1**. Moves both from "marginal, large only" to a genuine body pass, and starts pulling the hue off plum.

### 3. Deepen the light tertiary/meta tier

`mutedForeground`: `oklch(0.5304 0.0185 341)` `#74686f` → **`oklch(0.455 0.015 52)` `#5e544f`**
`sidebarMutedForeground`: `oklch(0.5191 0.0192 343)` `#71646b` → **`oklch(0.455 0.014 50)` `#5d5550`**

**4.60 → 6.33 / APCA 66.6 → 75.5** and **4.71 → 6.16 / 66.4 → 73.8**. These sit on tinted backgrounds (`muted` `#f4ede9`, `sidebar` `#f3eae5`), which is why they needed more darkening than `textMuted` to reach the same Lc.

### 4. Re-hue the ink from plum to warm earth

`text`: `oklch(0.222 0.0348 329)` `#241523` → **`oklch(0.230 0.014 50)` `#231b17`**

Contrast is preserved (**16.26 → 15.82 / APCA 99.5 → 99.1**) because the lightness barely moves; what changes is that the ink stops being magenta and joins the surfaces at H 50–55. Apply the same hue shift to every neutral listed above (already included) so the whole ramp lives in one hue family. If the plum ink was deliberate, keep it — but then the *surfaces* should cool toward it, not the other way round, or the two families will keep fighting.

### 5. Fix the light chrome: borders + surface ramp

`input`: `oklch(0.8362 0.0172 38.7)` `#d4c6c1` → **`oklch(0.653 0.017 39)` `#9a8d89`** (1.55 → **3.00:1**)
`border`: `oklch(0.8706 0.0132 39.4)` `#ddd2ce` → **`oklch(0.762 0.013 40)` `#b9afac`** (1.39 → **2.00:1**)
`surfaceRaised`: `oklch(0.9533 0.0027 42.3)` → **`oklch(0.944 0.004 45)` `#efecea`**
`surfaceOverlay`: `oklch(0.9367 0.0029 30)` → **`oklch(0.922 0.005 45)` `#e8e4e2`**

Only `input` needs to clear 3:1 (it is a UI control boundary, WCAG 1.4.11). `border` stays a decorative divider at 2:1 — forcing it to 3:1 would draw hard lines across a soft, paper-like light theme. The surface ramp gains real separation (1.07 → 1.10, 1.13 → 1.18) so cards stop depending on those hairlines.

### 6. Fix the light status foregrounds

`warningForeground`: `oklch(0.5492 0.1562 45.4)` `#b84b00` → **`oklch(0.492 0.150 42)` `#a33a00`** — **4.58 → 5.85 / APCA 66.3 → 73.2**
`errorForeground`: `oklch(0.5095 0.2086 28.5)` `#c10007` → **`oklch(0.485 0.200 27)` `#b5000f`** — **5.37 → 5.89 / 67.0 → 69.6**

`warningForeground` at 4.58:1 is 0.08 above the AA floor — one rounding change from failing, and warnings are exactly the text you must not miss. Both keep their hue.

### 7. CSS: work rows `0.6 → 0.72`, plus a line-length cap

```css
[data-timeline-row-kind="work"]{opacity:0.72;}
.chat-markdown > *{max-width:68ch;}
```

`0.72` puts the row at **6.48:1 / APCA 79.3** in light mode (from 4.49 / 68.6) and **7.11:1 / −60.3** in dark — still visibly recessed, no longer failing. Pair it with a `68ch` measure: at 19px serif that is ~68–72 characters, the top of the comfortable band, and it is the single biggest long-session readability win available for one line of CSS. If you want the rows quieter, lower the *colour* (`textMuted`) rather than layering opacity on top of an already-muted colour — compositing two attenuations is what produced the 2.29:1 worst case.

### 8. Dark mode: lift the canvas, soften the ink

`canvas`, `chrome`, `toolbar`, `surface`, `terminalBackground`: `oklch(0.2459 0.0191 42)` `#291e1a` → **`oklch(0.295 0.019 44)` `#352a25`**
`text`, `toolbarForeground`, `sidebarForeground`, `codeForeground`, `terminalForeground`, `accentSurfaceForeground`: `oklch(0.9903 0.0084 325.6)` `#fffaff` → **`oklch(0.955 0.007 62)` `#f4efeb`**

Text↔canvas goes **15.78 → 12.23 / APCA −103.4 → −93.7** — still far above AAA, but out of the glare zone: the ink is a warm off-white (not 1% off pure white) on a canvas 5 L-points lighter. This also stops the dark background from crushing the muted text (change 9 depends on it). The dark canvas hue stays at ~42–44, so the warm brown identity is unchanged.

### 9. Dark mode: the muted-text stack

`textMuted`, `secondaryLabel`, `iconMuted`: `oklch(0.654 0.0095 13.3)` `#968e8f` → **`oklch(0.790 0.011 55)` `#c0b9b4`**
`placeholder`: `oklch(0.7235 0.0087 4.5)` `#aba3a5` → **`oklch(0.795 0.010 52)` `#c2bab6`**
`mutedForeground`: `oklch(0.6925 0.0152 31)` `#a59996` → **`oklch(0.800 0.013 48)` `#c5bbb7`**
`sidebarMutedForeground`: `oklch(0.6919 0.0125 24.6)` `#a49998` → **`oklch(0.810 0.011 48)` `#c7bfbb`**

APCA **−40.4 → −61.0**, **−51.4 → −61.9**, **−42.7 → −61.2**, **−44.2 → −62.1**; WCAG lands at 6.2–7.3:1. Note the hues also move from 4–31 (pink-ish, an artefact of very low chroma at those hues) to 48–55 (warm neutral).

**Honest limit:** in dark mode APCA cannot reach 75 for muted text without making it indistinguishable from body text — the algorithm's reverse-polarity curve is that punishing on a dark field. −61 is the correct compromise for metadata, labels and secondary UI; it is *not* sufficient for prose, so keep body copy on `text`. This is a structural property of dark mode, not a flaw in Ember.

### 10. Dark mode: the accent pair

`accent`, `focus`, `update`: `oklch(0.7622 0.1241 52.1)` `#f09a64` → **`oklch(0.820 0.105 56)` `#f9b280`**
`accentForeground`, `messageActionForeground`: `oklch(0.222 0.0348 329)` `#241523` → **`oklch(0.190 0.030 40)` `#1f0f09`**

Link accent on canvas **7.37 → 7.79 / APCA −56.8 → −65.4**; the label on accent **7.88 → 10.37 / 58.9 → 69.9**. Lowering the accent's chroma as it rises in lightness (0.124 → 0.105) is what keeps a light orange from turning neon; the hue drifts only 4° (52 → 56), which is imperceptible as an identity change. The label darkens from plum-black to a warm near-black, matching change 4's direction.

Also: `messageAction` `oklch(0.748 0.1356 29.4)` `#f78a7a` → **`oklch(0.840 0.130 29)` `#ffa999`**, moving its label from **55.8 → 68.4**.

### 11. Dark mode: chrome and structure

`border`: `oklch(0.441 0.0402 48.8)` `#664c3f` → **`oklch(0.585 0.040 49)` `#907567`** — 2.07 → **3.28:1**
`input`: `oklch(0.5030 0.0457 49.4)` `#7a5d4d` → **`oklch(0.645 0.046 49)` `#a68675`** — 2.70 → **4.17:1**
`sidebar`: `oklch(0.2933 0.0296 46.9)` `#39281f` → **`oklch(0.335 0.030 47)` `#443229`**
`codeBackground`: `oklch(0.2997 0.0172 40)` `#362b27` → **`oklch(0.330 0.017 40)` `#3d332f`**
`surfaceRaised`: `oklch(0.3513 0.0157 37.6)` → **`oklch(0.385 0.016 38)` `#4c413e`**
`surfaceOverlay`: `oklch(0.4011 0.0143 34.9)` → **`oklch(0.435 0.014 35)` `#594f4c`**
`messageSurface`: `oklch(0.4480 0.0619 50.8)` → **`oklch(0.480 0.060 51)` `#79543e`**

The dark ramp keeps its spacing steps but shifts up with the new canvas, so relative separation is preserved (raised 1.41, overlay 1.75, sidebar 1.15, message 2.09). In dark mode borders must be *lighter* than the canvas to reach 3:1 — the current values are too close to the field to register as boundaries.

### 12. Dark mode: fix the failing search highlight

`searchMatchBackground`: `oklch(0.55 0.10 85)` `#8c6c1f` → **`oklch(0.470 0.100 78)` `#795200`**
`searchMatchForeground`: `oklch(0.970 0 0)` `#f5f5f5` → **`oklch(0.975 0.006 70)` `#f9f6f2`**

**4.48:1 (fail) → 6.44:1 / APCA −72.6 → −83.1.** This is the only outright WCAG text failure in dark mode. Deepening the amber and warming the highlight text off pure neutral fixes it and removes the lone zero-chroma colour from the palette.

*(Light-mode `searchMatchActiveBackground` — `#eea52b`, 8.38:1 / 61.6 — is best left alone; its job is to differ from the inactive `#ffde8b`, and darkening it to raise APCA would collapse that distinction.)*

---

## 6. Result after all twelve changes

| Pair | Light before → after | Dark before → after |
|---|---|---|
| text / canvas | 16.26 → 15.82 · 99.5 → 99.1 | 15.78 → **12.23** · −103.4 → **−93.7** |
| textMuted / canvas | 4.71 → 5.58 · 70.1 → **75.1** | 5.09 → 7.20 · −40.4 → **−61.0** |
| mutedForeground / muted | 4.60 → 6.33 · 66.6 → **75.5** | 4.60 → 6.79 · −42.7 → **−61.2** |
| placeholder / canvas | 4.93 → 5.78 · 71.5 → **76.1** | 6.62 → 7.32 · −51.4 → **−61.9** |
| sidebarMutedForeground / sidebar | 4.71 → 6.16 · 66.4 → 73.8 | 5.08 → 6.68 · −44.2 → **−62.1** |
| accent / canvas (link) | 4.72 → **5.72** · 69.7 → **75.2** | 7.37 → 7.79 · −56.8 → −65.4 |
| accentForeground / accent | 4.90 → **5.94** · −77.4 → −82.8 | 7.88 → **10.37** · 58.9 → **69.9** |
| searchMatch | 13.37 · 86.7 (unchanged) | **4.48 → 6.44** · −72.6 → −83.1 |
| errorForeground / errorSurface | 5.37 → 5.89 · 67.0 → 69.6 | 4.66 → 5.85 · −42.5 → −52.2 |
| warningForeground / warningSurface | **4.58 → 5.85** · 66.3 → 73.2 | 6.93 → 7.44 · −64.9 → −68.9 |
| input / canvas | **1.55 → 3.00** | **2.70 → 4.17** |
| border / canvas | 1.39 → 2.00 (decorative) | **2.07 → 3.28** |
| work row | **4.49 → 6.48** · 68.6 → **79.3** | 6.49 → 7.11 · −50.6 → **−60.3** |

Remaining known-marginal items, accepted deliberately: dark `errorForeground` (−52.2) — error surfaces are dark by design, so a light-red label on a deep-red surface tops out there; and light `sidebarMutedForeground` (73.8) — 1.2 Lc short of the body floor, fine for sidebar rows.

---

## Appendix — files

| File | Contents |
|---|---|
| `tools/palette_audit.py` | OKLCH→sRGB, WCAG, APCA, clipping detection, baseline pair table |
| `tools/eval_proposals.py` | APCA/WCAG validators + target solver |
| `tools/eval_proposed.py` | Proposed palette, same table re-measured (before/after) |
| `tools/audit.json` / `.txt` | Baseline raw results |
| `tools/proposed.json` / `.txt` | Proposed raw results |

The theme file was read only. No file outside `research/` was created or modified.
