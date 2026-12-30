# Weighted maximum independent seeds force high-neighbor excess budgets

30 Dec 2026, 12:15 UTC. **New arbitrary-H global seed mechanism**, not prescribing high classes. Uses only weighted independent-set exchange for structural inequalities; stopping uses BK (owner assumption) or published residual criteria separately. This can force substantial degree loss from high vertices with sparse/low-weight high neighborhoods, even if original high degree is huge.

Let original low degrees11/12, highs>=13, q(v)=max(0,d_G(v)-12). Choose s=1,2,3 successive maximum-WEIGHT independent sets I_j in remaining graph, with fixed positive ORIGINAL vertex weights w(v). (Ties arbitrary.) Remove each, color it its own label. For any surviving v at each step, replacing all its neighbors in I_j by v is independent. Thus

    sum_{u in N(v)∩I_j} w(u) >= w(v).          (A)

In particular at least one neighbor lost each step. Let L(v) be number of total neighbors in union I_1..I_s (distinct), let B(v) be removed ORIGINAL high neighbors, and let e(v)=w(v)−1 with low weights initially1. Summing (A):

    L(v) + sum_{h in B(v)} e(h) >= s(1+e(v)).

A surviving bad vertex for BK cap12−s has residual degree>=13−s, hence original high and

    L(v) <= q(v)+s−1.

Therefore every surviving bad high must satisfy

    sum_{h in B(v)} e(h) >= s e(v)−q(v)+1.       (B)

This is a **weight-aware high-supply requirement at all graph orders**. Unlike prior high seed colorings, independence classes are determined by maximizing weights on the ENTIRE current graph; large low-neighbor supply is forced by exchange when high supply insufficient.

## 1. Linear original excess weights

Take w(v)=1+q(v), low weight1. Then

    sum_{h in removed original-high neighbors of v} q(h)
        >= (s−1)q(v)+1                     (B1)

for every surviving bad high. In particular S=3 residual Delta<=9 is guaranteed if EVERY original high v satisfies sum_{h∈N_H(v)} q(h) <= 2q(v). (Includes arbitrarily high original degrees and H degrees/size; may hold even if H not 3-colorable, e.g. high-excess center surrounded by low-excess highs subject to reciprocal condition below.) S=2 condition <= q(v) guarantees Delta<=10. S=1 any high with no high neighbors must be adequate; its rejection implies one max-weight independent set contains >=q(v)+1 low neighbors, lowering to<=11.

More importantly (B1) involves ONLY removed high neighbors. If bad v has surviving high neighbors C, their q weights SUBTRACT from total available at v, so

    sum_{h in C} q(h) <= sum_{h∈N_H(v)} q(h) − (s−1)q(v)−1.

Thus the actual residual bad high subgraph has variable weighted neighbor quotas inherited from original H. E.g. in s3, every surviving bad vertex with total original high-neighbor weight <=2q(v)+1 has NO surviving high neighbors at all. Could apply small-high-clique/Ore stopping if low residual high positions also controlled.

Caution global condition with uniform q may imply H low average/degenerate (e.g. all q=1 for s3 gives maxdegree2); for nonuniform weights, a uniform inequality sum neighbor q<=2q implies spectral radius<=2 and thus H 3colorable. The gain is **individual and residual** criterion, not a claim the uniform spectral condition creates a new χ(H)>3 family.

## 2. Arbitrary variable excess weights

Choose any nonnegative e(h) for highs, low weights1. Define margin

    M_h = s e(h) − q(h) +1.

If M_h>0, every surviving bad h must lose other highs of total e-mass >=M_h. If total original neighbor e-mass is <M_h, h cannot be bad (no matter its actual low degree). If total original mass minus e(g) is <M_h, then h cannot be bad while its high neighbor g survives. Thus choose weights to get exclusion of specific residual high adjacencies, or triangles. These inequalities can be checked directly on actual H and q. Finding e such that all targets met may be infeasible (e.g. dense K4 with uniform small q), but can optimize partial cover without committing high labels. For uniform e=q times lambda>0, threshold is (s−1/lambda)q+1/lambda; large lambda approaches requiring s*q lost mass, but smaller lambda better rewards low-neighbor losses. A lex superincreasing weight by original degree gives a different property: every surviving high must have some removed neighbor of AT LEAST its original degree in EACH round, hence s distinct uphill/equal high neighbors. Choose base n+1 so one degree level outweighs all lower-weight possible neighbors.

## 3. Low roots as protective blockers

Set weights low11=1−epsilon, low12=1, high=1+e(h), 0<epsilon<1. Every low12 vertex that ends with residual degree12−s has lost exactly ONE neighbor in each round. From (A), that unique blocker has weight>=1, so cannot be original root11. Therefore ANY low12 vertex adjacent a selected original root is automatically lowered at least one extra unit (residual <=11−s). In particular, after s=1, high residual degree>=11 ordinary vertices are not adjacent ANY selected root11. With high e(h)>0 the same prohibition to a lone root blocker holds for bad high vertices.

An optional maximal-size maximum-weight tie helps identify exchanges but is not needed for (A). Do not claim unique-blocker neighbors form clique for arbitrary weights; replacing one blocker by two nonadjacent neighbors only improves if their summed weights exceed blocker weight. This can be used explicitly for blockers of comparable excess.

## 4. Potential high-core criterion from weighted quotas

We can impose residual high degree cap on survivors via (B) even without constructing seed classes of highs. If h high survives with final degree d_R>=12−s+j (j>=1), then L<=q+s−j and (A) gives

    sum lost high e >= s e(h)−q(h)+j.

Thus original total high-neighbor mass M_total(h), after excluding any anticipated surviving neighbors C, gives explicit upper bound on residual degree:

    d_R(h) <= min(d_G(h)−s, 12−s + q(h) − s e(h) + M_total(h) − sum_{g∈C}e(g)).

Use floor for noninteger weights. This allows Rabern small-high-clique/Ore stopping conditions in RESIDUAL_SMALL_HIGH_CLIQUE_STOPPING, not only max degree. A critical witness containing h and its surviving high neighbors C consumes their weights as above, so constraints can be applied to whole induced high witness subgraph rather than arbitrary final graph.

## Open
Need find weights / patches / root deletions making (B) or the residual clique/degree criteria unavoidable in every G. Linear weights alone do not prove arbitrary H case; actual low domination, degree excess, and planarity should be used to exclude bad weighted core. This adds a genuine arbitrary-size mechanism, not increasing finite graph order. Conditional on BK if concluding from residual Delta caps; exchange inequalities unconditional. Universal bound remains12.
