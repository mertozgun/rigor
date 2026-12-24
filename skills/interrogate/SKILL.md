---
name: interrogate
description: One outside review of a change by another provider's model, checked against the code and cut down to a verdict.
disable-model-invocation: true
---

# Interrogate

Get one independent review of a change and deliver a verdict. Don't change the code.

- **Scope.** Review what the user points at, otherwise the whole branch against its base, including uncommitted and new files. The reviewer may run in a separate checkout, so make sure it can see all of the change.
- **Reviewer.** Use one model from another provider (in T3 Code, `delegate_task`) and tell it not to edit anything. If you can't reach one, use a subagent and say so. Add reviewers only when the user asks. If the review failed or didn't finish, there was no review, so never report it as a clean one.
- **Prompt.** Give the intent, the change, and any factual claims you plan to report. Ask whether the change does what it intends, whether the claims hold, and what is wrong or needlessly complex, in the change or in code that depends on it. Each finding needs its location, what triggers it, and whether the reviewer reproduced it.
- **Neutral wording.** Reviewers tend to return what the prompt implies. Leave out your opinion, what you suspect (unless the user asked about it), who wrote it, any tone ("be adversarial", "just a quick check"), and any number of findings. Say that finding nothing is a valid answer. On a repeat review, list earlier findings as claims to check, without your view of them.
- **Verdict.** Findings are hypotheses. Reproduce each one or trace it through the code before you pass it on. Drop nitpicks and risks that need some future change to matter.

**Reply:** the intent; **Act on** (would block a PR, with the evidence and why it matters); **Consider** (real, but the fix may not be worth it now, or the problem was there before); and one line on what you dismissed and why. Mark anything you couldn't confirm. If nothing is worth acting on, say so.
