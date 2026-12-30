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
