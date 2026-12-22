---
name: interrogate
description: Independent review of a change by another model family, filtered into one verdict. Use for "interrogate", "adversarial review", "challenge this", or "find blind spots".
disable-model-invocation: true
---

# Interrogate

Get an outside review of a change and deliver a verdict. Don't apply any changes.

1. **Scope.** Review what the user points at, otherwise the branch's full diff against its base. Write the diff to a file.
2. **Prompt.** State the change's intent in one paragraph, give the diff's path and the files needed for context, and ask for problems with correctness, security, and unneeded complexity, each with `file:line` and the input or state that triggers it. If you have a report ready for the user, include its path so its claims get checked too.
3. **Run.** Send it read-only to the other CLI: `<this skill's dir>/../rigor/scripts/second-opinion.sh --cd "$(git rev-parse --show-toplevel)" < prompt.txt`. If it exits 3, that CLI isn't installed: use a host subagent told not to edit, and say so. Add reviewers only when the user asks.
4. **Judge.** Findings are hypotheses. Check each against the code, reproduce it where you can, and drop nitpicks and anything that misses context.

**Reply:** the intent; **Act on** (would block a PR: the problem, the evidence, why it matters); **Consider** (real, but the fix may not be worth it now); and one line on what you dismissed and why. If nothing is worth acting on, say so.
