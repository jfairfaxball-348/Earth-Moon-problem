# Reciprocal palette containment with one real K7

Two **native 13/49 and 13/50** graphs use one physically drawn K7 and one held edge to test whether the unordered two-colour palette of actual edge (0,1) is contained in the hues of three actual star sites (2,3,4). The guard is vertex 5. A private site reads either the observed edge and the guard or the whole star and the guard. With the held edge deleted, all old port partitions extend. With it present, exactly the containment cases fail, allowing all remaining vertices to recolour. Both certified plane splits and ordinary nine-colourings are included.

## Use the relation on actual old labels

The sparse old **13/57** rank-nine board from the distributed-palette work has exactly 174 ordinary colour partitions up to renaming, with the recorded old clique fixed. On that board, in every proper nine-colouring **at least one** of the following holds:

- the actual palette of edge (10,11) is contained in the hues of (5,6,7);
- the actual palette of edge (5,6) is contained in the hues of (7,10,11).

They are reciprocal and share pivot 7. Instead of using two disjoint cliques, use one K7 and make each private site see guard 0, the pivot, and one of the two edges. A literal universal pair 0,7 would give K9. The repair really changes adjacency: for one private site, replace its pivot contact by an old proxy, either site 5 or site 11 depending on the orientation. These proxies need not have the pivot colour in every old word. The exact requirement is that all seven forbidden sets still have three common hues. The independent verifier checks this exhaustively for all 174 old words.

This produces six labelled **20/106** graphs (different group sizes and two orientations), each **exactly ten-chromatic and K9-free**, plus one saturated **19/102** construction on a different compact donor. A proper ten-colouring is stored. **All seven are geometrically excluded.** The 20-site graphs each have two degree-four labels. Removing them, or removing the one low-degree label of the 19-site graph, leaves an 18-site subgraph with 99 edges. Two planar sheets can hold at most 96 edges on those 18 labels. The apparent slack in the starting 20-site graphs therefore came from low-degree padding, not drawable room. Removing these labels also preserves chromatic rank by greedy extension.

The useful construction lesson is not to keep re-owning edges of these exact targets. Apply the reciprocal cover to a genuinely sparser high-core contact pattern, or use a smaller clique and more concentrated colour restrictions. The native 13-site containment gates above remain valid building blocks.

Run `python -S verify.py` for both native charts and independent colour certificates on the targets. The target proof only uses the old labelled adjacency, complete normalized old word enumeration, and a common forbidden triple on the actual private K7.
