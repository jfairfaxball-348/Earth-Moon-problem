# Essential-cover propagation from all proper deletion colourings

31 Dec 2026, ~01:13 UK. **Direct universal-bridge work building on GLOBAL_CRITICAL_QUOTIENT_COVER.md.** No universal contradiction, no new repair calibration, no graph-order work.

## Quantified obligation

For arbitrary globally minimum-order edge-maximal non-11-colourable biplanar G, arbitrary high-induced H, and any original degree11 root x, let S=N(x) and P be the (at most44) nonedges of G[S]. The global cover theorem forces every vertex outside S union {x} to occur in some critical quotient support. Aim to force a vertex outside S union {x} absent from the **intersection of all critical supports for each p**, simultaneously, contradicting this conclusion. Or exploit the resulting global face constraints to force an existing repair. This examines actual G criticality across all proper deletion colourings, not one fixed rainbow lock.

## 1. Mandatory vertices and edges, independent of choices of cores

For p={a,b}, put Q=(G-x)/p. Treat the port as a single vertex. For an ordinary vertex v of Q, let v be p-essential if Q-v is 11-colourable. Equivalently it belongs to EVERY 12-critical subgraph of Q. (Q is 12-chromatic, by the preceding cover theorem.) For v outside S union {x}, this is equivalent to existence of a proper 11-colouring of G-v with a,b equal: lift a colouring of Q-v and give x a missing colour, or restrict a colouring of G-v. The same equivalence holds for an anchor v in S-p. In G-v, S-v then has ten vertices with at least one equal pair. The port itself is essential but will not be counted as an ordinary omitted vertex.

For an edge e of G-x with at least one end outside S, call it p-essential if G-e admits a proper 11-colouring in which a,b are equal. Equivalently its image in Q has a unique original representative and belongs to EVERY critical subgraph of Q. To see why unique is necessary, any proper colouring of G-e has the endpoints of e the same colour (else it colours G), so if e's image were duplicated by another surviving edge, a=b would violate that edge. Conversely a unique-image edge present in every critical Q-subgraph can be deleted to colour Q; equalizing a,b leaves a colour for x. Edge essentiality implies essentiality of its ordinary endpoints by vertex deletion.

In the edge-critical spanning F version these profiles give an exact description of the simultaneous cover, not just arbitrary chosen supports: every nonterminal edge has nonempty p-essential set, and for every vertex outside the root/anchor set some p-essential profile is nonempty. In original edge-maximal G redundant edges need not be covered, but all nonterminal vertices are. Use G here so the page triangles really exist.

## 2. Global essential profiles propagate through ALL deletion colourings

Take an ordinary v outside S union {x} which is p-essential, and let f be ANY proper G-v 11-colouring with a=b. All eleven colours occur on N_G(v), because G is noncolourable. If a neighbour u has a singleton colour in this neighbourhood, assign that colour to v, yielding a proper G-vu colouring keeping a=b. Hence edge vu is p-essential. If u outside ports and x, it is also a p-essential vertex. Therefore:

**Every nonessential ordinary neighbour u of an essential v has a REPEATED neighbour colour in EVERY proper G-v colouring with a=b.**

Let q=d_G(v)-11, the number of extra colour occurrences at v. At most q distinct colours are repeated, and together their groups have at most 2q vertices, because each repeated group of size t>=2 spends t-1 extras >=t/2. Consequently the set A of nonessential ordinary neighbours of v satisfies, simultaneously,
    |A| <= 2q,        chi(G[A]) <= q.
These inequalities also hold for the set of neighbours whose incident nonterminal edge vu is not p-essential. The omitted neighbourhood bound uses actual proper colourings for EVERY vertex, not local lists or degree estimates alone.

When v is an original degree11 vertex (q=0), ALL its ordinary neighbours and incident nonterminal edges are p-essential; all degree11 components outside S+x have identical nonempty p-essential profile.

When v is degree12 (q=1), it has at most TWO nonessential neighbours and they must be nonadjacent in G (their colour is the unique duplicated colour in every such deletion colouring). In particular **no facial triangle in either completed page has exactly one p-essential ordinary degree12 vertex and two nonessential ordinary vertices**. This is a global face monotonicity condition for each of the simultaneously covering labels. When v is high q is its degree-minus11, not fixed, and the stated bounds remain valid.

For a degree12 anchor v in S-p, its quotient degree is at most11. If essential, some critical quotient contains it and must use every incident quotient edge (degree11). If its quotient degree is below11 it is never essential. In degree11 case all ordinary neighbours of that anchor in Q must be essential, and all quotient edges incident to it are in every critical support. There is no claim about uniqueness of representatives for a duplicated port edge: a degree12 anchor with two port neighbours would instead have quotient degree10 and is excluded. An original degree11 anchor in S-p loses x and cannot be essential.

## 3. Exact all-p necessary omission closure

One may force omitted vertices independently for all pairs p by the following monotone closure, keeping the port out of the omission set. Work in original labels U=G-x, p endpoints protected; a neighbour relation to protected endpoints is never counted as omitted.

Seed with every ordinary vertex of Q=(G-x)/p of degree <=10, lifted to U. These are in no critical support. In particular all original degree11 anchors not in p, any original degree11 ordinary vertex seeing both ports, and any degree12 anchor seeing both ports are included.

Repeat until no addition:
- For v outside S+x and p, let A=N_G(v) intersect currently omitted vertices. Add v if |A|>2(d_G(v)-11), OR chi(G[A])>d_G(v)-11.
- In particular a degree11 ordinary vertex is added by one omitted neighbour, a degree12 ordinary by three omitted neighbours OR two adjacent omitted neighbours. This is a genuine TRIANGULAR bootstrap, not a requirement that an unbounded ordinary threshold closure be paid.
- A degree12 anchor not a port with any omitted ordinary quotient neighbour can also be added, by the exact degree11 critical-support argument.

Induction using Section2 proves every vertex in the resulting D_p^* is NOT p-essential. The rules are statements about the intersection of all critical supports, not claims that every support omits D_p^*. Therefore for the actual arbitrary minimum G,
    intersection over p in P of D_p^*  contains NO vertex outside S union {x}.
Otherwise the full-criticality vertex cover is contradicted. All roots with d11 outside S+x still belong to some p-essential profile simultaneously. This is a forced global obstruction on every root, from criticality at every other vertex.

## 4. Attempted universal bridge and precise limitation

Try to show the simultaneous omission process above forces a common outside vertex, by Euler charge on its closures in both completed pages (including that degree12 essential vertices cannot have consecutive omitted spokes in either cyclic link). This would prove 11, and does not require finding a smaller independently repairable configuration.

But the seed mechanism has a genuine structural non-start: if x has all degree12 anchors, p is a cross-page nonedge with no other common neighbour, and all other vertices have degree>=11, then every ordinary vertex of Q has degree>=11. The seed is EMPTY. The closure rules by themselves then do not exclude any ordinary vertex for that pair. The arbitrarily large isolated/independent-root structural avoidance family in Agent4's ISOLATED_DEFECT_BARRIER.md provides exactly this min-degree/triangulation geometry (degree11 roots with separated stars and zero common external neighbour for cross-rim pairs). It is known-colourable, not an actual critical counterexample; no new test is needed. We cannot claim the actual min counterexample has such a stalled pair, nor infer the omission intersection must be nonempty just from geometry. A direct proof must exploit noncolourability beyond these per-label bounds, or force an actual p with a cofacial critical support by the earlier topology bridge. The new constraints add a concrete all-colourings global relation, but no universal contradiction follows yet.

Do not spend the next run expanding or calibrating this closure or adding local sufficient repairs. Work directly on whether the essential-cover family and its mandatory colour equalities can coexist with *full* criticality and two completed pages, or pivot to a different universal contradiction. In particular, at a degree12 p-essential vertex having two incident p-nonessential edges, their opposite endpoints are the identical fixed duplicated pair in EVERY proper G-v with p repeat. They give further exact global dependencies between essential labels at different roots, which may be used to derive a contradiction across all roots, not just one p. No BK reliance and no upper-bound change.