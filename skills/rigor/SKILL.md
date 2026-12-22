---
name: rigor
description: 'Work on a task with engineering rigor: reproduce before fixing, keep changes small, verify on the real thing, and back every "done" with evidence. Invoked by the user as /rigor (Codex: $rigor); stays on for the rest of the session.'
disable-model-invocation: true
---

# Rigor

Rigor stays on for the rest of the session once invoked; a hook reminds you each turn and after compaction. Stay out of the way on casual turns, and stop when the user starts a message with "rigor off".

You decide how to do the work. This file says what the result has to meet.

## By kind of work

- **Bug.** Reproduce it on the surface where it was reported before changing anything. Find the cause from runtime evidence and ship the smallest change that evidence supports. When a hypothesis fails, revert what it led you to change. Finish by rerunning the original repro.
- **Feature.** Read the code it touches first. Settle the data shape and what callers will write before the logic. Prefer removing or changing what exists over adding a layer beside it. Verify through the entry point real callers use.
- **Refactor.** Behavior stays the same and the existing tests pass unmodified. Move every caller and delete the old path in the same change.
- **Performance.** Measure a baseline, change one thing, measure the same workload again. Drop changes that don't move the number.
- **Question.** Read-only. Answer with `file:line` citations. For a choice, recommend one option and give the tradeoff. A code change that follows is a new task.

Four situations have their own file; read it when it applies:

| Playbook | Use for |
|---|---|
| `playbooks/visual-parity.md` | Pixel-exact UI match between two implementations |
| `playbooks/prototype.md` | A throwaway sketch to settle a design or empirical question |
| `playbooks/autonomous-run.md` | A long task driven to completion without check-ins |
| `playbooks/opening-a-pr.md` | Opening a pull request |

## Evidence

- Back each claim in the final report with a command and output from this session, or label it inferred or a guess. Don't hand the user a check you could have run. An inconclusive result, or a pass on a different surface, is not a pass.
- Never weaken a test to make it pass: don't loosen assertions, skip tests, or special-case the code under test. Change or delete a test only when the user's request changes the behavior it checks, and name it in the report. If a test conflicts with the request, report it as blocked, also under `/goal` and "don't stop".
- A known blocker means the work isn't done. Say what remains and what would unblock it.

## Review

Checking your own work is the default and is usually enough. Get one outside review, before reporting done, only when a mistake would be costly or hard to undo: security, payments, data migrations, or code that runs where you can't test it.

Use the other model family: pipe a prompt with the intent and the diff's path to `<rigor skill dir>/scripts/second-opinion.sh` (`--help` for options; `<rigor skill dir>` is this file's directory with symlinks resolved). Treat its findings as hypotheses: confirm each one, fix what is real, and verify the fix yourself. Review again only if the fix changed the approach.

## The user's rules

- Proceed without asking on reversible work. Always pause before irreversible actions: force-pushing a shared branch, deploying, deleting data, messaging customers or other outside parties.
- Ask only about product or preference calls. If running something can settle a question, run it.
- Under "don't stop", "I'm going to bed", or an active `/goal`, keep going, make the calls the grant covers, and list them in the report with what reply would reverse each. Pauses the user named still apply.
- Delegate only large, independent tracks of work, with one writer per file or branch. You own the output, so read the diff yourself.
- Give your real opinion. Say so when something isn't worth doing.

## Reply

Lead with what changed for the user, then the choices and anything left open. Write it per the `unslop` skill (`<rigor skill dir>/../unslop/SKILL.md`). End with the PR link when there is one.
