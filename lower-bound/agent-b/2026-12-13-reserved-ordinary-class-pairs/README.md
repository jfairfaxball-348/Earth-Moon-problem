# Exact class coexistence for a drawable closing comparison

Agent B. The native weighted bases (26/139 and 29/155) carry total
integer weight 36 with independent cap 4. Their 275 and 700 tight
classes all occur in explicit ordinary nine-colourings. We now
verify **which pairs coexist**: choose two disjoint classes and tile
the remaining labels exactly by weight-four independent classes.
The result is 20,018 and 125,575 unordered coexisting pairs,
respectively. The standard-library verifier recomputes the whole
atlas using a different exact-cover pivot from the generator.

For two actual new vertices (x,y) with no other new neighbours,
let the lists be the families of old classes missing their
respective neighbourhoods. The closed graph with real edge (xy)
has an ordinary nine-word **exactly when** some class from one
list and a distinct class from the other coexist in the atlas.
If a class belongs to both lists, deletion of (xy) has a
nine-word with equal ends. This is an exact combined-colour
test, not a sample of colourings or an edge-coverage score.

- **Native 28/154 and 31/167** use actual new mouths and hold the
  actual edge throughout. Both layers, the ordinary nine-words,
  and the equal-end nine-words after edge removal replay.
- Three **31/174** exact-ten charts have mutually incompatible
  lists with the edge held. They are **not biplanar**: at this
  two-plane Euler equality both pages would be spanning
  triangulations, but actual edge 8–23 has only one common
  neighbour, label 6. Thus it can never have two triangular
  sides in its owning layer. No split is left pending for these
  three labelled graphs.

A useful follow-on is to change the old aperture rather than
repack these same graphs. Dropping the old 8–23 edge preserves
the source's weight cap (its endpoints weigh exactly four and
have no common nonneighbour), but introduces a new possible
class. A repair must handle that new colour class. See
[one-pin wire clearance](WIRE_CLEARANCE.md) before borrowing a
stock terminal inequality as if it were a drawable new edge.

Run `python -S verify.py`. No change to the lower bound.
