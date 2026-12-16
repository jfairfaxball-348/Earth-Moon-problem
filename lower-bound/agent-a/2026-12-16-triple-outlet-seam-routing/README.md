# Triple separation forces two isolated outlets and a sharply restricted seam

This strengthens the [three-outlet page cap](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1526) for the open 47/261 target. Work in a **complete** two-page split. Suppose the first 24/126 group A has three separate outlet components outside its common anchor x on page P. Write Q for the other page, and B for the other group. The groups meet only in x and have all nine cross-comparisons between their two independent triples of outlets. The anchor is adjacent to none of them. Both groups have edges incident to x.

As in #1526, A on P consists of exactly three shores meeting at x, one per outlet, where each non-singleton shore with x is triangulated. A on Q is triangulated. Call an A outlet on a non-singleton P shore **active**. There is at least one such outlet, because 23 non-anchor labels cannot form only three singleton shores.

### Face routing rules

On Q, a component of B−x that has any comparison lies entirely in a single triangular face of A on Q. Hence all its comparisons reach the **same** A outlet, and it cannot attach to x: x and an A outlet do not share a triangular face. In particular each B outlet has Q cross-degree at most one. On P, the corresponding argument inside an active outlet's triangulated A shore shows that any B−x component reaching it is detached from x. Moreover, a B−x component cannot reach two active P outlets: its face in the first outlet's shore does not contain x, and the other shore's outlet cannot lie in that face. Indeed the remainder of the other shore is connected after deleting x and has edges to x, so cannot lie in a face whose closure misses x.

In both arguments the component and the interior of its comparison edges avoid the relevant shore. The right endpoints in the triangulation are incident to a single face because that connected off-shore drawing cannot cross the shore.

### Only one active A outlet is possible

Q carries at least one comparison, since the nine comparisons alone form a nonplanar K3,3. If A had two or more active P outlets, at least one of their comparisons would have to lie on P: they have at least six incident comparisons in total, and at most three comparisons lie on Q by the degree bound above. The routing rules would therefore give a detached B−x component on **both** pages, so both B pages would be disconnected.

A disconnected simple planar graph on 24 sites has at most 63 edges, with equality only for a triangulation on 23 sites and one isolated vertex. This follows by summing Euler's bounds over components (a singleton contributes zero and a pair at most one). Since B has 126 edges, each page would attain equality. A comparison to an active outlet on P, or any comparison on Q, must originate at the isolated vertex whenever x is not isolated on that page. The anchor cannot be isolated on both pages.

- If x is isolated on Q, then all three B outlets lie in a single Q component and Q traffic reaches only one A outlet. At least one active A outlet would then have all three comparisons on P. But x is not isolated on P, so only the single isolated B vertex could send comparisons to that active outlet, a contradiction.
- If x is not isolated on Q, all of Q's traffic originates at one isolated B outlet, which can send only one comparison on Q. At least two comparisons to each active A outlet are then on P. If x is not isolated on P this is impossible (again only one B vertex could send them). If x is isolated on P, the three B outlets lie in one P component, which cannot reach both active A outlets by the face rule.

Therefore A has **exactly two singleton outlets and one non-singleton shore**, of non-anchor sizes 1+1+21. This removes all multi-shore triple-separation layouts. In particular both groups cannot simultaneously exhibit triple separation: if on the same page, the opposite two triangulations allow no seam edge there; if on opposite pages, compare their respective non-singleton outlets, each forbidden by the other group's triangulation on the appropriate page.

### The 13 possible comparison allocations

Write c for A's single active P outlet. If all three comparisons of c lie on Q, the degree bound permits nothing else on Q. Otherwise P and Q both disconnect B as above; both B pages are a triangulation plus one isolate.
- If x is isolated in B on Q, Q traffic reaches one A outlet. On P only B's one isolated outlet can reach c, so exactly two of c's comparisons lie on Q and they are all of Q's comparisons.
- If x is not isolated in B on Q, Q traffic comes from exactly one isolated B outlet, so Q carries just one comparison. In this case x must be isolated on P because at least two comparisons reach c there.

For a fixed c the only possible Q sets are thus **one arbitrary comparison** (9 choices), **two comparisons in the row of c** (3 choices), or **all three in the row of c** (1 choice). These are necessary patterns, not existence claims.

The 249-edge seed in #1526 has three Q comparisons meeting the same **B** outlet, so that exact seam ownership cannot be completed while preserving its triple separation. The seed still remains a valid partial drawing. A viable repair must change comparison owners or leave the triple-separation class. This does not close the 47/261 candidate or its two-way separation cases.

    python replay-traffic.py

The checker exhausts the 512 label-level comparison assignments under the stated routing and equality consequences, verifies the 13 patterns for each choice of active outlet, and checks the contradiction on the saved 249-edge seed. It does not test planarity of surviving assignments.

**Follow-up:** [CLOSE-TRIPLE.md](CLOSE-TRIPLE.md) rules out all 13 remaining allocations. The initial routing count below the final obstruction is retained as the first stage of the proof.
