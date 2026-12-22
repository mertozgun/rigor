---
name: interrogate
description: Independent review of a change by another model family, filtered into one verdict. Use for "interrogate", "review this", "challenge this", or "find blind spots".
disable-model-invocation: true
---

# Interrogate

Get an outside review of a change and deliver a verdict. Don't apply any changes.

1. **Scope.** Review what the user points at, otherwise the whole change: the branch against its base plus staged, unstaged, and new files that belong to it. Write the diff to a file and check that it contains the work.
2. **Prompt.** State the change's intent in one paragraph and give the diff's path and the files needed for context. Ask whether the change does what it intends, and for any problem with correctness, security, or unneeded complexity, with `file:line` and the input or state that triggers it. If you have a report ready for the user, list its factual claims so they get checked too.

   Word it neutrally, because reviewers tend to return what the prompt implies. Leave out your opinion, what you suspect (unless the user asked about it), and who wrote it. On a repeat review, list earlier findings as claims to check, without your view of them. Don't ask for a number of findings or set a tone ("be adversarial", "just a quick check"). Say that finding nothing is a valid answer.
3. **Run.** Give it to a model from another provider: in T3 Code, `delegate_task`. Tell it not to edit anything. Without a tool for that, use a host subagent and say so. If the review failed or didn't finish, there was no review: retry or say so, and never report it as a clean one. Add reviewers only when the user asks.
4. **Judge.** Findings are hypotheses. Check each against the code, reproduce it where you can, and drop nitpicks and anything that misses context.

**Reply:** the intent; **Act on** (would block a PR: the problem, the evidence, why it matters); **Consider** (real, but the fix may not be worth it now); and one line on what you dismissed and why. If nothing is worth acting on, say so.
