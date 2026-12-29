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

### Simpler exclusion and a chorded-even-link extension

The remaining K_{|O|,2} contact is actually impossible by the rainbow lock alone: every nonadjacent distance-two pair in O has a common cycle neighbor plus the two common E-neighbors. A nonedge uv between low root neighbors can have at most two common low root neighbors, since each common low c needs a missing arc u→c or v→c (otherwise c reaches at least one back), and each endpoint can supply at most one. Even more directly, both u,v already use their missing arcs on O, so no other low vertex can be adjacent to both. The geometric argument above is retained as an independently sufficient reduction, but is not needed here.

Now allow the **even cyclic link E to have arbitrary chords** while O is induced odd of length 5 or 7, all 11 root neighbors still low, and incident layer edges at x disjoint. Odd-link arcs are exhausted exactly as above. For any low z∈E, its contacts to O form a clique, hence at most two consecutive O vertices: two nonadjacent contacts would both have allowed incoming arcs to z, and z has at most one missing outgoing arc. If there is exactly one contact c, z→c must be missing: otherwise z and O are in the same SCC and predecessor propagation requires another contact. If there are two consecutive contacts c,c', in the directed cyclic order, the arc z→c to the first must be missing (predecessor outside the contact set), and z→c' is allowed. Thus any contacted z has degree 12 and uses its only missing outgoing arc on O.

For adjacent contacted vertices z,w∈E, their mutual arcs along E are allowed. At z, the SCC condition between w and any incoming O contact forces w adjacent to every O contact of z; symmetrically their contact sets are identical. Each connected component of the contacted E-subgraph therefore has a common contact set of size one or two consecutive vertices.

**Geometric restriction 1 (E nonclique).** Define A={u∈O: u has an edge in the even layer T_E to some member of E}. Then A must be a clique, hence at most two consecutive O vertices. Otherwise choose nonadjacent a,b∈A and merge. x peels. If any E vertex can peel (because it has another activated neighbor or a duplicate port), all of E peels along its cyclic link: after x is removed, the next cycle neighbor of an activated vertex has lost at least two original incidences. If no E vertex can peel, all E vertices have current degree exactly 11; their cycle is biconnected and not a clique or an odd cycle, so the degree-list operation deletes all E. Thus D={x}∪E is enough (greedy or one degree-list block). In T_O link a,b via x; in T_E each contacts the connected E∪{x}. The smaller biplanar quotient restores D, contradiction. For this reduction we may greedily peel only E vertices, ignoring eligible vertices elsewhere. Even E of length 4 or 6 with extra chords remains non-Gallai unless a clique.

**Geometric restriction 2 (even E arbitrary).** Let B⊆E consist of vertices with a contact to O in T_O. If nonadjacent a,b∈B have any common neighbor c∈O (the two common-neighbor edges may be in either layer), merge a,b and peel x,c. Then all of O peels along its cyclic link because each successive neighbor has lost x and a peeled cycle neighbor. In T_E link ports via x, and in T_O they contact connected O∪{x}. Thus any nonadjacent pair in B has disjoint neighborhoods in O.

These two restrictions handle arbitrary chords in the even layer link without graph-order assumptions. They do not assert all remaining contact patterns are impossible. In a contact-free odd link, the global issue is still linking through the eventually activated region, or charging high barriers.
