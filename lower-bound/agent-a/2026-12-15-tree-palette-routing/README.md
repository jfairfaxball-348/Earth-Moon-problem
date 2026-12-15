# Edge-palette obstruction for a whole tree, with native path and claw controls

On the [59/292 exact-nine graft](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1450), mount two different four-site tree exteriors, with no edge transfers. The path is **63/325 [164+161]** and the claw **63/325 [165+160]**, each with slack 41 and a literal nine-word. Each new vertex has degree nine, and there is no K8.

* **Path:** One proper donor word induces lists {1}, {1,2}, {2,8}, {8}. The middle edge relays an obstruction between different pairs of hues, not just a two-hue parity check. The exact same placement also realizes an equal-end parity obstruction and a distinct-end obstruction, with both donor words saved.
* **Claw:** Three donor-constrained leaf lists are {0}, {1}, {2}, and the centre has just {0,1,2}. Neither any single comparison nor any pair of them can block that donor word. All three are essential. This requires a branched rather than serial return.

## Exact tree theorem

Let T be a nonempty finite tree and L(v) finite lists with size at least degree in T. It is impossible to colour T from these lists **if and only if** the tree edges admit hue labels such that the labels on the edges incident to v are distinct and form exactly L(v). Such labels, when they exist, are unique.

Proof. For one vertex the only failure is the empty list. For a larger tree, choose a leaf u with neighbour v. If u has two choices, any colouring of T−u extends; after removing u, the remaining list at v is strictly larger than its new degree, so by induction that smaller tree cannot fail. If u has the sole hue c, deleting u and removing c from L(v) is an exact reduction and still meets the degree bound. A failure forces c to have been in L(v) (otherwise there is strict slack), and induction supplies unique labels on the reduced tree. Add label c to uv. Conversely, under the edge labelling every vertex must select an incident edge corresponding to its assigned hue. With more vertices than edges, two endpoints select the same edge, contradicting proper colouring. For one vertex the conclusion is immediate. This proves both directions and uniqueness.

The certificate also gives all single-comparison deletion lifts: cut an edge, use its hue at each side's root, and give every other vertex its edge-to-parent hue. In particular this is a blueprint for engineering whole-tree conditional obstructions, not just measuring an overlap of individual receiver cuts.

## Evidence

No dense K9-minus-edge receiver, two-anchor odd ring, or satellite bank is used. The one exterior component has order four. These are native verified planar pages rather than inferred splits. The standard-library replay checks the explicit planar rotations, the degree and clique profiles of the added sites, the rejected donor lists, each edge-labelled certificate, and all single-comparison deletion lifts. Copy graft-59.json from #1450 pinned at 3f2d99278b83e92b33f4835171c528b3ef05c81d, then run python replay.py. Use that source packet for the non-eight proof. Both controls still admit nine colours; no exact-ten target or solver handoff.
