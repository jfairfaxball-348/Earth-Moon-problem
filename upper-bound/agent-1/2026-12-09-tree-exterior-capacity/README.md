# Exterior charge from a low tree: limits on active attachments

Assume G is 12-critical with maximum degree 12, and C is a whole low component that is a tree. Give its two sides signs + and −, and give a vertex a of K=G−C the signed weight w(a)=|N(a)∩C+|−|N(a)∩C−|. From the [block conservation and footprint switch](../2026-12-09-gallai-block-switch/) each high meets C at most twice, and every proper eleven-colouring of K assigns weight sum |C+|−|C−| to every colour. This extends [Agent 3's signed-transfer method](../agent-3/SIGNED_TRANSFER_AND_ODD_RIM_CONTACTS.md) to a general low tree. There is no unavoidability claim here.

A nonzero weight freezes its site in every exterior colouring, so such a site has residual degree at least ten. Call degree-ten sites of nonzero weight active. The initial active set A consists precisely of degree-12 vertices seeing two vertices of the **same** side of C, and its weights are ±2.

## Transfer and active cliques

Delete an active x. Its ten neighbours are rainbow, with all labels but x's own, in every exterior eleven-colouring. Every proper colouring after deletion extends, and substitution of the missing-label indicator gives the new weight w(y)−w(x) at every neighbour of x and shifts the conserved constant by −w(x). Weight-zero sites of degree at most ten may be deleted without changing the weights or constant. This keeps the invariant in **all** proper colourings at every stage.

Adjacent active sites have identical weights (deleting one would otherwise leave the other nonzero at degree nine). The active induced graph is a disjoint union of cliques. Otherwise along an induced active P3, the three old labels are distinct because the middle site's neighbours are rainbow. Recolour both endpoints to the middle's old label and the middle to one endpoint's old label. This is proper by each site's neighbour rainbowness and removes the nonzero weight of the other endpoint from its old label, impossible.

For an active clique Q, to remove all of Q choose any representative x∈Q and transfer at x. The others now have weight zero and degree at most nine; delete those without transferring. The resulting weight at an exterior vertex is reduced by w(x) exactly when it sees this representative. Its new degree is reduced by its **whole** contact count into Q. The representative is freely chosen. Different initial active cliques are anticomplete, so unaffected initial cliques can be removed in any order.

## Capacity table

Outside C and A, the possibilities are the following. Here a clique's sign is the sign of its initial weight, and a contact counts an actual neighbouring vertex of A.

| Exterior site | Residual degree / initial weight | Constraints on contacts to A |
| --- | --- | --- |
| High, two contacts to opposite sides of C | 10 / 0 | None |
| High, one contact to C | 11 / ±1 | At most one |
| Low in another component | 11 / 0 | At most two; if two, opposite signs in singleton active cliques |
| High, no contact to C | 12 / 0 | At most two cliques, at most two vertices per clique; two cliques of the same sign allow just one vertex each |

Proof. Degree-ten weight-zero sites cannot be adjacent to active sites. For a degree-eleven site, removing a clique by transferring from a neighbour makes its weight nonzero (the old weight is 0 or ±1, the transfer ±2). Hence it can have only one contact in that clique, or would drop below ten. With old weight ±1 the new active weight is odd. It cannot then be adjacent to an unchanged active site of even weight in a different clique. With old weight zero, an active neighbour in a different clique must have the opposite initial sign. Three cliques are impossible by choosing two of the same sign. If there are two opposite cliques, after removing one the exterior site is active and joins the other; the clique property makes it complete to the other clique. Since its contact there was at most one, that clique was a singleton. Reverse the roles for the other.

For a degree-twelve site, removing one clique by transferring from an actual neighbour leaves nonzero weight, so it has at most two contacts to that clique. If it met three cliques, remove two of the same sign using adjacent representatives. A nonzero weight of magnitude four would remain; either its degree is below ten, or it is active adjacent to a surviving initial active vertex of magnitude two. Both are impossible. With exactly two cliques of the same sign, removing both gives the same degree constraint, so total contacts at most two. With two opposite signs and total contacts above two, the site must be complete to both cliques: otherwise choose a nonadjacent representative in one and an adjacent one in the other, leaving weight nonzero at degree below ten.

If P₁ is the set of highs having one contact into C, P₀ the other lows, and R the highs having no contact into C, counting the cut of A gives the overlap-safe inequality for this particular component

```
sum over active cliques Q of |Q|(11−|Q|) ≤ |P₁|+2|P₀|+4|R|.
```

One can replace the contribution 4 of a site in R by 2 unless it meets two opposite cliques. No across-component summation is asserted.

The conservation law also forces at least 11·ceil(abs(|C+|−|C−|)/2) exterior sites of the appropriate sign if the imbalance is nonzero, since |w(a)|≤2. If |C| is odd, at least eleven distinct exterior sites have exactly one contact. These requirements can rule out particular tight boundary designs but do not yet guarantee enough active vertices globally.

## An unrestricted overlap charge

For a high vertex of excess q=d_G−12, write s_C for its contact count to a low tree component C. The switch has a positive bridge if a recolouring is possible in G−C, so there is at most one alternate colour. That gives s_C≤q+3, and odd s_C cannot be a switch. In particular q=0 gives s_C≤2.

For q≥1 the degree budget gives sum_C s_C≤12+q. As (s−2)_+/s is increasing for s≥1, the earlier cap gives

```
sum_C (s_C−2)_+ ≤ floor((12+q)(q+1)/(q+3)) ≤ 6q,
```

where for q=1 the expression before taking its floor is 6.5, and for q≥2 the displayed inequality is numerical. Summed over high vertices, **at most 6Q** contacts between high vertices and low tree components exceed the two-per-incidence baseline. In particular for any collection of low tree components, with a total of l_T low sites and c_T components,

```
9 l_T + 2c_T ≤ 2 sum_C |N_H(C)| + 6Q.
```

This charge permits arbitrary reuse of high sites by different tree components. It does not bound their total distinct neighbourhoods.

The per-component active table also works without the maximum-degree hypothesis if A is defined to use only degree-12 sites. Equal-weight clique and deletion arguments still apply to that induced subset; extra positive-excess neighbours may simply be kept in the residual graph. Charging the remaining receivers by their full degree gives an extra term at most 13Q on the right of the active cut inequality (since 12+q≤13q when q≥1). These are partial overlap controls, not an unavoidable active configuration.
