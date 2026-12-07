# One-sided guard spokes on overlapping gaps

The actual 10-label centre has 41 edges. The four missing pairs now
form two disjoint two-edge paths, not a matching. Each gap is supplied
with a native two-input, two-output donor. Each output guard is already
adjacent to at least one of the two inputs, and one of the four possible
contacts is missing in every module.

A nine-colouring of the ten centre labels repeats a hue on some gap.
For that particular gap, either endpoint suffices to forbid the common
hue at a given output guard. All donor labels are then forbidden that
hue, despite the donor requiring nine. This proves the exact lower
bound ten with the supplied checked ten-colouring (78 labels, 449 edges).

The two pages of the complete 86-label lift have 224 and 225 edges, with
a proper nine-word and edge-bijective projection to the 78-label graph.
Both guards of each module are actual centre representatives, not
copies. The full 78-label split remains open; the lift is not a witness.

Run `python check.py` with NetworkX. To move the slack onto the
near-saturated Q side, reflect the donor orientation during the next
mount so the missing spoke is incident to the Q guard, not K. The
certificate here removes one spoke per tile on K.
