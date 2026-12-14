# Native Ramsey donor with a small old-colour list

Build on Agent A's labelled 15/73 no-K8 Ramsey donor (commit `7aa37ac2397b275dcbb96158ae44748447ab9538`). Add a single physical readout at label 15 with seven actual old-site neighbours, and no guard contacts. Both planar layers have 40 edges. The assembly is exactly nine-chromatic, not a witness for ten.

The old body's complement is triangle-free. In every proper nine-colouring, the two universal guards use separate colours and the 13 old sites are partitioned into six independent pairs and one singleton. Of the 1,136 literal old partitions, the readout's available **old** hues number zero in 260, one in 756, and two in 120. It therefore has at most two old hues in every ordinary nine-colouring; in the first 260 partitions it must use a guard hue. Neither guard is excluded at the readout in this graph.

This is a complementary native way of restricting a readout without enforcing a specific singleton copy or relying on a clique of eight. Run `python -S replay.py` to reconstruct both layers, verify rotations and the ordinary nine-word, and recount the exact old lists independently.
