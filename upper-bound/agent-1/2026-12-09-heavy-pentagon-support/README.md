# A heavy pentagon needs a triangle in its high support

**Necessary restrictions, not an improved universal bound.** Let G be a minimum-order non-11-colourable finite simple biplanar graph, with minimum size used as a tie-break if desired. Let T be four connected degree-11 vertices. Then:

1. No seven pairwise nonadjacent vertices outside T are each adjacent to all of T.
2. If nine vertices outside T are each adjacent to all of T, their induced graph has **at least four edges and contains a triangle**.

In particular these apply to the nine common high neighbours of a heavy proper C5 endblock (take its four noncut vertices) or a heavy whole C5 (omit one of its vertices). The support of either cannot be triangle-free. The earlier [S010](../../../research/S010_BIPARTITE_RESET.md) limitation already excludes the longer heavy odd blocks. This does not exclude all C5 blocks, even all heavy C5 blocks.

## The common mechanism

Use the [two-page low-core reduction](../2026-12-09-two-page-low-reduction/): if two nonadjacent exterior vertices sharing a low neighbour can be joined through T on both pages, first remove T and identify them using the two planar contractions. The smaller biplanar graph has an 11-colouring. Its pullback leaves a degree-sized list at each of T and a strict surplus at a common neighbour, so the connected low core extends. This needs minimum order over the biplanar counterexample class, not just a 12-critical graph chosen arbitrarily.

Restrict to a chosen spanning tree on T when testing routes; any route found is still present in the original page. For an exterior vertex, on page i record the components of the restricted T_i to which it has a contact. A *mixed* site has at least one contact on each page. Its box is the Cartesian product of the two sets of reached components. If two boxes intersect, their exterior sites **must be adjacent in G**, because otherwise they route through T on both pages. This does not equate rotations or take a union-graph contraction. A *pure* site has all four contacts in one page; at most two sites are pure on each page by planar K₃,₃ exclusion. Two pure sites on one page also bound every other site to at most two contacts on that page: it lies in a single face of their K₂,₄, with exactly two core vertices on the face.

## No seven independent common neighbours

For an independent set of seven sites, the mixed boxes must be pairwise disjoint. There are only two splits of the three tree edges up to a page swap.

**3+0 tree edges.** On the edgeless T page the four components are singletons. If the connected page has no pure sites, at least five sites are mixed, more than the four boxes available. If it has two pure sites, each mixed site uses at least two singletons in the other page, and there are at most two mixed and at most four pure sites. In the remaining case, seven requires one pure on the connected page, two pure opposite it, and four mixed each using exactly one singleton opposite it. But the connected page then has 4+4·3=16 bipartite contact edges on the four core plus five exterior sites, more than the allowed 14.

**2+1 tree edges.** The box capacity is 2·3=6. If the majority edges are adjacent, relabel them ab,bc with other-page edge cd. A box of area one must come from components whose union covers all four core sites; only (abc,cd) does. When the majority edges are disjoint (ab,cd versus bc), there is no box of area one. Hence no more than three mixed sites can be pairwise disjoint, so seven sites needs two pure per page and three mixed. Each mixed now has exactly two actual contacts in each page, by the K₂,₄ face bound on both pages.

- With adjacent majority edges, the three page-0 pairs within abc all give a box containing (abc,cd). The other three page-0 pairs each give a box of area four, so at most one of those can be used as well.
- With disjoint majority edges, each box has area at least two, and the only area-two types are page-0 pairs ab, cd and ad. The box for ad is {(ab,bc),(cd,bc)} and intersects both of the others. Thus three disjoint boxes are impossible here too.

## Four edges and a triangle for nine common neighbours

Each low vertex has degree 11, so nine outside contacts leave at most two edges within T at every vertex. A connected T with that property has a spanning path. Up to reversing the path and exchanging pages, its split is all three edges in the first page, two adjacent edges there, or two separated edges there.

For each of those splits, [shape-cases.py](shape-cases.py) enumerates the multiset of nine masks of the four contacts that go in page 0. Page 1 receives their complements. The forced contact graph has one vertex per exterior site and an edge for each intersection of mixed boxes. The enumeration searches separately for a forced contact graph with at most three edges and for a triangle-free forced contact graph. Prefixes are rejected only by monotone necessary tests:

- At most two pure sites per page.
- For a page and three selected core sites, at most two exterior sites meet all three, by K₃,₃ exclusion.
- For a page and any selected contacts, the bipartite Euler inequality implies Σ max(0,d_i(a)−2)≤4 over the exterior sites; keep just those with d_i(a)>2 and the four core sites for this calculation.
- If a page has two pure sites, every other site meets at most two core vertices there. Every 2-contact pair, and every retained core edge on that page, must have its two endpoints consecutive in **one common cyclic order** of the four core vertices around a pure hub. This checks all three undirected four-cycles, as follows from the quadrilateral faces of K₂,₄.
- No partial forced triangle (for the triangle-free search), or no more than three already-forced edges (for the edge-count search). A repeated mask is a repeated vertex, not a deduplicated site.

The respective prefix counts in the three page splits are 6,012, 5,162, 5,373 and 3,802, 2,888, 3,401; **no** full multiset survives either test. The finite scope is exactly the contacts above, not a census of critical graphs. The code uses the standard library and no solver; run it without disabling assertions.

The [14/45 control](c5-shore-control.json) has certified layers 26+19, a pentagon with four degree-11 core vertices, and all the required routes with exactly four edges and independence number six in its nine-site support. It has chromatic number five (a clique and a literal word), not twelve. Its low-order exterior is not asserted to be extensible to a critical counterexample; it shows that those local route and page conditions alone do not raise the bounds four or six. Run [verify-control.py](verify-control.py) for the literal checks.

## Expansion for several proper heavy pentagons

For any nonempty family of t heavy proper C5 endblocks, their four-site noncut cores are disjoint. Let A be the union of their nine-site high supports. Keep just the 36t core-to-support edges; the restrictions of both pages are bipartite. Thus 36t ≤ 4(4t+|A|)−8 and **|A|≥5t+2**. Because the inequality holds on every subfamily, Hall's theorem gives five distinct representatives per support (replace each support by five copies). It says nothing about making those representatives independent or selecting compatible repeated colours; an internal high edge can belong to multiple support sets.

The same bipartite bound limits a common intersection of two, three or four supports to at most six, five or four vertices respectively (otherwise K₇,₈, K₆,₁₂ or K₅,₁₆). Also, if two nonadjacent high sites have common low neighbours in several of these cores, at most one page can carry a route for that pair across the **whole family**. Indeed choose the union of the one or two witnessing four-site cores for the deletion; every component has a vertex adjacent to both retained sites. This is a global compatibility restriction, not yet a simultaneous colouring theorem.
