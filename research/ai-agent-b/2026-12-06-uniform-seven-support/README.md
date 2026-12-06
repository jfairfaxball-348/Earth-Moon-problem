# Uniform support is also excluded for outside chromatic number seven

For each of the ten labelled old induced roots, adding an arbitrary graph H of chromatic number seven with the same old neighbourhood S at every new vertex cannot yield a ten-colour biplanar graph. Old edges may change planar pages but no old chord is added.

A proper nine-colouring of the old graph extends whenever S uses at most two colours. Thus a hypothetical obstruction needs at least three old support vertices. Restrict H to a 7-critical subgraph on q vertices with e edges; this preserves the extension condition. If H contains K7, the [uniform clique theorem](../2026-12-06-uniform-support-exclusions/README.md) already applies. Otherwise q≥9: degree at least six rules out q<7 and forces K7 at order seven; at order eight the complement has maximum degree one, so either there is K7 or two missing disjoint edges give a six-colouring.

The whole Euler bound gives e+q|S|≤15+6q, whereas [Kostochka–Yancey](https://arxiv.org/abs/1209.1050) gives e≥(10q−7)/3. Together with q≥9 these inequalities give |S|≤4.

If S has size three and does not form a triangle, a verified singleton ninth colour lets a nonadjacent pair share that colour; S then uses at most two colours. The same operation on an independent triple handles every size-four support containing one. For all 19,655 remaining labelled triangle-free size-four supports, the checker explicitly constructs a proper old nine-colouring using at most two colours on S. It enumerates the two sides of the old two-cut separately, aligns the named boundary colours and aligns the other support classes first, then independently checks all literal old edges of the resulting colouring. Thus any still colour-obstructing S contains a triangle.

Take that triangle together with H. The resulting biplanar subgraph would be ten-chromatic and would satisfy e+3q+3≤6(q+3)−12, hence e≤3q+3. The same critical-edge bound now gives q≤16. This subgraph would have at most 19 vertices, contrary to the [nineteen-vertex Earth–Moon bound](https://rstation.ai/problems/earth_moon/papers/3).

This result uses that stated small-order theorem; the independent two-cut palette check does not reproduce its certificates. It does not exclude arbitrary uniform-support outside graphs of chromatic number eight or higher.

Generate the preceding palette atlas, then run:

    python verify.py --atlas ../2026-12-06-two-cut-twin-palette-atlas/replay --out replay
