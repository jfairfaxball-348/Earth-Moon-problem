# Prescribed harmonic slack matroid: simultaneous extra high-neighbor supply at arbitrary degree

30 Dec 2026 ~13:18 UTC. **Substantial generalization of INTEGRAL_HARMONIC_SOURCE_ROUTING:** rather than one extra high in fixed canonical uphill network, choose new harmonic weights to realize ANY prescribed collection of up to24 extra high sinks / reserved unused roots simultaneously, with strictly uphill edge-disjoint paths. Shared edges allowed. Exact graph-order-independent argument; still not an actual coloring deletion proof. No BK.

## 1. Deficit submodular system

Let G be actual minimum edge-maximal biplanar counterexample, connected, min degree11, original roots R0 degree11 and highs H degree>=13. Both planar layers completed, b shared edges. Put

    f(X)=12|X|−2e_G(X),    D=f(V)=24+2b,
    q_h=d_G(h)−12, Q=sum q_h, |R0|=Q+D.

f is integer nonnegative and SUBMODULAR (edge count supermodular). f(empty)=0, f(singleton)=12, f(two)>=22, f(X)>=24 for |X|>=3 by biplanar Euler. Fix any target high set K, and use ground E0=R0∪K. Consider

    I = { A⊆E0 : |A∩X|<=f(X) for every X⊆V }.

This is a matroid independence system. Heredity immediate. Direct augmentation proof: if A,B feasible with |A|<|B| and every b∈B\A blocked from adding to A by some tight X_b containing b (integer f), union X of all X_b is tight because submodularity and modular count |A∩X| make tight sets closed under union/intersection. Then B\A⊆X, |B∩X|<=f(X)=|A∩X| and B\X⊆A\X, contradiction. No monotonicity assumption on f needed.

**Rank is exactly D.** Use existing exact canonical harmonic c^0 (lambda6), sigma^0=12−2L^0 supported on original roots, each in [0,1], sum D. For every proper NONEMPTY X,

    sigma^0(X)=f(X)−2 sum_{uv crossing, u∈X} c_v^0/(c_u^0+c_v^0) < f(X),

strict since G connected; equality only whole V/empty. Thus fractional root vector satisfies constraints. Any maximal feasible A has size D: if ground outside A nonempty, each unchosen b blocked by tight X_b and their union X tight containing E0\A; then sigma^0(X)<=|A∩X|, and outside X sigma^0 supported on A with each <=1, implying D<=|A|. If A=E0 same follows sum sigma^0<=|A|. Constraint X=V gives |A|<=D. Thus ANY feasible prescribed seed set of vertices extends to a size-D base by arbitrary feasible augmentations.

Every subset T⊆E0 of size<=24 is automatically feasible (f(singletons)>=12, pairs>=22, larger>=24). So given any high set K and unused root request P⊆R0 with |K|+|P|<=24, take T=K∪P and extend to base A. Since E0 includes only the requested highs K, A∩H=K exactly, all other base elements roots. More general requests >24 may be feasible by actual f constraints, but not asserted automatic.

## 2. Realize almost-indicator slack by harmonic weights

Let sigma'=(1−eta)1_A+eta sigma^0 with 0<eta sufficiently small. All coordinates 0..1, positive only at roots or K. Sum D. Every proper nonempty X has sigma'(X)<f(X) because canonical term strict. Put l_v=6−sigma'_v/2; sum l=e(G), and for proper nonempty X,

    sum_X l_v > e_G(X).

Complement gives strict upper bound < e(X)+cut(X). There exist positive c_v realizing L(v)=l_v. Prove directly with convex potential

    Psi(z)=sum_{uv} log(exp(z_u)+exp(z_v)) − sum_v(d_G(v)−l_v) z_v.

Invariant under common translation (sum d−l=e). Normalize min z=0. Lower bound logsumexp>=max gives homogeneous integral over positive level sets U of sum_U l−e(U), STRICT positive for every nonempty proper U. On finite graph min of these positive terms >0, so Psi>=constant*max z and coercive on quotient by translations (equiv fix one z coordinate and translate to min0 for bound). Continuous minimum exists. Gradient partial derivative l_v−L(v) vanish at minimizer on quotient (sum gradients zero). Thus desired finite positive c exists. No assumption these are the original canonical weights or that slack all on minimum plateau; these are new target-adapted weights.

## 3. Simultaneous integral strictly uphill routing

Orient each unequal-weight edge uphill, current (c_w−c_v)/(c_w+c_v) in (0,1), equal edges zero. Divergence 12−d−sigma': each root supplies 1−sigma'_r>=0, degree12 neutral, high consumes q_h+sigma'_h. Network with unit uphill arc caps, source arc cap1 at each root, high→sink lower q_h and upper q_h+1 if h∈K else q_h, return sink→source bounded by |R0|. Fractional current feasible. Optimize linear objective

    sum_{r∈R0\A} flow(source,r)
       + sum_{h∈K}(flow(h,sink)−q_h).

Integer maximum conceivable M=|R0\A|+|K|, since individual caps. Fractional deficiency <=eta*(D+|K|), by near-indicator sigma'. Choose eta<1/(D+|K|+1). Fractional objective >M−1. Integral circulation polytope (integer capacities/lower bounds), so integral optimum MUST be M. Thus EVERY root outside A used (one path start), EVERY chosen h∈K gets exact q_h+1 terminations, every other high q_h. Total sink Q+|K| equals number roots outside A (A has D−|K| roots), so roots inside A unused. In particular all prescribed P unused. Decompose into strictly uphill edge-disjoint paths; each source distinct and unique, each high gets distinct final-neighbor edges. Strict uphill arcs acyclic; may pass through other roots/highs internally. Equal edges not needed as fractional flow lies in unequal arcs.

**Theorem:** for arbitrary chosen K and unused-root request P with |K|+|P|<=24, there exist positive harmonic weights (load<=6) AND edge-disjoint nondecreasing (indeed strictly uphill) root-to-high paths providing +1 extra terminations simultaneously to ALL K, exact q to others, and avoiding all P as path starts. More generally any feasible matroid base prescription works. Shared edges accounted exactly in D, no bound on |H|, degrees, or graph order. This is much stronger than fixed-c one-extra existence; it uses changeable harmonic weights, so cannot claim simultaneous extras in old canonical orientation.

## 4. Actual coloring gap

These paths certify distinct last-neighbor losses only if supplied paths actually activated by local list/quotient/AT mechanisms. A neutral d12 path needs another contact; no claim of activation from single edge routing. Benefit for the all-order proof: we can choose up to24 desired high reductions and up to complementary number of roots to protect as unused sources, with guaranteed global supply and harmonic ordering adapted to that choice. Potential combine with arbitrary-weight closure cut charge or paired region packing, or use matroid exchange to coordinate alternative high targets. Target-adapted positive sigma now supported also on selected highs (and nonminimum roots), so earlier **canonical plateau** formulas applying only sigma on min roots must NOT be reused unchanged; use exact new divergence/load and total slack. All-edge lightest defect proof still has load<=6 rather than strict<6, so check strict conclusions separately or perturb loads preserving feasible margins. Universal upper bound remains12.
