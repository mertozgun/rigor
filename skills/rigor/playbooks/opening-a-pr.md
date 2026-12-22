# Opening a PR

Use `gh`. Work in a git worktree branched from main, and leave unrelated uncommitted work alone.

- **Diff.** Read it once as a reviewer before committing. Remove dead code, debugging leftovers, and comments that narrate the code.
- **Commits.** Small and ordered, each landable on its own. A regression test goes in the same commit as its fix.
- **Title.** Conventional Commits, `type(scope): subject`: short, imperative, naming a real symbol when one carries the change.
- **Body.** A briefing for a reviewer who already has the diff, under about 40 lines because it becomes the squash commit. Use these sections and drop any with nothing to say: `## Why`, `## Scope`, `## Tradeoffs` (only alternatives a reviewer would ask about), `## Blast Radius`, `## Verification` (each real run and its outcome; for performance, one number as `before → after`). Attach screenshots when they prove a claim.
- **Size.** Prefer several narrow PRs to one large one. In a stack, each child targets its parent branch.
- **State.** Open it ready for review, not as a draft, and post the URL. Watch CI or review comments only when the user asks. Push back on feedback that drifts from the intent of the change.
