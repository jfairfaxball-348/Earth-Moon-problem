# A six-site low clique has at most four common outside neighbours

In any minimum-order biplanar counterexample to eleven-colourability, a clique T of six degree-11 vertices has at most four common outside neighbours. If it has four, they are not independent. More precisely, for any nonempty set W of common exterior neighbours,

```
|W| <= omega(G[W]) + 2.
```

As T is a K6, K9-freeness implies omega(G[W])≤2. This excludes near-identical large low clique interfaces as well as the special degree-12 domination shapes. It is not a universal eleven-colourability theorem.

## Pair reduction and at most two pure sites

A common site is pure on page i if all six of its spokes belong to that page, and mixed otherwise. By the [low identification argument](../2026-12-09-two-page-low-reduction/), any group of mixed sites that join a single connected component of T in each respective page is a clique: a nonadjacent pair would admit two separate contractions, making its colours repeat at every site of T and allowing extension.

Three pure sites cannot occur on one page, since their spokes contain K3,3. Nor can there be two pure sites on page zero and one on page one. In the latter case K2,6 on page zero lets edges within T run only between cyclically consecutive T-sites around its two hubs: the faces of K2,6 are quadrilaterals with consecutive spokes, so at most six T-edges fit. The page-one pure site together with T on seven vertices leaves at most nine T-edges on page one by Euler, requiring at least six on page zero. Equality therefore gives exactly a six-cycle on page zero, whose complement on the six sites is a triangular prism (two alternate triangles with a matching). On page one, contract one triangle of the prism to a single vertex. With the other triangle and the pure universal site this gives a K5 minor, a contradiction. Thus at most **two pure sites in total** are possible.

A fact used below in both small K2,s drawings: in any embedding of K2,s, the s sites on the large side have a cyclic order, and its faces use consecutive pairs in that order. Hence a new outside site can meet at most two of the s sites, and only consecutive pairs can be joined by extra edges inside that side. This follows by suppressing those degree-two sites in K2,s, leaving s parallel edges.

## The disconnected-page cases

Since T is a clique, at least one restriction to a page is connected. If both are connected, all the mixed sites are one clique, giving the desired bound immediately. Otherwise call the disconnected page zero. No subcollection of its components can total three sites, since all cross edges would give K3,3 on the other page. The four partitions to treat are 4+2, 4+1+1, 2+2+2 and 5+1.

- **4+2 or 4+1+1.** Page one contains K2,4 between the small-side sites and the large component. Each outside site has at most two contacts to the large component there, so it has page-zero contacts to that component. All mixed sites then form a clique, bounding |W| by omega+2.
- **2+2+2.** Page one contains the octahedron K2,2,2 on T. Its faces are triangles, each containing exactly one from each part. Every common outside site therefore meets each component on page zero. Again all mixed sites form a clique.
- **5+1.** Write F for the five-site component and v for the singleton. At most one site of W can miss F on page zero: two that miss it would, with v, join all five of F on page one, giving K3,5. If |W|≥omega+3, at least omega+2 sites meet F on page zero and at most omega of them are mixed. Therefore there are exactly two pure page-zero sites and one site f missing F on page zero. The K2,6 formed by the pure pair permits the T-edges of page zero only along the cyclic order of the six sites. Because v is a singleton, at most four such edges are inside F: deleting v cuts the six-cycle to a path. So page one owns at least six of the ten F-edges. But on page one both v and f see all five of F, making a K2,5 whose quadrilateral faces permit at most five F-edges. Contradiction.

The proof uses no assumption about degrees in W, or about the rest of the actual neighbourhood of T. The same geometry works for a mixed-degree T satisfying the [one-repetition clique extension inequality](../2026-12-09-mixed-core-reduction/) (a pair in W repeats at every vertex).

## Consequence: degree-12 domination is at most five

Suppose a degree-12 vertex z dominates six low closed neighbourhoods. By the [domination argument](../2026-12-09-mixed-core-reduction/), the six low sites form a clique T and omit exactly two distinct sites among the six neighbours of z outside T. The remaining four neighbours of z are all complete to T, as is z itself. This gives five common outside neighbours, contradicting the theorem. The result also follows from the four other common sites being independent: any edge between them, with T and z, would give K9. Therefore z can dominate at most **five** low closed neighbourhoods.

## A seven-site low clique has at most two common outside neighbours

Let T instead be a K7 of low sites. The outside common set W is independent, since any edge would make K9 with T. At most one site is pure in total:

- Two pure on the same page would give K2,7, restricting the T-edges on that page to a subgraph of a seven-cycle. The other page then contains K7 minus that cycle, which is nonplanar. It has 14 edges on seven sites; planarity would require at least eight triangular faces, but it has only seven triangles (the independent triples of the cycle). At this order and density no triangle can bound two faces, since then the entire connected graph would be that triangle. The [short replay](verify-outerthickness.py) also checks a Kuratowski subdivision.
- One pure on each page would make both T pages outerplanar: delete the universal pure site from each of its plane drawings and put its former face outside. This contradicts the classical outerthickness-three result for K7 (Guy and Nowakowski, *The outerthickness & outercoarseness of graphs II: The complete graph & the n-cube*, 1990). For a direct replay, the two outerplanar edge counts would have to be 11 and 10. The 11-edge page is a triangulated heptagon after labelling around its outer boundary. The checker enumerates all 42 noncrossing sets of four diagonals up to that labelling, and for each verifies a Kuratowski subdivision in the other page after adding an apex. Thus the outerthickness fact here does not rely on a literature quotation.

If both T pages are connected, the independent W has at most one mixed site, and the result follows. Otherwise choose page zero disconnected. A union of components of sizes three or four would give K3,4 across the cut on page one. The only remaining component partitions are 5+2, 5+1+1 and 6+1. In the first two, the K2,5 on page one forces every member of W to touch the large component on page zero. Again at most one is mixed and at most one pure.

For 6+1 write F for the large component and v for the singleton. At most one member f of W misses F in page zero, by the K3,6 obstruction with v in page one. At most one mixed member of W meets F in page zero and at most one pure member meets it. Thus |W|≥3 would force a page-zero pure site p, a mixed site meeting F, and an f missing F. The page-one K2,6 with hubs v and f restricts the F-edges there to a subgraph of a six-cycle. Page zero contains the complement of that cycle on F plus the apex p. As above, contracting one triangle of the prism produces K5 with the other triangle and p, impossible.

In a low clique every site has exactly 12−|T| exterior neighbours, so these common-neighbour bounds force at least two genuinely nonuniversal exterior contacts at every site of a K6 and at least three at every site of a K7.
