# General high graph supply-core reduction with arbitrary active regions

30 Dec 2026, 07:15 UTC. Conditional BK9, extends HIGH_CLIQUE_MULTI_ROOT_FOREST and ARBITRARY_REGION_ROOT_SUBSIDY beyond K4/clique/4-colorable originals. Explicit arbitrary-H criterion for simultaneous root deletion. Does not assume this criterion unavoidable.

## 1. Define the supply-good highs

Let G be hypothetical edge-maximal minimum biplanar non-11-colorable. Let D be any induced partial-payment region (can be empty for purely root-batch reduction), let H0 be induced graph of original highs remaining outside D. Let P=outside original degree11 roots touching D (can be empty; exclude them from root batch).

For EACH h∈V(H0) let T_h consist of outside roots UNIQUE to h among ALL original highs, avoiding P. Groups disjoint; they may have edges between groups, and all anticomplete to D. Let a'_h be number of neighbors outside D of h other than T_h and other surviving original highs. Let b'_h be number shared h-to-these ordinary separator edges. In each layer link, any original-high neighbor outside D, and any neighbor in D, are strong separators (adjacent to no T_h root). Thus #components of G[T_h] <= a'_h+b'_h as before, except all-T/all-strong with a'_h=0 (one connected component). Write r_h for this upper bound with correction 1 in that exceptional case.

Let c>=1 be a bound on trimming cost per partitioned connected Gallai component of any selected UNION of these T_h (c=1 if edge-forest, c=2 if small leaf blocks, c=6 if arbitrary Gallai blocks under no-low-K8). No claim c=1/2 for individual T_h alone implies c=1/2 for their union; require entire selected graph to have the relevant block property, or use universal c=6.

Call h good at threshold d*=9,10,11 if

    d_H0(h) + a'_h + c r_h <= d*.                       (G)

Let K be ANY subset of good vertices such that H0−K is 3-colorable. No independence assumption on K. Form union T of ALL T_h for h∈K, then trim its actual Gallai components to have no whole-block partition, retaining connected nonempty portions. Each h loses <=c r_h of its own T_h roots to trims: #actual union components meeting T_h<=#components of T_h, charge <=c per such union component. Other root groups have unique different high, hence cannot change h degree. Therefore after deleting D plus trimmed T, EVERY h∈K has current degree<=d*.

This criterion works for arbitrarily many highs with arbitrarily large original degree and high internal graph. It does NOT require H0 itself 4-colorable, nor K one independent class. It is the residual graph of supply-BAD high vertices whose 3-colorability would suffice (if selecting all good vertices, subject to simultaneous trim cost bound). This rephrases the hard high-occurrence problem as a supply core, not finite high count.

## 2. Pure root deletion payoff

If D empty, take any proper 3-coloring of H0−K, each class independent. Reserve one class z and extend it while excluding all ordinary boundary neighbors of retained T. Then extend other two high classes successively. Ordinary original low boundary vertices lost ≥1 T contact, so despite missing first maximal-neighbor requirement still have residual deg<=9; ordinary original low outside boundary lose one per class. Lowered K has current degree<=d*<=11, so even if excluded from first class (they contact roots), loses >=2 neighbors via other classes and has residual deg<=9. All nonlowered highs selected, residual biplanar K9-free; BK9 gives8 colors. Every retained T root avoids the reserved high class (its only original high neighbor in K), and all its ordinary boundary neighbors excluded, so common label available and no-partition Gallai property restores. Contradiction. Hence under BK the good-supply core must retain some 4-chromatic subgraph for EVERY such root selection if no D.

## 3. Arbitrary partial region and simultaneous exact support comparisons

If D nonempty, its boundary profiles w(p),s(p) are unchanged by deleting T because D anticomplete T. Let H'=G−D−T, seed proper 3-color classes C1,C2,C3 of H0−K. Let W ordinary active support (original low outside D plus lowered K active positions; not the seeded high vertices).

For ANY chosen class j, any independent I⊆W compatible with ALL vertices of Cj, force exact intersection I in that reserved color by taking DIFFERENT seed class z as common absent T class. Extend z excluding all ordinary T boundary and any later seeds; extend j with I excluding W−I, third class successively. Original low surviving excluded from both classes lost >=2 deleted contacts (one D, one T); otherwise one exclusion costs one contact; all degrees<=9. For lowered K at current degree d*<=10, up to TWO exclusions still leave at least one guaranteed maximal-neighbor loss, so residual<=9, even if they lack some seed-class neighbor. This is the reason to use d*<=10 rather than merely11 for exact comparison with multiple lowered highs. For d*11 an active lowered vertex excluded from both may leave degree10 unless one exclusion has seed adjacency or another degree loss; do not claim general theorem in that case. All seeded old highs removed; BK colors. T common color pays, so D must lock.

Thus for every actual profile:
* each high seed class weight exactly s;
* EVERY ordinary active position has a neighbor in EACH of the THREE seed classes (in every proper 3-coloring of H0−K), by comparing empty versus singleton and varying choice of z;
* total ordinary weight 8s.

If an active position misses ANY class, these compatible root trim colorings give immediate payment. No D uniform weights/full payment assumption, no order bound.

## 4. General nonzero-total support count, safely avoiding lowered-high K8 issues

Suppose lower K further to d*<=8 via supply criterion (G), or more generally guarantee final residual degree<=6 at every lowered original high for the seeded colorings under consideration. Then residual R K8-free: original low vertices no K8 by Theorem16; any K8 with lowered high requires degree>=7 impossible. For d*<=8, at most two excluded classes => loses at least1 neighbor, giving residual<=7, NOT enough to exclude K8. Thus easiest sufficient general d*=7 (or d*=8 plus at most1 lost maximal-class requirement at each lowered high, guaranteeing>=2 actual neighbor losses). Use this explicit residual condition, not an automatic K8-free claim for d*<=8.

Original low active vertices have current degree<=11 after D contact and see ALL3 seeds, residual<=8. All active lowered highs degree<=6 by assumed condition. In any seeded residual R, active support lies there, class sums s on each of 8 colors, total8s. BK_AUGMENTED_BOUNDARY_RANK gives n_active>=11 if s≠0, and >=r+11 for rank r>=2. Each ORIGINAL degree12 active position sees at least3 surviving seed highs, costs >=3 original m incidences. Active original degree11 outside D can only be in P, at most p. If k=|K∩support|, then

    3(n_active−p−k) <= m.

Hence m<3(11−p−k) forbids nonzero-total actual D profile under the residual degree condition, and rank threshold if r≥2 similarly. For D fully root-anticomplete p=0. We used the number of active lowered highs, not total |K|, so can lower many highs which never appear in boundary support without increasing this bound. If K empty, no residual degree condition needed (all original low). General high seed class weights need not individually equal s; high-only zero-total profiles not ruled out.

## 5. All-order total supply bound and open occurrence

Let t=#original highs, H their ORIGINAL induced graph, b shared edges, x repeat root-high incidences beyond one, y high-free roots, m=#high→degree12. Euler gives m+x=12t−2e(H)−24−2b+y. For D excludes highs, K_sep contacts from highs to D's original degree12 or repeated-root positions. Sum a'_h<=m+2x−K_sep+p. Thus sum_h(a'_h+b'_h)<=12t−2e(H)−24−b+y+x−K_sep+p. This is a useful arbitrary-size budget; good condition depends also on d_H(h). Does NOT by itself force BAD induced graph 3-colorable: surplus may concentrate on a few hubs, bad set could contain a dense critical high subgraph. If D absorbs some highs, count actual remaining d_H0, a'_h directly; not claim original Euler expression unchanged.

Next genuine global target: prove that through free-closure growth the remaining bad-supply graph becomes 3-colorable while retaining a useful profile / roots, or exploit existence of a 4-critical bad-supply core to force many exceptional source contacts and actual high absorption. This avoids continuing higher fixed numbers of original highs. The current result is a sufficient global cover mechanism for arbitrary H, not universal occurrence. No change in upper bound.
