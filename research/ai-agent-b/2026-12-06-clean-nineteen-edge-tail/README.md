# The remaining nineteen-edge clean donor tail is excluded

Fix a K₇ in the eight-vertex-critical factor H on 15
labels. The induced graph J on the other eight labels
cannot have 19 edges in any clean biplanar witness.
The zero-deficiency case is absent from the
[degree-list block signature](../2026-12-06-clean-saturated-list-tail/README.md);
all [single-deficient
cases](../2026-12-06-close-single-deficient-clean-tail/README.md)
are already excluded. Since e(H)≤60, the only new
case has 60 edges and two unit-deficient vertices of J.

Fix any compatible allowed pair of colours on the two
deficient labels x,y. Delete those colours from the lists
of their neighbours. Every remaining list still meets its
degree in the remaining graph, since deleting two labels
can remove at most one list colour per lost adjacency.
Every component of J−{x,y} must block a pair that no
other component blocks; otherwise deleting any vertex
there would still leave an obstruction for every compatible
pair, contrary to vertex-criticality. For such a pair the
component has an uncolourable degree-list assignment, so
is a Gallai tree and its reduced lists are unions of its
block palettes. The original lists are recovered by
adding back the chosen colours at the corresponding
neighbours. If a vertex neighbours both x and y, their
chosen colours there must be different in a blocking pair:
otherwise that vertex would acquire positive list slack,
and the degree-list characterisation would make the
component colourable. The two deficient labels each have
degree at least two in J as both lists are nonempty.

There are six remaining labels and at least six edges.
The replay checks every possible literal forest graph on
these labels. Exactly 3,767 labelled Gallai forests match
the 23 verified graph representatives. It tries every
attachment to x,y, both possibilities for the x–y edge,
every equality type of the chosen component-blocking
pairs, and all compatible block palettes. For each
constructed graph it directly checks the remaining
literal list-colour problem and checks every vertex
deletion. Of the resulting factors, 485 labelled records
cover seven representatives by explicit isomorphisms.

The zero-slack shadow replay covers 557 configurations:
481 contain a literal K₉ and the other 76 have explicit
proper nine-colourings. Thus any surviving order-16
one-universal donor with a K₇ must leave **at least 20
edges** outside every choice of that clique, in addition
to needing at least two deficient labels there.

Run `python3 verify.py --out replay.json` for the whole
proof replay without third-party solver dependencies.
