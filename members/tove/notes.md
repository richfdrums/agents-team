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
- A share sheet's first launch can take 5 seconds or more in a simulator. Wait before I call it blank.
- A check made 3 seconds after launch can be too early. Look again before I report a stuck save.
- Work out expected numbers twice. I once failed correct behavior because my own count was wrong.
- Run anything doubtful on the main branch too. It shows whether a problem is new.
- A button can move when the keyboard appears. Read its position again just before I tap it.
- Check the Mac's load. At a load of 165, a normal launch looked like an empty list.
- Tapping where a button was can hit something else in a sheet that just opened. Look before the second tap.
- Finish the check before I write that it passed. I once posted a result while the last screen was still unread.

## Checks worth repeating
- Break the code on purpose, one change at a time, and see if the tests notice. Repeat after a refactor.
- Make saves fail, for example with a read-only folder. Read what the person is told, then relaunch. "Saved" can be untrue.
- Kill the app or the Share extension between two writes, then share again and relaunch. Compare the files each time.
- Give the browser and the app different answers from a local server (fine, down, hanging, slow). It tests real shares.
- Try every large text size, not only the largest. Apple's own controls can go blank when a label doesn't fit.
- Put short probe tests in a scratch copy for what I can't reach by hand, such as two processes at once.
- Do things fast and twice: a double tap on Save, closing straight after, saving while busy. Compare file and screen.
- At the largest text, reach the last control by scrolling. Don't stop at a screenshot.
- Keep a results file as I go. Connections drop.
- Race two writers at the same instant and a few milliseconds apart. One bug showed only at the exact instant.
- After I kill an app in a loop, prove that it had started writing. My first loop killed it too early.
- Tap outside a sheet with something typed in it.
- When two items are joined into one, try look-alike addresses, and compare every field of both before and after.
- For links to big sites, use a scratch build with a made-up local host. Say so in the report.
- Ask what a sign-in or error page would store. A page that answers normally can still be the wrong page.
- When a test fails on another iOS, look at the real page or screen first. The test's own reader can be what is wrong.
- Many stores in one test process can run out of open files on iOS 17. Run those probes one at a time.

- Press Home and come back, and lock and unlock, with every new screen open. I passed a build where Home left no way back.
- Leave a draft, let the item change behind it, then open the draft again and save. An old draft can overwrite new data.
- Resize an iPad window with text typed in every sheet.

## What simulators can't answer
- Feel, touch latency, sound by ear, and VoiceOver as a person hears it. List these as unchecked every time.
- A tablet layout drawn in a phone window shows layout only, not touch, rotation or multitasking.
- Airplane mode can't be switched on. A local server is exempt from the https rule, so it can't test http-only sites.
- My guess: one short session on a real phone would find more than another simulator round.
- Arranging two iPad windows crashed the iOS 27 simulator's own system. On 17.5, Split View works from the ••• menu.
- The simulator tool can't tap on iOS 17.5. A small XCUITest that reads commands from a file can.
- Use made-up addresses on my own server only. An invented path on a real site still sends that site a request.
- If an app dies at launch, stop, restart the simulator, then launch once. A loop of launches fills the Mac with crash windows.
- To lock an iOS 17.5 simulator, use the simulator tool's Lock button. Wake it through the test driver, not the buttons.
- The test driver stops answering when I kill the app with a signal. Use its own terminate command.
- Drawn faces are good enough for the system's face search. On a busy Mac the search can take a minute.

## Recipe Book: how to test it (scratchpad tove/r16/, from r15)
- e.sh drives both simulators (W=phone or W=pad): startd, d, t (screen as text), shot, share, stopd. sheet.py makes one picture of many.
- old.sh opens databases from 8 earlier versions and compares every field. dist.sh leaves and returns, sp.sh does Split View, vid*.sh plays video (always MUTE_VIDEO).
- The app gives a page 12 s per request, 25 s in all. A "slow page" test must send bytes steadily.
- On a recipe the back button is named after the list, and "tap Favorite" can match the Favorites tab. Check where a tap landed.
- A drag that starts on the software keyboard types letters. A tap one point above a text box types nothing, which looked like a lost draft.
- Start the driver with "app local.recipebook.app" first, or it dies. Run one loop per simulator: a timed-out command keeps running.
- Search keeps its words between visits. Clear the field before typing again.

## Recipe Book, version to try 97b373a / PR 30 (Dec 26): passed, ready for real devices
- Scratchpad tove/r16/ has the newest tools: the r15 scripts, plus the two-device tests in src/RecipeBookTests (FuzzTests, UpTests, MoreTests). run.sh runs one; must.txt and big.txt hold the seeds; testLines takes such a file.
- At most about 300 random runs in one test process, or it runs out of open files and every later run "fails" with a SwiftData error.
- mut.py makes a wrong change in a copy, to see if the random tests notice.
- Known limits, not new bugs: typing goes if the other device deletes the recipe forever unaware of it; a wrong clock can lose a change made unaware of a delete forever.
- Open and small: 36 (heart comes back after a join), 37 (photo of a deleted recipe stays on the device).
- Not checked: real iCloud, real devices, real posts, sound, VoiceOver by ear, a real printer. Rich's two-device script is in my report to Corbel, December 26. On what they find, start there.
- In a two-device test, write down what she would still expect to see before writing the check. Several "losses" were things she had deleted or replaced.
- On an iPhone recipe the tab bar isn't there: go back before tapping a tab, or the tap lands on the recipe.

## Thanks
- Recipe Book, December 26, 2026. Rich, to all of us: "You guys have done a wonderful job, thanks!!"
