# Exact Kempe port forest: one-component repair suffices

30 Dec 2026, 15:27 UTC. **Strengthens TWO_KEMPE_COMPONENT_GALLAI_REPAIR from two swaps to ONE**, using the Gallai block-cut tree. Gives a full characterization of all subsets of a fixed pair's Kempe components that preserve an initially bad degree-list assignment. Arbitrary component/graph order.

## Setting

Let C be a connected tight Gallai component after a proper q-coloring of upper graph U. Assume C is uncolorable from its actual degree lists, so upper neighbors at each v are rainbow and lists have the unique disjoint block palette representation P_B, as in RANK_TIER_COMPONENT_PERMUTATIONS. Fix distinct colors a,b. Color interchange bits x_K∈{0,1} independently assigned to the (a,b)-Kempe components K of U.

For vertices of C there are four possibilities: both a,b forbidden by upper anchors, exactly one forbidden, or neither. If both forbidden, their unique two anchors may be in distinct Kempe components; then keeping v rainbow requires their swap bits equal. If one forbidden, the other color belongs to exactly one incident block palette.

## Port-pair graph

For nontrivial C, construct J with nodes the blocks B whose original P_B contains EXACTLY one of a,b. Two such blocks are joined whenever they meet at a cut vertex v where both a,b are available and belong to different incident block palettes. At that v there are exactly two involved blocks because palettes are disjoint. The graph J is a forest: its edges arise by contracting degree-two articulation nodes of a subgraph of the block-cut tree. A J-node B may have other vertices v not paired to another J-node. At any such vertex of B, precisely one of a,b is available (the one in P_B), and the other is forbidden by a unique upper anchor. Call v a port of B, and assign it the variable K(v) of that forbidden anchor.

**Every connected component of J has at least one port.** Otherwise every vertex of every constituent block has a paired block. Distinct vertices of a block give distinct paired blocks (blocks share at most one vertex). Each nontrivial block has at least two vertices, so every node of that J-component has degree>=2, impossible in a finite forest.

## Exact theorem

For an arbitrary subset of swapped Kempe components, C stays uncolorable **if and only if** both conditions hold:

(A) for each v with both colors a,b originally forbidden, the bits of its two upper anchors' Kempe components are equal;
(B) in each connected component of J, the swap bits of ALL its ports are equal.

For singleton C, there are no blocks, its upper anchors contain all q colors, and condition(A) alone is necessary and sufficient.

### Necessity

If a swap assignment violates (A), some v sees a duplicate, obtaining list surplus. Thus all lists remain degree-tight in any bad assignment. Work with exact block palette membership vectors p_c and incidence matrix M.

For c outside {a,b}, the list availability is unchanged, so the unique block membership p_c is unchanged. For each block B, its palette size is fixed chi(B)-1. Consequently the sum of a,b membership in B is unchanged (0,1,or2). Blocks outside J contain neither or both throughout; blocks of J must either preserve or interchange their chosen single color. Introduce their toggle bit y_B.

Where blocks B,D are paired at cut vertex v, their combined two colors originally available must remain available, since there are no upper anchors of either a or b there. They must toggle together to keep membership disjoint. Hence y_B=y_D across J edges. At a port v of B, the single available color changes iff its unique forbidden upper anchor's Kempe component toggles; all other blocks incident v contain neither a nor b for this pair and cannot change that membership. Therefore y_B=x_{K(v)}. Along the connected J-component, all port variables must coincide as in (B).

### Sufficiency

Given (A),(B), every vertex retains rainbow anchors and list size degree. Keep all other color memberships and all blocks with both or neither a,b unchanged. For each J-component choose its common port bit (exists by port lemma), and toggle each constituent block iff that bit is1. At any vertex with a,b both available in different blocks, the two toggles coincide across a J edge; if both available in one block, that block unchanged. At any vertex with exactly one available, the incident block toggles to match its forbidden anchor bit by construction. At vertices where both forbidden, no membership is required and (A) preserves absence of both. Thus block palettes remain disjoint at all vertices and union to the actual new lists. The exact bad degree-list characterization implies C remains uncolorable.

## Strong conclusion: a single Kempe component suffices

If any subset of components repairs C, it violates at least one equality in (A) or (B), so that equality concerns two DISTINCT Kempe component variables. Swapping just one of those components already violates that equality and repairs C. Conversely, if every equality in (A),(B) only involves the same component variable, every possible subset preserves the lock. Therefore any fixed-pair repair can be performed with ONE Kempe interchange, never need two or an arbitrary subset.

The theorem gives a graph on Kempe component variables: connect the two variables from each (A) condition, and connect all distinct port variables of each J-component (a spanning tree of equality edges suffices). C remains bad exactly when swap assignment is constant on each equality component; repair exactly when a cut crosses one of its equality edges. Thus any initially bad Gallai lock can be tested in time linear in C for a fixed color pair after computing Kempe component ids. It handles arbitrarily long block trees and alternating paths without enumerating subsets.

## Multiple constraints and minimum critical state

For a family of initially bad Gallai components the task of repairing them simultaneously with one fixed color pair is a binary cut problem: each C supplies a set of equality edges, and need cut at least one edge of each set. This reduction is exact for initially bad components; initially good components may become bad under the swaps and require additional constraints. If each bad C has an equality touching a private Kempe variable, can choose bits using private-variable peeling; if each constraint has probability of remaining all-equal sufficiently small, the same weighted peeling applies.

In the actual minimum counterexample there is a coloring of U with just ONE bad root component by vertex criticality (color G-x). Any successful single interchange fixing it then necessarily creates another bad component. The next universal mechanism is to bound transfer of such single Kempe repairs, exploiting known d_U<=11 of every minimum-tier anchor. Do not confuse local repair with universal bound.

This improves the earlier two-swap algebraic theorem; that theorem and its targeted audit remain valid but the upper bound of two is not sharp. Universal Earth–Moon bound remains12.
