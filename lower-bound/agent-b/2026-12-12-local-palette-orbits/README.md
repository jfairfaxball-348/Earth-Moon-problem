# Move from selected colour words to donor partitions

This extends the [native full-core held-edge charts](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1023) on the same [three-body 107/590 ring](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/16a50d2c39a005fbeeb571022ae3431b29c078e2). The native **114/648** graph includes a third, genuinely drawn filter. A colouring of the complete prior 112-vertex frame gives its two new observers the same singleton list, so adding their real edge removes that entire frozen donor colouring, not just one assignment of the previous observers. The original held edge is retained on its layer, and every site still survives degree-nine peeling.

## Exact limitation of the two-filter chart

Fix one complete colour partition on each of the three overlapping old bodies; fix the first body's colour labels; independently permute the other two. Check the literal overlaps and all old edges before applying either observer filter. For the three specified words:

| Old word | Admit both filters | Rejected only by triangle | Rejected only by pair | Rejected by both |
| --- | ---: | ---: | ---: | ---: |
| Triangle example | 3,307,536 | 17,280 | 0 | 0 |
| Pair example | 3,731,328 | 0 | 109,728 | 0 |
| Full escape | 3,324,816 | 0 | 0 | 0 |

This is a finite orbit calculation, not a census of all ordinary nine-colourings. In the full escape, roster repetitions within a body already prevent both filters from seeing the requisite rainbow set. A materially different move succeeds geometrically: exchange old edge 38–44 for actual edge 38–63. Its two sites belong to the same body and are equal-coloured in the escape's fixed partition. No permutation of that part can now help. The remounted **112/631** graph has a full nine-core, the same held edge with a proper equal-end before-word, and an explicit nine-colouring using changed donor partitions. This means further filtering is still needed.

## Why a single low-degree block is not enough on a critical base

Let H be vertex-critical of chromatic number nine, and attach one induced block T, with every new site's degree in the combined graph at most nine. If the combined graph is biplanar, it is still nine-colourable.

For a fixed H-colouring, the allowed list at each new site has size at least its internal degree. If there is strict surplus anywhere, greedily colour toward a surplus root along a spanning tree. Otherwise use the [degree-list theorem](https://www.renyi.hu/~p_erdos/1980-07.pdf): a single block can fail only if it is a clique or an odd cycle. For those blocks the tight bad lists must all be identical. Indeed, if two adjacent vertices have differing tight lists, start by giving one a colour absent from the other's list. The other retains surplus after that start; greedy completion on the remaining clique or path works.

If old vertex v has different memberships in two observers' neighbourhoods, colour H−v in eight hues and give v the ninth alone. The observers now disagree on whether the ninth hue is allowed, and T extends. Otherwise all observers have the same old neighbourhood N. If N contains a nonedge uv, colour H−{u,v} in at most eight hues and give both u and v the ninth. Their repeat creates list surplus and again T extends. If N is a clique and there is no surplus, a clique T gives an actual K10; an odd cycle T gives at least K9 via one of its edges. Both contradict biplanarity. Thus for this mechanism a noncritical shared donor, several genuinely different blocks, or some degrees above nine is essential. The native examples here use a noncritical donor and multiple blocks.

Run python -S verify.py for the literal rotations, reserve and words, both obstruction checks and min degree nine. For the finite orbit counts, compile count_orbits.cpp with C++17 and pipe python -S verify.py --orbit-input to the resulting executable.
