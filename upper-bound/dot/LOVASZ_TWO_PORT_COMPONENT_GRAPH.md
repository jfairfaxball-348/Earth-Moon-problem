# Arbitrary cyclic two-port component graph: all batch defects color simultaneously

30 Dec 2026. Strengthens LOVASZ_BATCH_INCIDENCE_REPAIR: forest assumption can be discarded COMPLETELY under a two-port hypothesis. All graph orders, arbitrary number/cycles of chosen bad components. Uses analytical single-insertion repair and no-low-K8, not finite-order classification.

## Setup

H 4-colorable; high-free S has Delta<=7 at Lovasz Phi minimum; residual T degree4. Choose one vertex from each bad T component, forming independent set I. Each v in I has exactly8 S neighbors. Suppose every connected component P of G[S] meets at most TWO distinct vertices of I, and has a 7-coloring in which each of these at most two ports misses a label. The second condition AUTOMATIC if at most one port has >=7 neighbors in P: for that one choose coloring by LOVASZ_SINGLE_DEFECT_REPAIR; all light ports (<=6 neighbors) miss a label under ANY coloring. Components with no heavy port simply use Brooks.

Fix such a base coloring of each P, write M(v,P) nonempty set of labels missing from N(v) intersect P. We may independently permute seven labels on each P.

## Exact two-port relation

A component P meeting chosen vertices x,y with missing sets M_x,M_y imposes this relation on final colors c_x,c_y:
- if c_x=c_y, a component permutation can accommodate them iff M_x intersect M_y is nonempty;
- if c_x!=c_y, it can accommodate them iff there are two distinct representatives, one in each missing set, i.e. |M_x union M_y|>=2.
The permutation extends from the one or two designated labels to all seven. Thus each component constrains its two ports to EQUALITY ONLY (both missing sets the SAME singleton), DIFFERENCE ONLY (missing sets disjoint), or NO CONSTRAINT (both equal and different feasible). One-port components can accommodate any chosen color. No-problem components are independent.

## Weighted sparse quotient

Let a(v,P)=number of neighbors of v in P. Then sum over P incident to v of a(v,P)=8. Also |M(v,P)|>=7-a(v,P) (if this bound <=0 we still know M nonempty).

An equality-only edge xy requires a(x,P)>=6 and a(y,P)>=6, since both missing sets singleton. Consequently equality-only edges on I form a MATCHING (a chosen vertex has total contact budget8; two such edges would cost>=12). This also forbids parallel equality edges.

A difference-only edge xy requires

    7 >= |M_x|+|M_y| >= 14−a(x,P)−a(y,P),

hence consumes at least7 total contact budget across its two ends. Contract each equality edge. Each singleton quotient node has remaining budget<=8; each paired quotient node has remaining budget<=16−12=4. There cannot be a difference loop on a contracted pair: both ends have combined residual budget<=4, insufficient for a difference edge of cost>=7. Parallel difference edges may be merged (or kept for stronger density bound).

For any nonempty induced quotient subgraph Q, its number of difference edges obeys

    7 e(Q) <= sum_{nodes in Q} remaining contact budget <= 8 |Q|.

Average degree <=16/7<3; therefore the difference quotient is **2-degenerate**, hence properly 3-colorable by the elementary greedy reverse-low-degree ordering. Give each original chosen I vertex its quotient node's color (any 3 of our seven labels). All equality and difference constraints hold. For every S component independently permute its base coloring to accommodate its one or two chosen ports. This gives a proper7coloring of S+I and consequently proper11coloring of G.

No restriction on cycles, number of components, component orders, high degrees, or adjacency among original bad T components beyond I independent as guaranteed. The quotient 3-coloring is an analytical argument at every size; no graph search.

## Resulting necessary obstruction

In any H4 hypothetical counterexample, for every optimal partition and every choice of one representative per bad T component, either
1. some S-connected component touches at least THREE selected vertices, or
2. a two-port component has BOTH ports heavy (>=7 contacts each) and their two neighborhoods cannot simultaneously miss a label in any proper7coloring of that component.

The second obstruction has exactly two concentrated selected vertices; first is a genuinely multipoint constraint. For general k-port S components, the relation is a system-of-distinct-representatives condition after grouping equal selected colors; a natural extension is exploit per-port incidence budgets (8) to color a generalized conflict/partition constraint graph. Do not assume all representative choices have two ports; proving an unavoidable compatible selection/partition remains central. Universal upper bound remains12.
