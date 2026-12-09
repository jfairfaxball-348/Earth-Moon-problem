# Multi-hub signature rigidity and exact exceptional-clique classification

**Status:** proved local reduction, with a complete abstract list-extension decision procedure in the nonzero-signature regime. It does not establish unavoidability or an improved universal Earth–Moon bound. The proof works without assuming planarity, a common rotation, or any special exterior colouring.

Extends [HUB_COLOUR_BUDGET.md](HUB_COLOUR_BUDGET.md). Read the current upper-bound workstream and the new geometric reductions by Agents 2 and 4 before choosing this direction. The relevant starting snapshot was `baebecfa7df5bcb2732b224a2fc2a8a497bf2e8d`.

## 1. Model and quantifiers

Let C and S be disjoint, nonempty, connected induced patches; C is a Gallai tree (all nontrivial blocks cliques or odd cycles). Write m_h(v)=1 if h in S is adjacent to v in C, and 0 otherwise, and m(v)=sum_h m_h(v). Let k be the palette size. Consider **arbitrary** lists satisfying

    |L(v)| >= d_C(v)+m(v)       (v in C)
    |A(h)| >= d_S(h)+1          (h in S).

We ask whether every such pair of list assignments extends to a proper colouring of the whole induced C union S. A list obstruction only disproves this universal extension statement; it does not prove that the graph has chromatic number k+1.

In an 11-colouring counterexample, take C from degree-11 vertices and S from higher-degree vertices. After deleting C union S and colouring the exterior, the low lists meet the displayed lower bounds. The high lists do too if

    r_h := |N(h) intersect C| >= d_G(h)-10.

More precisely the high list lower bound is 11-d_G(h)+d_S(h)+r_h, which can be supplied to the checker. All reductions are vertex deletions, so the remaining graph is biplanar.

## 2. Block palettes: self-contained dependency

For a connected graph with lists of size at least its degree, a strict surplus at one vertex gives a colouring: root a spanning tree at that vertex and greedily colour in reverse tree order. In a Gallai tree, a tight uncolourable degree-list assignment has the blockwise-uniform form

    L'(v) = disjoint union of P_B for all blocks B containing v,
    |P_B| = d_B,

where d_B is the regular degree inside B (clique order minus one, or 2 for an odd cycle). The singleton has no nontrivial blocks, and its bad list is empty. This is the classical degree-list obstruction characterization of Borodin/Erdos-Rubin-Taylor (e.g. [Kempe equivalent list colorings revisited, Lemma 2.1](https://doi.org/10.1002/jgt.23142)). Here is a direct proof for the Gallai-tree case used here.

For an endblock B with cut vertex z, each noncut list has size d_B. The colours of z preventing extension through B form a set F of size at most d_B; equality requires the noncut lists to be the same palette F. For a clique this follows by Hall's theorem after deleting the colour of z from its noncut lists: a Hall failure is possible only if all these lists were identical and contained that colour (also covers a bridge). For an odd cycle the noncut vertices form a path with two-element lists, whose endpoints each lose the colour of z. Failure requires both endpoints to have lost that colour, so at most two colours fail. If both colours fail, both endpoint lists are the same two-colour set; greedy propagation must be forced at every step for each of these two choices, since an extra choice would permit colouring the remainder. The two forced colours stay distinct at each step, so every intermediate list is the same pair. This proves the equality assertion. The single-block case is the same argument after selecting any vertex as z.

Delete the noncut vertices of B and remove F from the list at z. The remaining connected graph has lists at least its degrees. If the original was uncolourable, the remainder is uncolourable (any colouring of it would extend across B), so there can be no surplus at z. Thus |F|=d_B, F was wholly in the list at z, and the noncut lists were exactly F. Induction on the number of blocks gives the claimed form and disjointness. Conversely, lists formed from such block palettes are uncolourable: at an endblock, every colour in its palette prevents extension, so one may remove that block and its palette at the cut vertex and induct. This argument is independent of computer verification.

## 3. Signature invariant and rigidity theorem

Let M be the vertex-by-block incidence matrix of C, with M(v,B)=1 iff v belongs to B. Its columns are linearly independent: the bipartite block-vertex incidence graph (include every vertex, not just cut vertices) is a tree, and any nonempty subset of columns contains a column with a vertex incident to no other selected column. Eliminate that column and induct. Define

    pi : R^{V(C)} -> R^{V(C)} / col(M)
    sigma_h := pi(m_h).

The checker computes a canonical integer representative by subtracting block columns at a fixed sequence of single-active-block pivot vertices. The same pivots are used for every marker, so equality and zero tests are exact.

**Rigidity theorem.** Suppose some sigma_h is nonzero. If the joint lists admit no colouring, then necessarily:

1. S is a clique of order t;
2. all sigma_h are equal and nonzero;
3. the lists at every hub are the same palette U of exactly t colours;
4. all low lists have their exact lower sizes.

**Proof.** Any proper partial list colouring of S extends greedily, because each |A(h)|>=d_S(h)+1. Under the hypothesis of no joint colouring, every proper colouring phi of S leaves an uncolourable residual degree-list assignment on C. Tightness forces every incident hub colour at each low vertex to be distinct and present in its original list, and forces exact original low sizes. Write a_c(v)=1 if colour c is in L(v). The residual membership vector for each colour c is

    a_c - sum_{h: phi(h)=c} m_h.

It belongs to col(M), by the block palette characterization and disjointness at each vertex. Therefore the quotient sum

    sum_{h: phi(h)=c} sigma_h = pi(a_c)

is independent of the proper list colouring phi, for every c. If a hub of nonzero signature could be recoloured alone, the quotient sum for its old colour would change. Hence it is frozen in **every** proper colouring of S.

For any universally frozen hub h, in every proper colouring its neighbours must use each colour of A(h) other than its own. Since |A(h)|>=d_S(h)+1, this means exact equality and neighbours rainbow with precisely those other colours. If a neighbour j could be recoloured alone in any proper colouring, its old colour would disappear from the neighbourhood of h, contradicting universal freezing at h. Thus universal freezing propagates through connected S.

Each colour of A(j) can be prescribed at j and extended to all of S. For adjacent frozen h,j, all such colours must belong to A(h) by the rainbow-neighbour property. Hence A(j) subset A(h), and symmetry gives equality. All hub lists are the same palette U. If S were not complete, a shortest path between nonadjacent vertices would exhibit a vertex with two nonadjacent neighbours. Prescribe the same colour from U at those two neighbours and extend greedily: this contradicts its rainbow-neighbour property. Thus S is a clique, and |U|=t. Every permutation of U on the clique is proper, so the quotient-sum invariant forces all sigma_h equal. This proves the theorem. QED.

**Critical-graph application.** For a connected low patch C, form H_C from all high vertices h with r_h>=d_G(h)-10. Each connected component S of the induced H_C containing a nonzero signature must be a clique of equal nonzero signatures, with r_h=d_G(h)-10 at every hub. Otherwise every exterior 11-colouring extends. Strictly more contacts would force |A(h)|>d_S(h)+1, inconsistent with rigidity. This also applies to any connected induced subset of H_C.

For a low tree the quotient is one-dimensional, represented by the difference between the number of marked neighbours on its two bipartition sides. Thus opposite nonzero imbalances, or a nonzero imbalance connected to a zero imbalance, force reducibility. For a low clique the column space consists of constant vectors, so equal nonzero signatures require identical proper nonempty marked subsets.

For an induced low P3, a degree-12 hub adjacent to both endpoints cannot be adjacent to another qualifying high hub of a different type. Its connected qualifying high component is a clique of degree-12 hubs all seeing the same endpoints. (A degree-12 hub seeing all three is already excluded by surplus; a degree-13 hub seeing all three has a different signature.) For an induced low triangle, every qualifying component containing a degree-12 hub seeing exactly two vertices must be a clique of degree-12 hubs seeing exactly that same pair. These are structural restrictions, not consequences of Gallai's theorem alone.

## 4. Resolve the exceptional clique exactly

The theorem does not say that equal-signature cliques always obstruct. Here is a complete finite test for their abstract list-extension problem, including arbitrary-order Gallai trees C.

Assume S is a clique of t hubs, signatures all equal nonzero, and the supplied hub lower bounds equal t. Otherwise the preceding theorem applies (all-zero signatures are deliberately left unresolved). Relabel the forced common hub palette U as {0,...,t-1}. Choose reference hub 0. Because M has independent columns and signatures coincide, for every hub h there is a unique integer coefficient vector delta_h satisfying

    M delta_h = m_0 - m_h.

Integer coefficients follow from the pivot elimination. For any colour c in U and any h, there is a permutation of U putting c on h. Let x_{c,h}(B) be the 0/1 membership of c in the residual palette of block B for such a permutation. The vector is unique by column independence, depends only on c and h, and satisfies

    M x_{c,h} = a_c - m_h,
    x_{c,h} = x_{c,0} + delta_h.

Consequently each block B must have coefficient range max_h delta_h(B)-min_h delta_h(B) at most 1. If the range is 1 (a **variable** block), membership is forced independently of c: define J_B as the hubs attaining the maximum. The block palette, for any permutation phi, contains precisely phi(J_B) among U. Hence |J_B|<=d_B. If the range is 0, call the block fixed and let J_B be empty.

At any vertex v incident to a variable block, some hub is in that block's J_B. For every c in U, its residual membership under the corresponding hub choice is 1 there. Therefore a_c(v)=1, and no fixed incident block can contain c (disjointness). For every hub h we must have the exact partition condition

    sum_{B containing v} 1_{h in J_B} = 1-m_h(v).

In particular the sets J_B at such a vertex are pairwise disjoint and partition the hubs not adjacent to v. At a vertex without a variable block, m_h(v) is constant in h, by the coefficient equation. Call v **touched** if it is marked by at least one hub or belongs to a variable block. All U colours occur in the initial list at every touched vertex. At a touched vertex with no variable block, every hub is adjacent and the entire U palette is removed. All static block colours at a touched vertex must therefore lie outside U.

For each block B let f_B=d_B-|J_B|. Its remaining static palette P_B has size f_B; a variable block, or a fixed block with any touched vertex, must use only colours outside U. A fixed block with no touched vertex can use any colours. Palettes P_B must be disjoint at each common vertex. These conditions are necessary, since colours outside U have residual membership independent of the permutation, and for a fixed block each U colour likewise has fixed membership.

They are also sufficient: construct initial low lists as the union of all incident static palettes, with the entire U palette added exactly at touched vertices. At a variable vertex the partition condition gives sum |J_B|=t-m(v), so the initial list size is exactly d_C(v)+m(v); at other vertices this follows from the constant marker. For any permutation phi of the high clique, the residual lists are precisely disjoint unions of P_B union phi(J_B), each of size d_B on its block. The Gallai characterization proves noncolourability. This supplies a constructive abstract obstruction, not a certificate of global chromatic number.

To decide existence of the static palettes exactly with k colours, use the block-vertex incidence tree. A block chooses u_B colours from U and f_B-u_B colours outside U, with u_B=0 when it must avoid U. At each vertex the sums of these two counts must be at most t and k-t. These integer constraints are necessary and sufficient: root the incidence tree at a vertex, and assign child block palettes successively, avoiding the parent palette and earlier siblings at that vertex. The count constraints ensure enough unused colours in each of the two pools. A child block introduces no other already-processed vertex. Use a bottom-up DP over parent-block counts and a two-dimensional capacity table at each vertex, and reconstruct palettes top-down. The code implements this DP and constructs a literal list witness whenever feasible. All-zero signatures remain outside the complete classification.

Thus, for the nonzero-signature regime and given lower bounds, **REDUCIBLE** is a universal arbitrary-list extension proof, and **ABSTRACT_OBSTRUCTION** supplies an assignment at those lower bounds with no joint colouring. Extra lists can only help. If the interior graph is biplanar and the lower list sizes arise from exact prescribed total degrees, an abstract obstruction can also be realized by attaching a private leaf of each forbidden colour to each interior vertex, preserving biplanarity. This realization does not enforce minimum degree on the exterior, global criticality, or a specified actual exterior graph.

## 5. New configurations

- **Two opposite-sign hubs:** low path 0-1-2-3; adjacent degree-12 hubs see {0,2} and {1,3}, respectively. Each individually has only a one-colour saving, but the pair is reducible by the rigidity theorem.
- **Different contacts to a low triangle:** adjacent degree-12 hubs seeing different pairs of a low triangle are reducible. A three-vertex high path seeing the same low path endpoints is also reducible (high patch nonclique).
- **Three-hub block capacity:** low path 0-1-2-3-4; three degree-12 hubs form a triangle and see {0,2}, {0,4}, {2,4}. Their signatures are identical. Relative to the first hub, the coefficients on bridge 2-3 are 0,1,1, so that block would need two colours in a one-colour palette. This is reducible even though the rigidity theorem alone allows the exceptional clique.
- **Surviving star exception:** low star K1,3; three hubs form a triangle and each sees a different pair of leaves. Identical three-colour lists on the seven vertices are uncolourable: the hub triangle consumes the three colours, the leaves are forced to the respective missing colours, and the low centre has no colour. This is an abstract obstruction, not a critical graph.
- **Literal planar obstruction:** two adjacent hubs both see the endpoints of low P3. Hub lists {0,1}; endpoint lists {0,1,2} and {0,1,3}; middle list {2,3}. Both hub colours must be used, so the endpoints force 2 and 3, leaving no colour for the middle. `multi_hub_literal_obstruction.json` realizes these lists with 43 private leaves, giving 48 vertices, 50 edges, all three low interior degrees 11 and both hub degrees 12. The planar rotation system checks (48 vertices, 50 edges, 4 faces), and an unrestricted proper 3-colouring is supplied. Hence the exception is genuine for arbitrary fixed boundaries even in a planar graph.

## 6. Reproducible computation

`multi_hub.js` reuses the earlier block and exact-colour-profile infrastructure. No external packages or hosted jobs. Its `--analyze` interface takes a JSON object with low_n, high_n, low_edges, high_edges, cross_edges (pairs [low_index,high_index]), optional k (default 11) and optional high_min (default d_S+1). The low and high indices are separate. The checker validates connectedness and the Gallai property, determines signatures, checks the clique exception, and reconstructs obstruction lists. Status UNRESOLVED is reserved for the all-zero-signature case; VACUOUS means the lower bounds exceed the palette.

Replay:

    node upper-bound/agent-3/multi_hub.js
    node upper-bound/agent-3/multi_hub.js --literal
    node upper-bound/agent-3/multi_hub.js --scan validation/degree11_witness.json

`multi_hub_results.json` records nine named cases (619,662 canonical profiles) and all 45 ordered pairs of two-element marks on low P3 or P4 with two adjacent hubs (18,932 profiles, 25 cases with a nonzero signature). Some cases overlap; counts are tested profiles, not distinct graph isomorphism classes. Every enumeration completed within the finite per-case budget; the independent backtracker found no nonextension in any REDUCIBLE case and checked every constructed abstract obstruction. Larger lists are covered by monotonicity. Palettes k=4,5,6 were used for the larger control families; only four named families were exhaustively checked at k=11 (123,319 profiles, including 118,515 for the three reducible cases). The proofs, not these bounded checks, supply arbitrary-k and all-order coverage.

The scanner enumerates all connected induced triples of degree-11 vertices in the archived 42-vertex, minimum-degree-11 biplanar control and all qualifying high components. It found 266 triples, 607 triple/component pairs, 188 REDUCIBLE, 115 ABSTRACT_OBSTRUCTION, 304 UNRESOLVED. Repeated or overlapping patches are counted; the control is known 7-colourable, not critical. The first reducible patch has low labels [0,12,16], high labels [13,34]. This demonstrates that the restrictions detect real configurations in a nontrivial biplanar control. It does not prove that any such patch must occur in a critical graph.

## 7. Next proof obligation

Agent 2 can use the qualifying-high-component clique restriction around low P3 and triangles as a geometric/discharging rule; Agent 1 can incorporate the anticompleteness between different signature types into incidence constraints. The exact checker also handles connected low patches with many blocks without requiring enumerating arbitrary graph orders. The main unresolved issues are:

- proving a suitable nonzero-signature patch is unavoidable, or forcing the exceptional clique to violate its block capacities/actual geometry;
- extending the invariant to all-zero signatures or several low components, where a different component may obstruct each high colouring;
- exploiting actual exterior adjacency, minimum degree and criticality to remove the remaining abstract obstructions.

No all-order upper bound of 11 has yet been established. No claim of external novelty is made.
