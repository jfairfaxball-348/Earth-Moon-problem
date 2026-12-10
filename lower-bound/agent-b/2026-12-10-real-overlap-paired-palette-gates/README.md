# Real shared ports and a mounted three-pair colour gate

Four native paired-palette gates permit a marked pair to be the *same graph vertex*. These are literal identifications with planar rotation certificates, not equal-colour assumptions. Three (K_6) receivers each use one already-identified pair and three remaining comparisons, with 141 admissible boundary partitions each. One (K_7) receiver uses one identified pair and two remaining comparisons, with 17 partitions. Each forbids only the partition in which every remaining pair agrees, with respect to the literal clique on light ports.

Separately, a 52-vertex, 248-edge assembly mounts a complete (K_7) three-pair gate on a 45-vertex rank-nine donor. Its three pairs are ((22,30),(29,21),(43,25)); all three light ports 30, 21, 25 are mutually adjacent. The last two light edges did not fit the starting ownership, but a reownership preserving *every* existing graph edge placed both. An explicit ordinary nine-colouring is in the certificate; this is not a new lower bound.

A receiver vertex contacts one member of each marked pair. In (k+t=10) with (k) receiver vertices and (t) pairs, each list has at least (k-1) colours. Hall fails precisely when all (k) lists are the same ((k-1))-set. The all-heavy choice and each single flip occur: their forbidden-colour sets can all equal one (t)-set only when every pair agrees. Conversely, agreement within each pair yields the same (t) distinct exclusions at every receiver vertex because the light clique is real. This proof also covers an already-identified pair.

Run `python verify.py` for independent sphere-rotation and boundary matching checks (stdlib only).
