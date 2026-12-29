# Signed cycle composition of free deletion regions

29 Dec 2026, 23:40 UTC. This is an arbitrary-order global interaction reduction, a response to the unresolved seed interaction in [Agent 4's GLOBAL_CLOSURE_PACKING.md](../agent-4/GLOBAL_CLOSURE_PACKING.md). Related prior repository work: [Agent 3 COLOUR_CLASS_OBSTRUCTIONS](../agent-3/COLOUR_CLASS_OBSTRUCTIONS.md) uses signed low-block bridge constraints. Here each region can contain arbitrarily many mixed-degree vertices and is represented by the signed-DAG path coefficients from [SIGNED_PATH_AVALANCHE.md](SIGNED_PATH_AVALANCHE.md). No finite order assumption, no planarity requirement of the quotient, and no universal occurrence theorem yet.

## Setting

Take r pairwise disjoint nonempty induced regions D_i of G. Each has an ordering with first vertex x_i of original degree 11, forcibly removed, followed by vertices of current original degree ≤10 after removing the earlier vertices **of that region only**. (Not assuming actual simultaneous removability.) Orient the internal edges of D_i earlier→later, let a_i(v) be internal outdegree, and define p_i(x_i)=1, p_i(v)=−sum_{u→v}p_i(u). By the earlier signed-path proof the internal graph-polynomial coefficient at a_i−e_{x_i}+e_v is p_i(v), including p_i(x_i)=1.

Let the cross-region edges of the induced union D form an interface multigraph M on the r region labels, one edge per actual cross edge, with the endpoints recorded as original vertices. Suppose M is a disjoint union of **unicyclic connected** multigraphs (cycles of length two allowed for parallel edges). Then it has exactly r edges. Orient any cycle consistently and every attached branch away from that cycle; there are exactly two possibilities per connected component. At each region there is a unique incoming interface edge; put its weight equal to p_i at that edge's endpoint in D_i.

## Composition theorem

For each connected component of M, form product A of these weights for one directed cycle orientation (including fixed branch edges) and product B for the reverse orientation on the cycle, with the same branches. Let l be its cycle length. If

    A + (−1)^l B ≠ 0

in every component, then G[D] is f-choosable for the actual exterior list bound f(v)=11−d_G(v)+d_{G[D]}(v). Thus no such family can occur in a minimum counterexample. In particular a single successful unicyclic connected family suffices.

Proof: graph polynomial factors into the internal polynomials and the r cross-edge factors. Use target exponent at v∈D_i
    t(v)=a_i(v)−1_{v=x_i}+d_cross(v).
The exponent sum is e_internal−r+2r=e(G[D]), and each exponent is at most f(v)−1 by the forced-root greedy inequalities. If a target is negative, the coefficient argument below gives zero; equivalently any nonzero certificate automatically has nonnegative target.

Expand the cross-edge factors. Each term selects a variable at one endpoint of each cross edge and leaves one incidence unselected. Orient the corresponding edge of M toward the unselected incidence. The required exponent for each internal polynomial is a_i−e_{x_i}+sum of unselected incidences in region i. Because the internal polynomial is homogeneous of its internal edge degree, this contribution is zero unless region i has exactly ONE unselected incidence. Thus precisely the indegree-one orientations of M contribute; for each, the internal coefficient product is the product of the selected p_i endpoint weights. A unicyclic component has two such orientations, directed branches fixed away from the cycle. Reversing the cycle exchanges selection of a term in each of its l cross factors and changes the sign by (−1)^l. Hence the full coefficient is, up to one fixed sign, the product over components of A+(−1)^l B. Nonzero gives the list extension by Combinatorial Nullstellensatz.

### Two-bridge case

For two free regions with exactly two edges u1v1,u2v2 between them, the coefficient up to sign is
    p_A(u1)p_B(v2) + p_A(u2)p_B(v1).
The sign is a **sum**, not a determinant, because switching the two cross-term choices changes sign twice. This is valid for arbitrary region sizes. If endpoints have equal sign within each region and all nonzero, the coefficient is immediately nonzero.

### Gain-cycle case

For a cycle of region labels with every endpoint weight nonzero, define directed edge gain g_{ij}=−p_j(v)/p_i(u) for edge u∈D_i, v∈D_j, and invert for reversal. Cancellation of that induced interface cycle occurs iff product of these gains along the cycle is −1. Thus an induced theta in the interface (three internally disjoint paths between two region labels, no other edges on their union, all three paths length at least two, all endpoint weights nonzero) cannot have all three induced cycles cancel: if two have gain −1 their ratio is +1 on the third. At least one cycle gives a reduction. An interface consisting of disjoint patches with induced, nonzero-weight interactions would need to avoid such thetas or have some zero-weight endpoint/barrier. Do not infer the same condition for chorded cycles with extra cross edges: the exponent sum proof explicitly requires a unicyclic induced interface.

For pure low11 tree regions, p(v)=(-1)^distance from the root along the unique tree path. On a cycle of these regions the condition reduces to even parity of the actual lifted cycle, recovering a Gallai-type obstruction. For mixed-degree patches, gain magnitudes can differ, creating new nonzero cases even when simple parity is not decisive.

## Actual remaining target

The main repo's packing theorem guarantees either interacting free closures or many exceptional one-page/dormant closures. It does not guarantee an induced cycle or nonzero endpoint weights. This theorem gives an all-order sufficient mechanism for an interacting family, and an algebraic necessary cancellation law at an arbitrary length interface. Need use actual criticality and two-page geometry to force such a cycle (or repair a chorded/overlapping interface, or the dormant case). The earlier controls have highly overlapping closure or no one-root ordinary avalanche, so they do not settle this question. No universal result.

## One paid seed can absorb an arbitrarily large interacting family

The same p-vector gives a useful asymmetric *expansion* rule, not requiring an exact cycle or any bound on cross-edge count. Let C be a disjoint original free ordered region with root x11 as above. Suppose an already deleted region A has an edge uv with u∈A,v∈C, and p_C(v)≠0. Then C is deletable after A for greedy/list restoration: when C is restored **before A**, every C vertex has at least the usual exterior list bound f_C, and v has at least one additional available color because u is still uncolored. The coefficient at internal target a_C−e_x+e_v is p_C(v)≠0 and lies strictly below these improved lists. Hence color C, regardless of how large it is or how many other edges it has to A. The same proof applies when the extra list surplus is from one independent-group identity rather than a missing neighbor.

Equivalently for a family of disjoint free ordered regions, direct an interaction arc from C to A if some cross edge has a nonzero p at its C endpoint. If one region is already paid for (e.g. a root neighbor equality in an exterior quotient) and each other region has a directed path to it, the whole family restores in reverse of a rooted spanning tree toward that paid region. There may be arbitrarily many cross edges: simply keep the parent patch uncolored when coloring a child. This turns a single feasible seed payment into a genuinely nonlocal reduction. The old packing dichotomy does NOT automatically give such paths; zero boundary p weights are an actual algebraic barrier.

For an original all-degree11 connected component, every vertex v is nonzero in at least one free order: take an induced shortest path from x11 to v, delete its degree11 vertices sequentially; each has exactly one earlier neighbor along the path, so p(v)=±1. A larger original free closure may be completed greedily after this prefix and preserves these earlier path coefficients. This explains why pure low11 interactions are easy and why mixed degree12 zero-weight boundary vertices deserve attention. A low12 common neighbor of two successive active degree11 vertices with opposite p signs may have p=0 exactly; do not falsely assume arbitrary free closure vertices can have nonzero p.

## Theta with a chord, one extra incidence, and repeated endpoint

Suppose the interface on a connected family of r regions is exactly a theta (possibly with tree branches), so e_cross=r+1. Three internally disjoint paths P1,P2,P3 join branches A,B; one path may be the direct edge A-B. Assume all endpoint weights nonzero and at least two of the three theta edge incidences at A occur on the SAME original vertex a. Let the target be as in the main theorem but subtract one extra exponent at a. Sum exponents is now correct for r+1 cross edges. The orientation of unselected incidences has indegree1 at other regions and indegree2 at A; it consists of one path directed A→B, the other two B→A, and branches directed away. At least one of the two incoming incidences at A is a, so subtracting the extra exponent there leaves a single internal sink and its p weight, exactly as before.

Let R_i be the nonzero ratio of signed endpoint products when path P_i is directed A→B versus B→A (including factor (-1)^length when reversing). The total coefficient is a common nonzero factor (including division by p_A(a)) times
    R_1+R_2+R_3.
Each cycle P_i∪P_j, if induced on its region labels, has coefficient proportional to R_i+R_j. If all three cycles are induced, one cannot cancel all three. More interestingly if P1 is a direct edge (a chord of the outer cycle), the two cycles using P1 are induced. If both cancel, then R2=R3=−R1, so the theta sum is −R1≠0. Thus even a chorded-cycle interface of this type is reducible if its branch region has a repeated boundary endpoint. This is an all-size algebraic repair for that overlap, not a claim that arbitrary theta endpoint incidences coincide.

Variant: if the endpoint a of the direct edge at A is distinct from both other endpoints and is last in A's internal order (internal outdegree zero), then subtracting an exponent at a makes the orientation omitting its incidence have zero coefficient (internal exponent at a negative); the remaining two terms are proportional to R2+R3, which again is nonzero when the two induced cycles with the direct edge cancel. With three genuinely distinct non-last endpoints, the unknown contribution is a two-source internal flow coefficient; the general theta case remains open.
