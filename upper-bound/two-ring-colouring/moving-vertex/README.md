# Earth–Moon research • Moving the uncoloured vertex

Start with report.pdf. The draft gives sufficient conditions for extending eleven-colourings of two-ring exteriors. It does not prove universal eleven-colourability of biplanar graphs. It is unreviewed and makes no claim of priority. The earlier proposed minimum witness size of 95 is not used.

## What the note proves

* Pages 2–3 set up a count over a finite set of partial colourings. Each move has an inverse. The path argument bounds the number of colours that get blocked as the uncoloured vertex moves.
* Pages 4–6 give the two main sufficient tests. Theorem 1 allows arbitrary prescribed colours on a specified exterior, provided they are proper and the test passes. An explicit infinite family allows the two prescribed vertices to have unbounded degree. Theorem 2 instead permits a vertex of degree thirteen to change colour. The local assumptions in these tests are additional to the earlier boundary weight test.
* Page 7 gives two verified examples with boundary weight zero. On the second, the assignment of the high-degree vertices cannot always be preserved. They are both seven-colourable.
* Pages 8–10 give an additional degree-thirteen case, an inequality test with shared edges, and a proof that no fixed antisymmetric transfers meet that last test on the supplied 642-vertex graph. The proof only rules out those particular sufficient inequalities.

## Replaying the checks

Use Python 3.9 or later. No third-party package is required. Run in an extracted copy.

    sha256sum -c SHA256SUMS
    python3 verify.py | diff -u checks.txt -

The first command checks file integrity. The second recomputes the recorded results. The tests check finite inequalities and concrete graphs. They cannot certify the unbounded mathematical arguments, which are on paper. report.tex is the editable source for pdflatex.

* verify.py checks the path bounds on 2,947 patterns of full edges of lengths through 13, the numerical estimates in the extension and recolouring theorems, the examples, and three members of the infinite family. It tests the two directions required on edges beside an exchange. It does not enumerate general two-layer inputs.
* sphere.py reconstructs two rounds or three rounds of uniform four-way subdivision of triangular faces of the icosahedron. P is the original layer on the common labels. The stored permutation maps a common label to its label in the second copy before relabelling. For blocked.json apply the listed diagonal flips next. A row [w, i, x, y, z] flips xy to wz in layer i, starting at layer 0. The flipped quadrilaterals have pairwise disjoint vertex sets. Planarity follows from the sphere construction, relabelling and legal flips.
* example.json and blocked.json contain the full input data. The locked colouring has -1 at vertex 0. The free colouring is a proper seven-colouring of the entire graph. The checker uses the actual neighbours to compute all eleven boundary lists, exhausts all 2,048 assignments, and checks both two-move repairs edge by edge.
* moves.py checks sufficient hypotheses on these examples and explores hole moves by breadth-first search. The search includes a budget and only uses slides. An unsuccessful search has no implication for colourability. The proofs can also use a local exchange and recolouring, which the search does not attempt. The routine simple_faces uses the special property of these inputs that each edge in a separate layer has exactly two common neighbours in that layer. For other layers with separating triangles use actual embedded facial opposites instead.
* family.py constructs the family on page 6 by packing two capped triangular cylinders. share.py tests the shared-edge example and recomputes the exact negative weighted sum on page 10.
* make_blocked.py is optional search code that writes blocked.json. Run it only in a separate copy if regenerating the 642-vertex input. The saved certificate needs no random generation to verify.

## Context

This follows the previous note From a size bound to an all-order test. The 162-vertex control is the same labelled graph. The 642-vertex construction was generated for the present investigation. The initial local exchange rule is related to the project's work in upper-bound/agent-3/RAINBOW_LOCKS_AND_LOW_CAPACITY.md. The use of permuted triangular spheres builds on upper-bound/agent-4/ISOLATED_DEFECT_BARRIER.md. For a different propagation argument see upper-bound/agent-4/BATCH_CLOSURE_AND_TRIANGLE_PROPAGATION.md. The project records consulted are from Earth-Moon-problem, revision 4f4496a5ff83a75e508af5702e71c5292ea83896. No literature priority assessment has been performed.
