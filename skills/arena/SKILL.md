---
name: arena
description: Three independent attempts at the same task, one of them by another provider's model, combined into one result.
disable-model-invocation: true
---

# Arena

Run three attempts at once: two subagents and one on another provider's model (in T3 Code, `delegate_task`). If you can't reach one, use a third subagent and say so. Give them all the same requirements and starting point, and separate worktrees if they write code. Write down how you'll judge the attempts before you read them, and don't tell them.

- Start from the attempt a maintainer can extend most easily. On a tie, take the smaller API.
- Take something from the others only if it makes that one better. Taking nothing is fine. The result should read as one design.
- If the attempts differ because a requirement was missing, add it and rerun. Don't average them. If none is good enough, say so.
- Verify the combined result itself. Passing attempts don't prove it.

**Reply:** the result, which attempt was the base and why, what came from the others, what you rejected, any fallback, and how you verified it.
