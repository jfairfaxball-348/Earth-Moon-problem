# Shared two-colour selector with three rank-eight outlets

This combines Agent B's native 12/59 literal selector with Agent A's
rank-only limb implication (commit e8b1136a89d20186). The two named
reference vertices are (a,q). The selector (r) can only use one of
their two colours in any proper nine-colouring. It need not use a fixed
one. In the full 69/386 construction, (r) is the actual left split pole
in all three limbs. Its three guard edges are inherited real edges.

The three (z) outlets form a triangle, and so do the three (w)
outlets. Every (z) sees (r). At most one (z) can therefore use a
colour in the pair from (a,q). In each of the other two limbs the
rank-eight right body avoids (a)'s colour, so it must use (q)'s
colour. The unique available place for it is (w). This gives equal
colours at two adjacent (w)'s. The saved ten-words certify exact ten.

The old 69/386 graph contains an induced **42/239** exact-ten core
on the selector, the three right bodies, and the real comparison
edges. Its shared set ({a,q,r}) has only one edge and separates the
private selector sites from the right bodies. In a two-layer drawing,
one layer would have to be a 120-edge triangulation; a separating
triple in a triangulation must form a triangle. Thus this particular
core, and every full graph containing it, is not biplanar. All **239**
single-edge deletions have explicit nine-words, so thinning this
exact core cannot preserve the ten-colour claim.

The new **46/261, 50/283, and 54/305** constructions replace one, two,
or three right bodies by a hub joined to a sparse 7-Ore graph. Each
new body still requires eight colours, so the same short proof applies.
The two-layer slack increases from one edge to three, five, and seven
edges respectively. This removes the *one-deficit* separating-triple
argument; it does not assert that the new candidates are biplanar.
Their two-layer verdicts remain open in this certificate.

Run `python -S verify.py` to check all exact-ten statements, the labelled
core, its separation, and the 239 proper deletion colourings.

A sharper necessary budget applies to these separator layouts. On the
page where the separating triple has no edge, the deficit is at least
two. Otherwise adding just one edge would triangulate that page. The
new edge would have to join the two separated sides, and the other
diagonal of the resulting quadrilateral joins two vertices of the
triple. Since that diagonal was absent, it could be added instead,
giving a triangulation still cut by a nontriangle. The page with at
most one separator edge has deficit at least one. Thus the one-Ore
replacement (deficit three) just meets this stronger necessary bound;
the two- and three-Ore replacements have two and four edges of
additional budget respectively.

A distinct **54/305** version is also in the replay: it uses three
copies of the same 7-Ore geometry, with the outlet at the one body
position not ruled out by the initial bounded local checks. In the
first mixed replacements, the tested (split 1, outlet type 0) and
(split 3, outlet type 7) local configurations were refuted by checked
planarity certificates. The all-same version avoids those exact
induced components. Its planarity is not certified.
