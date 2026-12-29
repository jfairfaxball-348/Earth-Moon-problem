# Critical rainbow-lock exclusion for contacted induced layer links

29 Dec 2026. Builds on the exact [SCC rainbow-lock theorem](RAINBOW_LOCK_SCC.md). This is a local occurrence restriction at arbitrary graph order, regardless of the number/degrees of high vertices elsewhere. It uses actual critical coloring rather than only layer-degree arithmetic.

## Theorem

Let G be a minimum-order biplanar graph not 11-colorable, completed to two planar triangulations on the same vertex set. Suppose x has degree 11; its incident layer edges are disjoint (no shared edge at x); both cyclic layer links of x are induced cycles in the **union graph**, each length at least four; and all eleven neighbors of x have original degree at most 12.

Then **there are no edges of G between the two links**. (In fact all eleven neighbors must have degree 12.)

## Proof

Color G−x with eleven colors. Its neighbors are rainbow. Name colors by their corresponding root neighbors. Let the allowed arc digraph D on N(x) be as in [RAINBOW_LOCK_SCC.md](RAINBOW_LOCK_SCC.md): v→u (u≠v) iff uv is an edge and u's color is unique among neighbors of v in G−x. All list-colorings of the neighborhood with exterior fixed must be rainbow. Each low11 vertex has no missing outgoing arc along neighborhood edges and each low12 vertex has at most one.

### Induced cyclic links exhaust all missing arcs

In either induced link cycle C, length at least four, each vertex c has two nonadjacent cycle neighbors a,b. If both arcs a→c and b→c are allowed, then at least one of c→a,c→b is allowed (at most one missing outgoing arc at c). Thus c can reach an incoming neighbor and the SCC lock theorem breaks rainbow. Consequently each c must receive a missing arc from one of its two cycle neighbors. Each member of C can supply at most one missing arc. Equality of supply/demand around C forces EVERY member to have degree 12 and exactly one outgoing missing arc, entirely within C, and exactly one incoming missing arc from C.

The missing arcs form a permutation using only the cycle edges. Such a permutation is either a full directed cycle (one direction around C) or disjoint directed 2-cycles constituting a perfect matching of C. Proof: its cycles are length two, or a simple cycle of length≥3 in the underlying chordless cycle, which must be the whole cycle. The complementary allowed arcs are also either the reverse directed cycle or the other perfect matching of mutual allowed arcs. In particular an odd induced link has a single strongly connected directed cycle. Every cross edge between the two links has **both** allowed arcs: each endpoint's one missing arc is already on its own link.

Let O be the odd link (length 5 or 7) and E the even link (length 6 or 4). They partition the 11 root neighbors. The odd link is strongly connected in D. Suppose z∈E has any contact to c∈O. Since the cross arc is mutual, z and all of O belong to the same SCC. At c, z and its incoming predecessor from the directed odd cycle must be adjacent by the SCC lock. Repeating around O gives that z is adjacent to every member of O.

Write Z for the set of contacted vertices in E. Every z∈Z is thus complete to O; at any c∈O all those incoming vertices are in the same SCC, so Z is a clique. As E is an induced cycle of length≥4, |Z|≤2. Moreover for z∈Z, its allowed incoming E-neighbor z' (there is one) is in the same SCC if the E allowed arcs form a directed cycle or a mutual matching. At z, the incoming z' and every c∈O must be adjacent, so z' also lies in Z. If E is a directed cycle, predecessor propagation forces Z=E, contradiction. If E is a mutual matching, Z is exactly one matched pair {z,z'}, adjacent in E. Therefore the only possible nonempty cross graph is K_{|O|,2} between O and this adjacent pair.

### The remaining complete contact is geometrically reducible

Let T_O be the odd-link layer and T_E the even-link layer. Every member of O is adjacent to x in T_O. At most two members c of O can have both cross edges cz,cz' present only in T_O: three such vertices together with {x,z,z'} would give a K3,3 subgraph of T_O. Therefore at least |O|−2≥3 vertices of O have a cross contact to z or z' in T_E. Choose two nonadjacent such vertices a,b (O is an induced cycle length≥5).

Identify a,b; delete x first, then z,z'. Indeed x has degree 11 and loses a duplicate neighbor by the identification, so its quotient degree is ≤10; z,z' originally have degree12, each is adjacent to x and both a,b, so after x is deleted their quotient degrees are ≤10. This is a valid greedy restoration sequence from the quotient. In T_O the ports link by a−x−b. In T_E each of a,b has a contact to z or z', and x,z,z' are connected in T_E (x has both even-layer spokes); hence the ports link through {x,z,z'} in T_E as well. Contract the appropriate path separately in each planar layer and delete the other interior vertices/edges, giving the smaller biplanar quotient (G−{x,z,z'})/(a=b). By minimality it is 11-colorable. Restore z,z',x and lift the identification, contradiction.

Thus Z must be empty. This completes the proof, with no restriction on vertices outside the eleven-neighbor interface.

## Scope and next use

This excludes actual critical occurrences with all-low root neighbors, both union-induced cyclic links (lengths 4+7,6+5), and any cross contact, even an arbitrary large number of external high vertices. It is not a proof that such roots occur, and contact-free links are not excluded; shared edges at x, triangular links, link chords, or high neighbors are genuine remaining cases. Contact-free odd/even links already seed a nontrivial component by [BOOTSTRAP_BARRIER_LINKING.md](BOOTSTRAP_BARRIER_LINKING.md), requiring a genuine high barrier in a counterexample. The next step is to prove criticality restricts the general chorded link / high neighbor patterns sufficiently to show this type is unavoidable or permit another reduction. This combines the coloring-specific SCC lock with actual layerwise identification, not merely a check of finite graph orders.
