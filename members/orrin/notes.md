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
