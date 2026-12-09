# Large low cliques need genuinely different boundary neighbourhoods

In a minimum-order biplanar counterexample to eleven-colourability, let T be a clique of degree-11 vertices of order r, U its exterior neighbourhood union, and W its common exterior neighbourhood. The resulting bounds are

| r | maximum \|W\| | minimum \|U\| | minimum \|T∪U\| |
| --- | ---: | ---: | ---: |
| 5 | 4 | 10 | 15 |
| 6 | 3 | 9 | 15 |
| 7 | 2 | 8 | 15 |
| 8 | 0 | 8 | 16 |

These are necessary local bounds, not an eleven-colourability theorem. The r=7 upper bound is [analytic apart from a classical outerthickness dependency with a replay](../2026-12-09-six-clique-common-support/); r=8 follows from K9-freeness.

## Complete finite geometry for r=5 and r=6

In the [two-page identification reduction](../2026-12-09-two-page-low-reduction/), any two common exterior sites having a path through T in both pages must be adjacent. For each page, take the components of its restriction to T. A common site has a box: the Cartesian product of the sets of components it contacts on the respective pages. Two boxes intersect exactly when such paths exist. The graph F of all box intersections therefore consists of **required actual exterior edges**, even if further actual edges also exist.

The [replay](verify.py) considers the page ownerships of all K_r edges up to permutation of T and page exchange, retaining each orbit that has two planar core pages. For each, the masks specifying the page-zero spokes of the w requested common vertices are enumerated in sorted order. Pruning a prefix is sound if a page is already nonplanar, or the required graph already has a K_(9−r), which with T makes K9. For a completed contact profile, place each required exterior edge on both possible pages and prune only if it creates nonplanarity. Optional exterior edges may be omitted by heredity. No layout survives.

| (r,w) | planar core splits | accepted prefix nodes | complete bare profiles |
| --- | ---: | ---: | ---: |
| (6,4) | 64 | 53,096 | 0 |
| (5,5) | 17 | 89,278 | 1,202 |

The Boolean page tests were replayed with a separate planarity implementation. The included Python/NetworkX replay checks every rejected required-edge addition by independently recognising the proposed Kuratowski subdivision. It also verifies the [edge-labelled 9/33 example](k5-four-support-control.json): a native K5 with four common sites, all required edges present, explicit rotations, and exact chromatic number eight. Thus the r=5 geometric test is sharp as a local statement, and the example is not a critical counterexample.

## Pigeonhole expansion and distance

In every proper eleven-colouring of G−T the exterior neighbourhoods use the same rainbow palette of k=12−r colours. A colour that occurs once in U must occur at a common site; a colour on a common site cannot occur elsewhere in U. Thus among the k colours exactly |W| are singleton on U and the other k−|W| occur at least twice. This gives |U|≥2k−|W| and the table.

For every r=5 through 8 there are two core sites whose exterior neighbourhoods differ by at least two replacements (symmetric difference at least four). To see this, an equal-size set family all at replacement distance at most one is either constant, shares a (k−1)-set, or lies inside a single (k+1)-set. Indeed for unequal A=P+a and B=P+b, every other set must contain P or be (P−p)+a+b. If any of the latter appears, the only former sites are A and B themselves, and all sets lie in P+a+b. All three alternatives conflict with the table. The same difference bound applies to high exterior sets of proper clique endblocks, since the low cut vertex is common and may be removed from every row.

## Degree-12 and degree-13 domination

No closed neighbourhood of size at most fourteen can contain the full closed neighbourhoods of five or more low vertices forming a clique: it would contain T∪U. In particular a degree-12 vertex dominates at most **four** low closed neighbourhoods by the [Gallai argument](../2026-12-09-mixed-core-reduction/) that any four or more such sites form a clique.

Now let d(z)=13, and let D be a set of low vertices with N[v]⊆N[z] for v∈D. Each such vertex misses at most two of the other vertices in D. If six are dominated, use any six. Their minimum internal degree is at least three. Such a graph on six vertices cannot be disconnected or have a cut vertex: in the latter case a smaller component after removing the cut has at most two vertices, giving a vertex of internal degree at most two. The Gallai theorem then makes D a clique, impossible. If five are dominated, their minimum internal degree is at least two. They are connected, and either form a five-cycle or two triangles sharing a cut vertex: a 2-connected Gallai block is a clique or odd cycle (the clique is already excluded), while at a cut the two non-singleton sides must have two vertices each and complete their triangles with the cut.

In either five-site case let A=N[z]−D, of size nine. Every degree-two site of G[D] sees all nine in A, because it is dominated and degree 11. No member of A is low: in the cycle case such a member and the cycle would make a non-Gallai low block; in the two-triangle case two nonadjacent leaves from different triangles, their common cut vertex, and that member of A would make a low induced C4 or diamond. So D is the whole low component. For the cycle, the [whole-heavy-pentagon result](../2026-12-09-whole-pentagon-stronger/) requires a degree at least 15 in A.

For two triangles the cut sees exactly seven sites of A, including z (which dominates it). Let S be those seven, each seeing all five of D. A is rainbow in every proper exterior colouring, since a repetition there would give slack at a leaf and extend through the connected low component. Suppose all A have degree ≤14. Uncolour S. A site u∈S has list size at least d_S(u)+4−q(u) with q=d−12. The [rainbow-slot argument](../2026-12-09-rainbow-support-surplus/) allows only its own hue, its S-neighbour hues and two spare hues: otherwise two sites of A could repeat a hue and the safe S could be reinserted greedily. Each u misses at most one permitted slot. At z, q=1, so z offers both spare hues. Since S of size seven has clique number at most six (all its sites see a core edge), take a nonedge a,b in S. They cannot share a spare, so each must omit one spare and offer all its neighbour-colour slots. Both must be adjacent to z, which offers both spares, and then they can both use z's old hue. This is again a contradiction. Thus some site in A has degree at least 15.

Consequently a degree-13 vertex dominating five low sites must be adjacent to a vertex of degree at least 15. In particular under maximum degree 13 it dominates at most four.
