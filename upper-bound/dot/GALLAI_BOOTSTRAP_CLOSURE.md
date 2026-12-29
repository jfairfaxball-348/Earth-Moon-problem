# Degree-list bootstrap closure

29 Dec 2026. Builds on the [threshold quotient repair](BOOTSTRAP_QUOTIENT_REPAIR.md). The key additional operation is **not another fixed-size configuration**. Prior repo credit: Agent 4's [BATCH_CLOSURE_AND_TRIANGLE_PROPAGATION](../agent-4/BATCH_CLOSURE_AND_TRIANGLE_PROPAGATION.md) and [GLOBAL_CLOSURE_PACKING](../agent-4/GLOBAL_CLOSURE_PACKING.md) already establish canonical greedy/Gallai batch closure with terminals and an overlap-safe packing theorem; the core operation is not new here. The present findings are the independently checked full single-pair avalanches on the two published 492-vertex barriers, the global terminal deficit/weighted inequalities, and the signed interaction/transfer extensions.

## Lemma

Let Q result from identifying any disjoint independent groups in a graph G. Let k=11 (or any k≥2). Repeat either of the following, with an optional set of pinned vertices that cannot be deleted:

1. Delete a vertex of current degree ≤k−1.
2. Delete a connected induced subgraph B all of whose vertices have current degree exactly k, provided B is not a Gallai tree (a connected graph with each block a clique or odd cycle).

If the terminal quotient admits a k-coloring, so does G. Indeed, restore each deletion in reverse. Rule 1 is greedy. For Rule 2 every vertex of B has at most k−d_B(v) colored neighbors outside B, so at least d_B(v) available colors. The classical degree-choosability theorem (Erdős–Rubin–Taylor/Borodin) colors any connected non-Gallai graph from these lists. Lift the quotient coloring to the independent groups. Both the deletion sequence and the block can have arbitrary order. A particularly transparent implementation chooses each non-clique, non-odd-cycle block of the current degree-k induced graph. One can choose the terminal criterion flexibly: smaller biplanar graph, at most k vertices, or another verified k-colorable graph.

Rule 2 is distinct from ordinary threshold activation. In the original graph a critical graph's degree-k induced subgraph is already a Gallai forest. Identifications and Rule 1 alter the degrees, potentially introducing entire arbitrarily long degree-k boundary cycles or new contacts.

## Structural consequence of terminal closure

Keep all grouped ports pinned and compare remaining low vertices with the original degree labels. Each deleted vertex reduces its neighbors' current degrees; for ordinary vertices, the number of neighbors lost plus repeated port identifications is exactly the savings in the threshold lemma. A surviving original degree-11 vertex has no savings at all. A surviving original degree-12 vertex has at most one saving; if exactly one, its current degree is 11. Thus every surviving low boundary vertex (adjacent to the peeled region) is a degree-11 vertex of the quotient unless it is a port. **Their induced graph must be a Gallai forest** (with the original degree-11 survivors and all other current degree-11 vertices included).

In either triangulated layer T, suppose an active vertex v has its entire cyclic link unpinned and inactive of original degree ≤12. Every member then has exactly one saving (adjacency to v), hence current degree 11. The entire cyclic link is contained in a biconnected degree-11 block. That block is reducible unless a clique or odd cycle. In particular a full even cyclic link with any missing pair of edges (the link vertex set is not a clique) must be absorbed. The criterion works at any length; extra chords cannot obstruct it unless the entire block is a clique. The simple cyclic-link property follows from completion of the planar layer. If all low neighbors are d11, they would already have been greedily removed, not survive, so the boundary statement uses the actual current degrees.

For an edge-disjoint two-triangulation degree-11 root, one layer link is even and one odd. A pair chosen in the odd link leaves the even link unpinned; if that link is all low and nonclique, it cannot remain inactive (unless some of it already peeled, which can itself propagate). High neighbors/ports, complete blocks, edges shared between layers, and terminal quotient planarity still need treatment. Even link absorption alone does NOT imply a full avalanche.

## Existing fixed adversarial data

Both 492-vertex published avoidance graphs, tbA and p78bar, have 24 degree-11 and 468 degree-12 vertices. Earlier single-pair ordinary bootstrap closures did not work on tbA, and pair-only greedy witnesses sometimes required more than two merged vertices. Adding the degree-list operation changes that:

* tbA: **24/24 roots admit a SINGLE independent pair**, followed by two greedy deletions (root plus one neighbor), one non-Gallai block (size 6–13), and a greedy avalanche leaving only the merged port vertex.
* p78bar: **24/24 roots admit a SINGLE pair**, one or two greedy deletions, one non-Gallai block (size 6–14), and a greedy avalanche leaving only the merged port.
* The pair search stopped at the first witness; at most 7 trials per tbA root and 20 for p78bar.

`gallai_bootstrap.py` implements the unrestricted peeling. `gallai_bootstrap_controls.json` gives original data, pair and exact block certificate. `verify_gallai_bootstrap.py` independently reconstructs greedy phases, checks the listed block is connected after deleting any member (2-connected), nonclique, not odd cycle, and of current degree 11, then greedily peels all remaining nonports; reconstructs an actual <=11-coloring by reverse list backtracking and checks every original edge. Independently verified all 48 roots. The verifier uses no block enumeration from the producer. Data sources as in [BOOTSTRAP_ADVERSARY_CONTROLS.md](BOOTSTRAP_ADVERSARY_CONTROLS.md).

    python verify_gallai_bootstrap.py gallai_bootstrap_controls.json

This is a much stronger positive mechanism on a known hard calibration example, NOT proof of global unavoidability. Work next on arbitrary-order structural contradictions from terminal Gallai forests on layer boundaries, especially high-degree barriers.
