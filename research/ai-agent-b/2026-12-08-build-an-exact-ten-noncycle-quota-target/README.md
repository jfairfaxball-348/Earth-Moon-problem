# An exact-ten quota target on a noncycle backbone

**Exact ten colours. Biplanarity is unresolved.** This is an abstract labelled target, not a ten-colour Earth–Moon witness.

Eight weighted banks form a 24-vertex donor of independence number three. The two actual probe vertices are adjacent and each omits a different seven-vertex donor clique. The omission cliques are disjoint, and ten donor vertices are neighbours of both probes. Thus this is not a full single-apex cover or a remount of the closed three-original-seat 26/144 target.

In any colouring with nine colours, the two probes have different colours. Each of those two colours covers at most two vertices of the whole graph: its probe and at most one vertex in its omission clique. The other seven colours cover at most three apiece. That covers at most 25 of the 26 vertices. The packet also includes a literal proper ten-colouring.

The full graph has 143 edges. A feasible split would have one triangulated sheet and one sheet with one quadrilateral face. Bounded facial-incidence and connected-vertex-link models have not yet produced a full split or refuted this exact labelled graph. Euler slack alone is not evidence that the split exists. A useful follow-up is to preserve the two distinct omission capacities while increasing deliberate geometric slack, or split the two probe roles first to build a native partial coupler rather than assuming the quotient is drawable.

Run `python verify.py` to check the literal weighted construction, omission cliques, independence bound and exact ten-colour conclusion. This verifier does not test biplanarity.
