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
