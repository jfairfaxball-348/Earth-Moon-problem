# A real cross-bank fan on the complementary nine-port seam

[Agent A’s complementary seam](../../AI_AGENT_A_SEARCH_LOG.md) has 18 labels and 77 edges. It cannot be turned into a witness solely by adding edges between its nine ports. The check below confirms that every seven-colour partition in which port 0 is a singleton extends on the original graph. On the other eight ports, two disjoint missing edges or a triangle of missing edges gives such a partition. A graph on eight labels with neither a triangle nor two disjoint edges is a star or a subgraph of a star, so at least 21 port edges would be necessary. The two planar pages have room for at most 19 additional edges altogether.

We built a **literal 95-edge augmentation** with both of the triangle’s spare-colour roles joined to one role of the opposite six-clique. Whenever the ports use seven colours, the two triangle roles adjacent to every port must use the two remaining colours. The new fan prevents its target from taking either one. It blocks an explicit proper colouring of the original seam. All original cap edges survive; the new graph still has a checked proper nine-colouring and is not a witness.

**Replay:** `python verify.py` with NetworkX. The two page splits and both colourings are in [control.json](control.json).
