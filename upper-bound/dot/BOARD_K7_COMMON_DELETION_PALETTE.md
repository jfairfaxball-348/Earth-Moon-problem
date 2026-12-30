# If common deletion set is a high K7: exact exterior palette lock and degree-two boundary incidence

30 Dec 2026. Actual board K maxdegree8, chi8, no K8, J intersection of all induced 8vertex-critical sets = all single deletion candidates. Consider the specific structurally possible case J=U=K7 consisting entirely of degree8 vertices of K. This is NOT asserted unavoidable. From common set min degree>=6 and six reachable high candidates, it is the smallest all-high clique possibility. All assertions hold for arbitrary-size K outside this clique.

Write W=K−U. Each x∈U has exactly TWO neighbors in W. These are distinct. Since K−x is 7colorable, K−U is 7colorable. In a proper7coloring K−x, U−x uses SIX distinct colors. The two W-neighbors of x must BOTH use the seventh color c: if they were different, one must supply missing color c exactly once (otherwise x could color), and transferring that outside neighbor color to x would make an outside vertex a deletion candidate, contrary J=U. In particular the pair of W neighbors is NONADJACENT.

## 1. Exact palette constraint in EVERY proper7coloring W

Freeze any proper7coloring of W. For each U vertex, its list among7 labels excludes one or two neighbor colors (size6 or5). If x sees TWO different outside colors, then U−x cannot have a system of distinct list representatives: such an extension to K−x would violate preceding forced equality. Since U−x clique6 and all six lists size>=5, Hall can fail ONLY if all six lists are the SAME five-set (every remaining U vertex sees exactly the same two-label exterior palette).

If there is any two-label row, apply argument to it to conclude all other six are two-label rows with same palette. Apply to another of these six to force first row palette same too. Thus EVERY proper7coloring W has one of exactly two global types:
- all seven rows monochromatic with ONE COMMON label (if all rows single-color but differ across rows, their six-lists satisfy Hall for U, contradiction K non7);
- all seven rows use two distinct labels, the SAME unordered pair at every row.

In particular any coloring of K−x restricts to the first type on W: x row monochromatic, so all exterior U-boundary vertices share a common label c. Conversely in this first type any six-label permutation on U−x extends freely using labels other than c.

## 2. Every exterior boundary vertex touches at most TWO U vertices

Take any outside vertex y adjacent to U, with a=|N(y)∩U|>=1; choose x∈U adjacent y and a proper7coloring K−x. All boundary positions have common color c, as above. In ANY of the six-label permutations on U−x, y must be frozen (no alternate legal single-vertex recolor): otherwise recoloring y away from c would make x's pair of outside neighbors different (other still c), contrary x deletion state. Since y cannot be complete to U (K8), a<=6, so the a−1 neighbors of y in U−x occupy a proper subset of the SIX non-c labels. Given ANY non-c label d missing at y's W-neighbors, choose permutation of U−x avoiding d on all y's U-neighbors, then y could change to d, contradiction. Thus y's W-neighbors must use ALL six non-c colors. Since d_K(y)<=8,

    6 <= d_W(y) <=8−a, hence a<=2.

If a=2, d_W(y)=6 and its six external neighbors have six distinct non-c colors. If a=1, d_W(y)=6 or7 and at most one repeated non-c label. This holds for any proper7coloring W of the monochromatic-boundary type (can extend to K−x for any choice). All original low/high distinctions within K irrelevant here; K itself original-low.

## 3. Boundary pair graph and Kempe restriction

Let B be multigraph on all W vertices adjacent U, with one edge for each row x joining its pair of outside neighbors. It has seven edges, no loops, maxdegree2 by §2, possibly parallel edges (two U rows can share same pair). In the monochromatic-boundary coloring c, choose any other label d and a connected component of the c/d-induced graph **in W**. Switching its colors yields another proper7coloring W. By §1, the set of B vertices in the switched component must be:
- empty or ALL B vertices (still monochromatic boundary), or
- a perfect-cut side of B (one endpoint of EVERY row edge, then all rows use {c,d}).

For each d there can consequently be at most TWO actual Kempe components of W touching B. If two, their B vertex sets give a bipartition of B with every edge crossing; if B has an odd cycle, all boundary vertices must lie in a single c/d component for EACH of six d. This is a genuine arbitrary-size palette-connectivity constraint, not an assertion that the boundary pairs can always be forced different.

## 4. Relation to other board reductions

At least seven distinct exterior positions (14 row incidences, max2 each), all low in original G because they belong to K. Since J=U, these positions are not transferable single-deletion candidates, though one may try joint deletion switches. The outside W graph can have arbitrary size; these constraints may aid induced odd-cycle/planar face arguments or exterior augmentation. No proof yet excludes this exact K7 J structure, nor other J cases (nonclique/high+low). Universal upper bound remains12.

## 5. Odd boundary-pair graph forces an additional large exterior critical support

Suppose B has an odd cycle. Its all-two-label type from §1 impossible, because those two labels would properly 2color B. Thus all boundary positions Z are forced MONOCHROMATIC in EVERY proper7coloring W. We have |Z|>=7, all pairwise nonadjacent in W, d_W(z)<=7, d_K(z)<=8.

For every distinct p,q in Z, W+pq is not7colorable and maxdegree<=8. We show there is a pair whose augmentation contains no K8. Otherwise for every p,q there is a K8 using added edge, so common K6 C_pq in W, all its vertices outside Z. Fix p, compare C_pq and C_pr. Both six-subsets of N_W(p) of size<=7. If different, union has7, intersection>=5. Any vertex a in intersection is adjacent to other6 of union (both sets cliques), AND all three distinct boundary p,q,r, so degree>=9 in W, contradiction. Hence C_pq same clique for all q. Each member would be adjacent to other5 clique vertices and ALL |Z|>=7 boundary vertices, degree>=12, contradiction. Choose pair with no K8.

Any vertex8-critical F' in W+pq contains the added edge or else W non7. If F' were Catlin (8-regular), all vertices except p,q have degree8 in W within F' and cannot touch any other W vertex. p,q each degree7 within F'−pq and d_W<=7, so also no extra W-neighbors. Thus F'−pq an isolated W component (connected, Catlin has no bridges), with ONLY boundary vertices p,q because all other boundary positions degree_W<=7. In a proper7coloring W, independently permute this component to give p,q color different from a third boundary position (exists |Z|>=7). Contradicts forced monochromatic boundary. Hence no Catlin exception.

Using existing independently replayed order<=22 classification, this augmentation must contain an unknown 8critical F' with n>=23 and >=13 degree8 vertices by non-Ore KY. At most TWO newly raised degree8 positions caused by pq. Therefore W itself contains at least ELEVEN original degree8 board vertices (outside U; each degree8 in W also degree8 K with no U-neighbor), all existing S overloads relative to any v∈U as defect. In particular in this specific J=high K7 / odd boundary-pair regime, the actual arbitrary-order board requires **at least 11 old overloads**, not merely4, supplied by a distinct exterior critical witness after one edge augmentation. The augmentation need not be biplanar, but published degree8 finite graph classification independent of planarity applies. No additional graph-order enumeration.

## 6. Bipartite B: cheap augmentations except high matching case

If B has a length-two path a-b-c with distinct endpoints, add edge ac (forbids two-label type, since those endpoints equal in every B bipartition) and any B row edge disjoint from {a,c} (exists since 7 edges maxdegree2; forbids mono). Each endpoint gains<=1, so Delta<=8. If B has no such path but contains parallel row edges, or B matching has any boundary vertex a of W-degree<=6, choose a as a slack pivot (parallel pair vertex has two U contacts so d_W<=6), and a row bc in a different component. Add ab,ac: in two-label type b,c opposite so cannot both avoid a; monochromatic type also impossible. Pivot gains2, other endpoints1, all degrees<=8. Thus W augmented by two edges is non7 with maxdegree8. **K8/Catlin exceptions not yet excluded in these two-edge bipartite cases**; the monochromatic-only isolated-Catlin argument is not valid if a new bichromatic boundary type is allowed. Requires separate analysis.

If B is a matching (seven disjoint rows, 14 boundary vertices) AND every boundary vertex has W-degree7, then each is degree8 in K with its one U contact. In this case old-overload count for v∈U is at least12 (there are at most2 boundary vertices adjacent v and hence newly raised; other12 already degree8 in S). So even the case without a cheap augmentation has large forced support. Again only J=high K7 regime, not universal board contradiction.
