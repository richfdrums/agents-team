# Team

A small, lasting team of AI agents that builds software with Rich. Members keep their role, persona and notes here and
work in other repos.

- `handbook.md`: how we work, and when to ask Rich
- `team.md`: who is on the team
- `roles/`: each job, its decisions and its GitHub permissions
- `members/<name>/`: `me.md` (persona), `notes.md` (memory), `picture.svg` and `picture.png` (avatar)
- `retros/`: a look back at each project, with everyone's notes from the time
- `bin/team`: GitHub identities
- `bin/slack`: Slack messages, one app for the whole team
- `bin/contractor`: Claude usage, and jobs for a non-Claude contractor (needs OpenCode)
- `tests/`: `python3 -m unittest discover tests`

## Set up a member's GitHub identity

Needs macOS, `gh`, `git`, `openssl` and Python 3. For each member:

1. Run `bin/team create <name>`. A page opens. Continue to GitHub, change the app's name if it is taken, and confirm.
   The key goes straight into your Keychain.
2. Open the link it prints and install the app. Choose **Only select repositories**.
3. Run `bin/team check <name>`. It should list only the repos you chose.
4. On the app's settings page on GitHub, upload the member's `picture.png`.

Then update the GitHub column in `team.md`.

## Set up Slack

One Slack app posts under each member's name and GitHub picture.

1. Create a workspace at https://slack.com/get-started and stay its only person.
2. At https://api.slack.com/apps, choose **Create New App**, then **From a manifest**. Pick the workspace, choose
   JSON, and paste `bin/slack-app.json`. Create it, then **Install to Workspace**.
3. Under **OAuth & Permissions**, copy the **Bot User OAuth Token**. In Terminal, run `bin/slack setup` and paste it
   there, never in a chat. It goes into your Keychain, and `#team` is made for you.
4. For each project, run `bin/slack add <project>` to make its channel.

To cut it off, remove the app from the workspace, or run `security delete-generic-password -s agent-team -a slack`.

## Set up the contractor

1. Install OpenCode and sign in to it. `bin/contractor run` needs nothing else.
2. To use it from T3 Code too, run `bin/contractor provider`. Back up `~/.t3/userdata/settings.json`, and put the
   output there under `providerInstances`, as `contractor`.

Do step 2 again when the limits in `bin/contractor` change. Until then, `bin/contractor prepare` refuses to start a job.

## Start work

Open Claude Code in a project and say:

> Read `handbook.md` in <path to this repo> and act as the lead. I want ...

For a new product, make a folder for it, open Claude Code there, and say:

> Read `handbook.md` in <path to this repo> and act as the lead. This is a new product. The idea is ... Do not build
> anything yet. Ask me what you need to know, then write a brief for me to approve.

"A new project" in the handbook has the steps after that.

The lead starts the other members as subagents, each told its name and pointed at this repo.

## What the identities do and don't protect

They make it clear who did what. While everyone runs on Rich's Mac, they are not a security wall: a member that ignored
the handbook could still reach Rich's login. For unattended work, run each member in its own GitHub Actions job with
only its own key.
