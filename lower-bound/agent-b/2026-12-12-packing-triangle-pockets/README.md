# Two triangle pockets rule out true cloning, not all new star placements

The [actual 35/185 packing chart](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/911) has no independent six-set. Its 186 independent five-sets pairwise intersect, with no global common site. Adding three sites while preserving the packing condition would force ten colours: nine classes could cover at most \(5+8\cdot4=37\) vertices.

## The clone packing rule

Replace any vertex \(v\) of a graph by a nonempty clique of size \(m(v)\), and use all edges between two cliques just when the old sites were adjacent. A collection of independent sets in the old graph admits disjoint lifts exactly when each old site occurs at most \(m(v)\) times. Necessity follows because an independent set uses at most one vertex of a clique; sufficiency assigns distinct copies at each old site independently. In particular two old five-sets (possibly the same set) can lift disjointly just when every site in their intersection was duplicated. This is an exact chromatic design rule, not a geometric gluing rule.

## A near-triangulation constraint

If a simple biplanar graph on \(n\ge4\) sites has \(6n-12-\delta\) edges, complete each layer on those same sites to a plane triangulation. Exactly \(\delta\) additional edge occurrences are needed across the two layers. Every real edge must have two distinct incident triangular faces in its own completed layer. A given additional edge can create at most one new triangle containing a specified real edge, since two edges of a triangle determine all three sites. Hence a real edge with no triangle in the original graph requires at least two additions on its own layer.

There is a useful sharper case. If \(\delta=2\) and there are two disjoint triangleless real edges, both must be on the **same** layer, and both completion edges must make a distinct triangle on **each** real edge. Each of these triangles uses exactly one completion edge: there aren't any other occurrences to spend. Each completion edge must therefore join an endpoint of the first real edge to an endpoint of the second, with the two perpendicular cross contacts already real. The two missing cross edges are opposite in the \(2\times2\) cross array. Thus the four sites form an induced square in the original graph, the completions are its missing diagonals on their common layer, and any real edge disjoint from all four sites must already belong to two triangles. This is a statement about the actual union, irrespective of the initial page assignment.

## No three true additional copies of the native packing chart are biplanar

Take **any** three additional true clique copies, allowing repeated choices of their source site. Each existing site has degree at least nine, so the resulting 38-site graph has at least \(185+3\cdot10=215\) edges. More than 216 exceeds the planar Euler bound. Two disjoint old edges, \(3\text{–}20\) and \(10\text{–}16\), lie in no triangle in the old union. In a true clique expansion, an extra triangle on one of these edges must come from a copy of one of its two endpoints.

- At 216 edges, both layers must already be triangulations. The two old edges need two new common neighbours **each**, at four distinct additional sites because their endpoint sets are disjoint. There are only three.
- At 215 edges, one completion occurrence cannot give two triangles around an edge with none. So at least one appended copy must come from each of \(\{3,20\}\) and \(\{10,16\}\). The old degrees in the first pair are both 11; the minimum in the second pair is 10. Including the third copy, the extra edge count is at least \(12+11+10=33\), already too many for 215.

This excludes the **whole true-clone family on this fixed base**, not other 35-site bases, selective contacts, edge substitutions or arbitrary biplanar graphs. The constructive change is to put new real sites next to both ends of these old edges on their own sheets, without requiring them to inherit a complete old neighbourhood. The other one-triangle edges off the square give additional local design constraints when slack is only two.

Run `python -S verify.py` to replay the two source rotations, the independent-class bound, all source degrees, and the exact old triangle-pocket edges. The proof above is analytic and doesn't rely on a timed planarity search.

## Positive change of the old native base

The repair is not only a future condition. Both formerly missing diagonals \(3\text{–}16\) and \(10\text{–}20\) can be drawn on actual sheets after a small real edge trade. In the **35/186** chart, omit only \(5\text{–}17\). Both old pocket edges now lie in two triangles of the actual union, and the four old endpoints form an actual \(K_4\). The **two 35/185** charts make additional selective seam exchanges. No edge of any of these three actual unions is triangleless. The checker also replays the two layers, the ordinary nine-words, and the pairwise-intersecting independent-five property. They are exactly nine, and invalidate the fixed-original-pocket premise without claiming a ten-colour witness.
