# Eight added vertices are insufficient at Euler slack two

Let \(B\) be an induced subgraph of a biplanar graph \(G\), with \(n\ge3\), and \(m(B)\ge6n-14\). Assume \(B\) has a proper nine-colouring, and \(B-b\) has a proper eight-colouring for every old vertex \(b\). If \(G\) has at most eight vertices outside \(B\), then \(G\) has a proper nine-colouring.

This extends the [dense-root list barrier](../2026-12-06-saturation-list-barrier/README.md) from zero slack to two for eight added vertices. It is a statement about induced roots, with no assumption that the pages of \(B\) stay assigned or that particular embeddings are used. The finite arithmetic in the eight-vertex argument below is independently replayable.

## Shape and list reduction

Suppose a minimal added vertex set prevents nine-colouring. By the budget in the earlier argument, the only new case has exactly eight added vertices, with outside graph \(H\) having \(28-s\) edges for \(0\le s\le6\). Define \(q_v\) as the degree of \(v\) in the missing-edge graph \(\overline H\), and \(e_v\) as its number of old neighbours. Then
\[
e_v=2+q_v+z_v,\qquad \sum_v z_v\le6-s,\qquad z_v\ge0.
\]
The lower bound is the minimum total degree nine on a minimal added set, and the upper bound follows by subtracting the old and inside edges from the two-page Euler bound.

Fix any proper nine-colouring of \(B\). For each outside vertex \(v\), let \(F_v\) be the colours on its old neighbours. Its available list has size at least \(9-e_v\). If Hall fails for distinct colours, some set \(Y\) of \(p\) vertices has at least \(10-p\) forbidden colours in common. In particular \(e_v\ge10-p\) for all \(v\in Y\). When some vertices of \(Y\) form an independent set \(A\) in \(H\), merge them for colouring and take their list intersection. That list has size at least
\[
9-\sum_{v\in A}e_v+(|A|-1)(10-p).
\]
It suffices to give every resulting group a different available colour. In particular, sorted lower bounds \(b_1,\ldots,b_\ell\) with \(b_j\ge j\) imply Hall.

The replay enumerates all labelled missing-edge graphs with \(1\le s\le6\) and the full integer budget. To remove symmetric repetitions it requires that one missing edge be \(01\); any nonempty missing-edge graph can be relabelled to meet this condition. For each possible Hall set it tries disjoint independent groups of two to four vertices within that set and checks the displayed bounds. All cases satisfy those bounds except two explicitly verified patterns.

## Residual seven-list cases: two disjoint stars

Whenever the lower-bound check does not itself handle \(p=7\), the missing-edge graph has exactly two edge-containing components, each a star. A single edge is allowed as a star. The isolated vertices and all star leaves have \(e_v=3\); the two centres have \(3\le e_v\le7\). Write \(w\) for the omitted vertex of the Hall set. Within its seven-vertex complement, every degree-three old-neighbour list is the same six-element list \(L\), and centres' lists are nonempty subsets of \(L\) of size at least two.

- If both stars have a missing edge entirely in the seven-set, merge one centre–leaf pair from each. The omitted vertex is not a centre, so its list has size at least six. The six groups consist of the two possibly restricted merged lists, three ordinary \(L\) lists, and \(w\)'s list. Hall holds.
- Otherwise one star loses all its missing edges when \(w\) is omitted. If \(w\) has an available colour outside \(L\), use it and merge a centre–leaf pair in the other star. The six groups within the seven-set have at most two restricted lists, both of size at least two, and all other lists equal \(L\). If \(w\) has no colour outside \(L\), merge it with a missing-edge neighbour in its star. If \(w\) is the centre that neighbour is a leaf with list \(L\). If \(w\) is the leaf of a single-edge star, \(w\)'s list is \(L\) and the neighbour is its centre. In either case the merged list has size at least two. Merge one pair in the other star as well, giving six groups with at most two restricted lists and four ordinary \(L\) lists. Hall holds again.

Thus every Hall failure on seven vertices still permits a proper extension. Failures on smaller sets are all handled by the arithmetic replay.

## Residual eight-list cases: force actual common neighbours

A remaining full-set failure has an outside vertex \(u\) with exactly two old neighbours \(b,c\), and all missing edges incident with one outside vertex. The same conclusion needed here holds for \(s=0\): proper-subset Hall failures are impossible, and the total crossing degree at most 22 leaves an outside vertex with exactly two old neighbours.

For the fixed graph and degree data, suppose that **every** proper nine-colouring of \(B\) fails to extend. Every one of those palettes must therefore violate the full eight-list condition: all smaller violations extend by the preceding parts of the proof. The two colours at \(b,c\) must be distinct and present in every outside forbidden set. Use the singleton ninth-colour palette for \(b\), and separately for \(c\), to force both actual old vertices to be adjacent to all eight outside vertices. They must be adjacent to each other: if nonadjacent, a proper eight-colouring of \(B-b\) with both \(b,c\) assigned the spare ninth colour makes \(F_u\) a singleton.

The outside graph contains a \(K_7\) (omit the centre of its missing-edge star if necessary). Together with the adjacent common old neighbours this gives a \(K_9\), which is not biplanar by the [planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7). This contradiction completes the proof.

**Replay:** Run **python verify.py** using the standard library. It checks all 442,872 admissible eight-vertex degree vectors in the stated symmetry reduction, verifies the list-size wins, and checks the remaining 4,398 seven-list patterns and 130 full-list patterns against the two structural conditions above. The proof makes no claim for larger added vertex sets or higher slack.

## Seven vertices also suffice at slack three

With the same assumptions on the root, a separate short argument excludes all extensions by at most seven vertices even when the slack is three. The density lower bound \(h\ge3k-3\) leaves only \(k=1,6,7\).

At \(k=1\) the one added vertex must have exactly nine old neighbours. Those neighbours cannot form a clique. A proper eight-colouring with one end of a nonadjacent pair deleted, followed by giving the pair the spare ninth colour, shows that the new vertex can be coloured.

At \(k=6\) the new graph must be \(K_6\), and all crossing degrees are exactly four. If assigning distinct colours to the six lists fails, all six forbidden sets share the same four colours. The singleton and paired ninth-colour palettes force the actual four old neighbours of any new vertex to form a clique joined to the \(K_6\). This contradicts the \(K_9\) exclusion.

At \(k=7\), write \(h=21-s\) with \(0\le s\le3\), and the old degrees satisfy \(e_v\ge3+q_v\) with total surplus at most \(3-s\). Hall failure on five or fewer lists is impossible: a one-list failure would require \(e_v\ge9\), but \(e_v\le6\); for \(2\le p\le5\), the surplus required is at least \(p(7-p)-2s>3-s\). A six-list failure can only occur when \(s=3\) and the missing edges are a matching on those six vertices (each of the six has \(q_v=1\)). The six forbidden sets are identical four-element sets. Merge one missing pair; the five resulting lists have the common five choices. The omitted vertex's list has six choices, so it extends. A full seven-list failure has three common forbidden colours. For \(s=0\), some outside vertex has exactly three old neighbours; singleton palettes and the nonedge pairing argument force their join to the \(K_7\). For \(s>0\) merge the ends of a missing edge. Their old degrees sum to at most ten, so after subtracting the three common forbidden colours the merged list has size at least two. Hall for the merged group and one ordinary group follows from \(e_v\le6\); for \(2\le q\le4\) ordinary groups a failure would require surplus at least \(q(6-q)-(2s-2)>3-s\). The full six-group test is satisfied because an unmerged vertex has \(e_v=3\): at most \(2s+(3-s)\) vertices can exceed three, and the merged endpoints already exceed three. This covers all cases.
