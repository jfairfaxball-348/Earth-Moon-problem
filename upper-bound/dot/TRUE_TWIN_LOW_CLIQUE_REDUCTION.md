# True twin degree-eleven clique reduction, sizes five through seven

30 Dec 2026. Unconditional geometric reduction in minimum-order biplanar counterexample, independent of number of high vertices. Uses only ordinary planar face constraints, K3,3/K5 nonplanarity, classical K9 non-biplanarity (Battle–Harary–Kodama/Tutte, recalled by Beineke–Harary, [The thickness of the complete graph](https://doi.org/10.4153/CJM-1965-084-2)); Euler edge counting ALONE does not exclude K9. (The preexisting no-low-K8 theorem separately excludes size8; do not use it in the proof for sizes5..7.)

**Theorem.** G cannot contain a clique D of t∈{5,6,7} original degree11 vertices having identical exterior neighborhood N (adjacent true twins). No assumption on original outside degrees or H.

Since each vertex has t−1 internal neighbors, |N|=12−t. Call a pair of distinct outside vertices good if in BOTH planar layers they have edges to a common connected component of the induced layer on D (component may differ by layer). If a good pair u,v is nonadjacent in G, delete D and identify u,v by contracting paths from u to v through the appropriate D component in each page, deleting unused D vertices. Smaller quotient biplanar; minimality gives 11 colors lifting to H=G−D with u,v equal. Thus N uses <=11−t colors, leaving >=t available for clique D. Contradiction.

Accordingly it suffices to find a set of >=9−t pairwise good vertices in N: if all pairwise adjacent, D plus set would be K9, impossible. At least one pair nonadjacent then reduces. We prove such a set always exists.

## Case 1: D connected in both pages

At most two N vertices have all t contacts to D in a single specified page (three such would give K3,3 since t>=3). Call them exclusive to that page. Every other vertex is dual, touches D in both pages and all dual pairs good. If two exclusive vertices exist in each page, then every dual vertex has at most two contacts in EACH page: three contacts alongside the two complete exclusive vertices would give K3,3 in that page. But t>=5, contradiction as there is at least one dual (N>=5 for t<=7). Thus at most THREE exclusive vertices total. At least |N|−3=9−t dual, done. Shared spokes only increase contact count and do not affect this argument.

## Case 2: One page induced on D disconnected, with a component A of size>=3

Other page D connected (it contains all cross-component clique edges). Fix w∈D−A, which has edges in other page to ALL of A. At most ONE outside vertex can fail touching A in disconnected page: two such outside vertices plus w would have all edges to any three A vertices in other page, K3,3. Among outside vertices touching A, at most two lack contact in other page (exclusive to disconnected page). Hence at least |N|−3=9−t outside vertices both touch A in disconnected page and touch connected D in other. Pairwise good, done.

## Case 3: A disconnected page has only components of size <=2

The other page contains complete multipartite graph between these components. If t=7, one can partition components into shores of sizes >=3 (2+1 vs rest or three singleton vs rest), giving K3,3, impossible. For t=6, same unless components exactly three pairs (2+2+2). For t=5, possible only 2+2+1 or 2+1+1+1 (all singles gives K5 other page).

### t=6: three pairs

Other page contains octahedron K_{2,2,2}, a planar triangulation. In its restricted embedding each outside vertex lies in a face of this triangulation and all its neighbors in D on this page belong to that face; at most3. Thus every outside vertex has >=3 contacts in disconnected page, touches at least TWO of its three pair components. Any two such component signatures intersect. At most2 outside vertices lack contacts in connected other page (exclusive to disconnected page). Therefore at least |N|−2=4 vertices pairwise good; need only3. Done.

### t=5: components 2+2+1

Let A,B pair components, w singleton. Other page contains wheel W4: 4-cycle on A∪B alternating A,B, with center w. W4 is 3-connected planar, its facial structure in any plane embedding four triangles (each w + one A + one B) and one quadrilateral (A∪B). No face contains w and both of A, or w and both of B. An outside vertex touching ONLY A on disconnected page must contact w and all of B on other page, impossible by face structure. Likewise singleton signature B impossible. At most ONE outside vertex has only singleton signature {w}: two such vertices contact all of A∪B in other page, as does w, yielding K3,3. All remaining outside vertices touch at least two of three disconnected components. Among these, at most2 are exclusive to disconnected page. At least |N|−1−2=4 vertices touch >=2 of 3 components and also connected other page; any pair shares a component, done.

### t=5: components 2+1+1+1

Other page contains K5 minus edge between the two vertices of unique pair component A, a planar triangulation. Its triangular faces cannot contain both nonadjacent A vertices. Every outside vertex must therefore touch A in disconnected page: otherwise both A contacts on other page force same triangular face, impossible. Among these at most2 are exclusive to disconnected page. At least |N|−2=5 vertices good pairwise, done.

This covers every case. The face arguments use restricted planar subgraph in D: an outside vertex is located in a single face of that subgraph, and all original edges from it to D in that layer stay within closure of that face. Extra/shared edges only restrict further. QED.

## Application to Gallai clique leaf blocks

In a Gallai component of low11 roots, private (noncut) vertices of the same clique block are adjacent and have the same neighbors INSIDE that entire component. If >=5 such private vertices have identical exterior neighborhoods in G (e.g. leaf clique order>=6 with no asymmetries outside component), prohibited immediately. Hence every such leaf block has actual asymmetric exterior neighbor(s); masks in MULTI_LABEL_GALLAI_ROOT_BATCH can exploit differences of private vertices (one reserved-color available, another absent impossible in canonical bad block). If region full-payment and high triangle exterior, asymmetric ordinary neighbors are forced by profile difference to see all three exterior highs, so can charge to global high incidence surplus; if they all see every seed label, cannot simply assign them to a reserved class, requires another repair.

t=4 remains not covered by above count: if both layers D connected, exactly2 exclusives per page and four duals can avoid K9 count (D+dual K8). If no-low-K8 used, that dual clique must contain a high. Further face analysis of exclusive-pair cyclic orders puts all duals into same common-matching contact pattern, but this alone doesn't prove reducibility. Disconnected t4 also requires separate analysis. t<=3 likewise open. No claim eliminating every clique root block or universal bound.
