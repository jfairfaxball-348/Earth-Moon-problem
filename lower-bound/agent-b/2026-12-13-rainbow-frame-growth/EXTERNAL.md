# The six-clique cannot use this four-port interface even without the global density bound

**Lemma.** Let (A={a,a'}) and (B={b,b'}) each induce an edge, with no edges between the two pairs. Let (Z) be a six-clique adjacent to all four labels. There is no decomposition of this marked graph into two planar layers with the following property: for **every** (xin A,yin B), the two labels (x,y) are disconnected in at least one layer.

This is a property of the external piece, independent of the full graph's edge count or a fixed old drawing.

## The six-clique must be connected in each layer

The six clique sites belong to a single connected component in at least one layer. Indeed, if two of them lie in different components of the first layer, their edge is in the second, and each other clique site shares the second-layer component of at least one of these two.

Call the layer where the clique is connected (P), and suppose the clique is split between components of the other layer (Q). Every mark belongs to the clique component of (P): otherwise all six of its clique spokes lie in (Q), joining the six there. So no component of (Q) can contain a mark from both (A) and (B).

- If a component of (Q) has three to five clique sites, it leaves out at least two marks and at least one clique site. Every edge from its clique sites to these outside labels has to lie in (P), giving a (K_{3,3}).
- Otherwise its positive clique-component sizes are at most two. Either some components group three clique sites against the other three, again giving a (K_{3,3}) in (P), or the sizes are (2,2,2). In the latter case a mark in a clique component, together with that component's two clique sites, has all edges to the other four clique sites in (P). So no mark can lie in one of those components. Taking a mark outside them and both sites of any one clique component now gives the same (K_{3,4}) in (P).

These contradictions prove the claim for both layers.

## A bipyramid in one layer and a prism in the other

Say a mark is present at a clique component if it belongs to that component. Each mark is present at at least one of the two clique components. Marks from opposite pairs cannot both be present at both, by the disconnection requirement. Consequently one pair has neither mark present twice. Its two marks must be present at the **same** clique component: otherwise they would be in different components of both layers despite being adjacent. Rename this pair (B) and this layer (P). All twelve spokes from (B) to (Z) lie in (P).

Consider the embedding of this (K_{2,6}) inside (P). Its faces are quadrilaterals, each using two consecutive clique sites in the cyclic order around (b). Denote the cycle in that order by (C). In (P) an edge between clique sites can only connect consecutive sites of (C), and the mark (a) can touch at most two clique sites, also consecutive if there are two. These facts hold by restriction of the embedding to the (K_{2,6}): a new edge or a star must lie in one of its faces.

The other layer (Q) contains the whole complement of (C) on (Z), the triangular prism. In any embedding of the prism, both triangular cycles are facial because the other triangle remains connected when either is deleted, so there is no vertex on the other side of that cycle. Euler's formula and the face lengths then leave three quadrilateral faces. Each quadrilateral omits one edge of the prism's matching between its two triangles, and the two sites of that matching edge are **opposite in (C)**.

The mark (a) must therefore touch at least four sites of the prism in (Q), since it touches at most two in (P). It must sit in a quadrilateral face of the prism and touch its four sites. The two sites it misses in (Q) are opposite in (C), but both their edges to (a) must then be in (P), where its two neighbours have to be consecutive. Contradiction.

## Use for the rainbow-frame construction

In the native (K_6ee C_5) frame, each cross pair covers the rank-nine donor exactly once. If its external endpoints were connected on both layers, retaining the two external paths and contracting would draw the impossible 12/61 cone. Thus the hypothesis of the lemma applies to all four virtual cross comparisons. This supplies a *second*, more architectural reason not to keep repaginating the same complete six-clique extension. The 19/96 eight-mark construction is unaffected.

The positive direction is to change at least one colour comparison so it no longer requires complete donor coverage, or to change the external amplifier rather than using the complete six-clique on these four marked ports. The lemma does not exclude such replacements.
