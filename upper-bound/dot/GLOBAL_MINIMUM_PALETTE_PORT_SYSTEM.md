# Global minimum-palette port system

31 Dec 2026 ~15:38 UK. This is a direct attempt at the arbitrary-order unavoidability bridge, not an enumeration or a new catalogue of local list repairs. **No universal contradiction obtained; the upper bound remains 12.** No BK assumption is needed here.

## 1. Forced simultaneous rainbow ports, not a chosen isolated Kempe lock

Let G be an arbitrary globally order-minimal edge-maximal biplanar non-11-colourable graph and x any original degree-11 vertex. Among ALL proper 11-colourings of G-x and all colour classes in them select one of minimum cardinality A (m=|A|). Write a for its label and S=V(G)-(A union {x}). Fix the other ten labels. Thus m <= (|G|-1)/11. Every proper 11-colouring of G-x makes N(x) rainbow, so there is a unique a0 in A adjacent to x.

Define P=A union {x}. G[P] is exactly the one edge x a0 and isolated vertices; G[S] is 10-colourable. The following hold for EVERY proper 10-colouring f of G[S], with the same fixed S, P:

* Every p in P sees ALL ten labels on N(p) intersect S. For x, use noncolourability of G and the rainbow property. For u in A, if some label were absent, giving u that label and giving A-u label a would properly colour G-x with a class of size m-1, contradicting the choice of A. This argument covers a0 too, since x is absent.
* Each G[S+p] is 11-chromatic. Every 11-critical subgraph of it contains p. In particular this is a simultaneously forced family of carrier graphs attached to ALL members of P, not just one root. They may overlap arbitrarily, and no unjustified disjointness or size bound is imposed.
* For every pair of distinct labels b,c and every p in P, some connected component of the induced b-c graph in S has BOTH a b-neighbour and a c-neighbour of p. Otherwise swap b,c in precisely the components containing a b-neighbour of p, which contain no c-neighbour of p; this frees b at p and contradicts the first bullet. The component can be arbitrarily large and spanning paths can overlap for different ports. This is mandatory even for arbitrarily high-degree ports; there is no assumption of geometric cofaciality or that any chosen colour class is maximal independent.

In particular one can choose any 10-colouring of S in attempting the universal contradiction. We are not obliged to preserve the initial colouring from which A was selected.

## 2. Exact arbitrary-size independent exchange obstruction

For a fixed such f, let J be ANY independent subset of S. Let T=N_G(J) intersect A. Suppose each u in T has some label b(u) all of whose f-coloured neighbours in S lie in J. There is no requirement that b(u) be the same across ports. Since A is independent, give T these labels, J label a, and keep A-T label a and the other vertices unchanged. This is a proper colouring of G-x: J is independent and anticomplete to A-T, and no selected b(u) survives on a neighbour of u. Thus

    if every u in T has such a wholly captured label, then |N(J) intersect A| <= |J|.   (1)

For G itself put T'=N(J) intersect P. The identical exchange is legal provided (i) every p in T' has a wholly captured label; (ii) T' meets {x,a0}; and (iii) if both x and a0 are moved, their assigned labels differ. P-T' is then independent and the only possible edge between moved ports is x a0. Consequently **NO such J exists**, for any proper ten-colouring of S, in the hypothetical counterexample. This is an all-order global obstruction involving the actual minimum class and actual original graph, not a requirement to find an arbitrary-degree subgraph admitting prescribed artificial lists.

These assertions remain true even when J is very large and the ports arbitrarily high. The inequality is not a conventional Hall condition: partial exchanges must avoid an unremoved neighbour in A.

## 3. Mandatory repetition payments across the whole minimum class

For u in A define r(u)=d_S(u)-10 >=0. In any f, at most r(u) distinct labels repeat at u and at most 2r(u) neighbours carry repeated labels. For w in S with two or more neighbours in A, at least one of those neighbours u must see the label f(w) repeated in S. Otherwise J={w}, T=N(w) intersect A violates (1).

More importantly, for EVERY w in N(x) intersect S that misses a0, at least one u in N(w) intersect A sees f(w) repeated. Proof: w is the unique occurrence of f(w) at x (d_S(x)=10). If all its A-neighbours also see it uniquely (including the vacuous case of no A-neighbours), use J={w} in the G version: x is moved, a0 stays, all moved ports are independent. This would fully 11-colour G. Similarly, a neighbour w of a0 that misses x and carries a singleton label at a0 must see a repeated instance of f(w) at some member of A other than a0; otherwise moving a0 and the other touched A-members gives a complete colouring. The asymmetry is important: no conclusion for w adjacent to both ends without a second available label.

Let B(f) be the union of the following sets of S vertices:

* those with at least two A-neighbours;
* the x-neighbours missing a0;
* the a0-neighbours missing x that carry singleton labels at a0.

Each w in B(f) can be assigned one incident repeated-label contact at a member of A. Distinct vertices use distinct incidence occurrences, irrespective of overlaps among the three sets. Hence

    |B(f)| <= 2 sum_{u in A} r(u).

This is global over the whole minimum-palette class and holds in every 10-colouring of its complement. In original degree terms the sum on the right is sum_{u in A}(d_G(u)-10)-1; there is no degree restriction on A. It is a necessary restriction only. In particular the high excess and the size m cannot be removed from the right side by this argument.

## 4. Why this has not closed the universal bridge

A fractional independent-set cover (even the known improvement over 11 for biplanar graphs) does not by itself imply that an independently chosen J in S captures a whole colour group at EVERY touched port. Dropping unpayable contacts can propagate through the (unbounded) port system. Indeed the first bullet forces all ten labels at every port in every complement colouring, so one cannot simply use an unused label there. The minimum-class bound m <= (n-1)/11 is an UPPER bound, and the repeated-contact budget grows with m. Thus no conclusion that a favourable exchange is unavoidable follows by dividing the budget by n or by testing fixed graphs.

The unavoidability question becomes whether the simultaneous port-compulsion, component intersections, and exchange inequalities can all hold with the two completed plane embeddings in an actual vertex-minimal obstruction. An approach must derive an impossible global inequality or exhibit a valid J (or another full colouring), not merely accumulate additional sufficient exchange rules. This run also considered using the general critical-density improvements: the available general large-k clique-free bounds do not supply average degree >=12 for k=12. Nor does a fractional chromatic bound below 11 round automatically to an 11-colouring. Those shortcuts are not used. No finite-order or positive-control search was run. No success claim.
