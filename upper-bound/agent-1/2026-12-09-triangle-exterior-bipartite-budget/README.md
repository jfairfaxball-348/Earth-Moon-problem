# Bipartite budgets for the surviving zero-excess whole triangle

**Scope.** In a smallest counterexample to biplanar 11-colourability, suppose a whole heavy K3 low component has all nine support vertices of degree 12. The [local list analysis](../2026-12-09-three-twin-zero-excess/) then forces the support to be the disjoint union of W₄=K4 and W₅=K5. These additional necessary inequalities do not use a maximum-degree assumption on the rest of the graph. They do not exclude the whole configuration.

Write F for the twelve vertices of the low triangle T and its support W₄,W₅, and X=G−F. Let U₄,U₅ be the two disjoint outside-neighbour sets of W₄,W₅ in X. Fix any proper eleven-colouring of X. By the previous list argument, U₄ uses six colours (call the palette P), and U₅ uses the other five (Q). Each W₄ vertex has exactly six actual neighbours in U₄, one of each colour in P; each W₅ vertex has exactly five in U₅, one of each colour in Q.

For every (i,j)∈P×Q, all sites of colour i in U₄ and all sites of colour j in U₅ are in one common bichromatic component in X. Otherwise a swap would make the two outside sets overlap in hue, against the palette obstruction. Let Y be the union of these 30 components; write n₄=|U₄|, n₅=|U₅| and ℓ=|V(Y)−(U₄∪U₅)|. In particular n₄≥6 and n₅≥5.

## Reuse the low region in the bipartite Euler bound

Keep all edges of Y, bichromatic across P and Q. Put W₄ on the Q side and W₅ on the P side; keep their 24+25 outside edges, necessarily into Y. Put two of the three low twins on the Q side and one on the P side. This retains 10+4 edges from T to W and two edges within T. We have added twelve vertices and **65 edges** while keeping a bipartite subgraph of the biplanar graph. Applying planar bipartite Euler separately on each page gives

    e(Y) ≤ 4|V(Y)|−25.
    e(U₄,U₅) ≤ 4(n₄+n₅)−25.

For the second inequality use only U₄∪U₅ instead of all of Y. Thus at least **(n₄−4)(n₅−4)+9 ≥ 11** cross pairs are missing. None of those pairs can be joined through F in both pages, by the exterior palette and smaller-quotient argument. The earlier bound using only W₄,W₅, without T, gives a weaker lower bound of seven missing pairs.

## At least five helper vertices; at least 18 vertices in Y

There are two separate lower bounds on e(Y).

1. The spanning-tree counts in the 30 components give e(Y)≥5n₄+6n₅+ℓ−30. Each marked site belongs to five or six components and each other site to at least one.
2. Each U₄ site must see all five Q colours in X: otherwise recolour it alone with a missing colour, sharing a hue with U₅. Each U₅ site must see all six P colours. All these particular opposite-palette edges are in Y, as each has one marked endpoint in its bichromatic component. Count their incidences on U₄∪U₅: only edges between the marked sets can count twice. Thus e(Y)+e(U₄,U₅)≥5n₄+6n₅.

Combining independently with the upper bounds gives

    3ℓ ≥ n₄+2n₅−5,      4ℓ ≥ 50−3n₄−2n₅.

Put a=n₄−6 and b=n₅−5. If ℓ≤4 the first inequality forces a+2b≤1, while the second requires 4ℓ≥22−3a−2b≥19, impossible. Thus ℓ≥5.

There is a further colour-specific budget. Let I⊂P and J⊂Q be the colours with no helper vertex in Y (a helper lies outside U₄∪U₅). Put x=6−|I| and y=5−|J|; then x+y≤ℓ. For i∈I and j∈J, their component connects all marked sites of those two colours using only marked sites. If their marked counts are a_i and b_j, there are at least a_i+b_j−1 edges there. For i∈I and j∉J every marked j site must see an i site of U₄, giving at least b_j edges. For i∉I and j∈J we get at least a_i. The edge classes are disjoint. Adding gives

    e(U₄,U₅) ≥ |I|n₅+|J|n₄−|I||J|.
    a(y−1)+b(x−2)+xy ≥ 11.

The second line follows by substituting the Euler upper bound; it does not assume the marked sites have unique colours. For a=b=0 we obtain xy≥11, so ℓ≥7. If a+b≤2 and ℓ≤5, then x+y≤5; the left-hand side is at most 2 max(0,y−1,x−2)+xy≤10 (check y=0,...,5 with x≤5−y). Therefore ℓ≥6 when a+b is one or two. If a+b≥3 use ℓ≥5. In all cases **|V(Y)|≥18**.

These are structural costs within the colour-critical exterior, not a new bound on the number of vertices of a general counterexample. A next step is to connect the colour-specific helper count to the actual pages: a routed missing cross pair may force a pure attachment or an exterior component separated from one of the two large F components. Counting such restrictions on the same set of opposite-colour edges is a different step from treating the 30 bichromatic components as separately planar.


## All ten alternate colours are seen at each marked site

The individual re-colouring argument also works **within** a palette. If u∈U₄ has colour i and could take some different colour i′∈P without a conflict in X, take any of its actual W₄ neighbours. That neighbour currently sees colour i′ at a different outside site, so the recolouring would make one colour repeat among its six outside neighbours. This is impossible: in every colouring of X its list has exactly the same size five as all other W₄ lists and its six outside neighbours see six distinct colours. The same reasoning applies in U₅. Together with the opposite-palette argument, every marked site sees **all ten other colours in X**.

Consequently a marked site u has at most d_G(u)−10 contacts to F. For each of the six P colours, the sites of that colour in U₄ account for exactly four contacts to W₄ (one from each W₄ vertex); for each of the five Q colours in U₅ the analogous total is five. In particular, if all marked sites have degree at most 12, at least two sites of each P colour and at least three of each Q colour are necessary. This gives

    n₄ ≥ 12,       n₅ ≥ 15,       ℓ ≥ 13,       |V(Y)| ≥ 40.

The last two follow from the bipartite budget above. More generally, the positive excess over 12 among the marked sites of any one P colour with multiplicity m is at least max(0,4−2m); for a Q colour it is at least max(0,5−2m). A marked site of degree d_G(u) and s contacts to F has at most d_G(u)−s−10 neighbours beyond its ten distinct-colour witnesses in X. These degree and multiplicity restrictions hold in every proper eleven-colouring of the exterior, not merely a chosen optimal one.
