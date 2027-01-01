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

## Bass Hub iCloud (issue 22 step 1, worktree `~/Code/bass-hub-sync`, branch `feat/icloud-sync`)
- Xcode on this Mac has NO Apple account (`defaults read com.apple.dt.Xcode` lists none), so `xcodebuild -allowProvisioningUpdates`
  fails with "No Accounts" once a new capability needs a new profile. Only Rich can add it (Xcode > Settings > Accounts, 2FA).
- `devicectl device copy from ... --source /` fails on SplashBoard files. Copy `Library/Application Support` alone, and retry:
  it failed once with "connection no longer valid". iPad backup is in `~/Code/bass-hub-backups/ipad-20261231-1600` (db opens, ok).
- Unsigned compile check of the iPad target: `xcodebuild ... -destination generic/platform=iOS CODE_SIGNING_ALLOWED=NO`.
- Mac: packaged app, ad hoc (`com.github.Electron`), gets EPERM on `~/Library/Mobile Documents` with no prompt. Resigned with the
  Apple Development identity (by SHA-1, to keep the name out of logs) and `--identifier com.richfredericks.basshub.mac`, the
  same read hangs, probably on a TCC prompt that I couldn't see (screencapture fails). Don't run `osascript` against System Events.
- `--user-data-dir` does take effect in the packaged app (probe logged the scratch path).
- `brctl status` showed "SYNC DISABLED (app not installed)" for containers of apps not on this Mac. Check this for ours.

## Bass Hub #21 (links, worktree `~/Code/bass-hub-links`, branch `feat/wishlist-links`)
- Fresh worktree: `npm run package` ships better-sqlite3 built for system Node (ABI error at launch, no window). Run
  `npx --no-install electron-rebuild -f -w better-sqlite3` first, then package.
- macOS Launch Services ignores apps in temp dirs (`in-temp-dir`): a scratch app in /tmp never gets the scheme. Put it in
  `~/Library/Caches/<name>/`, `lsregister -f -R -trusted`, and `lsregister -u` + delete at the end.
- Packaged Electron scratch copy: add `remote-debugging-port` and a SIGUSR2-closes-windows hook (scratch only). Then drive it
  and take screenshots over CDP from Node (global WebSocket); no Screen Recording or Accessibility permission needed.
- `lsappinfo visibleProcessList` lists visible apps front to back: a permission-free "which browser was last used".
- `simctl openurl` with a custom scheme shows "Open in X?" that only a tap dismisses; I have no tap tool, so the iPad
  delivery test needs Rich or a UI-test harness. `simctl install` over an app kept its data (path changed).
- Tackle Warehouse returns 403 from this network (curl, Node, real Chrome). Don't retry; fishusa.com pages load and have
  Z-Man titles. Old Electron bundle id was `com.electron.bass-hub`; nothing in the code depends on it.
- zsh does not word-split `$VAR`: use arrays or functions in test scripts.
- Never leave a packaged build with the REAL product name, bundle id and scheme in `out/` (or anywhere Launch Services scans):
  `open bass-hub://...` launched it against Rich's real database. Test only scratch-named builds, delete `out/` of the
  worktree when done, then confirm `open bass-hub://x` says "No application knows how to open URL".
- Electron `did-start-loading` also fires for iframes (maps, video); use `did-start-navigation` with `isMainFrame && !isSameDocument`.
  `app.isReady()` is true while `whenReady` is still awaiting the database: use your own "startup done" flag.
  To reproduce a startup race in a scratch copy, add a `setTimeout` delay after the database opens (scratch only).

## Bass Hub #22 sync (PR 24, branch `feat/icloud-sync`, worktree `~/Code/bass-hub-sync`)
- Open: Rich to try on real devices (signed Mac build, iPad). iPad app only compiled for the simulator, never run. Corbel reads merge code first.
- Tests: `npm test` (esbuild bundle + `node:sqlite`, no new dependency); `-- --real mac.db ipad.db` for real copies. Copy the live Mac DB with
  `sqlite3 "file:...?mode=ro" "VACUUM INTO '...'"`. Break a trigger/allowlist on purpose to see a test fail: did it for no-echo and Maps key.
- Real data: Mac had deleted 2 links before it had delete markers; iPad still has them, so the first sync brings them back on the Mac.
- zsh `setopt nonomatch` for `--include=*.ts` greps; empty dirs don't survive `git stash -u` (mkdir tests again).
- Packaged scratch test: patch productName/bundle id/scheme, `electron-rebuild`, `npm run package`, `git checkout` the patched files at once,
  launch the binary with `--user-data-dir`, `--remote-debugging-port` and `BASSHUB_SYNC_FOLDER`; drive over CDP (global WebSocket).
  `Browser.getWindowForTarget` isn't available, so windows can't be minimized. Clean up: pkill by name, `lsregister -u`, rm `out/`, check `open <scheme>://x` fails.
- `mac-app-build` (gitignored, main checkout) runs plain `npm run package`: ad hoc signed, so sync can't reach iCloud. It needs `npm run package:signed`.

## ClickPocket setlists (PR 24, `feat/setlists`, worktree `~/Code/click-pocket-setlists`)
- Stage = `AppModel.stage`; the engine gets the song via setTempo/setPattern/setGap + `start()` (reset = beat 1). Main-setup engine calls are gated on `stage == nil`; `closeStage` puts them back. Sequencer untouched.
- No device tools (T3 "Agent device access" was off). Drive the simulator with a UI test in a scratch copy (xcodegen + `bundle.ui-testing` target, scratch bundle id, zeroed render output). Screenshots via `XCUIScreen` written to scratchpad.
- App needs iOS 18 (`Mutex`), so the only 393x852 / 375x667 sims (iOS 17.5) can't run it; I framed the stage to 393x759 / 375x647 in the scratch copy.
- `NavigationStack(path:)` typed `[Route]` silently ignores pushes of other value types: use `NavigationPath`. Two covers on one state conflict: present the stage once, from the Library's stack.
- UI tests: uninstall the scratch app first (data persists), main Play is also in the query under a cover (pick the hittable one). `simctl uninstall` needs a booted sim.
- TextField `foregroundColor(danger)` didn't change the typed digits' colour in my check; underline did.

## ClickPocket voice count (PR 25, `feat/voice-count`, worktree `~/Code/click-pocket-voice`, base `feat/setlists`)
- Words are sounds `count.<voice>.<n>` with a choke group of their own (2), built in `Song.pattern(words:)`; `CountWords.swift` holds the one
  rule (trim, "heard at" = voice onset under 1 kHz, level to the click). Sequencer can't start a sample before Play, so a word starts at
  `beat - heardAt` (max half a beat) and "one" stays a few ms late. PR 24's head moved to ec6a41a after I branched: not rebased.
- `AVSpeechSynthesizer.write` works in the iOS 27 simulator (Samantha, ~3 s for 8 words). Make the synthesizer on the main actor (it delivers on
  the main run loop), poll for the empty end buffer with an idle fallback. `AVSpeechSynthesisVoice.speechVoices()` costs 15 to 40 ms: cache it.
- Timing check without a device: render `Sequencer` offline and find each word by cross-correlating its 10 to 30 ms (after the choke fade ends).
- UI check: copy the repo to the scratchpad, change bundle id/name in `Base.xcconfig`, zero `left` after `sequencer.render` in `ClickEngine`,
  add a `ClickPocketUITests` target, seed `Documents/Library/setlists.json` via `simctl get_app_container`, reset remembered choices with launch
  args (`-stage.countWith click`). `test-without-building` doesn't rebuild the test: build-for-testing after editing it. Text size launch arg
  names: `UICTContentSizeCategoryXL`, `...AccessibilityXXXL` (not "ExtraLarge").
- Tove had iPhone 17 (iOS 27) booted; I used iPhone 17e. `xcodebuild test` shuts the simulator down when it ends.
