# Native K8-free capacity caps from a rank-five palette

Two literal positive charts: **16/69 with four flags**, and **17/74 with five flags**. They need eight colours and have exact ordinary-nine flags: all zero, or any one true. Both have clique number at most seven and complete checked rotations. These do not use a singleton count in an old alpha-two donor.

The three actual bank vertices form a triangle. The other part is an actual K2 joined to C5, of chromatic number five, and is joined completely to the bank. Thus the old palette needs eight without containing a K8. Two real probes are adjacent to each other and to every site of the rank-five part, but not to the bank. Each probe's named labels form their own clique and avoid all bank hues.

In a proper nine-colouring, if both probes take colours outside the bank, they use two distinct hues. The rank-five part would have to avoid these and the three bank hues, leaving only four available colours. Thus at most one probe can name any of its flags; within a probe its own names are pairwise adjacent, so at most one flag matches. The replay exhibits all zero and single-flag modes. This avoids the compact ear design whose low-support spokes exhausted the [alternating ring's triangle budget](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1274), and it avoids the literal K8 serving as a linking witness in the compact P3 guard construction.

The fifth label is a real addition with neighbours the three bank labels and two existing names of the same bundle, seated by the checked pair of face mouths. Do not infer that either probe can keep all its name routes quiet or that a selector attachment is already planar.

Replay: `python -S replay.py`. These are palette-capacity pieces, not ten-colour witnesses.
