# Multi-hub root batches for high cliques K4 through K8

30 Dec 2026. Conditional on BK9. New all-order occurrence theorem extending the root-batch threshold q from MULTI_LABEL_GALLAI_ROOT_BATCH and facial-run count from FOUR_HIGH_UNIQUE_ROOTS_EXCLUSION to several high vertices lowered AT ONCE. In particular a five-high clique case (not only 4-colorable high graph) is excluded under stated root structure. No graph order/degree cap.

Let G be minimum-order edge-maximal biplanar non-11-colorable, full original high graph a clique K_t, 4<=t<=8 (K9 impossible). Let Q=sum high excess q, b shared edges of completed layers. Let y=#degree11 roots with no high neighbor, x=sum_{roots with t_v>=1}(t_v−1), where t_v=#high neighbors; m total high-to-degree12 incidence. From Euler,

    m+x = t(13−t)−24−2b+y.

For each high h let e_h=#multi-high degree11 neighbors, m_h=#degree12 neighbors, a_h=m_h+e_h. Let T_h=all degree11 roots UNIQUE to h. Then

    |T_h| = d(h)−(t−1)−a_h = q_h+13−t−a_h.
    sum_h a_h = m+x + (#multi-high roots)
             <= t(13−t)−24−2b+y+x.

Let b_h^S count shared edges from h to its nonhigh neighbors outside T_h (degree12 + multi-high roots). Sum b_h^S<=b.

## Simultaneous selection of t−3 hubs

Pick a set K of t−3 high vertices to lower to current degree<=12 through deleting roots. The other three original highs form K3 and are singleton seed classes. Set T=union_{h∈K} T_h, disjoint groups but their induced components may connect by root-root edges. For any component C of G[T], if not already without whole-block partition, apply Gallai trimming lemma. Assume for each participating h the #removed neighbors of h is at most

    13−t−a_h.

Then retained D deletes at least q_h neighbors of each targeted h so every remaining high outside seed K3 has current degree<=12. As original H clique, each such lowered h adjacent all three seed highs, thus can be forbidden first reserved color without degree budget cost. Every selected root was unique to a lowered high, so D avoids all three seeds. All original-low boundary vertices current<=11. Exact first class excluding entire ordinary boundary, then two maximal classes and BK9, gives proper exterior 11-coloring with one common label available on D. Every retained component lacks whole-block partition by trimming, restores independently: contradiction.

Key: no assumption of pairwise anticomplete T_h. Merge ALL selected roots FIRST, then trim actual union components. Each T_h component lies in one union component; the number of union components meeting T_h is at most the number of T_h components. If each trim deletes at most c vertices, charge at most c for every component meeting that group, regardless of exactly where deleted vertices lie.

## Facial count for each T_h

The cyclic links in completed pages around h give a uniform bound

    comp(T_h) <= a_h + b_h^S

unless exceptional one-page-all-T, other-page-all-high case, where comp(T_h)=1 and a_h=0 (direct). Indeed all high separator positions have both predecessor and successor outside T_h by facial triangles, since T_h roots unique-high. On each page, nonhigh separator occurrence count is a_h plus shared occurrences when summed; high separator incidences force enough separator-separator adjacencies to cancel high count. If one page all T and other has both highs and nonhigh separators, extra high-to-nonhigh separator transitions at least2 offset the one additional all-T component. This is same argument as FOUR_HIGH_UNIQUE_ROOTS_EXCLUSION, valid for any number of high separator positions. Empty T_h trivial.

Thus c(a_h+b_h^S) <=13−t−a_h suffices per selected h. Exceptional a_h=0,comp1 also fits for c<=6 if t<=7, or c<=2 for all t<=8.

## 1. If original degree11 induced graph is an ordinary forest

Use c=1 (delete one leaf from each matched component, none from nonmatched). A high is good if 2a_h+b_h^S <=13−t (or exceptional one component). If fewer than t−3 good highs, at least FOUR bad highs each integer 2a_h+b_h^S >=14−t. But

    sum_h (2a_h+b_h^S)
       <= 2[t(13−t)−24+x+y] −3b.

Therefore if

    2[t(13−t)−24+x+y] −3b <4(14−t),

at least t−3 good highs exist, select simultaneously, contradiction.

Concrete:
* t=4: 24+2(x+y)−3b<40 (if b=0 allows x+y<=7). This strengthens earlier forest root subcase that targeted T_hz and counted fewer separator transitions.
* **t=5: 32+2(x+y)−3b<36**, so if b=0 and x+y<=1, or e.g. b=1 and x+y<=3, five-high clique with forest root graph impossible at ANY order. This lowers two high hubs simultaneously, not using H 4-colorability.
* t6: 36+2(x+y)−3b<32 (e.g. b>=2,x+y=0); t7: same left base36 with right28; t8: base32 right24. These require positive shared budget and small exceptional-root count. Do not claim automatically.

## 2. If all root Gallai blocks are edges, triangles or odd cycles

Use c=2; good if 3a_h+2b_h^S<=13−t; global sum<=3[t(13−t)−24+x+y]−4b. If strictly below 4(14−t), same conclusion. E.g. t4 base36 with condition 3(x+y)−4b<4. Higher t tougher. For large clique blocks, c<=6 from trim lemma but simple count weak; use exact per-component masks rather than paying every high's worst trim cost.

This is an occurrence mechanism for several hubs under explicit global inequalities; not yet general H or all high cliques. The role of grouping roots across h is monotone for component count under merging; no false assumption a matched partition remains after merging. Universal upper bound remains12.
