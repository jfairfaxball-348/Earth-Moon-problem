# High-hub cones on arbitrary degree-eleven Gallai components

30 Dec 2026. New arbitrary-order seed family using **many degree11 roots adjacent to one high**, not degree12 wheel rims. Unconditional actual-list theorem, standard Gallai degree-list characterization. Specifically targets the four-high case where, if every degree11 root sees a high, the total surplus high-low incidence beyond one per root is only 12 (and smaller when the planar layers share edges). This is not a proof that all graphs force the required cones.

Let h have original degree 12+q (q>=1), and T be ANY selected subset of its original degree11 neighbors. All components C of G[T] are Gallai trees by Gallai's low-degree theorem in the hypothetical 12-critical G (induced subgraphs preserve Gallai-tree property). Write k=|T| and D=T∪{h}. No assumption on length/order/number of components.

## 1. Exact bad-color capacity for a Gallai component

For each connected component C, before giving h a color, its lists have size>=d_C(u)+1, where the +1 is the uncolored h neighbor at EVERY vertex. Call c bad if deleting c from all these lists leaves C uncolorable. A bad color must appear at every vertex and every original list must be exactly d_C(u)+1: otherwise a degree-list surplus at some vertex colors connected C by greedy ordering towards that vertex.

Use standard degree-list Gallai characterization: every bad degree assignment is the union, at each vertex, of palettes of its incident blocks, disjoint at cutvertices, with palette size |B|−1 for a clique block B, size2 for an odd cycle block B. (Handle singleton C separately.)

Call a **whole-block partition** a set P of pairwise vertex-disjoint blocks whose vertex union is C. It is unique if it exists. Indeed in the block/vertex incidence tree, symmetric difference of two such partitions would induce a nonempty bipartite subgraph with every involved vertex-node degree2 and every involved block-node degree>=2, impossible in a tree. All block incidence rows are linearly independent: remove an endblock and use one of its noncut vertices to isolate its coefficient, then induct (or use the incidence tree).

Define exact capacity beta(C):
* C singleton: beta=1.
* C has no whole-block partition: beta=1.
* otherwise beta=1+min_{B∈P} palette_size(B), i.e. min{clique block size or 3 for odd-cycle block} over the partition.

**Claim:** maximum possible number of simultaneous bad colors is precisely beta(C). If c,d both bad, consider canonical bad lists after deleting c. Color d still present at every vertex; blocks whose palette contains d form a whole-block partition (each vertex in exactly one such block because palettes disjoint at cutvertices). Thus P exists and every remaining bad label belongs to each P-block palette. If t bad colors, any P-block palette after removing one contains t−1 of them; so t<=beta. Conversely attain beta by choosing common bad palette T0 of beta labels, assigning each P-block a fixed set of palette_size(B)−(beta−1) extra distinct colors, and each non-P-block its own distinct palette of required size. At a vertex take union of T0, its unique P-block extras, and all non-P incident palettes. List size exactly d_C+1; deleting any member of T0 gives canonical Gallai obstruction. If no partition, attain one bad by canonical degree lists with one new common label added. Singleton trivial. QED.

For tree components this is especially simple: beta=2 exactly when a perfect matching exists, else beta=1. For any odd-cycle block alone beta=3; a clique alone beta=its order. Arbitrarily large tree components still cost at most two bad hub colors, without any enumeration.

## 2. Hub payment / exact saturation

Before coloring h, its list has size >=11−(12+q−k)=k−q−1. The union of bad-color sets over all C has size <=sum_C beta(C). Therefore

    if k−q−1 > sum_C beta(C), D is reducible;
    if k−q−1 = sum_C beta(C) > 0, D is full-payment.

Proof equality: extra at h gives a color outside all bad sets. Extra at any C vertex makes that whole component colorable after any hub color, removing its strictly positive beta budget and again payment. In an actual locked equality case, every component attains beta, its bad set lies inside h list, and the bad sets are pairwise disjoint and partition hub list. All baseline lists tight.

Useful reformulation of strict payment:

    sum_C (|C|−beta(C)) >= q+2.

Large low11 components can pay a high even if they are not individually greedy (all their vertices have exactly one high contact). This is an all-order criterion simultaneously using arbitrary many selected roots around one hub.

## 3. Affine bad-palette extractors and high cone profiles

At equality, for a component C attaining beta>=2, choose a P-block B0 of minimum palette size beta−1. Using block incidence row independence, choose an internal coefficient vector p_C with sum_{u∈B0}p_C(u)=1 and sum on EVERY other block=0. As P partitions C, sum_C p_C=1. In any failure after deleting c from exact bad set S_C (size beta), palette of B0 is exactly S_C−{c}. Other block contributions vanish. Adding c back into every list yields vector identity

    sum_{u∈C} p_C(u) * indicator(L(u)) = indicator(S_C).

This is a fixed affine extractor, independent of actual coloring. Singleton with coefficient1 gives same. For beta=1 non-singleton without a partition, an extractor exists whenever there is a block-zero vector with nonzero total: choose p_C normalized sum1. Then after deleting sole bad color all block sums vanish, so before deletion the above identity holds for singleton S_C. For tree C this latter condition is precisely unequal bipartition sizes (alternating sign profile). DO NOT assume no perfect block partition implies such a vector: a balanced tree can have no perfect matching.

If every component admits an extractor, equality cone D has full-payment affine profile whose restriction to C is p_C, and coefficient at h is -1. Indeed the disjoint bad sets partition hub list, so the sum of extractor identities minus hub list is zero. Its total s=number_of_components−1. In particular a cone with two or more extractable components has **nonzero-total** profile after absorbing h, exactly suited to EXACT_BOUNDARY_CLASS_BK, AFFINE_APEX_CONTRACTION, and BK_AUGMENTED_BOUNDARY_RANK. This is a new route to paying a high using the original n11 root supply, distinct from high wheel fan macros.

Additional valid profiles: for any C, any vector p with block sums zero AND total zero extends by zero everywhere else (including h); if beta>=2 the total-zero condition automatic because P partitions vertices. All such internal identities survive arbitrary further full-payment gluing/growth as earlier. The rank of actual exterior profiles still needs explicit checking; independent internal coefficients need not give independent boundary aggregates.

## 4. Four-high K4 source charge and a concrete link test

If h has exactly three original high neighbors (K4 case), write m_h=number of its original degree12 neighbors. Choose T=ALL its degree11 neighbors; then k=q+9−m_h and its available-list lower bound in D is **8−m_h**, independent of q or graph size. Hence necessary in a counterexample:

    sum_C beta(C) >= 8−m_h.

If equality positive, have full-payment high region and, under extractor condition, nonzero-total affine profile. If strict reverse, G colors. If m_h>=8 this particular cone test is vacuous.

If every degree11 vertex has at least one high neighbor, total low12 incidence m=sum_h m_h plus extra contacts to roots beyond one each is <=12−2b, where b shared edges in completed page triangulations: n11=Q+24+2b, while total high-low incidence=Q+36. Thus only small global surplus can be spent on degree12 neighbors of highs/multiple high contacts of roots. For example at least one h has m_h<=3 (indeed average<=3). The cone test now asks for at least 5..8 total component bad capacity at such h, rather than an order bound. If m_h=0, high edges at h partition between both page links with no shared h incident edge, and both links have >=1 high separator, root runs yield at most 3 connected components of T. If all these components are trees, sum beta<=6<8 => G colors. More generally when both links have separators and no shared edge, T has at most 3+m_h components (runs between high/degree12 separators, with edges in T). Combined with exact component type beta gives a test on arbitrary root runs. A page with zero separators contributes one additional component (all-root link cycle), so do not use the 3+m_h bound there without correction. Shared spokes also require counting actual link incidences.

The tree/no-shared/both-separated conditions are NOT guaranteed. Gallai components can have clique/odd-cycle blocks, some page links may lack separators, and many roots may have NO high contacts. But this provides a global occurrence direction: classify only hub cone bad capacities/partitions and use aggregate high-low incidence to force a high payment, rather than scan ever bigger F. For m_h small the bad-capacity bound stays constant even at unbounded q. No universal bound yet.
