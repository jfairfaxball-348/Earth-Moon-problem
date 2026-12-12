# K₈-free nine-chromatic donors with density tending to 35/8

The preceding rolling construction retained a universal apex. Removing that restriction allows the rank-nine split to operate directly, saving about half an edge per vertex in the limit. The recorded K₈-free biplanar donors have **21/99, 29/134, 37/169, 45/204, 53/239 and 61/274** vertices/edges. They need exactly nine colours and have no universal site. From 29 vertices onward the construction has maximum degree at most 16 (the sample maxima are 13 to 15).

## Direct rolling split

Start with the drawn Sulanke nine-chromatic graph K₆ joined to C₅. Pick a hub h with a spoke on each page in every literal K₈. Split h into x and y on the two pages. Glue a drawn K₉ minus xy into that pair: on either page the old part is active at only one of the split sites, so the construction is a planar vertex sum.

In any putative eight-colouring, the cut clique forces x=y. Identifying the two colours gives an eight-colouring of the old rank-nine part, contradiction. An old nine-word extends by making x,y agree and using seven other colours in the new tile.

The split destroys every existing K₈ because all met h and neither copy retains the full neighbourhood of such a clique. Any new K₈ is wholly in the tile. Both tile K₈s share the seven vertices other than x,y, and an actual common vertex with differently owned spokes among the other six can be selected as the next h. Reuse that tile any number of times. Each repeat adds eight vertices and 35 edges. The regular new hinge has degree eight before it is split; each later tile contributes at most nine incident edges to a split site and each split copy inherits at most seven of the old spokes. The initial degree-ten hub contributes at most nine before a K₉-minus-edge tile adds seven, giving the stated degree bound when a repeat precedes the cap.

## K₈-free cap

Finish with a copy of K₆ joined to C₅, cut at an edge xy between two hubs before mounting. Every K₈ in this tile contained that edge. The same eight-colour identification proof goes through because if x,y differ, the eight-word would also properly colour the missing edge, contradicting the rank-nine uncut tile. This adds ten sites and 49 edges, so after t repeats the result has order 21+8t and 99+35t edges. Each layer remains explicitly drawn. These are building blocks, not witnesses for ten.

Run python -S verify.py. The replay checks the exact adjacency surgery, all ordinary nine-words and clique claims, and both spherical rotations for each sample.
