# Arbitrary partial region plus root deletion: simultaneous exact-class invariant obstruction

30 Dec 2026. **General all-order extension of HIGH_FREE_WHEEL_ROOT_SUBSIDY beyond fixed wheels.** Conditional BK9 for the seeded exterior coloring, no-low-K8 only for clique trim bound. Actual partial-payment profiles are from PARTIAL_PAYMENT_AFFINE_BOOTSTRAP. Does not assume full payment at all positions, fixed graph order, or a wheel palette. This directly addresses the remaining unavoidability of a suitable region.

## 1. Arbitrary root-anticomplete deletion region subsidizes one high

In a hypothetical minimum graph G with four original highs K4, let D be any nonempty induced actual partial-payment region containing NO original highs. Assume D is anticomplete to all original degree11 roots outside D (e.g. a stationary free closure; membership size/order unrestricted). Some original roots may be inside D. For each high h let T_h be its original degree11 neighbors UNIQUE to h that lie outside D. Define a'_h to count all its neighbors outside D other than T_h and the other three highs. (These are original degree12 or repeated-high roots.) Let b'_h count shared edges from h to these nonhigh ordinary separators.

In each layer link of h, both other highs and vertices in D are **strong separators**: they cannot be consecutive to a T_h position, because T_h roots avoid other highs and D. By exactly the cyclic run proof of HIGH_FREE_WHEEL_ROOT_SUBSIDY §6, #T_h components<=a'_h+b'_h, except all-T/all-strong links with a'_h=0 and T_h connected. Let T⊆T_h be trimmed to leave all its induced components with no whole-block partition, deleting L original roots (counts relative to T_h). Then after deleting D∪T,

    d_(G−D−T)(h) = 3+a'_h+L.

Thus a'_h+b'_h<=1 suffices to lower h to current<=10 (trim at most6). More generally L<=8−a'_h lowers h to<=11; L<=9−a'_h lowers to<=12. This uses h's contacts into D of ANY type (unique-root neighbors inside D simply no longer in T_h), not just wheel rims. If D large and consumes enough actual surplus separators, a'_h+b'_h becomes small. There is no cap on h degree.

## 2. Preserve root common-label payment WHILE testing any desired exterior class

Let H=G−D−T, h lowered to current<=12, remaining other three original highs G[K3] seed three distinct colors. For every D-boundary vertex u write w_u(p)=sum_(v∈D adjacent u)p_v, s(p)=sum_D p. T anticomplete D, so these are exactly the original D boundary weights restricted to H (no loss at T). Let W be all ordinary support of profiles in H, where 'ordinary' includes h (lowered) but excludes seeded three highs.

**Exact restricted class theorem.** Choose ANY of the three high seeds j. For ANY independent I⊆W with no adjacency to high j, there exists proper 11-coloring of H (and simultaneously T) whose color class of j intersects W exactly in I and includes j as its only remaining original-high seed. We explicitly require any vertex h in W not in I because h adjacent every seed. Moreover choose the common absent reserved color for T at a DIFFERENT seed z (one of other two highs).

Proof: extend seeded z to maximal independent set excluding all ordinary neighbors of T (to reserve a common label), and all later specified seeds including I and remaining highs. Next extend j seeded with j∪I, excluding W−I and other still-reserved high seeds. Extend third singleton seed maximally. Every original low surviving ordinary vertex u misses at most one required maximal-neighbor loss per *distinct boundary exclusion*: exclusion from z class if T-neighbor, from j class if D-boundary support. If both exclusions apply, it has at least two deleted neighbors, one in D one in T. Thus it begins degree<=12−k_D−k_T, loses at least 3−[T-neighbor]−[D-support] neighbors (or more if actual seed adjacency). Final degree<=9. Lowered h sees all three seed highs so degree<=9 irrespective of exclusions. Remaining original graph induced biplanar, no K9; BK9 gives 8 colors. Common z color absent from entire T outside neighborhood: all T roots unique-h avoid z seed, all ordinary neighbors deliberately excluded. T components degree-list color via no whole-block partition, and anticomplete D. Exact class of j has the prescribed intersection I by construction. If the j class is extended second, the third high seed is preserved; if z first has any ordinary support not in I that's harmless.

Note important flexibility: unlike fixing one reserved label permanently, ANY desired seed j can be tested by making a different one z the common label. Thus mask cost of T does NOT consume the exact-class comparisons for D. This is an actual compatible set of colorings, not an assumption all colorings of H extend T.

## 3. Consequences: D boundary profiles forced to common-three support

In minimum G EVERY such H coloring (with T restored) must leave D locked, so each profile w has sum s on each color class. Test I=empty for each j: its high row equals s. Test singleton I={u} whenever ordinary u misses seed j: comparison gives w_u=0. Hence

* each of the three high weights equals s;
* every active original low boundary u sees ALL THREE other highs;
* lowered h automatically sees all three, and may have nonzero weight;
* total remaining (ordinary incl h) weight=8s, since total over original boundary is 11s (partial-payment lock cardinalities).

**Immediate arbitrary-order stopping criterion.** If such a trim exists and a profile of D has ANY nonzero ordinary boundary weight missing ANY one of the three remaining high vertices, G colors. Nor can high boundary weights differ from s. This does not require D to be stationary in every sense, uniform, wheel, or full-payment at inactive positions. Only actual profile and NO D–outside-root edges. It may be easier to keep a boundary ordinary non-common-high weight than force D to absorb an original high directly.

## 4. Nonzero total impossible through small high surplus S<=19, if h lowered to<=11

Assume d_H(h)<=11 after trimmed roots, and let S=m+x=12−2b+y be the original four-high incidence surplus. If D has any profile with s≠0, by §3 its ordinary active support is contained in common-neighbor set of the three high seeds, plus h. Every original low vertex seeing all three highs costs at least2 units of S (degree11 contributes repeat x at least2; degree12 contributes m at least3). Thus if S<=19 there are at most9 such original low positions plus at most one h, so active ordinary support n_A<=10.

Now choose ANY compatible seeded three independent sets with the T common-label demand as in §2 (I=empty for one nonreserved seed; all active ordinary support sees all three highs and thus cannot enter any seed class). In residual R all original high seeds gone, h current<=11 loses all three so d_R(h)<=8; other active ordinary vertices lose >=3 seed neighbors and began at current degree<=11 after D removal, hence all active support degrees<=8. R has max degree<=9, no K9; residual ordinary weights have sum s per each of its 8 color classes in EVERY proper 8-coloring, since such coloring extends seed sets and T and cannot extend D. We do NOT need R K8-free: any active-support clique of size6 would join the original high triangle to give original K9, so among active support no K8.

For any J subset of active support of size<=9, add apex vertex joined exactly to J. Maxdegree<=9; new K9 would contain apex and a K8 in J, impossible. BK9 applies, supplying an 8-coloring of R with one color class avoiding J (apex's color). If support size<=9 take all J, contradict s≠0. If size=10, take all but each individual u, forcing w_u=s for every u; total then 10s instead of 8s, contradiction. Therefore actual support needs >=11, incompatible S<=19.

**Hence for S<=19, any arbitrary actual region D as above with NONZERO TOTAL profile and a root trim lowering one high to<=11 contradicts minimum criticality.** In particular if some a'_h+b'_h<=1, this condition holds even with arbitrary Gallai block sizes, and WITHOUT first absorbing a high. This is a major relaxation of the earlier no-profile theorem requiring removal of a high. Nonzero zero-total profiles not covered by this count alone (ordinary weight missing-seed criterion still applies). Nor do we claim existence of such D or trim in every graph.

In four-high K4, S<=19 means y<=7+2b. Arbitrary D growth might consume many high separators: for a'_h+b'_h small, count only h contacts still OUTSIDE D, not original h degree. Seek a nonzero-total region consuming enough global high incidence yet retaining at least one profile; if it becomes stationary no outside roots adjacent, all conditions usable. The previous first-annihilation theorem and partial bootstrap are relevant. No graph-order restriction.

## 5. Relation to preceding stationary-wheel results

For clean stationary wheel D=W, its sum profile s=2−ell ≠0, so §4 can pay it without special palette/pair analysis whenever selected root trim lowers h to<=11 and S<=19. HIGH_FREE_WHEEL_ROOT_SUBSIDY remains stronger in its exact-mask/rim cases with h current12 and all Gallai sizes through x+y<=3. This new theorem works for arbitrary region D including long nonstationary growth that eventually acquires root-anticompleteness, even if inactive positions accumulated. It uses only actual invariant profile; no direct wheel characterization. Universal bound remains 12.

## 6. Substantial strengthening: m<=29, not merely S<=19

Under the REQUIRED root-anticompleteness of D, every active ORIGINAL LOW boundary vertex is actually ORIGINAL DEGREE12: an outside degree11 root cannot contact D at all. This improves the budget in §4 from two surplus units per common-high low to THREE actual high→degree12 incidences m per such vertex. Consequently the exact same argument of §4 gives

    if any nonzero-total profile survives a trim lowering h to<=11,
    there must be >=10 original degree12 active boundary vertices,
    all seeing the three remaining high seeds,
    hence m>=30.

In particular **m<=29 (equivalently 12−2b+y−x<=29) now suffices to exclude ANY arbitrary root-anticomplete partial region D without highs, with nonzero total, if one high can be lowered to<=11 by a root trim**. No restriction on x itself or graph order. The earlier S<=19 bound is superseded by this stronger and more natural original incidence budget. If h has zero weight, all >=11 active residual positions are original degree12, requiring m>=33.

## 7. Two different lowerable hubs give all-four-high support

If two distinct highs h1,h2 can each be lowered by their OWN trimmed unique-root batch (not necessarily simultaneously), apply §§2–3 separately with each. D and its actual exterior profiles stay the SAME across the two arguments because D anticomplete all remaining roots. Thus every nonzero original low row must see both triples of other original highs, i.e. **all four highs**. Similarly all FOUR original high weights must equal the same total s. If at least one of the two trims lowers to<=11, the apex support proof gives >=10 original degree12 active positions for nonzero s, each costing FOUR m incidences. Hence

    two individually lowerable highs (to<=12, one to<=11)
    plus nonzero-total actual D profile => m>=40.

So m<=39 contradicts. The root batches can be different or overlap; this proof only compares separate colors of respective proper exterior induced subgraphs, never assumes simultaneous trimming or aggregates their palettes. If both lower to<=12 but neither <=11, §3 all-four support and high-row equalities still hold, just not the support-size apex bound with an active lowered hub of residual degree9.

## 8. Arbitrary-order rank obstruction

If chosen trim lowers h to<=10, its degree in residual R after the three seed sets is <=7. Every active support position (h plus original low12 common to high triangle) has degree<=8. The full BK_AUGMENTED_BOUNDARY_RANK proof applies to the residual profile space even though h may lie in a K8 of R. Check its two augmentations:
* Apex joined to at most9 support positions: no new K9 containing apex because those positions all see common original high triangle and cannot contain even original K6. Original R K9-free.
* Additionally force a pair of nonadjacent supported positions outside apex contact set distinct by adding their edge. Any new K9 not containing apex must contain this edge. If it avoids h, dropping one edge endpoint gives original all-low K8, impossible. If it contains h and h is not an edge endpoint, h still degree<=7, impossible. If h is endpoint, dropping h leaves original all-low K8, impossible. New K9 with apex still impossible because its own neighbor set not changed by this added edge.

Thus precisely the two basic augmentations in BK_AUGMENTED_BOUNDARY_RANK valid. Restriction to residual preserves exterior profile rank r under §3 (seed high rows equal total s, and residual total=8s). If s-functional not identically zero, n_A>=11 for r=1, and n_A>=r+11 for r>=2 by its proof. At most one support vertex h not original low12. Hence

    r=1: m>=30;   r>=2: m>=3(r+10).

If two individually lowerable hubs as §7, and at least one to<=10, replace factors3 by4:

    r=1: m>=40;   r>=2: m>=4(r+10).

This is a rank-versus-incidence threshold independent of arbitrary D order/high degrees. It provides additional payoff for growing partial-payment multiple profiles, and substantially relaxes the earlier requirement that D itself absorb an original high. Still central need to force a root-anticomplete D with retained nonzero total and small effective separator budget, not assumed. Zero-total-only spaces not yet ruled out in general. 

## 9. Current degree12 lowered hub also suffices under S<=26

Suppose a trim lowers h to CURRENT degree12 (not necessarily 11) in H=G−D−T, and total original high incidence surplus S=m+x<=26. It has exactly nine ordinary neighbors (the other three neighbors are the high seeds). Unless one ordinary neighbor u misses some high seed j, all nine see ALL FOUR original highs (including h), each costing >=3 surplus units (original degree11 contributes x>=3, degree12 m>=4). That would give S>=27. Hence an incomplete ordinary u exists.

Choose common absent class for T at a high z≠j, and seed j together with u (compatible and no adjacency to another seed of same class). Use the three maximal classes as before, preserving later seeds. By §3 any original low boundary active row sees all three highs, so u is NOT active in any D profile. Thus all active support remains residual; h loses at least FOUR neighbors (the three high seeds and u), so d_R(h)<=8. Every active support original low degree12 also residual<=8. Apex proof of §§4,6 applies unchanged to this particular collection of seed classes; all proper residual colorings extend T. Since m<=S<=26<30, contradiction to s≠0.

**Consequently whenever S<=26, any arbitrary root-anticomplete actual D excluding highs with nonzero total pays if one high can be lowered to CURRENT<=12 by a trimmed unique-root batch** (not just <=11). Also if h has zero exterior row, current12 is sufficient throughout m<=29, since h then not in apex support. This eliminates need for wheel-specific payment analysis whenever these root-anticompleteness/nonzero-total conditions hold and the trim budget fits 9−a'_h.

## 10. Explicit global consumed-incidence stopping threshold

Let K_sep count actual incidences from original highs to vertices in D that are nonunique-root separators, namely original degree12 or repeated-high degree11 vertices inside D. (Unique-high roots inside D are not counted here: deleting them lowers h AND reduces T_h supply equally.) Then

    sum_h a'_h <= m+2x−K_sep = 12−2b+x+y−K_sep,
    sum_h(a'_h+b'_h) <=12−b+x+y−K_sep.

If K_sep>=x+y+5−b, at least one hub has a'_h+b'_h<=1, so after Gallai trim at most6 it is current<=10. If K_sep>=x+y+7−b, at least TWO hubs have a'_h+b'_h<=1 (otherwise three have >=2, contradict total<=5), each independently lowerable to<=10. Thus any actual root-anticomplete D with s≠0 and no highs in minimum G must satisfy:

* m<=29 (or m below the rank threshold of §8): K_sep<=x+y+4−b.
* m<=39 (or m below corresponding two-hub rank threshold): K_sep<=x+y+6−b.

These are direct *upper bounds on how much global separator incidence a free region can consume while retaining a nonzero total profile*, independent of order and its interior high degrees (here D contains no original highs). They are stronger than just criterion 'absorb one high'. In addition if D is stationary (every outside current>=11) and has m<=29, no high can already have current11: with T empty it would be directly a lowered hub as in §6. Under S<=26 even current12 impossible via §9. Therefore in that small-surplus range every high h outside a nonzero-total stationary D loses at most q_h−1 original neighbors to D, where q_h=d_G(h)−12. Contrast ordinary stationarity allows q_h+1 lost. This reduces possible high-boundary barriers by TWO incidence units per high, potentially strengthening global closure packing. Need actually force such consuming or stationary region before all nonzero-s profiles cancel; no universal occurrence proof.

## 11. Full zero-total obstruction for S<=23 if h lowered to<=10

We can now handle not just nonzero total but ALL actual boundary profiles of arbitrary root-anticomplete D, for small surplus. Conditional BK9/no-low-K8. Assume root trim lowers one h to current<=10. Other three highs seed. Section 3 forces common-three support and seed rows=s. By §6 nonzero s impossible when S<=23 (m<=S), so assume a nonzero zero-total profile w on residual incl h and original low12 support.

All comparisons of seeded colorings below keep T paid: choose the first common absent color at a seed not assigned an extra vertex, then preseed any one/two proposed ordinary neighbors in compatible other classes (two in same class must be nonadjacent). At most two classes needed, so reserve the third. Exact class degree budgets as before. Every active vertex must have residual degree>=7 in EVERY such R, since a vertex with degree<=6 in an 8-coloring can legally recolor to another label and change its nonzero class weight. Every active vertex requires an opposite-sign vertex of same color, necessarily nonadjacent.

### Claim: lowered h is inactive when S<=29

If w_h≠0, h current<=10 and must have residual degree>=7, exactly7. Every one of its ordinary neighbors in H sees all three other highs: otherwise seed a missing high label on such neighbor, lowering h residual degree to<=6, contradiction. So these seven ordinary neighbors see ALL FOUR original highs, each costing at least3 units of original incidence surplus S (a degree11 root contributes at least3 repeat incidences, degree12 contributes4). Now h needs at least THREE opposite-sign active nonneighbors: if <=2, add star from h to all of them, fitting spare degree2 at h and spare degree≥1 at each original low endpoint (current d_H<=11 and loses three seed neighbors). No new K9 survives, since any newly created K9 contains h and dropping h leaves original all-low K8. BK colors, h cannot get balancing opposite weight. The three opposite nonneighbors are distinct from h's seven neighbors, original low12, each seeing other3 highs costs ≥3 m. Hence S>=7*3+3*3=30. Thus h inactive for S<=29. In subsequent augmentations no edge added at h; h residual degree<=7 rules out new K9 containing it, and all-low K9 ruled out by dropping common star center. Any active low u requires at least 10−d_R(u) opposite-sign nonneighbors by adding star to all if there were fewer.

Let C denote ALL ordinary vertices of H seeing the other three seed highs, including h (inactive) and original low11 or low12. All active low vertices original degree12 (D anticomplete outside roots). Let A denote their active support. Every active low u has current degree10 or11. If d_H(u)=10, ALL seven ordinary neighbors of u in H must lie in C (else preseed one incomplete neighbor to missing high class -> residual degree6). Its residual degree7 requires at least3 opposite-sign active nonneighbors. These separate from seven ordinary neighbors; at least six of those neighbors are low, each costs >=2 surplus (seeing other3), while u and three opposite active low12 cost >=3 each. Thus S>=6*2+4*3=24, contradiction for S<=23. So all active u current11.

If some active u has all eight ordinary neighbors in C, its residual degree8 requires >=2 opposite nonneighbors. At least seven of its ordinary neighbors are low, disjoint from u and two opposite active nonneighbors, hence S>=7*2+3*3=23. For equality S=23, all seven low neighbors must be original degree11 (cost2), u and two opposite active nonneighbors use remaining nine units. But every active vertex needs >=2 opposite nonneighbors, so support has ≥2 of each sign, at least4 active low12, and no fourth can fit the equality budget. Thus this case impossible at S<=23 as well.

Consequently EVERY active u current11 has an incomplete ordinary neighbor (outside C). Seed one, residual degree7 gives ≥3 opposite nonneighbors for every u; so |A|>=6. Define k_u=#incomplete ordinary neighbors of u. It has eight ordinary neighbors in H. If k_u=1, seven complete ordinary neighbors incl at most one h, plus u and three opposite active nonneighbors again cost >=24, impossible. Thus k_u>=2.

Any TWO incomplete neighbors of u must miss precisely the SAME one of three high seed labels and be adjacent: otherwise seed both into distinct compatible classes, or together if nonadjacent and same compatible class (reserve other high for T), leaving u degree<=6. Hence incomplete neighbors form clique, each seeing same two highs. k_u<=5, since u plus two common highs plus six incomplete mutually adjacent gives K9.

For one active u, charge:
* u and three opposite active nonneighbors: ≥12 surplus;
* its 8−k_u complete ordinary neighbors, at least7−k_u original low: ≥2(7−k_u);
* k_u incomplete ordinary neighbors, each sees two seed highs: ≥k_u;
* remaining |A|−4≥2 active low vertices not already charged as u or three opposite: each adds at least1 to charge (if a complete ordinary neighbor already charged at rate2, its actual cost3; if not charged, new cost>=3; cannot be an incomplete vertex or h).

Then S>=12+2(7−k_u)+k_u+|A|−4=22+|A|−k_u>=28−5=23. Equality required if S<=23. Equality forces |A|=6, k_u=5 for EVERY active u, h among its three complete ordinary neighbors, other two complete neighbors active original low12. Exactly 3 positive and3 negative weights; all opposite pairs nonadjacent (each needs all three opposite positions). Thus each active u adjacent to BOTH same-sign vertices and h. All five incomplete neighbors original degree11 with precisely two high contacts, cost1 each. Entire incidence surplus exhausted by six active low12 (18) and those five incomplete roots (5), so EVERY active vertex has same five incomplete neighbors (any different costs more). Those five form clique and see same two high seeds. Pick two adjacent same-sign originals low active vertices (exist); those two plus five incomplete and two common highs give K9. Contradiction.

Therefore for S<=23 **EVERY actual exterior profile is identically zero** whenever an arbitrary root-anticomplete D without highs allows a root trim lowering h to<=10. No assumption retained total nonzero. This excludes cases of zero-total but nonzero boundary (not internal profiles lying entirely in boundary kernel). Rank propagation can now pay via any nonvanishing actual boundary, not just nonzero total, in this surplus range. In particular if a'_h+b'_h<=1, full no-profile applies. Remaining S24+ and/or current12 lowered h need new analysis. Still global occurrence (a nonzero boundary surviving until such a trim) unproved, so universal bound remains12.

## 12. Full boundary zero-profile theorem STRENGTHENED through S<=25

Same hypotheses as §11 (arbitrary root-anticomplete D with no highs, trim lowers one h current<=10), now S<=25. We improve §11 by using exact common-high geometry plus induced biplanar Euler, not a finite graph-order check. h inactive by §11's S>=30 argument; s must be zero by §6. Active supports all original degree12, all see other three high seeds. Let A denote these original low active positions, a=|A|. Each cost>=3 of S, so a<=8. Residual star augmentations as in §11 valid (do not attach stars to inactive h; no new K9 containing h because degree<=7). Each active needs >=2 opposite-sign nonneighbors, or >=3 if can be made residual degree7. Let C be ordinary common-three neighbor set in H, including inactive lowered h.

First handle a **slack untightenable active vertex** u: current H degree11, ALL eight ordinary neighbors in C. It requires >=2 opposite active nonneighbors. Thus C contains at least TEN original low vertices (u + at least7 low complete neighbors +2 opposite low). Every C low costs >=2 surplus, every active adds ≥1, so S>=20+a. Under S<=25 and a>=4 (at least two opposite nonneighbors each), a=4 or5. Moreover C contains EXACTLY TEN low positions (eleven would cost≥22+a>=26), hence |C|=11 incl h.

* a=5: sign groups of size2 and3. Every vertex in the size3 group is itself slack untightenable (otherwise needs3 opposite, impossible). It must be nonadjacent both opposite support vertices. Its eight ordinary neighbors all in C of size11, so adjacent EVERY remaining position in C, including both other same-sign vertices. Thus the three same-sign active positions form clique K3; their three distinct colors each need opposite-sign compensation from only two opposite positions, impossible.
* a=4: groups2,2, ALL active vertices slack untightenable. Each adjacent every C position except its two opposite vertices. Thus active graph A consists of two disjoint edges, and each active adjacent to every inactive position I=C−A (seven incl h). No active has ANY residual neighbor outside C. Of six original low inactive positions in I, all are original degree11 except at most one degree12, since minimum incidence cost C is 20+4=24 and S<=25. Fix any compatible seeded residual 8-coloring outside A∪I. Lists on I then have sizes >=d_I(v)+4 for every original degree11 inactive (residual degree<=8 and four A neighbors), and also for h (residual<=7). At most one degree12 exception may have d_I+3 (residual<=9). Choose THREE distinct palette labels reserved for A, remove from I lists. All I vertices have degree-list plus at least one strict surplus, except possibly that single exception. If its component has another vertex, connected degree+surplus greedy colors it; if singleton, simply choose reserved triple so not all its available labels removed (list originally >=3, eight-label palette). Thus I can color avoiding reserved triple, with outside fixed. Color two active edges using reserved labels so one appears at exactly one active vertex (e.g. one edge uses colors1,2, other1,3), allowed because A has no other residual neighbors and I avoids all three. This yields a proper residual coloring with NONZERO weighted class at that singleton active label, contradiction. This is an actual list/graph recolor, no augmented edge issue.

Hence NO slack untightenable active u. Every active vertex can be made residual degree7, so requires >=3 opposite nonneighbors, a>=6. If u current10, ALL seven ordinary neighbors complete and at least6 low; those cost≥12, u+three opposite active cost≥12, and remaining >=a−4>=2 active add at least1 each (upgrade complete low cost2 to3, or elsewhere cost3). Total S>=26. If current11 but only ONE incomplete ordinary neighbor, it has seven complete ordinary neighbors, same bound. Thus all active current11 with k_u>=2 incomplete neighbors. Previous seeded two-neighbor argument forces incomplete clique seeing same two seeded highs; k_u<=5.

Let I now denote INACTIVE original low positions in C (exclude h), b_I=|I|. Let U be union of all incomplete ordinary neighbors of active positions, t_U=|U|. Each I position costs>=2, each U position costs>=1 because every incomplete vertex sees two remaining high seeds. Hence

    S >= 3a + 2 b_I + t_U.

Also signs each ≥3.
* a=8: active cost24, incomplete count>=2, violates S<=25.
* a=7: groups3,4; every larger-group vertex needs all three smaller opposite nonneighbors, so NO cross-sign edges at all. For a vertex of smaller group, complete neighbors at most its two same-sign active + h + b_I inactive, so k>=5−b_I. Thus S>=21+2b_I+(5−b_I)>=26.
* a=6: groups3,3, no cross-sign edges. Each active has <=2+b_I+1 complete neighbors, so k>=5−b_I. From 18+2b_I+t_U<=25 and t_U>=5−b_I, b_I<=2. If b_I=0, 5<=t_U<=7 and every active has k=5. If b_I=1, 4<=t_U<=5, every k>=4. If b_I=2, t_U=3, every k=3. In each case every two incomplete neighbor sets overlap (indeed >=3), hence ALL U vertices see the SAME pair of remaining high seeds (each local clique had one common missing singleton label).

For a=6 take induced Q on **A, I, U, and all FOUR original highs** (including lowered h). Every active vertex has ALL its eleven H-neighbors within Q: three seed highs, eight ordinary neighbors either in A/I/h (complete) or U (incomplete). Thus number of edges incident with A in Q is 66−e(A)>=60, since e(A)<=6 (two sign groups3 with no cross). Additional edges: original high K4 gives6; I each adjacent three seed highs gives3b_I; U common high pair gives2t_U; U also contains the clique on each active's incomplete neighbors. Let e_U=e(Q[U]). Then

    e(Q) >=66+3b_I+2t_U+e_U,
    |Q|=10+b_I+t_U,
    Euler biplanar bound requires e_U+18 <=3b_I+4t_U.     (E)

But for b_I=0, U union of cliques of size5, t_U=5,6,7. Starting one K5, every new vertex introduced in a 5-clique adds at least4 edges (if one) or7 edges for two introduced together. Thus e_U>=10,14,17 respectively; each violates E (left 28,32,35 > right 20,24,28). For b_I=1, U union of cliques of size>=4, t_U=4,5, so e_U>=6,9 respectively, left24,27 > right19,23. For b_I=2, t_U=3 and U clique, e_U=3, left21 > right18. Contradiction ALL cases. This uses an induced bounded-size witness Q of unavoidable structure, but proof is analytical Euler inequality; there is no graph-order enumeration.

Thus **S<=25 now forces ALL exterior affines vanish** for arbitrary root-anticomplete D excluding highs if a trim lowers a high to<=10. Exactly parallels previous high-ABSORPTION bound S<=25 but needs only high lowering + root common-label constraints, saving the entire absorption requirement. More broadly the reserve-three coloring of a low-degree inactive neighborhood is reusable for other support-sparse cases. Need still force nonzero boundary and small effective separator budget for arbitrary G. Universal upper bound unchanged.

## 13. Two possible reserved classes suffice: use double-high roots, not just unique roots

The simultaneous exact-class proof in §2 did NOT need T to avoid all three remaining highs. It suffices T anticomplete D and T consisting of original degree11 vertices whose retained components have no whole-block partition, and T avoids at least TWO of the three seed high vertices b,c. For ANY desired exact test class j, choose common-label seed z∈{b,c} distinct from j. The coloring/maximal degree budget proof unchanged: ordinary T boundary excluded from z; h lowered<=12 sees all seeds; any seed high adjacent T simply lies in a later/nonreserved class. Every missing ordinary neighbor test and two-neighbor test for full no-profile proof §§11–12 can likewise choose reserved z distinct from ONE used test label, but with TWO used extra-seed labels it might exhaust both b,c. Need handle this carefully.

For nonzero-total / exact single-class-support comparisons §§3–10, two choices are FULLY sufficient. For zero-total S<=25 proof, all one-neighbor tests remain valid, but the two-incomplete-neighbor argument (seed two into distinct classes, reserve remaining third) may fail if they use BOTH b,c, leaving only a (which may touch T). Thus do NOT claim full S<=25 zero-total exclusion with just two choices without rechecking this pair case. The T-avoids-all3 theorem remains unchanged there.

This relaxation yields a stronger simultaneous supply mechanism for nonzero total. Fix h and another high a; let b,c denote remaining two. Take T_{h,a} among outside original degree11 neighbors of h with NO edges to b,c (so unique h OR double h+a), excluding D-neighbor roots. Their induced components Gallai. h's layer link has strong separators b,c and D-neighbors; a is ordinary separator (can touch T_{h,a}) counted once or twice if its spoke shared. Let a' count nonhigh outside D neighbors of h not in T_{h,a}, b' their shared separator spokes, s_ha∈{0,1} shared h-a edge. Facial run bound

    #components <= a'+b'+1+s_ha

(with all-T page cancellation by transition into strong b,c on other page). Retain trimmed set, L trim, h current=3+a'+L. This can reduce a' by all h+a roots compared to unique-root rule, at cost at most two additional component separators. If L<=8−a' lowers h to<=11, any nonzero-total profile in arbitrary root-anticomplete D with m<=29 is contradicted as §6. For S<=26 even current12 suffices via one extra seed as §9 (choose reserved z distinct from selected extra seed, possible with two options).

## 14. Stationary high contact boundary constraints even if no substantial root batch

Let D stationary, exclude original highs, nonzero total s. In S<=26 the earlier empty-T argument already forces every high current>=13. More generally if m<=29 a high current<=11 impossible (T empty). For S>26 but m<=29, a high current12 can be lowered using ONE remaining original degree11 neighbor t having at most two original high neighbors (h and perhaps a): take T={t}, anticomplete D by stationarity; it avoids at least two of remaining high seeds and single root no-partition. h lowered to11, §13 nonzero-total contradiction. Thus in this parameter range a stationary nonzero-total D with high current12 forces every remaining original degree11 neighbor of that high to touch at least3 original highs. In general to lower h from current d_H(h)>11, enough independent such roots with their additional high neighbors all in a common a works for common-label payment and nonzero-total obstruction. No universal occurrence theorem; this links high boundary capacities to the repeated-root budget more directly than treating all outside roots as independent.
