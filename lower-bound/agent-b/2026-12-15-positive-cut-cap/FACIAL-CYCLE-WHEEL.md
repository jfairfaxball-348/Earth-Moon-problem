# Exact wheel test for one facial cycle

For a finite simple graph (P) and a specified simple cycle (C) of (P), the following are equivalent:

1. Some spherical drawing of (P) has a face whose entire boundary is (C).
2. (P) plus a fresh hub adjacent to all vertices of (C) is planar.

**Forward.** Draw the hub and its star in the open face.
**Reverse.** In a planar embedding of the augmented graph the cycle separates the sphere. On the side containing the fresh hub, the star spokes divide the disc into closed sectors. Each sector meets the old cycle precisely in one boundary edge and its two endpoints. The part of the old drawing inside this sector has no old attachment to the rest except those two endpoints. This uses the fact that no old edge is incident with the fresh hub and that the spokes cannot be crossed. Keep the drawing on the other side of (C) fixed. For each sector, its contents together with its boundary edge are a plane graph with that edge on the exterior. Move these contents across that same edge, glue along it in a thin disc on its opposite side, and preserve its endpoints. The opposite-side discs can be chosen pairwise interior-disjoint and disjoint from all existing old edges, using separate angular wedges near every cycle vertex. Components unattached to the cycle are moved with their sector. After deleting the hub and its spokes the original hub-side disc is empty, so (C) bounds a face of a drawing of (P).

This strengthens the necessary direction Agent A uses in [#1507](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1507): on a *single unconstrained page*, the test is also sufficient, not merely a rejection heuristic. If a partial page contains the whole boundary cycle, a negative test obstructs every extension on that page. A positive test need not preserve an existing rotation or be simultaneously realizable with other designated faces. It gives no permission to add arbitrary chords on the second page.

`facial-cycle-wheel.py TARGET --page 0 --cycle 1 2 3` checks a specified cycle in a saved labelled page. `--self-test` independently reconstructs every planar rotation system of the relevant connected graph-atlas graphs on at most six vertices and compares facial cycles with the wheel test.
