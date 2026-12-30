# Uniquely three-colorable low patches: arbitrary order, 56 color-class coefficient cases

29 Dec 2026, 23:27 UTC. A new general list-extension criterion complementary to [TWO_SOURCE_DEFECT_FLOW.md](TWO_SOURCE_DEFECT_FLOW.md). It applies to arbitrary-size uniquely 3-colorable induced patches, not only named fans or bounded triangle chains. Classical ingredients: the coefficient evaluation formula / [Alon–Tarsi](https://www.numdam.org/articles/10.5802/aif.1707/), the standard unique-colorability pair connectivity property, and related unique-colorability AT methods (see [Hefetz, Weighted colorings and Alon–Tarsi choosability](https://oc.g-scop.grenoble-inp.fr/fichiers/hefetz.pdf)). The particular reciprocal-exponent reduction below is derived here; no claim of literature priority without further review.

## Theorem

Let J=G[D] be an induced graph all of whose original degrees in G are 11 or 12. Suppose J is uniquely 3-colorable, with independent classes V_0,V_1,V_2 of sizes n_i. Set n=|D|, e=|E(J)|, and m=e−(2n−3). For i<j define m_ij=e_J(V_i,V_j)−(n_i+n_j−1). These are nonnegative because each bichromatic graph is connected (otherwise swap colors in just one connected component, violating unique colorability). Their sum is m.

Assume 0≤m≤3, and choose t=3−m distinct original degree-11 vertices (marks), with color-class counts t_i. Define

    R(X_0,X_1,X_2)=product_{i<j}(X_i−X_j)^{m_ij} * product_i X_i^{t_i}.
    K = Alt(R)/[(X_0−X_1)(X_0−X_2)(X_1−X_2)].

Here Alt sums the six variable permutations with their signs. R has degree 3, so K is an integer constant. If K≠0, J is list-colorable from lists of size at least 11−d_G(v)+d_J(v), and can be removed from any minimum counterexample. This is valid for arbitrarily long patches. In particular:

* m=0: choose three low11 marks with multiplicities (2,1,0) up to permutation; K=±1.
* m=1: **any two distinct low11 marks**, irrespective of their color classes, work (|K|=1 or 2).
* m=2: one low11 mark works except: if both extra edges are on same color pair, a mark in the third class fails; if the two edge-color pairs differ, a mark in their shared class fails. All other cases give |K|=3.
* m=3: **no degree-11 marks required; every extra-color-pair distribution works**, |K|=3 or 6. Thus any uniquely 3-colorable low patch with e=2n is degree-minus-one choosable, at any order (original degree12 vertices all get lists of size d_J−1).

A spanning 2-tree with an additional m compatible edges is one easy way to certify unique 3-colorability, but is not required.

## Proof by reciprocal exponents and six permutations

Orient edges in the graph polynomial P from the lower class index to the higher. Set r(v)=1 at marks, 2 at all other vertices. Then sum r=2n−t=e. The reciprocal substitution

    P(1/X) * product_v X_v^{d_J(v)} = (−1)^e P(X)

shows that the coefficient at exponents d_J(v)−r(v) is up to sign the coefficient at r. The former exponents lie strictly below the available list sizes: at original degree12 require r≥2, and at original degree11 require r≥1. All d_J(v)≥2 by unique 3-colorability (if a vertex saw fewer than two other colors, its color could change), so these target exponents are nonnegative.

Evaluate the coefficient at r by the multivariate Lagrange/AT coefficient formula, using {1,2} as the test grid at marked vertices, {0,1,2} elsewhere. The only nonzero evaluations of P are proper colorings, namely the six permutations of the unique color partition, subject to the marks. For an assignment (x_0,x_1,x_2), a permutation of (0,1,2), polynomial numerator is product_{i<j}(x_i−x_j)^{e_ij}. The full three-point grid denominator is, up to fixed sign, product_{i<j}(x_i−x_j)^{n_i+n_j}. At each mark we have omitted the grid value 0; its missing denominator factor is x_i. Include that factor in the numerator; if the marker would be assigned zero the resulting evaluation is zero anyway. The entire contribution is thus, up to a global sign independent of permutation,

    (product_{i<j}(x_i−x_j)^{m_ij} * product_i x_i^{t_i})
      / product_{i<j}(x_i−x_j).

Summing over all six permutations gives exactly ±K. Nonzero coefficient gives the claimed list-colorability by Combinatorial Nullstellensatz. No bound on patch order or on the number of external high vertices is used.

The 56 nonnegative distributions of the three extra-edge counts and three mark counts with m+t=3 can be checked by a six-term integer sum at (0,1,2). [unique_three_patch_table.json](unique_three_patch_table.json) records all cases, and [verify_unique_three_patch.js](verify_unique_three_patch.js) checks the table independently by formal polynomial expansion/alternation. Summary:

| m extra edges | distributions | zero | nonzero magnitudes |
|---:|---:|---:|---|
|0|10|4|1 (6)|
|1|18|0|1 (12), 2 (6)|
|2|18|6|3 (12)|
|3|10|0|3 (6), 6 (4)|

## Scope and actual all-order target

This generalizes arbitrary-length constructions by reducing the integer certificate from an |D|-variable polynomial to a degree-three three-variable alternant. Need prove occurrence of such a patch in a genuine counterexample. A triangular face-chain can produce a uniquely 3-colored patch until a conflicting chord or a high vertex barrier; the density budget m+t=3 is very modest. For more excess edges, orient/drop an edge is NOT automatically valid for a fixed-list comparison (extra edges impose constraints), and no assertion about m>3 is made. If a patch has several proper 3-color partitions, contributions may cancel; uniqueness cannot be assumed just because the three-coloring found is valid.

A further promising generalization is to uniquely r-colorable patches: the same formula yields a degree-binomial(r,2) alternant, one extra variable per color, independent of graph order. Mark deficits can be more flexible at r≥4 and can include some original high vertices, but occurrence still needs proof.

Late cross-check: among the 264 tbA directed low-low witnesses in [two_source_flow_controls.json](two_source_flow_controls.json), 36 had a verified seed-edge triangle propagation spanning 2-tree, compatible coloring of all induced edges, and an eligible mark choice containing x whose reciprocal target reduces to exactly two valid slack sinks in the saved order. For each, independently computed the actual full patch coefficient by the forward two-source signed flow recurrence; every magnitude exactly equaled |K| from the color-class alternant. This is in addition to the independent 56-case formal polynomial verifier, and uses only the existing fixed graph as calibration.
