# Unexposed 3-degenerate growth on the 19-label terminal piece

Fix the induced 19-label, 95-edge side with terminals 7 and 8. Keep every old edge but allow arbitrary planar page assignments and embeddings. There is no cofacial or virtual-edge assumption on either page.

**Every extension whose new-induced graph is 3-degenerate is nine-colourable with the terminals different.** In addition, every extension with at most five new labels, regardless of their induced graph, preserves a terminal-different nine-colouring. Here 3-degenerate means every nonempty induced subgraph has a vertex of degree at most three inside that subgraph. It is a condition only on the new labels.

## Density and lists

Write r for the number of new labels, H for their induced graph, and t for its edge count. The sum of their full degrees is at most 7+6r+t by the two planar Euler bounds (old size 95). Peel any new vertex of full degree at most eight, apply the argument to the smaller graph, and restore it last. The [previous terminal replay](../2026-12-06-unexposed-left-degeneracy/README.md) handles r≤3 and the four-label diamond. For r≥4, the 3-degenerate edge bound is t≤3r−6. If peeling has stopped, t≥3r−7. In any proper terminal-different old palette, the new list at x has size at least d_H(x)−(d_full(x)−9).

- **r≥6 and t=3r−7.** All full new degrees are nine. H is connected: for a disconnected 3-degenerate graph, one component of order at least three contributes at most 3p−6 and every other component of order q contributes at most 3q−3, giving at most 3r−9; if all components have at most two labels the bound is immediate. A connected 3-degenerate Gallai tree has at most 2(r−1) edges, by summing the bound 2(|B|−1) on its clique blocks (size at most four) and odd cycle blocks. But 3r−7>2(r−1) here. The [degree-list theorem of Borodin and Erdős–Rubin–Taylor](https://www.renyi.hu/~p_erdos/1980-07.pdf) therefore extends the lists on H.
- **r≥6 and t=3r−6.** H is 3-connected: a saturating elimination order builds it from K4 by adding each later vertex with exactly three earlier neighbours, which preserves connectivity after deleting at most two vertices. At most one vertex x has full degree ten. Choose x to be that vertex if it exists, otherwise choose any vertex. Its list is nonempty because d_H(x)≥3. Colour it first. The other lists now have at least their degrees in H−x. This graph is 2-connected, not complete (it is 3-degenerate on at least five vertices), and not an odd cycle: it has at least 2r−5 edges, exceeding r−1. The same degree-list theorem finishes.
- **r=5, t=8.** H is K5 with two edges removed. All new full degrees are nine. This is a 2-connected noncomplete graph other than an odd cycle, so the degree-list theorem applies.
- **r=5, t=9.** H is K5 minus one edge. At most one new full degree is ten. If its possibly deficient list is at a vertex not incident to the missing edge, colour that vertex first; the other four form a diamond with degree-sized lists. Otherwise name the missing-edge endpoints x,y, choosing x to be the possibly deficient vertex (choose either if none). Colour x first. Its list has at least two colours; y's list has at least three and is unchanged. The three other vertices originally have lists of size at least four. A K4 with lists of size at least three fails Hall only if all four are the same three-set. For this to happen, y's list must be that set, and each of the other three original lists must be that set plus x's chosen colour. At most one choice at x can cause this, so choose another.

## The four-label clique

The remaining case is H=K4. The old contact sizes are (6,6,6,6) or (6,6,6,7). For any old palette, each new list has at least three colours except possibly the one with seven contacts, which has at least two. Hall can fail only if all four see a common set of six old colours. Over the literal terminal-different palette bank, the size-six supports must have identical rainbow signatures (the six-set is allowed to vary with the palette). The seven-contact support, if present, must contain these six colours in each palette. The native-free checker verifies that every such profile shares a literal old K5, giving a forbidden K9 with the new K4. The K9 thickness obstruction is the one used in the preceding terminal replay.

    python check.py evidence.json ../2026-12-06-all-drawing-single-stars38/full.json.gz

## The remaining five-label clique

A new K5 is not 3-degenerate, but can be handled separately for the at-most-five claim. Its old contact sizes are each at least five after peeling and total at most 27. A Hall deficiency on j<5 new vertices would require those j vertices each to see at least 10−j colours, hence consume j(5−j) extra old contacts above the five-per-vertex baseline. This is at least four, while the entire block has at most two extras. Therefore failure requires all five supports to see a common five-set of old colours. There are only four extra-contact profiles: none, one extra on one vertex, two on one vertex, or one each on two vertices. The independent checker covers all four, without assuming that an exclusion persists when an old contact is removed. Each possible failing profile shares a literal old K4 and would give a K9 with the new K5.

    python check_k5.py evidence.json

This does not address general 4-degenerate growth or arbitrary six-label blocks.
