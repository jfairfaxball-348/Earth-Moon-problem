# Multiplicity-aware seed classes: do not require every unseeded high to drop to degree twelve

30 Dec 2026. Conditional on owner-assumed BK9. Arbitrary-order high-supply/affine improvement: a seed CLASS can remove MANY distinct high neighbors, not just one. Earlier GENERAL_HIGH_SUPPLY_CORE and MULTI_LABEL_GALLAI_ROOT_BATCH used the safe degree<=11/12 precondition and counted a guaranteed neighbor for each seeded color; the full multiplicity gives a less restrictive criterion for large high graphs. No assumption H0 clique or bounded order.

## 1. Exact residual-degree criterion

Let J be a proper induced original graph (e.g. G−D−T). Choose any disjoint independent seed sets C1,C2,C3, not necessarily covering all original/current highs. Optionally include prescribed mutually disjoint ordinary seed subsets I_j with C_j in these seed classes; let S_j be resulting full initial seed. At each exterior vertex v not initially seeded, prescribe forbidden ordinary labels F(v)⊆{1,2,3}; do not forbid a label at its own assigned seed. Set n_j(v)=d_(S_j)(v). Extend S1,S2,S3 in order to maximal independent sets on remaining vertices allowed that class, avoiding other initial seeds.

Every FINAL residual v loses ALL n_j(v) initial seed neighbors of class j. If n_j(v)=0 and j not forbidden, it still loses >=1 neighbor by maximality. Consequently, without ANY a priori cap on d_J(v) or degree of unseeded highs, sufficient for BK9 residual coloring is

    d_J(v) − sum_j n_j(v) − #{j : n_j(v)=0 and j notin F(v)} <= 9       (M)

for each potentially residual vertex. Residual consists of original vertices, K9-free. BK9 gives8 colors, reserve3. Stronger and simpler sufficient for any v is d_(J−(S1∪S2∪S3))(v)<=9, allowing arbitrary masks at that v (no reliance on maximal-neighbor loss). In a quotient, ensure all merged ports are initial seeds so residual original, same logic.

For original low with d_J<=12, previous mask budget follows at once, but for original high not in S, large d_J allowed if many seed neighbors. This is a multiplicity condition, not a bound on number of highs.

## 2. Strong root-batch criterion using arbitrary high core K

As before choose retained Gallai root batch T in G (or after D), components without whole-block partition, no T neighbor in one reserved seed class C_z. Other high seeds C are 3-colorable induced subset of original highs (remaining highs K=H0-C need NOT independent). Forbid reserved z at every ordinary T boundary. For original low residual conditions automatic (outside root boundary max12 loses3; inside max11 loses2). For each unseeded original high h∈K, let lowRemaining(h) count its surviving original-low neighbors in J after deletions D/T; let d_K(h) number other remaining unseeded original highs (all surviving original-high vertices either in C or K). Then after all high seeds removed, its degree at most

    d_K(h)+lowRemaining(h).

Thus if this quantity<=9 for each h∈K, (M) holds EVEN if those h have arbitrarily large CURRENT degrees before seeded classes. In fact allow up to the number of seed classes that h misses and is not forbidden (extra maximal-neighbor losses). Retained roots all avoid C_z and their ordinary boundary excluded, common z available, root batch restores. No need lower h total degree to <=11/12 before BK. This is an exact all-size sufficient criterion.

Specialize to original high graph H0 4-colorable and choose any proper four classes. Seed THREE of them, leave fourth K independent. For each h∈K, sufficient merely lowRemaining(h)<=9 (independent of d_H0(h), possibly huge). If h has no T contacts, no forbidden, may use bonus for missing seed classes. With D=T=empty this proves: if any proper 4-coloring of original H0 has a whole class each vertex adjacent to at most9 original lows, then G is 11-colorable. More generally any 3-colorable induced high seed set C whose complement K satisfies d_K(h)+original low neighbor count<=9 suffices. This is distinct from claiming high graph itself 3-colorable or lowering all chosen highs below13.

## 3. Supply-good criterion from unique-root run bounds, improved globally

Use same a_h=m_h+e_h and r_h from GENERAL_HIGH_SUPPLY_CORE for pure T, where a_h counts original nonroot low12 plus repeated-high-root neighbors of h (not high neighbors), r_h upper bound on number of unique-root T_h components (including page-run correction). If selecting K and trimming selected unique-root union, at most c r_h lost own unique roots, so lowRemaining(h)<=a_h+c r_h. Therefore

    d_(H0[K])(h)+a_h+c r_h <=9    for every h∈K

suffices to rule out G whenever H0−K 3-colorable. Previously needed d_H0(h)+a_h+c r_h<=11 (or12 with seed adjacency); the new bound can be much better if h has many high neighbors in seeds, though weaker when few. Use full (M) for optimal combination; no need impose stricter one when old threshold happens to better.

For 4-colorable H0 and K one class, sufficient a_h+c r_h<=9. If fewer than four original highs BAD under that bound, some class in ANY proper 4-coloring is all good; thus contradiction. For nonexception run bound r_h<=a_h+b'_h, choose good criterion (c+1)a_h+c b'_h<=9 (exception a_h=0,r_h=1 always good for c<=6). If every high class contains bad, sum integer costs >=40. Euler sum a_h<=12t−2e(H0)−24−2b+x+y, sum b'_h<=b, so arbitrary t and 4-colorable H0 ruled out whenever

    (c+1)(12t−2e(H0)−24+x+y) − (c+2)b <40.

Here x repeated root-high incidences beyond first, y high-free roots, b shared edges. Works for arbitrary many highs IF high graph dense enough / exceptional roots small, unlike former d_H terms in bound. For root forest c=1, criterion 2(12t−2e(H0)−24+x+y)−3b<40. This includes K4 forest case but is useful for larger/dense 4-colorable H too. No assumption inequality automatic from Euler.

## 4. Arbitrary-H quota partition version

Define integer cost g_h=a_h+c r_h≥0. Need a 4-part partition of high vertices into 3 independent seed classes and K with degree quota d_K(h)<=9−g_h. If all g_h<=9 and d_H0(h)+g_h<=12, such partition follows by minimizing potential sum of within-part edges minus sum vertex quotas of assigned part: quotas0 in first3, q_h=9−g_h in fourth. A violating v has d_own(v)>quota_own(v); since sum quotas+3>=d_H0(v), there is another part with d_other(v)<=quota_other(v) (otherwise all four exceed, contradiction). Moving decreases potential. Thus criterion gives all-order high graph class beyond 4-colorability. More generally one may leave BAD cost vertices forced into one of 3 seeds if already precolored and optimize good subset, check their exact losses rather than assert quota extension. No universal occurrence guarantee.

## 5. Exact affine comparison also improves

For arbitrary D partial/actual invariant and T root trims anticomplete D, seed 3 independent high sets C not necessarily all of H0. Let W be all active support outside C, including unseeded highs. To compare color class j with exact I⊆W compatible and independent, reserve different z for T, use F(v) containing z on T boundary and j on excluded W. Verify (M) once under BOTH possible masks (or use d_(J−C)<=9 on any unseeded high). Original low W vertices touching D/T have appropriate degree losses as before; if W includes actual-only invariants not tied to D contacts, check their degrees explicitly. Then standard exact class comparison gives seed-class weights=s and every active nonseed support sees all3 seed classes even when its current degree high. Residual K9-free since original vertices, BK. For use of K8-free augmentation/rank theorem, separately require residual unseeded original high degree<=6 or other valid K8 exclusion; merely <=9 not enough. This retains actual invariant machinery in much larger H and targets real high/core interaction, not finite graph-order search.

Universal upper bound remains12. Next exploit actual 3-seed-neighbor multiplicities / quota partition with arbitrary high degree incidence, not only degree lowering.
