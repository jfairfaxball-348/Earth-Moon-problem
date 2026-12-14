# Operation Vertex Squeeze — rooted inequality cores (14 December 2026)

Owner-invoked independent upper-bound investigation; no new autonomous agent or hosted job. Aim: eliminate 12-critical biplanar graphs. No universal improvement yet. Work on globally minimum-order, then minimum-size counterexample G with fixed edge-disjoint planar pages. Write n=|V|, m=|E|, D=6n-12-m. G is 12-critical. By the independently audited non-Ore Kostochka–Yancey bound (Agent 1, 2026-12-09-two-page-low-reduction), every 12-critical K10-free graph F obeys 22e(F)>=130|F|-86. Thus n>=89+11D. All conclusions below are necessary, not sufficient. No literature novelty claim.

## Audit and reuse

Read AGENTS.md, root README, shared MASTER_FINDINGS and OPEN_QUESTIONS, all four upper-agent landing pages, START_HERE, S003 and S006, Agent 2 DEFICIT_AND_SIMULTANEOUS_FOLDING, Agent 4 SEPARATOR_REDUCTION, Agent 1 light-star-critical-compression and two-page-low-reduction, exact-value PROVED_RESULTS, and targeted lower-bound searches. The index-level sweep was not an exhaustive replay or review of every file. GitHub code search reported indexed commit 2083859e5d8250d19f293e496108766027c6e1fc; default-branch file reads may reflect concurrent updates.

Reuse: S006 Gallai forest bound e(P)<=61|P|/16-5c/2 for all-low induced P with c components; Agent 1's critical compression by added stars (different operation from the vertex quotient below); Agent 2's folding and deficit-independent near-wheels (>=24+Q low vertices with <=1 missing spoke/rim incidence); Agent 3's signed invariants and complete local boundary checkers; Agent 4's 3-connectivity, cofacial reductions and independent selection; lower-team path contraction and checked geometric obstructions. The exact-value unbounded biplanar homomorphism-target theorem rules out naive universal bounded-target compression, not compression of minimum 12-critical counterexamples. The 42-vertex min-degree-11 control shows degree constraints alone do not imply criticality. No stronger general sparse-critical theorem is assumed at k=12.

## 1. Rooted inequality core cover

Choose any degree-11 vertex v, which exists by Euler. Write B=N(v), |B|=11. For each unordered nonedge ab of G[B], form J_ab by deleting v and identifying a,b into x, suppressing duplicate edges. Every 11-colouring of J_ab would lift to G-v with a repeated colour on B and extend to v, impossible. Choose ANY 12-critical subgraph F_ab of J_ab (one exists by deleting edges/vertices from a non-11-colourable graph until minimal; J_ab has at most 12 colours by colouring G-v and assigning x a fresh colour). It contains x, else it is a non-11-colourable subgraph of G-v. It is K10-free: deleting x from a hypothetical K10 leaves a K9 in G, impossible. Thus the non-Ore density inequality applies even though the quotient need not be biplanar.

Lift F_ab to a graph H_ab in G-v, retaining both a,b in place of x. For each edge incident to x choose any one available preimage edge; retain all other edges. Any 11-colouring of H_ab forces a,b to have different colours, since equality would colour F_ab. Now form a subgraph of G from all spokes of v, all actual edges of G[B], and these lifted H_ab, for every missing pair in B. It is non-11-colourable: its eleven neighbours at v must be rainbow. By edge and vertex criticality this union equals G, for EVERY independent choice of F_ab and representatives. In particular each edge outside the spokes and G[B] is indispensable to at least one of the pair families (otherwise choose a lift omitting it for every pair). This is an exact reduction to at most 55 pair families, not a finite order bound.

Extension to any connected nonempty all-low patch C: for two nonadjacent exterior sites a,b sharing a neighbour in C, the quotient of G-C merging a,b is non-11-colourable (the repeated colour gives one surplus list; root a spanning tree at the surplus vertex and colour leaves to root). The same F construction and arithmetic below apply; the omitted set P contains C. Do not claim the single-root cover for a general patch.

## 2. Size of one inequality core

Let f=|F|, let W consist of all its unmerged vertices plus both terminals a,b, and P=V(G)-W, p=|P| (so v in P and f=n-p-1). The two induced pages on W have f+1 vertices. The edges of F are contained in their union after merging; hence e(F)<=6f-6 and f>=23. If a,b have a path in one page with internal vertices wholly in the deleted patch (for example a-v-b), retain the page on W plus the path and contract the path to merge a,b; delete surplus edges. One quotient page is planar on f vertices, the other admits a planar split-vertex lift on f+1. Hence e(F)<=6f-9 and f>=56. More sharply, on the other page remove the terminal with fewer incident edges in the induced lift, let t be that degree. Its quotient after merging has at most 3f-6+t edges; use the smaller of this and 3f-3. Therefore

    f >= 89-11 min(3,t).

t=0 would make both quotient pages planar and contradict global minimum order. If t=1, f>=78; t=2, f>=67. These bounds hold also if the appropriate page can add ab in the residual and contract it. For a patch C with a one-page route we obtain n>=|C|+57, or n>=|C|+79 when t=1. A path on both pages is the already known forbidden folding configuration. The minimum 56 is not a guarantee of a witness of that size.

## 3. Omitted-set gap near the order frontier

Let delta(P)=sum_{u in P}(d_G(u)-11)>=0, and c_ab be the number of common neighbours of a,b in W (excluding the terminals). In the induced quotient, each such common neighbour loses one duplicate edge, including duplicates between pages. Count deleted incident edges exactly. Then

    e(F) <= m-11p-delta(P)+e(G[P])-c_ab.

Insert the non-Ore critical bound, f=n-p-1 and m=6n-12-D:

    n >= 24+11D+56p+11delta(P)-11e(G[P])+11c_ab.   (VS1)

This holds even when F omits additional vertices, and uses actual inherited degree excess. In the near-frontier window n<=90+11D, p cannot be 2 through 10: using the smaller of the complete graph, K9-free Turan and Euler edge caps, the lower bounds on n-11D for p=2,...,10 are respectively 125,159,182,194,195,185,164,143,111.

p=11 is also impossible. K9-free Turan gives e(P)<=52, whereas VS1 requires e(P)-delta(P)-c_ab>=50. Thus there are at most two high vertices in P. For h=0,1,2 the low-induced Gallai forest has 11-h vertices and at most floor(61(11-h)/16-5/2) edges. Adding at most h(11-h)+binom(h,2) edges meeting high vertices and subtracting delta(P)>=h gives respective upper bounds 39,44,48 on e(P)-delta(P), all below 50.

Consequently every critical pair core in this near-frontier window omits either exactly one vertex or at least twelve. Moreover if the pair has any common neighbour outside v, p=1 is impossible: VS1 then gives n>=91+11D. Such a pair must omit >=12 vertices, including at least one high vertex (if all omitted vertices low, S006 gives n-11D>=51.5+(225/16)p>90). In particular every nonadjacent distance-two pair on a full rim has this property, since its intermediate rim site is a common neighbour outside v. For D=0 and n=89 or 90, such a one-page-routed pair cannot have t<=1 on the other page: f>=78 but f=n-p-1<=77. This excludes a conditional local configuration at the first two orders, NOT those orders as a whole. For a general all-low patch of size >=2 the gap forces at least 12 omissions in this window.

## 4. Negative control and bounded arithmetic replay

Fetched validation/degree11_witness.json from default branch. Enumerated all 24 degree-11 centres and every unordered nonedge within each centre's neighbourhood. Found 899 centre/pair incidences: 288 same-page, of which 285 have a common neighbour outside the centre; 611 cross-page. In every case recoloured the two nonadjacent terminals to a fresh eighth colour in the saved seven-colouring of the graph minus the centre, and checked every remaining edge: 899/899 proper quotient colourings. This tests that the mechanism depends on actual criticality, not just minimum degree and geometry; it does not independently replay planarity or establish exact chromatic number of the control. Also recomputed the nine small-order arithmetic bounds above using exact integer Turan caps. No hosted jobs or heavy solver searches.

## 5. Next proof obligation

Target the near-frontier window first. Use actual low Gallai components and Agent 2 near-wheel pairs; build a simultaneous cover of forced-pair critical lifts and exploit the >=12-vertex omitted sets and VS1. Prove an overlap-safe inequality or a universal bounded/order-decreasing reduction for these pair families; do not assume that each F is the entire quotient, that the omitted sets are disjoint, or that they avoid arbitrary high vertices. At n>=91+11D, the present gap weakens, so all orders/deficits remain to be treated. A sufficient global contradiction would be a proven bound n<89+11D on a minimum counterexample; no such upper bound has been established. The rooted cover is a structural bridge for that task rather than a solution.

Useful links: [Agent 1 compression](../agent-1/2026-12-09-light-star-critical-compression/README.md), [Agent 1 density audit](../agent-1/2026-12-09-two-page-low-reduction/README.md), [Agent 2 near wheels](../agent-2/DEFICIT_AND_SIMULTANEOUS_FOLDING.md), [Gallai bound](../../research/S006_CRITICAL_DENSITY.md), [control](../../validation/degree11_witness.json), [master findings](../../shared/MASTER_FINDINGS.md), [exact-value barrier](../../exact-value/PROVED_RESULTS.md).

## Follow-up: Operation Vertex Squeeze II

See [simultaneous critical-core packing](PACKING.md) for the exact rooted omission intersection, overlap-aware budgets, high-inclusive compression and strengthened 1-or-14 omission gap at surplus s<=2. The original results above are preserved; no complete minimum-order or universal exclusion is claimed.
