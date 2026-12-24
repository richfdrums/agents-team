# Notes

## Sound and leftovers
- Rich hears what my copies play. A stray click reached them twice, once from a copy left playing for 53 minutes.
- Make the scratch copy silent. If I need the audio, record it just before the point where it's silenced.
- Stop playback even when a script fails or stalls. Check that nothing is running before I report.
- Stop only processes I started, by id. Write the ids down when I start them.

## Their data and devices
- Use only simulators Rich has granted. Never erase one, and never remove their apps.
- Back up app data, text size and accessibility settings first. Restore them, then compare with the backup.
- A setting that was absent must be absent again, not set to off.
- Give my copy its own bundle id and its own display name. With the same name, a file picker took me to the wrong folder.
- Never use Rich's real servers. A small local stand-in can also send errors, empty lists and broken files.

## False alarms from my own tools
- Before I report a failure, I check that my tool didn't cause it. Several "bugs" were mine.
- XCTest snapshots stalled the screen and looked like late steps. Time things with nobody touching the screen.
- A "lost" preset had been saved under another name, because my typing left an old character in. Watch the recording.
- Synthesized taps ran at the wrong speed. Compare with ordinary taps and the clock.
- Check that the setup took. One large-text run was really at normal size, and its passes meant nothing.
- Work out expected numbers twice. I once failed correct behavior because my own count was wrong.
- Run anything doubtful on the main branch too. It shows whether a problem is new.

## Checks worth repeating
- Break the code on purpose, one change at a time, and see if the tests notice. Repeat after a refactor.
- Make saves fail, for example with a read-only folder. Read what the person is told, then relaunch. "Saved" can be untrue.
- Do things fast and twice: a double tap on Save, closing straight after, saving while busy. Compare file and screen.
- At the largest text, reach the last control by scrolling. Don't stop at a screenshot.
- Keep a results file as I go. Connections drop.

## What simulators can't answer
- Feel, touch latency, sound by ear, and VoiceOver as a person hears it. List these as unchecked every time.
- A tablet layout drawn in a phone window shows layout only, not touch, rotation or multitasking.
- My guess: one short session on a real phone would find more than another simulator round.
