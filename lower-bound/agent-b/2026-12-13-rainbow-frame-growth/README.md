# A four-colour frame with only two real mark edges

The **15/74** graph is a verified native exact-nine graph. Its four marked labels 11–14 must all differ in every nine-colouring, even though the only edges induced on the marks are the actual matching (11,12) and (13,14). The first edge is a checked held comparison: if it is removed, a full nine-word makes 11 and 12 equal.

The same old rank-nine (K_6ee C_5) donor supplies both constraints. Partition its old sites into (S={2,3,4,5,8,10}) and (T={0,1,6,7,9}). Both marks in the first pair are adjacent to precisely (S) in the old donor; both in the second are adjacent to (T). If a mark from each pair had the same hue, the entire old donor would be restricted to eight. The actual within-pair edges then make all four marks distinct. The checker establishes the actual edge union, both planar rotations and full before/after colour words.

**Native growth.** Four further verified charts add an actual clique of one, two, three or four new sites adjacent to all four original marks. Their orders and sizes are **16/78, 17/83, 18/89 and 19/96**. In every ordinary nine-colouring the largest chart has eight pairwise different marked hues. These are native charts, not partial layer assignments of an abstract graph.

**Separate abstract target.** Add a fresh six-clique joined to those four marks but not to the old donor. This gives a **21/113 graph requiring exactly ten colours**, with a full proper ten-word. The 10-colour requirement is independent of all embedding searches. **No complete two-layer split is certified for this target.**

A useful geometric screen for the target: for each virtual cross comparison, the external graph on the four marks and six new sites must disconnect the compared pair in at least one layer. If that graph connected them in both, retaining the old donor and the two paths, one could contract the endpoints in both layers. This would draw (K_7ee C_5) in two layers, but it has 61 edges on 12 sites, above 60. This rules out particular external connectivity patterns; it does not by itself exclude the target.

Run `python -S replay.py`.
