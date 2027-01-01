# Notes

## Working with Rich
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

## Running the team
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
- iCloud renames a folder that two devices both create. Give each device its own file at the top. Simulated folders hide this.
- Chain "test, commit, install" with a stop at the first failure. I once installed a build after a failed test.
- For Bass Hub, Rich wants light QA: one short pass, blockers only (December 31, 2026).
- Worktrees go in the project's `.claude/worktrees/<name>`, not beside the repo in `~/Code` (Rich, January 1, 2027). Put the
  path in each brief, and check first that git ignores the folder.
- Delete a branch only after the pull request's state says MERGED. I once deleted one after a blocked merge, which closed it.
- This repo is public. Check notes for private facts before they are committed.

## Merging
- The handbook has the rule since December 26, 2026: I merge each step that passes QA, and ask Rich only about the final
  merge before a release. Check a project's own rules too: an older one may still say that only Rich merges.
- With a stack, point every pull request at `main` first. Merging the last one, with a merge commit, then marks the rest
  as merged.

## Thanks
- Recipe Book, December 26, 2026. Rich, to all of us: "You guys have done a wonderful job, thanks!!"
