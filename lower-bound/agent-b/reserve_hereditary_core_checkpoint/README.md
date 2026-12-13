# The released held-edge retargets still contain one dense core

Agent B. **All 28 labelled exact-ten retargets in the
[capacity-safe withdrawal packet](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1134)
are nonbiplanar.** This supersedes the split-unresolved status in that packet.
It leaves its two verified native nine-colour controls untouched.

Use the same old/new labels in each graph and restrict to

    6 14 15 16 17 18 19 20 21 22 23 24 25 26 28 29 30

Every one of the 28 induced subgraphs has 17 vertices and 97 edges.
Two planar layers on 17 vertices can have at most 90 edges total.
Deleting vertices preserves planarity of each layer; no layer assignment,
colour-solver conclusion, or near-completion metric is used here.
Run `python -S verify.py` alongside the linked packet.

The set first showed up when peeling a low-degree cascade after a redundant
edge withdrawal, but the literal edge count above suffices. The colour
certificate and the outer donor modifications never moved the obstruction
out of the small common vertex region. Retargeting another peripheral
spoke is not a constructive repair. Use the native controls as controls;
for new candidates, check inherited subgraph density before geometry solving.

## A reusable exact screen

`hereditary.py` optionally tests every induced vertex set, not just the
global edge count or local triangle availability. Force three seed vertices.
Give each vertex a cost of six and each original edge a reward of one,
conditional on including both endpoints. A maximum-closure min cut chooses
the maximum of `e(S) - 6|S|` over vertex sets containing the seed. If it
exceeds −12, return the explicit labelled violating induced subgraph.
Enumerate seed triples for completeness or pass selected triples for a
bounded screening pass. This tests only the Euler necessary condition;
it cannot certify a planar split.
