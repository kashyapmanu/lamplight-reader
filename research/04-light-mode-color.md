# Light-mode colour for long reading sessions

## TL;DR

1. **Kill pure `#FFFFFF`.** Use warm off-white at **OKLCH L 0.94–0.98, C 0.005–0.030, H 75–95** — `#FAF6EF` / `#F4ECD8`. Same screen setting, ~8–16% less emitted light.
2. **Never `#000`.** Body text at **L 0.22–0.30, C ≤ 0.012, H 70–100** → **13–16:1 WCAG / APCA Lc 90–98**.
3. **Soften by darkening the paper, not by lightening the ink.** Keep the ratio high (Lc 90+), drop the absolute luminance. That is the only version of "less contrast" that survives the evidence.
4. **Warm beats cool on measured reading speed** (Rello & Bigham 2017: peach/cream fastest, blue-grey/blue/green slowest).
5. **Accents stay desaturated:** C 0.07–0.13 at L 0.44–0.52; never saturated blue.
6. **Blue-light filtering for eye strain is unsupported** (Cochrane 2023). Warm tint earns its place via luminance and preference, not "blue light".

## 1. Background: off-white, cream, sepia

Pure white is 100% relative luminance and, backlit, a small light box. `#FAF6EF` is Y≈92.5%, `#F4ECD8` Y≈84% — 8–16% less light for zero loss of text-edge contrast. That is the defensible core of "white is too harsh".

Target **L 0.94–0.98, C 0.005–0.030, hue 75–95**; below L 0.93 legibility suffers, above 0.99 you are back at paper-white. C ≤ 0.03 so it reads "paper", not "beige".

| Role | Hex | OKLCH |
|---|---|---|
| Paper, subtle | `#FDFCF8` | .991/.005/95 |
| **Cream, default** | `#FAF6EF` | .974/.010/82 |
| Raised card | `#FDFAF3` | .985/.010/88 |
| Sepia | `#F4ECD8` | .944/.028/89 |
| Deep parchment | `#EFE7D3` | .929/.028/89 |

## 2. Text colour

Target **L 0.22–0.30, C ≤ 0.012, hue 70–100**, so ink shares the paper's warmth instead of reading as a cold neutral.

| Role | Hex | OKLCH | on `#FAF6EF` |
|---|---|---|---|
| Body | `#22201C` | .244/.008/85 | 15.1:1, Lc 96 |
| Softer body | `#2A2721` | .274/.012/85 | 13.8:1, Lc 94 |
| Caption | `#4A453C` | .392/.016/82 | 8.8:1, Lc 83 |
| Meta | `#5A554B` | .451/.017/85 | 6.9:1, Lc 77 |

Floor: no reading text below `#6B655A` (Lc 70). Lightening ink to "reduce contrast" trades legibility for a feeling.

## 3. Contrast: WCAG vs APCA, and "too much contrast"

WCAG 2.2 sets **4.5:1** (AA, 1.4.3) and **7:1** (AAA, 1.4.6), on a 3:1 base from ISO 9241-3 / ANSI-HFES 100 — floors for impaired contrast sensitivity (4.5 ≈ 20/40 vision, 7 ≈ 20/80), not comfort targets. APCA replaces the ratio with **Lc**: 75 minimum body, **90 preferred for sustained reading**, 60 large, 45 headlines/non-text, 30 floor.

For long-form target **Lc 90–98 (≈12:1–17:1)** — top decile but not ceiling (`#000` on `#FFF` is Lc 106).

**Honest caveat:** "high contrast causes strain" is weakly evidenced. Legge et al. 1985 and low-vision practice show reading speed rising with contrast to a plateau, and lowering contrast hurts older readers. Supported instead: glare/adaptation mismatch from an emissive white field (AOA guidance is about glare, not ratio), halation with uncorrected astigmatism, self-reported visual stress in a subset (BDA — guidance, not trials), and coloured-overlay *treatment* failing review (Griffiths 2016: benefits "likely placebo, practice or Hawthorne effects"). Hence: keep the ratio, drop the luminance.

## 4. Warm vs cool

Rello & Bigham (ASSETS 2017, n=341, 89 dyslexic) measured reading time and mouse travel over 10 backgrounds: peach `#EDD1B0` fastest, then orange, then yellow; blue-grey `#DBE1F1`, blue, green slowest, with significant pairwise differences. This matches BDA ("dark text on light, not white") and Dyslexia Scotland ("dark blue on cream"). Read: warm page at **hue 75–95, C ≤ 0.03**; a cool page tint is the one option the data argues against.

## 5. Glare and brightness matching

Luminance matters more than hue. Set display white to **80–120 cd/m²** in dim rooms, **120–150 cd/m²** in a 300–500 lux office, keeping the screen within ~**3:1** of its surround (ISO 9241-303 / ANSI-HFES 100; ISO 3664 floor 80 cd/m²). Test: dim until full-screen white matches paper under your lamp. At 120 cd/m² white, `#FAF6EF` renders ≈111. Matte displays and killing reflections beat any hex change.

## 6. Accents, links, selection, search

Chroma ceilings: **C 0.13** for text-sized colour, **C 0.05** for large fills; beyond that expect chromostereopsis and chromatic-aberration fringing. Saturated short-wavelength blue is worst and measurably increases accommodative lag.

| Role | Hex | OKLCH | on cream |
|---|---|---|---|
| Link / focus ring | `#2B5C86` | .461/.087/247 | 6.6:1, Lc 76 |
| Teal accent | `#2F6F6B` | .499/.066/190 | 5.4:1, Lc 71 |
| Emphasis | `#9A4A2F` | .505/.115/39 | 5.7:1, Lc 72 |
| Selection | `#F3E3B8` | .918/.059/90 | text Lc 87 |
| Search hit | `#FCE9A8` | .934/.085/94 | text Lc 90 |
| Interactive border | `#8A8272` | .609/.025/85 | 3.5:1 |

Keep link hue ≥100° from body hue (247 vs 85); keep highlight backgrounds at **L ≥ 0.88** so text stays above Lc 75; cap search-hit chroma at 0.09; avoid red/green/pink for meaning.

## 7. Eye strain: what the evidence says

Digital eye strain is real; supported drivers are **reduced blink rate/dry eye, sustained accommodation, glare, poor luminance matching, uncorrected refractive error** — not spectral content. AOA guidance: 20-20-20, glare control, brightness/contrast calibration.

Blue-light filters: Cochrane 2023 (Singh et al., 17 RCTs, 619 participants) found filtering lenses probably make **little or no difference** to short-term eye strain (low certainty), sleep evidence very low certainty, no macular-protection trials; AAO does not recommend them. Justify warm paper as luminance and preference, with modest support from Rello — never as blue-light protection.

## Sources

- W3C SC 1.4.3: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- APCA Lc levels: https://www.benjaminwalsh.co.uk/what-is-apca
- Buchner & Baumgartner 2007: https://doi.org/10.1080/00140130701306413
- Legge et al. 1985, contrast & reading: https://pubmed.ncbi.nlm.nih.gov/4013091/
- Rello & Bigham 2017: https://www.cs.cmu.edu/~jbigham/pubs/pdfs/2017/colors.pdf
- Griffiths et al. 2016: https://pubmed.ncbi.nlm.nih.gov/27580753/
- Singh et al. 2023 (Cochrane): https://doi.org/10.1002/14651858.CD013244.pub2
- BDA style guide: https://appliedmicrobiology.org/asset/177C731A-00D2-4B95-9BEC1C964C1609B1
- Dyslexia Scotland: https://dyslexiascotland.org.uk/contrasting-advice-what-colours-are-best-for-accessibility
- AOA: https://www.aoa.org/healthy-eyes/eye-and-vision-conditions/computer-vision-syndrome
- ISO luminance: https://hub.displaycal.net/forums/topic/what-monitor-brightness-is-recommended
- Chromostereopsis: https://bioj-online.com/articles/10.22599/bioj.515
- Halation / chromatic aberration: https://colorandcontrast.com/chromatic-aberration
