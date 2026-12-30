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
