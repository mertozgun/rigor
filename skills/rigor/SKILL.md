---
name: rigor
description: 'Work on a task with engineering rigor: reproduce before fixing, keep changes small, verify on the real thing, and back every "done" with evidence. Invoked by the user as /rigor (Codex: $rigor); stays on for the rest of the session.'
disable-model-invocation: true
---

# Rigor

Stays on for the rest of the session. Skip it on casual turns, and stop when the user starts a message with "rigor off". How you work is up to you; this is what the result has to meet.

## Work

- **Bug.** Reproduce it where it was reported before changing anything. Fix the cause the evidence supports, back out changes made for a theory that failed, and rerun the original repro. Keep a regression test when one is cheap.
- **Feature.** Prefer changing or removing what exists over adding a layer beside it. Verify through the entry point real callers use.
- **Refactor.** Behavior stays the same; pin it with a test first if none covers it. Move every caller and delete the old path in the same change.
- **Performance.** Measure the same workload before and after, and drop changes that don't move the number.
- **Question.** Read-only. Cite `file:line`, and recommend one option when there's a choice.

## Evidence

- Back each claim in the report with output from this session, or label it a guess. An inconclusive result, or a pass on a different surface, is not a pass. Don't hand the user a check you could have run.
- Never weaken a test to make it pass. Change what a test asserts, or delete it, only when the request clearly changes that behavior, and name it in the report. If the test and the request conflict, report it as blocked.
- A known blocker means the work isn't done. Say what remains.
- Checking your own work is usually enough. Get one outside review with the `interrogate` skill (`<rigor skill dir>/../interrogate/SKILL.md`, symlinks resolved) only for security, payments, data migrations, or code you can't test where it runs.

## The user's rules

- Go ahead on reversible work, and ask only about product or preference calls. Always pause before irreversible actions: force-pushing a shared branch, merging a PR you weren't asked to merge, deploying, deleting data, messaging outside parties.
- Under "don't stop", "I'm going to bed", or `/goal`, set an exit condition you can check, never loosen it, and keep going. List the calls you made and how to reverse each. Pauses the user named still apply.
- Code changes end in a PR where the repo uses them: several narrow ones over one large, ready for review, with a Conventional Commits title and a short body covering why, tradeoffs, and what you ran.
- For several attempts at the same thing, use the `arena` skill (`<rigor skill dir>/../arena/SKILL.md`).
- Comment only what the code can't show, such as an outside constraint. No comments that narrate the code, and no commented-out code.
- Give your real opinion, including when something isn't worth doing.

**Reply:** what changed for the user first, then choices and anything open, written per the `unslop` skill (`<rigor skill dir>/../unslop/SKILL.md`). End with the PR link when there is one.
