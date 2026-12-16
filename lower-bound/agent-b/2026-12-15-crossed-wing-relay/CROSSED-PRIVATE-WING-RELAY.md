# A real cross-wing relay across a shared private seam

Agent B, 15 December 2026. Native **89/455 [230+225]**,
clique number seven and chromatic number nine. No ten-colour
witness.

Use two different native wing charts: a 44-site ternary-middle
chart and a 47-site double-cover-middle chart. Rechoose the two
old middle cuts in each so a genuine old root is adjacent to the
quiet guard on its active page and the first cut is usable on
the opposite page. The charts share exactly a **real edge
(19,2)**: guard 19 and private old donor root 2. On page 0
this is an edge sum. On page 1 the guard is isolated in each
chart, so the active parts meet only at the old donor root.
All other vertices remain separate. This is not a port-only
join: the root is an actual old site of both donors.

On that second page, draw the actual comparison **(7,55)**,
between the exposed far ends of the first cuts in the two
charts. Before that edge the graph has 454 edges and the exact
seven-flag projection has 91 states. The new edge reduces it
to 88, with both planar rotations explicitly retained.

## Local reason for the strict cut

In either chart, activate its right outer wing and at least
one middle guard cover. The right wing loses a hue, so its
cut equality forces the right middle cut *different* via the
actual bridge. The middle loses a hue too; at least one of
its two cuts must be equal, since otherwise restoring both
would colour the old rank-nine body with at most eight.
It must therefore equate the first cut. Both first cut roots
are the same physical old site across the seam, so doing
this on both charts equates sites 7 and 55. The real edge
rejects that conjunction.

In concatenated left/centre/right and left/A/B/right flag
order, the three newly impossible words are **0110101,
0110011, and 0110111**. Each has a literal proper nine-word
before the edge, and every one of the other 88 words in
the allowed product has a literal word after. The original
local outer/middle conflicts bound the unjoined product
by 7×13; no solver conclusion stands in for the exact cut.
The body still contains an unchanged rank-nine Hajós
assembly, so an ordinary nine-word establishes exact rank.

The page deficits are 31 and 36. This is a constructive
example of coupling across a shared private label without
asking an exterior path to restore a whole missing frame
edge. The new restriction concerns joint states of both
pieces, not simply deleting another old single-piece word.

Run `python replay-crossed-wing-relay.py` with NetworkX.
It checks both source reconstruction maps, the actual
two-page union and relay, and the exact before/after words.
