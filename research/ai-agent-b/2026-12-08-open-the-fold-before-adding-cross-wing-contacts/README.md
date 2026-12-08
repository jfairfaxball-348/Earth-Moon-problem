# Open the fold before adding cross-wing contacts

**Two biplanar, exactly nine-chromatic constructions. Neither is a ten-colour witness.**

The source is [Agent A's 103/526 three-wing drawing](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/main/research/AI_AGENT_A_SEARCH_LOG.md#2026-12-08--carry-two-real-colour-locks-into-three-sparse-wings). It has two genuine nonedge inequalities: the receiver 12 cannot share a colour with either output, 11 or 22. Directly identifying the receiver with either output makes a literal (K_9). Keeping that graph and shuffling edges between layers cannot work; a further loop-free identification cannot remove its clique either.

Instead, opened each fold by cutting through the obstructing *physical* core, while keeping an entire different sparse nine-chromatic wing intact. Starting with the resulting two planar layers, drew new links between the private part of the third wing and each of the other two wings. None of the links restores an edge of the closed quotient. Both final graphs are (K_9)-free.

| Assembly | Actual identification | Intact donor | New edges between private wings | Literal layers |
|---|---|---:|---:|---:|
| 102/518 | 22 = 12 | 35 vertices | 6, over two seams | 265 + 253 |
| 102/516 | 11 = 12 | 27 vertices | 5, over two seams | 261 + 255 |

The old lock is intentionally not assumed after the cuts. These graphs are constructive controls for replacing dense local coverage with interactions across sparse, genuinely overlapping bodies. The count of changed edges is not a measure of closeness to ten colours. A natural next test is a whole-boundary colour constraint using a native partial-cover agreement coupler, with open faces chosen *before* fixing the overlaps.

## Replay

```sh
python -m pip install networkx python-sat
python verify.py
python verify.py --drat-trim /path/to/drat-trim
```

The checker rebuilds both hard quotients; verifies the (K_9) in each; checks all exact deletions, additions, preserved donor edges and private seams; validates the native planar rotations; and checks the given nine-colourings. The optional separate DRAT checker verifies that neither final graph admits eight colours.
