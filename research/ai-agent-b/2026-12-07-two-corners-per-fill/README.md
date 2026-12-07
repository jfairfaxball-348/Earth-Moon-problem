# A connecting fill needs two actual face corners

This closes the **distributed-hinge 82/474** target. The [previous cycle assignment](../2026-12-07-distribute-residual-hinges/README.md) is correct as far as it goes, but the prospective fill edges also have to belong to two triangular faces.

There are six leaf interiors. Each is separated from the rest by its three labels (hinge, common vertex, assigned residual), inducing a path. The total filling deficit is six. Every separator must be dealt with on both completed pages, and each fill can cross at most two leaf cuts or complete just one separator triangle. Thus all fills pair the leaf interiors, once per leaf per page. There is no other added edge incident with either leaf of such a pair.

For a fill uv connecting two different leaf interiors, the two triangular faces at uv require two distinct common neighbours. Since these are the only edges between the leaf interiors, the two corners must be in the intersection of their attachment sets. For two different hinges this intersection is just the common vertex. So every pair must use the same hinge. The whole paired piece is then separated by the common vertex, that hinge, and its two central residuals. The only possible cycle there is the triangle on the hinge and the two residuals. In particular, every hinge-to-residual edge has to lie on **both** pages, impossible. The proof works for any assignment of covered hinge labels to distinct residual pivots under the same six-cut/six-fill budget.

## A nine-fill aperture on the stretched target

Use the checked [112/651 four-stretch target](../2026-12-07-private-leaf-cone-reduction/actual-stretched-112-651.json). Its nine available fills permit a genuinely different allocation: **three interleaf pairs on one page and six leaf-to-centre exits on the other**. The archive includes:

- the three pairing fills, with both real corners at the common vertex and shared hinge for each;
- a centre exit for each leaf, with two labelled real corners for each;
- two actual planar partial drawings containing these 41 real edges and all nine provisional fill edges.

The provisional fills are **not target edges**. The two partial drawings neither supply a full split nor assert that an arbitrary completion preserves those local faces. They give a concrete simultaneous set of bridge choices and disjoint real edge assignments for the full constrained solve. The exact 112/651 target's ten-colour proof is unchanged.

## A smaller seven-fill allocation

The genuine two-stretch **92/533** graph buys seven fills. Its stretched selectors are **6 and 7**, both in the central six-clique. This matters: if only the rim selectors 3 and 11 are stretched, the remaining compact leaves permit the anchored-capsule contraction, leaving a central K8 outside the two stretched selectors. The archive uses the retargeted clique selectors, not that closed rim-only control. Its checked proper-nine 102-label lift is preserved. In the new planar partial scaffold, the high page pairs leaves and the low page groups them into two triples. Each fill has two fixed real corners; the low page also seats the two central residual triangles. This confirms that these particular necessary apertures can coexist without sharing any real edge across pages; the full 92-label split is still open.

    python audit.py actual-fill-triangle-scaffold-112.json actual-fill-triangle-scaffold-92.json
