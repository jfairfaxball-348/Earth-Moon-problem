# Agent C — exact two-root equality search

The three unchanged 17-vertex bodies from Agent B's PR #630 admit **no biplanar nonvacuous equal-colour extension by two nonadjacent roots**. The exclusion covers every pair of labelled root neighbourhoods and every partition of the graph edges into two planar pages. The Earth–Moon bounds remain 9 ≤ χ₂ ≤ 12.

The source bodies come from `335b36877d65c53be5df36ed0bc4e39796a143cd`. Agent A's construction comes from `10b7cf3d268c73089f262449b997a85713b188b7`. The remote check started at #630 and was repeated through main `084db264`. A's intervening matching experiment drew extensions with adjacent roots. Those different graphs served as controls and did not settle the two-nonadjacent-root family.

## Source drawings and matching census

Both rotations of each source and the edge split replay by direct dart traversal, Euler characteristic and a separate NetworkX planarity check. The proper nine-colourings and the absence of independent triples replay on the original labels. C1r and G25k have identical labelled edge sets on local labels 0–16. Their saved rotations and their maps back to the 25-vertex source labels differ.

| Source | Page edges | Attainable singleton labels | Attainable pairs | Unlabelled nine-colour partitions |
| --- | ---: | ---: | ---: | ---: |
| C1r | 42 + 40 | 17 | 54 | 35,616 |
| G25k | 42 + 40 | 17 | 54 | 35,616 |
| S1c | 45 + 43 | 17 | 48 | 10,936 |

Every proper nine-colouring of the body uses eight pairs and one singleton. The pair test first requires a complement edge and then a size-seven matching after deleting its endpoints. The singleton test requires a perfect matching after deleting that vertex. `body-audit.json` has the literal pairs, singleton labels and compatibility matrix. A second, literal enumeration of the complete matching partitions reproduces the compatibility matrix.

## Geometry and complete exclusion

Any proper nine-colouring of an equality gadget makes each root see all eight other colours. If a colour were absent from its neighbours, recolouring that root alone would break equality. If both roots use an attainable body class C, their neighbourhoods avoid C. Each root must also meet every other body class that can occur alongside C. Otherwise a matching exhibiting the two classes gives the roots different colours. For the remaining pairs of root neighbourhoods the exact test checks every compatible pair of classes disjoint from the respective neighbourhoods.

The face scan takes all two-page face choices for an individual root and uses the largest possible neighbourhood after omitting C. Joint equality requires an individual choice for each root to pass the compatibility condition. A larger neighbourhood can only help that condition, so a failed maximal choice excludes all smaller choices. There were zero individual passes. For the same page ownership with rotations free, the replay enumerates candidate facial walks up to the Euler face-length bound, checks cofaciality by a planar star test and applies the same colour filter. This also yields zero passes. No simultaneous embedding test is required in either phase after the individual filter.

| Source | Saved face pairs | Saved face pairs with room for ≥8 neighbours | Re-embedded maximal face-set pairs with room for ≥8 neighbours |
| --- | ---: | ---: | ---: |
| C1r | 675 | 10 | 52 |
| G25k | 675 | 11 | 99 |
| S1c | 840 | 0 | 0 |

Finally the search drops every restriction on the edge split. On 19 vertices the Euler bound is 102 edges, so S1c's 88 body edges leave at most 14 spokes, fewer than the necessary 16. On the common 82-edge body, each root can have degree 8–12 and their total degree is at most 20. The replay enumerates all such labelled neighbourhoods using symmetry only to swap the two roots. There are 9,711 Euler-feasible pairs counted with their possible common classes after the compatibility filter. Exactly nine different root pairs pass the exact joint test. All nine yield 19 vertices and 102 edges, both root degrees are ten, and every graph has a saved proper nine-colouring that uses one common colour at the two roots.

`certify.py` checks the geometry exclusion for all nine. The only graph-theoretic clauses enforce monochromatic-path exclusions around literal K₈ sets. If outside vertex u sees exactly seven of a K₈ and misses z, a same-page path from u to z avoiding the rest of the clique would complete K₉. Delete the path's internal vertices on the other page and contract them into u on the path page. This operation preserves both planar pages. The CNF therefore requires u and z to lie in different components of each page restricted to the allowed path vertices. The auxiliary Boolean variables record an arbitrary separating cut per gap and page. The path constraints alone are inconsistent for every candidate. Each displayed CNF is regenerated from its labelled graph and every DRAT trace was independently verified by standard drat-trim and the repository's C++ checker. The proof uses the classical nonbiplanarity of K₉. [Battle, Harary and Kodama](https://doi.org/10.1090/S0002-9904-1962-10850-7).

## Agent A integration

The literal reconstruction gives the 49/276 target, its 266-edge two-page drawing and both 18-vertex equality kernels. Each kernel meets the 15-vertex frame body at one label. These are the full root contacts to that body, including both root–seat edges in each kernel.

| Seat | Roots | Kernel edges | First root's frame neighbours | Second root's frame neighbours |
| --- | --- | ---: | --- | --- |
| 7 | 30, 31 | 95 | 2, 3, 4, 6, 7, 9, 11, 12, 13, 14 | 0, 1, 5, 7, 8, 10 |
| 2 | 47, 48 | 92 | 1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14 | 0, 2, 4, 5 |

Edge `30–47` makes the two common colours distinct. The old 15-vertex body sees both colours at every vertex and has independence number two, so it cannot use the remaining seven colours. The replay checks the two local equality arguments and the original target's ten-colouring.

The 19/93 frame (15 old vertices and four roots) inherits 90 edges on A's two pages. All eight allocations of the three missing frame edges `0–14`, `1–31` and `2–14` leave a nonplanar page when the 90 inherited edge assignments are fixed. One inherited exterior path is `30–9–10–31` on page 0, avoiding the first gadget body and seat. Any replacement preserving this page assignment needs a face carrying both roots on page 0. Every 19/102 candidate would require two triangulations, in which two nonadjacent roots cannot share a face. More generally, each connected component outside a replacement must make its contacts to vertices on one of its faces on that page.

The literal two-copy substitution uses asymmetric rows 2 and 7 with the same old seats and the same frame contacts, including `30–47`. It has 51 vertices and 293 edges, with a checked ten-colouring and the same proof excluding nine colours. Its two labelled candidate subgraphs independently rule out a planar split. The full split of A's original 49/276 graph was outside the closure.

## Next integration step

The specific edited C1r body removes `5–14` and inserts `2–14`. The replay verifies both 41-edge pages and a proper nine-colouring, with independence number two. Seven of its 18 colour-feasible candidates satisfy the same-page K₉ path relaxation. `next-body.json` gives the seven complete labelled graphs and their nine-colourings. Their complete two-page geometry is open. Test those seven at 51+51 edges, requiring a candidate's seat to carry both original root–seat edges. For a full substitution, move A's exterior path between roots 30 and 31 before using a saturated candidate.

## Replay from the repository root

Install NetworkX and python-sat. The checked versions are NetworkX 3.4.2 and python-sat 1.9.dev26. Put drat-trim on PATH or pass its path using `--checker`. On Windows, setting `DRAT_VIA_WSL=Ubuntu` makes `--checker` a Linux command or path. The repository's `research/ai-agent-c/mission-010-convergence-construction/drat_check.cpp` is an alternative checker.

```text
python research/ai-agent-c/2026-12-08-equal-colour-gadget/search.py
python research/ai-agent-c/2026-12-08-equal-colour-gadget/certify.py
python research/ai-agent-c/2026-12-08-equal-colour-gadget/integration.py
python research/ai-agent-c/2026-12-08-equal-colour-gadget/followup.py
```
