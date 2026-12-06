# Three independent new labels on the right-hand quotient

If both pages expose the terminals of the old right 21-label piece, any augmentation by three **pairwise nonadjacent** new labels still has a nine-colouring with equal terminal colours. The existing closure for two new labels is not restricted to independent labels.

Contract the two virtual terminal edges as in the [two-label quotient proof](../2026-12-06-right-two-label-quotient/README.md). The old quotient has 20 labels and 98 edges. Peel a new vertex with at most eight contacts if one exists. Otherwise the new contacts number at least 27 in total and at most 28 by the planar capacity at order 23. The sorted contact sizes are therefore (9,9,9) or (9,9,10).

Use the same 69 old palettes as in the two-label proof. For each possible old support of size nine or ten, record the palettes which use all nine colours on that support. Such a palette blocks that new vertex. Because the three vertices are independent, any palette outside all three block masks extends. Also, no *pair* of those masks may already cover all 69 palettes in a biplanar augmentation: the earlier proof guarantees an extension **from this bank** for the induced old-plus-two subgraph. The degree peeling there also preserves a choice from the bank.

The standalone audit forms every block mask, merges duplicates within each support size, and checks both size profiles. There are 3,510 distinct nonempty masks at size nine and 21,438 at size ten. It discards pairs covering the whole bank or leaving more palettes uncovered than a third size-nine mask can block. After count bounds, the remaining comparisons are literal bitset unions; none covers the whole bank without a covering pair. This was cross-checked by a separate SAT encoding of the three new constraints. No result for adjacent new labels or singly exposed pages is asserted.

## Replay

    g++ -std=c++17 -O3 audit.cpp -o audit
    python check.py ./audit
