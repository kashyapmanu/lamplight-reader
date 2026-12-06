# Prose fonts for hours of on-screen reading

## TL;DR

- **Serif vs sans is a red herring.** Controlled studies find no reading-speed difference from serifs alone (Arditi & Cho 2005; Lund; Bernard et al.). What matters: x-height, open counters, contrast, spacing, size.
- **Font choice still matters — individually, not by category.** Wallace et al. (2022; 352 readers, 16 fonts) found a **35% within-person speed spread** between a reader's fastest and slowest font, and **no universally best font**. Older readers are penalised far more by a bad pick.
- **Size beats typeface.** Rello/Pielot/Marcos (CHI 2016): readability and comprehension kept improving to **18pt (~24px)**; 10–12pt was worst. Use 17–19px.
- **Legibility is pattern recognition.** Reading flows only when word recognition is subconscious (Microsoft's ClearType research) — so unambiguous `I/l/1`, open counters and even rhythm matter more than serif style.
- **Winner: Charter** (ships with macOS). **Literata** is better still if you'll install one font.

## What the evidence says

**Serifs.** Arditi & Cho varied *only* serif size and found "no difference in legibility between typefaces that differ only in the presence or absence of serifs" — the 5% serif's slight acuity edge came from the extra letter-spacing serifs force. Lund's 72-study review found no valid conclusion; Bernard et al. found no reliable reading-efficiency differences among mainstream web fonts, though readers *preferred* Verdana/Arial. The "sans on screen" rule existed because 60–110 PPI screens couldn't render serifs (Nielsen 2012); it dies at Retina density.

**x-height and crowding.** Legge & Bigelow: reading speed follows *angular* letter size, dropping steeply below a critical print size — so x-height buys apparent size. But too-tall x-heights shrink ascenders/descenders, the cues that shape words. Sweet spot: generous, not squashed (Charter, Literata), not maximal (Merriweather feels dark).

**Letterform distinction.** Atkinson Hyperlegible rejects neo-grotesque uniformity for the opposite principle: differentiate `B/8`, `O/0`, `1/I/l`, open counters, tails, spurs. That is the strongest argument for a tailed `l`, flagged `1` and crossbarred `I` in chat, where identifiers abound.

**Setting** (most of the effect): 17–19px, line-height 1.55–1.65, 60–72ch measure, softened contrast, slightly heavier weight in dark mode.

## The candidates

| Font | Category | Effect on long reading | Availability | Verdict |
|---|---|---|---|---|
| **Charter** | Transitional serif | Carter drew it for 300dpi printers: large x-height, open forms, low-contrast strokes, serifs built to survive coarse rasterising. Forgiving at 15–17px; only 4 styles. | **macOS bundled** | **Best all-round default.** |
| **Literata** | Old-style serif | Play Books commission: *lower* x-height and higher ascenders than Droid Serif, rounder counters, built for long e-reading across renderers. | OFL (install) | Best pure long-form comfort. |
| **Source Serif 4** | Transitional serif | Adobe screen text serif: optical-size axis, large x-height, low contrast, calm rhythm. Neutral; less character. | OFL (install) | Safest "professional" pick. |
| **Iowan Old Style** | Old-style serif | Apple-bundled book face; warmer, more calligraphic; more delicate than Charter at 15px. | **macOS bundled** | Book voice, zero install. |
| **Georgia** | Screen serif | Carter 1993, for low-DPI: huge x-height, slab serifs, wide fit. Bulletproof but wide and dark. | **macOS bundled** | Fallback, not for dense chat. |
| **Newsreader** | Transitional serif | Production Type; brief was continuous on-screen reading. `opsz` 6–72 sturdies text sizes automatically. | OFL (install) | Very good with opsz. |
| **Merriweather** | Screen serif | Big x-height and sturdy, but heavy colour and short ascenders tire the eye at 16px. | OFL (install) | Headings, not marathons. |
| **New York** | Modern serif | Apple's Books/News serif; comfortable, contemporary, good italics. Weak outside Safari. | **macOS bundled** | Nice; poor reach. |
| **Inter** | Neo-grotesque sans | Tall x-height, open apertures, screen-tuned. Optional alternates serif the `I` and tail the `l`. UI-tight for prose. | OFL (install) | Best sans for chat+docs. |
| **Atkinson Hyperlegible (+Next)** | Grotesque sans | Built for character distinction: `1/I/l`, `B/8`, open counters, tails. Next (2025) adds weights and italics. | Free (Braille Institute) | Pick for eye strain. |
| **Lexend** | Wide low-contrast sans | Shaver-Troup's "eyeglass prescription": wide, loose, even rhythm. Evidence largely internal, not peer-reviewed; loose for fluent readers. | OFL (install) | Good for struggling readers. |
| **Source Sans 3** | Humanist sans | Clean and even; `I`/`l` similar, so weaker on code-ish text. | OFL (install) | Fine UI sans. |
| **IBM Plex Sans / Serif** | Neo-grotesque / slab-ish | Plex Serif: large x-height, engineering sturdiness. Plex Sans: deliberate `g`/`a` quirks. | OFL (install) | Plex Serif underrated. |
| **Bookerly** | Kindle serif | Wide, sturdy, generous counters, made for e-ink. | Proprietary | Excellent, can't ship it. |
| **Tiempos** | Commercial serif | Klim's Tiempos Text: superb rhythm and sturdiness at text sizes. | Paid | Superb if budget exists. |
| **Lora** | Calligraphic serif | Brushed, medium contrast; charming, faintly decorative over hours. | OFL (install) | Essays, not marathons. |
| **Crimson Pro** | Garamond revival | Small x-height, high contrast, delicate hairlines — the classic 15px failure mode. | OFL (install) | 19px+ or skip. |
| **EB Garamond** | Garamond revival | Spidery on screen. Twist: NN/g had Garamond **fastest on average (312 WPM)**, for strong readers set generously. | OFL (install) | Charming, conditional. |
| **SF Pro / `system-ui`** | Neo-grotesque sans | Optical sizes, clean, but `I/l/1` ambiguous and tuned for chrome. | macOS system | Great UI, mediocre prose. |

## Ranked top 5 for AI chat + docs, for hours

1. **Charter** — sturdy, low-contrast, large x-height, already installed; survives 15px better than most serifs. Most comfort per unit effort.
2. **Literata** — designed end-to-end for exactly this: long e-reading across devices.
3. **Source Serif 4** — modern, variable, optical-sized; neutral over characterful.
4. **Iowan Old Style** — zero-install like Charter, more bookish warmth, slightly more delicate.
5. **Inter** — if you prefer sans for chat: tall x-height, open apertures, optional `I/l` disambiguation.

Honourable mentions: **Atkinson Hyperlegible Next** for tired eyes; **Georgia** fallback.

## CSS for #1 (no installs, macOS)

```css
.prose {
  font-family: "Charter", "Bitstream Charter", "Iowan Old Style",
               "New York", Georgia, "Times New Roman", serif;
  font-size: 17px;        /* 18px if you sit far from the screen */
  line-height: 1.6;
  max-width: 68ch;
  letter-spacing: 0.002em;
  text-wrap: pretty;
  hanging-punctuation: first;
}
/* dark mode: serifs bloom light-on-dark, so thin the ink, not the weight */
@media (prefers-color-scheme: dark) {
  .prose { color: #d8d8d8; }
}
```

`Charter` resolves on every Mac; Iowan and New York cover the fallback; Georgia and Times cover the rest. Skip `-webkit-font-smoothing: antialiased` — it thins strokes and undoes Charter's sturdiness.

## Sources

- Arditi & Cho 2005 — https://pmc.ncbi.nlm.nih.gov/articles/PMC4612630 · Legge & Bigelow 2011 — https://jov.arvojournals.org/article.aspx?articleid=2191906 · Bigelow 2019 — https://www.sciencedirect.com/science/article/pii/S0042698919301087
- Poole, review incl. Lund 1999 — https://alexpoole.info/blog/which-are-more-legible-serif-or-sans-serif-typefaces · Bernard et al. — https://www.humanfactors.com/newsletters/more_about_fonts.asp
- Wallace et al. 2022 via Nielsen — https://www.nngroup.com/articles/best-font-for-online-reading · Nielsen 2012 — https://www.nngroup.com/articles/serif-vs-sans-serif-fonts-hd-screens/
- Rello, Pielot & Marcos 2016 — https://pielot.org/pubs/Rello2016-Fontsize.pdf · Microsoft ClearType — https://learn.microsoft.com/en-us/typography/cleartype/
- Atkinson Hyperlegible — https://www.brailleinstitute.org/freefont · Google Fonts readability — https://fonts.google.com/knowledge/glossary/readability
- Charter — https://en.wikipedia.org/wiki/Bitstream_Charter , https://practicaltypography.com/charter.html · Literata — https://9to5google.com/2015/05/18/google-play-books-default-font-replace-droid-serif/
- Newsreader — https://www.productiontype.com/news/new_fonts_from_production_type_newsreader · Inter — https://en.wikipedia.org/wiki/Inter_(typeface)
