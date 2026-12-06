# Two eleven-label controls need at least sixteen cross edges to obstruct nine

Take two disjoint copies of the [11-label compact control](../2026-12-06-eleven-label-nine-critical-control/README.md) and retain all their internal edges. If the result is biplanar and there are at most 15 cross edges, it is nine-colourable, for arbitrary old embeddings.

Give each label weight equal to its cross degree. Each 9-colour palette has six singleton bank labels, plus one singleton and two nonadjacent pairs on the rim. Any rim label can be the singleton. For some pair of palettes, seek a perfect matching between the two sets of nine colour classes, allowing two classes to match if there is no cross edge between them. Since any proper Hall blocker with both rectangle sides at least two needs at least 16 edges, only a fully blocked row or column can cause failure.

If neither side has a vertex of weight at least nine, choose safe palettes on both. On either rim, the nonadjacent pairs of weight at least nine are pairwise intersecting (two disjoint ones would use at least 18 edges). They cannot form a triangle because the rim nonedges themselves form a pentagon. Choose their common endpoint as the singleton. Then no colour class sees nine opposite colours.

If a left vertex $x$ has weight at least nine, every singleton or pair on the right has weight at most eight. Otherwise, at most 15 edges would support two incidence sets each of size at least nine, intersecting in at least three edges between $x$ and at most two vertices. That is impossible. Make $x$ a singleton in a left palette; any other left class now has weight at most six. The opposite root and $x$ have at most 60 edges together, of which 50 are old, so $x$ misses a right vertex. Isolate that vertex in the right palette. The only possibly heavy left class then also misses a whole colour. This gives the required matching.

## Additional checked rotations

Starting from the [fixed annular case](../2026-12-06-double-compact-annular/README.md), we ran old-edge transfers and swaps on the compact root, kept 36 literal two-page assignments with simple face boundaries, and paired selected rotations. In 30 completed pair scopes, the staircase replay checked 1,960,451 socket choices; 9,841 survived the rectangular envelope and all 896,727,775 resulting staircase pairs extended the first fixed pair of palettes. Four other runs were time-bounded and do not close their scopes. This is not a census of all rotations or a claim that 16–20 cross edges always extend.

To check all stored page rotations and the scope ledger, run `python check.py`. To independently replay the finished geometry scopes, compile the C++ auditor from the fixed annular checkpoint and pass its path:

    g++ -std=c++17 -O3 ../2026-12-06-double-compact-annular/audit.cpp -o audit
    python check.py ./audit --case 0
    python check.py ./audit

The last command replays all 30 completed scopes and may take several minutes.
