# Global guarded-owner charge and neutral low exchanges in the joint optimum

1 Jan 2027, 20:25 UK cycle. **Universal bound remains 12.** Direct obligation: connect actual low swap failure to a single original high-excess charge, rather than counting numerous potential owners at their full degrees. Arbitrary G,H, no size cut. All guard and exchange statements below unconditional; BK is only needed for positive residual high excess, as before.

## 1. The primary high optimum removes the baseline three contacts from the damage budget

Use the actual joint optimum S_i=A_i union J_i of GLOBAL_JOINT_THREE_PALETTE_HIGH_STAR, primary maximum q(A), secondary minimum E, tertiary maximum |S|. S union three colours, R=G-S. For h in H-A write t(h)=d_S(h), a(h)=d_A(h)>=3 by primary high optimum, low contacts b(h)=t-a. Let q'(h)=(q(h)+3-t(h))_+, E=sum q', and T={h outside S:q'(h)>0}.

Define the critical-contact high set
    D={h in H-A: t(h)<=q(h)+3}.
These are exactly the high vertices where losing one S-neighbour could increase q' (undercovered or exactly saturated). If h in D,
    b(h)=t(h)-a(h)<=q(h)-q'(h).
This is the key subtraction: at least THREE contacts are already to the HIGH selected palettes and cannot be low damage resources.

Call a selected LOW vertex y guarded iff it has at least one neighbour in D. Let B be ALL such low guarded vertices across all three palettes, not necessarily independent. Then the actual number of guard contact edges satisfies
    e_G(B,D)=sum_{h in D} b(h) <= Q_{H-A}-E
(since q'=0 off D). In particular

    **|B| <= Q_{H-A}-E.**

No baseline 3|H| term: unlike counting all t(h), every guard is paid by a genuine original high-excess unit not still surviving. Define P=A union B, disjoint from T. Since every original high contributes at least one q, |A|<=Q_A, hence

    **|P|<=Q-E**,     |P union T|<=Q   (since |T|<=E).

All of this is in ONE actual global optimizer. No separately chosen root colourings and no disjointness assumption on the guard graph.

## 2. Every exactly-three-owner outside low neighbour of a surviving high meets the charged set in all three palettes

Let x be ANY original low vertex outside S that touches T, and fix any palette i. Suppose x has NO neighbour in A_i union (B intersect J_i). Then its only neighbours Y=N_{J_i}(x) in S_i are unguarded lows. Replace Y by x in S_i (other classes unchanged). Primary high objective unchanged. Removing Y can potentially collectively harm a high originally oversupplied by fewer than |Y|; need care: individual unguarded status alone does NOT exclude simultaneous damage if several removed y touch the same oversupplied high. For a SINGLETON owner this issue disappears. More generally if Y independent as it is, harm can occur only at a high h with oversupply z_h=t(h)-q(h)-3 < d_Y(h) and h misses x or misses enough compensation. The full exact swap formula is the one in GLOBAL_JOINT_THREE_PALETTE_HIGH_STAR.

Thus for arbitrary x and i the following unconditional statement is exact:
* either x touches A_i;
* or there exists a high h with d_Y(h)-1_{hx edge} > (t(h)-q(h)-3)_+, unless the exchange could not improve even one surviving target (that is, every surviving neighbour of x also touches some member of Y).
For the singleton case, if Y={y} and y unguarded, no high can suffer from removing y. Since x touches T, and y has no neighbour in T subset D, adding x strictly reduces E. If Y empty, adding x also reduces E. Hence **EVERY outside low x touching T that has exactly one neighbour in each S_i must have those three neighbours in P = A union B.** This includes every original d11/12 closed singleton candidate of GLOBAL_JOINT_RESIDUAL_NINE_CORE_ESCAPE adjacent to T. Here and below do not extend the conclusion to general x with multiple blockers in a palette.

Let M be the set of all such singleton-per-colour original low neighbours of T outside S (not only those in a selected residual core). Then every x in M has three distinct P contacts plus d_T(x)>=1 contacts in T. In the original two planar pages the bipartite graph M versus P union T has at most 4(|M|+|P union T|)-8 edges if M nonempty. Thus
    3|M|+sum_{x in M} d_T(x) <=4(|M|+|P union T|)-8,
and

    **sum_{x in M}(d_T(x)-1) <= 4Q-8** (if M nonempty).

This is a single original high budget on repeated residual-high contacts at all exactly-three-owner low vertices. It does not by itself bound |M|: the case d_T(x)=1 everywhere costs no excess in this count.

## 3. Neutral low singleton swaps and their simultaneous supply

Let C be all original degree11/12 closed singleton-per-colour candidates from the union U of actual residual 9-critical cores (previous note). Every incidence of a candidate x to an unguarded low singleton owner y admits the actual swap x into S_i and y out. Removing just y cannot increase q' anywhere because y has no neighbour with t<=q+3. Adding x can only help. Primary unchanged, so secondary optimum forces E exactly unchanged. Cardinality unchanged, hence both S and its swapped variant are GLOBAL joint optima for the first three objectives. These swaps are reversible inside the tied optimum, not mere feasible three-colourable deletions. In particular x cannot touch T (or E would strictly decrease).

Every candidate owner y (low) has at least two contacts in the other colour classes by previous owner saturation. If guarded, it has at least one additional high neighbour in D outside S, different from all candidate vertices (original low). Consequently at most d_G(y)-3<=9 candidate incidences. By section1, TOTAL guarded low singleton incidences over ALL C and palettes obeys
    **number <=9|B|<=9(Q_{H-A}-E).**
Sharper <=8 for each original d11 guarded owner, but coarse coefficient9 suffices. This is a single paid budget, not per residual core. We may use all-core U and geometrically safe owners from the preceding note: all unsafe low owner incidences <=2|W|. Thus the count F_neutral,safe of actual closed singleton low-owner incidences that both preserve all three objectives AND rule out every replacement residual 9-critical core disjoint from U obeys

    **F_neutral,safe >= 3|C| - (12|A|+Q_A) -2|W| -9(Q_{H-A}-E).**

This bound may be nonpositive; no assertion of actual existence without further global estimates. It is strictly more precise than charging all low owners of surviving obstruction at their original degree, and specifically distinguishes secondary-compatible moves from moves that might worsen E. If a safe unguarded swap occurs, new optimum may permit optimizing additional tie-breakers or a finite maximal exchange history.

For any unguarded owner y, its C-private candidates in ONE palette need not be a clique by the earlier naive two-at-once argument: removing y is a SINGLE deletion, however, so no collective-loss issue; two nonadjacent candidates x,z sharing sole S_i owner y could simultaneously replace y. Primary unchanged, E cannot increase, |S| increases. Therefore their induced set IS a clique. This count includes unguarded owner y itself as an additional clique vertex; no K9 bound gives at most7 candidates (at most6 if no-low-K8 theorem accepted since all original low). Thus any nonclique singleton candidate fibre forces an ACTUAL guarded low owner, not only an abstract missing Hall property.

## 4. Exact limitations

The guard-charge inequality uses all residual high vertices, not just a particular core, and cancels their baseline three high-owner contacts. It supplies a common paid set P of size <=Q-E and an exact reversible neutral-swap family. It does not imply the safe-neutral count is positive, or that an arbitrary simultaneous exchange of several unguarded owners is harmless (multiple removed contacts can exhaust high oversupply). For true multi-owner exchange use the earlier exact capped-coverage inequality, not a false additive guard argument. Next universal obligation: force a jointly optimal safe neutral swap with impossible return support, exploit low singleton neighbours of T having all three owners in P, or identify an actual obstruction making these bounds unavoidable. The graph may have few singleton neighbours of T and convex guard incidence can be shared. No full contradiction, bound remains 12.
