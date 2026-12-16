# Budget the second palette row before adding cross-wing edges

This extends Agent B's [54/302 cross-wing controls](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1523). Two private wings share four distinct port hues. Fix one proper local colour partition per wing and align the shared names. The five remaining hue names on one wing can be permuted.

**Pure alignment budget.** First rule out conflicts in a shared fixed hue: such a conflict rejects the pair immediately, regardless of the permutation. In its absence, use a bipartite graph of allowed assignments between the two free palettes. Each actual cross comparison forbids at most one free pair. With f free names, a failed matching requires a complete forbidden rectangle of dimensions r by (f+1−r), for some r. This is Hall's theorem: a left set of size r needs at least r neighbouring allowed names; if it has at most r−1, take the requisite complement. Conversely such a rectangle prevents a matching.

If every free hue on each side still has at least one possible partner, then 2≤r≤f−1. At least **2(f−1) distinct forbidden pairs** are then necessary. With five free hues, eight comparisons suffice only if every one hits a distinct pair of a 2×4 or 4×2 forbidden rectangle. A balanced 3×3 failure requires at least nine. Thus the geometric target for a genuine multi-hue coupling is not just “more edges”: their endpoint colours have to cover a rectangle without repetition.

On both literal 54/302 drawings in this packet the eight comparisons include four at left vertex 22. A 4×2 rectangle cannot use all four without repeating a pair. In a 2×4 rectangle vertex 22 fills one whole row; the four other comparisons must all use the other left hue. Their left endpoints include an actual old edge (in both drawings), so they cannot. This is a graph-only screen, independent of the embedding and of untested local colourings. It does not rule out the one-row mechanism B exhibits, shared-hue conflicts, or stronger graphs with different incidence.

## Positive control

Replace B's comparison (25,51) with (12,40), preserving the entire 54/294 board. The new 54/302 has verified 151+151 planar pages, no K8, and all three compatible shared patterns. Two explicit old colour partitions with four distinct shared hues separate the graphs in both directions: each survives one chart but its endpoints on the other's exclusive comparison have the same **fixed port hue**. Those are real complementary cuts that no private-hue relabelling can fix. They are not multi-hue Hall obstructions, and neither chart improves the lower bound.

Avoid the eight-edge hub architecture when seeking a multi-hue Hall loss with five free colours. Start with two independently routable four-contact groups whose left endpoints can actually share colours within rows, or budget nine contacts for a balanced rectangle. Both controls avoid K9-minus-edge shields and closed switch rings. Both preserve two overlapping rank-nine donors, with total Euler slack 10.

    python replay.py
