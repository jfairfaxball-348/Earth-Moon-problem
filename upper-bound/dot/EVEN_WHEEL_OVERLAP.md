# Clean even-wheel overlap: arbitrary-length polynomial compression

29 Dec 2026. Complements [BATCH_SIGNED_TRANSFER.md](BATCH_SIGNED_TRANSFER.md) and [FREE_REGION_CYCLE_COMPOSITION.md](FREE_REGION_CYCLE_COMPOSITION.md). In an actual counterexample, a low-even-layer induced wheel centered at a degree-11 vertex cannot have another degree-11 rim vertex (the wheel is reducible with this bonus), so the distinct centers of clean free wheels are not in each other's rims. We handle certain interacting wheels as a direct list extension, without a planar quotient.

Let W be a wheel with an even chordless rim of length l≥4, center x of original degree11 and all original rim degrees12. Let S be a nonempty subset of designated shared rim vertices, with h=|S|. In cyclic order call them u_i, and let L_i be the length of the rim segment from u_i to u_{i+1}, indices cyclic. Orient spokes from x and rim forward. Fix center exponent l−1 and exponent 1 at all nonshared rim vertices. The remaining coefficient polynomial in X_i (shared vertices) is homogeneous of degree h+1:

    F_W(X)=−(sum_i X_i) product_i B_i
             + sum_{i:L_i even} X_i X_{i+1} product_{j≠i} B_j,
    B_i = X_i+(-1)^{L_i} X_{i+1}.                    (1)

This exact compression depends only on segment parities, not their lengths.

Proof: taking the center coefficient from its spokes gives −sum_{all rim vertices} X_v. For a shared summand, the rim polynomial factors by segments. Extract exponent 1 at each internal segment vertex: successively (X_a−X_t)(X_t−X_b) maps to X_a+X_b at coefficient X_t; by induction a length-L segment maps to X_a+(-1)^L X_b. For a nonshared summand at internal position j of a segment, extract exponent 0 there (because the center summand supplies its exponent1), which splits the path polynomial with the middle variable set to zero. This gives (-1)^{L−j} X_a X_b. Summing j=1..L−1 gives −X_aX_b for L even, zero for L odd. Incorporate the outer minus sign, proving (1).

For h=1, the formula is F=−X^2 (the wheel transfer at a rim vertex). For h=2 with opposite parity shared vertices, F=(U+V)(U−V)^2 up to orientation sign; for same parity F=−(U+V)(U²+V²).

## Clean overlap theorem

Suppose two such wheels share exactly h≥1 rim vertices, their centers distinct and outside the other rim, and every edge in the union-induced patch belongs to one of the two wheels (no extra contacts).

* If h=1, the two coefficient polynomials multiply to X^4. The shared vertex has internal degree6 and hence list exponent cap4. Unique variables have valid exponents by construction, so the union is reducible.
* If h=2 and the shared vertices are adjacent in both wheels, their common edge is counted twice in the product but only once in the union. Orient it the same way in both, divide F_1 F_2 by that factor U−V. Result up to sign (U+V)^2(U−V)^3 has coefficient −2 at U^3 V^2. Both shared degrees are 5, list caps3, so reducible.
* If the shared set is independent in the union, there are no common edges and each shared vertex has internal degree6, cap4. It suffices that F_1 F_2 have any nonzero monomial with each exponent≤4. This always works for h≤4 (also h=5 verified, but h≤4 suffices for independent intersections of even rims of length≤8 at degree-11 centers). Exact local parity/order table: fix order 0..h−1 in wheel 1, try each cyclic order in wheel 2, and every segment parity vector of even sum in both wheels. Enumerate product terms with shared exponents≤4, all integer coefficients. All h=1:1, h=2:4, h=3:32, h=4:384 patterns succeed. The check even covers parity vectors not realizable at a small specific rim length. This finite algebra is about possible shared endpoints of arbitrary-length compressed cycles, NOT an order-by-order graph exclusion.

For arbitrary h, if every segment of each wheel is even, F_W has all coefficients nonpositive: in (1) each positive correction term can be paired with two distinct base occurrences (choose mark one endpoint and orient its incident factor to the other). A base occurrence can be paired with at most two corrections since only its marked vertex's incident segments qualify. Hence no positive coefficient survives. The balanced monomial X_i^2 product_{j≠i}X_j has coefficient −1 by the even-wheel transfer theorem. Product of the two balanced monomials at the same i has exponents (4,2,...,2); no cancellation because both coefficient polynomials nonpositive. Thus this parity-uniform overlap works with arbitrary h as well.

## Global patch propagation, regardless of overlap cleanliness

If one wheel/free region is already paid and deleted, any other clean even wheel sharing a rim vertex is absorbed simply by greedy peeling: its center x11 loses the shared neighbor, then its rim loses both x and its already deleted rim neighbor, and the activation travels around the cycle. A cross edge from the deleted region to the other wheel's center pays it greedily; a cross edge to a rim vertex pays it by [BATCH_SIGNED_TRANSFER.md](BATCH_SIGNED_TRANSFER.md). Thus a single paid seed absorbs every wheel in its connected intersection/adjacency network, even if the union of the wheels has extra contacts. The initial payment remains the issue.

## Scope and next work

This is a direct contradiction for the clean two-wheel overlap cases above at any ambient order, and a nonlocal propagation mechanism across arbitrary networks of such wheels. It does NOT cover arbitrary extra cross contacts when neither wheel is already paid, high degree-13+ rim vertices, or non-induced wheels. Agent 4's prior global packing gives interaction-or-dormant dichotomy, but it does not force these clean interactions or that every root has an even low induced wheel. Need bridge that occurrence gap. No universal bound yet.
