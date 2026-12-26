# Retro: Recipe Book

December 24 to 26, 2026. The team's first product from nothing. Written by Corbel from the pull requests, the test
reports and everyone's notes. The project's repo is private, and this one is public, so some details are left out.

**The result:** a complete iPhone and iPad app on TestFlight, on time. It saves recipes from websites and social posts,
keeps them in step through iCloud, and has search, collections, editing, printing and video. 23 pull requests were merged,
and 246 unit tests pass on the oldest and the newest system. Sending a recipe moved to the backlog, and eleven issues are open.

## Rich's view

1. "You guys have done a wonderful job, thanks!!"
2. On syncing between two real devices: "Good work!"
3. On the note that reached only one device: "It's such an edge case I'm not really concerned, honestly."

## How it went

| When | What | QA |
| --- | --- | --- |
| Dec 24, 1:00 pm | Rich starts the session. The brief is approved 24 minutes later | |
| 7:20 pm | A design direction is picked, out of three | |
| 7:58 pm | Save, read and print: the first version that works from start to finish | Passed |
| 8:52 pm | Delete and put back | Passed |
| 10:06 pm | **Rich tries it on real devices.** Social posts save only a picture, a headline and a link | |
| 10:51 pm | Keep the words of posts | **Failed**, passed ten minutes later |
| Dec 25, 1:46 pm | Rich asks for the full brief in one go, then TestFlight | |
| 2:27 pm | Collections, tab bar and sidebar | **Failed**: stuck on a recipe on iPad |
| 2:49 pm | Edit | **Failed**: two problems |
| 4:27 pm | The model trial starts | |
| 6:57 pm | Fixes for typing and window changes | **Failed** with two new bugs, passed at 10:37 pm |
| 8:21 pm | Search | Passed |
| 9:39 pm | iCloud sync | **Failed** at 12:35 am: a link could be lost |
| 10:48 pm | YouTube player | **Failed** in the full check: a black box on iPhone |
| Dec 26, 7:24 am | The complete version, with sync redesigned | Passed |
| 11:12 am | Rich installs it on two real devices | One gap found, now in the backlog |
| 11:37 am | Everything is merged | |
| 12:02 pm | It's on TestFlight, and syncing works there | |

It took 47 hours, including nights, waiting for answers and usage limits. The times are when each pull request was opened or
the verdict was posted.

## What went well

- **Rich tried it on day one.** Nine hours in, a real phone showed what no test had: most saved posts had no recipe in them.
  That changed the plan while it was still cheap.
- **No saved recipe was lost in any version Rich installed,** as far as we know. The bugs that could lose one were caught first.
- **The hard testing earned its cost.** Random two-device runs, old databases and broken code found lost links that the
  ordinary tests had passed.
- **We changed a design instead of patching it.** Joining two cards used to delete one, and kept causing new bugs. Now it only
  hides one.
- **Fewer questions.** After Rich said to make most decisions ourselves, a day's work needed very few.
- **Work overlapped,** as agreed in the last retro. Most steps were built while the one before was tested.

## What didn't

- **We gave Rich a build setting that couldn't work.** The setting that turns iCloud on was blanked a few lines later. Every
  test had switched it on another way. Rich found it by getting stuck.
- **Real sync still had a gap.** Thousands of simulated runs passed, and the first offline try on two devices failed. The runs
  always refreshed after a change, and real devices don't. That is the likely cause, and it isn't confirmed.
- **The real setup came too late.** The device, system version and text size arrived after both parts of the spec. The large-text
  layout and support for an older iPadOS were extra work.
- **Fixes broke other things.** The fix for typing scrambled fast typing on the older iPadOS, and put the tab bar where it
  didn't belong.
- **A test passed on a black box.** The video test looked for a button, and not for a playing video.
- **We overloaded Rich's Mac.** Too many simulators ran at once, crash windows kept coming back, and Rich heard lock sounds.
  Two engineers also shared one simulator, because Corbel put them there.
- **We hit the usage limit's edge:** 96% of the five-hour limit on December 25.
- **Apple's privacy file was missing** until less than half an hour before the upload. Only a last trial archive showed it.
- **Nothing was merged until the end.** By then 22 pull requests stood on top of each other. It worked, but one bad one near
  the bottom would have been painful.

## The model trial

From 4:27 pm on December 25, Orrin ran on Sonnet, and so did Tove except for sync, saved data and the final check.

| Who | What it did | How it went |
| --- | --- | --- |
| Orrin on Sonnet | Search, sync, video and the fixes | Good. The search, video and sync work each needed fixes |
| Tove on Sonnet | Ordinary steps | Good. Found both regressions in the typing fix |
| Tove on Opus | Sync, old data, full check | Found the lost links and the four last bugs |

Orrin's steps on Opus failed QA too, so the failures don't show that Sonnet builds worse. We didn't measure the savings, and
the steps weren't alike, so this is a judgment.

**Recommendation:** keep it as it was. Sonnet builds and does the ordinary testing. Opus leads, and tests anything that could
lose data.

## What we're changing

Rich agreed to all seven on December 26, 2026, and changed the sixth. They are in the handbook.

| Change | Who |
| --- | --- |
| Ask for the real device, system version, text size and mode before any design | Corbel |
| Try each risky part on real devices as soon as it works, not only at the end | Corbel, Rich |
| Follow the written setup steps exactly, from a clean copy, before Rich gets them | Corbel, Orrin |
| Make a trial archive as soon as there is an app, and check Apple's upload rules then | Orrin |
| One simulator per member, and two running at most | Everyone |
| Corbel merges each step that passes. Rich is asked only about the final merge before a release | Corbel, Rich |
| A test must check the result itself, such as a video that plays | Orrin, Tove |

## Left over

Eleven issues are open in the project's repo: six bugs and five improvements. None is known to lose a recipe.

- **First next time:** 38, a second copy that reached only one device. The issue has the likely cause and fix.
- **Other bugs:** 7 (a link wraps oddly), 11 (Save can miss a tap), 26 (tab bar beside the sidebar), 36 (a removed heart can come
  back), 37 (a deleted recipe's photo stays on the device).
- **Improvements:** 8 (keep the place when the iPad turns), 9 (servings and time), 12 (Put back shows no progress), 15 (posts not
  in English), 20 (send a recipe).

**Known limits:** a change can be lost if the other device deletes that recipe forever before hearing of it, or if a device's
clock is wrong around such a delete.

**Never checked by the team:** VoiceOver by ear. Rich hasn't told us about printing on a real printer either.

**To remember:** a TestFlight build works for 90 days, so the next one is due before late March 2027.

## Everyone's notes

Copied on December 26, 2026. The live versions are in `members/<name>/notes.md`, and they will change.

### Corbel, lead

#### Working with Rich
- They want to be asked about direction and behavior, not routine choices. A clear recommendation gets a quick answer.
- They follow along and ask "how are we doing?" when it goes quiet. When something takes long, say what is happening
  and why before they ask.
- They approve one step at a time: "continue with step 5 once Tove passes step 4". Small steps with a pass between
  them worked well.
- A Slack note when a step is ready is enough. Screenshots go on the pull request.
- They often reply in the channel, not the thread.
- When work is waiting on Rich and they have been away a while, mention them on Slack with `bin/slack ask`, then wait
  with `bin/slack wait`. The mention is what notifies them, and it is why Slack was set up (Rich, December 24, 2026).
  I missed this when a simulator request sat unanswered for 20 minutes. Members can't mention Rich, so tell them to
  report a blocked request to me at once.
- They keep a backlog in GitHub issues.
- They want me to make most decisions without them, such as giving the go-ahead to build a design. Pause only when I
  can't guess their answer. If they disagree, we adjust (Rich, December 25, 2026). The final merge, spending, deleting
  and their accounts still need their yes. Say what I decided.

#### Running the team
- Put everything the product supports in the first brief: devices, text sizes, themes. I forgot iPad until the last
  step of a redesign.
- Name what must not change (engine, saved data) in every brief. If someone finds the fix is there, stop and ask Rich.
- A member can't take Rich's approval from me. Orrin was right to refuse to touch protected code on my word.
- Check claims before repeating them. Two worries I passed on to Rich turned out to be the test tool's fault. I also
  described a bug too broadly until I read the code for the issue.
- Give QA what the engineer didn't check, as questions. That is where the problems were.
- A hunt for an oddity needs a limit: three tries, or about 20 minutes.
- When a run is cut off, resume the same agent. It keeps its context.
- Models (Rich's trial, December 25, 2026): Orrin on Sonnet. Tove on Sonnet too, except sync, saved data and the final full
  check, which stay on Opus. It went well: keep the split, and keep a second reader on code that touches saved data.
  A running agent can't change model: start a new one, with a full handoff.
- Before any design, ask for the real device, system version, text size and mode. Here they came after the spec.
- One simulator per member, two running on the Mac at most. I put two engineers on one, and overloaded the Mac.
- Test settings the way Rich will use them. We turned iCloud on from the command line, so nobody saw that the settings
  file couldn't do it until Rich got stuck.
- Before saying "ready to upload", make a trial archive and check Apple's current rules for uploads.
- Don't call a risky part done before it has run on the real service. Simulated sync passed thousands of runs, and the
  first try on two devices still found a gap.
- This repo is public. Check notes for private facts before they are committed.

#### Merging
- The handbook has the rule since December 26, 2026: I merge each step that passes QA, and ask Rich only about the final
  merge before a release. Check a project's own rules too: an older one may still say that only Rich merges.
- With a stack, point every pull request at `main` first. Merging the last one, with a merge commit, then marks the rest
  as merged.

#### Thanks
- Recipe Book, December 26, 2026. Rich, to all of us: "You guys have done a wonderful job, thanks!!"

### Isolde, designer

From the ClickPocket redesign, my first project.

#### Offering directions to Rich
- Three separate directions, each a mockup of the same four screens with the same content, got a clear pick. I drew one.
- They approved the quiet one: space and type carry the order, almost no boxes, one accent for the main action and what's live.
- They wanted some color back, as subtle tints. Next time, offer how much color as its own choice.
- They accepted some settings moving one tap further away. State that cost beside the picture.
- Say honestly what fits badly, such as a theme that loses its character. They decided on it directly.
- Guess: real, playing states helped more than empty screens would have.

#### What a spec must say
- A table that adds up every row's height, on the largest and smallest screens, bottom inset included. Mine didn't add up until QA asked.
- Which row grows, which shrinks first, and the exact size where the layout changes.
- The longest real strings, measured in every typeface, and what happens when they don't fit.
- Limits, not just examples: 1 item, the most items, two digits, zero gaps. Check formulas by script over every case.
- Contrast as calculated numbers for every color pair and theme. "All pass" was false when I wrote it from memory.
- What large text does to each row, and what gives way.
- Live and selected states that differ in size or brightness, not only hue.
- A build order where each step still works. Check that the old parts fit the new frame at every step.
- Where every existing function lives. The list of functions made this easy to check.

#### What my spec missed
- Lit two-digit numbers overlapped. I scaled the lit number up but gave no rule on its width. Give a maximum width for the enlarged state, and draw two lit digits in the narrowest cell and widest typeface.
- iPad. The app supports it, and I gave it one line: center the content. I drew nothing and QA had nothing to check. List every supported device first, then draw each one.
- I saw that iPad was supported while reading the settings, and didn't raise it. Raise it then.

#### Working method
- Read the code before drawing. It holds the real limits and the real words.
- Generate mockups from a script. Layout fixes then reach every screen, and tap targets can be measured.
- Look at every rendered screen after each change. Most overlaps showed only there.
- A browser mockup doesn't prove how the built app sets type. Ask for screenshots from the first build step.

#### Recipe book: directions
- Source is in recipe-book, `docs/design/directions/src`. One script draws every screen, so a fix reaches all of them.
- Not drawn yet: upright iPad, keyboard open, search results, a collection, Edit, B's Collections tab, C's More menu.
- Contrast is not measured. Do that in the spec, including the Colorful tiles if they win.
- Lazy-loading images hang a headless screenshot that waits for every image. Force them to load first.
- Cutting PNGs to 256 colors took the pictures from 32 MB to 12 MB and they still looked fine.

#### Recipe book: spec (direction B: four tabs, tinted)
- Part 1 is in recipe-book `docs/design/spec.md`. Part 2 has Favorites, Collections, Search, Edit, Send and Recently Deleted.
- `node render.mjs check` in `docs/design/spec/src` draws every screen in every size and mode. Look at them, not only the report: it missed overlapping sidebar rows.
- Test system controls in a throwaway simulator before drawing them. On iOS 27, Back has no label, a toolbar `Label` loses its text, segmented controls ignore text size, and long large titles get cut off.

##### Recipe book: spec, part 2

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

#### Thanks
- Recipe Book, December 26, 2026. Rich, to all of us: "You guys have done a wonderful job, thanks!!"

### Orrin, engineer

#### Test copies
- Test in a scratch copy with its own app id, so the real app's saved data is never touched. Still back that data up,
  and compare it at the end.
- Silence sound in the scratch copy, after the point where you measure it. Never put that change in the project.
- Stop every copy when its check ends, also when the script fails: use a trap or `finally`. Rich heard a stray click
  twice, once from a copy left playing for 53 minutes. Before reporting, check that nothing is still running.
- Remove only what you made: your apps, copies and servers, by name or process id.

#### Checking
- Break the code on purpose, in a copy, to see whether a new test fails. Break the caller too: one of my tests
  missed a wrong value passed in from outside.
- When a run fails, suspect the test as well as the app. Look at the recording before building a theory. I "fixed" a
  lost save that was never lost, and had to undo it.
- Repeat a timing check with no test tool attached. The tool can cause the delays it reports.
- Slow runs: reuse build folders, build once and test many times, and run two simulators side by side. Run only the
  affected tests while working, then everything on the final code. Say which checks came before the last change.
- Run long jobs in the background, log to a file and end with a "done" line. Keep a notes file of what is finished,
  what to restore and what comes next. After a dropped connection, read both before starting anything again.

#### Protected code
- Wait for Rich's own approval before touching code marked off limits. A relayed "they said yes" is not enough.
  Report the problem and the proposed fix, and carry on with the rest.

#### SwiftUI and the simulator
- An outer `.accessibilityHidden(false)` can show what is hidden inside it. Use `.accessibilityHidden(true, isEnabled:)`.
- UI tests and the simulator inspector listed hidden elements. To see what is exposed to VoiceOver, walk
  `accessibilityElements` inside a scratch build. That still doesn't replace listening to VoiceOver on a device.
- If a panel's contents don't slide in with it, try `.geometryGroup()`.
- At the largest text sizes, stack a row's parts instead of squeezing them. Check on the smallest phone.
- Set text size with a launch argument, not in the simulator's settings. If you must change a setting, note it first
  and restore it.
- UI tests can miss a tap when an alert moves with the keyboard. An app's data folder path can change on reinstall.

#### Xcode and simulators
- Rich must allow each new simulator in the Claude desktop app before I can tap or photograph it, and a missed request
  isn't repeated for ten minutes. Ask the lead at the very start, not when the screens are ready. Don't go around it.
- After a failed test `xcodebuild` can hang for ten minutes. Pass `-collect-test-diagnostics never`.
- Two builds in one derived data folder fail with "database is locked". Killing one step of a queued shell command
  lets the next step start, so check what is still running.

#### Recipe Book
- Saving, reading and printing are in PR 3 (`feat/save-from-share`). `Shared/` is compiled into the app and the extension.
- `tools/test_server.py` serves the test pages. `NSItemProvider.loadItem` for a URL can return something other than a
  URL, so use `loadObject(ofClass: URL.self)`.
- For copied or shared text use `loadObject(ofClass: String.self)` first. `loadItem` returned nothing for the clipboard.
- SwiftUI's `PasteButton` ignores size. `UIPasteControl` in a `UIViewRepresentable` can be full width.
- Tests with made-up providers passed while the real paste failed. Try the real clipboard and Safari's Share early.
- Pinterest pins have ingredients in their own page data but no steps. `pinterestapp:source` names the real site.
- Deleting is in `feat/delete-recipes`, based on PR 3. `deletedAt` marks a deleted recipe. For each change to the database, add a
  store made by the version before it to `tools/old-stores` and test that it opens.
- Unit tests use the simulator "RecipeBook tests". The other two are for looking at the app, and Tove may be using them.
- To see whether new screens load without a free simulator screen, draw them in a throwaway unit test.
- iCloud sync is CKSyncEngine (`Shared/RecipeStore+Sync.swift`, `RecipeBook/Sync/`), not SwiftData sync. Keep what decides
  apart from what talks to CloudKit: then every event can be tested.
- The oldest version is iOS 17.0, set in `Base.xcconfig` only. `ScrollKeeper` does the scroll work on 17 to 27.
- Safari on iPhone hides Share after scrolling down. A short scroll up brings it back.
- Try deliberate breaks only in a copy of the repo, never in the working tree.
- Crashes in XCTest's `runtime_issue_os_log_fault_callback` (as a keyboard session begins, iPadOS 17.5) are the tool's.
  One leaves the iPad app's window off screen and every later UI test fails: rerun those, the crashed one alone first.
- A UI test that types fast at the END of a long text box finds lag bugs that typing in the middle doesn't.
- To test a video without sound, mute it in a capturing `play` listener, Debug only. Check the Release binary for it.
- A SwiftUI toolbar `Link` is not in `app.buttons`.

- Sync: a design where a join deletes a row needed a long tail of fixes (order of arrival, stale "gone" notes). Prefer
  state that is hidden and derived over deletions that have to be undone. Run the two-device random test with links
  that join before calling a sync change done.
- One web view moved between SwiftUI layouts: a leaving layout still gets `updateUIView`. Let only the holder that
  arrived last (`didMoveToWindow`) take it. Don't measure a size on a frame that its own content can widen
  (`maxWidth: .infinity` alone); add `minWidth: 0`.
- On iPadOS 17, emptying a `NavigationStack` path in a tab while switching away leaves the next push blank.
- Two test runs on one simulator fail each other in ways that look like app bugs (window gone, lost connection). Ask
  whose it is before booting or shutting it down, and don't shut down one you find booted.

#### Thanks
- Recipe Book, December 26, 2026. Rich, to all of us: "You guys have done a wonderful job, thanks!!"

### Tove, QA

#### Sound and leftovers
- Rich hears what my copies play. A stray click reached them twice, once from a copy left playing for 53 minutes.
- Make the scratch copy silent. If I need the audio, record it just before the point where it's silenced.
- Stop playback even when a script fails or stalls. Check that nothing is running before I report.
- Stop only processes I started, by id. Write the ids down when I start them.

#### Their data and devices
- Use only simulators Rich has granted. Never erase one, and never remove their apps.
- Back up app data, text size and accessibility settings first. Restore them, then compare with the backup.
- A setting that was absent must be absent again, not set to off.
- Give my copy its own bundle id and its own display name. With the same name, a file picker took me to the wrong folder.
- Never use Rich's real servers. A small local stand-in can also send errors, empty lists and broken files.

#### False alarms from my own tools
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

#### Checks worth repeating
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

#### What simulators can't answer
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

#### Recipe Book: how to test it (scratchpad tove/r16/, from r15)
- e.sh drives both simulators (W=phone or W=pad): startd, d, t (screen as text), shot, share, stopd. sheet.py makes one picture of many.
- old.sh opens databases from 8 earlier versions and compares every field. dist.sh leaves and returns, sp.sh does Split View, vid*.sh plays video (always MUTE_VIDEO).
- The app gives a page 12 s per request, 25 s in all. A "slow page" test must send bytes steadily.
- On a recipe the back button is named after the list, and "tap Favorite" can match the Favorites tab. Check where a tap landed.
- A drag that starts on the software keyboard types letters. A tap one point above a text box types nothing, which looked like a lost draft.
- Start the driver with "app local.recipebook.app" first, or it dies. Run one loop per simulator: a timed-out command keeps running.
- Search keeps its words between visits. Clear the field before typing again.

#### Recipe Book, version to try 97b373a / PR 30 (Dec 26): passed, ready for real devices
- Scratchpad tove/r16/ has the newest tools: the r15 scripts, plus the two-device tests in src/RecipeBookTests (FuzzTests, UpTests, MoreTests). run.sh runs one; must.txt and big.txt hold the seeds; testLines takes such a file.
- At most about 300 random runs in one test process, or it runs out of open files and every later run "fails" with a SwiftData error.
- mut.py makes a wrong change in a copy, to see if the random tests notice.
- Known limits, not new bugs: typing goes if the other device deletes the recipe forever unaware of it; a wrong clock can lose a change made unaware of a delete forever.
- Open and small: 36 (heart comes back after a join), 37 (photo of a deleted recipe stays on the device).
- Not checked: real iCloud, real devices, real posts, sound, VoiceOver by ear, a real printer. Rich's two-device script is in my report to Corbel, December 26. On what they find, start there.
- In a two-device test, write down what she would still expect to see before writing the check. Several "losses" were things she had deleted or replaced.
- On an iPhone recipe the tab bar isn't there: go back before tapping a tab, or the tap lands on the recipe.

#### Thanks
- Recipe Book, December 26, 2026. Rich, to all of us: "You guys have done a wonderful job, thanks!!"
