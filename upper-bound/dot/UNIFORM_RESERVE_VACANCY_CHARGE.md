# Uniform r-reserve vacancy witness (any number of reserved labels)

30 Dec 2026. All-order generalization of PRECOLORED_VACANCY_GALLAI_WITNESS, now covers ORIGINAL DEGREE11 tight low vertices as well as d12. Particularly powerful for r>=7: no low clique K_(r+1) reservoir possible, so every tight vacancy must be charged to a high-seed Gallai witness. No BK needed for structural statements.

## 1. Use minimum e(S), not e(R)

Fix proper 11-coloring of original high graph by minimality. Choose ANY r reserved labels, 1<=r<=10, fixed set C of highs using them, but allow arbitrary proper r-coloring of the whole seed set S containing C. Remaining high K keeps its original 11−r label range. Among all admissible r-colored S choose one assigning maximum number ordinary lows, then minimize e(G[S]) (total internal edges across the r independent classes). This is intentionally different from prior min e(R): since e(S)=e(R)−sum_(v∈R)d_G(v)+e(G), it is equivalent to discounting original d12 in R relative to d11, and supports low11/12 uniform exchanges.

Every residual ordinary v sees >=1 vertex in EACH seed class. Call it TIGHT if precisely r S-neighbors (one each). Then d_R(v)=d_G(v)−r, i.e. residual 11−r for original degree11 or 12−r for original degree12. The latter are potential degree-list deficits, former often critical degree-list tight vertices. A tight v can exchange with any unique blocker u that is original ordinary (not fixed high). By max assigned count, u sees at least one neighbor in each of the other r−1 classes, else move u there and assign v. Thus d_S(u)>=r−1. Swap u out, v into same class. Change e(S)=(r−1)−d_S(u)<=0; by optimum equality, u had exactly r−1 S-neighbors, and now has exactly r (including v). Thus u also TIGHT after swap, regardless of degree11/12. All objective values preserved. This is the uniform all-order exchange rule.

## 2. For any r, fixed (r+1)-critical witness and full ordinary region

Take tight v and T=S+v. T not r-colorable by maximal assigned count, so choose induced (r+1)-critical F⊆G[T], necessarily contains v. Its degree in F exactly r because d_T(v)=r. Same fixed-witness exchange induction as before: every original-low neighbor in F is movable, new S+new vacancy same T; every reachable low vertex in its connected low component has d_T=d_F=r and includes all T-neighbors in F. Thus full ordinary component L_v of G[T−C] containing v is Gallai tree of degree-r vertices of F, all reachable as tight vacancy using same T. Original degrees11 OR12 allowed. If L_v has no high boundary in F, then F=L_v connected r-regular (r+1)-critical, hence for r>=3 F=K_(r+1) by Brooks (r=2 odd cycle exception). For r>=7, all-low K_(r+1) forbidden by no-low-K8 (r>=8 already global K9-free). Consequently

    every tight low vacancy with r>=7 has a nonempty high-seed boundary,
    and belongs to a high-attached Gallai component of fixed witness.

No K4/K5/etc reservoirs at r>=7. This is an all-order way to eliminate the earlier zero-high vacancy issue by reserving more colors, at price of smaller residual palette.

For ordinary assigned component P touched by some tight residual vertex, d_S(u)=r or r−1 for u∈P, and every touching tight v adjacent precisely to its port set A_P={u:d_S(u)=r−1}. Thus identical attachment sets, entire component overlap, port count<=r. Any two tight residual vertices sharing ordinary blocker u adjacent (otherwise swap one in and freely assign other), so B_P clique complete to A_P. At most6 such tight vertices per P under no-low-K8 (<=7 K9-free). Same charging multiplicities apply for arbitrary r.

## 3. Strong high contact charge when r>=7

For r>=8, Gallai block edges <= (7/2)(|B|−1) since clique max7 (odd cycles even sparser). Connected total e(L_v)<=(7/2)(n_v−1). Every ordinary witness vertex degree r gives

    e(L_v,C) = r n_v −2e(L_v) >= (r−7)n_v+7.

For r=7, improve using max internal degree7. A connected Gallai tree of maxdegree7, no K8 has e<=22|V|/7−1: induct on endblocks. Any leaf block OTHER than K7 adds <=3 edges per added vertex (cliques size<=6, odd cycles ratio<=1.5), so prune its private vertices. If leaf block is K7 with cutvertex x, x uses6 internal edges and at most1 external (degree<=7), so its one connection to rest is a bridge. Delete ENTIRE K7 and bridge (7 vertices and22 edges), leaving connected GalIai tree, use induction. Single K7 fits equality; singleton/other single blocks fit, if all endblocks K7 one may choose any. Thus r=7 boundary >=(5/7)n_v+2. Also any nontrivial cut in (r+1)-critical F size>=r (permute r-colorings of shores), so boundary >=r for all nonempty L_v (F not exclusively low as above). For r=7 combine max of r and fractional bound.

Let B_tight all tight ordinary residual vertices. Each low component L_v consists of v plus entire touched ordinary assigned components P; edge to C of a P appears in at most6 such regions (touching cliques B_P), edge incident residual v counted once. Therefore

    r |B_tight| <= sum_v e(L_v,C) <= 6 m_C,

and stronger size-weighted sum using above boundary functions, where m_C now ALL original-low-to-C incidences (includes original degree11 root contacts, unlike prior only original d12 charge). In particular with many reserved classes, each remaining tight low vertex requires large actual high-seed contact supply; no purely low reservoirs. In regions anticomplete high C no tight vacancies at all.

## 4. Remaining residual problem and two objectives

For r=9, remaining palette2 and high K properly 2-colored; original low residual degree<=3, with non-tight low degree<=2 (degree12 can have r+1 seed contacts, degree11 any non-tight <=1). Tight low vertices are the high-attached witnesses charged above, so path/odd-cycle/list-lock and degree3 branching defects concentrated in well-described regions. For r=10, K independent preset one color; low residual degree<=2; every residual degree11 vertex with an edge is tight, every low d12 with residual degree2 tight. Non-tight degree12 residual edge vertices have exactly11 seed neighbors (one repeated reserve color), no direct tight exchange rule. If no tight vertices, residual nontrivial edges are isolated low-low matching edges or low leaves at K, still actual obstruction to 1-coloring, not automatic solution. Need handle the extra-contact non-tight vacancies/odd residual components.

Min e(R) objective from PRECOLORED_VACANCY_EXCHANGES instead moved only degree12 dangerous and gave reservoir e_R minimization. Min e(S) gives uniform root/d12 tight motion but different optimality for non-tight v. Do NOT assume both objectives simultaneously attain independent optima. Useful to choose whichever matches the obstruction or use lexicographic ties carefully. This exact adjustment may make first-return arguments easier along low roots, especially r>=7, rather than relying on fixed-degree d12 only.

No proof of <=11 yet; upper bound remains12. Goal: exploit high-attached Gallai witness charge at many reserved colors plus small residual palette, not finite-order exclusion.
