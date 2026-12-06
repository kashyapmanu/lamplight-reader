# Lamplight Reader

A warm, low-glare theme for T3 Code, tuned for reading and learning for hours. It has a light and a dark mode.

## Install

1. Copy `lamplight-reader.json` into your T3 Code themes folder (`~/.t3/userdata/themes/`).
2. Select **Lamplight Reader** as your theme.

Delete the file to uninstall. This is the folder T3 Code's own theme guide points to; I have only tested it on one machine, so tell me if it differs on yours.

## What it does

- **Light mode:** a near-white page with a faint cool blue-grey tint on the sidebar, user bubble and code blocks, soft off-black text (never `#000`), and a burnt-orange accent that stands out against the cool surfaces. Body text stays above 4.5:1 contrast.
- **Dark mode:** a lifted warm-brown background and off-white text instead of near-black and near-white. This cuts glare, and muted text is bright enough to read.
- **Chat:** serif body text, a monospace code font, clearer heading sizes, underlined links, and tool rows dimmed less so they stay readable.
- **Popups:** menus and the model picker are about 90% opaque with a blur behind them, so text underneath doesn't show through. Dialogs are solid.

## Opinionated parts

These are my preferences. Delete the matching lines in the `css` field if you don't want them:

- Chat text is fixed at **17px**, code at **16px** and the input box at **17px**. While this theme is active, T3 Code's font size sliders won't change them.
- The attachment button and voice-input button in the composer are hidden.
- The composer is compacted into a single row.
- Dark-mode links are pale blue.
- Chat body text has a 0.2px outline (`-webkit-text-stroke`) to make it slightly sturdier. Remove the last two `css` rules to turn it off.

## Where the numbers come from

The colour choices come from contrast measurements (WCAG 2 and APCA) and a literature pass on screen reading. That pass was done by AI research agents, not a controlled study. Treat it as a starting point:

- Dark-on-light text reads faster than light-on-dark, so light mode is the better default for long reading.
- Softening glare works better by dimming the page than by lightening the text.
- Claims that blue-light filters or the 20-20-20 rule prevent eye strain have weak or null evidence.

## Research

The full notes and the contrast scripts are in [`research/`](research/). They were written by AI research agents and are not peer reviewed, so read the caveats in [`research/README.md`](research/README.md).

## Licence

MIT. See `LICENSE`.
