# Two degree-list tails outside a K7 cannot give a clean witness

This closes part of the [one-universal order-16 case](../2026-12-06-two-universal-order16-shadow/README.md).
Let the eight-vertex-critical factor H have order 15 and at
most 60 edges. Fix a K₇ in H and let J be the graph induced
by the other eight labels. Neither the 17-edge case nor the
18-edge, 59-total-edge case can produce a biplanar clean
selective-shadow lift requiring ten colours.

Fix distinct colours on the clique. The lists for J omit
precisely the colours of clique neighbours. If J has e
edges and H has m, the list sizes sum to 77+e−m,
while each list is at most its vertex's degree in J by
minimum degree seven in H. Hence m+e≥77. At equality
all lists have size exactly the degree. Vertex-criticality
means J is a minimal uncolourable list instance, so J
is connected.

Apply the degree-list characterisation of
[Borodin and Erdős–Rubin–Taylor, Theorem 2.1](https://kostochk.web.illinois.edu/docs/2004/sidma04aw.pdf#page=4).
The blocks are cliques or odd cycles, with lists formed
as the union of disjoint incident-block palettes, each of
size one less than its block's chromatic number. The sum of
block orders minus one is seven. The verifier enumerates
all block signatures with 17–22 edges, the range when
m+e=77 and 55≤m≤60:

- At e=17, the blocks are K₆ and two bridges. The K₆
  supplies a common five-colour palette. The bridges
  can attach at one clique label, attach at distinct
  clique labels, or form a two-edge path from the clique.
  At a clique label a bridge colour is one of the other
  two. For distinct attachments the colours may agree or
  differ. At a common attachment they must differ. On a
  path the second bridge can use one of the five clique
  colours or the outside colour not used by the first.
- At e=18 and m=59, the blocks are a K₆ and a triangle
  sharing a label. Their five- and two-colour palettes
  partition the seven colours. There is one template.
- At e=22 and m=55, J contains another K₇, which falls
  in the [two-clique case](../2026-12-06-two-disjoint-k7-factors/README.md).
  Its geometry is not claimed closed here.

Of the six templates for e=17 or 18, five pass exact
vertex-criticality checks. The replay enumerates every old
edge deletion and all disjoint shadow groups costing at
most the available slack (zero for e=17, one for e=18).
Of 491 group covers, 475 retain an old K₈ with at most
one selected vertex and hence contain a literal K₉.
If one K₈ vertex was selected, its shadow is adjacent to
the other seven clique vertices and to the apex. If none
was selected, the apex joins the unchanged K₈. These
cases are nonbiplanar. The remaining sixteen are all
properly nine-coloured by the archived palettes. In
particular the e=18 and m=59 branch always has a K₉.

Run `python3 verify.py --out replay.json`. The standard-
library checker independently reconstructs the candidate
edge lists and checks every archived colour directly.
The e=18, m=60 case has a single unit of list deficiency
and is not covered by this degree-list argument.
