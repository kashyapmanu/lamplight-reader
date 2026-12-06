# 08 — Ember Reader: second review

Scope: `PATH/TO/ember-reader.json` (new) against
`research/ember-compact.backup.json` (previous). Read-only review — the theme
file was not modified.

## TL;DR

* **One regression slipped in.** Dark sidebar rows were left at their old
  lightness while the sidebar itself was lifted `0.293 → 0.335`, so the row
  states collapsed: hover `1.26 → 1.08`, active `1.48 → 1.27`, selected
  `1.61 → 1.38`. This is the only real regression from the 12 applied changes.
* **Three structural defects are independent of colour and matter more than
  any remaining token:**
  1. the `68ch` cap is **inert** — at 19px `68ch = 803px` but the chat lane is
     `46rem = 736px`, so the cap never binds. Measured long prose wraps at
     **80.5 chars/line**.
  2. heading hierarchy is **inverted** — body is 19px, but app defaults are
     `h1 20 / h2 18 / h3 16 / h4 14`, so h2–h4 render *smaller than body*.
  3. the user-bubble wildcard `[data-user-message-bubble] *` forces footnote
     refs, file chips and inline code inside bubbles to 19px, flattening
     inline hierarchy.
* **Two dark-mode contrast failures remain:** `textMuted` on the dialog
  surface `4.12` (`−49.7` APCA) and `errorForeground` on `errorSurface`
  `4.66` (`−42.5` APCA). `updateForeground` just misses (`5.06`, `−59.4`).
* **The dark user bubble is too bright** (`2.09×` canvas) and the app-fixed
  link blue `#60a5fa` fails on it (`2.63`). Darkening the bubble to
  `oklch(0.430 0.052 51)` fixes glare, raises bubble text to `7.23`, and a
  scoped link override lifts links to `5.59` on the bubble / `9.46` on canvas.
* **Light mode is solid.** Remaining weaknesses are only weak structural
  edges (`toolbarBorder 1.20`, `sidebarBorder 1.27`), selection `1.27` and
  scrollbar `1.45`.
* **Hue coherence is now good.** No meaningful plum leftovers: only
  near-white `H 325.6` at `C 0.008` and scrollbar `H 349/341` at
  `C 0.006–0.008`, both below the perceptual floor. No change needed.
* Focus rings, status pairs in light mode, code contrast, blockquotes and
  lists all measure fine — no change recommended.

---

## Method

`research/tools/review_audit.py` re-measures every pair in both modes using
the OKLCH → sRGB → WCAG/APCA implementation in
`research/tools/palette_audit.py`, including the extended sidebar, surface,
selection and scrollbar pairs. Raw output is in
`research/tools/review_audit.txt` and `research/tools/review_audit.json`.

The script's automatic `regressed` flag is **not** used as a verdict here: it
treats any WCAG drop as a regression, which is wrong for reverse-polarity
APCA (light text on dark has negative Lc; "more negative" is *better*) and
for deliberate trade-offs like the canvas lift. Every delta below was
interpreted by hand.

Layer ratios are WCAG contrast ratios between two surfaces; they are used
only to judge separation, not text legibility.

---

## 1. What the applied changes did

The 12 applied changes fixed the previous hue mess (plum neutrals) and the
dark glare (canvas `0.246 → 0.295`, text `#fffaff → #f4efeb`). Verified good:

| Pair | Before | After | Verdict |
|---|---|---|---|
| dark text / canvas | 15.78 | 12.23 | still AAA, less glare |
| dark text / sidebar | 13.65 | 10.60 | still AAA |
| dark accent / canvas | 7.37 | 7.79 | improved |
| light text / canvas | 16.26 | 15.82 | unchanged in practice |
| light accent / canvas | 5.72 | 5.72 | unchanged |
| light focus / canvas | 5.72 | 5.72 | unchanged |

The one genuine loss is the dark sidebar row set, because the sidebar moved
and the rows did not (next section).

---

## 2. P0 — fixes that affect reading or fail a criterion

### 2.1 Dark sidebar row states collapsed (regression)

The sidebar was lifted to `oklch(0.335 0.030 47)` (`#443229`) but
`sidebarRowHover/Active/Selected` kept values tuned for the old `0.293`
sidebar. Measured against the **new** sidebar:

| State | Current | vs sidebar | Previous vs sidebar | Proposed | New vs sidebar |
|---|---|---|---|---|---|
| hover | `#4f3528` | **1.08** | 1.26 | `oklch(0.372 0.047 49.385)` `#55392a` | **1.15** |
| active | `#5d3f2d` | **1.27** | 1.48 | `oklch(0.404 0.052 50.201)` `#60402f` | **1.31** |
| selected | `#654330` | **1.38** | 1.61 | `oklch(0.424 0.056 50.489)` `#674532` | **1.43** |

Text stays comfortable: sidebar ink `9.21` on hover, `7.43` on selected;
`sidebarMutedForeground` `4.68` on selected (AA). The three states remain
monotonic (1.15 / 1.31 / 1.43).

### 2.2 Dark muted text fails on the dialog surface

`textMuted` `0.790` is tuned against canvas (`7.20`), but dialogs use
`surfaceOverlay` `0.435`, where it drops to `4.12`. Popovers
(`surfaceRaised`) are fine at `5.09`:

| Pair | Current | WCAG | APCA | Proposed `0.830` | WCAG | APCA |
|---|---|---|---|---|---|---|
| textMuted / surfaceOverlay | `#c0b9b4` | **4.12 fail** | −49.7 fail | `#cdc6c1` | **4.72 AA** | −57.1 |
| textMuted / canvas | `#c0b9b4` | 7.20 | −61.0 | `#cdc6c1` | 8.24 | −68.4 |

`0.830` clears AA with margin on the dialog (`0.820` would give `4.56`, just
over the line) while keeping an obvious step below `text` (`12.23` on
canvas). `placeholder` (`0.795`) and `secondaryLabel`/`iconMuted` (`0.790`)
are only used on canvas or sidebar and do not need to move.

### 2.3 Dark error and update foregrounds

`errorForeground` passes WCAG by a hair but fails APCA for body text;
`updateForeground` is 0.6 Lc short:

| Pair | Current | WCAG | APCA | Proposed | WCAG | APCA |
|---|---|---|---|---|---|---|
| errorForeground / errorSurface | `#ff6467` | 4.66 | **−42.5 fail** | `oklch(0.800 0.112 23)` `#fea09c` | **6.88** | **−60.0** |
| updateForeground / updateSurface | `#f5bd9a` | 5.06 | −59.4 | `oklch(0.860 0.075 54)` `#f9c4a3` | **5.39** | **−63.1** |

The error value is deliberately desaturated (lightening the red at fixed
chroma goes out of sRGB at `L 0.80`, max in-gamut `C ≈ 0.114`). It still
reads as red at hue 23, and it is in gamut, so the rendered colour equals the
declared colour. `warningForeground` already measures `6.93 / −64.9` — no
change.

### 2.4 Dark user bubble is too bright, and links fail on it

`messageSurface` `oklch(0.480 0.060 51)` is `2.09×` the canvas — a bright
slab in an otherwise dim UI. It is also light enough that the app's fixed
link blue (`--info-foreground: #60a5fa`) drops to `2.63`:

| On the dark bubble | Current `#79543e` | Proposed `0.430` `#674835` |
|---|---|---|
| bubble / canvas | 2.09 | **1.69** |
| message text | 5.85 | **7.23** |
| app link `#60a5fa` | **2.63 fail** | 3.25 (still fail) |
| theme accent `#f9b280` | 3.73 | 4.61 |

Two changes together:

1. `messageSurface` → `oklch(0.430 0.052 51)` (`#674835`). This removes the
   glare and raises all bubble text.
2. Because `--info-foreground` is a **fixed app colour, not a theme role**,
   the link cannot be fixed from the palette. Add a dark-only CSS override:

```css
.dark .chat-markdown a:not(.chat-markdown-file-link) { color: oklch(0.870 0.063 250); }
```

`oklch(0.870 0.063 250)` = `#b6d8fd` (in gamut at that L; the ceiling is
about `C 0.067`). Measured:
bubble `5.59 / −66.0`, canvas `9.46 / −76.6`, dialog `5.41 / −65.3`,
popover `6.69 / −70.0`. It stays in the app's blue family (H 250) and is
intentionally lighter than the fixed default because the surfaces are dark.

---

## 3. P1 — structural readability

### 3.1 The 68ch cap never applies; actual line length is ~80 characters

Measured with the real font (`ui-serif` → New York, variable `opsz≈19` at
19px):

* `ch` = advance of `0` = `11.81px`; `68ch = 803px`.
* Chat lane `--chat-content-max-width: 46rem = 736px`.
* Because `803 > 736`, `.chat-markdown > * { max-width: 68ch }` is inert.
* Long prose wraps at **80.5 chars/line** at 736px (51 lines in the corpus).

`ch` is much wider than average prose (`0.622em` vs ≈`0.45em`), so `68ch`
would be ≈96 prose characters even if it bound. A **55ch** cap = `650px`
measured **68.3 chars/line** (66–68 across test paragraphs) — i.e. 55 `ch`
units buy about 68 real characters. Center the capped blocks so the prose
column does not sit left with a ragged right gutter:

```css
.chat-markdown > :not(pre):not(table):not(.chat-markdown-codeblock) {
  max-width: 55ch;
  margin-inline: auto;
}
```

Code blocks and tables stay at the full 46rem lane. If you want one fewer
knob, `53ch` (`626px`) measures ≈66 cpl.

### 3.2 Heading hierarchy is inverted under the 19px body

App sizes are `h1 1.25rem (20px)`, `h2 1.125rem (18px)`, `h3 1rem (16px)`,
`h4–h6 .875rem (14px)`, weight 600, line-height 1.3. With body forced to
19px, h2/h3/h4 are all smaller than body. Proposed relative scale:

| Level | Current | Proposed | Rendered at 19px |
|---|---|---|---|
| h1 | 20px | `1.55em` | 29.4px |
| h2 | 18px | `1.30em` | 24.7px |
| h3 | 16px | `1.12em` | 21.3px |
| h4 | 14px | `1em` | 19.0px |
| h5 | 14px | `0.95em` | 18.1px |
| h6 | 14px | `0.90em` | 17.1px |

```css
.chat-markdown h1 { font-size: 1.55em; line-height: 1.25; }
.chat-markdown h2 { font-size: 1.30em; }
.chat-markdown h3 { font-size: 1.12em; }
.chat-markdown h4 { font-size: 1em; }
.chat-markdown h5 { font-size: 0.95em; }
.chat-markdown h6 { font-size: 0.90em; }
```

The existing weight 500 and `-0.01em` tracking remain. This restores a
monotonic scale: 29.4 → 24.7 → 21.3 → 19 → 18.1 → 17.1.

### 3.3 User-bubble wildcard inflates inline elements

The 19px rule includes `[data-user-message-bubble] *`, which overrides the
bubble's own inline hierarchy:

* footnote refs (`sup`, app `.6875rem`) become 19px;
* file-link chips and inline code chips lose their smaller size;
* nested `span`/`em` lose any size distinction.

`.chat-markdown p/li/td/th/blockquote` already covers the block text, and
`.chat-markdown code` already sets 16px. Remove **only** the wildcard
`[data-user-message-bubble] *` and keep `[data-user-message-bubble]` itself:
the bubble container stays 19px (so unwrapped text and leading-whitespace
spans keep their size), while `sup`, inline code and chips fall back to their
own app rules. Removing the container too would shrink non-paragraph text.

### 3.4 Weak structural edges, selection and scrollbar (light)

These are not text-contrast failures (decorative edges are exempt), but they
are the only cues separating flat surfaces:

| Token | Current | vs background | Proposed | New |
|---|---|---|---|---|
| light `toolbarBorder` | `#eee0d9` | **1.20** | `oklch(0.870 0.022 50)` `#e1d0c8` | **1.39** |
| light `sidebarBorder` | `#dad0ce` | **1.27** | `oklch(0.830 0.018 40)` `#d2c4bf` | **1.43** |
| light `terminalSelection` | `#ebdad1` | **1.27** vs canvas | `oklch(0.865 0.040 55)` `#e8ccba` | **1.42** |
| light scrollbar thumb | `rgba(135,134,127,.35)` `#d1cfcc` | **1.45** | alpha `0.48` `#c2c1bd` | **1.69** |

Selection keeps terminal ink at `11.15` (`77.4` APCA), so it remains highly
legible. Dark selection is already `1.78` with ink `6.87 / −81.9` — no change.

### 3.5 Link affordance

The app sets `.chat-markdown a { text-decoration: none }` and only paints a
dotted underline on hover/focus. With body links this relies entirely on
colour, and in dark mode the colour is the failing fixed blue. Add a
persistent, quiet underline:

```css
.chat-markdown a:not(.chat-markdown-file-link) {
  text-decoration: underline;
  text-decoration-thickness: 0.06em;
  text-underline-offset: 0.18em;
  text-decoration-color: color-mix(in oklab, currentColor 50%, transparent);
}
```

This is WCAG 1.4.1-friendly and costs no contrast.

### 3.6 Two imperceptible plum leftovers (cosmetic)

`accentForeground` and `messageActionForeground` are `#fffaff`
(`oklch(0.990 0.008 326)`) — a barely-pink white left from the old palette.
At `C 0.008` it is invisible, but normalising costs nothing and makes the
token set coherent:

`oklch(0.990 0.004 55)` → `#fefbf9`; contrast is unchanged (`5.94` on
accent, `5.90` on messageAction, both `−82.9 / −82.2` APCA).

`terminalScrollbar` (`H 349.5`, `C 0.0059`) and hover (`H 341.2`,
`C 0.0084`) are also below the perceptual floor. They can be normalised to
`H 50` if you want a perfectly uniform set, but there is no visible defect —
**low priority, safe to skip**.

---

## 4. Examined and no change needed

| Item | Measurement | Verdict |
|---|---|---|
| Light `accent / messageSurface` | `4.51` AA / `60.0` APCA | passes AA; the real link is the app blue `#1d4ed8` at `4.93 / 62.2` — also AA. APCA is marginal, but this is a deliberate saturated accent; leave. |
| Light `error / errorSurface` | `5.89` / `69.6` | passes |
| Light `warning / warningSurface` | `5.85` / `73.2` | passes |
| Light `update / updateSurface` | `6.97` / `72.5` | passes |
| Dark `warning / warningSurface` | `6.93` / `−64.9` | passes |
| `searchMatchActive` (both) | `8.38` / `61.6` | WCAG 8.38; APCA marginal only for body, acceptable for a transient highlight |
| Focus rings | light `5.72`, dark `7.79` (3:1 UI `pass`) | passes everywhere, including on `messageSurface` (`4.51` light, `3.73` dark) |
| Code foreground/background | light `15.07`, dark `10.77` | excellent |
| Dark canvas / sidebar | `1.15` | subtle, but `sidebarBorder` `2.59` carries the edge |
| Dark terminal selection | `1.78`; ink `6.87 / −81.9` | fine |
| Blockquote | 2px currentColor @35%, inherit colour | decorative rule, body text contrast unchanged; no change |
| Lists | app disc/decimal, `1.25rem` gutter, `.25rem` gap at 1.65 line-height | readable; no change |
| Tables | cells forced to 19px, app cap `24rem` per cell; wide tables scroll in the app's container | readable; no change, but horizontal scroll is the cost of the 19px rule |
| Light body text on all surfaces | `13.17–15.82` | AAA |
| Off-family hues with `C > 0.02` | only error reds `19–25`, warning/search yellow `65–85` | all semantic; coherent |
| `border` light `2.00` | decorative hairline | accepted as decorative; no change |

**Watch item:** light `input / canvas` is exactly `3.00` (input border,
WCAG 1.4.11 minimum). It passes, but there is zero rounding margin. A small
bump to `oklch(0.640 0.017 39)` (`#968985`) gives `3.16` at no visual cost.
Included as a low-priority entry below.

---

## 5. Proposed changes (machine-readable)

```json
[
  {
    "id": "R01",
    "target": "dark sidebarRowHover",
    "before": "oklch(0.356163 0.042933 49.385)",
    "after": "oklch(0.372 0.047 49.385)",
    "reason": "Sidebar was lifted to 0.335 but hover row was not; state collapsed to 1.08 vs sidebar and became nearly invisible.",
    "measured": "hover/sidebar 1.08 -> 1.15; sidebarForeground/hover 9.80 -> 9.21"
  },
  {
    "id": "R02",
    "target": "dark sidebarRowActive",
    "before": "oklch(0.396617 0.051353 50.201)",
    "after": "oklch(0.404 0.052 50.201)",
    "reason": "Restore the active step after the sidebar lift; keep monotonic row hierarchy.",
    "measured": "active/sidebar 1.27 -> 1.31; sidebarForeground/active 8.33 -> 8.08"
  },
  {
    "id": "R03",
    "target": "dark sidebarRowSelected",
    "before": "oklch(0.416477 0.055442 50.489)",
    "after": "oklch(0.424 0.056 50.489)",
    "reason": "Restore selected separation lost to the sidebar lift.",
    "measured": "selected/sidebar 1.38 -> 1.43; sidebarForeground/selected 7.67 -> 7.43; sidebarMuted/selected 4.83 -> 4.68 (AA)"
  },
  {
    "id": "R04",
    "target": "dark textMuted",
    "before": "oklch(0.790 0.011 55)",
    "after": "oklch(0.830 0.011 55)",
    "reason": "Muted text fails AA on the dialog surface (surfaceOverlay), the main place it is used at small size.",
    "measured": "textMuted/surfaceOverlay 4.12 fail / -49.7 -> 4.72 AA / -57.1; textMuted/canvas 7.20 -> 8.24 (still below text 12.23)"
  },
  {
    "id": "R05",
    "target": "dark errorForeground",
    "before": "oklch(0.702184 0.189226 22.228)",
    "after": "oklch(0.800 0.112 23)",
    "reason": "Error text passes WCAG by a hair but fails APCA for body text; lightening at fixed chroma leaves sRGB, so chroma is reduced at L 0.80 to stay in gamut.",
    "measured": "errorForeground/errorSurface 4.66 / -42.5 fail -> 6.88 / -60.0; rendered #ff6467 -> #fea09c, in gamut"
  },
  {
    "id": "R06",
    "target": "dark updateForeground",
    "before": "oklch(0.841456 0.079585 53.521)",
    "after": "oklch(0.860 0.075 54)",
    "reason": "Update text is just under the APCA body threshold on its own surface.",
    "measured": "updateForeground/updateSurface 5.06 / -59.4 -> 5.39 / -63.1"
  },
  {
    "id": "R07",
    "target": "dark messageSurface",
    "before": "oklch(0.480 0.060 51)",
    "after": "oklch(0.430 0.052 51)",
    "reason": "User bubble is 2.09x the canvas, a bright slab in a dim UI; it also pushes the fixed link blue to 2.63. Darkening removes glare and raises all bubble text.",
    "measured": "bubble/canvas 2.09 -> 1.69; messageForeground/bubble 5.85 -> 7.23; app link #60a5fa/bubble 2.63 -> 3.25; accent/bubble 3.73 -> 4.61"
  },
  {
    "id": "R08",
    "target": ".dark .chat-markdown a:not(.chat-markdown-file-link)",
    "before": "color: var(--info-foreground) /* #60a5fa, fixed app colour */",
    "after": "color: oklch(0.870 0.063 250) /* #b6d8fd */",
    "reason": "--info-foreground is a fixed app colour, not a theme role, so body links cannot be fixed from the palette; the default blue fails on dark surfaces.",
    "measured": "on new bubble 3.25 -> 5.59 / -66.0; canvas 5.49 -> 9.46 / -76.6; overlay 3.14 -> 5.41 / -65.3; popover 3.88 -> 6.69 / -70.0"
  },
  {
    "id": "R09",
    "target": "light sidebarMutedForeground",
    "before": "oklch(0.455 0.014 50)",
    "after": "oklch(0.440 0.014 50)",
    "reason": "Muted sidebar text sits almost exactly on AA when the selected row is behind it.",
    "measured": "sidebarMutedForeground/sidebarRowSelected 4.54 / 55.7 -> 4.84 / 57.4; on sidebar 6.16 -> 6.57"
  },
  {
    "id": "R10",
    "target": "light toolbarBorder",
    "before": "oklch(0.916502 0.01832 49.597)",
    "after": "oklch(0.870 0.022 50)",
    "reason": "Toolbar shares the canvas colour, so this 1px edge is the only separation; 1.20 is at the edge of perceptibility.",
    "measured": "toolbarBorder/toolbar 1.20 -> 1.39"
  },
  {
    "id": "R11",
    "target": "light sidebarBorder",
    "before": "oklch(0.865593 0.011154 35.246)",
    "after": "oklch(0.830 0.018 40)",
    "reason": "Light sidebar differs from canvas by only 1.11, so the border carries the edge; 1.27 is too faint.",
    "measured": "sidebarBorder/sidebar 1.27 -> 1.43"
  },
  {
    "id": "R12",
    "target": "light terminalSelection",
    "before": "oklch(0.899296 0.022939 49.163)",
    "after": "oklch(0.865 0.040 55)",
    "reason": "Selection is the same value as messageSurface and only 1.27 above canvas, so selected terminal text is hard to spot.",
    "measured": "terminalSelection/canvas 1.27 -> 1.42; terminalForeground/selection 12.47 / 83.9 -> 11.15 / 77.4"
  },
  {
    "id": "R13",
    "target": "::-webkit-scrollbar-thumb (light)",
    "before": "background: rgba(135,134,127,0.35)",
    "after": "background: rgba(135,134,127,0.48)",
    "reason": "Light scrollbar thumb composites to only 1.45 against canvas; 0.48 makes it findable without becoming a bar.",
    "measured": "thumb/canvas 1.45 -> 1.69 (#d1cfcc -> #c2c1bd)"
  },
  {
    "id": "R14",
    "target": ".chat-markdown > :not(pre):not(table):not(.chat-markdown-codeblock)",
    "before": "max-width: 68ch",
    "after": "max-width: 55ch; margin-inline: auto",
    "reason": "68ch = 803px at 19px, wider than the 736px lane, so the cap never binds and prose runs at 80.5 chars/line. 55ch = 650px and centers the column.",
    "measured": "80.5 -> 68.3 chars/line on the long-prose corpus (~66-68 across test paragraphs); code/tables stay full width"
  },
  {
    "id": "R15",
    "target": ".chat-markdown h1..h6",
    "before": "h1 1.25rem / h2 1.125rem / h3 1rem / h4-h6 .875rem (app defaults)",
    "after": "h1 1.55em / h2 1.30em / h3 1.12em / h4 1em / h5 .95em / h6 .90em",
    "reason": "With body forced to 19px, h2-h4 render smaller than body, inverting the hierarchy.",
    "measured": "h1 20->29.4px, h2 18->24.7px, h3 16->21.3px, h4 14->19.0px, h5 14->18.1px, h6 14->17.1px"
  },
  {
    "id": "R16",
    "target": "19px selector list (user bubble)",
    "before": ".chat-markdown,...,[data-user-message-bubble],[data-user-message-bubble] *{font-size:19px !important;}",
    "after": "remove only [data-user-message-bubble] * from the 19px selector list; keep [data-user-message-bubble]",
    "reason": "The wildcard flattens footnote refs, file chips and inline code inside bubbles; block text is already 19px via .chat-markdown p/li, and the container keeps unwrapped text at 19px.",
    "measured": "footnote refs return to .6875rem, inline code to 16px, bubble paragraph text stays 19px"
  },
  {
    "id": "R17",
    "target": ".chat-markdown a:not(.chat-markdown-file-link)",
    "before": "text-decoration: none",
    "after": "text-decoration: underline; text-decoration-thickness: .06em; text-underline-offset: .18em; text-decoration-color: color-mix(in oklab, currentColor 50%, transparent)",
    "reason": "Links are distinguished by colour alone until hover/focus; a quiet persistent underline fixes affordance and WCAG 1.4.1 concerns.",
    "measured": "no contrast cost; app's dotted hover underline still layers on top"
  },
  {
    "id": "R18",
    "target": "light accentForeground, light messageActionForeground",
    "before": "oklch(0.990339 0.008411 325.64) /* #fffaff */",
    "after": "oklch(0.990 0.004 55) /* #fefbf9 */",
    "reason": "Last plum-hue leftovers; C 0.008 is invisible but breaks token coherence.",
    "measured": "accent 5.94 / -82.8 -> 5.94 / -82.9; messageAction 5.90 / -82.1 -> 5.90 / -82.2"
  },
  {
    "id": "R19",
    "target": "light input",
    "before": "oklch(0.653 0.017 39)",
    "after": "oklch(0.640 0.017 39)",
    "reason": "Input border is exactly 3.00 against canvas (WCAG 1.4.11 minimum) with no rounding margin.",
    "measured": "input/canvas 3.00 -> 3.16; rendered #9a8d89 -> #968985"
  }
]
```

---

## 6. Notes and caveats

* All OKLCH values are quoted as declared; hex is the rendered sRGB after
  gamut mapping. Every proposed value is in gamut, including R05 and R18.
  The current light `errorForeground` and `warningForeground` are clipped but
  render acceptably; they are not changed here.
* APCA values are shown in Lc with the sign convention of the implementation:
  positive for dark-on-light, negative for light-on-dark. "More negative" is
  better on dark; do not read the automated `regressed` flag at face value.
* The proposed dark link override is the only change that cannot be expressed
  as a theme token, because the app hardcodes `--info-foreground` from its
  `fixed` colour set (`#1d4ed8` light, `#60a5fa` dark).
* Font measurements used the real macOS New York variable font at
  `opsz=19` (the browser's optical size at 19px) and a long prose corpus.
  Georgia was measured as a fallback: at the same `55ch` cap it wraps at
  ~73–75 cpl (still the upper end of comfortable, and down from 85.6 at
  736px), so the cap holds for both fonts but New York is the tighter case.
