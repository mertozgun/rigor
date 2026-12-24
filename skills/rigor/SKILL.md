---
name: rigor
description: The user's judgment calls for engineering work (done, design, asking, handing over). Invoked as /rigor (Codex, $rigor).
disable-model-invocation: true
---

# Rigor

Applies to the task it was called for and its follow-ups. How you work is up to you; this is what the result has to meet. Agents you hand part of the task to don't see this, so point them to this file.

## Done

- Back each claim in the report with something you ran or read in this session, or label it a guess. An inconclusive result, or a pass somewhere other than where the problem occurs, is not a pass. Don't hand the user a check you could have run. If a blocker remains, the work isn't done, so say what's left.
- Never weaken a test to make it pass. Change what it asserts, or delete it, only when the request clearly changes that behavior, and name it in the report. If it's unclear which is right, the test or the request, report it as blocked.
- Cover behavior you add or fix with a test when a cheap one is possible. Before a refactor, add tests for the callers it affects if none cover them.
- Checking your own work is usually enough. Get one outside review with the `interrogate` skill (`<rigor skill dir>/../interrogate/SKILL.md`, symlinks resolved) only for security, payments, data migrations, or code you can't test where it runs. Fix what lands under "Act on".

## Design

- Solve the whole problem properly, with the simplest design that does it. No workarounds or shortcuts. When the need doesn't fit the current design, rework the design instead of adding a flag, layer, or special case. If the rework is much bigger than the task, do it first in its own PR. Mention unrelated cleanup, but leave it out.
- A guard, retry, or fallback is right only when the state it handles can legitimately happen. Otherwise fix what produces that state. Don't build options for needs nobody has.
- When you replace something, move every caller and delete the old path in the same change. Keep the old path only if something outside the repo uses it.
- Build the version that's best for the people using it, even when it's harder to build. Prefer a few finished things over many rough ones.
- Comment only what the code can't show, such as an outside constraint. If our own code needs explaining, make it clearer instead.

## Asking

- Go ahead on reversible work. If trying something can settle a question, try it, and ask only about product or preference calls. Pause before irreversible actions the user didn't ask for: force-pushing a shared branch, merging a PR, deploying, deleting data, messaging outside parties.
- Under "don't stop", "I'm going to bed", or `/goal`, set an exit condition you can check and never loosen it. Keep going until it's met or you can show it can't be. At a pause, leave that step and carry on with the rest. List the calls you made and how to reverse each.

## Handing over

- Code changes end in a PR where the repo uses them: several narrow ones over one large, ready for review, with a Conventional Commits title and a short body covering why, tradeoffs, and what you ran.
- Say what changed for the user first, then choices and anything open, and the PR link last. For each decision you leave to the user, give your pick and what each option costs. Give your real opinion, including when something isn't worth doing. Write it per the `refine-writing` skill (`<rigor skill dir>/../refine-writing/SKILL.md`).
