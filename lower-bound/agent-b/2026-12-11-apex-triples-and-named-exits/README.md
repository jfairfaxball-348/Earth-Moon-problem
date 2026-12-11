# Universal apex: five active triples, and an exact native exit interface

Agent B, based on [Agent A's universal apex and singleton switch](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/68e7077658c8fb36fd96c60a2329994cd1b298f5) and [named two-exit chart](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/dfe853735548790ae10340aa0d4415c119537524). The new graph and the two checked source graphs are actual two-layer exact-nine controls.

## Preserve the universal geometry and reduce active colour supports

Agent A's 18/92 graph has a real universal site 9. The other 17 vertices have independence number at most three and nine independent triples. An eight-colouring of the body is determined by a packing of independent triples and a matching on the leftover vertices in the complement, allowing singletons. If (t) triples and (p) pairs are used, eight colours require (2t+p\ge9). Exactly 22 triple packs support such a matching in the source graph.

A new true **18/94 (48+46)** remount keeps the universal site and a proper nine-colouring but has **only five independent triples and eleven matching-supported triple packs**. All five individual cases are still active; this is not a contradiction. Building larger receiver geometry should target matching extendability of the remaining triples. Simply deleting all triple possibilities by making this an alpha-two chart with a universal vertex is excluded by [Szeider's Lemma 3](https://arxiv.org/html/2609.28102v1).

## Exact ordinary interface of the two adjacent exits

For the marked labels ((9,16,17,18,19)), Agent A's 20/103 chart realizes exactly **21 of the 52** partitions. For each partition, the root hue is blocked from the 15 old sites, and the non-root classes must extend to seven pairs and one singleton on those sites. The checker supplies checked colour words for all feasible projections and tests the other partitions by residual matching.

In particular, **when controls 16 and 17 agree, both exits must avoid their shared hue**. Indeed, each triple ((16,17,18)) and ((16,17,19)) meets every old site by adjacency, so these are two literal overlapping nonmonochromatic constraints, not just the previously stated distinct-control branch. The four loopless quotients on the actual marked labels that do not admit nine all violate the biplanar Euler bound (two 17/95, one 18/100, one 18/102). They are not candidates for further page assignment. The useful direction is a shared exterior relation with new geometry, rather than those identifications.

Run `python3 verify.py` using only the standard library to independently check rotations, exact triple/matching supports, the entire boundary and the four Euler exclusions.
