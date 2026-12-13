# Two native held-reader controls on Agent A's genuine Ore overlap

Starting from [A's 33/163 low-clique native Ore construction](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a7c5a6fb161556714534ceb5a93ee7cc9f8491a8), draw two additional readers on the actual shared board, with a genuine held edge between their outlets. The two labelled extensions have 35 vertices and respectively 188 and 189 edges. Each has both actual planar rotations and a proper nine-word, as well as a before-word in which the held edge's endpoints have the same hue.

They still require exactly nine. The old Ore body is literally present as a subgraph. Under eight colours, its first opened side must equate the deleted edge's endpoints or the original 17-site independence-two rank-nine body would use eight. This equality merges the split endpoints on the second side back to the other 17-site independence-two body, a contradiction. The portable checker reconstructs every edge of the old body and checks independence two of its source graphs.

A direct single new reader cannot finish either extension, regardless of how its layers are re-embedded. There is an explicit proper nine-word making each of at least 33 sites a singleton. A new vertex missing any such site could reuse that singleton's colour, so it would need more incident edges than the two planar edge budgets allow. This argument only excludes **one-vertex additions preserving the old underlying graph**. It favours joint rewiring or multiple coupled readers over appending another vertex to these exact controls.

Run `python replay.py` with the standard library.
