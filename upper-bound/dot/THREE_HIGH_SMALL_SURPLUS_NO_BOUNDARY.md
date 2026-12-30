# No nonzero affine boundary invariant in the small-surplus four-high case

30 Dec 2026. Conditional on owner BK9 and no-low-K8. **Global all-order exclusion of ANY full-payment region absorbing one high and retaining an actual nonzero exterior affine profile**, for four-high K4 with small high-incidence surplus. Not merely a bound depending on the size of region or high excess. Combines EXACT_BOUNDARY_CLASS_BK, BK_AUGMENTED_BOUNDARY_RANK and sign-compensation augmentation.

Let G be hypothetical minimum biplanar non-11-colorable with exactly four original highs K4, completed to triangulations with b shared edges. Let y=#degree11 roots adjacent to no high, m=total original high-to-degree12 edges, x=total extra high incidences at degree11 roots beyond their first (for roots with >=1). Then

    m+x = 12−2b+y = S.

Assume S<=21, equivalently y<=9+2b. Let D be any full-payment region containing exactly ONE original high and let w be any actual affine exterior profile. Then **w=0 identically**. In particular if any retained profile has nonzero total s, or any zero-total profile has an active boundary vertex, the region pays. D may be arbitrarily large and grown by arbitrary valid mechanisms.

## Proof

Exterior highs are triangle K3. Exact class theorem forces every high weight=s, every active ordinary vertex adjacent to ALL three highs, and ordinary total=8s. Let C be common ordinary neighborhood of those three exterior highs (all original low). Every degree11 vertex of C consumes at least2 surplus x; every degree12 vertex consumes at least3 surplus m. Thus

    2|C| + (#degree12 vertices in C) <= S.          (1)

In particular |C|<=10. Any nonzero-total profile would require >=11 active ordinary vertices by BK_AUGMENTED_BOUNDARY_RANK (three seeded maximal sets leave R on lows, active degree<=8). Hence s=0, high weights0, all nonzero weight support A ordinary in C.

Every active u must have current H-degree>=10 and <=11; it loses all three high neighbors, and nonzero I8 weight in any seeded residual R requires degree>=7 (recolor one vertex otherwise). More generally in any such R with s=0 and u active, u must have at least 10−d_R(u) NONADJACENT opposite-sign active vertices. Proof: if count <=9−d_R(u), append edges from u to all of them. Each other endpoint has degree<=8, since every active ordinary vertex lost 3 high neighbors from current<=11. Star preserves maxdegree<=9 and K9-free (a new K9 needs original K8 after deleting u). BK9 gives proper8coloring of augmented R, where u cannot share color with ANY opposite-sign vertex. Its class's weight hence has its nonzero sign, contradicts actual I8 total0. This proves opposite-sign nonneighbor bound.

If an active u has d_H(u)=10, earlier exact-class second-neighbor lemma forces all SEVEN ordinary neighbors of u to belong to C: otherwise choose a missed-high seed class containing such a neighbor and lower u residual degree to<=6. Thus d_R=7 and u requires at least 3 opposite-sign nonneighbors, which are also in C. Including u gives |C|>=1+7+3=11, contradiction. Thus every active u current d_H=11, necessarily original degree12 with exactly ONE D contact.

If such u had all EIGHT of its ordinary neighbors in C, then d_R=8 and requires at least2 opposite-sign nonneighbors in C, again |C|>=1+8+2=11. Hence every active u has some incomplete ordinary neighbor, which can be seeded in a missed-high class. u loses that neighbor as well as three highs, so d_R<=7, and nonzero weight requires exactly7. Opposite-sign nonneighbor bound now forces at least THREE opposite-sign nonneighbors for EVERY active u (the nonadjacency is actual G, and all active vertices survive every sequence). Consequently |A|>=6.

Since |C|<=10 and u lacks at least3 ordinary neighbors among C−{u}, its 8 ordinary neighbors include at least 12−|C| >=2 outside C. By EXACT_BOUNDARY_CLASS_BK's second-neighbor lemma, these incomplete neighbors all miss exactly same high and form a clique (if two could be seeded simultaneously, u would have residual degree<=6). In particular they are original low with exactly TWO exterior high contacts, so charge at least1 surplus each (degree11 contributes >=1 to x, degree12 contributes >=2 to m). Also a clique of incomplete neighbors has size at most5 (with u and the other two highs, any six form K9), hence u has at least3 ordinary neighbors IN C.

If |C|=6, A=C, sign groups exactly3 each, every active u nonadjacent to all three opposite vertices and has at most2 ordinary C-neighbors (same sign), contradict >=3. So |C|>=7. For any one active u, charge its >=12−|C| incomplete low neighbors OUTSIDE C, in addition to (1). All active originals degree12, hence at least |A| extra cost over base 2|C|:

    S >= 2|C| + |A| + (12−|C|)
      = |C|+|A|+12 >= 7+6+12=25.

Contradiction to S<=21. QED.

Note zero-total part actually shows no nonzero profile whenever |C|<=10 and S<25; nonzero-total part requires |C|<=10 since support≥11. At S>=22, C may reach11 and argument above does not automatically extend. Do not infer all profiles vanish at S<=24 without new analysis.

## Important applications

* **Every full-payment high cone with nonzero-total profile now pays under S<=21**, irrespective of q, rim length, growth size, or whether it swallowed max-degree high. In particular saturated high-hub Gallai cones with >=2 extractable components (global total r−1>0) contradict, no need all selected roots unique to h. This strengthens HIGH_HUB_GALLAI_ROOT_CONES.
* Any clean wheel or other nonzero-total affine region grown by arbitrary zero-target closure and absorbing one high pays whenever y<=9+2b, irrespective of q. This is stronger than the earlier individual per-high degree/weighted profile bounds in this surplus range.
* Even zero-total internal block differences now have IDENTICALLY ZERO boundary rows in any hypothetical full-payment equality cone. Thus any two private vertices of same Gallai block in such a cone are true twins (their profiles e_u−e_v are valid and all exterior adjacencies identical; their internal neighborhoods agree if both noncut). A leaf clique with >=5 private vertices is excluded by unconditional true-twin theorem. A leaf clique K5 with 4 private true twins also excluded in four-high case via spare palette and Theorem16. For K4 leaf with 3 private twins, if only unique h high contacts and another common degree11 cutvertex, excluded by true-twin triple lemma. This does not automatically eliminate all full-payment cones with zero boundary profiles: singleton component profiles and other structures need separate check.
* The statement is about **actual exterior boundary profile**, not internal profile rank. An equality cone whose every retained total is zero can still have nontrivial internal profile kernel, and must be handled structurally, not declared reducible just because weight map zero.

The remaining hard occurrence question is forcing a full-payment region to absorb h (or lowering a high via common-color root batches), especially when many roots high-free or the original high graph is not K4. No universal proof.

## Strengthening: conclusion valid for S<=24 (y<=12+2b)

The preceding proof covers |C|<=10 even when S<25. It remains to treat |C|=11 or12; larger impossible by (1). Use hereditary biplanar Euler on C plus the exterior high K3:

    e(C)+3|C|+3 <= 6(|C|+3)−12,
    e(C) <= 3|C|+3.                            (E)

If |C|=11, at most two are original degree12. If |C|=12, ALL vertices C original11. Active u always current H degree10 or11 (otherwise residual degree<=6); d_H=10 implies all seven ordinary neighbors in C. Call these tight. Only original low12 with exactly1 D contact can be slack (d_H=11).

For |C|=11, EVERY slack active u has at most ONE incomplete ordinary neighbor (outside C). Otherwise second-neighbor lemma says two or more incomplete all miss exactly one high and form clique, so each has two high contacts and costs at least1 surplus OUTSIDE C. But existence of slack already costs one extra in C, leaving S−2|C|−(#degree12 in C)<=1. Thus each active has d_C(u)=7 (tight or slack with one incomplete) or8 (slack no incomplete). For d_C=7, choose seeded sets giving residual degree7 (if slack seed its sole incomplete neighbor with a missed high). For d_C=8 residual degree8 always. All seeded colorings restrict to same invariant and all active survive.

### Nonzero-total profiles

By BK_AUGMENTED_BOUNDARY_RANK active support n_A>=11; if n_A=11 its weights are ten s and one -2s and exceptional vertex b needs >=5 nonneighbors in A when residual degree7, >=4 when residual degree8 (star augmentation). For C11 all active, b has d_C>=7; if d_C=7 its actual A-nonneighbors only3, if d_C=8 only2, contradiction. For C12,A11 all tight, d_C=7 and at most one inactive C vertex, so d_A>=6 and nonneighbors<=4<5, contradiction. If C12,A12, all active tight, e(C)>=42>39 by (E). Thus no s!=0.

### Zero-total profiles, C11

Each active vertex u has at least 10−d_R opposite-sign nonneighbors in C by star augmentation. The above choice gives d_R=d_C=7 or8; number of ALL C-nonneighbors is exactly 10−d_C. Hence every active u is adjacent to every inactive C vertex and to every other active vertex of SAME sign. Sign groups form cliques. In any proper8coloring R with zero class weights, each color containing active must contain exactly one positive and one negative (since same sign vertices adjacent). Thus sign group sizes equal r, and r>=3 because there is a tight active (at most2 slack and support>=4), requiring three opposite nonneighbors. Also total2r<=11 -> r<=5.

All active C degrees at least7, same-sign edges total r(r−1), and edges to 11−2r inactive total 2r(11−2r). Sum active degrees at least14r gives

    e(C) >= (14r + 2r(11−2r))/2 = 18r−2r^2.

For r=4,5 this is40>36. Hence r=3; same-sign+inactive edges alone already 6+30=36, yielding by (E) **no cross-sign edges, inactive independent, every active d_C=7**. At least one sign group has two tight vertices a,b (at most2 slack overall). Choose any two opposite vertices c,d with residual spare2: if >=2 tight use them; if opposite group has two slack, choose one tight and one slack, seed the latter's sole incomplete neighbor so its residual degree7 (its existence follows d_C7,d_H11). Both a,b tight always residual degree7.

Append four edges a-c,a-d,b-c,b-d. Maxdegree<=9. Any new K9 would include a or b, whose original ALL residual neighbors lie in C (tight), and new edges in C, so whole K9 contained in C. But new induced C clique number<=7 (six active total plus at most1 inactive), hence no K9. BK9 gives 8-coloring. Now both a,b must share their color with the same third opposite vertex (all other opposite forbidden by added edges), impossible since a,b adjacent. QED C11.

### Zero-total profiles, C12

All C original degree11, hence active tight, each has7 ordinary neighbors all in C, and requires>=3 opposite-sign nonneighbors by star. Since each has 11−7=4 C-nonneighbors, at most ONE non-opposite nonneighbor (within its sign or inactive). Both sign groups >=3, support size n_A=r>=6. For inactive count k=12−r>=1, each active has at least k−1 inactive neighbors, so

    e(C) >= [7r + r(k−1)]/2 = r(18−r)/2.

This excludes r=8,9,10 by (E) e(C)<=39. If r=12 all active degree7 -> e>=42 impossible. If r=11, sum active degree77; e(C)<=39 implies at most1 active-inactive edge and hence at least38 edges inside A, whereas (E) on A (adjoin high K3) bounds e(A)<=36. Impossible. Thus r=6 or7.

If r=7 sign sizes3,4. Every vertex of larger group requires all3 opposite vertices nonadjacent; no cross-sign edges. Hence at most 3+6=9 edges within A, and from sum active degree49, e(C)>=49−e(A)>=40>39. Impossible.

If r=6 signs3,3, again no cross-sign edges. Each sign group misses at most1 non-opposite neighbor, hence each vertex has same-sign degree>=1, so choose an adjacent pair a,b on one sign. All six active degree_R7. Add four edges from a,b to two opposite vertices c,d, leaving third opposite not joined. Maxdeg<=9. Any new K9 lies in C by tight centers' neighbors. Before addition, e(A)<=6, sum active degree42, so edges among inactive <=39−(42−e(A))<=3, clique number inactive<=3. Added edges yield clique number on A<=4 (within signs at most3, cross edges only selected K2,2), thus maximum entire C<=7, no K9. BK9 colors, both adjacent a,b forced same remaining opposite color, impossible.

All cases done. Hence **no nonzero boundary profile at S<=24**. This includes y<=12+2b, appreciably more than all-roots-high-adjacent case. The argument uses finite small numbers of common-high-neighbor vertices forced by the GLOBAL incidence budget, not any finite bound on G or D. Still need force a full-payment region with high absorption and active profile; universal Earth–Moon bound remains unchanged.

## Further extension to S<=25 (y<=13+2b), with equality cases checked

For S=25, |C|<=12. Zero-total case |C|<=10: previous derivation S>=|C|+|A|+12>=25 forces equality |C|=7, |A|=6, all six active original low12, sole inactive C low11, exactly five incomplete outside neighbors all original low11 with exactly two high contacts, exhausting total surplus. Both sign groups size3 and mutually cross-nonadjacent by opposite-compensation test, and each active has >=3 neighbors in C, so it is adjacent exactly both same-sign vertices plus the sole inactive. Every active thus has 8−3=5 incomplete ordinary neighbors. Equality in surplus forces the SAME five incomplete vertices for all actives (any extra would cost surplus); these five form clique and see same two exterior highs by second-neighbor theorem. Two adjacent same-sign actives + five incomplete + two highs form K9, impossible. Nonzero total cannot arise with |C|<=10.

For |C|=11 there may be at most THREE original low12 in C. If zero-total and at least two low12 in C, remaining outside surplus <=1; every slack active has at most one incomplete neighbor (two would each see two exterior highs, cost >=2). Thus d_C>=7 and each active adjacent all same-sign and all inactive, as S<=24 proof. If C contains exactly one low12, at most one slack active; it can have at most two incomplete neighbors (three cost>=3 out of remaining <=2). Then d_C>=6, and by seeding one incomplete if present residual degree7, requires>=3 opposite nonneighbors. Hence at most one non-opposite C-nonneighbor for sole slack. Every other active tight adjacent all same-sign and inactive. Sign groups therefore still cliques (there is at most one slack total), equal sizes r. Total active C degree>=14r−1, inactive-contact edges>=2r(11−2r)−1. Thus e(C)>=18r−2r²−1; r=4,5 impossible as >=39>36. r=3, cross signs all nonedges (at least one full sign group tight). e(A)=6, inactive edges at most1 (since sum active degree>=41 -> e_AI>=29 -> e(A)+e_AI>=35). Choose two tight active vertices from one sign and two tight targets from other (possible with only one slack), add K2,2 edges to force same remaining opposite color. New K9 would be in C and impossible since inactive clique<=2 and active clique at most6. Contradiction.

If >=2 low12 in C, earlier r=3 argument indeed still holds; all active d_C7 and cross signs nonedges, inactive independent. If opposite targets contain at least one tight, choose two targets with degree7 (seed one slack's incomplete neighbor if needed), as earlier. Only new issue all THREE on opposite sign slack (and selected centers other sign all tight), hence exactly three low12 in C, outside surplus budget ZERO. Their sole incomplete ordinary neighbors cannot all be mutually unseedable in pairs: if any pair coincide, seed common; if they can miss different high labels, seed to those distinct classes; if distinct and both miss same high but independent, seed together. If no pair can be seeded, all three distinct, each missing exactly same single high and pairwise adjacent. Then they each see two highs, cost at least1 outside surplus, impossible. Thus choose two opposite slacks simultaneously seeded through their incomplete neighbors; both residual degree7. Add K2,2 and contradiction as before. Note no claim ordinary neighbors individually have surplus0 when they see fewer highs; only if unseedable pair forces TWO high contacts.

For |C|=12 at most one original low12, outside surplus <=1 (zero if one). If sole slack exists, multiple incomplete (>=2) costs >=2, impossible. Thus every active d_C>=7. Each tight has at most1 non-opposite nonneighbor (4 nonneighbors, at least3 opposite); sole slack d_C7 via seed gives same, or d_C8 implies at most1 non-opposite (3 nonneighbors, at least2 opposite). Same bounds r=|A| between6 and7 by (E) as before (r=12 all degree>=7 impossible). For r=7, sign groups3,4, cross-sign edge possible only if vertex of larger group slack with d_C8 (all tight larger group must miss all three opposite); at most one such edge. e(A)<=9 normally or<=10 with such slack. Sum active degree>=49 normally, >=50 if such edge, giving e(C)>=sum active degree−e(A)>=40 contradiction either way. For r6 groups3 each, every cross edge forbidden by one tight endpoint (at most1 slack total), so no cross, e(A)<=6, inactive edges<=3 since degree sum>=42. Select adjacent tight pair from sign without slack, two tight targets in other, force remaining opposite, earlier K2,2 augmentation safe.

Nonzero total with C11,A11: exceptional opposite-sign vertex b must have d_A<=5 if d_R7 (needs>=5 nonneighbors) or <=6 if d_R8 (needs>=4). Tight d_C7 impossible. Slack with no incomplete d_R8 has d_C8 impossible. Hence slack with incomplete, can seed to residual7, must d_C<=5 so >=3 incomplete ordinary neighbors. These miss one high each and cost>=3 outside surplus; plus slack extra1 and base22 gives >=26 contradiction. For C12,A11, at most one slack; if slack exists d_C>=7 (outside budget0), requiring at least5 nonneighbors in A fails as d_A>=6; if no incomplete d_C8 even worse. C12,A12 all active d_C>=7 violates Euler.

Thus **S<=25 (y<=13+2b) still excludes any nonzero affine exterior profile after one high absorbed**. We deliberately stop at this checked bound; S26 allows |C|=13 and other cases requiring new work. No universal proof.

## Nonzero-total-only extension to S=26

Zero-total case S26 remains open, but nonzero-total profiles can still be excluded. |C|<=13, only cases C11,12,13. For C11 support11 and exceptional -2s vertex b: tight impossible; slack needs >=5 nonneighbors if incomplete (d_R7 seeded), so d_C<=5 and >=3 incomplete. Since each costs >=1 (two high contacts via second-neighbor lemma), S=26 forces exactly one low12 in C (b), exactly3 incomplete, d_C(b)=5. Thus b has exactly5 nonneighbors in A, all other active tight. For ANY chosen two of these five, add star edges from b to them in residual with d_R(b)=7 (seed one incomplete), retaining Δ<=9 and K9free. Then b must share color with all remaining THREE positive-s candidates (exceptional profile requires 3 s partners). Hence any triple among five is independent, so all five pairwise independent. But each is tight d_C7 in C11, cannot have five nonneighbors in C (other four candidates plus b), contradiction. C12 case at most2 original low12; every slack active has at most1 incomplete because outside budget <=1 if any slack. For support11 exceptional d_C>=7 (A-degree at least6), impossible; support12 all active d_C>=7 violates Euler.

C13 at S26 all C original low11, all active tight d_C7. If support13, e(C)>=45.5>42 by (E). If support12, active degree sum84, e(C)<=42 forces no active-inactive edges; then e(A)=42>39 by (E) on A12. Thus support11, with ten s one -2s at b. The latter requires >=5 nonneighbors in A; since d_C=7 and only two inactive vertices, its five total nonneighbors in C must all be in A (both inactive adjacent b, d_A=5). Again star to arbitrary two of these five forces remaining three positive candidates to share b's color. Thus candidates form independent set X of size5 in C. Each candidate tight d_C7 and nonadjacent other four candidates plus b, so is adjacent ALL seven remaining vertices W=C−(X∪{b}). Also b adjacent all W. W cannot be clique (would form low K8 with b). Append a 5-cycle on the independent X in any seeded residual R, every candidate d_R=7 -> degree9 (no other changes). Any new K9 contains a candidate and hence lies in C (tight original residual neighbors all C, added edges C), and would require two adjacent candidates and all seven W (cycle clique number2, b nonadjacent X). Impossible since W not clique. BK9 colors augmented R, but now X has independence number2: b cannot share with required three positive candidates. Contradiction.

Thus nonzero total profile impossible through S=26; no-active-profile theorem for s=0 still proved only through S=25. These are global incidence thresholds, graph order unrestricted.
