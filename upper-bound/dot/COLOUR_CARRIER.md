# Shrinking the fully supported high graph to its colour carrier

28 December 2026, second hourly session. **Derived necessary condition for the fixed-F* alternative**, not independently reviewed. Applies to the fixed obstruction established in FIXED_OBSTRUCTION.md and DEFERRED_TRIPLE_SEEDS.md; no use of BK9. Does not assume the high graph has few vertices.

Let H be the induced high graph and suppose F* is a low residual member which sees all four colours in every proper four-colouring of H. Say B⊆V(H) is a colour carrier if for every proper 4-colouring of H[B] and every specified colour j, that colouring extends to H with no vertex outside B assigned j. Then every v∈F* must see all four colours in every 4-colouring of H[B]: otherwise extend the colouring of B avoiding its missing colour outside B, contradicting full support. The carrier definition permits a DIFFERENT extension for each missing colour. No uniform extension avoiding all colours is needed.

## An explicit carrier
Take the 3-core C of H (repeatedly delete any vertex of current degree ≤2). Let B consist of the union of components of H[C] whose chromatic number is 4. Since H is 4-colourable, each excluded core component is 3-colourable. Given any proper 4-colouring of B and a specified colour j, colour the excluded core components using the other three colours, as they have no edges to B or to each other. Reinsert deleted vertices in reverse deletion order, assigning each a colour from the three colours other than j; when reinserted each has at most two already coloured neighbours, so this is always possible. Thus B is a carrier. This also proves that the carrier is nonempty if H is 4-chromatic.

This operation uses only a degree-peeling algorithm and a test of 3-colourability of each remaining component. A still smaller carrier may exist; any candidate B with a rigorous extension argument can be used below.

## Stronger density exclusions

Write q(X)=6|X|-e(H[X]). Every v of F* has at least four distinct neighbours in B. For any particular proper 4-colouring of B, let T be the union of any THREE of its colour classes. Each v∈F* then has at least three distinct neighbours in T. Put n=|F*|. The biplanar subgraph on F* plus B (or T) yields
```
q(B) >= 12 + e(F*) - 2n
q(T) >= 12 + e(F*) - 3n.
```
By the non-Ore bound in FIXED_OBSTRUCTION.md, e(F*)≥ceil((27n−13)/7). Both RHS increase with n. For n>=17 these imply q(B)>=42 and q(T)>=25; for n>=15 the bounds are q(B)>=38 and q(T)>=23. This is separate from the q(H)<=70 (or 62) threshold used to infer existence of a fixed F*: q(B) or q(T) can be much smaller.

Consequences, conditional on having reduced to the fixed obstruction:
- If the 3-core has no 4-chromatic component, H itself is 3-colourable via the same peeling argument; F* cannot be fully supported. If q(B)<42 (resp. <38), fixed F* is impossible.
- The two previous high-graph exclusions now apply to B rather than H: if D(B) has no K4, or at least three vertices of B can individually form a singleton colour class, F* is impossible.
- If B has a proper 4-colouring in which three colour classes together induce q(T)<25 (resp. <23), fixed F* is impossible. For example, whenever their union has at most four vertices, it must itself be 3-chromatic (otherwise adding the remaining independent class would 3-colour B); therefore q(T)≤24−3=21, which excludes both thresholds.
- A useful new regime beyond the D(H) and singleton tests is H=two disjoint K4 components plus any number of isolated high vertices (or other 3-colourable components, or a 2-degenerate fringe). Here B is two K4s: q(B)=6*8−12=36. Thus no fixed F* is possible even though D(B) contains K4 and no vertex singly deletes B to a 3-colourable graph. With sufficiently few fringe vertices that q(H)≤70 or 62, this forces the overlap ≥5 conclusion of DEFERRED_TRIPLE_SEEDS.md, or the overlap ≥6 / triple-membership dichotomy of the older edge-cover lemma.

The force-rainbow proof also transfers: a degree-8 F* vertex v has exactly four B-neighbours and no others outside F*, and all four are pairwise forced different in H[B]. (Reason: if two get the same colour in a proper 4-colouring of B, their set misses a colour; the carrier extension violates full support.) This may aid enumeration of small high graphs.

This is a reduction of the colour-support case, not an exclusion of the larger overlap cases or proof of 11. No novelty claim.
