# Global root charge excludes dense overlap obstructions at unavoidable low-charge roots

31 Dec 2026 ~17:33 UK. **Actual all-order unavoidability deduction** from vertex criticality and Euler, following the explicit algebraic obstruction in GLOBAL_FILTERED_SUM_OVERLAP_BARRIER.md. No BK assumption. Universal upper bound remains 12; the present theorem excludes a whole family of overlap obstructions at unavoidable original vertices, not the entire hypothetical counterexample.

## 1. Forced collective rainbow boundary for ANY independent deletion set

Take an arbitrary order-minimal edge-maximal biplanar graph G that is not 11-colourable; maximum degree and high-induced H are arbitrary. Write d(u)=d_G(u). For any nonempty independent set R of vertices (no assumption on size or degree), let

    t_R(u)=|N_G(u) intersect R|,
    B(R)={u outside R : t_R(u)>0 and d(u)>=t_R(u)+10}.

**Theorem 1. In EVERY proper eleven-colouring f of G-R, the set B(R) uses all eleven labels.** In particular |B(R)|>=11.

Proof. G-R is a proper induced subgraph of G, so eleven-colourable. Suppose a label c is absent from f(B(R)). Preserve f on B(R) and on all vertices outside R union N(R). Temporarily uncolour N(R)-B(R); give every vertex of R label c. This is proper so far since R is independent and no preserved neighbor uses c. Reinsert each uncoloured vertex u greedily in ANY order. All its t_R(u) neighbors in R share label c, and the remaining d(u)-t_R(u) neighbors forbid at most that many further labels. Since u is not in B(R), the total forbidden labels are <=d(u)-t_R(u)+1<=10. So a label is always available, giving a proper eleven-colouring of G, contradiction.

This is a direct necessary condition on the ORIGINAL critical graph for every independent set at arbitrary order, and uses actual full vertex criticality to obtain f. It generalizes the rainbow-neighborhood condition for a singleton degree11 root. It does not require individual exterior lists or an AT assumption.

## 2. Dense overlap groups force high-degree excess

Now let R be an arbitrary independent collection of r>=3 original degree11 roots, let U=intersection_{v in R}N(v) be their common neighborhood, and W=union_{v in R}N(v) minus U, with w=|W|. In particular R and U and W are disjoint. Every vertex of U has t_R(u)=r. By Theorem1, B(R) uses all labels and hence at least (11-w)_+ of its vertices are in U. Every one of these common vertices has

    d(u)>=r+10,     q_u:=max(d(u)-12,0)>=r-2.

Thus the overlap group necessarily consumes high degree. More importantly, this yields a charge at EACH of the original roots, not a count dependent on how many groups can be packed disjointly.

Define the original-vertex charge
    omega(v)=sum_{u in N(v)} q_u/d(u)
for every original degree11 root v. For u in B(R) intersect U,
    q_u/d(u)=q_u/(12+q_u) >= (r-2)/(r+10).
ALL members v of R are adjacent to all these vertices. Hence

    omega(v) >= (11-w)_+ * (r-2)/(r+10)          for every v in R.  (2)

This is valid in the actual minimum counterexample even if these overlap groups meet arbitrarily and all of the common vertices are shared between many groups. No injectivity or independent group packing is assumed.

## 3. Actual unavoidable low-charge original vertices

Let L be the set of original degree11 roots and Q=sum_u q_u. Euler for two planar layers gives |L|-Q=sum_v(12-d(v))=D>=24. On the other hand,

    sum_{v in L} omega(v)
       =sum_{u} q_u * |N(u) intersect L|/d(u) <= Q.

So at least |L|-Q=D>=24 original roots have omega<1 (more precisely at most floor(Q) have omega>=1). This is the desired universal ORIGINAL-vertex charge, not a weighted average of nonuniform deletion-colouring populations.

**Consequently each of these unavoidable roots v lies in NO independent overlap group R containing v for which**
    (11-|W|)_+*(|R|-2) >= |R|+10,   with |R|>=3.                   (3)

Otherwise (2) contradicts omega(v)<1. This excludes all such overlap groups at these roots simultaneously, even groups having an arbitrarily complicated overlap pattern with one another. For example r=4 requires w<=4, r=5 requires w<=6, r=6 requires w<=7; for these values any such group is forbidden through every omega<1 root. No claim that every low root has omega<1.

## 4. Application to the exact filtered-sum counterexample

The previously established biplanar algebraic barrier has r=5 independent degree11 roots and their neighborhoods D_i=U union T_i, where U has 8 vertices and T_i are the cyclic consecutive triples on W of size5. This exact overlap pattern, with no further root neighbors, cannot occur at any omega<1 root in a genuine 12-critical counterexample. Indeed Theorem1 requires at least SIX of the common eight U vertices to have degree>=15. Each of those six contributes at least 3/15=1/5 to omega(v) at EVERY root of the group, hence omega(v)>=6/5.

Let P be the set of ORIGINAL degree11 roots that belong to at least one such pattern, no matter how the patterns overlap. Then

    (6/5)|P| <= sum_{v in P} omega(v) <= Q,
    |L-P| >= |L|-(5/6)Q = D+Q/6 >=24.

Thus the explicit algebraic nonadditivity obstruction cannot be ubiquitous in the actual minimal counterexample: an unbounded collection of these obstructions is paid for by high excess, while at least D+Q/6 roots of any hypothetical obstruction avoid the pattern altogether. This is stronger than a disjoint-pattern packing statement.

Recall that the earlier explicit biplanar incidence graph was 2-colourable, with all U vertices of degree5. Theorem1 explains precisely why that bare degree-eleven-neighborhood arrangement cannot satisfy actual criticality without increasing the common-neighbor degree budget. No lower-bound candidate search or finite-order enumeration.

## 5. Remaining universal bridge, not yet established

This is a direct unavoidability step for an actual global algebraic obstruction: full criticality plus Euler force original degree11 roots free of the entire dense-overlap family (3), including the concrete filtered-sum failure. It does not prove that the filtered sum is additive on all collections of these roots; other types of nonadditivity may have much less common-neighbor overlap. Nor does it say that finding one root outside this barrier already gives an 11-colouring. Charging every possible cyclic/overlapping algebraic obstruction this way would require a new general statement about the support ideals or use of actual page geometry; one must not infer it from this one example. The next all-order target is to use the guaranteed omega<1 roots to force a valid global polynomial argument or an already-established repair, or pivot. No more finite classification of overlap patterns solely to extend the list of conditions. Bound unchanged.
