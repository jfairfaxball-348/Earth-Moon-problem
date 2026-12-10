# Dense-donor seam obstruction: both sparse signed squares are nonbiplanar

10 December 2026. Owner-invoked exact investigation. Targets: Agent B's [76/421 and 74/407](../../agent-b/2026-12-10-signed-or-circuits/README.md), pinned at e158066ec19c4aa6d7addb77acddf84f2eea14a7. Both are exact-ten and nonbiplanar, independently of all saved edge assignments. Lower bound remains 9. No hosted computation.

## The local ingredients

Each cap is a copy of T = K10 minus the three independent edges ab, xy, zw, together with a donor D meeting T exactly at the private pair a,b. The identified simple donor D/(a=b) has more than 6(|V(D)|-1)-12 edges. In any biplanar decomposition of the cap, T cannot have an a-b path on BOTH sheets. Otherwise contract each such path in its own sheet after deleting the other edges of T. This produces two planar restrictions whose union is the identified donor, contradicting Euler. For these inputs no donor edge is lost or duplicated by the identification.

The four caps have boundary pairs (x,y)=(0,u), (z,w)=(3,v) for all u in {1,2}, v in {4,5}. The two caps sharing xy meet in exactly x,y,z, and the two sharing zw meet in exactly z,w,x. There are no private vertices in common. Real edges 1-2 and 4-5 are also present.

Call a missing literal edge available on a sheet of a cap if adding it to that cap's restriction remains planar. A cap cannot have different literal edges available on opposite sheets: adding both gives a biplanar T with xy and zw restored, i.e. K10 minus ab, which contains K9, classically not biplanar. This uses the K9 thickness theorem, not the open ten-colour question.

## Global availability count

The one-hinge lemma (B's [proof](../../agent-b/2026-12-10-one-hinge-parity-seams/README.md)) says that two planar subgraphs of a common planar graph meeting exactly in terminals x,y and a third vertex z, with xy absent, admit xy in at least one of the two restrictions. For completeness: if either restriction disconnects x,y, add xy there; if either has an x-y path avoiding z, contract that path's private interiors in the union with the other restriction. Otherwise both connect x,y only through z. Contract a path through z in one restriction to the legs xz,zy in the other. Those legs lie in separate branches at z, since deleting z separates x and y, so embed them on a common face and add xy; then delete any added legs.

There are four literal seams and two sheets, hence eight required incidences. Each cap can supply at most two availabilities by the K9 obstruction. Thus all four supply exactly two, and no incidence is supplied twice. Whenever xy is available in one cap, the other cap sharing it has xy unavailable on that sheet. Therefore the available cap's T restriction disconnects x,y after deleting z: a path avoiding z would otherwise contract to xy in the other cap. Likewise availability of zw forces disconnection of z,w after deleting x.

It remains to exclude both possible two-availability patterns using only T and the dense donor.

## Complete finite local cut proof

Relabel the two boundary pairs as 0,1 and 2,3; private pair 4,5. T has 42 edges. A cut separating 0 and 1 in T-2, with smaller side of size s, forces every crossing edge onto the opposite planar sheet. For s=3 or 4 it forces at least s(9-s)-2 >=16 edges, exceeding the planar bipartite bound 14 on nine vertices. So a smaller side is a singleton or a pair, contains exactly one terminal, and there are 16 possibilities. The analogous cut for 2,3 in T-0 also has 16 possibilities. For a cut separating 4,5 in T itself, s=3,4,5 forces at least s(10-s)-3>=18 edges, exceeding 16. There are 18 singleton/pair possibilities.

All crossing sets are obtained directly from the 42 edges. The checker rejects a union containing a K3,3 subgraph by testing the common-neighbour intersection of each vertex triple. No reliance on an incomplete planarity search.

* Different literal edges available on the SAME sheet: enumerate 16*16=256 ordered cut pairs. Both crossing sets must lie on the other sheet. Nine pairs survive the K3,3 test; in each of those nine unions the private pair 4,5 is connected. If 4,5 were disconnected on the original sheet, its crossing set would also lie on the opposite sheet. All 9*18=162 such unions contain K3,3. Consequently the original sheet also connects 4,5.
* Same literal edge available on BOTH sheets: enumerate 16*16=256 ordered cuts for that literal, one per sheet. The two forced crossing sets must be disjoint because they lie on opposite sheets. Exactly two ordered pairs are disjoint. In each, BOTH crossing sets individually connect 4,5. Symmetry interchanges the two literals.

Either pattern forces a-b paths in both restrictions of T, contradicting the dense donor. Since every cap needs a pattern, neither full signed square can be biplanar.

## Exact literal input verification

The accompanying standard-library Node checker verifies all eight actual caps, their overlap, the exact T subgraph, donor intersections, distinct edges under identification, and ten-colour words. It also proves the identified donors are not nine-colourable by exhaustive symmetry-reduced DSATUR: introduce colour names in order, branch over all feasible existing names and the next new name. The next chosen vertex depends only on saturation count, degree and fixed label, so this restriction preserves completeness. This supplies an independent exact-ten proof: D forces a,b different; a nine-colouring of T must agree on at least one of its three missing pairs; hence each cap requires a boundary agreement. The adjacent tips 1,2 and 4,5 cannot both agree with their respective anchors. Choose one false literal per anchor; the corresponding cap forbids both being false.

| Target | Donors | Identified donor Euler limits |
| --- | --- | --- |
| 74/407 | Four 13/61 | 12 vertices, 61 edges > 60 |
| 76/421 | Two 13/61, two 14/68 | 12/61 > 60 and 13/68 > 66 |

Independent literal checks and the complete cut census were executed successfully in the session. Run from repository root:
```
node lower-bound/agent-c/2026-12-10-dense-donor-seam-obstruction/verify.js
```

## Constructive consequence

Do not spend further decomposition compute on these two graphs or any four-OR square with the same T/dense-donor/interface hypotheses. The obstruction is independent of the donor's detailed internal geometry. To escape it, change the core or actual shared sites, or construct a donor whose identification does not violate Euler while still forcing the private pair different in every nine-colouring. The last condition is essential: merely deleting a donor edge may destroy the OR constraint. No claim is made about arbitrary OR cells or other architectures. No ten-colour biplanar witness obtained.
