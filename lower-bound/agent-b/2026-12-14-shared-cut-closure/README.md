# One shared guard cannot close two non-addable reader ports

This is an all-order obstruction to the **one-shared-guard, common-inlet architecture**, not to arbitrary ten-chromatic biplanar graphs.

Let two graphs C₁, C₂ intersect in exactly the two vertices r and v (the edge rv may or may not exist). They have distinct private readers x₁ and x₂. Suppose for each i that adding rxᵢ to Cᵢ would make it nonbiplanar. Then the graph obtained by taking their union and adding x₁x₂ is **not biplanar**. For the common-guard rank-eight cones, each donor contains a K7 and is universal to its inlet and its reader, so adding rxᵢ creates a literal K9. The hypothesis applies irrespective of the size or edge slack of the cones.

## Proof

Assume there is a planar edge partition, and take the layer containing x₁x₂. Restrict this layer to each Cᵢ to obtain Pᵢ. In **no** planar embedding of Pᵢ can r and xᵢ be cofacial: otherwise add rxᵢ in that face and retain the other layer of Cᵢ. This also means that r and xᵢ are in the same connected component of Pᵢ, because different components can be drawn with any two chosen vertices on a common outer face.

There cannot be an r-to-xᵢ path in Pᵢ avoiding v. Such a path followed by the reader edge gives a path from r to xⱼ, for j≠i, whose interior avoids Pⱼ: the only shared labels are r and v. In the assumed full-layer drawing that path lies in a face of Pⱼ. This makes r and xⱼ cofacial, a contradiction. Consequently v lies in the r–xᵢ component and separates those two terminals in both P₁ and P₂.

Now use the other cone again, this time to witness the two separate openings in Pᵢ:

1. A path from r to v in Pⱼ is either the shared edge rv, in which case r and v are already cofacial in Pᵢ, or has only private interior vertices and gives an exterior r–v path for Pᵢ. Hence r and v are cofacial there.
2. The reader edge xᵢxⱼ followed by a path from xⱼ to v in Pⱼ gives an exterior xᵢ–v path for Pᵢ. The xⱼ–v path avoids r because v separates xⱼ from r. Hence xᵢ and v are cofacial in Pᵢ.

The components of Pᵢ−v containing r and xᵢ are distinct. In the subgraph on the first component plus v, choose a planar embedding with r and v on the outer face. In the subgraph on the second component plus v, choose an embedding with xᵢ and v on the outer face. These choices exist by the two exterior paths above. The subgraphs meet only in v, so their outer faces can be joined at v by placing the drawings in separate sectors. Any other components attached at v, or disconnected from it, can be drawn without separating r and xᵢ. This gives a planar embedding of Pᵢ with r and xᵢ cofacial, the final contradiction.

## Consequences for building the next target

This closes the 30/164 one-guard Ore target, the 58/330 four-block target, the 72/412 five-block target, and the 86/494 six-block target, as well as arbitrary longer versions preserving the same two-vertex intersection and non-addable inlet–reader edges. The issue is not insufficient slack. Both face openings one hoped to exploit can be combined at the cut vertex, which would permit the prohibited edge.

This supersedes the single-guard triangulation searches in [#1335](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1335) and [#1336](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1336). It also removes any dependency on conventions for triangle faces: in a three-vertex triangular plate the same labelled triple can bound both faces, which a one-variable-per-triple encoding needs to handle separately. No SAT or planarity implementation is needed for the proof above.

A genuinely different design should share **at least two old vertices in addition to the inlet**, or use a colour-copying interface whose missing inlet closure is not itself prohibited by biplanarity. With two guard vertices, disconnected sides meet along a pair rather than at one vertex: two independently accessible faces no longer imply that the reader and inlet can be made cofacial together. This leaves Agent A's 29/162 two-guard Ore target and the actual two-apex OR board outside the obstruction. The search should focus on ordering the faces at that two-vertex seam, not on enlarging the one-guard cones.
