# Dark-mode color for long hours of reading

**TL;DR** — Dark mode is a comfort mode, not a legibility upgrade: dark-on-light reads faster, with the gap widest at small sizes in dim rooms — exactly where dark mode gets used. Ship it well: tinted near-black background (not `#000`), off-white text (not `#FFF`), a text ladder with a real floor, desaturated accents, thinner strokes, light mode still available.

| Role | OKLCH | Hex | vs base |
|---|---|---|---|
| Background (base) | `oklch(0.20 0.012 255)` | `#12161b` | — |
| Background (deep/OLED) | `oklch(0.155 0.012 255)` | `#090c11` | — |
| Surface +1 step | `oklch(0.235 0.012 255)` | `#1a1e24` | 1.09:1, or 1–3% white overlay |
| Text primary | `oklch(0.92 0.008 255)` | `#e1e5ea` | 14.3:1, APCA Lc −89 |
| Text secondary | `oklch(0.78 0.010 255)` | `#b3b8be` | 9.1:1, Lc −63 |
| Text muted | `oklch(0.62 0.014 255)` | `#81878f` | 5.0:1, Lc −38 |
| Accent cyan | `oklch(0.78 0.11 215)` | `#54c9e3` | 9.4:1 |
| Accent teal / green | `oklch(0.80 0.10 180)` / `…145` | `#6dd3c0` / `#95cf96` | ~10:1 |
| Accent amber | `oklch(0.82 0.11 80)` | `#eabc6e` | 10.3:1 |
| Rose / violet | `oklch(0.72 0.10 20)` / `…0.09 300` | `#dc8b8b` / `#ad98d5` | ~7:1 |

## 1. The polarity evidence points one way

Piepenbrock et al. (2013) found a positive-polarity advantage in acuity and proofreading for younger *and* older adults; follow-ups showed pupil size 2.09 vs 3.65 mm and an advantage that *grows as type shrinks* (2014). Buchner & Baumgartner (2007) found it from 5 to 550 lx. Dobres, Chahine & Reimer (2017) reframed it as a "negative polarity *disadvantage*": near-dark, white-on-black needed 122.3 ms vs 84.1 ms at 3 mm; at 4750 lx the gap vanished (86.0 vs 88.7 ms, p = .665). NN/g: light mode wins for normal vision, dark mode for cloudy ocular media. A 2018 study (n=7) found choroidal thickening with dark-mode reading — intriguing, not load-bearing. Material found no readability difference at default grade: dark mode is fine *when designed well*.

## 2. Halation and astigmatism

Bright text on a dark field blooms past the glyph edge (irradiation). Two amplifiers: a dark screen dilates the pupil, exposing the irregular periphery of cornea and lens, and bright-on-dark polarity shows spread that dark-on-light hides. Roughly 30–50% of adults have measurable astigmatism. The widely cited Jason Harrison (UBC, 2002) explanation is folklore-grade — quoted everywhere, peer-reviewed nowhere — but matches the pupil data. Small type and tight leading worsen it; max contrast is the worst case.

## 3. Why not `#000` and `#FFF`

Material uses `#121212`, requiring ≥15.8:1 against white so body text still clears 4.5:1 at the lightest elevation; saturated colors "optically vibrate" on dark ground, and true black destroys the elevation ladder (a shadow needs something darker). Pure black also exposes OLED smearing on scroll. `#FFF` at 21:1 is the halation worst case: Material uses 87% white for high-emphasis text (≈`#e0e0e0` on `#121212`, 14.2:1), 60% medium, 38% disabled. WCAG 2 overstates near-black contrast, so use APCA — Lc 75 minimum, 90 preferred for body text — and treat Lc 90 as a *ceiling* for large/bold type and big color fields.

## 4. Targets, and why

Background: **L 0.17–0.23, C ≤ 0.015**. Below ≈0.15 halation and smearing climb; above ≈0.25 you have a dim light theme with none of the glow reduction.

**Tint.** A slight cool bias (h 250–260, C ≈ 0.01) reads neutral-to-bright and matches system greys; a slight warm bias (h 60–80, C ≈ 0.005) cuts perceived glare but skews muddy. A 2024 IJHCI study found dark mode lowered fatigue at both 450 lx and 3 lx, with **2800 K worst and 4500 K best at night** — warm-neutral, not candle-warm. Night Shift is comfort, not sleep hygiene.

**Accents:** L 0.70–0.82, C 0.08–0.13. Desaturate rather than darken; saturation is what vibrates. Avoid saturated blue at small sizes — sparse foveal S-cones plus longitudinal chromatic aberration make pure blue dim *and* blurry (`#00f` on black is Lc ≈ 16). Shift blue UI toward cyan (h 200–220) and lift L.

**Weight:** irradiation makes light-on-dark look heavier. Drop body text 10–15% (400 → ~350) or set `GRAD` −50 to −100 on variable fonts; keep ≥400 for small labels. Material found grade didn't change measured readability, so treat it as optical polish, not an accessibility fix.

## 5. OLED vs LCD

Savings are OLED-only and scale with black area and brightness: Purdue measured 3–9% total phone power at typical indoor auto-brightness, ~40% at 100% brightness; Samsung claims 25% system-level. LCD backlights stay on, so `#000` there is just dark grey. Caveats: black smearing on scroll, lost elevation without hairline borders, and low-frequency PWM at low brightness (some panels < 500 Hz), felt exactly in the dim conditions dark mode targets.

## 6. When it helps, when it hurts

**Helps:** low ambient light (page glare is the bigger problem); light sensitivity or migraine; cloudy ocular media; OLED at night; glanceable UI, media, code at large sizes.

**Hurts:** bright rooms (reflections dominate, and no polarity gain exists there); long-form prose at 14–16 px, where the advantage for dark-on-light is largest; uncorrected astigmatism.

## 7. Non-negotiables

Body text never below 4.5:1 / Lc 75 at the lightest elevation; cap it near 10–14:1. Offer both themes and honor `prefers-color-scheme` **and** `prefers-contrast`. Add ~5% leading; no light weights under 16 px.

## Sources

- Piepenbrock et al. 2013, *Ergonomics* — https://pubmed.ncbi.nlm.nih.gov/23654206/
- Piepenbrock, Mayr & Buchner 2014, *Human Factors* — https://journals.sagepub.com/doi/10.1177/0018720813515509
- Pupil-size mechanism — https://www.psychologie.hhu.de/fileadmin/redaktion/Oeffentliche_Medien/Fakultaeten/Mathematisch-Naturwissenschaftliche_Fakultaet/Psychologie/AAP/Publikationen/in_press/Piepenbrock-in_press-Smaller_pupil_size_and_better.pdf
- Dobres, Chahine & Reimer 2017 — https://jdobr.es/pdf/Dobres-etal-2017-Ambient.pdf
- NN/g — https://www.nngroup.com/articles/dark-mode/
- Material dark theme — https://m2.material.io/design/color/dark-theme.html · https://m3.material.io/blog/android-dark-theme-tutorial
- Material grade research — https://m3.material.io/blog/readability-research
- Halation — https://www.levelaccess.com/blog/accessibility-for-people-with-astigmatism/ · https://medium.com/@h_locke/why-dark-mode-causes-more-accessibility-issues-than-it-solves-54cddf6466f5
- APCA — https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html
- Blue on dark — https://web.mit.edu/6.813/www/sp18/classes/15-color/
- OLED power — https://engineering.purdue.edu/ECE/News/2022/shedding-light-on-dark-mode-to-save-energy · https://global.samsungdisplay.com/27598/
- PWM flicker — https://www.dxomark.com/flicker-the-display-affliction/
- Color temperature & fatigue — https://www.tandfonline.com/doi/full/10.1080/10447318.2024.2305982
- Irradiation & grade — https://css-tricks.com/dark-mode-and-variable-fonts/ · https://fonts.google.com/knowledge/using_type/breaking_the_rules
