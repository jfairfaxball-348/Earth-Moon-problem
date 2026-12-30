# Cost-one repair of any single four-palette Gallai obstruction

30 Dec 2026. Uses TWO_SIDED_LOVASZ_GALLAI_REDUCTION and prior no-low-K8. Important link from local structural evidence to an **all-order** step: a one-unit perturbation of the optimal part partition can only create a bounded-size potential 8-critical obstacle, even though G and its parts have unrestricted order. **Strengthened hand proof below removes the dependence on prior order15-17 computations** (still uses no-low-K8 itself).

## 1. Saturated opposite-side neighborhoods

Use H4, palette sizes7+4, all highs in T. Fix a global minimum of Phi, with S entirely low, Delta(S)<=7 and residual low total degree<=4. Minimize bad T components among such minima; they are all d12.

Let v in any bad T component. Then d_T(v)=4, d_S(v)=8, so a single move to S costs +1. A saturated S neighbor u with d_S(u)=7 has cost +1 if original d12 and cost0 if root11. Flip both v,u (initially cross-edge) changes Phi by their individual costs minus2. Therefore u cannot be a root11 (negative cost); all such u are d12. If there were two nonadjacent saturated S neighbors u,w, flipping v,u,w costs 3−4<0, impossible. Consequently saturated S neighbors of v form a clique. At most SIX of them by no-low-K8, since v is itself low and complete to them.

These conclusions apply to every saturated d12 T-low, not just a bad component. Also a saturated root on either side has no saturated low opposite neighbor, by the same pair exchange.

## 2. S+v remains 7-colorable for a single bad low v

After adding v to S, maxdegree<=8. The only possible degree8 vertices are v and its <=6 saturated S neighbors. Suppose it is not 7-colorable; take 8-critical F. Every vertex of F has degree7 or8, and q=#degree8(F)<=7. Apply the stronger non-Ore Kostochka–Yancey inequality (Theorem 6, [arXiv:1408.0846](https://arxiv.org/abs/1408.0846)). We can first pass to an edge-minimal 8-chromatic spanning subgraph of F, preserving vertex criticality, maxdegree and the bound on degree8 vertices. F cannot be K8 (all low), and any nontrivial 8-Ore graph has maximum degree >=10: in its last Ore composition the two edge-deleted endpoints start with degree >=6 and split at least7 neighbors of the split vertex, so some endpoint receives >=4. Thus

    2e(F)>= (54n-26)/7,
    2e(F)=7n+q,

whence 5n<=26+7q<=75 and **n<=15**. (The weaker general KY inequality gives n<=17 and was the original version of this proof; prior ORDER_15_17_EXCLUSION independently excludes it, but is now unnecessary.)

For n<=14, Gallai's join theorem implies a noncomplete 8-critical graph is a nontrivial join of critical factors with chromatic numbers summing to8. Any noncomplete critical factor has at least two more vertices than its chromatic number (no critical graph on k+1 vertices); every vertex in another factor then has degree >=7+2=9, contradiction. Thus only K8, already excluded.

The remaining n=15 forces q>=7, so q=7 exactly. All seven degree8 vertices must be v plus SIX saturated S-neighbors of v, a K7 P by §1; hence every vertex of F outside P has degree7. Each P vertex has exactly two outside neighbors, total14. The remaining eight vertices R therefore induce a Gallai forest with

    2e(R)=7*8-14=42, e(R)=21.

If no block is K7, every block has e(B)<=3(|B|-1), with equality ONLY for K6 (odd cycles and smaller cliques strict). Summing over blocks gives e(R)<=3(8-c)<=21, where c=#components including isolates. Equality would require c=1 and every block K6, impossible because the sum of (|B|-1) would have to be 7, not a multiple of5. So R contains K7. That block already contributes21 edges, hence the eighth vertex w is isolated in R. Its original degree in F is7, forcing it adjacent to ALL seven P vertices, giving K8 in F, contradiction.

This is a completely analytical exclusion of the mandatory endpoint (except the prior no-low-K8 premise). We do not need any computer classification through order17, nor the no-low-Catlin theorem. The earlier finite work still independently corroborates the local bound.

Thus (using no-low-K8 and published critical-graph theorems) **any one bad component of residual T can be removed at cost exactly 1 in Phi while still having a 7-colorable S+v**: remove any v in that bad component to S. All nonempty components of C-v gain strict degree-list surplus and are colorable. No T component outside C is changed. S+v is 7-colorable as above. If there was exactly one bad component at the chosen minimum, this gives full 11-coloring at arbitrary order. Consequently any hypothetical H4 counterexample has at least TWO bad T components at every minimum Phi/minimal-bad partition.

This does NOT justify sequential repetition. After one move S may have degree8 at v and saturated S-neighbors, so the next move need not obey the original degree7 cap/saturated neighborhood argument. Nor does it prove S+I 7colorable when one vertex is selected per bad component.

## 3. Multi-component obstruction to attack

For independent selected I consisting of one vertex per distinct bad T component, each saturated S vertex has at most one neighbor in I: its saturated opposite neighbors form a clique by the same triple-switch argument and hence cannot lie in distinct low components of T. For an unsaturated S vertex u with d_S(u)=7−s (s>=0), its move cost is 1+2s if d12, 2s if root11; flipping u and all m vertices of I adjacent to it (pairwise nonadjacent) gives

    m <= 1+2s (d12),   m <=2s (root11).

Consequently saturated S vertices cannot accumulate >1 new degree; unsaturated ones can in principle reach >8 when s>=1. Need select representatives or recolor jointly so that the degree8 critical supports cannot overlap too much. In particular, separate individual certificates do not imply simultaneous coloring. This is the new all-order packing/repair gap, rather than an open-ended order-enumeration gap.
