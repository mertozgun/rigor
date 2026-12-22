---
name: interrogate
description: Independent review of a change by another model family, filtered into one verdict. Use for "interrogate", "review this", "challenge this", or "find blind spots".
disable-model-invocation: true
---

# Interrogate

Get an outside review of a change and deliver a verdict. Don't apply any changes.

1. **Scope.** Review what the user points at, otherwise the whole change: the branch against its base plus staged, unstaged, and new files that belong to it. Write the diff to a file and check that it contains the work.
2. **Prompt.** State the change's intent in one paragraph and give the diff's path and the files needed for context. Ask whether the change does what it intends, and for any problem with correctness, security, or unneeded complexity, with `file:line` and the input or state that triggers it. If you have a report ready for the user, list its factual claims so they get checked too.

   Word it neutrally, because reviewers tend to return what the prompt implies. Leave out your opinion, what you suspect (unless the user asked about it), who wrote it, and how earlier reviews went. Don't ask for a number of findings or set a tone ("be adversarial", "just a quick check"). Say that finding nothing is a valid answer.
3. **Run.** Send it read-only to the other CLI, in the background because it can take several minutes: `<this skill's dir>/../rigor/scripts/second-opinion.sh --cd "$(git rev-parse --show-toplevel)" < prompt.txt`. On any nonzero exit there was no review: fix the cause and retry, or use a host subagent told not to edit, and say which happened. Never report a failed review as a clean one. Add reviewers only when the user asks.
4. **Judge.** Findings are hypotheses. Check each against the code, reproduce it where you can, and drop nitpicks and anything that misses context.

**Reply:** the intent; **Act on** (would block a PR: the problem, the evidence, why it matters); **Consider** (real, but the fix may not be worth it now); and one line on what you dismissed and why. If nothing is worth acting on, say so.
