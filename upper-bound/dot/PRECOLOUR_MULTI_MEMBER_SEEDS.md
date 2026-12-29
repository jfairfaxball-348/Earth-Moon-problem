# Precolouring all multi-member seeds while preserving any designated colour

29 Dec 2026, 02:27 UTC. **New elementary all-order reduction, unreviewed externally.** Removes the entire triple-intersection difficulty from the unconditional 3-colourable-high-graph branch when pair overlaps <=5, not just singleton triples. For four-colourable H it provides a concrete weaker transversal problem; it does not settle that branch.

Let G,H, family F be as in TRIANGLE_OVERLAP_COVER and FIVE_OVERLAP_SINGLETON_TRIPLES. Every member has minimum internal degree7, every low vertex degree<=12, and assume all pair intersections have size<=5. No bound on triple intersection size or individual membership multiplicity is assumed. Write a chosen proper four-colouring of H using colours 1,2,3,4.

## Local fact: three member neighbourhoods leave at most two exterior neighbours

For x in three distinct members F1,F2,F3, let t=|F1∩F2∩F3|, and partition N_G(x) into counts E,S,D,T of neighbours belonging to zero, one, two, three of these three members. Then
    S+D+T+E<=12, S+2D+3T>=21.
Hence S+2E<=3+T<=t+2, so E<=floor((t+2)/2).
In addition, each of the three pair intersections has at most 5−t vertices outside the triple intersection. Thus D<=3(5−t), T<=t−1. Comparing total internal incidence with the number of neighbours in the union,
    21 <= (S+D+T)+(D+2T)
       <= (12−E)+3(5−t)+2(t−1)
       =25−t−E,
so E<=4−t. In particular t=5 impossible, and for t=1,2,3,4 the combined exterior bounds are 1,2,1,0 respectively. Therefore E<=2 for ANY three-member seed under the pair-overlap bound, including memberships in four or more members (relative only to the three chosen members).

## Greedy iterative selection, with no unsafe vertices

Fix one colour j to reserve. Starting with all members unhit, while a vertex x belongs to at least three unhit members, select x as a seed, choose any three of those currently unhit members, and mark hit *all* members containing x. Colour x from the three colours other than j, avoiding its already coloured neighbours. All previously selected vertices are outside every currently unhit member (by construction). All high vertices also lie outside the union of the three chosen low members. By local fact, there are at most two earlier coloured neighbours in total. Hence a free colour among the three exists. This works even if later seeds belong to any number of earlier hit members; pairwise disjoint full membership sets are NOT required. The entire selected-seed set is properly coloured, never using j. At termination every vertex has at most two unhit memberships, and seeds lie outside all unhit members. No unsafe representative needs to be excluded.

Let I be the isolated members in the intersection graph of the unhit family. For each R in I, define its open pairs relative to the fixed H colouring and selected seed colouring. If these disjoint classes have an independent transversal, the original pair-overlap edge-cover lemma applies to all remaining nonisolated members. Indeed take an inclusion-minimal edge cover of their intersection graph. Each candidate overlap of size k=3,4,5 has at least 7−k available colours per vertex: high vertices, seeds, and isolated representative vertices are outside the union of its two unhit members, so their total neighbour count at that vertex is <=k−3. Candidate classes have at least k(7−k)>=10 pairs; all memberships within the unhit family pairwise, and the leaf-endpoint argument bounds conflict degree<=5. Haxell chooses a transversal. The seed colours and H plus both transversals hit every original member. Maximize the four independent sets successively to leave residual maxdegree<=8; if still not 7-colourable it contains an unhit member, contradiction.

Thus for ANY fixed reserved colour j, we can precolour seeds using the other three, and reduce to isolated-member representatives. In particular, the number of j-open vertices of each R is exactly the number having no high neighbour of colour j (seeds cannot block that colour). If each isolated R has at least ten such vertices, Haxell applied just to their j-open classes supplies a transversal (conflict degree<=5). Therefore this concrete condition alone is sufficient, even for H with four actual colours. The selection of unhit members can be fixed before the H colouring or the choice of j, since the seed selection is independent of colour.

## Consequence for 3-colourable H (no density or multiplicity restriction)

If H is 3-colourable, take j as the unused fourth colour. Then every vertex of every isolated R is j-open, regardless of the seeds. The classes have >=22 vertices under the new finite order bound, or >=15 using only Theorem16, in either case >=10. Haxell gives an independent transversal of these vertices, all using j, and the preceding edge-cover closes the colouring. Thus if H is 3-colourable, **some pair of residual members must have overlap >=6**. This strengthens the earlier FIVE_OVERLAP_SINGLETON_TRIPLES result, which retained the double-triple-intersection alternative. It needs neither BK nor a density bound, only the earlier small-residual exclusion (indeed order>=10 suffices).

For four-colourable H there is still a genuine issue: every isolated R might have fewer than ten j-open vertices for some j, and seeds can block H-open pairs of other colours. A fixed fully-H-supported member is not proved by this lemma; the original density argument uses H-only open pairs and cannot simply count seed incidences as high edges. But all double-triple and quadruple membership constraints have now been removed from the nonisolated selection problem. The remaining isolated problem has disjoint R, explicitly precoloured seeds each with at most two earlier coloured neighbours, and one preserved colour. This is a useful simpler starting point.

No universal bound change.
## Even simpler variant: process pair seeds too

The same greedy construction can select a seed whenever some vertex belongs to **two** currently unhit members, not necessarily three: its number of neighbours outside those two members is <=12−7−7+(k−1)=k−3<=2. As before all earlier seeds and H outside their union, so three colours excluding j suffice. Mark all members containing selected seed. At termination the unhit members themselves are pairwise disjoint (not just pairwise memberships), and there is no later edge-cover stage. If H is 3-colourable, reserve its unused colour, Haxell on the remaining whole member vertex sets completes the contradiction. This is a shorter direct proof of the H3 consequence.

For H4, one may choose either greedy algorithm depending on which isolated family is more favourable. In either version, sufficient condition is a proper four-colouring of H with a colour j whose vertices have at most n_min−10 distinct low neighbours in total, where n_min is the lower order bound of a residual member. Then every unhit isolated R has >=10 j-open vertices. In particular with n_min=22, if a high vertex can be the sole representative of its H colour and has at most 12 low neighbours, the case all pair overlaps<=5 is excluded. For H=K4 this holds if any vertex has full G-degree<=15. The criterion does not require q(H) small, and covers the previous double-triple gap in this concrete four-colourable-high regime. No assertion that all high graphs satisfy it.
