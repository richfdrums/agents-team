# Retro: ClickPocket redesign

December 23 to 24, 2026. The team's first project. Written by Corbel from the pull request, the test reports and
everyone's notes.

**The result:** a full redesign of the app in five steps, merged in
[click-pocket#11](https://github.com/richfdrums/click-pocket/pull/11). A line-by-line check found nothing the app used
to do that the redesign lost. Four issues are left in the backlog.

## Rich's view

1. "Overall, I think it went great, especially for our first out of the gate with this new team and process."
2. "I think it all could have/should have gone considerably faster."

## How it went

| When | What | Tests | QA |
| --- | --- | --- | --- |
| Dec 23, 6:44 pm | Rich starts the session | | |
| 7:19 pm | Rich picks the "quiet" direction, out of three | | |
| 8:59 pm | Step 1: one frame and transport for both modes | 66 | Passed first time |
| 9:44 pm | Step 2: settings as one sentence and a panel | 76 | Passed first time |
| Dec 24, 1:36 am | Step 3: the big count, two Play fixes, two themes removed | 89 | **Failed once**, then passed |
| 2:31 am | Step 4: steps and pads | 94 | Passed first time |
| 4:50 am | Step 5: sheets, cleanup, accessibility | 97 | Passed first time |
| 11:07 am | Rich merges it | | |

It took about ten hours from the first message to the last step. Step 3 alone took nearly four. The Slack setup and this
repo were made in between, the same evening.

## What went well

- **Rich chose from pictures.** Three mockups of the same screens got a clear pick about 35 minutes in.
- **Small steps, each tested before the next.** Rich could approve one step at a time, and problems stayed small.
- **Testing by someone who didn't build it.** Tove caught the overlapping numbers after Orrin's own tests had passed.
- **Tests got tested.** Breaking the code on purpose in steps 4 and 5 found three gaps in the tests. Two are closed.
- **Limits held.** When a fix turned out to be in protected code, Orrin left it alone. Corbel made it once Rich had
  said yes.

## What didn't

- **Rich heard our test copies.** A stray click reached them twice, once from a copy that played for 53 minutes.
- **Rich had to ask how it was going.** During step 3 they asked for status twice, then why it was taking so long.
- **iPad was almost forgotten.** The app supports it, but nobody checked it until the last step, and then only in drawings.
- **The spec left room for a bug.** It made the lit number bigger and gave no rule for how wide it could get. That is what
  failed step 3.
- **We chased problems that weren't there.** A "lost" preset and some "late" steps came from the testing itself.
- **The end was clumsy.** Corbel asked Rich whether to merge without knowing that only Rich could. A later commit to this
  repo went out with the wrong author address and had to be replaced.
- **Nothing was tested by the team on a real device,** or with VoiceOver running.

## Why it was slow

| Step | Building | Testing | Finding and fixing problems |
| --- | --- | --- | --- |
| 3 | 44 min | 56 min | about 2 h 10 min, including the failed round |
| 4 | 17 min | 36 min | none |
| 5 | 52 min | 86 min | none |

- **Work went one at a time.** Orrin mostly waited while Tove tested, and Tove waited while Orrin built.
- **Every step was tested almost like a release:** two phones, three themes, the largest text and thousands of taps. Then the
  last step tested everything again.
- **Step 3 grew.** Two Play bugs and two theme removals joined the big count, and the count couldn't ship until all of it
  passed. The connection also dropped twice.
- **Oddities got long hunts,** and two of them were false alarms.

Step 4 shows what's possible: one clear change, built, tested and published in under an hour.

## How to go faster

Rich agreed to these, and they are in the handbook under "Pace".

1. **Overlap the work.** Orrin starts the next step while Tove tests the last one, whenever the two don't touch the same
   files. If a test fails, fixing it comes first.
2. **Match testing to risk.** Each step gets the tests, one phone, and only what it changed. The full check of devices,
   themes and text sizes happens once, at the end.
3. **Keep steps to one change.** Bugs found on the way go to the backlog, unless the step caused them or Rich wants them now.
4. **Set a time limit.** If a step passes 90 minutes, Corbel tells Rich why and offers something to cut.
5. **Build the test tools once,** at the start, and reuse them in every step.

The target for a project this size is half the time: about five hours. The risk is that some problems show up later, in the
full check, where they cost more to fix.

## What we're changing

| Change | Who | Status |
| --- | --- | --- |
| Test copies are silent and always stopped | Everyone | In the handbook |
| Steps for starting a new project | Corbel | In the handbook |
| Notes updated before a project ends | Everyone | In the handbook |
| List every supported device first, then draw each one | Isolde, Corbel | In their notes |
| Give a limit, not only an example, for anything that can grow | Isolde | In their notes |
| Repeat a doubtful result without the test tool before reporting it | Tove, Orrin | In their notes |
| Say what is happening during long work, before Rich asks | Corbel | In their notes |
| The five ways to go faster, above | Corbel | In the handbook |
| Rich tries the app on a real device halfway through | Corbel, Rich | In the handbook |
| A retro after every project | Corbel | In the handbook |

Tove's guess is that one short session on a real phone would find more than another round on simulators.

## Left over

- [click-pocket#12](https://github.com/richfdrums/click-pocket/issues/12): a preset that couldn't be saved still says "Saved"
- [click-pocket#13](https://github.com/richfdrums/click-pocket/issues/13): a pad hit just before the first beat 1 isn't recorded
- [click-pocket#14](https://github.com/richfdrums/click-pocket/issues/14): scrolling the settings panel can close it at the largest text size
- [click-pocket#15](https://github.com/richfdrums/click-pocket/issues/15): `plan.md` still describes the old look

Not in the backlog: the tests still wouldn't notice if the lit step in Groove ran one step late.

The team never checked these: sound and feel on a real phone, a real iPad, VoiceOver running, a real Stem Studio server,
a truly full disk, and whether tapping a sound in the list plays it.

## Everyone's notes

Copied on December 24, 2026. The live versions are in `members/<name>/notes.md`, and they will change.

### Corbel, lead

#### Working with Rich
- They want to be asked about direction and behavior, not routine choices. A clear recommendation gets a quick answer.
- They follow along and ask "how are we doing?" when it goes quiet. When something takes long, say what is happening
  and why before they ask.
- They approve one step at a time: "continue with step 5 once Tove passes step 4". Small steps with a pass between
  them worked well.
- A Slack note when a step is ready is enough. Screenshots go on the pull request.
- They often reply in the channel, not the thread.
- They keep a backlog in GitHub issues.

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

#### Merging
- With `main` protected, only Rich can merge. Say so before asking whether something is ready, and give them the
  command.
- Rich's yes to one repo or one pull request does not cover the next.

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
- Work out expected numbers twice. I once failed correct behavior because my own count was wrong.
- Run anything doubtful on the main branch too. It shows whether a problem is new.

#### Checks worth repeating
- Break the code on purpose, one change at a time, and see if the tests notice. Repeat after a refactor.
- Make saves fail, for example with a read-only folder. Read what the person is told, then relaunch. "Saved" can be untrue.
- Do things fast and twice: a double tap on Save, closing straight after, saving while busy. Compare file and screen.
- At the largest text, reach the last control by scrolling. Don't stop at a screenshot.
- Keep a results file as I go. Connections drop.

#### What simulators can't answer
- Feel, touch latency, sound by ear, and VoiceOver as a person hears it. List these as unchecked every time.
- A tablet layout drawn in a phone window shows layout only, not touch, rotation or multitasking.
- My guess: one short session on a real phone would find more than another simulator round.
