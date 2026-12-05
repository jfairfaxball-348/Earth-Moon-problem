# Clique-bank expansions of subdivided K₃,₃ are ruled out

This checkpoint concerns the direct complete-join construction: each quotient vertex becomes a nonempty clique, and each quotient edge becomes the complete join of its two cliques. If the quotient is a single subdivision of K₃,₃ and the expansion is biplanar, the expansion admits nine colours. This does not rule out partial joins, intersecting banks, or larger quotients.

## Reduction and exact check

1. Every pair of adjacent bank sizes sums to at most eight: otherwise the joined banks contain K₉. In particular a bank in this connected quotient has size at most seven. A subdivided edge is a path, and its possible overlap of the two endpoint palettes is an interval. As checked in the [K₄ checkpoint](../2026-12-05-k4/README.md), an eight-edge path with these sizes places no further restriction on its endpoint palettes. Any continuation of such a path remains unrestricted.
2. Removing any one of the nine K₃,₃ threads leaves a subdivision of K₄: suppress the two degree-two vertices at the ends of the deleted kernel edge. Partly retained tails are paths glued at individual clique banks. Thus a vacuous thread can be removed, the rest coloured by the K₄ checkpoint, and the thread restored. A bank on a thread with its own size plus its neighbours' sizes at most nine is likewise removable by greedily restoring its palette. Removing a branch bank leaves a subdivided K₂,₃ with tails, which has a two-terminal series-parallel presentation. These reductions justify the finite catalogue of nontrivial paths of lengths one through seven and the optional reducible-branch check.
3. Fix the three palettes on the left of the kernel. Up to permutation of the nine colours, they are determined by the sizes of the eight colour-membership classes. For each right branch bank and its three incident thread relations, compute which left types admit its palette. The right banks are independent **in the kernel constraint problem**, so intersect the three sets of left types. This is an exact test for a nine-colour assignment. The independent verifier pins one left palette and generates distinct types from actual palette masks instead of enumerating the eight class sizes.
4. For each subset of complete banks, apply the ordinary planar-pair density limit and the triangle-free one to the between-bank edges. The subdivided quotient is triangle-free. With branch-bank membership fixed, each path's internal contribution is independent of the others. Maximizing each path's contribution separately over allowable patterns gives a necessary budget. The verifier evaluates internal subset sums directly. For the few surviving profiles, evaluate the literal path choices and check the recorded labelled obstructions.

## Counts and replay

All **3,570** branch-weight classes were checked, including exchange of the two sides and permuting equal-weight right columns. Of **147,053,993** supported overlap profiles, 145,331,995 admit a nine-colour assignment, 1,721,917 fail the relaxed hereditary planar budget, and 81 need literal path checks. These 81 give 179 literal choices; 36 fail the stronger literal budget and the other 143 have checked K₉-linking obstructions, using [Lemma 1 of the linking paper](https://rstation.ai/problems/earth_moon/papers/13).

Run here with Python 3.10+ and a C++17 compiler. The verifier uses only Python's standard library and writes `evidence/independent-k33-replay.json`. A completed run reports `state: verified`; a time budget is not a proof.

```sh
g++ -O3 -std=c++17 verify_k33_scan.cpp -o verify_k33_scan
python3 verify.py evidence --seconds 600
```

No Earth–Moon witness is reported.
