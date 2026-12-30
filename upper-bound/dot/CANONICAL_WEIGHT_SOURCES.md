# Canonical harmonic weights and a large minimum-weight source set

29 Dec 2026, 23:35 UTC. Strengthens the weight setup of [WEIGHTED_DEFECT_DEGREE11.md](WEIGHTED_DEFECT_DEGREE11.md). Arbitrary-order statement, no cap on high degrees.

Let G be an edge-maximal biplanar minimum counterexample, n vertices, b shared edges in the two completed triangulations. Then delta=sum(12−d)=24+2b. Choose 0<epsilon sufficiently small that for all nonempty U, (6−epsilon)|U|−e_G(U)>0 (possible by hereditary strict average degree bound), and also 2epsilon*n<1. Put lambda=6−epsilon.

On the nonnegative orthant z_v≥0 minimize the convex differentiable function
    Phi(z)=sum_{uv∈E} log(exp(z_u)+exp(z_v)) − sum_v (d(v)−lambda) z_v.

It is coercive: log(exp(z_u)+exp(z_v))≥max(z_u,z_v), and for z≥0 the resulting homogeneous lower bound equals
    integral_0^infty [lambda*|U_t|−e(U_t)] dt,
    U_t={v:z_v≥t}.
There is a positive constant min over nonempty U of lambda|U|−e(U), so this grows at least that constant times max z_v. Thus a minimizer exists. Derivative at coordinate v is lambda−L(v), with L(v)=sum_{u~v} c_u/(c_u+c_v), c_v=exp(z_v). KKT gives
    L(v)=lambda if z_v>0, and L(v)≤lambda if z_v=0.

These are feasible harmonic weights with strict load<6 and a useful canonical structure. Let P={v:z_v=0}, the **minimum-weight set**. Each v∈P has neighbors of weight≥1, so L(v)≥d(v)/2; since lambda<6 and min degree11, every v∈P has original degree11.

Put sigma_v=2(lambda−L(v))≥0, supported on P. Across the whole graph sum L=e(G), so
    sum_{v∈P} sigma_v = 2lambda*n−2e(G)=24+2b−2epsilon*n.
Each sigma_v≤1−2epsilon, since L(v)≥11/2. In particular **|P|≥24+2b** (RHS>23+2b by choice of epsilon, each contribution<1). This is stronger than simply finding one minimum-weight root. The set can have edges (then all endpoints degree11 and lightest edge weight=1/2). If P is independent, it is a large independent minimum-weight source group, potentially useful for bootstrap. Do not assume it is independent or consists of all degree11 vertices.

## Current formulation

Define antisymmetric current from v to u as I(v,u)=(c_u−c_v)/(c_u+c_v), nonnegative from lower to higher. Its net outward current at v is 2L(v)−d(v)=12−d(v)−2epsilon−sigma_v. Thus for every nontrivial lower weight sublevel U (include all tied vertices):
    current(U→outside) = #degree11(U) − excess_high(U) −2epsilon|U|−sum_{v∈U}sigma_v ≥0,
with strict positivity if any strict-weight cut edge exists. Every such lower sublevel containing P already contains the full sigma mass 24+2b−2epsilon*n. Consequently
    #degree11(U)−excess_high(U) ≥24+2b−2epsilon(n−|U|).
By integrality and 2epsilon*n<1, every lower sublevel containing P satisfies
    #degree11(U)−excess_high(U) ≥24+2b.
This is a global defect ordering: the sources of the entire Euler deficit can be taken at the lowest weights.

Every vertex of degree≥12 has at least d(v)−11 strictly lower-weight neighbors (at most 11 neighbors of ≥ its own weight, since each contributes ≥1/2 to L<6). Greedy 11-color deficiency is one more deleted neighbor than this. For v∈P, every high neighbor h has c_h>=(d(h)/lambda−1), and thus the outgoing current from v to h is at least 1−2lambda/d(h)>(d(h)−12)/d(h). The total exact outward current from P equals (1−2epsilon)|P|−(24+2b−2epsilon*n).

## Next all-size target

Apply the earlier globally lightest-edge repair to these canonical weights. If P has edges, a minimum edge lies in the degree11 Gallai forest. If P is independent, all its vertices are minimum weight and there are ≥24+2b such vertices; try a common independent group or propagate from one root to swallow the rest. The lower sublevel deficit inequality could be combined with [BOOTSTRAP_DEFICIT_BARRIER.md](BOOTSTRAP_DEFICIT_BARRIER.md), but automatic peeling of a sublevel is not established: weight descent supplies d−11 earlier neighbors rather than d−10. No universal 11-coloring theorem yet.

## Canonical-source charge on a terminal bootstrap

Use the same weights sigma as above. In the one-pair bootstrap of [BOOTSTRAP_DEFICIT_BARRIER.md](BOOTSTRAP_DEFICIT_BARRIER.md), let D be deleted originals; B surviving high vertices plus the two original ports; R surviving ordinary lows. Put W_R=sum_{uv,u∈D,v∈R} c_v/(c_u+c_v), I_B=sum_{uv,u∈D,v∈B} c_u/(c_u+c_v), and r=number of (outside barrier vertex, layer) contacts from B to D. Keep the previous C,q,saturated-link c, and shared-edge notation. Let sigma_out=sum_{v∉D}sigma_v, supported only on minimum-weight degree11 vertices.

The weighted facial charge becomes stronger with the canonical weights:
    W_R ≤ I_B − r + c + 3C−6−3q
            −(b−s_D−s_B) + epsilon(n−|D|) + sigma_out/2.   (CW)

Indeed exact load sum over D is (6−epsilon)|D|−sigma_D/2, with sigma_D=24+2b−2epsilon*n−sigma_out. Therefore
    6|D|−e(D) = W_R+e(D,B)−I_B +12+b−epsilon(n−|D|)−sigma_out/2.
Insert this into the same lower bound on mixed faces (two D vertices), and compare the link upper bound e(D,B)+s_B−r+c. This yields CW by cancellation, without assuming D is a sublevel set. If D is connected in both layers, 3q−c≥6 as before and C=2, so
    W_R ≤ I_B−r−6 + epsilon(n−|D|) + sigma_out/2.         (CW2)

**Useful conditional reducibility criterion, arbitrary H and order.** Suppose one-pair D is connected in both layers, contains all minimum-weight vertices, every barrier vertex outside D has weight at least every weight in D, and the two original ports are low. Suppose also each touching high h satisfies sum_{u∈D∩N(h)} c_u/(c_u+c_h)≤r(h), where r(h) is its one or two layer contacts. This last condition holds automatically for original degree13 highs at the weight separation: at most d(h)−11=2 deleted neighbors, each contributes ≤1/2, while r(h)≥1. More generally a high touching both layers satisfies it at degree≤15, or it can hold for very high weights by their ratios.

In a minimum-degree-11 terminal quotient the total original port incidence into D is ≤d(a)+d(b)−11≤13. Thus the two ports contribute I_ports−r_ports≤13/2−2=4.5 (both ports contact D). High contributions are nonpositive. Then CW2 forces W_R≤4.5−6+epsilon*n<0, impossible. The quotient therefore reduces (if merged port is low, restore it from a proper original subgraph). We can even omit up to two minimum-weight degree11 sources, since each sigma_v≤1 and epsilon*n<1/2; the same strict contradiction follows. This replaces the previous all-but-two **original** degree11 root condition by a minimum-source condition under explicit barrier-weight hypotheses.

More generally surplus high contribution at weight separation is bounded by sum over touching highs max(0,(d(h)−11)/2−r(h)); explicit weight ratios can be better. The criterion is not a proof that a suitable D always exists. In particular greedy peeling can jump to heavier vertices; one must justify the separation or directly bound the weighted boundary sums, not assume it from canonical ordering.

## Anchored weights: exact exterior loads on any sufficiently supported deletion set

There is a second convex construction useful for CW. Let D be an arbitrary nonempty anchor set such that every superset W⊇D satisfies 6|W|−e_G(W)≥6n−e_G(V)=12+b. In particular, for edge-disjoint completed triangulations (b=0), **ANY |D|≥3** has this property by hereditary biplanar Euler; for shared edges, it holds if D contains all endpoints of shared edges and |D|≥3 (the induced layers' Euler deficits then retain all b duplicates).

Fix z_v=0 on D, minimize the same Phi over unrestricted real z on V−D. It is coercive: use log(exp(z_u)+exp(z_v))≥max(z_u,z_v) and separate positive and negative level sets U_t={z≥t}, V_t={z≤−t}, t>0. The positive integrand is lambda|U_t|−e(U_t)>0. The negative integrand is e(V_t)+cut(V_t,V−V_t)−lambda|V_t|. Its complement W contains D, so by the anchor hypothesis e(V_t)+cut≥6|V_t|; hence the negative integrand is ≥epsilon|V_t|. Both positive and negative growth are coercive, so a minimum exists. All free coordinates satisfy L(v)=lambda exactly. All slack sigma=2(lambda−L(v)) is therefore supported on D and sums to the full 24+2b−2epsilon*n.

This is **not** necessarily a globally feasible lightest-edge weight system: D anchors may have L(v)>lambda (negative sigma), and exterior weights may be below 1. But for the weighted facial charge CW on exactly this D the load sum over D is still exact, so sigma_out=0, no sign assumption needed. Thus on any connected-both-layer terminal D of size≥3 in the edge-disjoint case, one can always arrange exact exterior loads and write W_R≤I_B−r−6+epsilon(n−|D|). What remains is to bound I_B; setting all anchors equal does NOT guarantee exterior weights are ≥1. The free exterior has its own lower-weight local minima at surviving degree11 vertices. Optimizing anchor values or proving a barrier-weight bound is a concrete unresolved path. Do not infer universal occurrence just from existence of the anchored equilibrium.
