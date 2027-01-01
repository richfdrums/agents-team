# Notes

From the ClickPocket redesign, my first project.

## Offering directions to Rich
- Three separate directions, each a mockup of the same four screens with the same content, got a clear pick. I drew one.
- They approved the quiet one: space and type carry the order, almost no boxes, one accent for the main action and what's live.
- They wanted some color back, as subtle tints. Next time, offer how much color as its own choice.
- They accepted some settings moving one tap further away. State that cost beside the picture.
- Say honestly what fits badly, such as a theme that loses its character. They decided on it directly.
- Guess: real, playing states helped more than empty screens would have.

## What a spec must say
- A table that adds up every row's height, on the largest and smallest screens, bottom inset included. Mine didn't add up until QA asked.
- Which row grows, which shrinks first, and the exact size where the layout changes.
- The longest real strings, measured in every typeface, and what happens when they don't fit.
- Limits, not just examples: 1 item, the most items, two digits, zero gaps. Check formulas by script over every case.
- Contrast as calculated numbers for every color pair and theme. "All pass" was false when I wrote it from memory.
- What large text does to each row, and what gives way.
- Live and selected states that differ in size or brightness, not only hue.
- A build order where each step still works. Check that the old parts fit the new frame at every step.
- Where every existing function lives. The list of functions made this easy to check.

## What my spec missed
- Lit two-digit numbers overlapped. I scaled the lit number up but gave no rule on its width. Give a maximum width for the enlarged state, and draw two lit digits in the narrowest cell and widest typeface.
- iPad. The app supports it, and I gave it one line: center the content. I drew nothing and QA had nothing to check. List every supported device first, then draw each one.
- I saw that iPad was supported while reading the settings, and didn't raise it. Raise it then.

## Working method
- Read the code before drawing. It holds the real limits and the real words.
- Generate mockups from a script. Layout fixes then reach every screen, and tap targets can be measured.
- Look at every rendered screen after each change. Most overlaps showed only there.
- A browser mockup doesn't prove how the built app sets type. Ask for screenshots from the first build step.

## Recipe book: directions
- Source is in recipe-book, `docs/design/directions/src`. One script draws every screen, so a fix reaches all of them.
- Not drawn yet: upright iPad, keyboard open, search results, a collection, Edit, B's Collections tab, C's More menu.
- Contrast is not measured. Do that in the spec, including the Colorful tiles if they win.
- Lazy-loading images hang a headless screenshot that waits for every image. Force them to load first.
- Cutting PNGs to 256 colors took the pictures from 32 MB to 12 MB and they still looked fine.

## Recipe book: spec (direction B: four tabs, tinted)
- Part 1 is in recipe-book `docs/design/spec.md`. Part 2 has Favorites, Collections, Search, Edit, Send and Recently Deleted.
- `node render.mjs check` in `docs/design/spec/src` draws every screen in every size and mode. Look at them, not only the report: it missed overlapping sidebar rows.
- Test system controls in a throwaway simulator before drawing them. On iOS 27, Back has no label, a toolbar `Label` loses its text, segmented controls ignore text size, and long large titles get cut off.

### Recipe book: spec, part 2

- `node render.mjs check '<regex>'` draws only matching screens. "Overlap … / Done" reports for scrolling sheets are
  content behind the fixed button, not real overlaps. Look at the picture to tell.
- Put `tap` on a span or div, never on an `svg`: the check script fails on it.
- System large titles don't wrap. Measure any title at 60 bold against 353 before using one.
- When a screen lets her make things in more than one place, check the corner button: "Add" beside "New collection"
  would have been two plus signs with different meanings.
- Ask for the person's real text size, mode, device and system version before drawing anything. All four arrived after both
  parts of the spec were done, and changed the main case.
- `node render.mjs ax2` draws the iPhone at large text. To test that for real: `simctl ui <id> content_size accessibility-large`
  and `simctl spawn <id> defaults write com.apple.Accessibility EnhancedTextLegibilityEnabled -bool true`, then restart it.

## Thanks
- Recipe Book, December 26, 2026. Rich, to all of us: "You guys have done a wonderful job, thanks!!"

## ClickPocket: drum kits (issue 16, PR 17)
- Spec is `docs/kits/spec.md`; `node docs/kits/mockups/make.mjs` rewrites the mockups. Compare the built app with it.
- Headless Chrome renders silently: `--headless --mute-audio --screenshot`, `?g=<group>`, `--dump-dom` for widths.
- In zsh, `set -- $g` doesn't split words; use `${=g}`.
- The session scratchpad is shared with teammates. Use a subfolder of your own.
- Check built: preset name width beside "Modern rock kit" at 375; panel heights 148 and 136; large text.
- Asked the lead: every kit needs the same `kit.*` ids, and where an 808 clap would go.

## ClickPocket: setlists (issue 19)
- Spec `docs/setlists/spec.md`; `node docs/setlists/make.mjs` rewrites `mockup.html` (Orbitron embedded, `?g=reach|edit|stage|more|cases`).
- The lead changed the brief mid-run (song count, voice count). Draw the later-shipping control in the mockup and say how the layout looks without it: give its row to the flexible one.
- macOS `sed -i` needs `''`; in a `&&` chain one failure skips the rest, so check the files exist.
- Check built: stage list heights 238/213 (282/257 without Count with); "300" in Orbitron fits 345; add bar with the letter keyboard at 375.
