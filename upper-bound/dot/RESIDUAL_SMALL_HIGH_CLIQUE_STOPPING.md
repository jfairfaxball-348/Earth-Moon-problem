# Arbitrary-size residual small-high-clique stopping criteria (beyond BK maximum degree)

30 Dec 2026. Complements VARIABLE_RESERVE_HIGH_SUPPLY. Based on published Rabern, [Partitioning and coloring graphs with degree constraints](https://landon.github.io/graphdata/Papers/partitioning_coloring.pdf), Corollary 3.3 (also see [Coloring Delta-critical graphs with small high vertex cliques](https://arxiv.org/abs/1102.1023)). This is a new application criterion, not a new proof of Rabern or universal occurrence.

Rabern: if vertex-critical F has chi>=Delta+1−p>=4 and omega(F[vertices with degree>=chi]) <= (chi+1)/(p+1)−2, then F is K_chi or exceptional O5. For residual target d colors and hypothetical (d+1)-critical F, if residual maxdegree<=d+p, condition on residual induced vertices degree>=d+1 suffices (critical degree can only drop). No K9 in original biplanar residual excludes K_(d+1) for d>=8; O5 irrelevant.

Thus the following sufficient criteria for coloring a biplanar residual in d colors are UNCONDITIONAL (published Rabern; no owner BK preprint), beyond simple maximum-degree bounds in appropriate regimes:

| #reserved s | d=11−s | residual Delta cap | induced vertices residual degree>=d+1 |
|---|---:|---:|---|
|0|11|13|triangle-free (omega<=2)|
|1|10|12|triangle-free|
|1|10|13|independent|
|2|9|11|independent|
|3|8|10|independent|

For p=2 threshold floor((d+2)/3−2): d11→2, d10→2, d9→1, d8→1. For d10,p3 threshold floor(12/4−2)=1. Similar d11,p3 threshold1 permits Delta14 with independent degree>=12. These are alternatives to BK, not claimed weaker condition overall. Can use after d-core peeling; only actual critical witness needs constraints. Any fixed high precolor list assignment does not automatically inherit this ordinary chi theorem.

## One maximal independent set target

In any hypothetical minimum original G, choose a maximal independent set I. Residual R=G−I:
- each original root d11 now degree<=10;
- original d12 is high for the d10 Rabern stopping criterion (degree>=11) iff exactly ONE I-neighbor;
- original d>=13 is high iff loses <=d_G−11 neighbors.
Therefore for one reserved color it SUFFICES to have every unselected original high lose >=d_G−12 neighbors, AND no residual triangle consisting entirely of the above high vertices. This permits unselected highs of residual degree12 and singly-dominated degree12 vertices as long as their combined graph triangle-free. Previously one-reserve BK condition needed global Delta<=11, stricter degrees but no triangle condition.

For maximum independent set (unweighted), all vertices singly dominated by same I vertex u form a clique: if two nonadjacent, replace u by them, contradict maximum. Thus high triangles of ordinary d12 after a maximum I split into triangles with one, two, or three distinct blockers; they are local low cliques, not arbitrary high incidence. If blocker u original d11 and adjacent to each such v, swapping v into I and u out decreases its own residual degree from11 to10; all other singly dominated vertices formerly of u still see new v (clique), so do not become undominated. Newly elevated low12 high vertices can ONLY arise from old vertices with exactly2 I-neighbors (one u) not adjacent v, while vertices adjacent v but not u lose further neighbor. This is a precise swap-balance target; removal of v may destroy triangles, elevation may create new, no monotonicity asserted.

For a maximum-weight independent set with weights increasing rapidly with degree, e.g. w(v)=(n+1)^{d(v)}, every unselected v has some selected neighbor of degree>=d(v) (otherwise replace all its selected neighbors by v, strict weight increase). This gives degree-rank domination of high graph, and if a singly dominated v has one blocker, its blocker degree>=d(v) for any strictly degree-increasing weight objective. But weighted maximum I need not have the unweighted clique-of-singly-dominated property unless candidate weights sum exceed blocker's. These are alternative optimizations; do not conflate them.

## Interpretation
The general high supply problem can target either degree cap or absence of a small high clique in critical residual after reserving 1–3 colors. This is an all-order route; existence of a suitable I/seed sets not proved. Need exploit actual criticality, low-root patches and the triangle elevation accounting. No full improvement; upper bound remains12.
