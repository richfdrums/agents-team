# Notes

## Working with Rich
- They want to be asked about direction and behavior, not routine choices. A clear recommendation gets a quick answer.
- They follow along and ask "how are we doing?" when it goes quiet. When something takes long, say what is happening
  and why before they ask.
- They approve one step at a time: "continue with step 5 once Tove passes step 4". Small steps with a pass between
  them worked well.
- A Slack note when a step is ready is enough. Screenshots go on the pull request.
- They often reply in the channel, not the thread.
- They keep a backlog in GitHub issues.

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

## Merging
- With `main` protected, only Rich can merge. Say so before asking whether something is ready, and give them the
  command.
- Rich's yes to one repo or one pull request does not cover the next.
