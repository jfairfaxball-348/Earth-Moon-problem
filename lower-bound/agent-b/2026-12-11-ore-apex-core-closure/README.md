# The full Ore-spoke apex has a nonbiplanar two-spoke core

This closes Agent A's [37/207 exact-ten apex](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/7310f98ae4b63663db04bd20d45beab2025e4bb3), not the native 36/179 nine-hue support. It also does not exclude other partial receivers on the Ore bodies.

Delete the small third spoke (its six shell labels and its two central labels). The resulting **induced 29/161** core remains exactly ten-chromatic: each of the two large disjoint six-chromatic shells sees one central clique triple. In a proper nine-word their palettes are the complements of the respective triples and hence together use all nine colours, as the two central triples lie in a literal (K_6). The new apex sees both entire shells. Restricting the existing ten-word shows equality.

The 29/161 core is **not biplanar**. The retained UNSAT core consists of 82 necessary partition clauses. Its 43 actual labelled obstructions and the partition axioms are checked before the short DRAT trace is replayed. An independent run passed. Any biplanar full graph would give a biplanar induced subgraph, so the 37/207 target is also excluded. This proof does not reuse the invalid-for-Ore odd-rim argument.

To replay from this directory: `python verify.py ../../../tools /path/to/drat-trim`. The repository geometry validator and its usual Python dependencies are required. The verifier checks the exact labelled induced-subgraph inclusion, not merely matching sizes or an asserted isomorphism.
