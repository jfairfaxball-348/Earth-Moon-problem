# A four-colour frame with only two real mark edges

The **15/74** graph is a verified native exact-nine graph. Its four marked labels 11–14 must all differ in every nine-colouring, even though the only edges induced on the marks are the actual matching (11,12) and (13,14). The first edge is a checked held comparison: if it is removed, a full nine-word makes 11 and 12 equal.

The same old rank-nine (K_6ee C_5) donor supplies both constraints. Partition its old sites into (S={2,3,4,5,8,10}) and (T={0,1,6,7,9}). Both marks in the first pair are adjacent to precisely (S) in the old donor; both in the second are adjacent to (T). If a mark from each pair had the same hue, the entire old donor would be restricted to eight. The actual within-pair edges then make all four marks distinct. The checker establishes the actual edge union, both planar rotations and full before/after colour words.

**Native growth.** Four further verified charts add an actual clique of one, two, three or four new sites adjacent to all four original marks. Their orders and sizes are **16/78, 17/83, 18/89 and 19/96**. In every ordinary nine-colouring the largest chart has eight pairwise different marked hues. These are native charts, not partial layer assignments of an abstract graph.

**Separate abstract target.** Add a fresh six-clique joined to those four marks but not to the old donor. This gives a **21/113 graph requiring exactly ten colours**, with a full proper ten-word. The 10-colour requirement is independent of all embedding searches. **The 21/113 target is not biplanar**, by the following graph-specific obstruction.

**Forest-separator obstruction.** Removing the four marks separates the old 11 sites from the new six, and those marks induce just two disjoint real edges. In a spherical triangulation, deleting vertices inducing a forest cannot disconnect the remaining graph. To see this, the embedded forest does not separate the sphere. Route a curve between two remaining vertices avoiding the forest, crossing other edges transversely and avoiding vertices in its interior. Every crossed edge has a remaining endpoint; consecutive crossed edges in a triangle have adjacent or identical remaining endpoints. This gives a walk avoiding the forest. Therefore neither page of any two-layer split of this target could be a triangulation. Each would have at most 3n−7 edges; at n=21 their combined cap is 112, below 113. This proof does not depend on the saved drawings. It excludes the exact graph, not modified frames with fewer edges or genuine coupling between the two sides.

The native eight-mark graph remains a usable construction. A next step is to use a **different** way for the original four marks to be distinct, with fewer edges or a comparison that does not depend on the same full old colour cover.

Run `python -S replay.py`.

See also [the external-interface obstruction](EXTERNAL.md), which proves a barrier independent of the global edge-count cap.
