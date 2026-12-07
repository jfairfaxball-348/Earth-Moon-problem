# Budget the guarded Ore interface

The [31-label lift](../2026-12-07-reseat-two-guarded-Ore-wings/README.md) of Agent A's exact 29/160 graph is a genuine proper-nine drawing, but its quotient is **not biplanar**. Carry the following capacity rule into the construction of less dense left wings. The 34/185 quotient is **not** excluded by this rule.

## The guard and two-terminal budget

The two wings meet only in the spine (g, a, b), with ga and gb present and ab absent. The right restriction contains a K₉ missing only ab on these marked terminals. For the seven-Ore right wing used here, the 16 right labels have 82 edges in total. Each sheet can hold at most 42, so each has at least 40. A disconnected planar graph on 16 labels has at most 39 edges (one isolated vertex and a triangulation of the other 15 reaches the bound). Thus each right sheet is connected in every possible planar split.

In either sheet of a purported split, delete g from the left restriction. The terminals must fall in distinct components. Otherwise a left a-to-b path, with interior outside the right wing, could be contracted to add ab to the right sheet. Together with the other unchanged right sheet this gives a two-layer K₉, contrary to its classical thickness-three obstruction.

Write s for the order of the left wing. After deleting g, a component of order k ≥ 2 supplies at most 3k − 3 edges when g is restored; a singleton supplies at most one. There is an additional unit of deficit for a terminal whose guard edge is absent on that sheet. For a singleton that edge is the only possible edge. For a larger component containing the terminal t, take a g-to-t path in the connected right sheet. Its interior is outside the component with g restored; it may pass through the other terminal. Contract it to add the missing edge gt, proving the component cannot already be saturated.

If both terminal components have order at least two, the left sheet has at most 3s − 9 edges, before any deficits from missing guard edges. The only way to exceed that cap is one singleton terminal joined to g, and one saturated component on the remaining vertices after restoring g. The latter must also contain its guard edge by the preceding path argument. Thus such a sheet has 3s − 8 edges and uses **both** guard edges. On the opposite sheet neither is present. If it has one singleton, that singleton contributes zero and the other component loses at least one edge, giving at most 3s − 10 in total. If both terminal components are nontrivial, each loses at least one, giving at most 3s − 11. Two singletons or additional components do not increase these bounds. Hence the whole left wing has at most **6s − 18** edges.

For **29/160**, s = 16 and the left wing has 80 > 78 edges. For **34/185**, s = 21 and the left wing has 105 ≤ 108 edges.

## Constructive constraint

When the left donor has d labels including g, one complementary contact at each of its d − 1 other labels and the two spine contacts give a left wing on d + 2 vertices with |E(D)| + d + 1 edges. Use donors with **|E(D)| ≤ 5d − 7**, then engineer the two sheets. A sparse donor helps only if its branches supply the actual openings. The bound gives no split by itself.

Run `python check.py` to replay the labelled premises and the capacity calculation.

### When the ordinary cone is forbidden

If each sheet has a singleton terminal after deleting g, restrict that sheet to the other component(s) and delete any edge from g to the singleton. Merge the singleton label into the other terminal. All complementary spokes are now incident to the merged vertex. If necessary, use a right-sheet path from g to the active terminal before merging, with its interior outside the retained left vertices, to add the last spoke at g. This gives a planar split of the **ordinary cone over the left donor**. Thus if that cone is already forbidden, at least one sheet needs both terminal components nontrivial.

On such a sheet let p be the number of guard edges present. Its cap is 3s − 9 − (2 − p). The other sheet has at most 3s − 10, 3s − 9, or 3s − 8 when p is 2, 1, or 0 respectively, by the same component and missing-edge budgets. Combining these gives **6s − 19** in total, hence **|E(D)| ≤ 5d − 8** when the ordinary cone is forbidden. This last unit is substantive: a literal 40/193 donor sits at the previous bound but its [ordinary cone is forbidden](../2026-12-07-build-k8-free-ore-cones/README.md), so the new 55/314 quotient is also closed. Its proper-nine lift is still a valid control.

## Actual sparse replacements

Keep the same right Ore body, seat one real sparse left donor at the common guard, and add each spoke at an available planar socket before opening a new terminal copy. Then identify any geometrically compatible copies. These are new exact-ten targets with explicit ten-words and vertices that can be located in either physical sheet. No exact target has a certified split.

| Left donor | Exact target | Actual lift and sheets | Status |
| --- | --- | --- | --- |
| Common-tip 26/119 | 41/226 | 45 labels, 114 + 112 | Open |
| Common-tip 33/153 | 48/267 | 52 labels, 137 + 130 | Open |
| K₈-free Hajós 40/193 | 55/314 | 61 labels, 154 + 160 | Closed by the tight cone transfer |

Each target passes the complete induced Euler screen and has no K₉. Each actual drawing has a checked proper nine-colouring. The split labels are retained in the archive; the exact edge images preserve every edge once. Run `python check_new.py` with NetworkX and Python-SAT to replay both layers, both colour claims and the vertex projections. The 40-donor audit uses its independently reconstructible Hajós chain instead of rerunning a new general eight-colour search.

For the induced-density screen, compile `c++ -O2 -std=c++17 wedge_capacity.cpp -o /tmp/ore-euler` and run `python check_new.py --euler /tmp/ore-euler`. Any violating set contains a wedge (a vertex with two neighbours in the set); a set inducing maximum degree one cannot violate the bound. Force each distinct wedge into a max-closure instance whose objective is induced edges minus six times vertices. The checked maxima are at most −12 in all three graphs. The replay also checks the two literal disjoint-clique screens; neither triggers on these three targets.
