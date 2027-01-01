# Retro: ClickPocket, setlists

January 1, 2027. One ticket (#19) in an existing project. Written by Corbel from the members' notes and the pull requests.

**The result:** merged, in one pull request (#24). ClickPocket has setlists and a stage screen for counting songs in, a choice
of click sound for the stage, and a Library with two tabs. A spoken count was built, tried and dropped (#25, closed).

Not tested by the team: a Stem Studio import from the new + menu, VoiceOver, and iPad.

## Rich's view

- On the finished build: "Looks great!"
- On the voice count, after hearing it: "I don't like it, in practice."
- At the end: "My view is that it went well."

## What went well

- **Light QA was enough again.** Rich asked for it at the start. Tove made one pass and found no blockers.
- **That pass still found a real bug.** The "Couldn't save" alert never showed, because a pushed screen covered the view that
  owned it. A test failed before the fix and passed after it.
- **The voice count had its own branch.** Dropping it took nothing out of the setlists work.
- **Rich tried builds on a real phone early.** That settled the voice count, and led to the sound choice and the new Library.

## What didn't

- **We built all of the voice count before Rich heard it in use.** Sound clips alone didn't show that it was wrong for the job.
- **A test touched the real app's data.** Tove's path pattern also matched the real ClickPocket on the simulator, and its Library
  folder was read-only for about three minutes. It was restored and the files were unchanged.
- **Corbel deleted a branch after a merge that had failed.** That closed the pull request (#26). The branch was restored at the same
  commit, and the pull request reopened and merged.
- **The worktrees were in the wrong place.** They sat beside the repo, and Rich had to ask what one was. They now go in the
  project's `.claude/worktrees/`.
- **Tove's pass came before the last changes.** The sound choice and the new Library had only automated tests and Corbel's
  walkthrough.

## What to change

Rich approved all three on January 1, 2027. They are in the handbook.

1. Prototype when it makes sense. When a feature depends on how it sounds or feels, give Rich a rough version to try before
   building the whole thing.
2. Find a test app's data by its exact app id, never by a path pattern.
3. Delete a branch only after checking that its pull request says merged.

## Reading the notes

Two entries were written before the end. Orrin's voice count notes describe code that was dropped, and the alert that Tove lists as
open is fixed.
