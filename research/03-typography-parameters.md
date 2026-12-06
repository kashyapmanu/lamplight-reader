# Typography parameters for comfortable long-duration on-screen reading

Scope: a chat/markdown reading view, desktop, 16px root, typical ~50–70 cm viewing distance, mixed light/dark. Values assume a screen-optimised sans (Inter, SF, Segoe, Roboto); adjust ±1px for wide or narrow faces.

## TL;DR

| Parameter | Recommended | Acceptable | Evidence |
|---|---|---|---|
| Body size | **16px** (17px for prose-heavy) | 15–18px | Strong that ≥16px beats 10–14px; exact value is convention |
| Line-height | **1.5** (24px @16px); 1.6–1.65 on long measure | 1.45–1.7 | Strong (WCAG 1.4.12 + studies agree "not too tight, not too loose") |
| Measure | **65–72 characters** | 45–90; never >80 for continuous text | Strong for 45–80; 66 is a well-supported convention |
| Message column | **600–660px** at 16px (≈70–76 avg chars); 640–700px at 17px | 560–720px | Moderate (derived from measure, not a direct study) |
| Paragraph gap | **0.9–1em** (14–16px) | 0.75–1.5em | Convention; must survive 2em override (WCAG) |
| Letter-spacing (body) | **0** (normal); +0.01em in dark | −0.005 to +0.02em | Weak / typeface-specific |
| Body weight | **400** light mode, **350–380** dark | 350–450 | Strong: avoid Light/Thin; dark-mode delta is comfort, not proven fluency |
| Heading scale | **1.25×** (16/20/25/31/39) | 1.2–1.333 | Convention |
| Alignment | **Left / ragged right**, no hyphenation | justify only ≥60ch *with* hyphenation | Moderate–strong (left wins on screen; justification evidence mixed) |
| Code size | **0.875em** (14px) | 0.8125–0.9375em | Convention |
| Table/list text | **0.875em**, same leading as body | 0.8125–1em | Convention |

## Size

16px is the consensus floor, not an optimum: Section 508 guidance, USWDS, and a 2025 review of accessibility standards all converge on 16px minimum, 12–13px only for captions and labels ([review](https://dl.acm.org/doi/10.1145/3663547.3759692)). The strongest experimental result is Rello et al.'s eye-tracking study (n=104): readability improved monotonically with size, and comprehension was significantly better at 18pt and 26pt than at 10–14pt, leading them to recommend "18 or larger" ([CHI '16](https://dl.acm.org/doi/10.1145/2858036.2858204)). Treat their points as screen points (≈24px), i.e. evidence for "bigger than you think", not a literal pixel spec. Practical read: 16px is the floor for a dense chat UI, 17–18px is better for reading, and users must be able to reach 200% without breakage. Apple's default is 17pt (iOS) / 13pt (macOS) with an 11pt/10pt floor, and it explicitly warns that thin weights need larger sizes ([HIG](https://developer.apple.com/design/human-interface-guidelines/foundations/typography)).

## Line-height and measure (these two interact)

WCAG 1.4.12 sets 1.5× as the value a layout must *survive*, not necessarily use ([W3C](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing)). 1.5 is also the empirical sweet spot: Beymer found 10pt worse than 14pt; Rello found 0.8 and 1.8 both impair readability with no reliable gain in between; Ling & van Schaik found wider spacing (1.5, 2.0) improved search accuracy and speed on web pages ([Displays 2007](https://doi.org/10.1016/j.displa.2007.04.003)). Above ~75 characters, add leading rather than shrinking type.

Measure: Bringhurst's 45–75 with 66 ideal, 40–50 for columns, and "more than 75–80 too long for continuous reading" ([Elements of Typographic Style, ch. 2](https://archive.org/stream/the-elements-of-typographic-style-robert-bringhurst-z-lib.org/)); Butterick broadens to 45–90 ([practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)); screen studies land at 55 cpl (Dyson) and 50–75 (Baymard). WCAG AAA caps at 80.

**px trap:** CSS `ch` is the width of "0" (~0.6em), wider than average prose (~0.48em), so `max-width: 66ch` yields ~78–82 real characters. Use **60–62ch** (≈600–620px at 16px) if you want a true 66–72. A 720–760px column — common in AI chat UIs — is ~90–95 characters at 16px: too wide unless you raise type to 18px.

## Spacing, tracking, weight

Paragraph gap of ~1em reads as a clear break without opening holes; WCAG only requires that 2em not break anything. Body tracking 0 is right for Inter/SF; Material's +0.5px at 16sp is Roboto-specific ([M3 tokens](https://m3.material.io/styles/typography/type-scale-tokens)). Tighten large headings slightly (−0.01 to −0.02em) — convention, not measured.

Light-on-dark text optically blooms (halation/irradiation), so the same weight looks heavier. Reducing weight ~20–50 units (400→360) or grade −10 to −20 restores perceived parity and avoids layout shift. But the only controlled test found **no significant grade effect on paragraph-reading fluency**; the effect is aesthetic and comfort-based ([CHI '23](https://dl.acm.org/doi/10.1145/3544548.3581552)). What *is* measured: dark text on light is read reliably faster, so keep light mode the default for long reading and never use pure white on pure black.

## Alignment, hyphenation, code, tables, lists

Left-aligned beats justified for search accuracy and preference splits the other way ([Ling & van Schaik 2007](https://doi.org/10.1016/j.displa.2007.04.003)); hinted, hyphenated justification performs about the same as ragged right, but it is easy to get wrong and harmful for dyslexic readers ([summary](https://heyman.info/2023/fill-justified-text-on-the-web)). Disable automatic hyphenation in chat bodies.

Code at 0.875em (14px) with 1.5–1.6 leading; monospace is ~10% wider, so cap blocks near 85–90 characters and scroll horizontally rather than wrapping. Tables at 0.875em, 1.4 leading, 8–10px vertical cell padding, `font-variant-numeric: tabular-nums`, numbers right-aligned. List items inherit body size and leading with a 0.25–0.4em gap; nest at 1.25–1.5em.

## Where evidence is strong vs convention

**Strong:** ≥16px body; 1.5 line-height; 45–80 character measure; left alignment over justification; avoiding Light weights; light-mode default for sustained reading; layouts that survive 200% zoom and WCAG text-spacing overrides.
**Moderate:** exact 66-character ideal; 1.25 heading ratio; code at 0.875em.
**Convention only:** specific column pixel widths, exact paragraph gap, dark-mode weight delta, tracking values, table density. These are craft defaults — pick them, then check them on a real screen rather than trusting the number.
