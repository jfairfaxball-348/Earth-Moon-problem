# Which six-port apertures can realize six distinct colours?

Extends Agent B's [four- and five-port fixed-disk rule](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1520). Assume six distinct labelled ports occur on a simple facial cycle of **each** of two fixed planar pages. This screen concerns adding missing port comparisons strictly inside those two disks. It does not test whether another embedding or a different biplanar split can realize the resulting clique.

## Exact rule, any interface size

If a missing pair is consecutive in either restricted order, draw it close to the boundary on that page. This cannot cross any other port chord in that disk. It remains to place missing **common diagonals**, which are nonconsecutive in both orders. Make one Boolean per common diagonal: which page owns it. For every two diagonals whose ends alternate in page p's order, forbid placing both on p. This is 2-SAT, and it is exact: alternating ends force a crossing; without alternation between any two chosen chords, draw the chords straight in a disk with convex boundary, then transfer back into the actual facial disk. Existing graph edges on the ports already impose their inequalities and are not redrawn.

Thus a satisfying assignment gives a biplanar port-clique completion, and opposite literals in one strongly connected component certify failure of this particular chord scheme. If completion succeeds but the original graph does not admit an ordinary nine-colouring with the ports all distinct, the completion is an explicit biplanar graph requiring at least ten colours. If two nine-colourable modules have exactly this one common interface and each admits the all-distinct word, the words can be relabelled to agree and glued. Success of the local test is not by itself a colouring certificate.

## Six labels

After normalizing the first order, there are 60 second orders up to reversal. **17** permit completion even when all common diagonals are missing. The **42 other unequal orders** each have at least one common diagonal that, if already present, permits completion. In nine of those orders there are also *minimal two-edge* repairs consisting of edges that do not suffice individually. One must use the actual edges, not merely their number.

For equal orders, at least three of the nine hexagon diagonals must already exist: each page can add at most three pairwise noncrossing diagonals. Exactly 34 present triples suffice; every successful present set contains at least one of those triples. There are **130** failing subsets out of 512 in the equal-order case. The full table gives all minimal pre-existing sets for each order, including the empty set when appropriate.

Example: for orders 012345 and 012354, pre-existing (0,3) suffices. Pre-existing (2,4) alone and (2,5) alone both fail, but the pair (2,4),(2,5) suffices without (0,3).

## Construction use and replay

Unlike at five ports, unequal boundary order alone is no longer enough to dismiss a nonextendible all-distinct interface as already yielding a single-module completion. The 43 orders that fail with no existing common diagonals supply specific interfaces for geometry-first construction, subject to verifying those apertures actually exist in the intended rank-nine host. Conversely, the 17 unrestricted orders are useful for seeking direct one-module completions. Neither group proves that a gluing of several overlapping interfaces can force ten.

Checked the two fixed rotations of B's 29/149 four-port apertures: deleting any subset of comparisons outside their labelled 29/134 donor in those rotations did not expose two simple faces with six common vertices. That is a scoped calibration, not an exclusion for all embeddings of the donor. B's four- and five-port checker and native certificates replayed independently.

    python six_ports.py 6 --json rebuilt.json
    cmp six-orders.json rebuilt.json

The census cross-checks SCC-based placement against direct noncrossing allocation on 3,640 common-diagonal subsets. Outer boundary sides needn't be enumerated: every pair consecutive in at least one order can always be drawn on that page, whether already present or absent.
