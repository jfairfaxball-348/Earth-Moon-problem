# Direct global BK reduction audit: high-star splitting cannot be universally repaired

31 Dec 2026, 03:12 UK. **Negative result on a proposed all-order bridge, not an 11-colour proof.**
Following the failure of uniform vacancy-state marginals, investigated whether the owner's BK premise could be used directly by reducing all high vertices to maximum degree 12, without needing to choose local repairs in a counterexample.

## Quantified objective

Let G be arbitrary vertex-minimal, edge-maximal biplanar non-11-colourable, H its arbitrary induced high graph (degree >=13). A possible global route would replace EVERY high star simultaneously by a maximum-degree-12 graph, with no K12, whose 11-colourings project to a proper 11-colouring of G. The owner's BK premise would then give a contradiction at arbitrary order and arbitrary H, even if the auxiliary graph is not biplanar. In particular one might try an abstract gadget for each high star, preserving its original neighbor colours. For an arbitrary high degree, the gadget must ensure that some one of the eleven colours is missing from the external neighbors. It need not enforce that all its internal copies have the same color. This weaker semantic requirement is already impossible with the natural degree-saving interfaces.

## 1. A terminal-rainbow obstruction to bounded-degree gadgets (conditional on BK)

Let J be ANY finite simple graph of maximum degree at most 12, with no K12. Let T be an independent set of at least 13 terminals, each of degree at most 2 in J. Then **there is a proper 11-colouring of J in which the terminals collectively use ALL eleven colours**.

Proof. Restrict attention to any thirteen terminals T0. Write B for the set of vertices outside T0 with at least ten neighbors in T0. Since the total number of incidences at T0 is at most 26, |B|<=2. Every member of B misses at least one of the thirteen terminals, since its total degree is at most12.

Choose an eleven-element subset S of T0 as follows.

- If B has zero or one member, pick S to include one missing terminal for each member.
- If B has two nonadjacent members, pick S to include one missing terminal for each.
- If B={a,b} with ab an edge, both a and b have at most eleven neighbors in T0 (the edge ab consumes one degree). Pick S to include two distinct terminals not adjacent to a, and at least one not adjacent to b.

At most three terminals are prescribed, so these choices are always possible.

Form J' by adding all edges of K11 on S. Each selected terminal originally had degree at most2 and gets exactly ten added edges, so max degree remains <=12. Other vertices retain their degrees.

J' has no K12: such a clique would have to use an added edge, hence contain selected terminals. If it contains s selected terminals, each has at most2 neighbors outside S, so s>=10. It cannot contain 12 selected terminals because |S|=11.

If s=11, the one outside vertex must be adjacent to all of S. It would belong to B but every member of B misses some vertex of S. Impossible.
If s=10, the two outside vertices must be adjacent members of B, each complete to the ten selected terminals in the clique. In the adjacent-B case, a has at most nine neighbors in S. Impossible. (An unselected terminal cannot serve as such an outside vertex since T0 is independent.)

Consequently J' has maximum degree <=12 and no K12. If the maximum degree is12, owner's BK assumption implies chi(J')<=11. If at most11, Brooks' theorem gives the same conclusion, as K12 is excluded (odd cycle exception uses three colours). Restrict a proper 11-colouring of J' to J. The clique S has all eleven colours. QED.

This uses neither planarity nor order assumptions on J. Standard BK inequality is the only conditional step; we do not recheck the owner's preprint.

## 2. Consequence for the proposed arbitrary-high reduction

Suppose a gadget J contains one independent boundary terminal per incident edge of a high vertex x. Each terminal has at most two incident edges in the gadget (one if it is the original neighbor whose degree is being preserved), and the gadget is K12-free with max degree12. To work by local substitution for arbitrary ambient graphs, it must have the property that EVERY 11-colouring of J makes the terminal set miss some colour. Otherwise there is a proper boundary assignment for which the restored x cannot be coloured at all, regardless of the internal colouring. Section1 proves no such gadget exists for d(x)>=13.

In particular this eliminates the natural proposed global shortcut under BK: simultaneously replace all high-degree vertices by bounded-degree star gadgets, preserving original neighbor colours, then apply BK once. This is an actual obstruction to universally valid local degree splitting even when the gadget is allowed to be nonplanar and even when no explicit equality among split copies is demanded. It does NOT rule out graph-dependent constructions using additional constraints among the original neighboring vertices, terminals with higher degree cost, or projection maps which change their colors. Those would require actual information about G rather than a universal isolated substitution. This is not a lower-bound construction and does not assert existence of a biplanar 12-critical graph.

## 3. Independent smaller obstruction: exact equality fanout

For completeness consider a K12-free max-degree12 graph J with independent terminals T, each of degree at most11, such that in EVERY 11-colouring of J all of T have the same color (J is 11-colourable conditional on BK/Brooks). For |T|>=2, adding edge uv between any two terminals preserves max degree12 and makes J+uv non-11-colourable. Conditional BK/Brooks requires a K12 using uv, hence a common clique K10 in N_J(u) cap N_J(v).

Fix u and for every v in T-u choose one such 10-clique S_v. Since d_J(u)<=11, two distinct choices would share at least nine vertices and their union has eleven vertices. Each vertex w of their intersection is adjacent to all other ten vertices of their union (it belongs to both cliques) and to three distinct terminals u,v1,v2. This violates max degree12. Thus all S_v are the very same K10. Each vertex of it is adjacent to its nine clique mates and every terminal, so |T|<=3. Every terminal has degree at least10 already, leaving total free capacity at most 2|T|<=6. (For a singleton terminal trivially total capacity <=12.)

This proves a strict capacity obstruction for equality-based split gadgets; a supply of arbitrarily many equal-color terminal copies cannot be obtained by inserting internal vertices of degree <=12, even without any planar constraint. The stronger Section1 does not require literal equality of copies.

## Status

This eliminates an explicit arbitrary-degree BK shortcut, rather than adding a further conditional repair. It does not prove universal unavoidability in G or narrow the Earth-Moon interval. Need use actual global biplanar criticality; do not continue designing isolated gadgets that the theorem already excludes. See GLOBAL_RANK_COMPONENT_ROOT_ACCOUNTING.md for a separate exact original-vertex charge direction.
