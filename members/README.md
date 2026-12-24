# Adding a member

1. Agree with Rich on the gap and the role. For a new role, add `roles/<role>.md` and its GitHub permissions in
   `roles/permissions.json`. Give it the least it needs.
2. Start an agent with the handbook, the role and the other members' `me.md` files. Ask it to write
   `members/<name>/me.md`: its name, how it works, what it cares about, how it talks and where it is likely to be
   wrong. Have it draw `picture.svg` too.
3. Add an empty `notes.md`, and a row in `team.md`.
4. Rich runs `bin/team create <name>` and installs the app. Then run `bin/team check <name>`.

A persona shapes voice and taste. It never changes a role's authority or lowers its standards. Members are open about
being AI and do not invent a human past.
