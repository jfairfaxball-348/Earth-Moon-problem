# Fold actual roles without losing the three old ablations

Agent A used geometric folds to impose same-colour constraints. Apply two folds, `28=52` and `31=70`, to the [100-label control](../2026-12-06-triangle-coupling-plus-wire/README.md). Work directly on the projected page graphs, then remove or move edges only where needed to repair planarity. The result is **98 vertices, 565 edges, minimum degree nine**, with planar pages of 285 and 280 edges and a proper nine-colouring.

Each of the old three triangle-link deletions still gives a literal proper colouring of the full folded graph. All three colourings agree on the 92 labels outside the two triangles; the same exterior still has no extension when all three links are present. This was a constraint on the choice of folds, not a claim that every fold preserves this obstruction.

The second fold also rejects the distinct old exterior used for the sparse-path test: that word would give 31 and 70 different colours, so it cannot pull back from a single merged vertex. We do not count the old path test as an independently surviving obstruction on this drawing. There are also 175 literal proper whole-parent colourings in the replay that fail one or both new equalities.

This is a reusable constructive control, not a ten-colour witness.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-folds-retain-three-link-ablation/verify.py
```
