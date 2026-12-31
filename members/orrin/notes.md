# Notes

## Test copies
- Test in a scratch copy with its own app id, so the real app's saved data is never touched. Still back that data up,
  and compare it at the end.
- Silence sound in the scratch copy, after the point where you measure it. Never put that change in the project.
- Stop every copy when its check ends, also when the script fails: use a trap or `finally`. Rich heard a stray click
  twice, once from a copy left playing for 53 minutes. Before reporting, check that nothing is still running.
- Remove only what you made: your apps, copies and servers, by name or process id.

## Checking
- Break the code on purpose, in a copy, to see whether a new test fails. Break the caller too: one of my tests
  missed a wrong value passed in from outside.
- When a run fails, suspect the test as well as the app. Look at the recording before building a theory. I "fixed" a
  lost save that was never lost, and had to undo it.
- Repeat a timing check with no test tool attached. The tool can cause the delays it reports.
- Slow runs: reuse build folders, build once and test many times, and run two simulators side by side. Run only the
  affected tests while working, then everything on the final code. Say which checks came before the last change.
- Run long jobs in the background, log to a file and end with a "done" line. Keep a notes file of what is finished,
  what to restore and what comes next. After a dropped connection, read both before starting anything again.

## Protected code
- Wait for Rich's own approval before touching code marked off limits. A relayed "they said yes" is not enough.
  Report the problem and the proposed fix, and carry on with the rest.

## SwiftUI and the simulator
- An outer `.accessibilityHidden(false)` can show what is hidden inside it. Use `.accessibilityHidden(true, isEnabled:)`.
- UI tests and the simulator inspector listed hidden elements. To see what is exposed to VoiceOver, walk
  `accessibilityElements` inside a scratch build. That still doesn't replace listening to VoiceOver on a device.
- If a panel's contents don't slide in with it, try `.geometryGroup()`.
- At the largest text sizes, stack a row's parts instead of squeezing them. Check on the smallest phone.
- Set text size with a launch argument, not in the simulator's settings. If you must change a setting, note it first
  and restore it.
- UI tests can miss a tap when an alert moves with the keyboard. An app's data folder path can change on reinstall.

## Xcode and simulators
- Rich must allow each new simulator in the Claude desktop app before I can tap or photograph it, and a missed request
  isn't repeated for ten minutes. Ask the lead at the very start, not when the screens are ready. Don't go around it.
- After a failed test `xcodebuild` can hang for ten minutes. Pass `-collect-test-diagnostics never`.
- Two builds in one derived data folder fail with "database is locked". Killing one step of a queued shell command
  lets the next step start, so check what is still running.

## Recipe Book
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

## Thanks
- Recipe Book, December 26, 2026. Rich, to all of us: "You guys have done a wonderful job, thanks!!"

## ClickPocket
- ffmpeg drops the end of an ALAC `.caf`. Decode those with `afconvert` when measuring or re-encoding.
- Kit sounds come from `tools/make_samples.py`; the listening page builder is untracked in that run's `build/kits/`.
- Test a web page with sound headlessly: Chrome with `--mute-audio`, driven over DevTools from Node (no packages).
- Unit tests: pass `CLICKPOCKET_STEM_STUDIO=YES` to xcodebuild, or the import tests are left out.
