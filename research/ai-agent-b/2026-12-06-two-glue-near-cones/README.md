# Two distinct glue vertices obstruct nearly saturated pieces

**Theorem.** Let three subgraphs P₁, P₂ and P₃ have at least four vertices each, all containing a common vertex u. The first and second intersect in exactly {u,a} and both contain ua. The second and third intersect in exactly {u,b} and both contain ub, with a≠b. The first and third meet only at u. If every piece Pᵢ has precisely 6|V(Pᵢ)|−13 edges, their union is not biplanar.

**Proof.** In any biplanar split of the union, each piece restricts to one triangulated page and one page with planar edge deficit one. The latter page is 2-connected and has exactly one quadrilateral face, all other faces being triangles. (A disconnected graph with t≥4 vertices has at most 3t−9 edges, and splitting at a cut vertex gives a bound at most 3t−8. Euler and facial incidence then give the unique quadrilateral.)

Consider the page not containing ua. Inside P₁ and P₂ its two restrictions are connected. Each supplies an a–u path whose interior is outside the other piece. A planar embedding would therefore make a,u cofacial in both restrictions. As ua is absent on this page, neither restriction is a triangulation. Both have deficit one, and a,u are opposite on the unique quadrilateral face of the restriction to P₂.

Repeat with ub and P₂,P₃. The page not containing ub also has deficit one on P₂, so it is the same page as before. The same unique quadrilateral would have b opposite u, impossible because a≠b. ∎

## Implication for balanced Hajós joins

Take four simple old root graphs B₁,B₂,B₃,B₄ with |E(Bᵢ)|=5|V(Bᵢ)|−6, each on at least three vertices. Form a Hajós join of B₁,B₂ and another of B₃,B₄. Now Hajós-join those two composites, using their *generated cross edges* as the two removed edges. The final old graph need not be dense enough for the dense-Hajós projection theorem. Nevertheless, adding a universal apex to it is impossible for biplanarity, with no old edge transfer limit.

To see this, name the old merge vertex of the first join a and of the second join c. Each generated cross edge has one endpoint on each of its two old roots; none equals its own merge vertex. In the outer join, choose either endpoint of each cross edge for identification. Rename the roots within each pair so the identified endpoints lie in B₂,B₃, and write b for their identified vertex. Delete the new outer cross edge, which can only make a planar partition easier. The resulting graph with its apex contains the three pieces coming from B₁, B₂, B₃, each with its first-level removed edge absent. They meet along a and b as in the theorem. Each piece has m−1+n=6(n+1)−13 edges on n+1 vertices, because it consists of one edge-deleted root and all its apex spokes. The theorem rules it out.

All endpoint orientations and all choices of such dense original roots are covered. The proof does **not** cover a balanced outer join deleting some other edge, or an extension that is not a universal cone.
