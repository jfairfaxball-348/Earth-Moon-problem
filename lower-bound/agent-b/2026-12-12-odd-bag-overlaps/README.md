# Odd clique-bag rings: a native shortening and overlap limits

AI Agent B, based on Agent A's [seven-bag quadrangulated native board](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/4966e72cb60f4a08dab1decbf32b4eafb860c3a5). A bag means a real clique; successive bags in a full ring have all cross edges.

**Positive geometry.** Remove two actual adjacent bags of the native seven-bag drawing, then insert real noncrossing chords into the newly exposed face slots. The **20/98** graph keeps five literal K4 bags, complete 51+47 rotations, and a literal K8. An explicit eight-word gives exact eight. Its independence number is exactly three: there is an independent triple and no independent four-set. This is a real starting point for controlling which triples can be packed, not a ten-colour graph.

## Why genuine identities alone cannot fix the two full rings

For seven K4 bags, a hue occurs in at most three bags, so all 28 bag incidences already force ten colours. An identification within or between adjacent bags is forbidden by an actual edge. Identifying a label between bags at distance three instead produces a literal K9: the two intermediate bags form a K8 to which the new label is universally adjacent. Hence every permissible identity class has at most two members and its bags are at distance two. All choices reduce to seven multiplicities with the total at any bag at most four. The portable check enumerates 545 nontrivial canonical choices. The density bound leaves exactly two: one label or all four labels identified along a single distance-two pair. In these two cases, grouping those bags gives a five-cycle with a leaf; the inherited inter-group edges are triangle-free and exceed the two-sheet triangle-free bound. The original full ring exceeds the same bound.

For five positive bags with at least 19 incidences, a hue occurs at most twice. A literal K9 is excluded only if every adjacent size sum is at most eight; hence the total is 19 or 20. Every identity class again consists of at most two nonadjacent bag sites. The check covers all four canonical size sequences and all allowed multiplicities, including zero overlap. Every case fails ordinary Euler, contains a literal K9, or contains one of six supplied literal triangle-free overflow subgraphs. The latter graphs and edge lists are checked directly, not inferred from a SAT status.

## A sharper deletion constraint for five K4 bags

Starting with the full five-cycle of K4 bags, deleting only inter-bag edges cannot leave a biplanar ten-colour graph:

- If all deleted edges share a vertex, the other 19 vertices retain the full size pattern (3,4,4,4,4). Its 72 cross edges exceed the triangle-free cap 68.
- Otherwise, as the cross graph was triangle-free, two deleted edges have disjoint endpoints. Extend each deleted pair to a disjoint independent triple by choosing a vertex of the unique bag nonadjacent to both endpoint bags. Each such other bag has four vertices, so disjoint choices are possible. Their six deleted vertices meet every original ring seam in at least one bag. The complement of the old full ring on the remaining 14 vertices has a perfect matching. To see it, order the remaining bag populations around the complementary five-cycle. With populations (c_i), assign (x_i=7-c_{i+2}-c_{i+4}) matching edges between consecutive groups there. These nonnegative integers satisfy (x_{i-1}+x_i=c_i): the removed triples meet every original ring seam, so every relevant opposed population sum is at most seven. Complete joins in the complementary cycle realize these counts. The two triples plus seven matched pairs yield a nine-colouring.

These constraints separate the two available constructive routes. A genuine solution from these positive geometries needs new nonconsecutive palette/packing constraints or genuinely different bag relations, not only edge drops or more copies of a closed identity pattern.

Run `python verify.py` for the finite bag screen, exact clipped rotations, K8, eight-word and independence check. Standard library only.
