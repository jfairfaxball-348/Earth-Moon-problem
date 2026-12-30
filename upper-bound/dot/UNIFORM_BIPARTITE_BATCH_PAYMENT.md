# Uniform affine contact pays every bipartite batch with two cycles

30 Dec 2026. **Unconditional arbitrary-order direct payment.** This substantially strengthens DEGREE_AT_AFFINE_BATCH_MOMENTS and GEOMETRIC_BOUNDARY_RANK_FROM_DIFFERENCES: for uniform nonzero contact aggregate, a bipartite degree-list batch with at least two cycles is not merely absorbable with nonzero profiles; it is impossible in an actual lock. No cap on lengths, number of connectors, original high degrees, or graph order.

## 1. Even-cycle uniform-count fact

For an even cycle C, with lists of size at least 2, suppose the vector of color multiplicities is the SAME in every proper list-coloring. Then every list has exactly 2 colors, and the constant vector is half the sum of their list indicator vectors.

Proof: even cycles are degree-AT, and their central coefficient has transfer matrix (I+ss^T)/2, where s is the alternating +/-1 vector (see DEGREE_AT_AFFINE_BATCH_MOMENTS). Apply this to uniform weight 1, so each transfer weight is 1/2. In every exact 2-list restriction the moment proof gives the constant vector as half the sum of the restricted list vectors. If any original list has extra, changing its exact 2-subset changes the sum, impossible. This argument is unconditional (ordinary interpolation). The conclusion does NOT assert that all lists on a lone even cycle must be equal: a cycle of distinct edge-label pairs can also have fixed color multiplicities.

## 2. Positive path invariant with half endpoints

Let P be a path of at least two vertices with 2-element lists. Define the weighted color-count vector with weight 1 at internal vertices and 1/2 at both endpoints. If this vector is constant over all proper list-colorings of P, all its lists must be the SAME pair.

If any consecutive lists differ, take the LAST differing edge along the path. All lists strictly beyond it are equal to a pair S. Choose the earlier endpoint of this edge a color outside S (exists since its 2-list differs), and greedily extend backward to the start using 2-lists. The suffix can now alternate S in either phase, with the prefix fixed. The difference in weighted phase counts on that suffix has magnitude exactly 1/2: its last position has weight 1/2, every other suffix position has weight1 (it excludes the first vertex of P). Thus the two color-count vectors differ. Contradiction. No assertion about paths of order1 is needed (one vertex can use any color in its list).

## 3. Bipartite theta: three paths, arbitrary lengths

Let B be induced theta consisting of three internally disjoint paths between endpoints a,b, no extra edges. At most one path is a direct edge. Since B is bipartite, the three path lengths have the same parity. Use lists sizes 3 at a,b, and 2 at internal vertices. Suppose all proper B colorings have the same color multiplicities.

Omit the interiors of any nontrivial path P_j, leaving an induced even cycle C formed by the other two. EVERY proper coloring of P_j interiors extends C: at a,b it forbids at most one color each, so residual cycle lists have >=2 colors. For each fixed path coloring, C must itself have constant multiplicities, since global multiplicities constant. By §1, the residual lists at a,b must be exactly2, so the first and last path colors are in L(a), L(b) respectively. The even-cycle moment then gives

    constant global vector = (1/2) sum of original C list vectors
        + sum of interior path color vectors
        - (1/2)(first + last path color vectors).

For >=2 interior vertices this says the weighted path vector of §2 is constant for EVERY proper interior coloring. Hence all interior lists on P_j are the same 2-element pair S_j. For one interior vertex this is trivially a pair. Moreover each of its two labels, or either label of any end interior vertex on a longer path, can occur by greedy path coloring starting there. Thus S_j is contained in BOTH endpoint lists L(a),L(b).

* Opposite-parity endpoints (all path lengths odd). Every nontrivial path has an even number of interior vertices, alternating its S_j. For ANY pair of distinct colors c∈L(a), d∈L(b), each path has a compatible phase: if both labels in S_j, they are distinct and the length is odd; if just one is in S_j choose phase accordingly; if neither, either phase. A direct edge also respects c!=d. The interior multiset is independent of the phase (each label of S_j occurs equally often). Fix c, vary d among at least two labels distinct from c. Global multiplicities change, impossible.
* Same-parity endpoints (all path lengths even). Each interior path has an odd number of vertices, and there is no direct edge. Choose a label c∈L(a)∩L(b) outside some S_j if the union of the S_j has size 3; the endpoint lists, of size3, are then exactly that union. If their union has size2, instead choose any c∈L(a) outside that pair and d∈L(b) outside it; not necessarily equal. In the size3 case color both endpoints c; on each path whose pair contains c the phase forced by the equal endpoint colors is consistent (length even), and on P_j with c outside S_j both phases are permitted. In the size2 case color endpoints c,d and every phase on every path is permitted. Changing just one flexible path phase changes global multiplicities, since its interior length is odd. Contradiction. Union size>3 is already impossible since each endpoint list has size3.

Thus uniform count invariance is impossible for ANY bipartite theta, including K2,3, theta paths arbitrarily long, and an even cycle with one opposite-parity chord. This is a direct actual-list payment, strictly stronger than producing differences from chorded cycle moments.

## 4. Bipartite dumbbell: disjoint even cycles joined by a path

Let B consist of two vertex-disjoint induced even cycles connected by an induced path of length at least1 with no additional edges, exact degree lists. Call C the first cycle and let u be the first vertex outward from C along the path (possibly the attachment on second cycle).

The remaining graph R=B−C is connected, contains an even cycle and otherwise at most a pendant path. It is degree-choosable, with ordinary lists at least d_R, and at u an extra color above d_R because only its edge to C was lost. Every proper coloring of R extends C, after deleting u's color at its attachment a in C. Under a uniform-count lock, §1 says L(a) contains that color (otherwise residual list size3), and the count vector on C is half its original list-vector sum minus half u's color indicator. Therefore on EVERY proper R coloring,

    (1/2) indicator(color(u)) + sum_(v∈R−u) indicator(color(v))

is fixed. Modulo integer vectors, this forces u's color to be identical in all R colorings: a half-unit color indicator cannot be compensated by integer coefficients elsewhere. But u has a surplus of one list color over d_R, so at least two choices for its color occur in proper R colorings. Indeed remove any one candidate color at u; remaining lists still degree lists, and R is degree-choosable by Gallai's theorem (contains even-cycle block). If all proper colorings used one particular label at u, removing that label gives contradiction. Thus no uniform-count lock. Works at every bridge length, including one edge.

## 5. Figure-eight: two even cycles sharing just one vertex

Let B consist of two induced even cycles with only common vertex a and no extra edges; L(a) has size4, others size2. Omit the interiors of one cycle, a path P of odd order >=3. Every proper P coloring extends the other cycle C, since it removes at most two labels from L(a). Under constant global count, §1 gives exactly two colors removed at a: P's two endpoint colors DISTINCT and both in L(a). The count equation is now exactly the half-endpoint path invariant §2, which forces all lists on P to be the same pair. P has odd order, so alternating that pair has EQUAL endpoint colors, contradiction. Again all lengths.

## 6. Induced bicycle in every connected bipartite graph with >=2 cycles

A connected simple bipartite graph B with e(B)>=|B|+1 contains an induced theta, dumbbell or figure-eight as above.

Choose any induced cycle C. If a component K of B−C has neighbors in two distinct C vertices, choose a shortest path of length>=2 between distinct vertices of C with interiors in K, minimizing over all endpoint pairs. If length>=3 it has no chord and no additional edges from its interior to C, by shortest choice (any such interior contact creates a shorter path between distinct endpoints, or shortens the path to one fixed endpoint). Thus C plus the path induces a theta. If length2, its sole interior vertex u has >=2 neighbors on C. If exactly2, C+u is an induced theta. If at least3, take three cyclically consecutive C-neighbors a,b,c of u, use only the rim segment from a through b to c with no other C-neighbors of u, and add u. This is an induced theta with endpoints u,b. There is no closing chord ac: all neighbors of u lie in one bipartition part, so nonadjacent, and C is induced.

Otherwise each component of B−C attaches to exactly one vertex a of C. Some such component K together with its attachment contains another cycle, since if every K+a were a tree the only cycle of B would be C. Choose an induced cycle D there. If it contains a, C∪D induces a figure-eight. If not, use shortest a-to-D path in K+a. Its penultimate vertex has a D-neighbor; if it has >=2, D with that vertex yields induced theta by the preceding length2 argument. Otherwise the path is induced with no extra contacts to D (earlier vertices cannot have one by shortest length), and C∪path∪D induces a dumbbell (all K contacts to C go through a). This proves the assertion.

To pass the preceding invariance contradiction from an induced subgraph B' of one of these types to ANY connected bipartite B with >=2 cycles, take any lists of size >=d_B on B. Color B−B' greedily in decreasing distance to B' (one closer neighbor uncolored when each vertex is colored), leaving degree lists or larger on B'. Under fixed color multiplicities on B, every proper coloring of B' from residual lists has fixed multiplicities. Restrict those lists arbitrarily to size exactly d_B'; §§3–5 contradict. This does not assume degree-list assignments are uniform or list palettes bounded. Hence:

**Uniform-count rigidity theorem.** If a connected bipartite graph with degree lists has a constant color-count vector over all its proper list-colorings, it cannot have two independent cycles (e>=n+1). Trees may have no proper degree-list coloring; a single even cycle with attached trees can indeed exhibit count invariance, so do not claim all bipartite degree-list graphs pay.

## 7. Direct all-order Earth-Moon use

Take ANY partial-payment affine region A as in PARTIAL_PAYMENT_AFFINE_BOOTSTRAP, any profile p, and disjoint induced connected bipartite batch B with every vertex current degree<=11 in G−A. Suppose its aggregate w_u=sum_{v∈A∩N(u)}p_v has the SAME nonzero value for EVERY u∈B. If e(B)>=|B|+1, A∪B is reducible from every exterior 11-coloring.

Indeed lists on B before A colored have sizes>=d_B. In an uncolorable union, any proper B coloring leaves A uncolorable, so the partial-payment lock gives the SAME vector sum_u w_u indicator(color(u)). Uniform nonzero w then gives fixed ordinary multiplicities, contradicted by §6. No BK hypothesis. No need to maintain nonzero exterior profile, no terminal cancellation: **this is strict payment at the batch itself**.

In particular from the original degree11 root with profile 1, any induced connected bipartite subgraph of original low12 neighbors having two cycles pays directly, since all weights=1. More useful at arbitrary scale: uniform interfaces from larger free regions, uniform columns in multiple profile propagation, or a long same-weight frontier class. This is not a claim that such a batch occurs in every minimum counterexample, nor that all degree-list connected non-Gallai batches are bipartite. The central occurrence target remains finding uniform nonzero frontier bicyclic structure. No new graph orders searched.

## 8. Audit directions

Independent local list DFS and exact coefficient checks will be saved separately. The proof rests on exact even-cycle interpolation already verified in prior work, simple actual list arguments, and the induced bicycle lemma. The all-length results above are analytical, not inferred from bounded testing. Universal upper bound remains 12.
