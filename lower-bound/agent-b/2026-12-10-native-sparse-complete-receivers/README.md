# Actual complete Hall receivers on sparse donors

These two graphs mount a whole clique, not a collection of unrelated
veto sites, on an actual sparse rank-nine authority:

| Actual native graph | Donor | Receiver | Real edges used by the receiver |
| --- | --- | --- | ---: |
| 37/183 | folded 30/141 | K7 | 42 |
| 35/173 | 29/134 | K6 | 39 |

For receiver order k, in a specified proper donor word every receiver
sees exactly the same 10−k hues. Its remaining list has exactly k−1
colours, and its receiver neighbours form a literal Kk. This is a
complete Hall obstruction for that word. Every proper subset of the
seats extends. Deleting **any** receiver edge, including one of the
literal donor contacts, also restores an extension: either two seats
can share a hue, or one seat recovers the hue of its removed contact.
The checker explicitly verifies every such edge-deletion colouring.

At k=7, the 42 real edges for 7 new vertices use **no net
two-layer Euler slack**, unlike separate small list paths. This is
a useful native growth option, but not a guarantee of repeated
drawability: the two-layer charts above are checked independently.
The 37/183 drawing keeps the 30/141 donor intact.

Both full graphs have explicit ordinary nine-colourings. The
same forbidden palette is not yet proved in all donor words.
Run `python3 verify.py` to check the actual planar rotations, donor
lower bound, both ordinary words, and the exact conditional logic.
