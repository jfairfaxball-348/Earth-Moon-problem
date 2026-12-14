# A detached output cannot serve the theta hinge

This narrows the geometry-first search after the [switch-ring closure and sealing checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1352). It uses [Szeider's independence-two theorem](https://arxiv.org/abs/2609.28102): a biplanar graph of independence number at most two is nine-colourable. The switch condition gives χ(M−x)=9, by complementary matchings, and adding both missing spokes xp,xq makes x universal, giving χ=10 while keeping independence number at most two. Consequently **no split of a switch allows both spokes to be inserted**, on either one or both pages, even after redrawing.

## Detached versus useful unsealed

Call x *detached* on a page if its entire component contains neither anchor. This is more restrictive than unsealed. In any switch, if x is detached, p and q must be in the same component and not cofacial in any drawing of their page. Otherwise put the component of x in a common anchor face (or beside the two separate anchor components) and add both spokes, contradicting the independence-two theorem. In particular this page cannot own pq.

In a shared-anchor ring, fix a page P on which some module M has a detached output x. All the **other** modules have p and q disconnected on that page. Otherwise a p-to-q path in another module supplies an exterior return for M, forcing p,q cofacial in M's restricted page, which the preceding argument forbids. In each of those other modules, its output must lie in exactly one anchor's component: if detached as well, both spokes could be added there. Call that anchor its attached anchor. The spoke to the other anchor is addable as a bridge; thus the output cannot be cofacial with its attached anchor on that page.

A connected run of cycle edges on P containing x can contain **at most one** other output. Suppose it contains two, y and z. If y and z attach to the same anchor, concatenate their run subpath with the z-to-anchor path in z's component. The resulting exterior return, with no interior vertex in y's module, makes y cofacial with its attached anchor, impossible. (The z path avoids the other anchor, since the anchor components are distinct.) If y and z attach to different anchors, concatenate both anchor paths with their run subpath. If it avoids x, this is an exterior p-to-q path for M. If it uses x, shortening its two internally disjoint legs respectively gives xp and xq simultaneously on P. Both outcomes are impossible.

Thus in the owner's odd-ring lemma, the unsealed output supplied by any two-edge same-page hinge is **never detached from both anchors**. A completely isolated output is not a useful hinge seed. This also formally retires searches that simultaneously demand an isolated output and cofacial anchors on that page; such a switch itself cannot exist. There may still be detached outputs in a ring, but not on a monochromatic run of at least two edges.

## Size screen for one-anchor component designs

Suppose one page has x and p in a component S, with q in T=V−S. Put s=|S|, t=|T| and assume t≥9. Every S–T edge is on the other page. In an independence-two graph the nonneighbours in T of any one site in S form a clique, of size at most eight (no K9). Every eight-clique in T contains q, since x is adjacent to all of T minus q. Because p sees q, p therefore misses at most seven sites of T. The output misses just q. Consequently the cross-edge count is at least
`(t−1)+(t−7)+(s−2)(t−8) = s(t−8)+8`.
It is a planar bipartite graph, with at most 2(s+t)−4 edges. Combining the inequalities gives (s−2)(t−10)≤8. Equality forces q to have just one neighbour in S: p. Indeed every other nonoutput S vertex would miss an eight-clique containing q. Deleting q would then violate the bipartite planar edge bound. Hence the integer condition is **(s−2)(t−10)≤7**.

Also s≥5: since x–q can be added on its page, x and p cannot be cofacial in their S component, and a planar graph on at most four sites has no such nonadjacent pair. This requires s≥7 at n=18, and s≥8 at n=19. A five-site triangular-bipyramid cap can be drawn with unsealed x attached to p, but can only support a switch through order 17. At larger orders use wider anchor components or an unsealed page where both anchors are connected.

These are filters on an architecture, not a closure of the general switch search. The current native experiment draws the triangular bipyramid before filling the second page at n=17; near drawings are not switch certificates. No lower-bound increase.
