# Discrete rank as min-length root routing dual; exact target upper-degree reductions

30 Dec 2026 ~14:17 UTC. Extends DISCRETE_HARMONIC_LAYERING_TIGHT_FOREST with exact MIN-COST FLOW interpretation and integer target quotas. Arbitrary H/degree/order, no BK. Unlike continuous harmonic realization, no perturbation, numerical ratio, or plateau caveat: each target lowers the nonlower-neighbor bound by exactly its integer marking demand.

## 1. Targeted discrete potential

Let f(X)=12|X|−2e(X), D=f(V)=24+2b. Mark m_v nonnegative integer units satisfying m(X)<f(X) for every nonempty X (including whole). E.g. total<=23, each singleton<=11, adjacent pair<=21 as above. Define

    Psi_m(z)=sum_v(12−d(v)−m_v)z_v + sum_edges max(0, |z_u−z_v|−1),

integer z>=0. Level-integral identity

    Psi_m(z)=sum_{t>=1} [ f({z>=t})−m({z>=t}) ] − #edges with unequal levels.

Strict integer cuts imply coercive, min attained; maximize sum z among minima. Forward increase derivative at v is 12−m_v−A(v), where A=2#neighbors >=z_v+2 + #neighbors at z_v+1 + #equal. Thus

    A(v) <= 11−m_v.

At positive z, decrement derivative B(v)−12+m_v>=0, with B=2#higher + #equal + #one-lower. Define alpha=11−m−A, beta=B−12+m. For any positive v, degree in adjacent-level-edge graph =1+alpha+beta. The previous tight-cross forest proof works IDENTICALLY: on forward-tight set A(v)=11−m_v, every single raise cost1, adjacent-level internal corrections −1, any cycle contradicts min/max-sum tie. Backward-tight positive vertices cannot have an adjacent-level edge (joint decrement −1).

At min level0, original d>=11 and A>=d, so necessarily d=11,m=0,A=11 and no neighbor gap>=2. ALL level0 vertices are unmarked roots, neighbors levels0/1. Decrease ALL positive levels by1, cross edges from 0 had gap1, penalty unchanged, node cost Delta=|M|−(D−sum m). Thus |M|>=D−sum m. (If M=V this inequality follows directly all roots and D=#roots.) This is an actual min plateau of exclusively degree11 roots and at least the remaining unused-source budget size, even on graphs where continuous exact plateau contains d12 interiors.

For s rank-reserved labels, each remaining v sees >=s selected nonlower neighbors, so residual nonlower<=11−m_v−s. Every marked vertex with m_v>=1 is therefore rank-surplus for 11−s colors; mark m_v>=12−s forces inclusion in S. In particular m=2 on all neighbors of any chosen 11-root forces each of those to have at most9 predecessors in descending order, deterministic save donor construction without continuous realization. Any target u's big-gap higher contact consumes TWO capacity.

## 2. Exact min-cost flow dual

Let b_v=12−d(v)−m_v. On each original undirected edge allow both directed arcs, each capacity1 and cost1. Consider min-cost flow x>=0 with

    div_x(v)=out−in <= b_v.

This is feasible by previous strict cut inequalities; alternatively use LP duality below. Sum b=D−sum m>0. Vertices with b>0 are necessarily unmarked roots (b=1); b<0 are marked degree12/high demand, ordinary high q, or root marked m>=2 (sink m−1). Root m=1 neutral. Flow decomposes into paths from positive divergence vertices (sources) to negative divergence sinks. At min COST, no directed cycles, no opposite arc pair. No sink can consume ABOVE its required |b_v| if b_v<0, or consume anything if b_v>=0: remove a path ending at excess sink (start positive divergence root may reduce supply without violating its upper bound, end divergence increases to still <=b), strictly lower cost. Thus actual min-cost routing supplies every demand exactly and uses distinct unmarked roots, others unused. Integral optimum by network-flow integrality (can model slack source/waste arcs and return node); total demand determined by b.

Lagrange multipliers z_v>=0 for div<=b give min over 0<=x<=1:

    dual(z) = −sum b_v z_v − sum_edges max(0,|z_u−z_v|−1) = −Psi_m(z).

Primal feasibility also follows by cut capacity: for any X, demand imbalance −sum_X b <=cut, equivalent f(X)>=m(X). Standard circulation with free sources at b>0 (total supply>=demand). To justify integer min potential is an optimal dual (not merely lattice min), continuous dual piecewise linear has an optimum at integer levels: use coarea/random shift rounding z_v to floor(z_v+t), t uniform [0,1). Each linear node term preserved in expectation. For edge with real diff Δ, truncated cost max(|Δ|−1,0) is linear between consecutive INTEGER gaps; rounded gap is one of floor|Δ|,ceil|Δ| with expected gap |Δ|, no sign reversal (common monotone rounding). Thus expected Psi rounded equals original continuous Psi, so some integer rounding of a continuous minimizer also optimal. Coercivity of continuous on nonnegative quotient as before or LP optimum from feasible bounded arcs. Good.

Complementary slackness for chosen discrete optimal z and ANY optimal integral flow:
- if z_v−z_u>=2, arc u→v cost reduced coefficient 1+z_u−z_v<0, MUST be used (x=1);
- if z_v−z_u<=0, coefficient positive, arc not used;
- if gap exactly1, optional.
- if z_v>0, divergence inequality tight; thus ALL unused roots at level0. Every path is strictly ascending, with all jump edges mandatory.
This gives exact shortest total-length routing tied to discrete rank, no numerical harmonic approximation. In particular choose any <=23 arbitrary marks (per-cut strict) including extra high demands and reserved roots (m_r1), get desired global path supply while retaining exact improved upper-neighbor counts around target vertices.

## 3. Coloring connection and open gap

This is stronger structural control than continuous source flow: a vertex with exactly 11−m_v nonlower neighbors and A tight cannot have ANY edge jumping two or more levels upward (each would consume extra capacity). Thus every minimum-weight critical palette witness vertex in rank s residual with full nonlower degree lies in a near-level incidence environment, and its mandatory-flow edges do not jump upward. Every target m_v>=1 automatically rank-surplus. Nonmarked level0 roots are the only unused sources. Need actual coloring mechanism using this forest/unit-cost structure and root paths, not assume flow equals valid deletion. Neutral degree12 path still needs second contact for greedy/AT deletion.

No universal bound change (12). This is an exact arbitrary-order combinatorial optimization construction with directly targeted ranks, rather than degree/graph-order enumeration. It may enable controlled local label/level adjustments along shortest root paths. Previous continuous weighted palette density theorem uses fractional edge loads c/(c+c), not transferable numerically unchanged to discrete A/B.
