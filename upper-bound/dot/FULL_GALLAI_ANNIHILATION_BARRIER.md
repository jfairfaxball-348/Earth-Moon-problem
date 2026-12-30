# Full Gallai barrier at a maximal nonzero-vector annihilation stall

30 Dec 2026. Strengthens ANNIHILATION_MATCHING_GALLAI_STALL: **no exceptional branch is needed** whenever the eligible component has at least two branches at the candidate gate. Unconditional local algebra; no-low-K8 only to force the two-branch condition in a common case. This is an actual arbitrary-size necessary condition on an entire terminal closure.

## 1. Transfer at the annihilation gate vanishes for a saturated exponent

Let actual exterior w=s indicator(N_H[u]), d_H(u)=10, s!=0, as in FIRST_AFFINE_ANNIHILATION. Consider ANY eligible AT batch B containing u, with exponent alpha satisfying

    alpha_u=d_B(u)-1.

Orient all u-edge factors as (U-X_v), so
    P_B=P_(B-u) * prod_(v in N_B(u))(U-X_v).

Within B the old w-linear polynomial is exactly s(U+sum_(v in N_B(u))X_v); crucially no other B positions marked. Multiply: coefficient of U^(d_B(u)) identically ZERO, because U times the next-to-leading coefficient −sum X_v cancels the contribution from sum X_v times the leading coefficient1. Hence coefficient at alpha+e_u in weighted numerator zero, and **T_u=0**. This is independent of lengths, remaining exponents, chords, signs of other transfers, or high graph.

If z is another eligible neighbor of u lying outside B and anticomplete to B−u, descendant row at z remains s−T_u=s≠0. Thus such a batch can NEVER annihilate all actual exterior profiles. This uses nonzero VECTOR preservation, not merely nonzero total.

## 2. Even cycles with at most one chord always give this exponent

An induced even cycle C has central all1 monomial coefficient ±2. If u in C, alpha_u=1=d_C(u)−1. If C has exactly one chord ab, multiply cycle polynomial by (X_a−X_b). Use central exponent all1 plus one at an endpoint a; coefficient up to sign is 2−(-1)^(cyclic distance(a,b)), i.e. 1 or3, nonzero. If u chord endpoint choose extra at u, giving alpha_u=2=d_B(u)−1; otherwise choose either endpoint, alpha_u=1=d_B(u)−1. All exponents within degree-list caps at every eligible vertex. Thus every induced even cycle with at most one chord containing u has an AT choice with T_u=0.

For clarity the same conclusion applies if B excludes u and an eligible z∈N_H(u) is anticomplete B: w'_z=s trivially. These choices are valid actual-invariant-only propagation.

## 3. The entire eligible component must be Gallai

Let E be the connected component of current-degree<=11 induced graph of H containing u. Suppose E−u has at least two connected components. Each touches u by connectedness; choose z in a different component adjacent to u. If E were not a Gallai tree, a nonclique non-odd-cycle block contains an induced even cycle with at most one chord (classical Rubin block lemma, used in standard degree-choosability/AT proof). This batch B lies in a single branch of E−u if not containing u; if it contains u, B−u connected (cycle minus u even with chord) and lies in one branch. Choose z outside that branch. Then z anticomplete B−u, and §1–2 or trivial case without u preserves actual nonzero row. CONTRADICTS maximal nonzero-vector-preserving stall. Hence

    **E IS A GALLAI TREE.**

No exceptional branch. Every other eligible component (not containing u) has zero old w on all positions, and any degree-AT nonGallai batch would preserve w unchanged; hence each is Gallai as well. Therefore **entire eligible induced graph is a Gallai forest** at such a stall.

The two-branch hypothesis is genuinely necessary for this proof: when E−u connected, no guaranteed exterior marked z anticomplete to chosen B. But ANNIHILATION_MATCHING_GALLAI_STALL already forces distinct physical clique clusters to be joined only by simple matching on singleton clusters (>=4 eligible neighbors), arbitrary paths, with same-cluster components belonging to same branch. Thus E−u can be connected only if ALL eligible neighbors belong to one physical clique cluster, or if exactly two singleton terminals matched and no other terminals. In particular if u has >=7 original low eligible neighbors and is itself original low, no-low-K8 forbids the single clique cluster and there are >=4 terminals. So the full Gallai-forest conclusion holds in this ordinary-gate case. Also true twin greedy set U={u} as in earlier file. More generally if >=4 eligible neighbors and their physical graph is not clique, full Gallai conclusion holds, independent of no-low-K8 and even allowing same-cluster multiport components prior to this argument.

## 4. Consequence: every branch is genuinely a classical Gallai cone

Once eligible E Gallai, any neighbor cluster C with u forms a clique block, and any matched singleton pair with its connecting component forms an odd-cycle block through u: if connecting K has multiple physical attachments at a terminal, an alternative path, or a non-bridge path within K, the block containing u and path would strictly contain that odd cycle. It cannot be a clique (terminals nonadjacent), so by Gallai must be exactly one odd cycle; any extra edges to a terminal from K are on another cycle through u or share two vertices with that block, contradicting maximal block. Thus each matched-pair component has exactly one physical contact at each terminal and unique bridge path (odd length between its K-ports); branches of K may attach arbitrarily to its internal vertices via other Gallai blocks.

Similarly any unary K with r>=2 contacts at v must have all those ports in one block of K, and K+v block containing v either clique or odd cycle. For r>=3 it must clique, so ports exactly entire clique block: every vertex of the block of K+v except v shares edge to v. For r=2, either ports adjacent (triangle clique) or they are endpoint ports of an odd bridge path, yielding odd cycle through v. To justify one block: K connected, each two v-edges lie on cycle via K, so all edges from v to K lie in same nontrivial block. All vertices of this block excluding v induce clique or path, respectively; path edges must be bridges in K, since any nonbridge edge would lie in other cyclic block sharing two vertices with the block in E. This mirrors unary full bad-palette result but now STRUCTURAL for all branches, independent of the spare label/class. Note full bad-palette capacity itself need not hold in the one spare branch; this proof forces block structure without asserting exact list saturation.

Thus pre-annihilation terminal eligible frontier now has the same Gallai rigidity as an ordinary stationary closure, with only a single greedy gate u of current10 in the ordinary case. This considerably narrows all-size occurrence without enumerating lengths or orders.

## 5. New quotient opportunity without restoring D

At this stall every proper coloring of H-u=G−D−u makes ALL original current neighbors X-u rainbow. Pick nonadjacent a,b∈X-u (e.g. eligible terminals in different branches). In contrast to original root-only quotient repair, we are allowed to START with D already deleted, regardless of restoration/AT history: it is enough to find a proper coloring of H-u with a=b. Identify a,b, pin merged port, then greedily peel or degree-list peel from H-u (not G). Every unpinned eligible neighbor of u loses u and peels; through each eligible branch anticomplete to ports, the whole branch peels along its connected graph. Branch with one port still peels all other connected portions containing another u-neighbor. Any terminal quotient whose merged port has degree<=10 restores from a proper original subgraph and contradicts rainbow. Likewise if two ports can link through ALL deleted originals D+u+new peeled region separately in both completed pages, minimum biplanar graph colors quotient and valid reverse peeling restores H-u, contradiction. No restoration of D needed. All prior deficit/facial barriers apply to this enlarged deleted set, provided terminal quotient min degree>=11 (they only use counts), and can charge degree11 roots swallowed before choosing the pair. This is an explicit new bridge from the abstract maximal invariant stall to the earlier unbounded quotient mechanism. Need force enough roots or page links; not claimed universal.

Universal Earth–Moon upper bound remains12. Main next goal: exploit this full Gallai frontier and pre-deleted D with a carefully chosen pair in different branches; no generic finite graph-order enumeration.
