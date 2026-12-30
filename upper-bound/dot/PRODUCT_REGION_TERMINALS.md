# Product invariants of anticomplete full-payment components and terminal tests

30 Dec 2026, 02:57 UTC. Direct bridge from arbitrary-size closure composition to [NO_QUADRATIC_LOW_TERMINAL.md](NO_QUADRATIC_LOW_TERMINAL.md), [PURE_CUBIC_LOW_TERMINAL.md](PURE_CUBIC_LOW_TERMINAL.md), and [LOCAL_SPARE_CRITICAL_TERMINALS.md](LOCAL_SPARE_CRITICAL_TERMINALS.md). No assumption on total vertices of deleted regions.

Let D_1,...,D_r be pairwise disjoint anticomplete full-payment affine regions in hypothetical minimum counterexample G, and let H=G−union D_i. For each region choose ANY actual lock profile p^i and define exterior linear form

    F_i(X_H)= sum_{u∈H} (sum_{v∈D_i adjacent u}p^i_v) X_u
                            − (sum_{v∈D_i}p^i_v) S,

S=sum of eleven distinct numeric palette labels. For every proper H coloring, at least one region fails to extend (otherwise color each independently and G colors), hence its lock forces F_i=0. Consequently P=product_i F_i is an actual polynomial invariant of degree≤r on H. This is an exact same-exterior argument, not the polynomial leading-coefficient sufficient test. If each selected form is nonzero as a polynomial, product nonzero in integral domain. A sufficient condition for each is some nonzero exterior aggregate, or choose a profile with nonzero total s (if s≠0 and all aggregates zero, the baseline list cardinal identity 11s=sum exterior weights would itself already contradict). For profiles p with zero aggregates and zero total, F_i identically zero and that region cannot be used in the product to claim nonvanishing.

By [ARBITRARY_INTERFACE_PROFILE_GLUING.md](ARBITRARY_INTERFACE_PROFILE_GLUING.md), any connected collection of disjoint full-payment seeds can first be merged across arbitrary interfaces (retaining large profile space), and tight nonneutral gateways can be grown. Thus the number r here is the number of ANTICOMPLETE final components, NOT number of initial roots or order of the graph. Arbitrarily many roots may be compressed to two or three factors if their interaction structure is connected except for two or three components.

Concrete stopping criteria, provided all chosen final components have a nonzero exterior form and H is low-only (hence Δ≤12, no K8 by Theorem16):
* r≤2 and H is 10-colorable: no-quadratic theorem contradiction. In particular if H max degree≤11, BK gives 10 colors (conditional).
* r≤3 and H is 9-colorable: no-cubic low theorem contradiction. In particular if H max degree≤10, BK gives 9 colors (conditional).
* r≤2 and H is itself 11-vertex-critical with |H|>290: local-spare quadratic theorem contradiction, no need global spare color.
* r≤3 and H is itself 10-vertex-critical with |H|>193261: local-spare cubic theorem contradiction.
* More generally if H has χ≤11−r, spare-label interpolation already forbids any nonzero degree≤r invariant; if H is vertex-critical χ=12−r and not clique, spare-color hierarchy improves this by one.

These are actual all-order sufficient stopping conditions and work with arbitrary high degrees inside the merged/deleted regions. The gap is NOT how to check colorability after a discovered such terminal, but how to force a bounded number of active components reaching a low exterior with enough chromatic slack/criticality. A high vertex with zero aggregate in all profiles can remain; profile dimension alone does not assure nonzero forms. Also do not replace H by an induced critical core unless there is an appropriate extension/deletion argument preserving the invariant.

## Independent singleton roots and critical exterior exact-hitting constraint

For independent set A of original degree11 roots, singleton regions have F_x=sum_{u∈N(x)}X_u−S. If H=G−A is 11-vertex-critical, then for EVERY nonempty independent set I of H, color H−I with 10 colors (criticality) and give I the eleventh label. Some root x must have rainbow neighborhood, hence |N(x)∩I|=1. In particular every H vertex touches at least one root; |H|≤11|A|, and any two vertices with identical incident-root sets must be adjacent. More generally any independent subset with each root receiving either zero or ≥2 incidences is impossible. This is an actual arbitrary-size exact-hitting constraint whenever a vertex-critical exterior arises. It is NOT valid to assume arbitrary H 11-critical; the prior closure reductions must justify this to exploit the constraint.


## Two-component signed product rigidity with one spare color (no degree bounds)

Choose eleven rationally independent numeric labels. In the region linear form F=w·X−sS we always have sum w=11s (tight list-cardinality identity). Hence F vanishes in a coloring iff each color class has weight s, including empty classes.

If ALL chosen factors in any product have nonzero s, then no coloring of exterior with <=10 colors could make any factor zero (empty color class). Thus exterior is 11-chromatic, regardless of number of anticomplete regions or graph order. This is the easy nonzero-total case.

Now suppose two factors F_1 F_2 invariant in H, with s_1≠0, and H is 10-colorable. Necessarily s_2=0, and F_2 vanishes on EVERY proper 10-coloring of H. Suppose w_2 nonzero. Fix such coloring with one unused label a. If v∈supp w_2, move v to a; F_2 becomes nonzero (it changed by w_2(v) times nonzero label difference), so F_1 must vanish. This forces w_1(v)=s_1, and in the base coloring the original color class of v has w_1-sum 2s_1, every other occupied class w_1-sum s_1. Hence all supp w_2 vertices share ONE color class in every 10-coloring; otherwise moving a different one would force a different doubled class in the same coloring. In particular supp w_2 independent.

If distinct v,z in supp w_2 have w_2(v)+w_2(z)≠0, move both to a. They are independent, proper; F_2 becomes nonzero, but F_1 cannot vanish because spare class weight 2s_1≠s_1. Thus every two nonzero entries in w_2 are opposite, possible only when there are EXACTLY TWO support vertices p,q and w_2=λ(e_p−e_q), λ≠0. The pair p,q is forced equal in EVERY proper 10-coloring of H.

Also w_1(p)=w_1(q)=s_1. If z∉{p,q} is nonadjacent to p, move p AND z to spare a; F_2 nonzero, so spare class weight w_1(p)+w_1(z)=s_1, hence w_1(z)=0. Same for q. Therefore all other support of w_1 lies in COMMON neighborhood of p,q. In every 10-coloring, this common neighborhood's w_1-support has all remaining nine color classes represented (weight s_1 in each). No graph-order or high-degree hypotheses.

**Dimension application.** Suppose two anticomplete full-payment regions produce families of linear forms with product invariant for EVERY pair of choices. If the first has some s≠0 and the second has boundary weight space of rank≥2, H cannot be 10-colorable: all second forms must have s=0 (otherwise easy case), but every nonzero second weight would have to be a two-vertex signed pair by proof. A linear space all of whose nonzero vectors are such pairs has dimension≤1 (two different-support pair vectors have a generic linear combination with >=3 nonzero entries). Thus two-component compression plus surviving boundary rank can rule out a 10-colorable exterior EVEN WITH ARBITRARY HIGHS, without the K8-free max12 polynomial theorem. If rank1, forced-equal pair + common-neighbor support constraint is the exact residual target. The unavoidability task is still to force number of components, active boundary ranks and colorability of exterior.
