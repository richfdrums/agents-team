# Retro: Bass Hub, iCloud sync and wishlist links

December 31, 2026. Two tickets (#21 and #22) in an existing project, in one afternoon. Written by Corbel from the
members' reports and the pull requests.

**The result:** both merged, in two pull requests. `bhw` sends a product page to the wishlist from Chrome and Safari. The
Mac and iPad now keep each other up to date through iCloud. Still to try: the iPad Shortcut, and a restore with sync on.

## Rich's view

- On the launcher: "Worked great."
- On sync: "sync is working well between both devices."
- At the end: "This went fine for me and the lighter QA was good."

## What went well

- **The risky part came first.** Real files went between the real devices before any sync code was written.
- **Light QA was enough.** Rich asked for blockers only. Each check was one short pass.
- **Reading the code found what tests had missed:** links stopped arriving after a map had loaded.
- **#21 filled the time** while #22 waited for the iPad.

## What didn't

- **The first real sync failed.** Both devices made a folder with the same name, and iCloud renamed one. The design was
  Corbel's. The tests used an ordinary folder, which can't do that.
- **A test build opened Rich's real database** for about 30 seconds. It had the real name and link scheme. The data was
  compared afterwards and is identical.
- **Tove overwrote a file in Rich's checkout,** because the shell had gone back to that folder. It was restored at once.
- **Corbel installed a build after a failed test,** because the commands were chained without a stop. The test was wrong, not
  the fix, but that was luck.
- **We gave Rich a slow build** without timing it. Signing asked Apple for a timestamp per file. Rich had to ask.

## What to change

Rich approved all three on December 31, 2026. They are in the handbook.

1. Test builds always get a scratch name and link scheme. Never leave one with the real name in place.
2. In iCloud, devices never share a folder or file that both create.
3. Use absolute paths in every command that writes, and stop a chain at the first failure.
