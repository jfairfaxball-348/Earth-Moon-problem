# Every degree-eight vertex of the one-defect board has four forced rainbow exterior contacts

30 Dec 2026. H=K4 full original highs (or any fixed-high q1 7+four singleton optimum), K=S+v, R=G−K as in ONE_DEFECT_CRITICAL_DELETION_BOARD. Extends its rainbow constraint from actual common deletion candidates to **ALL degree8 vertices of K**, hence all degree8 vertices of any 8critical witness. No finite order inference.

## 1. Four-label flexibility is globally legitimate

R is properly4colored with four singleton labels. Replacing its coloring by ANY proper4coloring with the same high labels leaves Phi unchanged provided S partition fixed and v now uses a label present among its R-neighbors: singleton internal edge count remains precisely the one defect, singleton palette-size penalties identical under all label assignments. Since K−v=S proper7colorable, v MUST see every one of four R labels in every proper4coloring R (else full11). It has d_K(v)=8, original d12, exactly4 exterior neighbors, so they are rainbow. Choosing v's label to be any of four yields another q1/min-Phi optimum. For H=K4 any proper4coloring R aligns high labels by permutation.

## 2. All degree8 board lows have original12 and rainbow R-neighbors

There are three types of degree8 vertex x in K:
- v itself: as above.
- Existing overload x in S not adjacent v (by shield). Its d_S=8 already; lex optimum overload rule implies original d12 and exactly1 neighbor in each singleton. Those four neighbors are in R (not v). Same conclusion for any aforementioned exterior recoloring, since lex optimum preserved.
- New degree8 x in K adjacent v, so d_S(x)=7. It is saturated in S. At ANY lex optimum with S fixed, x must see every singleton label at least once: if some absent, moving x to that label costs Phi−1, leaves S colorable and creates no new defect, contradiction. Relabel v through all four singleton choices. x has at most5 neighbors outside S including v; if original d11, it has only3 R neighbors, so some label missing among them; choose v's label among those already present, making x miss the fourth label, contradiction. Similarly for original d12 (four R neighbors): if not all four labels already present in R, choose v's label among those present and contradict saturation. Thus x original d12 and its ENTIRE four-neighbor exterior R is rainbow, regardless of chosen R proper4coloring.

Conclusion: every degree8 vertex x in K, not merely x in common critical set J, has four distinct exterior neighbors with all four labels in EVERY proper4coloring of R. Consequently every degree8 in ANY vertex8critical witness F⊆K (necessarily global degree8) has original d12 and four forced rainbow R neighbors. For each such exterior low y, as usual it must see all three other colors within R or could recolor creating duplicate at x. Any pair of x's exterior neighbors in respective two colors must be linked by Kempe chain in R. This is a strong actual boundary condition on the entire critical high-degree support.

## 3. Shared low exterior contact constrains pair deletion

If u,w distinct NONADJACENT degree8 vertices of K other than v share an exterior ORIGINAL LOW neighbor z, then K−{u,w} is NOT 7colorable.

Proof: choose v's singleton label c to match R color of z. Move v to S and u,w out to c (as allowed by hypothetical K−{u,w} proper7coloring). Let m=# of u,w adjacent to v. Their original isolated moves S->c cost +1 if adjacent v (d_S7/d_c2), −1 if nonadjacent v (overload d_S8/d_c1). v move costs+1. Each of m cross edges subtract2 (both switch), u,w nonadjacent no correction. Thus total Phi change 1+(2m−2)−2m=−1. Outside K proper4 coloring R unchanged, u,w both have exactly one R neighbor in c, namely common low z; deleting z covers both monochromatic edges (u,w independent), and old v defect removed. Thus q<=1, lower Phi contradict. If one of pair is v, common low exterior neighbor with a nonadjacent degree8 is already impossible by overload shield and v's relabeling.

In particular if K itself vertex8critical (all vertices deletion candidates), every exterior LOW vertex's neighbors among all degree8 K vertices form a clique, with size<=6 by no-low-K8. More generally actual common deletion set J has that clique-contact property even if K not critical. For arbitrary F witness, removal repairing F alone may not repair K, so do NOT apply pair lemma to every u,w in F without checking all witnesses.

## 4. Potential all-order leverage

In a hypothesized board the full high-degree support of unknown 8critical witness is supplied by four-color rainbow exterior groups, not arbitrary degree8 vertices. This extends repo's earlier fixed fully-supported obstructions to an actual lex-optimal board with exterior proper4coloring and four independent seed classes. Need exploit this to recolor R, or derive high-core/planar boundary contradiction. It does not require R's 4coloring classes to be maximal independent sets or quotient/identification to be biplanar; those would need proof. Universal upper bound remains12.
