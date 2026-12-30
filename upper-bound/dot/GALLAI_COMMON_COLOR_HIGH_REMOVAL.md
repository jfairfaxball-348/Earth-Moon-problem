# Common reserved color and high-degree removal through arbitrary Gallai root batches

30 Dec 2026. Conditional on owner BK9 for the high-removal extension; Gallai trimming lemma unconditional. New occurrence mechanism: delete enough low11 roots to lower one high to current degree11, without first growing an affine region or absorbing that high. Does not require finite bound on number of roots/components.

## 1. Exact common-color boundary construction

Let G be hypothetical minimum non-11-colorable biplanar graph. Let D be ANY induced set of original degree11 vertices (thus its components are Gallai trees). Put H=G−D, K={u∈H:d_H(u)>=13}. Suppose we can find a proper partition of exceptional graph H[K] into three independent classes C1,C2,C3 such that NO vertex of D adjacent any member of C1.

Every ordinary boundary vertex of D has current degree<=11 IF it was originally low or has been lowered to <=11. Assume this for all ordinary boundary (in particular avoid any current-degree12 support from original highs, or include such high as exceptional in K and partition it too). Let W be ALL ordinary vertices in N_H(D), not just nonzero affine support. Extend C1 to a maximal independent set avoiding W and C2,C3; extend C2,C3 successively as usual. All remaining ordinary vertices outside W lose one neighbor per set from degree<=12; W remaining lose at least two, start<=11. Thus residual Delta<=9, no K9, BK9 gives eight colors. Together with three reserved colors gives a proper 11-coloring H whose first reserved color is absent from EVERY vertex in N_H(D). Therefore it is available at EVERY vertex of D.

Each C of G[D] has lists at least d_C, since original degree11. If such a degree-list assignment cannot color and has a common available label, by the canonical Gallai bad-list characterization the blocks carrying the common label form a whole-block partition of C (vertex-disjoint blocks covering all vertices). Consequently if EVERY C has NO whole-block partition, then all C color independently and G colors. Singleton counts as no block partition (it has the common color available).

This is stronger than requiring every region to have a nonzero-total affine profile: balanced trees WITHOUT perfect matching also color from one common available color. No need to compute their boundary weights.

## 2. Trim a partitioned Gallai component at uniformly bounded cost

**Lemma.** Let C be a connected Gallai tree of original degree11 vertices in G. If C has no whole-block partition, retain it unchanged. If it has a partition, we can delete at most SIX vertices to leave a nonempty connected induced subgraph C' with no whole-block partition, independent of |C|. More sharply deletion cost at most:
* 1 if C has an endblock that is an edge (e.g. any nontrivial tree);
* r−1 if an endblock clique K_r (r<=7 by no-low-K8);
* 2 if an endblock odd cycle.

For a single block interpret any one vertex x as the attachment. For a multisblock tree choose an endblock B, attachment cutvertex x. Let C0=C−(B−{x}). Any vector p on C0 summing to zero on every remaining block can be chosen with p_x=1. Proof: root block/vertex incidence tree at x and recursively assign new coefficients in each block so they sum to zero (e.g. put -p_parent at one other vertex, zero elsewhere). No vertex is assigned twice due to incidence tree. Since original C has a whole-block partition, its all-ones vector is sum of incidence rows of partition blocks. Endblock B belongs to that partition (it has private vertices), and no other partition block contains x. Hence the remaining partition blocks cover EXACTLY C0−{x}, implying sum_{C0}p=p_x=1.

If B clique K_r, remove all its r−1 other vertices, leaving C0; its block-zero profile total1 entails no whole-block partition (if one existed, sum over those zero block sums would give total0).

If B odd cycle, delete two consecutive vertices other than x. The remaining path has odd order, includes x, and admits alternating signs with p_x=1 and total ±1. Extend p on C0 by this path vector agreeing at x. All block sums zero: new path edges sum0, old C0 blocks unchanged. Total combined =1+(±1)−1=±1, so no whole-block partition. Keep C0 itself for triangle/edge when simpler. In all cases graph remains connected. This proves lemma. No assumption that non-partitioned C always has nonzero-total profile (false in general); it need not be trimmed at all by common-color argument.

This is a purely local **cost per blocked component, not per graph order**. It permits arbitrary large Gallai root runs to be used almost intact.

## 3. Concrete four-high K4 target

Suppose exactly four original highs induce K4. Choose distinct highs h,z. Take T=all original degree11 neighbors of h that are NOT neighbors of z. Let q=d_G(h)−12, m_h=#degree12 neighbors of h, c_hz=#degree11 common neighbors of h,z. Then |T|=q+9−m_h−c_hz. For each component C of G[T], if it has no whole-block partition retain all; otherwise use trimming lemma with best available leaf-block cost. Let L be total trim loss, and D the retained union.

If

    L <= 8−m_h−c_hz,

then |D|>=q+1, all D adjacent h, so h current degree<=11 in H. Remaining original highs at most three, and no vertex of D adjacent z. Include all three other highs in exceptional set (even if their current degrees lowered; harmless), use C1={z} and the other two singleton classes. All ordinary boundary vertices including h have current degree<=11. Section1 gives a common reserved color. Every retained component has no whole-block partition, hence colors and contradiction.

Thus **the strict reverse loss inequality is necessary at EVERY ordered pair h,z of four-high K4**, for each valid trimming choice. This removes an original high at arbitrary degree q and arbitrary order using only root components, not an assumed nonzero-affine high cone. If degree11 root adjacency to z is empty, same with z class; roots may also touch the other two highs, no requirement of unique-high h.

If all T-components are trees: L equals number of components having perfect matching (choose drop one leaf from each such component; exact cost1 sufficient). For a single component, loss at most1. Thus tree condition pays whenever number of matching components <=8−m_h−c_hz, even if q enormous. In particular if q<=7−a, a=m_h+c_hz, then L<=floor(|T|/2)<=8−a (each matching component has at least2 vertices). Or if h's two link cycles have no shared spokes, each contains at least one separator outside T, then number of components<=3+a by root runs; a<=2 suffices since 3+a<=8−a. If one page has no separator, allow one extra component, still a<=2 suffices (4+a<=8−a). These are actual all-order subcase exclusions. For general Gallai components use leaf-cost sum, not tree count.

Global budget if every degree11 root touches some high: m=sum m_h and x=sum_root(#high_neighbors−1) satisfy m+x=12−2b or <=12−2b (depending total deficit; in completed layers equality n11=Q+24+2b). Sum_h min_{z≠h} c_hz <= (1/3)sum_roots t(t−1) <= (4/3)x, since t<=4. Hence at least one h,z has a=m_h+c_hz<=4 (better if shared edges); this is independent of q, but NOT sufficient to guarantee the trimming-cost inequality. Cases a=3,4 with many matched/block-packed runs, and high-free roots, remain.

## 4. Multi-common-color extension

More generally seed m specified independent exceptional classes avoiding D, and exclude ALL ordinary boundary W of current degree<=12−m from each of these first m maximal independent sets; then remaining 3−m sets seeded by rest exceptional classes. Exactly as multiple exact classes proof, all W remaining finish degree<=9. This produces m distinct common available labels on D. A Gallai bad degree-list assignment with m common labels requires a whole-block partition and each partition block palette size>=m (each common label's carrying-block partition is unique by incidence-tree argument). Thus C with beta(C)<=m (using HIGH_HUB_GALLAI_ROOT_CONES) extends; no trim is needed for any tree when m>=2. Requires actual boundary degree condition and enough compatible high classes; one must NOT assume a current degree11 boundary vertex can be excluded from two initial sets without extra neighbor loss.

Next: force root trim cost <=8−a for one h,z using geometry of Gallai blocks along high link runs, or combine this exact common-color method with high-hub cone profiles when cost is large. Arbitrary G size is already allowed in both criteria. High-free root case and high graph not K4 remain major gaps. Universal upper bound still12.
