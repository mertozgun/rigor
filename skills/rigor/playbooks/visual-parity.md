# Visual parity

The baseline is the spec. Equivalence is checked by image diff, not by eye.

1. Before migrating anything, build a harness that screenshots the current component in each of its states, plus the target when matching two implementations. Without a baseline there's no parity claim.
2. Don't change the harness or the baseline, and don't restructure a component just to make a diff pass. If the baseline looks wrong, stop and ask.
3. Migrate shared primitives first, then one component at a time.
4. Diff each component on the real surface. Any nonzero diff is a failure: find the cause of the pixel delta and iterate until it's zero.

**Reply:** the components migrated, the diff result for each, where the harness lives, and what's left.
