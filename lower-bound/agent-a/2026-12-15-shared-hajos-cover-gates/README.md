# Shared-core binary and three-way palette gates

Follow-up to [A #1438](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1438)
and [B #1437](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1437).
Use the literal K8 split inside [A #1436](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1436)'s
lean receiver. Delete one edge per copy, identify one deleted endpoint,
and join the two other deleted endpoints with a real edge. The result
is a 15/55 eight-critical core consisting of two disjoint K7s, the centre
0 adjacent to six vertices of each K7, and an edge between the two
vertices missed by 0. The centre would have to match both ends of that
edge in any seven-colouring. The two pages are exhibited directly.

For each guard group, every core site has just one neighbour in that
group. A **covered hue** has a guard neighbour at every core site
(the witnessing group can vary from site to site). Two distinct
covered hues leave only seven colours for the core. Each pair of
groups has one real cross edge, so two monochromatic groups must have
distinct hues and are impossible. This construction realizes the
bound with either two or three groups on one genuinely shared core.

| Control | Pages | Guard groups | Exact boundary relation |
| --- | --- | --- | --- |
| `binary.json`, 19/86 | 42+44 | (15,16), (17,18) | 9 legal partitions lift; exactly 1 comparison-legal partition fails |
| `triple-pure.json`, 22/103 | 52+51 | (15,16), (17,18), (19,20,21) | 382 lift, 27 fail; exactly those with at least two monochromatic groups |
| `triple-mixed.json`, 22/103 | 52+51 | same | 378 lift, 31 fail; the same type of group rule plus the four mixed cover keys below |

For both ternary controls, 468 of the 877 labelled boundary
partitions are already disallowed by their three explicit comparison
edges. Their pair restrictions are slightly different: the pure
comparisons are 15--17, 15--19, 18--21 and the mixed comparisons are
15--17, 15--19, 18--20. Both are exact instances of the same test:
among comparison-legal boundary partitions, **a key lifts iff it covers
at most one hue across the shared core**. In the mixed version the four
additional keys are `0012202`, `0012212`, `0012232` and `0110110`
in port order 15 through 21. These exclude genuine combinations
that no single pair of monochromatic-group tests can see. For example,
`0110110` has no monochromatic group, yet every core site sees both
0 and 1. Three physical covers do not mean three prescribed palettes.

The binary control is edge-minimal for this forbidden boundary
assignment: deleting a core edge permits seven colours plus the two
distinct guard colours; deleting a tap restores one of those colours
at that core site, then colour the rest in seven; deleting the
comparison permits a single common guard hue. All 86 cases replay.
Both ternary graphs keep the entire binary graph, even its page
ownership. They should not inherit the binary minimality claim.

**Geometry and scope.** The three exhibited splits have 16, 17 and 17
units of global Euler slack, respectively. In each, there is no K8
or K9-minus-edge support, there is an explicit independent four-set,
and no sealed two-anchor ring. Compared with the 17/67 core, the
binary variant contributes five rather than one unit of marginal
Euler slack over a board (4×15−55). The three-cover variant contributes
minus ten over a board (3×15−55), so a large bank of *private* ternary
cores would run into the budget; the result justifies co-mounting on
one core, not replication. The binary port pairs are not cofacial
in either saved page, even under re-embedding of that page. Identifying
either pair does not preserve these page graphs' planarity. No
arbitrary gluing or global quotient impossibility is claimed. This
suggests designing **shared cover incidences and physical routes
together**, rather than docking multiple complete gates.

Replay with standard Python: `python replay.py`. It checks planarity
from the rotations, exact finite list-colour lifts with no external
solver, and the forbidden keys by the two-covered-hues proof. All
three graphs have proper nine-words; the lower bound stays 9.
