# Global essential-vacancy graph: page obstructions and original-vertex cuts

31 Dec 2026, ~05:10 UK. Direct follow-up to GLOBAL_LOW_VACANCY_HIGH_REACHABILITY. All original vertices, arbitrary H/order. No full upper-bound proof. The conclusions below use actual global minimality and all single-vertex deletion colorings; not conditional local repair criteria.

## Quantified obligation

Let G be arbitrary vertex-minimal edge-maximal biplanar non-11-colourable with arbitrary high-induced H (degree>=13). We want to turn the globally unavoidable high vacancy endpoints into unweighted charge or an existing repair. A proposed route is to join searches across original vertices using the graph of all actually available singleton vacancy moves. Here are exact global restrictions on that graph; distinguish existential moves from sequences in a single coloring orbit.

Let M be the spanning graph on V(G) of edges e for which G-e is 11-colourable. An edge uv lies in M iff there exists a proper 11-colouring of G-u in which v's label is singleton among u's neighbors, iff there exists the reverse vacancy state at v. Indeed any colouring of G-uv must make u,v the same label (otherwise G would be 11-colourable), and restriction gives the singleton condition; conversely the singleton move reconstructs the sole-edge defect. This uses G itself (vertex-critical), not its edge-critical spanning subgraph.

As G is edge-maximal, fix any two completed spanning simple triangulations with union G, possibly overlapping.

## 1. Topological fan forcing of actual essential edges

**Every edge shared by the two completed pages belongs to M**, without degree assumptions on either endpoint. For a shared edge vu, delete v from both pages. Each page has a hole with the former cycle of v's neighbors as boundary, and u is on both boundaries. In each hole add a noncrossing fan from u to every vertex of that boundary not already adjacent to u in the page. Any existing chord in that page can be omitted from the added fan: if it already occurs elsewhere in the embedding, the added fan edges are still drawable in the vacant hole and there is no need for duplicates. The resulting graph on V-v is biplanar. By global minimum order it is 11-colourable. In its colouring, u differs from EVERY other original neighbor of v, because one of the two fans (or an original edge) supplies the corresponding adjacency. Thus u's label is singleton at the vacancy v, and vu belongs to M. QED.

Consequently all nonessential edges are page-exclusive in EVERY completed page representation of G. This is a structural constraint on the original graph across all deletions.

More generally, if P_v denotes the set of nonessential neighbors of v, then in every proper colouring of G-v each member of P_v has a duplicated label among N(v). At d(v)=11+t there are at most t distinct duplicated labels and at most 2t vertices with duplicated labels. In either page, if t=1, at most ONE page-neighbor can be nonessential; if t=2, at most TWO can be nonessential. Proof: if there were t+1 such neighbors in one page, add a K_(t+1) on them inside the hole after deleting v (t+1=2 or3, so the chords can be drawn without crossing; existing edges need not be duplicated). The smaller graph is biplanar and 11-colourable, forcing t+1 distinct labels on nonessential neighbors, impossible. No BK used. For t=0 no edge at v is nonessential.

At an original d12 vertex with two nonessential neighbors, they are therefore exclusive in opposite pages, and have the SAME label in EVERY proper G-v colouring. Their joining edge is absent and cannot be added to G-v in a biplanar way, by global minimality. An original d13 vertex with three nonessential neighbors in any single page is impossible, even when its other page has many high vertices.

## 2. Global restrictions on components of the actual move graph

Let C_1,...,C_s be connected components of M (on original vertices), with edges of G between different components called crossing. Each crossing edge is nonessential. For any facial triangle of either page, a vertex whose component label differs from both other vertices has two crossing edges in that page. It must be high (degree>=13), by Section1.

**No edge with two original low endpoints can cross components of M.** Such an edge uv would have distinct component labels at its low ends. In either incident facial triangle, regardless of the third vertex's component label, at least one of those two low ends has two crossing edges in that page, impossible. Hence every connected component of G[low], even including edges not individually realizable as singleton moves, lies entirely inside ONE component of M. This is a global merging of low regions on original vertices, without choosing different weights or counting colourings.

**Every crossing low-high edge has a high endpoint of degree at least14.** Suppose uv crossing, u low, v degree13. The two distinct facial triangles incident to uv in its page must have their third vertices in the component of u: otherwise u is a low singleton component label on the triangle. Thus v has nonessential edges in that page to u and both distinct third vertices, violating its two-neighbor limit (Section1). So an original degree13 high cannot have a low neighbor outside its M component.

More generally, for a crossing edge uv with d(u)=d(v)=13, the opposite vertices of its two incident faces must have one component label equal to u's and the other equal to v's. If both are in the same endpoint component, the other end has three crossing neighbors in the page. If a third label occurs in either face, both endpoints already have two crossing neighbors; the other face then gives a third at one of them. Each opposite vertex must also be high: it is incident to a crossing edge with an original degree13 endpoint. Thus a degree13-degree13 crossing edge is in a very rigid all-high four-vertex interface.

These conclusions do not require that the full singleton *state* orbit of a vertex traverse every edge of M; they concern the union of possible moves across all deletion colorings. The earlier original-vertex search theorem applies separately, and ensures every M component containing a low vertex contains at least two distinct high vertices (conditional BK).

## 3. Strong global original-vertex cut budget for M components

Any nontrivial partition of G into two unions of components of M has at least 22 crossing edges. Indeed take arbitrary proper 11-colourings of the two shores, supplied by global minimality. Permute the labels on one shore uniformly. Each cut edge has probability 1/11 of a monochromatic conflict. With <=21 cut edges, expected conflicts <2, so some permutation has at most one. Zero is a proper 11-colouring of G (impossible); one makes that cut edge essential, contradicting the definition of the partition. Thus min cut >=22, regardless of edge-criticality of G and of the orders of the shores.

Write Q=sum_{h high}(d(h)-12), h13=# degree13 vertices, and m_cross for edges between distinct components of M. All such edges have high endpoints and any crossing low-high edge meets a high of degree>=14. Since every nonessential neighbor must bear a duplicated label in each deletion colouring, cross degree at a high h is <=2(d(h)-11). The sum of crossing incidences at low vertices is the number of crossing low-high edges and is bounded by the sum of crossing incidences at high vertices of degree>=14. Consequently

    2 m_cross <= sum_{d=13} 2(d-11) + 2 sum_{d>=14} 2(d-11)
              <= 4 h13 + 6 sum_{d>=14}(d-12)
               = 6 Q - 2 h13.

For s>=2, applying the cut bound to each component then gives

    22 s <= 2 m_cross <= 6 Q - 2 h13.

This is a global unweighted high-excess budget for the actual original-vertex essential move components, extending high reachability beyond arbitrary selected states. It bounds the number of such components, NOT the number of degree11 roots inside each.

## 4. Current limit / direct next step

If we could show that a surplus of low roots over high excess inside one of these tightly coupled actual-move regions must force a known two-source/degree-list/AT repair, the exact global equation #degree11=Q+24+2(shared edges) would force such a region. We have proved the original-move regions cannot separate any low-low adjacency, and cannot separate a degree13-high/low adjacency, and their cuts have >twice the ordinary one-edge repair threshold. This is real global information, not a new sufficient local condition.

But existential movement in M is not full state reachability; different available edges can require incompatible initial state colourings at their common vertex. And there need not be one root per M component, so the last cut count cannot be substituted for the required root-vs-excess allocation. The direct proof remains open. Pursue actual compatibility or use the all-deletion-colourings constraint at nonessential cuts to derive a prior repair; do not simply refine bounds on M components or verify more known-colourable graphs.

Universal bound remains12. No BK used except the explicitly imported two-high reachability statement.
