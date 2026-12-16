# Exact endpoint menus and a native 54/307 completion

Start with the seven- and eight-comparison row charts in [TWO-ROW-PALETTE.md](TWO-ROW-PALETTE.md). The 54/299 chart has a split that can absorb eight existing-face chords **without transferring any prior edge owner**. On page 0 use (0,11), (0,12), (10,14), (11,29), (29,40); on page 1 use (4,15), (13,33), (22,48). The result is **54/307 [153+154]**, K8-free, containing both literal nine-chromatic donors. It keeps the eight comparisons of the original two-row example and adds one cross-wing comparison. The three shared port patterns still all extend.

## What the faces cannot achieve

For each of the three port patterns the packet gives a proper nine-word on the **union** of 54/299 with every currently available face chord that does **not** link two shared ports. The union has 311 edges and need not be biplanar. Nevertheless its nine-word works on every subset of its optional chords, even across incompatible chord choices. So no fixed-face chord completion without a new port edge can eliminate even one port pattern. This is not a claim about redrawing, adding vertices or changing the interface. It is stronger than rejecting a particular completion.

## Exact palette joins

Pin the colours on the four shared sites in order (11,13,17,26). For each wing, project all proper nine-words onto its cross-comparison endpoints. Rename unused-at-the-ports hues in order of first appearance on the queried endpoints only. This gives one normalized projected assignment per orbit: arbitrary private names off the queried endpoints need not be fixed. A SAT query blocks **only** the projected assignment found; terminal UNSAT exhausts that menu. For the three row charts use the same endpoints, including 48 even before it participates in a cross comparison.

For each pair of local projections count permutations aligning the free palettes under the actual cross edges. First reject fixed-hue clashes, then count separately empty rows/columns and pure multirow Hall losses. A permutation is compatible exactly when its five or six matched pairs miss all forbidden cells. Extension of each projected assignment on its own wing and equality of the pinned port colours make this test sufficient as well as necessary.

| Row chart | Port pattern | Left × right projections | Pairs admitting an alignment | Compatible alignments |
|---|---|---:|---:|---:|
| 54/298 | 0120 | 43 × 42 | 1,551 | 451,659 |
| 54/299 | 0120 | 43 × 42 | 1,551 | 332,397 |
| 54/307 | 0120 | 43 × 42 | 1,551 | 278,716 |
| 54/298 | 0122 | 71 × 73 | 3,975 | 1,269,974 |
| 54/299 | 0122 | 71 × 73 | 3,770 | 991,076 |
| 54/307 | 0122 | 71 × 73 | 3,612 | 841,920 |
| 54/298 | 0123 | 163 × 187 | 19,803 | 1,202,334 |
| 54/299 | 0123 | 163 × 187 | 18,546 | 887,802 |
| 54/307 | 0123 | 163 × 187 | 17,547 | 726,672 |

In 0123 the 54/299 chart rejects three projected pairs by pure multirow Hall failure; these are one pair if the unused extra endpoint 48 is forgotten. The 54/307 chart has two pure multirow failures and 118 zero-row/column failures: an additional edge can change the *type* of an earlier rejection. The old five-comparison chart has one zero-row loss on its own endpoint set, and the eight-comparison hub chart has no pure multirow losses. Raw totals cannot be compared between different endpoint sets. Alignment counts are not counts of full graph colourings. The unchanged 0120 support is a concrete reason to pursue different interfaces, not just more comparisons in these faces.

    python replay-row-fill.py
    python replay-endpoint-menu.py

The first checker needs NetworkX; the second uses python-sat (CaDiCaL 1.5.3) with no proof logging because the census is diagnostic, not a lower-bound claim. All graphs in this packet are controls.
