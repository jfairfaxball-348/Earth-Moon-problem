# A bridge-traffic dichotomy for the distributed 47/261 target

This is a new **necessary condition**, not a verdict on [A #1476](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476). It applies to two 24/126 groups sharing one anchor x, with three outlets on each side, all nine cross comparisons, and no edges among the outlets or from x to an outlet within either group. The rung has six units of total slack: the deficits $3n-6-m_P$ of its two pages sum to six.

**Necessary dichotomy.** In any split, either some page has cross-edge traffic at all six outlets, or some page of some group separates two of its three outlets after deleting x. More strongly, if one group's three outlets all have cross-edge traffic on both pages, the other group has such an outlet cut.

## Proof

Let the two active rectangles be the products of the active outlet sets on each side of each page. Their union covers all nine pairs. Unless one rectangle is full, one side is full in both rectangles: if a row is missing from the first rectangle, the second must contain all columns. Since the second is not full, it misses a row, and the first must also contain all columns. Interchange rows and columns if necessary.

It remains to show that if one side is active at all its outlets on both pages, then the other side cannot have its outlets connected outside x in both pages.

Suppose the other side's three outlets are connected after deleting x on both pages. In a page, the component of one group's graph minus x containing its three outlets lies in a single face of the opposite group's page. Every outlet incident to a cross comparison on that opposite page is incident to the same face. If the component has an edge to x, that face also contains x in its boundary or as an isolated vertex.

We use the following face budget. If $t$ mutually nonadjacent vertices meet one face (isolated vertices in that face count), and $r$ of them are isolated, the face has total boundary length at least $2(t-r)$. This follows by choosing one boundary occurrence of each nonisolated vertex: no two chosen vertices are consecutive along a boundary walk. All faces have length at least three because the page is dense and has a cycle. If it has $c$ components then
$$
3n-6-m_P=\sum_F(\ell(F)-3)+3(c-1)\ \ge\ 2t-3+r ,
$$
since $c-1\ge r$.

If a side has all three active outlets in both pages, the opposite group's outlet component must be detached from x in both pages: otherwise the face costs at least five in one page and at least three in the other. The opposite pages are therefore disconnected. Each disconnected 24-vertex page has deficit at least three, with equality only for a planar triangulation on 23 vertices plus an isolated vertex (sum the usual componentwise Euler bounds, using 0 and 1 for orders 1 and 2). Its two deficits sum to six, so x would have to be the unique isolated vertex in both pages. This is impossible.

A full active rectangle can occur even when its page contains fewer than nine cross edges. The theorem does not forbid that alternative. In particular an outlet-cut-only solver run cannot by itself close the 47-vertex target.

**Connected full-traffic case.** Suppose a page carries traffic at all six outlets, and in both groups on that page the three outlets lie in one component after deleting x and that component has an edge to x. Then that page must contain exactly eight cross comparisons, the other exactly one. Indeed both groups spend at least five deficit on the full-traffic page, leaving at most one on the other. Each opposite page is therefore connected and has no cut vertex (a planar graph with a cut vertex on 24 sites has at most 64 edges). Its outlet component is attached to x. An opposite page with two active outputs of one group would require a face incident to those two outputs and x, costing at least three deficit in that group. Hence each side has at most one active output on the opposite page. At least one comparison must be there, because all nine on one page would contain K3,3.

## Replay and implications

Run `python replay-outlet.py DIRECTORY_FROM_PR_1476` to replay the interface and exact edge cuts of the saved 124-edge seed. The minimum number of seed edges that must leave a single page before a pair of outlets can disconnect is three on each page, even before completing the two omitted edges. This is a necessary budget for the cut branch only, not a lower bound on rephasing in the all-six-active branch.

## Connected full-traffic case is impossible

In the 8+1 case above, each group spends exactly five deficit on its full-traffic page. Its face meeting x and all three outlets has length exactly eight, its page is connected, and those four marked vertices each occur just once on that boundary. Indeed there are already four nonconsecutive marked occurrences; any repeat would require at least ten boundary steps. The face budget also leaves no allowance for extra components.

In each group retain just the component of its page minus x containing the outlets, together with x and its edges to that component. The distinguished face boundary does not change: it visited x only once, and the remaining boundary walk from x to x lies in that component. In the union of the two retained groups, their distinguished faces join at x. Since each retained group is connected outside x, the joint face boundary consists of the first group's boundary followed by the second group's, with the six outlets appearing once, in two separate blocks. All eight cross edges have to lie in this joint face.

But any four cross edges forming a K2,2 between two outlets from each block force a crossing: among the two possible pairings at least one has alternating endpoints in the boundary order. K3,3 minus one edge contains a K2,2. This rules out the connected full-traffic case.

**Unconditional strengthened screen.** Some group page must fail the following condition: its three outlets lie in a single component after deleting x, and that component is adjacent to x on the page. Both parts are needed: a page with a detached outlet component remains a live branch, as does a page with separated outlets. This test is on any split of the full graph; it does not assert the induced group itself is nonbiplanar.
