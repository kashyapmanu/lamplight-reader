# Code fonts for long reading sessions — macOS, terminal, chat code blocks

## TL;DR

**Use JetBrains Mono at 14px/1.55 for web code blocks and 13pt/1.25 in the terminal.** It has the tallest x-height of the mainstream free monos (0.55 em), so it reads big without a size bump, every ambiguous glyph is distinct, it is SIL OFL, and Nerd Font builds exist so terminal TUIs work. If you want zero install and a quieter texture on macOS, **SF Mono** is the best native reader (no ligatures, slashed zero, restricted Apple licence). If you want a font you stop noticing, **Commit Mono**; for warmth and a true italic, **IBM Plex Mono**; for the best-crafted paid face, **Berkeley Mono ($75)**.

Measured x-height across these fonts spans 0.455–0.618 em — a 35% difference at identical pixel sizes. That one number explains most "font X is clearer" claims.

## Comparison

x-height and cell width in em, measured from font binaries (FavTutor, Jul 2026); SF Mono/Menlo are estimates (≈), from Geist Mono's stated match to SF Mono and the Menlo/DejaVu lineage.

| Font | x-height | Cell | Ligatures | Weights | Licence / cost | On macOS? | Disambiguation |
|---|---|---|---|---|---|---|---|
| **SF Mono** | ≈0.53 | narrow (~0.55) | No | Light–Heavy + italics | Apple proprietary, free with dev tools, no redistribution | Ships w/ Xcode/Terminal; else download | Excellent: slashed 0, tailed l, based 1 |
| **Menlo** | ≈0.53 | 0.60 | No | 4 (R/B/I/BI) | Bundled with macOS | Ships | Excellent: slashed 0 |
| **JetBrains Mono** | 0.55 | 0.60 | ~153 (`calt`) | 8 + variable + NL build | SIL OFL, free | Install | Excellent: dotted 0; 1/l/I distinct |
| **Fira Code** | 0.526 | 0.60 | ~86 (`calt`) | 5, **no italic** | SIL OFL, free | Install | Good: slashed 0 by default |
| **Source Code Pro** | 0.486 | 0.60 | None | 7–9 + variable + italic | SIL OFL, free | Install | Good: optional slashed-zero alternates |
| **IBM Plex Mono** | 0.516 | 0.60 | None | 8, true italic, no variable | SIL OFL, free | Install | Good: tailed l, distinct 0 |
| **Berkeley Mono** | 0.52 | 0.50 | 150+, opt-out build | 12 / 5 widths / 2 slants, variable | Commercial, $75 personal, $225+ commercial | Install | Excellent: slashed 0 |
| **Commit Mono** | 0.54 | 0.60 | Opt-in sets | Variable 100–900 in 25s | SIL OFL, free | Install | Excellent; alternates baked at download |
| **Geist Mono** | 0.53 | 0.60 | Yes, off by default (`ss11`) | Variable 100–900 + italic | SIL OFL, free | Install | Good |
| **Monaspace Neon** | 0.513 | 0.62 | 10 opt-in sets | 200–800 + width/slant | SIL OFL, free | Install | **Fair out of box**: l↔1, no slashed 0 by default |
| **Cascadia Code** | 0.518 | 0.586 | ~104 (`calt`) | Variable 200–700 | SIL OFL, free | Install | Good; cursive italic behind `ss01` |
| **Hack** | 0.547 | 0.602 | None | 4 | MIT + Bitstream Vera (rename clause) | Install | Excellent, but alternates need recompiling |
| **Iosevka** | 0.52 | **0.50** | Yes + 19 sets | 9 static, 3 widths | SIL OFL, free | Install/build | Configurable (any 0 variant) |
| **Recursive Mono** | 0.54 | 0.60 | Yes | Variable (CASL/MONO/slnt) | SIL OFL, free | Install | Good; casual axis can soften shapes |
| **Atkinson Hyperlegible Mono** | 0.496 | 0.632 | None | Variable, 4+ styles | SIL OFL, free | Install | **Best**: designed to separate confusables |
| **Victor Mono** | **0.618** | 0.60 | Yes | 7 + cursive italic | SIL OFL, free | Install | Good, but cursive italic divides people |

## What the numbers mean

- **Tall x-height ≠ better**, but it means *bigger at the same px*: JetBrains Mono at 13px reads like Source Code Pro at 15px. Compare at your real size, not in specimens.
- **Cell width is the density lever.** Iosevka and Berkeley Mono at 0.50 em fit ~20% more columns — decisive for split panes, at the cost of cramping `m`/`w`.
- **Low x-height fonts need a size bump.** Source Code Pro (0.486) and Atkinson (0.496) look washed out at 13px on macOS, which dropped subpixel antialiasing in 2018. Try 16px.

## Ligatures and learners

No controlled study has tested whether code ligatures help or hurt comprehension (FavTutor says so explicitly; Butterick argues they "misrepresent the meaning of the code… or cause miscues"). The practical split:

- **Experienced readers** often prefer them: `!=`, `=>`, `->` become single familiar tokens and cut visual noise.
- **Learners** should default them **off**: they hide character count, make deletion unpredictable, and remove the literal glyph-to-symbol mapping a beginner is building.
- Prefer fonts where ligatures are **opt-in** (Geist Mono ships them off; Monaspace and Commit Mono use separate sets). Note: several fonts have no `liga` feature, so switching `liga` off does nothing — you must disable `calt`.

## Size and line-height

| Context | Size | Line-height |
|---|---|---|
| Terminal / TUI | 12–14pt | 1.15–1.3 (start 1.2) |
| Editor | 13–15px | 1.4–1.5 |
| Web code blocks | 14–16px | **1.5–1.6** |
| Low x-height fonts (SCP, Plex, Atkinson) | +1–2px | unchanged |

Code needs more leading than prose at small sizes; 1.6 is a safe web default.

## Ranked top 5

1. **JetBrains Mono** — tallest mainstream x-height, free, complete Nerd Font, nothing weird to unlearn. Best default for terminal + chat + editor.
2. **SF Mono** — densest, quietest reading experience on macOS; no ligatures, slashed zero. Licence blocks redistribution and Nerd Font patching, which is its only real cost.
3. **Commit Mono** — deliberately anonymous, smart kerning evens texture, alternates baked at download so it works in Xcode and old IDEs. Free.
4. **IBM Plex Mono** — warm, true italic, actively maintained (v2.5.0, Jun 2026), no ligatures. Reads smaller; bump a point.
5. **Berkeley Mono** — best-crafted face here, 150+ ligatures with a no-ligature build, variable across three axes. $75, worth it only if you stare at code all day.

## CSS for #1

```css
:root {
  --font-mono: "JetBrains Mono", "JetBrainsMono Nerd Font",
    ui-monospace, SFMono-Regular, "SF Mono", Menlo, Monaco,
    "Cascadia Code", Consolas, "Liberation Mono", monospace;
}

pre, code, kbd {
  font-family: var(--font-mono);
  font-size: 0.875rem;      /* 14px */
  line-height: 1.55;
  font-variant-ligatures: none;   /* learners: off */
  font-feature-settings: "calt" 0, "liga" 0;
  letter-spacing: 0;
  tab-size: 2;
}
```

Drop the two ligature lines once you are comfortable with the syntax; keep `calt 0` rather than `liga 0` alone, since JetBrains Mono's ligatures live in `calt`.

## Sources

- FavTutor, *Best Coding Fonts 2026* (measured metrics) — https://favtutor.com/best-coding-fonts
- JetBrains Mono — https://www.jetbrains.com/lp/mono/
- Commit Mono — https://commitmono.com
- Monaspace — https://monaspace.githubnext.com/
- Iosevka — https://typeof.net/Iosevka/
- Berkeley Mono — https://berkeleygraphics.com/typefaces/berkeley-mono
- SF Mono comparison — https://terminalcandy.com/blog/sf-mono-vs-jetbrains-mono-monaspace-2026
- Atkinson Mono metrics — https://fontier.ai/specimen/atkinson-hyperlegible-mono
- Menlo — https://codefont.dev/fonts/menlo
- Butterick on ligatures — https://daringfireball.net/linked/2020/01/30/butterick-ligatures-programming-fonts
- Ligature trade-offs — https://carets.app/articles/programming-font-ligatures-what-they-are-whether-to-use-them
