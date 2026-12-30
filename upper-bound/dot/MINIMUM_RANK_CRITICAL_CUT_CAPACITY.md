# Critical cut capacity for minimum-rank Gallai components

30 Dec 2026, 15:17 UTC. New use of actual vertex-criticality to turn the rank permutation mechanism into necessary cut inequalities, not just a sufficient search heuristic. All-order; no restriction on maximum degree, total rank count, number of upper components, or original order.

Let G be vertex-minimal non-11-colorable biplanar. In the discrete harmonic layering, X is the minimum level (all degree11, all higher neighbors next level; as proved in DISCRETE_RANK_FLOW_DUAL_TARGETS). U=G-X. Each connected component C of G[X] is a Gallai tree, since X is a subset of all degree11 vertices of a 12-critical graph. Indeed its degree-list assignment after coloring the rest has lists at least internal degrees, and if not Gallai it can always extend. For all v in X,

    d_C(v)+d_U(v)=11.

Suppose U has at least two connected components.

## 1. Private constraints automatically resolved by criticality

Partition the connected components of U arbitrarily into two nonempty groups A,B, also using A,B to mean their vertex unions. Call an X-component C private to A or B if all its upper neighbors are in that group, crossing if it has neighbors in both. Every X-component has some upper neighbor since G connected and U nonempty. Let P_A consist of A plus all private-to-A X-components, similarly P_B. Both induced subgraphs are proper, so choose actual proper 11-colorings of both by criticality. There are no edges between them: distinct X-components anticomplete, U components anticomplete and private attachments as defined. Thus only the crossing X-components remain uncolored.

Permute all eleven colors of P_B by a single uniformly random global permutation, leaving P_A fixed. For each crossing C this is the **two-group** Gallai compatibility situation of RANK_TIER_PERMUTATION_COMPATIBILITY, irrespective of how large P_A, P_B and C are. Define b_C to be any upper bound, uniform over proper colorings of P_A,P_B, on its probability of being unextendible under that random relative permutation. If sum_{crossing C} b_C<1, the union bound yields one relative permutation extending all crossing C, which are pairwise anticomplete; contradiction. Therefore **every nontrivial partition A|B of upper connected components necessarily satisfies**

    sum_{crossing C} b_C >= 1.

This also shows directly that no bridge-like single mixed constraint can separate the upper components: generic bound b_C<=10/11, by the one-free variable theorem. The proof solves private-to-either-side components automatically using actual vertex-criticality; no arbitrary choice of initial upper coloring or assumption that every singleton private constraint can be repaired.

## 2. Explicit structural bounds per crossing C

Always b_C<=10/11. If some v in C has r>0 anchors in B and t>0 in A, no duplicate requires disjoint labels, hence

    b_C <= binom(11-t,r)/binom(11,r).

Use the smallest available bound over v. If two adjacent noncut vertices u,v of the same Gallai block have *all* upper anchors in different groups, their lists must agree in every bad degree assignment (standard block palette characterization). Their degrees in C are identical (clique block or odd cycle), so both upper anchor sets have the same size p=11-d_C(u); p is between1 and10, since neither has no anchor or no same-level neighbor in the situation of interest. If either set repeats labels, extendibility is automatic; otherwise bad requires their forbidden label sets to become identical. Thus

    b_C <= 1/binom(11,p).

For K_b block, noncut vertices p=12-b, at least4 (noK9), giving for b=2..8 respectively p=10..4, as strong as 1/462 for p5 or6. For odd cycle block p=9 gives1/55. This bound applies to ANY noncut pair with equal block palette, not only adjacent ones; their list equality follows from the block characterization. These are uniform over actual fixed colorings, not abstract missing-edge estimates.

If C is a singleton vertex in this minimum tier, both planar cyclic neighbor links lie entirely in the upper graph. Each link is connected, so a mixed singleton touches exactly two upper connected components, one per plane layer, and has at least3 contacts on each side. In particular b_C<=1/165 (split sizes 3..8, no overlap between link neighbor sets in the mixed case).

Thus the bipartite incidence graph of *mixed* X-components and upper components in any such counterexample must have every upper vertex incident to >=2 mixed constraints by the generic bound; indeed all cuts have >=2 crossing constraints. In the special case all mixed X-components are singleton roots, they form an ordinary multigraph on the upper connected components with edge connectivity at least165 (every cut has >=165 singleton edges, counted with multiplicity). This is an actual necessary arbitrary-order condition, not just lack of a greedy peeling certificate.

## 3. Geometry budget for singleton-mixed incidence

For a fixed upper connected component K with k vertices, let R_i be its incident mixed singleton roots whose neighbors in plane layer i belong to K (i=1 or2; each incident root counted once across the two). In that planar layer the bipartite subgraph between K and R_i has each root degree r_i(v)>=3. By planar bipartite Euler,

    sum_{v in R_i} (r_i(v)-2) <= 2k-4

when R_i nonempty (then k>=3). In particular |R_i|<=2k-4. Consequently total incident mixed singleton roots are <=4k-8 if both layer classes nonempty, and <=2k-4 if just one. If all mixed constraints are singleton, the cut A={K} demands >=165 incident roots, so k>=44 if both nonempty (ceil(173/4)=44); if one nonempty then k>=85 (ceil(169/2)=85). The sharper weighted inequality combines individual reciprocal binomial costs with these planar budgets. These size lower bounds are consequences of a global cut mechanism, not a proposal to enumerate upper-component orders. No contradiction by themselves; upper components may be arbitrarily large.

## 4. Gap and direction

If U is connected, the two-group critical cut is unavailable. If it is not connected, every cut must carry sufficient crossing Gallai constraints despite arbitrary relabeling. Need use Euler/topology and criticality to forbid such dense weighted incidence cores, or extend group flexibility beyond global permutations. Even a very dense singleton incidence multigraph can in principle be modeled using large components and two planar star-like patterns, so the capacity inequality is not alone a universal occurrence theorem.

Universal bound remains12.
