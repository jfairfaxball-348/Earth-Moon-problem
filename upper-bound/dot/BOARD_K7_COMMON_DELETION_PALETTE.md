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
