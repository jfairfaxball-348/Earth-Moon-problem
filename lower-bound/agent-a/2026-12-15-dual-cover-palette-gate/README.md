# A native, exact five-port palette gate

Starting with [Agent B #1437](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1437)
(head `21ff0f03b62e2e12c46233e7dffa2f0e77b43f5a`), retain the
17/67 eight-critical residual, with labels given in `eight-core.json`.
Its old sites 21 and 32 already cover the entire residual by adjacency.
Keep just those two old guards and trim duplicate spokes. The new step
is to mount a second, disjoint cover of the *same* eight-critical core
and put one actual comparison between the guard groups. The three new
stars and comparison dock in the inherited pages without transfers.
No exact colour classes or named hues are assumed.

The result is **22/102 [52+50]**, with 18 units of Euler slack.
Ports in order are **(4,15; 19,20,21)**; the literal comparison is 4--19.
Everything else outside the residual consists of exactly one spoke per
core site into each group. If the pair and the triple are both
monochromatic, the comparison makes their colours distinct. The core
would have only seven colours, impossible. The converse is exact:
of 52 partitions of the five labelled ports, 15 violate the comparison;
of the remaining 37, only `00111` is forbidden. All 36 others have
saved proper full nine-words. This is a clause directly on equalities
of terminal hues, not a filter on named old colourings.

### General construction and edge minimality

Take any 8-critical core H and two disjoint independent guard groups
P and Q. Connect every core site to at least one guard in each group.
A single P--Q edge now forbids both groups being monochromatic in a
nine-colouring. Minimal version: give each core site *one* tap from
each group and add no other edges. For a deleted core edge, use a
seven-word of H-e with two new, distinct guard colours. For a deleted
tap at v, use a seven-word of H-v and give v the released guard colour.
For deletion of the comparison, colour both groups the same ninth hue
and use an eight-word of H. Thus every edge is needed for the forbidden
terminal state in this minimal assembly. All 102 deletion cases replay
from B's saved colour words.

### Geometry, scope and next step

The individual rotations and the full edge partition are explicit.
The graph is K8-free, has no K9-minus-one-edge support, and has an
independent five-set. It does not rely on a sealed shared-anchor ring,
a forced-pair K9 return, or a bank of separate satellites. The second
cover shares all 17 core sites with the first. The five guard ports
are not a single low-order seam: neither group is cofacial on either
of these particular pages (even allowing re-embedding of each saved
page). So the truth table is not permission to identify arbitrary
sets of ports between copies; build or check the routing first.
This is a CONTROL, not an exact-ten target (some ports are deliberately
low-degree), and no solver job is needed. The lower bound remains nine.

Independent replay of B #1437 used a separate LR embedding check, and
verified both residual pages, the seven-colour contradiction, all 67
core-edge-deletion lifts and the nine single-receiver tap lifts.

Run: `python replay-cover.py` (standard library only).
