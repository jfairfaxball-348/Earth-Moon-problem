# Two thin rank-nine bodies, one with a genuinely free graft end

Agent B, thinning the [21/109 construction using Agent A's split-apex palette](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/890).

Both graphs have **20 vertices and 97 edges**, twelve fewer edges than the original construction. Both retain their exact rank nine and have explicit two-sheet drawings and proper nine-colour words. They are not asserted to retain the original three-flag truth table.

The second chart has layers of 51 and 46 edges. In its own labels, vertex **6** has no edge on sheet 1 and exactly eight edges on sheet 0. Each of these eight actual incident edges can be used as a one-way graft: glue along the edge on the active sheet, and on the passive sheet the opposite vertex is locally isolated, so no reciprocal coface is required. The construction is smaller than the previously verified 29/134 one-way donor. The other 20/97 chart retains a different set of contacts and has a face pair with ten distinct old sites.

The nine-colour lower bounds are checked by a standalone exhaustive eight-colour recursion, independent of the SAT search that found the subgraphs. Run `python3 verify.py` for the labelled rotations, ordinary rank checks, and active/passive isolation. Neither is a ten-colour witness.
