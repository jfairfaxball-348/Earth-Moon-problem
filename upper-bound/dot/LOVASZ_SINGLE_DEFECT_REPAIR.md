# Cost-one repair of any single four-palette Gallai obstruction

30 Dec 2026. Uses TWO_SIDED_LOVASZ_GALLAI_REDUCTION and prior no-low-K8 / small-order 8-critical exclusions. Important link from finite evidence to an **all-order** step: a one-unit perturbation of the optimal part partition can only create a bounded-size potential 8-critical obstacle, even though G and its parts have unrestricted order.

## 1. Saturated opposite-side neighborhoods

Use H4, palette sizes7+4, all highs in T. Fix a global minimum of Phi, with S entirely low, Delta(S)<=7 and residual low total degree<=4. Minimize bad T components among such minima; they are all d12.

Let v in any bad T component. Then d_T(v)=4, d_S(v)=8, so a single move to S costs +1. A saturated S neighbor u with d_S(u)=7 has cost +1 if original d12 and cost0 if root11. Flip both v,u (initially cross-edge) changes Phi by their individual costs minus2. Therefore u cannot be a root11 (negative cost); all such u are d12. If there were two nonadjacent saturated S neighbors u,w, flipping v,u,w costs 3−4<0, impossible. Consequently saturated S neighbors of v form a clique. At most SIX of them by no-low-K8, since v is itself low and complete to them.

These conclusions apply to every saturated d12 T-low, not just a bad component. Also a saturated root on either side has no saturated low opposite neighbor, by the same pair exchange.

## 2. S+v remains 7-colorable for a single bad low v

After adding v to S, maxdegree<=8. The only possible degree8 vertices are v and its <=6 saturated S neighbors. Suppose it is not 7-colorable; take 8-critical F. Every vertex of F has degree7 or8, and q=#degree8(F)<=7. Kostochka–Yancey (Ore's conjecture on color-critical graphs is almost true, https://arxiv.org/abs/1209.1050 ; exact inequality also in https://arxiv.org/abs/1408.0482) gives

    2e(F)>= (54 n -40)/7,
    2e(F)=7n+q,

so 5n<=40+7q<=89, hence n<=17. **This is a rigorous bounded local reduction in an arbitrary-order graph**, not merely assuming all G has small order. If q<=6 then n<=16. K8 excluded by Theorem16, Catlin excluded in original repository, and earlier Dot 8-critical maxdegree8 exclusions through order17 imply no such F. The earlier [ORDER_15_17_EXCLUSION.md](ORDER_15_17_EXCLUSION.md) includes independent algorithm replays of the order15/16/17 primary runs, including 621 order17 final row multisets, 597 colored and 24 K8, no unresolved. Its hand reductions/code still lack external review; this implication depends on that result. The Catlin exception is also excluded directly here because Catlin is 8-regular on15 vertices, whereas q<=7. In particular the q=7,n=17 endpoint uses the earlier order17 work; not a fresh enumeration. (The broader order18-22 work is not needed for this conclusion.)

Thus (conditional on these finite exclusions and no-low-K8) **any one bad component of residual T can be removed at cost exactly 1 in Phi while still having a 7-colorable S+v**: remove any v in that bad component to S. All nonempty components of C-v gain strict degree-list surplus and are colorable. No T component outside C is changed. S+v is 7-colorable as above. If there was exactly one bad component at the chosen minimum, this gives full 11-coloring at arbitrary order. Consequently any hypothetical H4 counterexample has at least TWO bad T components at every minimum Phi/minimal-bad partition.

This does NOT justify sequential repetition. After one move S may have degree8 at v and saturated S-neighbors, so the next move need not obey the original degree7 cap/saturated neighborhood argument. Nor does it prove S+I 7colorable when one vertex is selected per bad component.

## 3. Multi-component obstruction to attack

For independent selected I consisting of one vertex per distinct bad T component, each saturated S vertex has at most one neighbor in I: its saturated opposite neighbors form a clique by the same triple-switch argument and hence cannot lie in distinct low components of T. For an unsaturated S vertex u with d_S(u)=7−s (s>=0), its move cost is 1+2s if d12, 2s if root11; flipping u and all m vertices of I adjacent to it (pairwise nonadjacent) gives

    m <= 1+2s (d12),   m <=2s (root11).

Consequently saturated S vertices cannot accumulate >1 new degree; unsaturated ones can in principle reach >8 when s>=1. Need select representatives or recolor jointly so that the degree8 critical supports cannot overlap too much. In particular, separate individual certificates do not imply simultaneous coloring. This is the new all-order packing/repair gap, rather than an open-ended order-enumeration gap.
