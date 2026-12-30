# Vacancy reachability components and layer-blocked edges

30 Dec 2026, 03:21 UTC. New all-order criticality-dependent geometry extending [KEMPE_MIXED_CUT_ROOT.md](KEMPE_MIXED_CUT_ROOT.md), but uses all proper one-vacancy states rather than a fixed coloring or fixed initial move component. No order assumption, no BK used. Does not yet resolve the connected reachable case.

## 1. Global movable edge graph

G hypothetical minimum-order non-11-colorable biplanar, edge-maximal at that order, so complete its two layer drawings to triangulations (added union edges already in G, potentially shared). Define edge uv of G **movable** if in some proper 11-coloring of G−u, the color on v occurs exactly once among N_G(u). Such a coloring exists for each vacancy by criticality. Shift vacancy u→v (give u the old color of v, uncolor v); proper. Since color of v was proper before, the color now on u occurs uniquely among N(v), so reverse move legal. Thus movable symmetric. We allow all colorings of each vacancy in this definition; connected components R of movable-edge graph are global position components (do not assert all actual state sequences connect without free recoloring at a vacancy).

Every vertex degree11 has ALL edges movable (root sees rainbow eleven), so no such vertex has edges to other components. Every vertex in every vacancy coloring sees all eleven labels (else fill). For v with degree d=11+e, at most 2e neighbors have repeated colors, in ANY vacancy coloring, because each repeated color class of size s consumes s−1≤e surplus and s≤2(s−1). Hence universally nonmovable neighbors, including all neighbors outside its movable component, number ≤2(d−11).

## 2. Layer face repair bounds

In a completed layer, all neighbors of v in that layer are cofacial after deleting v. Any selected three can be made a clique within that layer after deletion (draw triangle inside exposed face), and any two can be joined by edge. Existing edges assigned to other layer need not duplicate. By minimality any such augmented G−v remains 11-colorable.

All globally nonmovable neighbors must carry repeated colors in every proper G−v coloring. The number of repeated COLOR CLASSES at v is at most e=d−11. Therefore:
- If d(v)=12 (e=1), at most ONE nonmovable neighbor in either layer: two on one layer can be joined in that exposed face, forcing distinct repeated colors, impossible.
- If d(v)=13 (e=2), at most TWO nonmovable neighbors in either layer: three can be made triangle forcing three distinct repeated colors. 
- In general any set of blocked neighbors that can be made clique of size e+1 within the two exposed faces gives a contradiction; not necessarily all same layer. We only use elementary same-layer sizes two,three here.

These statements cover edges shared by layers too: siblings in ANY one layer suffice.

## 3. Cross-component edges must meet degree ≥14 if incident original low

Let R,S be different movable components, uv a cross edge in one completed layer T. Suppose d(u)≤12. It must in fact be 12 (d11 no cross). At u, uv is the UNIQUE cross edge on that layer. The two facial triangles incident uv have distinct third vertices w1,w2 (n≥4); uw_i are T edges. Both w_i must belong to R (else u another cross edge). Consequently v has three distinct cross neighbors u,w1,w2 on T, impossible at d(v)≤13 by layer bounds. Hence

    every edge between different movable components with a low (degree11/12) endpoint has OTHER endpoint of degree ≥14.

In particular every connected component of the original low-induced graph lies wholly in ONE movable component, not just original degree11 adjacency. Original degree13 vertices cannot meet a low vertex across different movable components. This is a genuine all-order geometric restriction using critical colorings; it does not hold from average degrees alone.

## 4. Four-high K4 (or clique high cut) implication

In critical G, removing a clique cannot disconnect G into two nonempty shores: color each proper shore plus clique with 11 and permute clique colors consistently; combine. If original high graph is a clique (e.g. exactly four mutually adjacent highs), the low-induced graph is connected. Thus ALL original lows lie in one movable component R. Any outside high v has all its low neighbors blocked, and at most |H_high|−1 high neighbors. Hence

    d(v)−(|H_high|−1) <= 2(d(v)−11),
    d(v) >= 23−|H_high|.

For exactly four highs any high outside R must have original degree >=19. In particular if all four have degree≤18, R=V(G), independently of graph order. This is not a coloring proof (global position reachability is weaker than a connected actual single-coloring-state graph), but it sharply separates very-high hubs from the low reachable region. More generally all degree13 high vertices adjacent to a low automatically lie in its R by §3.

## Next

Use universal blocked-neighbor layer capacity at high boundary to charge cross-component incidence to high excess and Euler defect; or exploit a single global movable component by tracking actual state-component size/count and singleton-color classes. The linked Kempe-path constraints apply in each vacancy state. No assertion that global reachability itself implies a repair.


## Clique exterior improves cross-degree and gives an actual list-critical region

Suppose original highs form a clique and R is movable component containing all connected lows. Set S=G−R, a clique of high vertices. For v∈R every neighbor in S is universally nonmovable, and they have distinct colors in EVERY coloring G−v because S clique. There are <=d_G(v)−11 repeated colors around vacancy v, so

    d_S(v) <= d_G(v)−11.

In particular original low12 vertices have at most ONE neighbor in S (not two), and low11 none. For a high in R, exterior high-clique contacts cost one actual excess unit per color, not half. If some v∈S sees a low12 in R on a page, both face-third neighbors are also R and the page has ≥3 cross contacts as before; on the R side the low boundary contact is unique even across both pages.

Fix an arbitrary assignment of distinct labels to S. For each v∈R use list L(v) excluding exactly the colors of its S-neighbors. Then G[R] is genuine vertex-list-critical for these FIXED lists: every deletion v∈R admits a coloring of G−v, permute its S clique labels to the fixed assignment, obtaining list coloring of R−v; coloring all R would extend G. At ordinary low vertices, |L(v)| exactly 11 (no S contact) or 10 (one S contact), and d_R(v)−|L(v)| equals original d_G(v)−11. Thus the movable component has an explicit almost-uniform critical list structure with at most one forbidden high color per ordinary vertex. This may be exploited by list-density / palette propagation, rather than merely noting low boundary is sparse. No claim such list-critical region is impossible.

## Actual state counts and symmetric flow (avoid aggregating arbitrary colorings)

Take any connected component of the true state graph: states are proper colorings with one vacancy, edges legal singleton-neighbor shifts. Unlike global position graph, these are actual moves without resetting exterior coloring. Let n_v count states in the component with vacancy v (zero outside its positions), and m_uv count state transitions along original edge uv, counted from either endpoint (bijective because moves reversible). Then

    m_uv=m_vu <= min(n_u,n_v),
    sum_{u~v} m_uv >= (22−d_G(v)) n_v.

For original degree11, every state allows every neighbor, so m_uv=n_v for every incident edge; n_u>=n_v, equal along low11–low11 edges. For degree12 exactly one color repeated twice, so sum m=10 n_v; each universally nonmovable neighbor contributes n_v to the blocked incidence budget 2n_v. These integer flow constraints hold within any true state component, not relying on all-coloring reset. They also hold if counting ALL proper vacancy colorings at each vertex. Moves preserve the entire 12-color class size multiset (vacancy interpreted as distinguished singleton 12th color); any other singleton color vertex must be adjacent every reachable vacancy, since singleton classes are a clique in a critical graph. This offers a separate constraint on real state components when choosing an extremal starting coloring. Not yet a contradiction for a single reachable component.


## Global movable-component contraction charge

Let components of the global movable graph be R_i. Every cross edge has at least one original high endpoint, and if an endpoint is ordinary low the other is degree>=14 (q>=2). Charge each high–high cross edge half to each end, and each low–high cross edge fully to its high end. Degree13 highs (q=1) touch only other highs across components and have <=2(q+1)=4 blocked neighbors, so charge<=2q. For higher highs full charge<=2(q+1)<=3q. Hence total actual cross edges <=3Q, where Q=sum original high excess.

Independently in each completed triangulation contract all induced page components of all R_i. Write F=sum_[all components in both pages](3(|C|−1)−e(C)). Each nontrivial component of size>=3 contributes >=3, others nonnegative. If r_11 distinct movable components contain at least one original degree11 vertex, each such component has in EACH page an induced connected piece with >=4 vertices (that root and all its page neighbors, all edges movable). Hence F>=6r_11. Euler contraction identity (Agent4 GLOBAL_CLOSURE_PACKING) is S=F+D' for completed pages, where S duplicate cross-edge losses and D'>=0, provided each quotient has >=3 vertices. When r_11>=3 this condition automatic. S at most total cross contact occurrences across both pages, <=3Q+b where b number of shared completed edges. Thus

    6 r_11 <= 3Q+b   when r_11>=3.

For r_11<3 the conclusion is already constant-small. In original edge-disjoint triangulation case, at most max(2,floor(Q/2)) distinct global movable components contain roots. With |L|=24+Q+2b, many original low sources necessarily share these components. This is an all-order occurrence theorem about critical movable positions, not about free deletion regions and not about a true single-coloring-state component. Need bridge shared movable component to an actual repair; don't confuse this with guaranteed one sequence of legal moves.


## Tight high-clique exterior and multiterminal Kempe network

Assume original highs form clique, all lows in one global movable component R, exterior S=G−R is a high clique of t>=1 vertices. Every v∈S has all R neighbors universally blocked. In any proper coloring G−v, the t−1 other S neighbors have distinct labels; any color appearing on a R-neighbor of v must occur at least twice among its total neighbors. At most t−1 singleton colors. Thus sharper (use actual size t rather than original number highs)

    d_G(v) >= 2(12−t)+(t−1)=23−t.

If equality for every v∈S, fix any proper coloring of G−h for h∈S. Exactly t−1 singleton neighbor colors at h are on S−h, all others occurring EXACTLY twice on R neighbors. Let C be the t−1 colors on S−h, and P=remaining 12−t colors. Shift vacancy among the S clique by exchanging its vertex with any singleton high (legal because color unique at h); this leaves R coloring fixed and C unchanged as a set. The same equality at every v∈S implies that in this ONE R coloring, every S vertex has two R neighbors of each color of P and no R neighbor of any color of C.

In the special case all original highs are in S (R all original lows), their R-neighbor sets are pairwise disjoint (earlier low12 has at most one S neighbor), all these R-neighbors original degree12. For each i∈P and j∈C, let s_j be the S singleton of color j. Consider the i-j Kempe component of s_j in G−h. It must contain BOTH i-colored neighbors of h: swap component. If neither then color j disappears at h, contradict noncolorability; if one, h gains a singleton on a blocked R neighbor, impossible; hence both. Now the same swap changes C by replacing j with i, while S−h stays rainbow, and all R neighbors of EVERY S vertex must again avoid the new C and use every new complement color twice (shift vacancy within S as above). Therefore the component contains ALL 2t i-colored R-neighbors of S (they must change to j). Thus each of the (12−t)(t−1) different i-j components contains 2t distinct R terminals and the singleton high s_j. Their edge sets pairwise disjoint because unordered color pairs distinct. This is a genuine global multiterminal Kempe connectivity requirement across different high-neighborhood clusters, not just 55 pair paths from one degree11 vacancy. With arbitrary R highs, shared terminals can reduce counts; the color-switch condition at S neighborhoods still holds.

No contradiction yet (long paths and many ordinary vertices can pay connectivity). The tight degree requirement d=23−t is essential to exact double palettes; above threshold only weaker repeated-color inequalities. For four highs t≤4, any exterior S vertex needs degree≥23−t≥19, and equality demands this simultaneous network. Use as possible high-boundary geometric/degree charge.


## Conditional extension: outside highs in four-high K4 must be very large

Assume BK9 as in original repo. Original high graph exactly K4, R the global movable component containing all lows, S its exterior high clique of size t>=1. As proved, each ordinary low adjacent to S meets AT MOST ONE vertex of S. Fix h∈S.

If t>=2, for each s∈S−h choose a distinct ordinary-low neighbor u_s of h; they exist since d(h)>=23−t and only three original high neighbors. Each u_s nonadjacent to every other S vertex because its only S contact h. In G−h take the three remaining high vertices as singleton initial color classes, put each chosen u_s into its corresponding s class (one per class, independent), then extend successively to three maximal independent sets, preserving the other seeded classes. All remaining ordinary vertices lose >=3 neighbors, Δ≤9, no K9; BK9 colors rest with8. Thus proper 11-coloring G−h with each s∈S−h sharing a color with one R neighbor of h. ALL R neighbor colors of h repeated because they are universally blocked, and now all its S-neighbor colors repeated too. Consequently d(h)>=22. If t=1 this holds without conditional coloring since all h neighbors in R blocked.

More generally t>=2, let U⊆N_low(h) be any induced (t−1)-colorable subset with a partition into t−1 nonempty independent groups. Assign each group to a distinct s∈S−h in the 3-set construction (groups independent from their high s; remaining high classes seeded singly). Then those t−1 colors each occur among N(h) at least group size+1, and all other 12−t colors occur ≥2 times. Thus

    d(h) >= |U|+23−t, i.e. |U| <= d(h)−23+t.                 (B)

This imposes a high-neighborhood chromatic capacity on ANY h outside low movable core. Since N_low(h) has d(h)−3 vertices, induced maxdegree≤11 (each original low loses h), no K9; conditional BK at max11 gives a 10-coloring (if Δ≤8 Brooks <=9 etc). Taking the t−1 largest color classes yields |U|≥ceil((t−1)(d(h)−3)/10), and enough distinct nonempty groups by splitting if necessary. Therefore (B) excludes small outside degrees further:
- t=2: d>=23 (d22 gives at least2 vertices but RHS1);
- t=3: d>=25 (d24 gives ceil(2·21/10)=5 but RHS4);
- t=4: d>=26 (d25 gives ceil(3·22/10)=7 but RHS6).

For t=1 d>=22. Thus if original four highs all degrees≤21 the global movable graph necessarily connected; if several outside they must be even larger. This is stronger than earlier d>=19 since actual BK-enabled colorings force every outside-high color repeated. It does NOT settle the connected movable case. The group capacity (B), not only these integer thresholds, is the useful general target when one can find a large low-neighborhood induced (t−1)-colorable subset or exploit mixed-page link geometry.


## Dual star repair of a blocked low12–high incidence

Let v original degree12 and h a universally nonmovable neighbor (e.g. h outside v's global movable component). In every G−v 11-coloring the one duplicated color at v is precisely h's color, so exactly one other neighbor r shares h's color; r necessarily nonadjacent h. In a layer containing vh, after deleting v add a noncrossing star from h to all other v-neighbors of that layer (omit existing edges); all these vertices cofacial at deleted star. This augmented smaller graph is 11-colorable. Its coloring still has duplicate h color at v, but the duplicate partner r cannot belong to that layer link (now all such neighbors adjacent h). Hence the OPPOSITE page must contain some r neighbor of v nonadjacent h. In particular if vh lies in BOTH completed layers, do both stars and get contradiction. No blocked edge incident to a degree12 vertex can be a shared completed edge.

In high clique exterior S case, every ordinary low12 boundary v has unique S neighbor h. The required opposite-page non-h neighbor r is in RN(h), and in the augmented proper coloring its color equals h's. This is a genuine two-page escape incidence for every such boundary vertex, independent of R size. More generally if one can delete/restore a free closure minus v, connected in each page, and add stars h–r to cover all possible opposite-page partners while the closure is deleted, the same argument would make vh movable. Need choose closure with such exposed faces; merely having mixed two-edge paths h–v–r does not imply cofacial in both pages. No universal repair asserted.
