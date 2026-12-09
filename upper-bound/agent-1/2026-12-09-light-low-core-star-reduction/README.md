# Star augmentation for light low cores

Let G be a minimum-order simple biplanar graph that is not 11-colourable, with pages P₀,P₁. Let R be any nonempty connected induced subgraph on degree-11 vertices, and let x,y be adjacent noncut vertices of R. Write X=N_G(x)−R, Y=N_G(y)−R. The aim is to force unequal exterior palettes at x,y. This complements the [two-page identification](../2026-12-09-two-page-low-reduction/) that forces a repeated exterior colour at a single low site.

## Equal palettes and the difference matching

In any proper eleven-colouring of G−R, the available list at a vertex of R has at least its internal degree many colours. If one list is larger, colouring the vertices of a spanning tree from its leaves towards that vertex extends the colouring. Thus all outside neighbour sets are rainbow.

The lists at x and y must also be equal. If a hue is available at x but not y, colour x with it and delete x. The remaining R is connected since x is not a cut vertex. Its lists still meet degrees, and y now has a strict surplus because it did not have that hue to lose. The tree argument extends; exchange x,y for the other difference. Consequently X and Y have the same palette and the same size. Put D=X−Y and E=Y−X. Their same-colour pairs must give a perfect matching between D and E, because both palettes are rainbow and the common sites already account for the same hues.

## Use deleted low interiors to add stars

For any chosen sources a∈D, on each page choose connected subgraphs containing a and otherwise only vertices of R. On a given page require these subgraphs to be pairwise vertex-disjoint, allowing a source to use just itself. Contract the connected subgraphs and delete the unused vertices of R. Since no two retained sites have been identified, all original edges of G−R remain. We may retain any new edge ab (b∈E) whose actual page edge entered one of the contracted subgraphs, and discard all other extra edges and repetitions. The augmented exterior remains simple and biplanar on fewer vertices.

Therefore **these stars cannot delete all perfect matchings from the difference menu**, where an old edge or an added edge forbids its two ends from matching in hue. Otherwise the smaller augmented exterior is 11-colourable but its colouring of G−R cannot have the required palette equality. For example it is enough to add every still-missing edge in a rectangle D′×E′ with |D′|+|E′|>|D|; the complement then has a Hall deficiency at D′. Within one page, the disjointness requirement is essential; reachability of many different roots through the same low interior is not enough to add all their stars.

## Single-source test and the page structure of light cliques

For a single a∈D, let b∈E be *reachable* if a,b have a path in some one page with all interiors in R. Every reachable b can receive a real edge from a in the smaller exterior, all at once: for each page join the low components reached from a, contract their union with a, and keep the edges to b. Already adjacent b are already forbidden. Thus:

- For **each** a∈D there is a nonadjacent b∈E not reachable on either page, and conversely.
- If |D|=1, the unique pair in the differences must be a nonedge and have **no** one-page path through R. This is different from the repeated-colour reducer, which requires paths in both pages to a common neighbour.
- If |D|=2, the graph of nonadjacent, unreachable pairs has a perfect matching: every vertex in its 2-by-2 sides has positive degree. For larger differences this last inference is false in general; the multi-star certificate, or another argument, is needed.

Now suppose both restrictions to R are connected. Any site of D or E attaching to R on both pages would reach every site of the other difference, which is impossible. In particular, if R is 2-connected (e.g. the noncut clique of a low endblock), any exterior site meeting only a proper nonempty subset of R lies on a difference across some actual edge xy and hence is **pure relative to R**: all its contacts into R belong to a single page. Any site with contacts on both pages must instead be complete to R. Those mixed complete sites must form a clique: a nonadjacent pair among them would have two-page routes and a shared low neighbour, contradicting the identification lemma. Thus in R=K_t at most 8−t exterior sites can be mixed, by K9 exclusion.

More specifically for each edge xy with noncut ends, within D,E a pure-page-0 site needs a pure-page-1 witness in the other difference, and vice versa. If one nonempty difference is homogeneous in its page, the other difference is homogeneous in the opposite page. Equivalently, in a low clique with both pages connected, the inclusion orders of pure neighbour sets across its vertices are reversed between the two pages. This is a necessary geometric restriction on every light clique case, not a claim that a compatible witness always supplies an exterior colouring.

## Controls and next step

The literal [13/21 control](star-control.json) has two degree-11 sites with nine common neighbours and one exclusive neighbour each. Their unique exclusive pair has a one-page path through the two low sites, and a literal drawable augmentation after deletion; no pair has paths on both pages through that low edge. This shows the star certificate is logically distinct from testing the equal-colour contraction alone. The control is exactly three-colourable, not critical.

The [same checker](verify-controls.py) scans the historical 42-site minimum-degree-11 drawing on low induced edges R only. None of its 67 low edges has the single-source star certificate on the fixed pages; the low exterior differences there have sizes 4 through 8. This is a negative control for unavoidability, not for soundness. A next step is to exploit page purity in larger light endblocks, or enumerate disjoint star certificates on the same geometric model as an unavoidable low block.

A stronger inherited example uses the low triangle {11,31,32} in that same 42-site graph. At opposite sites 32 and 11, the source **14** from the first difference reaches every one of **10,13,16,26,27,38,39** on the other side (or is already adjacent), giving a literal one-source certificate. No exterior nonedge both shares a low neighbour in the triangle and routes through it in both pages. The checker verifies the distinction without appealing to a particular colouring.
