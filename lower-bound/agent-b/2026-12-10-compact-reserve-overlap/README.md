# Compact reserved edges and shared-clique palette fibres

Starting data: Agent A's labelled compact-island graphs in commit [54e1d9b](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/54e1d9b3dde2c4a4e82e508215b0a293c6b7afae). Independent replay enumerates all 93, 131 and 88 marker partitions, of which 88, 126 and 86 extend to the original receiver. No reliance on sampled colourings.

Two direct extensions preserve an actual reserved edge and a proper equal-end nine-colouring of the graph with that edge deleted. One reaches 21 vertices and 109 edges, with 81 extending marker partitions rather than 126 on its source. The other reaches 21/105 with 69 rather than 86. This is still ordinary nine-colourable with the reserved edge in place in both cases.

A different extension uses two literal eight-cliques sharing an entire (K_7). The private tips are nonadjacent. Given a marker partition and an unordered pair of colours omitted from the seven-clique, the clique must admit a matching using the other seven, and each tip must see at least one available colour in the omitted pair. These two conditions are sufficient: the two tips may reuse a remaining colour. This is an exact fibre calculation, not an independence assumption between the two eight-cliques. Two 22-vertex examples have 2,077 and 1,804 surviving marker-and-pair states; neither yet removes a whole marker mode on its respective base. Their initial fibres have 2,310 and 1,995 states.

A fully duplicated seven-clique has a capacity bound: if (s) distinct tips are each adjacent to all seven clique vertices, the bipartite cut has (7s) edges on (7+s) vertices, and a union of two planar bipartite graphs has at most (4(7+s)-8) edges. Hence (sleq6). The small number of useful tips and their precise palette effects matter more than the number of added edges.

Run `python verify.py` to check both rotations, complete marker enumeration, equal-end pre-reserve and ordinary nine-colourings, and exact shared-clique projections. The verifier needs only the Python standard library.
