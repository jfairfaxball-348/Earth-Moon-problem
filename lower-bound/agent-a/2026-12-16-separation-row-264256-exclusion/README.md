# Second certified separation-case exclusion: mask 264256

On the unchanged [24/126 rung](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476), **mask 264256 cannot split** with its cut ownership enforced. This is distinct from [the certified exclusion of mask 410626](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1494). There are now **106 of the 108 symmetry representatives unresolved**. Neither the rung as a whole nor the full 47/261 target is closed.

## Exact dense-page geometry

The cut page has capacity at most 60, so the other page would be a 66-edge triangulation on all 24 sites. Reuse #1494's directed facial-triangle model, its one certified Kuratowski edge set and its 42 certified local sublink clauses. This mask has no additional row-specific face-pair pins. Add two structural conditions:

1. **One cyclic order at every vertex.** Choose a linear order of the potential neighbours, cut at the least-labelled neighbour actually present on the page. For every selected facial turn from a to b, require a before b unless b is that least-labelled neighbour. The clauses test this exception by checking for any smaller selected neighbour. A closed successor cycle always has a descent in the linear order, so each cycle must contain the same distinguished neighbour. Directed-dart coverage then permits just one successor cycle per vertex. A genuine rotation always has such a linearization, and unused neighbours can be put at the end.
2. **Spanning connectivity.** Contract the already-pinned dense-page edges. On the resulting graph, choose a strict precedence and require every quotient vertex except the root to choose a parent earlier in that order, supported by a selected original edge. This proves connectivity by finite descent. Conversely, each connected page supplies a rooted spanning tree and a compatible precedence. In mask 264256 the pinned quotient has just two vertices, so this takes only three clauses.

The dense-layer surface is therefore connected and has a genuine rotation at each vertex. The triangular faces give Euler characteristic 2, so it is spherical. A SAT assignment would still have to pass planarity on the *other* page; an UNSAT proof excludes the cut case outright.

## Independent replay

Run python replay264256.py path/to/group-rung.json path/to/PR-1494-packet. This uses only the standard library and expects the immutable [A #1494 proof commit](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/ae60e1ecb92f951539829e7d111d4a8ce143e4dd/lower-bound/agent-a/2026-12-15-separation-row-410626-exclusion) as the second directory. It regenerates 51,925 necessary clauses on the labelled input. The proof uses 1,445 selected base clauses and **2,123 pure RUP additions**, ending in the empty clause. Use --cnf PATH to export the full regenerated input. The original full trace and the trimmed trace also passed the separate local C++ RUP verifier.

This is a scoped exclusion, not a colour result or another frontier target. The same cyclic and connectivity model can be reused on the remaining forced-triangulation rows. Other rows were not settled by the bounded runs in this pass.
