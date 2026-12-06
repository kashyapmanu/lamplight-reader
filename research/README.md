# Research notes

These notes back the colour, font and spacing choices in Lamplight Reader.

**Read this first:** the reports were written by AI research agents (DeepSeek V4.1 Flash, run through OpenCode) that browsed the web, then checked by a second pass. They are not peer reviewed and I did not verify every citation. Contrast figures were computed by script, and the script's APCA output matches published reference values. Treat the studies as leads to follow up, not settled fact.

| File | Topic |
|---|---|
| `01-prose-fonts.md` | Body fonts for long reading |
| `02-code-fonts.md` | Monospace fonts for code |
| `03-typography-parameters.md` | Size, line height, line length |
| `04-light-mode-color.md` | Light-mode colour |
| `05-dark-mode-color.md` | Dark-mode colour |
| `06-learning-ui.md` | UI choices that help learning |
| `07-palette-audit.md` | Contrast audit of the starting theme ("Ember Compact") |
| `08-review.md` | Second review of the first rewrite |

`tools/` holds the Python scripts used for the contrast numbers (WCAG 2 and APCA). They were run against earlier versions of the theme, so the file paths inside them are placeholders (`PATH/TO/`) you would need to point at a theme file.

Lamplight Reader's final values differ a little from these reports. Later changes (a whiter page, a lighter text step, fixed chat font sizes) were made by hand and were not re-audited.
