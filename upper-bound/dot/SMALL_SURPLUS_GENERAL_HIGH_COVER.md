# Small high-incidence surplus obstruction for general three-colorable high exterior

30 Dec 2026. Conditional BK9 and no-low-K8. Generalizes THREE_HIGH_SMALL_SURPLUS_NO_BOUNDARY beyond initial four-high clique. Actual invariant transfer from PARTIAL_PAYMENT_AFFINE_BOOTSTRAP applies as well as full-payment regions. No order or maximum-degree bound.

Let G be hypothetical minimum biplanar non-11-colorable, original high graph K on t vertices, original degree11 roots. Let x=repeat high incidences beyond first among roots, y=number high-free roots, m=total high-to-degree12 incidence, b shared page edges. Then by Euler

    S=m+x=12t−2e(K)−24−2b+y.

Let exterior H=G−D after arbitrary actual affine profile propagation have remaining original high graph 3-colorable, seed classes C1,C2,C3. In exact-class theorem every high class total w=s, all active ordinary support sees all three classes, ordinary total 8s. Put C=all exterior original low vertices adjacent at least one member of EACH class. Such low11 costs at least2 surplus x; low12 at least3 surplus m. Thus 2|C|+#low12(C)<=S.

**Theorem:** if S<=21, every actual exterior profile has s=0 and ALL ordinary low vertex weights zero. (High weights individually need not vanish; they have sum0 on each proper three-color class, may have nontrivial high-only invariant.)

Nonzero total: seed the three classes, all active ordinary survive in R, d_R<=8, original low only (no K8). BK_AUGMENTED_BOUNDARY_RANK gives at least11 active ordinary for nonzero s. But |C|<=10, contradiction.

Zero-total ordinary invariant: if active u, residual d_R>=7 and opposite-sign star augmentation implies at least 10−d_R nonadjacent opposite-sign active vertices. If d_H(u)=10, it must have EXACTLY three high neighbors (otherwise loses>=4 and residual degree<=6). Every one of seven ordinary neighbors must in C: otherwise seed a missed-class neighbor and reduce u degree<=6. Thus all seven neighbors in C, plus u and >=3 opposite nonneighbors => |C|>=11 contradiction. If d_H=11 and FOUR high neighbors, similar: residual degree7, all seven ordinary neighbors C, contradiction. More high neighbors impossible. Therefore all active u are original low12, current d_H=11, exactly three surviving high neighbors and eight ordinary neighbors.

If all eight ordinary neighbors in C, residual degree8 and at least2 opposite nonneighbors ⇒ |C|>=11. Thus each active has incomplete neighbor (misses at least one seed class), can seed it to lower u to residual degree7, forcing >=3 opposite-sign nonneighbors for EVERY active. There must be >=6 active vertices A. Since |C|<=10, each active has >=12−|C|>=2 incomplete ordinary neighbors. Any two incomplete neighbors must miss same SINGLE high class and be adjacent, else seed simultaneously (different classes if possible; same class if nonadjacent). In particular all such incomplete vertices see at least TWO high classes, cost >=1 surplus x or m each, outside C.

Accounting from one active u:

    S >= 2|C| + |A| + (12−|C|) = |C|+|A|+12 >=24,

contradiction S<=21. (For general high graph no shared specific two high neighbors among incomplete vertices guaranteed, unlike K3 case, so do not use stronger common-clique/degree refinements without checking.) Hence ordinary weights vanish, as claimed. This proof works even if arbitrary number of original highs remain, as long their induced graph is 3-colorable.

In particular ANY active nonzero-total region that makes exterior original high graph 3-colorable is impossible under S<=21, regardless of how profiles obtained or number of highs removed.

## Original high graph clique K_t, exterior exactly K3

If K originally clique K_t, t=4..8, then S=t(13−t)−24−2b+y. Suppose D absorbs EXACTLY t−3 original highs (leaving exactly 3), through any valid affine partial/full-payment history. The proof of THREE_HIGH_SMALL_SURPLUS_NO_BOUNDARY uses initial K4 ONLY for the expression S=12−2b+y; all subsequent geometry/weights involve remaining high triangle and original low incidence count. Thus that entire checked proof applies unchanged with S above: ALL profiles identically zero whenever S<=25, and nonzero-total impossible through S<=26. No dependence on how many original highs were absorbed, how big D or their original degrees.

For K5 or K8, S=16−2b+y, so all-active-profile obstruction holds if y<=9+2b; for K6/K7, S=18−2b+y, threshold y<=7+2b. In particular when all original roots touch some high (y=0), after absorbing enough highs to leave a triangle, ANY actual nonzero boundary profile contradicts. This gives all-order high-clique closure target up to size8, complementing simultaneous root deletion in HIGH_CLIQUE_MULTI_ROOT_FOREST.

Unavoidability of the right free region or multi-root batch remains the central gap. High graph not a clique can have many degrees/high-only invariants; do not conclude its high weights individually zero from class sums. Universal 11-color theorem still open.
