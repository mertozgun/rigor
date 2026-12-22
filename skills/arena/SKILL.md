---
name: arena
description: Run several independent attempts at the same task in parallel (host subagents plus one from the other coding CLI), pick the strongest as the base, and fold in the best parts of the others. Use for /arena, "arena this", or when a single attempt at a nontrivial design or piece of code would lock in the wrong shape.
disable-model-invocation: true
---

# Arena

1. **Frame.** State the artifact and write 3-6 criteria you can score. Candidates see the task, not the criteria.
2. **Fan out.** Launch three candidates at once: two host subagents and one from the other CLI, which is where most of the diversity comes from. Give them the same prompt, or one design direction each when exploring shapes. Ask for the artifact plus the alternatives it rejected and why.
3. **Pick.** Read every candidate end to end and score it against the criteria. Choose the one a maintainer can extend most easily; on a tie, the smaller API.
4. **Combine.** Fold in the one or two things worth taking from each loser, by hand, so the result reads as one design. If all candidates converged, ship that shape. If they diverged wildly, the framing was too loose: reframe and rerun instead of averaging.
5. **Verify** the combined result on the real surface, as you would any other work.

## Isolating candidates

Each candidate that writes code gets its own worktree (Claude Code: `isolation: "worktree"`; otherwise `git worktree add -b "arena/<slug>/<n>" "../arena-<slug>-<n>" HEAD`) and leaves its changes uncommitted. Text artifacts go in `~/.rigor/arena-<slug>/`. Move the verified result to where it belongs before removing the worktrees and branches you created.

Run the other CLI in the background:

```bash
<this skill's dir>/../rigor/scripts/second-opinion.sh --write --cd "$wt" < prompt.txt > "$out/candidate-3.md"
```

Drop `--write --cd` for a text-only candidate. With `--write` it can run commands but has no network, so install its dependencies first and name the verification command in its prompt. Exit 3 means that CLI isn't installed, so use a host subagent instead. Exit 4 means the run didn't finish. Exit 0 means only that it finished, so verify its work yourself.

**Reply:** the result, which candidate was the base, what came from the others, what was rejected, any dropouts or fallbacks, and the verification output.
