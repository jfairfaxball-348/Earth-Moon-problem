# Ten independent palettes plus one forest: forced all-colouring frozen cliques

2 January 2027, 02:25 UK cycle. **Universal bound remains 12.** Pivot from residual-excess inequalities (which still allow E>0) to the exact criticality/colour rigidity of a different global harmonic partition. For arbitrary globally order-minimal edge-maximal biplanar counterexample G, arbitrary high graph H, prove unavoidable structure in EVERY proper coloring of one common actual outside graph. No BK, no graph-order enumeration, no assumed local repair. Use ordinary biplanar no-K9, and label any optional no-low-K8 consequence separately.

Background: the published Hendrey–Wood defective-colouring theorem (https://arxiv.org/abs/1806.07040, Theorem 2) gives defect-one 9-colourability for mad<12, which alone does not solve the problem (selecting a bipartite transversal of its monochromatic pairs is not automatic). The stronger structural direction below is from the repository's prior harmonic potential, not an attribution to that theorem.

## 1. Exact quotas: ten independent sets and one forest

Take positive harmonic weights c_v such that L(v)=sum_{u~v} c_u/(c_u+c_v)<6, from CANONICAL_WEIGHT_SOURCES (hereditary e(U)<6|U|). Put w_uv=c_uc_v/(c_u+c_v).
Choose a partition F,I_1,...,I_10 minimizing
    Phi = sum of internal edge weights - sum_v quota(part(v))*c_v,
with quota(F)=1 and quota(I_i)=1/2. Then tie minimize e(G[F]) (unweighted). Quotas sum6. For every vertex the own normalized deficit quota-L_own is at least all other deficits, and strictly positive since their sum 6-L(v)>0. By summing normalized internal loads on a subset U of a part, e(U)<quota*|U|. Thus F induces a forest and every I_i is independent. Let R=V-F, a 10-colourable actual induced graph. Phi and the tie objective are independent of the proper 10-colouring of R as long as F is fixed.

In F every vertex has at most ONE neighbour of equal or greater weight (two contribute >=1 to L_F<1). Each nonsingleton tree has a unique maximum-weight root or a unique maximum tied edge: orient every strict edge towards the heavier endpoint and a tie edge in both directions. Each outdegree<=1, so at most one tie edge; with no tie there is exactly one sink, and with a tie all paths end at its two-cycle. Choose either tied endpoint as the tree root; each nonroot vertex has a parent of weight >= its own. Isolated vertices are roots. Thus for every nonroot v, L_F(v)>=1/2.

If a nonroot v misses any singleton palette, moving v there changes Phi by c_v(1/2-L_F(v))<=0 and strictly decreases e(F) in case of equality, contradiction. Therefore

    **Every nonroot v sees ALL TEN labels in EVERY proper 10-colouring of R.**

In particular d_R(v)>=10, d_G(v)>=10+d_F(v). Every original degree11 nonroot is a leaf, and every original degree12 nonroot has tree-degree<=2. Branching nonroots consume original high excess q: d_F(v)-2<=q(v) for high v. Summing within each tree with chosen root r gives
    #original degree11 nonroots <= sum_{high nonroots} q + d_F(r).
There must be at least one forest edge in any hypothetical G, else F and the ten I give 11 colours.

Define T={nonroot v in F: d_R(v)=10}. Each T vertex is rainbow in ALL proper 10-colourings of the SAME R. T includes every degree11 nonroot, and every degree12 nonroot of tree-degree2, as well as some possible high vertices.

## 2. Simultaneous ownership obstruction

Fix ANY proper 10-colouring of R. If w in R touches v in T, w is v's sole neighbour in w's label. If w misses any other label, recolour w into it (proper 10-colouring of R, same Phi and tie); v then misses old label, contradiction to Section1. Thus every owner w of T sees **all nine other labels in EVERY proper 10-colouring** of R.

Moreover fix one palette I containing w, and ANY nonempty independent X subset N_F(w) intersect T. Since every v in T has exactly one neighbour in I, swap X into I and w into F. This is a feasible partition (may violate the forest property afterwards, but Phi is minimized over ALL partitions, so the inequality remains valid). Each v's single move cost is w_vw+c_v(1/2-L_F(v)), w's single move cost c_w(L_F(w)-1/2), and subtract twice the cross-edge weights because the X-w edges stay cross. Hence
    **L_{F-X}(w) >= 1/2 + sum_{v in X}(c_v/c_w)(L_F(v)-1/2) >= 1/2.**
Thus each owner has at least TWO F neighbours, and its full F-neighbour set cannot be an independent subset of T.

Let P be the degree11 nonroot leaves. They form an independent set (two adjacent tree leaves occur only in a two-vertex component, one of which is root). Every w touching P therefore has at least one F neighbour outside P, by the simultaneous inequality with X=N(w) intersect P. Because d_R(w)>=9,
    d_P(w) <= d_F(w)-1 <= d_G(w)-10.
In particular degree11 owners can serve at most ONE P leaf, degree12 owners at most TWO, high owners at most q(w)+2. All 10 exterior contacts per P leaf are distinct. The single global budget is
    **10|P| <= sum_{w in N_R(P)} (d_G(w)-10).**
This is not the sum of incompatible local recolorings: all incidences are in one common F and R. It may be paid by numerous degree12 vertices, so does not yet contradict |L|=Q+24+2shared.

## 3. Exact clique structure of residual tight universally frozen vertices

Define B={w in R: d_R(w)=9 and in EVERY proper 10-colouring of R, its nine neighbours use all nine other labels}. It includes every degree11 R owner of T (at least two F neighbours and nine distinct outside colours give exactly d_R=9), and any degree12 owner with three F contacts. This is an intrinsic set in R, not relative to one coloring.

If u is adjacent in R to w in B, then u must see all nine labels other than its own in EVERY proper 10-colouring: if not, recolour u alone to a missing label. It is different from w's label since adjacent to w. Then w loses the old label of u, violating its rainbow property. So u has d_R>=9, and if d_R=9, u itself belongs to B. Consequently every edge leaving B ends in D={u in R:d_R(u)>=10}.

**Every connected component C of R[B] is a clique, with identical residual lists in every outside colouring.** Proof: fix any proper 10-colouring of R-C (which exists by restriction). To show the needed claim for outside colourings that extend, it suffices to fix one actual proper 10-colouring of R and restrict it. In that colouring every v in C sees nine distinct neighbour labels, hence the list L_v of colours not used by its outside neighbours has exactly d_C(v)+1 colours. Every proper partial list-colouring of any subset of C extends, by greedy completion: after fixed vertices are removed, remaining lists still have at least remaining degree+1. In EVERY extension, all internal neighbours of v receive distinct colours in L_v (otherwise v fails rainbow with the fixed external labels). For an edge uv in C precolour u with any label in L_u and finish greedily. It follows L_u subset L_v. Symmetrically L_v subset L_u. Thus C connected implies all its lists are one identical set J. If some vertex has two mutually nonadjacent neighbours, give them both any colour in J and finish greedily, contradicting rainbow. Every vertex has clique neighbourhood, so connected C is complete. Its common list has |C| colours, complementary to the identical outside palette at all vertices of C. All permutations of J on C are available with the fixed outside colouring.

By biplanar no-K9, |C|<=8. Each v in C has exactly 10-|C| edges to D. The bipartite graph of these contacts has each of the two pages bipartite planar; for |B|+|D|>=3,
    sum_C |C|(10-|C|) = e(B,D) <= 4(|B|+|D|)-8,
    **sum_C |C|(6-|C|) <= 4|D|-8.**
Small frozen cliques thus need common slack-degree boundary support. Large cliques need separate treatment, and D may contain original low vertices.

## 4. Strong synchronization: every tight forest nonroot sees entire frozen cliques

For any v in T and any component C of B, either v is complete or anticomplete to C. Otherwise fix actual proper colouring of R, and interchange two labels in C between a touched vertex and an untouched vertex; by Section3 this preserves the whole outside colouring and 10-colours R. Since v's ten exterior neighbours were exactly rainbow, replacing a touched colour by an untouched colour makes a repeat of the latter elsewhere in N_R(v): the untouched vertex was not v's unique neighbour of that colour. Contradiction.

Consequences for ALL T together: each of its neighbour families in B consists of entire clique blocks, not arbitrary isolated contacts. Any C touching T has size<=7 because C union {v} is a clique and noK9; if v and C consist of original lows then the repository no-low-K8 strengthens to size<=6 (conditional on that repo proof, not needed for <=7). If C contains a degree11 original vertex, C is complete to at most ONE P leaf by Section2. If ALL C vertices are degree12 lows, each can own at most two P leaves, so C has at most two. In general its P-leaf capacity is at most min_{w in C}(d_G(w)-10). Each v in P receives B contacts in these full blocks and its remaining contacts in D. This is a simultaneous all-order structural restriction on the one actual R, not a collection of root-dependent witness states.

## 5. Remaining universal obligation

The key new feature is full synchronization of all tight forest leaf colour obstructions: the ten independent palettes may be ANY proper 10-colouring of R, and all actual frozen d_R=9 regions are disjoint cliques with identical lists, complete/anticomplete to every T, with a single owner budget. Need use original two triangulations, Euler surplus L−Q>=24, and the complete-block incidence to contradict an arbitrary counterexample, or find a different global argument. The bound does not imply P nonempty; all forest edges may initially involve original d12 or high vertices, and D includes residual-degree10+ vertices that need not be originally high. Do NOT assume B covers R or that its clique contacts saturate all ten colours. No proof of 11 yet, no bounded-order search.
