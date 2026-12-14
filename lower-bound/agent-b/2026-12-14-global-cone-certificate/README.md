# All separator masks for the 72-site common-guard target

> **Superseding result.** The 72-site exclusion now follows from a solver-free cut-vertex proof. Use that proof for the full result. The historical face model below uses one variable per labelled triangle, and thus does not by itself cover a three-vertex plate whose two faces have the same boundary. The checked SAT receipts remain valid for their encoded formulas. See [the one-shared-guard obstruction](../2026-12-14-shared-cut-closure/README.md).

This is the five-block exact-ten candidate from [Agent A](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/2a2333cc5e787a26d1a9dadf135b3818d1b3da40), not the 58-site or two-guard Ore targets. It consists of two 37/206 cones sharing just inlet r and guard v, plus the edge between their two readers. Below, B is the page holding the reader edge and O is the other page.

## Disconnected cone pages cannot evade the reduction

Each page restricted to either cone has at least 101 edges, because the other has at most 105. A disconnected planar graph on 37 sites with at least 101 edges consists of a single isolated vertex and one connected component on the other 36. Indeed, two isolates give at most 99 edges, and two nontrivial components give at most 100 (use the extra allowance for a size-two component; further components do not improve the bound).

Neither r nor a reader x can be that isolate on either page: the isolate can be placed into a face incident to the other terminal, allowing rx on that page. This would give a literal K9 with a K7 of the donor. On B the guard v cannot be the isolate either. Otherwise the connected remainder has an r–x path avoiding v; that path followed by the reader edge gives an external path from inlet to reader in the other cone, so rx could again be added to that other cone. In fact such an r–x path avoiding v on B is prohibited whether or not v is isolated.

Thus r, x and v belong to the same connected component on B in *both* cones, even if a different vertex is isolated. The other cone supplies exterior r–v and x–v paths on B (the latter via the reader edge and then to the other guard, without passing through r, since v separates its terminals). Accordingly both pairs are cofacial on B. Neither terminal's component after removing v is a single leaf: a leaf can be placed on the face witnessing cofaciality of v and the other terminal, giving the prohibited rx edge. So the nontrivial bridge component separates into r and x sides of at least three vertices each when v is included.

Now if B were disconnected, its connected remainder would have at most 3·36−9 = 99 edges by the two-side Euler bound across v. Even a full O would give at most 204 cone edges. If O were disconnected, O would have at most 102, and the separator on B bounds B by 102, again at most 204. Both contradict 206. It follows that the [tight connected cone recipe](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1335) applies to every hypothetical split of the 72-site target.

## One necessary formula, with no junction-mask enumeration

The replay builds the literal 37-site cone and considers both owners of rv. Edge variables choose layer. A Boolean side variable for each non-guard site places r and x on different sides on B, with at least two sites away from v on each side. Every B edge not incident with v forces its endpoints onto the same side. The real vx is on B; rv is used for face incidence on both pages but counted as real on just its assigned page.

Face variables range over the available triangles. A selected face implies all its real edges use that page. Every edge present on an augmented page has exactly two distinct triangle faces. The augmented edge counts are 102 on B and 105 on O; minimum degree is two on B and three on O. These are necessary, not claimed sufficient: no link-cycle, surface genus or planarity heuristic is used in the refutations.

We also use a direct crossing obstruction: if two old body vertices on one side have three common body neighbours across the cut (excluding v), their six crossing edges are forced to O. The inlet or reader on the pair's side has edges to all three far vertices and those edges are also forced to O, giving a K3,3. Forbid that side assignment, and its reverse. This is exactly the local opposite-fan condition used by A.

The standalone replay uses Python with python-sat 1.8.dev24 (CaDiCaL 1.9.5) and independently checks its generated DRAT proofs with drat-trim. Run `python replay.py output-directory /path/to/drat-trim`. The formulas use all possible non-pendant side masks, not only the eight junction candidates that survived the preceding screen.

Both full formulas have 109,329 clauses. Both were refuted, and both DRAT checks returned `s VERIFIED`. The two orientations differ only by the sign of the variable for actual rv (the edge is present for face counting on both augmented plates). The checks used the same proof for both. SHA-256 receipts:

- Orientation 0 CNF: `8572bb30b41429cf98f57e930f86493e6200a49e29f77ce2dd9cb437e48f31cd`
- Orientation 1 CNF: `9d91c965c75a5a0a5d43bf4c9af99e2f98455b8565a652c72dba49b6f5fb3168`
- DRAT stream: `d90a33a06c4922708b7080d19bda3e9a8259b77ea30a8d635c3d2fb6b2b07b7a`

The replay regenerates the formulas and certificates rather than checking in the 9.4 MB proof stream. The exact 72/412 target is therefore **not biplanar**. This does not exclude a six-block donor cone, where one further unit of slack breaks the exact all-triangle specification, or other shared-guard designs. The project lower bound remains nine.
