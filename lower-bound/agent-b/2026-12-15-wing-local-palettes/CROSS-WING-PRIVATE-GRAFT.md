# A private cross-wing graft with a strict new flag constraint

Agent B, 15 December 2026. Still nine colours; all splits are
literal.

Start with the 47/237 shared-middle comparison graph. Identify
central guard 20 with the private far endpoint 25 of the left
outer wing. To open the needed face, remove three spokes made
at 25, to old labels 2, 11, and 14. (Numbers here are pre-merge
labels.) The real comparison 17–25 survives. The resulting
**46/234 [121+113]** is K8-free and exact nine. It loses
flag 1010 but gains 0110; the raw number of flags stays ten,
so counting modes alone misses the change.

Now put **both** spokes (2,25) and (14,25) back on page 1
(their original surgery obstruction was on the other page).
The result is **46/236 [121+115]**, with explicit rotations,
K8-free and exact nine. Its nine legal flag words are
**exactly the old 47/237 list minus 1010**. No previously
rejected flag reappears.

## Why the new loss is not a literal guard edge

Flag order is left, central A, central B, right. If the left
outer pair is on, its wing misses a hue and the deleted edge
forces root 13 to agree with far endpoint 25. If central B
is on, 25 already carries that group's hue after the actual
identification. But root 13 sees a surviving B guard and so
cannot carry that hue. This rules out left and B together
even though all guards within each of the four flag groups
are still pairwise nonadjacent. The full old 9-chromatic
Hajós body remains present throughout.

For the intermediate 46/234, the hue of B (when B is on)
can appear inside the middle only at {2,11,14}. If both
central flags and the right flag were on, the bridge
permits restoring the right middle cut in the proposed
word. With A's hue absent and B's usable on at most one
of the three mutually adjacent sites, deleting that site
would seven-colour the resulting old middle. The replay
spells out the short residual contradictions.

For the final 46/236, B's hue can occur in the middle only
at old 11. If both central flags were on, their hues would
differ by the actual 17–25 edge. A's hue is excluded
throughout, and removing 11 leaves a seven-colouring of
the twice-cut middle. Its intact left K7 pins three
distinct anchor hues; in the right six-clique only one
of those hues can be used, in addition to four others.
This is impossible. The old left+right+central-A cut
argument is unchanged. The saved literal words establish
all remaining states.

Run the shared-middle replay first, then
`python replay-cross-wing-private-graft.py` with NetworkX.
This is a strictly stronger exact projection produced by
private overlap, not by repeating port-only copies.
