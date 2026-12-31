# Global singleton-component capacity and exact wrap-drop degree budget

31 December 2026, ~19:40 UK. Direct all-order unavoidability attack, continuing GLOBAL_EDGE_TRANSFER_COLOUR_RING.md and GLOBAL_LOW_CHARGE_OVERLAP_UNAVOIDABILITY.md. Arbitrary vertex-minimal edge-maximal biplanar non-eleven-colourable G, arbitrary high-induced H and maximum degree. No BK assumption. **Upper bound remains 12.**

## 1. All-order obligation for this run
Can the original high-degree excess universally pay for the obstructions to moving actual singleton vacancies and to comparing the ordinary deletion polynomials, so that Euler forces an already-established extension at an original degree11 vertex? The point is not to invent a new sufficient local criterion. Here we derive two exact necessary capacities, one for actual colour states and one for the simultaneous highest homogeneous polynomial of a deletion. They apply to arbitrarily many vertices and arbitrary overlaps, but they do not yet pay for every obstruction. In particular the flat-wrap and isolated-root cases remain untouched; no universal contradiction is asserted.

## 2. Every nonclique original-low neighbourhood component has at most one singleton, in EVERY actual deletion colouring

Let L be the original degree11 vertices and v ANY vertex. Fix ANY proper eleven-colouring of G-v. The multiset on N(v) uses all eleven labels. Write delta=d(v)-11, so at most 2 delta members of N(v) have labels occurring more than once there (call these repeated vertices). All others are singleton vertices.

An adjacent transposition of labels of low neighbors a,b in G[N(v) intersect L] is possible whenever at least one of the two labels is singleton at v. Move the vacancy v -> the singleton endpoint -> the other endpoint -> v. The latter two moves are legal since the current vacancy is original degree11 and its eleven neighbors are rainbow in every proper deletion colouring. The effect is exactly the transposition, leaving every other vertex unchanged; in particular the multiset on N(v) is preserved. Thus singleton labels act as freely movable tokens in each connected component C of G[N(v) intersect L].

**Theorem. If C is not a clique, C contains at most ONE singleton vertex in every proper eleven-colouring of G-v.**

Proof. Suppose two or more singleton labels are in C. By successive adjacent transpositions moving a singleton past a nonsingleton, their set of positions can be moved to any equally sized subset of the connected graph C. For completeness this is the elementary connectivity of the fixed-cardinality token-position graph of a connected graph: use a spanning tree, and induct by matching a leaf's desired occupancy (bring a nearest required token or vacancy to the leaf by consecutive swaps on the path) and then fixing the leaf. Swaps of singleton tokens themselves are also legal. Since a connected nonclique contains an induced three-vertex path a-b-c, we may arrange two singleton labels on that path. Its three colors are distinct, and at most one is nonsingleton. Now every permutation on this path is legal: adjacent transpositions generate the symmetric group, and every adjacent pair includes at least one singleton token. Consequently every vertex outside the three-path (other than the omitted v) touching it avoids all three labels in this fixed exterior coloring, since otherwise a permutation would put its color on its adjacent vertex. Place the two singleton labels on the nonadjacent endpoints a,c and recolor a to the label of c. This is proper on G-v by exterior palette avoidance and the nonedge ac; the old singleton label at a is now absent from N(v). It can be assigned to v, contradiction.

Moreover EVERY low neighbor u of v is a singleton in some proper G-v colouring: color G-u by vertex minimality, then perform the vacancy move from u to v, legal because d(u)=11. Hence every nonclique component has a state with exactly one singleton (though we cannot choose such a state independently for each component).

### Exact original-high charge bound at arbitrary order

For any fixed proper G-v colouring, each nonclique component C consumes at least |C|-1 repeated vertices. It has |C|>=3. Distinct components are disjoint. Consequently, simultaneously over ALL such components,

    sum_C (|C|-1) <= 2 delta,
    number of nonclique components <= delta,
    sum_C |C| <= 3 delta.

If delta<=1 there are no nonclique components: adjacent low neighbors always have different labels and at least one singleton label (at most one repeated label globally), so all permutations within C are legal. Duplicate labels could be made adjacent; otherwise a nonedge's endpoints can be recolored equal by the same outside-palette avoidance argument. This recovers the degree12 clique ownership theorem as well as the degree11 case. For a high v, q_v=d(v)-12>=1 and 3 delta=3(q_v+1)<=6 q_v.

With B = the set of directed ORIGINAL incidences (u,v), u in L adjacent v, where u belongs to a nonclique component of G[N(v) intersect L], we therefore have the genuine global inequality

    |B| <= 6 sum_{v high} q_v = 6 Q.

No disjointness among neighborhoods or coloring choices is assumed: the number charged at each v is a fixed graph quantity, bounded in any one actual deletion colouring at v. Since |L|-Q>=24 by Euler, at least 24 original low roots have <=5 such bad incidences (indeed at least |L|-Q do); each has at least six neighbors where its low-neighbor component is a clique. This is a universal restriction on the original critical graph, not merely a list repair. It does NOT imply a repair: if original low roots are isolated in G[L], every incidence has clique ownership trivially. In particular this charge cannot by itself close the all-size gap.

### Exact orthogonal supports (not incompatible separate local states)

For distinct u,w in the SAME nonclique component, the previous ordinary edge-transfer factor L_{v,u} is nonzero on a proper G-v assignment iff u is singleton at v, even for arbitrary delta. Thus in the ordinary colour ring:

    F_v L_{v,u} L_{v,w}=0.

Each of F_v L_{v,u} and F_v L_{v,w} is nonzero because the original degree11 edges are essential. This is a set of actual pairwise-disjoint nonempty supports on one deletion polynomial; multiplication identities hold for all proper and improper assignments. The shared highest homogeneous part H_v is accordingly killed by every product e_delta(N(v)-u)e_delta(N(v)-w) in the truncated algebra. One cannot infer that either factor individually kills H_v, nor treat the disjoint supports as compatible simultaneous colorings.

## 3. EXACT truncated algebra for any set of wrap-drop edges at a degree12 intermediary

Use notation M_v, M_e, H_v from GLOBAL_EDGE_TRANSFER_COLOUR_RING.md. Fix any degree12 vertex v. Let T be ANY subset of its original neighbors such that M_{vu}>M_v for each u in T (the edge can be nonessential; u need not be low). Write t=|T|>=2 and s=12-t. Let N=N(v).

The preceding transfer theorem implies
    H_v e_1(N-u)=0, and H_v e_j(N)=0 (j=2,...,12),
for every u in T, in the truncated algebra with x_i^11=0. By the elementary-symmetric recursion these imply H_v e_j(N-u)=0 for EVERY j=1,...,11. Subtract the linear equations for two omitted vertices: H_v(x_u-x_w)=0 for all u,w in T. All these are annihilator conditions on the SAME H_v.

Let A=C[x_i:i in N]/(x_i^11), top degree 120. In the quotient A/I by the ideal of these equations, identify all T variables with one variable y and write the other s variables z_1,...,z_s. For every omitted u, the N-u variables are the same multiset with m=t-1=11-s copies of y plus the s z_i. Exactly the remaining equations are the coefficient identities

    (X-y)^m product_{i=1}^s (X-z_i) = X^11.

**The quotient A/I has top nonzero graded degree exactly s(s+1)/2.**

Proof: taking the (m-1)st formal X derivative and evaluating at X=y yields y^(s+1)=0 (nonzero scalar coefficient in characteristic zero). Conversely modulo this relation the remainder of X^11 on division by (X-y)^m is zero: the Taylor coefficients of orders j<m contain y^(11-j), hence y^(s+1). The z variables therefore form the ordered splitting algebra of the monic, homogeneous-in-graded-coefficients degree-s quotient of X^11 by (X-y)^m, over R=C[y]/(y^(s+1)). This description imposes precisely the coefficient identities, with no additional constraints: substitutions X=z_i give z_i^11=0, and y^11=0 already since s+1<=11. A monic splitting algebra is a free module over R with basis
    product_{i=1}^s z_i^{a_i}, 0<=a_i<=s-i:
adjoin one root of the monic degree-s polynomial, divide by its monic linear factor, then adjoin a root of the remaining monic polynomial of degree s-1, and repeat. The monic division algorithm proves freeness even over the nilpotent base. All relations are homogeneous for deg y=deg z_i=1. The top degree is s+sum_{i=1}^s(s-i)=s(s+1)/2, attained by the basis element with maximal exponents times y^s. This also covers s=0.

The top-trace pairing on A is nondegenerate, pairing complementary degree components to degree120. Any nonzero degree-r homogeneous element annihilating I must pair nontrivially against some element of (A/I) of degree120-r. Thus every nonzero such element has degree at least

    D(t)=120-(12-t)(13-t)/2.

The bound is exact as an annihilator degree (the dual of the top quotient component exists), not an estimate from a single staircase. Extending to exterior variables by coefficient slices, EVERY nonzero monomial of H_v has degree at least D(t) on N(v). For t=1 the single omitted-neighborhood staircase instead gives degree55; for t=2,...,12 the exact simultaneous lower bounds are:

    t       2  3  4  5  6  7   8   9  10  11  12
    D(t)   65 75 84 92 99 105 110 114 117 119 120

No graph enumeration occurs; the formula is exact and uniform in the number and degree of all exterior vertices.

## 4. Actual geometry and original degree budget restrict simultaneous drops

Let l=|N(v) intersect L|, Q_N=sum_{w in N(v)} max(d(w)-12,0). Every monomial of F_v, hence H_v, assigns each original edge to one of its endpoints then possibly reduces exponents modulo11. The maximum degree possible on N(v) cannot exceed the number of edges of G-v incident to that neighborhood. Consequently

    D(t) <= sum_{w in N(v)}(d(w)-1)-e(G[N(v)])
         = 132-l+Q_N-e(G[N(v)]).                       (*)

In any two completed plane triangulations the union of the two cyclic links of v spans N(v) and has minimum degree at least2, so e(G[N(v)])>=12.

If ALL twelve incident edges drop then t=12 and D(t)=120, giving the actual original charge

    Q_N >= l.

In particular a degree12 vertex having even ONE original degree11 neighbor but no high neighbors must have at least one incident edge flat at its own level (M_e=M_v). This is an all-order necessary wrap transition, independent of distant high vertices.

If ALL incident edges drop and every neighbor has degree12, equality holds in (*), so the neighborhood graph is precisely 2-regular and consists of the union of the two page-link cycles. These cycles are either identical or vertex-disjoint. Identical is impossible: the shared spoke v-u can be flipped in one completed page to the absent edge between u's two cyclic link neighbors while retaining the spoke on the other page, contradicting maximality. Thus the links are disjoint cycles of total length12. The N-exponents in every top monomial are all exactly10. To realize this profile, every G-v edge incident to N must contribute to an N variable; each rim vertex has nine exterior neighbors and two cycle neighbors, so the coefficient at this profile is the product of the all-ones coefficients of the two cycle polynomials times +/- F_{G-N[v]}. No internal wraps possible (degree at N in G-v is11, exponent10). The all-ones coefficient of a length-r cycle is 1+(-1)^r up to sign. Therefore both cycles must be EVEN. The full strict-drop vertex in a degree12-only neighborhood is forced to have precisely two disjoint even rims (4+8 or 6+6). This is a necessary structural conclusion, not an assertion that the double rim is reducible: two rainbow-locked rim palettes sharing exactly one color can block a fixed exterior coloring.

If T consists of original degree11 neighbors with strict M_u>M_v, T is independent by the previous transfer theorem. The two cyclic links give at least 2t distinct neighborhood edges incident to T. Also every T occurrence on a page requires a non-T occurrence there, so t<=2(12-t), hence t<=8. Combining (*) with l>=t gives, for t=8,

    110 <= 132-8+Q_N-16,  hence Q_N>=2.

Thus maximum possible independent low-drop traffic at a degree12 intermediary needs positive high excess nearby. This is stronger than independence alone, but not a global bound charging every low root to high excess.

## 5. Result of the all-order bridge attempt

The true universal deductions are: every nonclique low-neighborhood component consumes repeated-label capacity in EVERY deletion coloring (and singleton branches in it have pairwise orthogonal ordinary polynomial supports); at least 24 original degree11 roots have at least six clique-owned neighbor incidences. The simultaneous drop ideal at degree12 sites has an exact high-degree cost D(t), yielding real original-degree charges and a forced even double-rim structure in the fully strict degree12 case.

These do not finish the all-size proof. The singleton-component bound cannot rule out isolated degree11 roots, and the wrap budget cannot exclude an entirely flat wrap-level partition. It would be invalid to count all low roots as incident to strict-drop edges, or to pretend the neighborhood costs at different vertices accrue to one polynomial without a new identity. Therefore do not spend further runs enumerating local t-values or rim cases. The all-order target must move to coupling DIFFERENT low components/flat-level roots via a common global object, or a different contradiction that covers precisely those cases. No lower-bound search, finite-order enumeration, or conditional repair catalog expansion. 
