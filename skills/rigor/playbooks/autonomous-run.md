# Autonomous run

Define what "done" means, then keep working until it's true without stopping to check in.

1. Write the exit condition as something you can check: tests green, repro gone, all N PRs merged, pixel diff zero. Never loosen it to declare success.
2. Keep the session going with `/goal <exit condition>`. If the user hasn't set one, give them the exact line to paste, with the check that proves it and anything that must not change on the way. The goal's checker only sees the conversation, so run the check and show its output. Wait on events with a watcher (`gh pr checks <pr> --watch`), not a sleep loop.
3. Each iteration, make the smallest change the evidence supports, check it, and commit it if it helped or discard it if it didn't. Keep one line per iteration in a log file: what changed and what the check said.
4. Handle related problems you hit along the way (flaky checks, tooling failures, bugs in the path) and put out-of-scope fixes in their own PR. Raise only irreversible actions, preference calls no experiment can settle, and real dead ends.
5. On a plateau, change approach. At a dead end, report it instead of repeating yourself.

**Reply:** the exit condition and its final state, what landed, what was discarded, and the calls you made on the user's behalf.
