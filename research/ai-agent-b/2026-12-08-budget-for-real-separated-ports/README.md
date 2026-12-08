# Budget real contacts to separated ports

A redraw of the [separate-component clique mount](../2026-12-08-seat-a-real-eight-clique-around-disconnected-donor-pages/README.md) gives a real **49-vertex, 264-edge** graph, with pages **136+128**. It keeps the full (K_8) and the unmodified 41/197 rank-nine Hajós donor. There are 39 actual cross contacts, three more than the first mount; each root sees three to six private vertices. A proper nine-word is supplied, so this is a construction resource, not a ten-colour witness.

## Choose the donor density before trying to separate the ports

For a different use of donor components, suppose (k) terminal labels lie in distinct connected components on **each** page and every terminal has positive degree in the union. If the graph has (nge 2k+2) vertices, then its two layers together have at most (6n-8k-2) edges.

For one page let (t) terminals have positive degree, and let (z,l,h) count its singleton, two-vertex and larger components. At least (k-t) components are singleton ports and at least (t) are nontrivial. If (h>0), the planar edge count is at most (3n-3z-5l-6hle3n-3k-2t-1). If (h=0), at most (lfloor n/2floor) edges fit, also below that bound. Sum both pages and use (t_0+t_1ge k).

If the other (d=n-k) labels form a rank-nine donor and every donor label has a terminal contact, this gives **(m_Dle 5d-2k-2)**. The old 21/99 and 17/82 donors therefore cannot fill a separated four-port socket by this coverage method on their present graphs. The larger 79/385, 196/961 and 313/1537 [Ore donor bodies](../2026-12-07-build-k8-free-ore-cones/README.md) have, respectively, 0, 9 and 18 edges of slack for four ports in this test. It is a design budget, not a guarantee or a vertex-count cutoff.

For a fixed donor page split, check components before trying terminal assignments. Each connected donor component can see at most one terminal in that page. If it has (sge2) vertices and (m) edges, that terminal can contribute at most (min(s,3s-3-m)) contacts; a singleton contributes at most one. In the 49/264 host's donor sheets these caps sum to 16 and 18, below the 41 contacts needed to cover all donor labels. So keep this drawing for its clique contacts; for separated ports redraw the donor or start with a roomier one. Within a component, faces of distinct blocks can be joined through actual cut vertices; searching just the faces of a single saved embedding can miss such a route.

Run `python check.py` with NetworkX for the literal safe construction, whole donor rank provenance and both component capacities.
