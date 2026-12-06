# A learning UI that doesn't exhaust people

**TL;DR** — Cognitive-load theory says every decorative pixel competes with the concept being learned, so the theme's job is to make *structure* loud and *chrome* quiet — not to look nice. Ship one restrained accent, a three-step text ladder with a hard legibility floor, semantic callouts that carry icon and label as well as hue, and a syntax palette that separates tokens by lightness as well as hue, because 8% of men can't lean on hue alone. Steal *architecture* from the famous themes, not hex codes: measured on their own backgrounds, several put comments at 1.7–2.8:1. The strongest honest finding is deflationary — syntax highlighting's objective benefit is not demonstrated and dark-vs-light code shows no measurable difference — so spend effort on hierarchy and contrast floors, not palette hunting. The 20-20-20 rule has little clinical support; treat it as a habit, not a therapy.

## What the evidence actually supports

Load-bearing: contrast minimums (WCAG 4.5:1 body / 3:1 large and non-text), ratio arithmetic, CVD prevalence (1 in 12 men), and the randomized comparison of syntax highlighting — eye-movement measures were *non-significantly* worse for black-and-white code, while students still *preferred* colour ([Beelders & du Plessis 2016](https://www.mdpi.com/1995-8692/9/1/1)). A Swedish eye-tracking thesis comparing dark-on-light and light-on-dark code found **no significant difference** in accuracy, time, or gaze behaviour ([Nyqvist & Rutqvist 2019, PDF](https://www.diva-portal.org/smash/get/diva2:1337805/FULLTEXT01.pdf)). So: offer both themes, argue about neither.

Design-community synthesis, useful but not evidence: extraneous load as the removable part of cognitive load ([Laws of UX](https://lawsofux.com/cognitive-load/)); "no more than 3 contrast variations; if everything is contrasted, nothing stands out" ([NN/g](https://www.nngroup.com/articles/visual-hierarchy-ux-definition)). The famous "66 characters" is also tradition, not experiment ([Elements of Typographic Style](http://webtypography.net/2.1.2)).

## Ten recommendations, in priority order

**1. One accent hue, at most three jobs.** Accent means *link*, *current selection*, and *primary action* — nothing else. If headings, borders, icons, and badges are all accent-coloured, the accent stops encoding anything ([NN/g](https://www.nngroup.com/articles/visual-hierarchy-ux-definition)). Everything non-interactive is neutral.

**2. Enforce contrast floors by role, in CI.** Body ≥7:1 (headroom above the 4.5:1 AA floor, because long sessions need margin), secondary ≥4.5:1, chrome/labels and focus rings ≥3:1 ([WCAG 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)). Test it — palettes drift the moment someone adds a variant.

**3. Fix comment and secondary-text colours first. This is where themes fail.** Computed against each palette's own background:

| Palette (dark variant) | Body | Secondary | Comment/faint |
|---|---|---|---|
| Solarized Dark `base0`/`base03` | 4.75:1 | 5.61:1 (`base1`) | **2.79:1** (`base01`) |
| Rosé Pine | 13.4:1 | 5.48:1 (`subtle`) | **3.42:1** (`muted`) |
| Tokyo Night | 8.1:1 | — | **2.76:1** (`#565f89`) |
| Gruvbox Dark | 10.8:1 | — | **4.02:1** (`#928374`) |
| Nord | 9.3:1 | — | **1.69:1** (`#4c566a`) |
| Catppuccin Mocha | 11.3:1 | 7.37:1 (`subtext0`) | 3.36:1 (`overlay0`) |
| Everforest Dark | 7.4:1 | — | 3.21:1 (`grey0`) |

Solarized's *body* text is fine; its muted accents and comment grey are what people actually complain about. Tokyo Night admits it: "many UI elements are intentionally low contrast so as not to distract" ([README](https://github.com/tokyo-night/tokyo-night-vscode-theme)). Use those dim greys for *chrome only*, never for text the learner must read.

**4. A three-step text ramp, not five.** `text` / `muted` / `faint` — the jump to faint is what says "machinery, not content". Catppuccin's guide: "Legibility always comes first" ([style guide](https://github.com/catppuccin/catppuccin/blob/main/docs/style-guide.md)). Primer does the same with a neutral scale, reserving two steps for text and targeting 7:1 in its high-contrast theme ([Primer](https://primer.style/foundations/color/overview)).

**5. Dim tool/work rows structurally, not with opacity.** Shrink the type one step, drop weight, indent under the parent, remove the container and border — then apply a *bounded* colour. A 3:1 faded grey still reads as "system chatter"; `opacity: 0.5` on a 4.5:1 token just becomes unreadable.

**6. Four semantic roles, three signals each.** `note` / `warn` / `success` / `danger`: tinted background (~8–12% of the hue) + 1px border at emphasis + icon **and** text label. Never colour alone ([WCAG 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)). Make warn and danger differ in *lightness* too, or a deuteranope reads caution as confirmation.

**7. A syntax palette that survives greyscale.** Six hues maximum. Convert the theme to greyscale and tokens must still split into distinct bands — keyword, string, comment, number, identifier. That's the CVD test as well, and why blue-vs-purple-only differentiation fails: red-green deficiency hits 8% of men ([Colour Blind Awareness](https://www.colourblindawareness.org/colour-blindness)); Okabe–Ito is the standard safe categorical set ([palette](https://figcanvas.com/blog/okabe-ito-palette-hex-rgb-wong-prism)). Since highlighting buys preference rather than measured comprehension, optimise for scanning structure — not for rainbow.

**8. Code blocks are objects; prose is text — and they want different measures.** Code gets its own surface (+1 elevation step), mono at 13–14px, line-height ≥1.5, horizontal scroll, copy affordance, and a background visibly distinct from the message. Inline code gets a neutral chip, not an accent colour. Prose sits at 60–75 characters ([USWDS](https://designsystem.digital.gov/components/typography/): 45–90; [Baymard](https://baymard.com/research/articles/line-length-readability): 50–60). Between-message spacing should exceed within-message spacing — proximity is the cheapest hierarchy signal there is.

**9. Focus, selection, and search matches must be unmissable and redundant.** 2px ring plus 2px offset at ≥3:1 against the *adjacent* colour ([2.4.7](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)); a single-colour outline on a dark surface disappears. Selection: accent at 20–30% alpha so glyphs stay readable. Search hits: outline **and** underline, so the mark survives CVD and the "is this the right hit" question. Keep a solid, unanimated caret.

**10. Motion quiet by default.** No shimmering skeleton rows in a transcript, no layout shift while tokens stream, transitions ≤150ms, no scroll-jacking. Gate it all behind `prefers-reduced-motion` — scrolling and parallax cause real nausea for vestibular disorders, not just annoyance ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion), [WCAG C39](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)).

Ship two tiers, not twenty palettes: a calm default and a high-contrast variant, both following OS appearance. Palette variety is preference; the ladder and floors are accessibility.

## Habits: what's actually supported

**20-20-20 is folklore with a null result.** In a 432-participant survey, overall symptom scores did not differ between practitioners and non-practitioners (10.8 vs 10.3, p = 0.53), and burning and headache were *more* common in the practising group ([Datta et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10391416/)). A controlled trial varying break intervals found no effect on symptoms, speed, or accuracy (p = .70/.93/.55). Breaks probably help a little; the 20-second cadence is not the mechanism.

What is defensible, and cheap: match screen brightness to the room (a screen much brighter than ambient is the reliable glare source), sit about an arm's length away, keep body type large enough that you aren't squinting, and have the app note long sessions. Treat the break as a habit you're building, not a treatment you're prescribing.

## Sources

- Beelders & du Plessis, *J. Eye Movement Research* 9(1), 2016 — https://www.mdpi.com/1995-8692/9/1/1
- Nyqvist & Rutqvist, *The Impact of Colour Themes on Code Readability*, KTH 2019 — https://www.diva-portal.org/smash/get/diva2:1337805/FULLTEXT01.pdf
- Datta et al., *Indian J. Ophthalmol.* 71(5), 2023 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10391416/
- WCAG 2.2: contrast https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html · non-text https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html · use of colour https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html · focus https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html
- prefers-reduced-motion https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion · https://www.w3.org/WAI/WCAG22/Techniques/css/C39
- Cognitive load https://lawsofux.com/cognitive-load/ · Visual hierarchy https://www.nngroup.com/articles/visual-hierarchy-ux-definition
- Solarized https://ethanschoonover.com/solarized/ · Gruvbox https://github.com/morhetz/gruvbox · Tokyo Night https://github.com/tokyo-night/tokyo-night-vscode-theme · Nord https://www.nordtheme.com/docs/colors-and-palettes · Catppuccin https://github.com/catppuccin/catppuccin/blob/main/docs/style-guide.md · Rosé Pine https://rosepinetheme.com/palette/ · Everforest https://github.com/sainnhe/everforest · Primer https://primer.style/foundations/color/overview
- Okabe–Ito https://figcanvas.com/blog/okabe-ito-palette-hex-rgb-wong-prism · CVD https://www.colourblindawareness.org/colour-blindness
- Line length https://designsystem.digital.gov/components/typography/ · https://baymard.com/research/articles/line-length-readability · http://webtypography.net/2.1.2
