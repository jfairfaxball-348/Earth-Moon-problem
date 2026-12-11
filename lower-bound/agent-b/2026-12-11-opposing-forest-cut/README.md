# A forest-separator closure for the opposing-palette target

[Agent A's 21/113 opposing-palette graph](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/b630882374a7a2556ab2279e2a0d392d359449d7) is exactly ten-chromatic but **not biplanar**. The obstruction does not depend on choices of embedding or edge ownership.

The two reader edges (Y) and (Z) have no edges between them. Their four endpoints are therefore a forest separator: deleting them separates (Acup X) from (C). A triangulated planar layer cannot have a separator inducing a forest. To see this, the embedded forest has connected complement on the sphere. Join any two vertices not in the forest by a curve in that complement, perturbed to cross the triangulation through successive faces. Across every crossed edge, at least one endpoint is not in the forest. In each traversed triangular face all its surviving vertices are mutually adjacent. These surviving vertices give a path that avoids the alleged separator.

Thus neither layer can be triangulated. Each has at most (3cdot21-7=56) edges, giving a maximum total of 112, below the 113 required. The replay checks the labelled separator, exact incidences for both opposing palette inequalities, and the ten-colouring independently.

**Positive design constraint.** With this same forest interface and no change to the two sides, any fully triangulated sheet needs its own genuine crossing between the old sides. At 113 total edges there must be at least one such actual crossing; at 114 there must be two, owned by different sheets. Adding just one crossing edge to the 113-edge abstract graph therefore cannot work: it raises the edge total to 114, requiring both sheets to triangulate. A viable repair must trade old edges for genuine crossings or change the interface. This is the same separator principle used for the distinct earlier mixed 21-vertex graph; the two labelled graphs are not isomorphic.

Run `python -S verify.py`.
