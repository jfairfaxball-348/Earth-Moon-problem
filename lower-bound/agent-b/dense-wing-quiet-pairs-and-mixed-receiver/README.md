# The quiet-pair requirement of a literal dense wing

Let the wing be K10 with two disjoint edges uv and hx deleted. It has a
native split (Agent A's 21+22 drawing is included). It is a particularly
small conditional palette constraint: if u and v differ in a proper
nine-colouring, then h and x must match.

**Geometric restriction.** In any biplanar supergraph of this literal
wing, no path from u to v with all internal vertices outside the wing
can lie on one sheet. Otherwise contract all but one edge of the path
on that sheet, delete the other exterior vertices and restrict the
other sheet to the wing. This draws the wing with uv restored, which
contains a K9. The same applies to h and x, separately. This also
proves that neither missing pair is cofacial on either sheet of the
wing itself.

A constructive consequence: an exterior connected component, on either
sheet, can attach to at most one of {u,v} and at most one of {h,x}. There
are only four allowable two-vertex attachment pairs. They are exactly
the real edges between the two pairs. Attaching such a component along
one of these edges on its actual sheet is sufficient if that component
with the edge adjoined has a planar drawing. This gives a simple
edge-sum construction, avoiding a full dense-interface redraw.

## Mixed receiver palette and first geometry screen

Take a seven-chromatic old body H disjoint from the wing; join every
old vertex to u and v, and join it to **one** of h or x. If u and v
differ and h=x, H has at most six colours available. The wing requires
exactly that bad h=x state when u and v differ, so the composite forces
u=v in every proper nine-word. It cannot use eight either: then H needs
seven colours, u=v follows from the two complete terminal joins, and
the wing forces h=x already because its K7 must use all seven colours
other than u. The supplied nine-words show exact nine. This proves the
desired chromatic relation, not a planar split of the composite.

The quiet-pair restriction makes every vertex of H distribute its u/v
spokes oppositely. Moreover adjacent sites of H must have the same
orientation: an edge between opposite orientations produces an exterior
u-to-v path of length three regardless of the sheet holding that edge.
Thus each connected component of H has a uniform orientation. On each
sheet it must be outerplanar, because the appropriate terminal is
universal to it. It follows that H itself must split into **two
outerplanar graphs**. On a particular sheet no old component may carry
both an h spoke and an x spoke either.

In particular, every H=K4 join C5 variant of this mixed receiver is
excluded before edge search: H has 31 edges on 9 vertices, while two
outerplanar graphs have at most 30. This does not depend on how the
old h/x incidences are distributed. The other supplied exact-nine
target uses a 13/41 non-clique Hajós body and is 23/123; the edge-count
test passes, but its whole-graph planar split is not certified. The
next constructive options are an old body with a **verified**
outer/outer split or using a less rigid conditional wing.

Run `python -S replay.py` for the literal native wing, two checked
nine-words and the colour/geometry premises.
