# Global edge-transfer identities in the ordinary colour ring

31 Dec 2026 ~18:35 UK. Direct attempt to remove the obstacle of comparing different original deletion polynomials, building on GLOBAL_NEIGHBORHOOD_COINVARIANT_ANNIHILATOR.md and GLOBAL_LOW_CHARGE_OVERLAP_UNAVOIDABILITY.md. **No universal upper-bound proof yet.** All results unconditional, no assumption on maximum degree or high-induced H.

## 1. Exact polynomial transfer on ANY original edge, at arbitrary degrees

Take an arbitrary vertex-minimal edge-maximal biplanar counterexample G, k=11, m=e(G); every G-v is k-colourable, and d(v)>=k. Use the ordinary colour ring B_W=C[x_w:w in W]/(x_w^k-1) and canonical representatives of individual degrees <=k-1. Write F_v=tilde(P_{G-v}) and F_e=tilde(P_{G-e}); the former always nonzero, the latter nonzero precisely when e is essential (its deletion lowers chromatic number). Fix a total order on vertices for signs P_G=product_{i<j}(x_i-x_j). Write sigma_v=(-1)^{number of neighbors before v}, Q_v=sigma_v F_v. On edge uv, compare deletion polynomials after renaming the vacancy variable: write Q_{v -> u} for Q_v with x_u replaced by x_v, in the ring on V-u. This is just a variable permutation, not identification of two existing vertices.

Let delta_v=d(v)-k>=0. For a neighbor u define the following polynomial entirely in N(v)-u:

    L_{v,u}= sum_{j=0}^{floor(delta_v/k)}
                  (-1)^(delta_v-jk) e_{delta_v-jk}(N(v)-u).         (1)

Here e_0=1. In any proper k-colouring of G-v, ALL k labels appear on N(v), so the neighbor-label multiset is the full palette plus delta_v extra occurrences. Let E_v(t) be the degree-delta_v product (t-label) over those extra occurrences, counted with multiplicity. If c is the color of u, then

    L_{v,u}=E_v(c).                                                (2)

To verify, product_{w in N(v)-u}(t-x_w)=(t^k-1)/(t-c) * E_v(t)
= (sum_{j=0}^{k-1} c^j t^{k-1-j}) E_v(t), since c^k=1. Summing coefficients at t^{k-1+mk}, m>=0, of this product gives exactly E_v(c): each E_v coefficient appears once with the appropriate power of c modulo k. On the left the sum is the elementary-symmetric expression (1). This works with arbitrarily many repeats, not only delta_v<k. In particular delta=0 gives L=1, delta=1 gives L=-sum_{w in N(v)-u}x_w, and (1) has top homogeneous part (-1)^delta e_delta(N(v)-u).

**Identity on every original edge:**
    Q_u L_{u,v} = - Q_{v -> u} L_{v,u}                              (3)
in B_{V-u}; the two L polynomials in (3) use their original variable names (their variable sets omit both endpoints).

Proof: a proper assignment of G-e has x_u=x_v=c, since otherwise G itself colours. On assigning x_u=c in F_e=(sign) F_u product_{w in N(u)-v}(x_u-x_w), the product on a proper G-u assignment is k c^{k-1}E_u(c): if c is singleton, this follows from the derivative of t^k-1; if duplicated, both sides zero. An improper assignment of G-u contributes zero. The calculation with v removed gives the identical restricted F_e up to opposite normalization sign, because the omitted edge uses opposite difference at its two endpoints. Divide the common scalar k c^{k-1}, which is nonzero on the entire colour grid. Identity follows. No assumption of essentiality is needed, though both sides may vanish for nonessential edges.

Even more precisely (unnormalized signs immaterial),

    F_e = +/- (sum_{i=0}^{k-1} x_u^i x_v^{k-1-i}) F_u L_{u,v}       (4)

in B_V, reducing the right side in all variables. The sum is k c^{k-1} when the two labels coincide and zero otherwise; the previous evaluation proves (4). The coefficient at x_u^{k-1} is exactly +/- F_u L_{u,v}. Consequently if F_e is nonzero its TOTAL canonical degree is deg(F_u L_{u,v})+(k-1), since this coefficient attains the upper bound of that product. For an original degree11 vertex u all its incident edges are essential and L_{u,v}=1. In particular (3) is an exact one-factor transfer to any high endpoint, with factor of degree at most its original excess over 11, independent of the graph order and of how large d(v) is.

## 2. Comparing wrap levels across the entire original graph

Define integer M_v=(m-d(v)-deg F_v)/k>=0 (all nonzero terms of canonical F_v have total degree congruent to m-d(v) mod k). For essential edges analogously M_e=(m-1-deg F_e)/k. For a nonessential edge use M_e=+infinity for the following inequalities. From (4) and deg L_{u,v}<=d(u)-k, one obtains M_e>=M_u and M_e>=M_v. If d(u)=k then M_e=M_u on every incident edge, so

    d(u)=11 and uv edge  =>  M_u>=M_v.                              (5)

In particular M is constant on every connected degree11 component. This is an original-vertex exact scalar, not a statistic averaged over unequal populations of deletion colourings.

There is a strong consequence when an edge drops from the anticipated top-degree product at v, i.e. M_e>M_v (including M_e=infinity). Necessarily delta_v>=1. Let H_v be the highest homogeneous part of F_v in the truncated algebra A_{V-v}. By (4), the top term of F_v L_{v,u} cancels in that algebra. Thus

    H_v e_delta_v(N(v)-u)=0.

Independently, H_v is annihilated by e_{delta_v+1}(N(v)),...,e_{d(v)}(N(v)) by the single-neighborhood theorem. Put D=N(v)-u. The ideal generated by these elements together with e_delta_v(D) is EXACTLY the ideal generated by e_delta_v(D),...,e_{d(v)-1}(D), since e_j(N(v))=e_j(D)+x_u e_{j-1}(D) and we can induct on j. These are the last k elementary symmetric polynomials for |D|=d(v)-1. By the generalized coinvariant annihilator theorem,

    H_v is in the extended ideal generated by all k-subset
    Vandermondes of N(v)-u, for EVERY edge with M_e>M_v.            (6)

This is a simultaneous condition on ONE highest homogeneous polynomial, even when many dropped edges have overlapping neighborhoods.

**Unconditional structural consequence.** Let T_v be the original degree11 neighbors u of v with M_u>M_v. Then T_v has clique number at most delta_v=d(v)-11 (for delta_v=0 it is empty). In particular for d(v)=12 this drop set is independent; for d(v)=13 it is triangle-free.

Proof: suppose S subset T_v is a clique of size delta_v+1 (if this number exceeds the neighborhood size, vacuous). Choose a graded-lex priority order putting all vertices of S first. By (5) and (6), for every u in S the common leading monomial of H_v dominates a descending k-staircase on N(v)-u. There are exactly k-1 vertices of N(v) outside S. Thus each such staircase must start within S-u (since it uses k vertices, and S is first). Hence for EVERY u in S some vertex of S-u has exponent k-1=10 in the SAME leading monomial. At least two distinct original low vertices of S must have exponent10. Both have degree exactly10 in G-v, so these two exponents in any contributing original monomial assign ALL their incident edges to their respective variables (no wrap is possible at degree10). They cannot be adjacent, as their mutual edge could not be assigned to both. Contradiction. This applies to arbitrarily high v; for large delta the conclusion can of course be trivial from the clique bound.

The wrap-level restrictions do not yet give a global monotone path to high excess or imply that some repair must succeed. In particular do not assume M strictly drops along arbitrary low-to-high edges.

## 3. Exact coefficient transport through an entire original low component

For adjacent degree11 vertices, L=1 at both ends of (3), so normalized deletion polynomials really are identical up to minus sign and renaming vacancy. Along ANY degree11 path, compose these full polynomial identities. For a chosen initial x in a connected degree11 component C, and any y in C, the entire canonical F_y is +/- F_x after permuting variables along the path, fixing every exterior variable. This is an identity of ordinary graph-polynomial representatives, not merely a pairing of supports or a conjectural coupling of states. It holds at arbitrary component size.

Consequently a SINGLE chosen leading monomial vector of F_x, by using the correspondingly permuted priority order for F_y, obeys the collective boundary staircase requirements from GLOBAL_LOW_CHARGE_OVERLAP_UNAVOIDABILITY for every independent R containing ANY y in C, on the permuted B(R). No summation of separate incompatible leading vectors is needed within C. For disjoint components there is no such inferred compatibility.

## 4. Rooted Gallai-component exact leading factorization

This is an additional exact result from the transfer identity, exploiting actual low-component structure rather than assuming a local list pattern. Gallai's low-vertex theorem for a vertex-critical graph (or its edge-critical spanning subgraph, which retains every edge at original degree11 vertices) says every induced connected component C of the original degree11 vertices is a Gallai tree: all blocks are cliques or odd cycles. Fix x in C. Root the block-cut tree at x, with each block B having one parent vertex p (closest to x). Order the vertices of C-x before every exterior vertex, and within C parent blocks before their child blocks. For a clique block put its nonparent vertices in any order; for an odd-cycle block order by distance on the two rim paths from its parent, breaking the tie at the two farthest vertices arbitrarily. Use graded lex in this order.

Transport to each y in C-x along a shortest path through the parent blocks, and use the single-root staircase on N(y) (exactly k vertices, all must be in the staircase). Renaming the vacancy maps its predecessor on the path to y; siblings in its parent block not on the path and all outward neighbors are unchanged. For a clique block of order s, a shortest path uses its parent then y, so the permuted neighbor set contains all s-1 nonparent vertices of that block, followed in priority by child-block and exterior vertices. The exponents on these nonparent vertices must be at least 10,9,...,12-s in the chosen order. For an odd-cycle block of order 2ell+1>=5, a shortest path uses one of the two arcs from the parent: each nonparent vertex y except the later of the two farthest has its permuted pair of rim-neighbors starting at y (its predecessor moves to y, the other neighbor is later). Thus a_y>=10 for all those y. At the later farthest vertex, the earlier farthest precedes y, giving a_y>=9. This works even with outward blocks, since those are later in priority order. K3 is covered by clique case.

Summing these lower bounds over all nonparent vertices in every block gives
    sum_{y in C-x} a_y >= sum_B [11(|B|-1)-e(B)]
                        = 11(|C|-1)-e(C).
But the right side is EXACTLY the number of edges of G-x with at least one endpoint in C-x, since all original C degrees are11. In any untruncated graph-polynomial monomial, the total exponent on C-x cannot exceed that many edges, and reduction mod x^11-1 cannot increase it. Therefore all lower bounds are equalities. In particular the internal exponents are fixed exactly to the clique/odd-cycle patterns above, and NO edge incident to C-x contributes its exterior endpoint in any original monomial yielding this leading internal profile.

We can identify its exterior coefficient explicitly. No original exponent at an internal vertex can wrap to the asserted value: d<=11 there and all asserted exponents are >=12-s>=5 (cliques have s<=8), or 9/10. Orient each edge incident C-x to contribute its C endpoint if exterior, or its earlier endpoint in the rooted block order if internal. The incoming (chosen-endpoint) counts are exactly the asserted internal profile: each clique vertex in position j after the parent misses j edges originally; an odd-cycle nonparent misses one except its later farthest misses two; deleted edges at x simply disappear at vertices whose missed edge would have been assigned x. Other edges from child blocks are assigned to the earlier parent. This assignment on internal edges is acyclic, hence the unique internal orientation with those counts (any two orientations with same counts differ by a balanced directed subgraph of the first, which would contain a cycle if nonempty). The exterior edge choices are forced. Hence the coefficient of this internal profile in canonical F_x is exactly +/- tilde(P_{G-C}), nonzero by criticality. The same conclusion holds for singleton C={x} with empty profile.

Thus for the chosen order,
    LT(F_x) = +/- (product_{y in C-x} x_y^{a_y}) LT(tilde(P_{G-C}))
with the sign understood to include the coefficient of the exterior leading term, and total degree defect M_x equals the number of wraps in the highest degree of P_{G-C} relative to e(G-C). All roots of this component have the same exterior degree budget. This factorization follows in the ordinary colour ring even if the AT truncated deletion polynomial vanishes. It uses no finite bound on the Gallai component or exterior.

Important limitations: the Gallai component need not be large; previous structural barriers permit arbitrarily separated singleton roots. The exterior polynomial is still a biplanar proper subgraph, not asserted to have small maximum degree. This theorem does not force a common leading vector across DIFFERENT low components, nor show any repair succeeds. The next direct global target is now to turn the exact transfer/leading-factorization and (6) into a contradiction with actual two-page geometry and the unavoidable low-charge roots. No accumulation of bounded cases or independent conditional repair catalogues.


## 5. Ordinary vacancy swaps at a degree12 intermediary force clique ownership

Here is an additional ORIGINAL-graph consequence, permitting all high degrees elsewhere. If v has degree12, take any proper eleven-colouring of G-v. The N(v) multiset consists of all eleven labels and one duplicate. Let C be any connected component of G[N(v) intersect L], where L is the set of original degree11 vertices.

For any edge uw of that induced graph, u,w have distinct colours, so at least one of their colours occurs only once at v. Start the vacancy move from v toward that singleton endpoint, say u. Move the vacancy next to w, then back to v. The latter two moves are legal because their current vacancy vertices u,w have original degree11, and in every proper deletion colouring such a vacancy has all eleven neighbor colours distinct. The net result is precisely to swap the colours on u,w in G-v, keeping all other vertices fixed. If the singleton endpoint was w, reverse the route. Thus, for EVERY proper G-v colouring, each adjacent transposition along edges of C is legal, regardless of the duplicate's current label. Such transpositions generate every permutation of the colours on C (even before knowing that those colours are distinct).

If two vertices of C have equal colours, a permutation could put those equal colours on the ends of an edge of C, contradicting legality. (Singleton C is immediate.) Hence C uses |C| distinct colours in every proper G-v colouring, and every vertex outside C adjacent to a member of C has colour not occurring anywhere in C, because permuting colours could otherwise put that colour on its neighbor. If C were not complete, take a nonedge ab inside C. Recolour a to the colour of b: it conflicts with no vertex of C because its labels are distinct and a,b nonadjacent, and with no exterior neighbor by the preceding permutation property. This produces a proper G-v colouring with two members of C of equal colour, contradiction.

**Therefore every component of the original degree11 neighbors of ANY degree12 vertex is a clique.** Moreover its palette is avoided by every external site touching it, in every proper deletion colouring. With the repo's no-low-K8 theorem these cliques have size<=6 (v is also low); the clique conclusion itself is unconditional from criticality and does not use that theorem or BK.

Combine with (5)-(6): if a degree12 vertex v sees an edge uw of low11 vertices (hence u,w in the same low component), their wrap levels M_u=M_w>=M_v must equal M_v; otherwise u,w belong to the drop set T_v, proved independent in Section2. Thus **EVERY facial triangle with two original degree11 vertices and a degree12 tip lies entirely within one wrap level**, independent of how either planar partition is drawn. In a page link of degree12 v, any consecutive run of original degree11 neighbors lies within one clique and has length<=6 under no-low-K8. Higher-to-lower wrap transitions from degree11 roots into degree12 vertices cannot involve any such low-low edge in a face. This gives an exact geometric restriction on the wrap partition, not a global proof: a hypothetical G could still have many isolated degree11 roots (then no such low-low triangles), and one cannot infer that all vertices at a common level are low or that a useful repair is present.

For the unavoidability objective, the key question remains whether Euler's unavoidable low-charge roots plus the original wrap-level interfaces force a successful existing reduction. These triangle equalities are part of that quantified global constraint, not a claim that excluding this type of interface solves arbitrary H.
