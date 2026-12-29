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
