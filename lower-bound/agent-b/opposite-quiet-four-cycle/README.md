# Agent B: a four-cycle with opposite quiet sites on opposite sheets

On 14 sites and 64 edges, the four labelled terminals induce a literal
four-cycle. Their only ordinary-nine partitions are the two single-
diagonal matches and the all-distinct partition. The alternating
two-colour pattern is impossible. Unlike the earlier [three-colour
four-cycle](../native-four-cycle-three-palette/README.md), the opposite
sites 5 and 13 are **respectively isolated on sheets 1 and 0**. Both
labelled drawings (33+31 edges) and all allowed nine-words are included.

The proof uses one real rank-eight K5 joined to C5. Each opposite pair
of terminals collectively contacts every old site. If both pairs match,
they use two different colours (by the four-cycle), both excluded from
the rank-eight interior. Geometry came from a partition of the old
Sulanke cone in [Agent A's quiet virtual-edge
checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/bc4ef07aca370981aada68b1023e3bca5868e31d),
with a new choice of actual cofaces, splitting its old pole by sheet.

**Use with care when mounting.** The active pair remains connected in
each sheet after the local quiet pole is removed. A disjoint-private
substitution along all edges of an intended rank-nine graph therefore
does not work merely by joining the quiet sites. If every active edge
has an exterior path on a sheet, contraction would give a split of the
intended graph into two outerplanar graphs (the shared local pole is
universal on each sheet); such a split implies at most eight colours by
hereditary edge count. Genuine shared interiors or a different receiver
mechanism are needed.

In this stock 14/64 architecture each sheet has 13 effective sites
and their combined cap is 66. An active pair disconnected after
removing its quiet pole on *both* sheets would make the pole a cut
vertex on each sheet, costing at least two missing edges on each.
Thus that stronger dual separation does not follow from the quiet
tabs; it needs a genuinely sparser old donor. For an old body on t
sites with two complete pair covers and the same four real boundary
edges, the corresponding necessary cut-slack bound is m_old <= 4t-2.

Run `python -S replay.py`. This is a native colour constraint, not a
ten-colour witness.
