# Every low vacancy in a minimum Earth–Moon obstruction can reach high, with original-vertex search

31 Dec 2026, ~04:09 UK. **An actual global unavoidability result in arbitrary-order minimum biplanar counterexamples, conditional on the owner's BK premise.** This does NOT yet give the full 11-colouring repair. It identifies a topological fact missing from the general vacancy-support counterexamples in GLOBAL_VACANCY_SUPPORT_BARRIER.

## 1. Precise theorem and proof obligation

Let G be an arbitrary minimum-order, edge-maximal biplanar graph that is not 11-colourable, with arbitrary high-induced graph H; high means degree>=13. Fix ANY original low vertex x (degree11 or12), and ANY proper 11-colouring of G-x. There exists a finite sequence of reversible singleton-neighbor vacancy moves, starting from that exact state, whose final vacancy is a high vertex, with all earlier vacancies low.

Stronger: such a sequence may be chosen with distinct original vertices, so at most |V(G)|-1 moves. A reachability search storing at most one colouring per original low vertex is guaranteed to find a high endpoint. This does not rely on uniform weights for colourings, any bound on H/order, or finite controls.

Work directly with vertex-critical G, NOT its spanning edge-critical subgraph, because we use the completed triangular pages of G. Since G is edge-maximal in the biplanar class, the two planar layers can each be completed to spanning simple triangulations using only edges in G; their union remains G and they may share edges. Vertex-criticality gives proper 11-colourings of all single-vertex deletions.

## 2. A global topological lemma independent of colouring counts

Let the edges of graph G be the union of two spanning simple triangulations on the same n>=4 vertices. Let S be nonempty. Suppose that for every v in S no two neighbors of v in T=V(G)-S are adjacent in G. Then T is independent in G.

Proof in either plane triangulation: if u in T has any neighbor v in S, the predecessor and successor of v in u's cyclic neighbor link are adjacent to v (facial triangles). Neither can be in T, since it would give v two adjacent T-neighbors (u and that vertex). Hence both belong to S. Propagating around the cyclic link of u, ALL its neighbors in that page belong to S. Thus every boundary T-vertex has no T-neighbor in that page. Since the page is connected, every T-vertex must touch S: otherwise a shortest path from such a vertex to S would have a boundary T-vertex with another T-neighbor. Consequently T is independent in each page, hence in G. QED. Overlapping page edges do not affect the argument.

## 3. Apply to singleton-neighbor vacancy search

At any proper 11-colouring of G-v, ALL eleven labels occur on N_G(v), else extend to G. If d(v)=11, every neighbor has a singleton label. If d(v)=12, exactly one label is duplicated, on exactly two nonadjacent neighbors; all others are singleton.

Start with S={x}, storing the specified colouring at x. Process each stored low vertex v once, using its stored colouring. For each singleton-labelled neighbor u, move that label from u to v, leaving a proper colouring of G-u. If u is high, stop: we have reached high. If u is an unvisited low vertex, store this colouring there, mark v as its parent, and add u to S. Already visited vertices need no additional state. Parent paths have distinct original vertices, and each stored colouring is actually realized by that path. This is a finite original-vertex search; no exponential orbit enumeration.

Suppose the search stops without high. All S vertices are low. At every processed vertex v, every neighbor outside S must have a nonsingleton label in that vertex's stored colouring (otherwise it was added or search stopped at high). In degree11 this means no outside neighbors. In degree12 it means at most two outside neighbors, and if two, they are nonadjacent (the same unique duplicated label). Therefore the hypothesis of Section2 holds. T=V-S is independent. In particular ALL original high vertices lie in T and H is independent.

This last condition is impossible in the arbitrary hypothetical minimum G, under the owner's BK premise:
- extend H to a maximal independent set I of G;
- each vertex of G-I originally has degree<=12 and loses at least one neighbor to I, hence max degree <=11;
- G-I has no K11 (even the elementary biplanar Euler inequality excludes K11: 55>6*11-12=54);
- conditional BK for max degree11, and Brooks/greedy for smaller max degrees, give a proper 10-colouring of G-I;
- I takes one additional label, giving an 11-colouring of G, a contradiction.

Thus the search necessarily reaches high. The theorem holds for every choice of x and every initial deletion colouring, not just for one favorable orbit. The only conditional step is exclusion of independent H (already a consequence of the repository's more general H not 3-colourable result).

## 4. What is now proved about the global unavoidability gap

The previously considered claim that a vacancy orbit cannot become trapped in low vertices is TRUE in this exact q=11 minimum-counterexample setting, for a substantive reason: triangular-page topology makes the complement of any closed all-low vacancy support independent, and the BK premise closes precisely that possibility. The general critical examples of tiny orbits in GLOBAL_VACANCY_SUPPORT_BARRIER do not invalidate this theorem: at q=3 their high set can be independent without contradicting criticality, and the q=11 examples are not biplanar.

In contrast to the weighted counting of all deletion colorings, the reachability proof is entirely on original vertices and works with just one state per visited vertex. It proves a universally unavoidable actual exchange reaching an original high, not merely a possible rank-flow path. But this does NOT prove that the high endpoint permits a colouring repair. Reaching a high vertex may leave multiple blocked labels. Nor does the theorem give edge-disjoint searches for distinct initial roots, so it does not by itself charge their number to high excess.

**Next direct obligation:** use the actual original-vertex search trees, not multiplicities of all coloring states, to force an existing repair at some high endpoint or force an exchange between two sources that defeats a high stopping condition. The target is the universal contradiction for arbitrary G/H, not refining the local move rule. Need show that the high vertices cannot collectively accommodate all degree11 starting roots in every deletion colouring, with topology and full criticality. The theorem rules out one entire class of stopping behavior (any all-low closed search) and ensures high must actually be reached. Universal Earth–Moon upper bound remains12.

## 5. Strengthening: two DISTINCT high endpoints are unavoidable

Run the same original-vertex search, but collect every high singleton neighbor B without processing high vertices, and process all discovered low vertices. Let S be its final low set and T=V-(S union B). For every v in S, two T-neighbors cannot be adjacent (they would both have to bear its unique repeated label). Hence there is no facial triangle of type S,T,T in either page.

In a page neighbor cycle at u in T, no S-labeled neighbor can be consecutive with a T-labeled neighbor. If both types occur, there must be AT LEAST TWO distinct B-neighbors among the positions: with zero B this is immediate; with one B, removing that one position leaves a path still containing both types, and there must be an adjacent transition on that path.

If |B|<=1, the page with B removed stays connected (a simple spherical triangulation n>=4 is 3-connected). Every T-vertex touching S has no T-neighbor in that page by the preceding paragraph. Shortest paths to S inside the page-B imply every T-vertex touches S. Thus T is independent in both pages, and H, contained in T union B, is at most 2-colourable. This contradicts the known conditional H not 3-colourable reduction (or remove two successive maximal independent sets containing the high colour classes, leaving Delta<=10, and apply BK with 9 colours, using the established biplanar K9 exclusion). So **B contains at least TWO distinct original high vertices**, reached by separate simple vacancy paths from the SAME fixed initial colouring using the stored-state search. No choice of additional deletion colouring is required.

There is also a forced geometric interaction when |B|=2. Since H is not 3-colourable, T cannot be independent (otherwise H within T union the two B vertices uses at most three colours). Choose a page with a T-edge. This page minus the two B vertices is connected by 3-connectivity. Some vertex u of a nontrivial T-component must touch S, and has a T-neighbor within its component. The link argument then forces u adjacent to BOTH high endpoint vertices of B in that same page. In particular if the search has only two possible stored-state high endpoints, they have a common neighbor outside the explored low set and their link-mediated regions cannot be treated as geometrically separated.

This is still not a complete high-endpoint repair: two actual original-vertex endpoints are guaranteed, but searches from different starting vertices may share them, and neither is necessarily a reducible vacancy. It removes a stronger one-endpoint global bottleneck rather than extending a local conditional configuration.
