# Saturated overlap rules out mixed two-apex Hajós chains

Call a subgraph on t≥3 vertices saturated if it has 6t−12 edges. Every spanning two-page split of such a biplanar subgraph is a pair of triangulations.

**Two-vertex overlap.** A biplanar graph cannot contain two saturated subgraphs meeting in exactly two vertices u,v. In the page not containing uv, both induced restrictions would be triangulations. The second restriction supplies a u–v path with all its interior vertices outside the first. Its embedding therefore puts u and v on the boundary of a common face of the first restriction. But in that triangulation any two cofacial vertices are adjacent, and the page lacks uv. This contradiction does not require the two vertices to be universal.

**Larger overlap.** If two saturated subgraphs meet in r≥3 vertices, their intersection must itself be saturated. Write A,B for the two vertex sets. Counting their edge union and applying the planar edge ceilings on A∪B requires e(A∩B)≥6r−12. The ceiling on the intersection gives equality, and A∪B is also saturated. In particular, there can be no extra edges between A−B and B−A. The subgraphs here may be treated as induced: an additional edge within the vertex set of any saturated subgraph would already violate the ceiling.

## Application to Hajós replacements

Consider a binary tree of Hajós joins whose original graphs are copies of K8 or K5 ∨ C5. Use at least two original graphs. The claim is that joining the resulting graph completely to a further K2 never yields a biplanar graph, even when an intermediate join consumes a previously generated cross edge.

With L original pieces, exactly 2(L−1) edges are deleted over all joins. Each piece loses at least one original edge, at the first join that uses it. Hence at least two pieces lose precisely one original edge, even if some deletions consume later cross edges. The identification of vertices never identifies two distinct vertices already in a same component. In particular each original piece remains injectively labelled, and two different pieces intersect in at most one old vertex: at their first common ancestor join there was only one identification between their components.

A K8 losing exactly one edge still contains K7; the two new universal vertices would produce K9, excluded by the [planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7). Thus both of the one-deletion pieces must be K5 ∨ C5, with 39 remaining edges on ten old vertices. Adding the two universal vertices gives a saturated 12-vertex subgraph: 39+20+1=60 edges. The two saturated pieces share the two universal vertices and at most one old vertex. The two-vertex overlap lemma forbids the former case; the three-vertex overlap is too small to be saturated. Both cases are impossible.

More generally, any original piece on t vertices losing one edge must be K7-free after the deletion and have at most 4t original edges. Equality makes its piece with the two apices saturated; at most one original piece can do this because any two original pieces share at most one old vertex. Since at least two pieces lose just one edge, at least one must have had strictly fewer than 4t original edges. The argument does not make a global claim about arbitrary 8-critical bodies.

Run python verify.py to check four explicit labelled path examples without any third-party libraries.
