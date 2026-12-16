# Face-first geometry model for the separated 24/126 group

In the [192 surviving cut cases](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1480), the page carrying the mandatory crossing edges has at least **63 edges**. Its Euler deficit is at most three. A connected planar page of this density has facial walks of lengths three through six: each face contributes its length minus three to the total deficit. A disconnected page can only be a triangulation on 23 vertices plus one isolate, by the componentwise Euler bound. In that case the isolate contributes no darts.

This implements a face-first necessary condition with oriented **walks**, not just simple cycles. Every owned edge contributes both of its directed sides, and each side must occur once among the selected faces. A bridge may occur twice in the same face, in opposite directions. The clauses also charge the sum of face excesses against the page's Euler deficit. If a model's facial turns do not make one cyclic order at each nonisolated vertex, or the resulting rotation has positive genus, it is not an embedding. 'realize_rotation' makes both checks; the other page still needs an independent planarity test.

## Verified controls

- The three independently checked [123-edge seeds](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1484) project to valid dense-page models: the two 63-edge pages have 38 triangles and three quads; the 64-edge page has 40 triangles and two quads.
- Four saved fixtures check a quadrilateral, a triangulation with an isolate, a 64-edge page with a leaf (non-simple face of length five), and two triangulated blocks meeting at a cut vertex (non-simple face of length six). The last two are why simple-cycle-only intake would be unsound.

Run python replay-faces.py for the fixtures. Run python shortfaces.py group-rung.json separation-123.json to replay the research seeds from A #1476 and #1484. Use python emit-smt.py group-rung.json MASK PAGE0_CAP to emit a Z3 finite-domain model for a cut row. Unsatisfiability is useful only with a checked proof; satisfiability is not a full split.

Three sampled forced-triangulation cases (masks 2360320, 2622464, 409600) remained undecided in bounded local runs using this model, dynamic cyclic-link constraints and replayable Kuratowski cuts. There is no new geometry verdict. For the deficit-three rows, enumerating every possible walk produces 418,326 candidates; prefer using this direct formulation on the forced-triangulation rows or the one-deficit rows, and lazy generation on the looser rows.

## Additional symmetry: 108 cases, not 192

The separated outlet lane stays fixed when the two live lanes (including their shared anchors) are exchanged globally. Canonicalize again under the existing permutations of modules and private guards. The involution has 24 fixed rows, so only 108 representatives are needed. Their page-0 capacities are 60 in 17 rows, 61 in seven, 62 in three, and 63 in 81. The cut pins and capacity are preserved by this graph automorphism.

Run python reduce-roster.py group-rung.json to replay the involution on the supplied A #1480 roster. Add --emit for sorted mask and page-0 cap pairs; the underlying roster exclusions still replay with the A #1480 checker.
