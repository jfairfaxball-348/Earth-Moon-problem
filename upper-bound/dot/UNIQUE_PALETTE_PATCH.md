# General unique-palette reciprocal coefficient and four-color patches

29 Dec 2026, 23:30 UTC. Follows [UNIQUE_THREE_COLOR_PATCH.md](UNIQUE_THREE_COLOR_PATCH.md), with classical unique-color connectivity and AT coefficient formula credited there. The order of the ambient graph and of the induced patch is unrestricted, and the patch can now contain high vertices.

Let J=G[D] be uniquely r-colorable with independent classes V_0,...,V_{r−1}, all nonempty. Let
    m_ij=e(V_i,V_j)−(|V_i|+|V_j|−1)≥0,
    M=sum m_ij=e(J)−(r−1)|D|+binom(r,2).
The nonnegativity follows from bichromatic connectivity, not a spanning-clique-tree hypothesis.

Suppose M≤binom(r,2). Choose nonnegative integer reductions t(v) with
    0≤t(v)≤r+9−d_G(v), and t(v)≤r−1,
    sum t(v)=binom(r,2)−M.
Put T_i=sum_{v∈V_i} t(v), and choose reciprocal exponents a(v)=r−1−t(v). Require a(v)≤d_J(v), automatic in a uniquely r-colorable graph since each vertex sees all other r−1 colors. Then

    coefficient at exponents d_J(v)−a(v)
      = ± Alt(P_m(X) * product_i X_i^{T_i}) / Delta_r(X),
    P_m(X)=product_{i<j}(X_i−X_j)^{m_ij},
    Delta_r(X)=product_{i<j}(X_i−X_j).

The right side is an integer constant. If nonzero, J extends any 11-coloring of its exterior by Combinatorial Nullstellensatz. Indeed a(v)≥d_G(v)−10 makes the original target strictly below f(v)=11−d_G(v)+d_J(v), and the exponent sum is e(J).

**Proof.** The reciprocal graph-polynomial identity changes original target to a. Use the coefficient evaluation formula on grids of size a(v)+1 consisting of {0,...,r−1} with t(v) arbitrary distinct excluded values. Only permutations of the unique coloring contribute. Denominator cancellation leaves, up to fixed sign, numerator P_m(X) times product over excluded values z of (X_{class(v)}−z), divided by Delta_r(X). Include permutations excluded by the grids as zero terms (their factor vanishes). On summing over permutations this is an alternant of degree≤binom(r,2). Every alternating polynomial is divisible by Delta_r; all lower-degree pieces vanish. Only the leading monomial product_i X_i^{T_i} remains. This proves the formula. Dependence on all individual vertex labels has disappeared.

## Sufficient condition without enumerating any mark distributions

If m_ij≤1 for every pair and each class has total available reduction capacity at least its number of *missing* (m_ij=0) incident color pairs (cap each vertex at r−1 as above), then some eligible reductions give a nonzero coefficient.

Indeed let Q=product_{m_ij=0}(X_i−X_j). Then P_m Q=Delta_r and Alt(Delta_r)=r! Delta_r≠0. Expand Q in monomials. Each monomial has total degree binom(r,2)−M, and its exponent in class i is at most the number of incident missing pairs, hence can be distributed among that class's eligible vertices within the capacities. At least one monomial has nonzero alternant. This is a genuinely arbitrary-order reducibility theorem with no finite case check.

For r=4, original degree13 vertices can be included unmarked (capacity 0); degree12 vertices can be marked once, degree11 twice. Uniqueness can be certified by propagating colors from an initial K4 where each new vertex has neighbors in three different known color classes, but the formula also applies with any other proof of uniquely 4-colorable.

## Exact four-color algebra (local color-pair distributions, not graph orders)

For r=4, M≤6 and sum T=6−M. We checked all 5005 distributions of the six m_ij and four T_i with total 6. [unique_four_patch_table.json](unique_four_patch_table.json) has the exact integer constants; [verify_unique_four_patch.js](verify_unique_four_patch.js) independently expands formal monomials and reads the coefficient of X0^3 X1^2 X2 in the alternant. All 5005 values verified.

For **every** edge-excess distribution with M=0..5 there exists a mark class distribution of total 6−M with nonzero alternant. Thus if each color class has available reduction capacity at least 6−M, the four-color uniquely colored patch is reducible for any M≤5. For M=6 (no marks), 376 of 462 distributions nonzero; 86 cancel. The squarefree sufficient condition above always applies when all six extra pairs occur once. Actual capacities may be much smaller; directly test eligible distributions.

|M|edge distributions|all (m,T) distributions|zero coefficients|edge dists with no nonzero mark distribution|
|---:|---:|---:|---:|---:|
|0|1|84|60|0|
|1|6|336|156|0|
|2|21|735|237|0|
|3|56|1120|128|0|
|4|126|1260|360|0|
|5|252|1008|156|0|
|6|462|462|86|86|

This local finite algebra has an explicit arbitrary-order proof obligation; it is not a new graph-order exclusion. Occurrence of a useful uniquely colored low/high patch remains to be proved, particularly when triangle propagation meets a conflicting same-color edge. For r=3 this specializes to the simpler exact theorem in [UNIQUE_THREE_COLOR_PATCH.md](UNIQUE_THREE_COLOR_PATCH.md).
