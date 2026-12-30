# Use stationary high-free wheel to subsidize a four-high root batch

30 Dec 2026. **New arbitrary-order hybrid high-removal criterion**, conditional BK9 plus standard Gallai characterization (no-low-K8 if allowing arbitrary clique endblock sizes). Rather than extending x+y incidence enumeration, use one high-free root's free region to LOWER a high and pay the region simultaneously with the root batch. Holds for arbitrary original high degrees, arbitrary order. This directly links previously separate wheel and high-hub mechanisms.

## Setting

Hypothetical edge-maximal minimum biplanar G, original highs induce exactly K4. Original degree11 roots have t high neighbors, x=sum_{t>=1}(t−1), y=#t0, b shared completed-triangulation edges; m high→degree12 incidences, m+x=12−2b+y.

Suppose there is a degree11 high-free root a with all neighbors low and clean separated layer links: an induced even cycle E length ell=4 or6 on one page, induced odd cycle O length 11−ell>=5 on the other, no shared spokes or union chords/cross contacts. By RAINBOW_BIPARTITE_PALETTE_COST §10, this is AUTOMATIC if its entire neighbor union is triangle-free; RAINBOW_LOCK_TWO_LINKS gives all neighbors original degree12. Let W={a}∪E be the clean even wheel. Assume W is **stationary**, i.e. after deleting it every exterior vertex has current degree>=11. Therefore W is anticomplete to all other original degree11 roots. Put k_h=#neighbors of original high h in W (all rim contacts), K=sum_h k_h. All these contacts are included in m, so K<=m.

## 1. At least ell+2 high contacts to stationary W

In the page where W is the wheel, every rim edge has a triangular face across it opposite center a. Its outer apex lies outside W and O (rim induced and no cross links), and has two W neighbors, so MUST be original high by stationarity. A high with k_h rim contacts covers at most k_h−1 such outer faces: if k_h<ell, its rim contacts induce a proper-subset forest of the cycle; if k_h=ell, it cannot be apex of ALL ell outer faces, since together with W this would form a rim bipyramid with ALL its triangular faces already faces of the full page, forcing G to have exactly ell+2 vertices (contradicts min degree11). Thus at least TWO distinct high apices, and

    K >= ell+2.                                        (W)

No edge-disjoint assumption: count actual incident union edges, each page apex uses edges that are present. Separate stationary W's in this high-free family are disjoint: any overlap of rims makes one original degree11 center adjacent to the other W, forbidden by stationarity. Hence r such wheels consume at least6r distinct high-to-degree12 incidences, so 6r<=m. In particular if ALL y high-free roots have stationary clean separated wheels then y<=2 (6y<=12−2b+y−x). If y>=3 and every high-free root has triangle-free neighbor union, at least one of their clean wheels is genuinely nonstationary. This is a global all-order occurrence dichotomy, not proof that nonstationarity pays.

## 2. Remove W to subsidize lowering h with unique roots

For high h let T_h consist of its original degree11 neighbors seeing NO other high. Set a_h=m_h+#its repeated-root neighbors, b_h shared high-to-nonhigh separator incidences. Then |T_h|=q_h+9−a_h, q_h=d_G(h)−12. Prior FOUR_HIGH_UNIQUE_ROOTS_EXCLUSION shows number of T_h components <=a_h+b_h, sum_h b_h<=b, apart from all-high/all-T layer-link exception already directly reducible (m_h=0,T_h connected and trim<=6).

Let L_h be total trimming cost that makes every nonempty retained Gallai T_h component have NO whole-block partition, as GALLAI_COMMON_COLOR_HIGH_REMOVAL. If every such component has an admissible trim costing at most c (0 for nonpartitioned, c=1 for forests, c=2 for edge/triangle/odd leaf block, c=6 generally), then L_h<=c(a_h+b_h). W anticomplete to all T_h.

Delete D=W∪T'_h (trimmed root batch). h now has current degree

    d_h(H') = 3+a_h+L_h−k_h.

So h is lowered to<=12 whenever L_h<=9−a_h+k_h, guaranteed by

    (c+1)a_h+c b_h−k_h <=9.                            (L)

The high contacts of W directly subsidize trim budget. Remaining other three highs seed independent classes as usual.

## 3. Pay W and T'_h from same three reserved classes

All ordinary boundary vertices of T'_h or W have current degree<=11 after deletion. Lowered h may have degree12 but it sees ALL three high seeds, so forbidding classes at h costs no additional degree loss (as MULTI_LABEL_GALLAI_ROOT_BATCH). Choose one of the three remaining high vertices z as first reserved class. All retained unique-h roots avoid z. Extend the first seed to a maximal independent set excluding ALL ordinary boundary vertices of T'_h and W (and any additional later seeds specified below); then extend the second and third seed sets successively as usual. Remaining graph has max degree<=9: ordinary excluded boundary vertices lose one neighbor in each of the next two sets, others lose one in each of three, and h loses all three high seed neighbors. It is biplanar K9-free, so BK9 gives 8 colors. Each retained Gallai root component has the first color available everywhere and no whole-block partition, hence colors. Because T'_h and W anticomplete, their restorations independent.

There are TWO ways to pay W:

**Exact common-color mask.** In the first reserved class, only seed z among original neighbors of W can occur: ordinary W boundary deliberately excluded, other two highs reserved later, h adjacent to z. The center a has no high neighbor, so first reserved label c available at center. On rim it is available at EXACTLY ell−k_z vertices. In any locked wheel list system every center-list color must appear EXACTLY twice on rim (WHEEL_AFFINE_INTERACTIONS, generic-label affine identity). Thus W extends if

    k_z != ell−2.                                      (M)

No need z nonadjacent to entire W; in particular k_z=0 pays. Additional outside slack also pays W.

**Duplicate at center.** Otherwise pick two NONADJACENT O vertices u,v with neither adjacent to some other remaining high w. Use w as seed in second class together with u,v, and choose first high z distinct from w; all retained T'_h unique-h roots avoid either. In first class extension preserve these extra second seeds (already excluded as W boundary). All degree budgets unchanged. Second class independent by compatibility. Its label repeats among center a's exterior neighbors u,v, so W has a surplus color at center, paying W. Common first label still pays all root trims. If neither of the two root pairs compatible with a given high w, then its nonneighbors in O form a clique (at most2 in induced odd cycle length>=5), hence w has at least |O|−2 neighbors there.

In particular BOTH payment options cannot fail for EVERY choice of first/second high if m<=20. Indeed failure of M for all three remaining highs means k_z=ell−2 for each, hence K>=3(ell−2). Failure of compatible pair for all three means they send at least3(|O|−2) additional high-to-degree12 incidences into O, disjoint from rim contacts K. Thus

    m >= K+3(|O|−2) >= 3(ell+|O|−4) = 21.

More general sufficient condition for the pair option alone: m−K<3(|O|−2). Either option is a valid simultaneous 11-coloring after (L). No arbitrary assumptions about root mask compatibility.

## 4. Global incidence condition, no finite extra-root scans

Since each repeated root with t>=2 counts t in sum a_h and t<=2(t−1),

    sum_h a_h <= m+2x = 12−2b+x+y.
    sum_h ((c+1)a_h+c b_h−k_h)
        <= (c+1)(12−2b+x+y)+c b−K.

If this is <40, one of four h satisfies (L), with NO graph-order restriction. In symbols,

    K > (c+1)(12−2b+x+y)+c b−40.                       (G)

Together with m<=20 (or the weaker explicit compatibility conditions in §3), G cannot be a counterexample.

For c=2 (every partitioned root component has a leaf block edge, triangle or odd cycle, so trim<=2), condition simplifies to

    K > 3(x+y)−4b−4.                                  (G2)

Under G2, since K<=m=12−2b+y−x, one obtains 2x+y<8+b. Consequently m<=19−b−3x<=19, so the required W payment criterion m<=20 is AUTOMATIC. Thus **G2 alone excludes the stated all-order four-high configurations**. In particular x+y=3 with at least one stationary clean high-free wheel and all relevant root components of cost<=2 is excluded, since K>=6>5. More broadly if wheel contacts K are larger, G2 excludes an interval of higher exceptional-root budgets without incrementing finite cases. For c=1 (forest roots), G is K>2(x+y)−3b−16, with m<=20 or compatibility. This can cover significantly larger x+y when the wheel touches several highs.

The new contribution is a mechanism using the very high-free roots that made earlier unique-root budget weaker: their wheel contacts remove high-to-degree12 incidences, and a single reserved color can pay the wheel as well as a Gallai batch. No bound on graph order/q_h, no local incidence enumeration.

## 5. Next steps and limitations

If all high-free roots clean and y>=3, at least one wheel nonstationary by §1; the new criterion also exploits any stationary wheel that DOES exist. Need handle when every high-free wheel grows, or when root neighborhoods have triangles, plus expensive Gallai leaf cliques (c>2) without reverting to larger x+y case scans. Potential extension: replace W by arbitrary-size nonstationary partial/full-payment region with compatible reserved-color profile, count high incidence k_h and degree losses from extra nonroot vertices, and exploit exact boundary masks to pay it simultaneously. Cannot simply delete general full-payment regions and assume they all receive duplicate or missing color. Multiple stationary wheels may have actual rim-to-rim cross edges, so do not combine their k_h until showing simultaneous payment (one common label may be blocked by other restored wheels). Universal bound remains12.

## 6. MUCH stronger separator reduction: W contacts do not split unique-root runs

The preceding G used r_h<=a_h+b_h, overcounting W separators. Stationarity gives NO edges between W and ANY outside degree11 root. In the cyclic link of h, every W-neighbor position, like every other high position, must have both consecutive link neighbors OUTSIDE T_h (a T position would be adjacent to W or another high by the facial triangle). Thus W neighbors are **strong separators** that cannot start or end any T-run.

Put a'_h=a_h−k_h and b'_h=#shared high-to-ordinary-separator edges not touching W (so 0<=b'_h<=a'_h, sum b'_h<=b). Nonhigh separators outside W have a'_h occurrences plus b'_h shared repetitions. Each T-run begins after one of these ordinary positions. If one page all T, the other contains all strong separators. If any ordinary separator occurs on that other page, a cyclic transition ordinary→strong exists (a strong cannot touch T), which uses an ordinary position NOT starting a T-run and pays for the all-T component. If all other positions strong, there are no ordinary separators, and T is connected (one all-T link). Two all-T pages impossible since h has other high neighbors. If T empty use component count0. Therefore

    #T_h components <= a'_h+b'_h

except the direct all-T/all-strong case with a'_h=0 and one connected component (always trim<=6). This proof is identical in spirit to high separator count but exploits the new W anticompleteness. h after deleting W plus trimmed roots has degree exactly 3+a'_h+L_h. We may therefore use the full previous root-mask machinery with **effective surplus a'_h,b'_h**, and the effective high→degree12 incidence multiset outside W has total m'=m−K (W vertices cannot occur in any T boundary). No new global orders scanned.

### General trimmed-component consequences

If trim per component<=c, the strengthened sufficient condition is

    (c+1)(12−2b+x+y−K)+c b < 40.                        (G')

This is MUCH weaker than previous G, because W contacts reduce BOTH degree and component budgets. For c=2, G' says x+y−K<(4+4b)/3 (so for b=0, x+y<=K+1). With W payment as §3 (automatic m<=20 or explicit pair/mask compatibility), this closes all-order cases far beyond x+y=3 under cheap-block hypothesis. E.g. b=0, ell4 with K>=6, x+y<=7 and m<=19 satisfies (G', payment). For c=1, x+y−K<8+3b/2.

For arbitrary Gallai blocks, if

    K >= x+y+5−b,                                      (G'')

then sum_h(a'_h+b'_h)<=7, so some hub has a'_h+b'_h<=1. Its T has at most one component (including exception), trim<=6 fits L<=9−a'_h (a'_h<=1). Moreover m−K<=7−b−2x<=7 <3(|O|−2), so W pays via compatible O pair regardless of mask. Thus all blocks excluded for this entire arbitrary-order range, no finite check.

## 7. All Gallai block sizes at x+y<=3 with one stationary clean high-free W

We can remove the cheap-block assumption entirely even when G'' misses the budget. This is NOT a generic x+y=3 finite extension: uses stationary W's strong-separator and simultaneous-payment mechanism. Prior x+y<=2 already closed without W. In the present case y>=1, x<=2, m=12−2b+y−x<=15−2x−2b.

If ell=6 then K>=8 by W, hence sum_h(a'_h+b'_h)<=15−b−K<=7, so direct one-component trim, W compatible pair. Likewise ell4 with K>=8. Otherwise ell=4, K>=6, m'=m−K<=9−2x−2b and sum_h(a'_h+b'_h)<=9, so choose h with r'=a'_h+b'_h<=2 (exception direct). If r'<=1 direct trim. If T_h has <=1 component, trim<=6 fits L<=9−a'_h, W payment §3. Thus only TWO components need handling, a'_h<=2, trim budget>=7.

Use the same private-block asymmetry facts as FOUR_HIGH_UNIQUE_ROOTS_EXCLUSION §2: expensive partitioned component has leaf clique private set P of size>=3 (K7 whole block use up to6 private vertices); nonconstant ordinary outside adjacency pool U nonempty, equal-cardinality patterns with multiplicity<=2, so |U|>=2, and if |U|=2 trim cost<=4. W anticomplete to all degree11 roots so none of W occurs in U. The argument uses the already stated no-low-K8/true-twin lemmas, not new finite classification. A cheap component trims at cost<=2; expensive general<=6. Incompatible means ordinary U vertex sees ALL THREE remaining highs, compatible has at least one available high seed label.

**Incompatible pool has at most TWO vertices at chosen h.** If x=0, all incompatible vertices original low12, each costs>=3 incidences in m'<=9. Three would force m'=9 entirely spent on three vertices seeing exactly the other 3 highs, no incidence at h; hence a'_h=0, not the r'=2 case. If x=1, m'<=7 allows <=2 low12, no repeated root sees3 highs. If x=2, m'<=5 allows <=1 low12 and at most1 repeated original root sees all 3 remaining highs. High-free roots never incompatible. Thus every incompatible-only expensive component has U exactly2 and trims at cost<=4.

Pay the two components:
* If neither needs a compatible mask and total trim<=7, trim both. This covers cheap/cheap and cheap/incompatible.
* If both expensive incompatible-only, trim one cost<=4 and pay the other by residual edge between its two incompatible asymmetric vertices (as in FOUR_HIGH_UNIQUE_ROOTS_EXCLUSION). They survive all three seed sets, each has at least one retained-D contact, so one added edge fits residual max degree<=9. Lowered h has residual degree<=a'_h+4<=6; other residual vertices original low so no original K8 by Theorem16. Adding one edge cannot create K9 (would contain K8 after dropping an endpoint). BK9 colors augmented residual. Private lists of untrimmed clique cannot match because its two exclusive residual neighbors have distinct colors. W payment by common z or compatible pair, as §3.
* Otherwise there exists a compatible expensive component; choose one representative u in its asymmetric U and any seed j to which u is not adjacent. Retain this component, pay by exact j-mask: seed u together with high j and exclude all its other ordinary boundary vertices from j. Trim the other component at cost<=6. Use common absent label z distinct from j for trimmed component. List-degree budgets valid: every forbidden label at any original low vertex costs at most one per retained region it contacts (W excluded first label too, one per actual W contact). Lowered h already sees all seed highs. Residual max degree9, no K9, BK9.

It remains ONLY to pay W concurrently with the masked component. Since m'<=9 and O has length7, we can choose an O nonadjacent pair compatible with some seed OTHER THAN the mask seed, avoiding u, possibly switching u's mask label. Proof: attempt each of the two remaining high labels k≠j. If either has an O nonadjacent pair avoiding u and nonadjacent to k, seed them in that class; use the third label z as common first label. If neither does, each such high has at least4 O neighbors (O−{u} nonneighbors form a clique of size<=2; if u outside O the bound even stronger). Hence at least one such k has EXACTLY4 O neighbors because total high incidences to O <=m'<=9. Its three O nonneighbors necessarily contain a nonedge (O induced C7). If no such pair avoids u, u is among those three, so u nonadjacent to k. Switch mask for u to k. Original mask high j has <=1 O neighbor, since the other two consumed>=8 of m'<=9. There are >=5 O vertices avoiding u and j, yielding a nonadjacent pair. Seed that pair with j (different from new mask k), and use last high class z as common-label one. This gives distinct later seeds without conflicts. Exact j/k mask excludes all OTHER boundary vertices of its component only from the mask label; W pair assigned a DIFFERENT label, so it cannot disrupt the mask even if its members contact root components. First label z excludes W and trimmed component boundary as usual. Thus W pays by duplicate at center, trimmed component by common label, masked component by differing private palettes. All three restore independently.

This completes the promised **arbitrary-size exclusion of the entire x+y<=3 four-high subcase IF at least one stationary clean high-free wheel exists**, all Gallai block sizes, without new incidence enumeration. The special x+y=3 case is obtained via new mechanism and is NOT a claim all x+y=3 configurations excluded. In general y>=3 and triangle-free neighborhoods, §1 shows at least one high-free wheel nonstationary; if all such wheels nonstationary, this theorem does not yet solve them. Need extend subsidy/mask to arbitrary active closures or use their direct payment criteria. No universal bound change.
