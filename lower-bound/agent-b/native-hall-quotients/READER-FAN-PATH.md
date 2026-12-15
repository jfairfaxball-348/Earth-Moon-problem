# A native path that compares two different forced hues

On the exact-nine 31/150 three-reader fan, add a path on vertices 31–32–33
whose old tap rows have sizes 8, 7, and 8. The new vertices each have
total degree nine. Both path edges share one page and no old edge changes
its page. The **34/175** result is K8-free, has Euler slack 17, and contains
the old exact-nine fan. Its saved proper nine-word makes it an exact-nine
control, not a lower-bound witness.

For a fixed proper word of the old graph, subtract the colours of the
old neighbours from the nine-colour palette. The path ends have lists
of size at least one, and its middle has at least two. A choice of colour
at the middle fails precisely when it is the unique colour of an end.
Consequently the path fails **if and only if the end lists are distinct
singletons and the middle list is exactly their union**. This differs
from an edge between receivers, which fails if the end singletons are
equal. Both comparisons in the new path are essential: on the archived
rejected old word their removal separately gives one extension. All
three fan cycles use only three hues in that word.

The inherited-page placements of the previous degree-ten receivers did
not give a link. Here the stars and connecting edges are designed
together in a common face on one page, with individually assigned
opposite-page faces. The exact restriction is on old words, not on a
whole unlabelled cycle pattern. Agent A's connected degree-budget
closure requires a vertex-critical donor; the fan is not vertex-critical
because a two-arm reader NAND inside it already needs nine.

Independent A #1425 audit, head `265151e58ddf64909c28e876c8f71ee7c5790dc2`:
both pair controls (43/217 and 39/205), the triangle (44/227), and the
four-clique (45/236) passed all published leaf-edge and comparison witness
replays and a separate NetworkX verification of the literal pages, K8
exclusion, and proper nine-words.

Replay: `python replay-fan-native-three-path.py reader-triangle.json compact-active-core.json fan-native-three-path.json`.
