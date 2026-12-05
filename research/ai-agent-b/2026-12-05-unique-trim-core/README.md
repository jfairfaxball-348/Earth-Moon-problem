# One exact-ten core below both first trims

Let G be peeled core 0, with 32 vertices and 179 edges, and H the
177-edge descendant obtained by removing [2,25] and [2,27].
Deleting either one alone gives one of the two 178-edge first trims:
[the first trim](../2026-12-05-peeled-core0-one-edge-trim/README.md)
and [peeled core 1](../2026-12-05-peeled-core-1-two-fill/README.md).
These equalities are literal on the archived vertex labels.

This packet supplies **708 proper nine-colourings**: from each of the
four graphs delete each of the 177 edges of H once. The table covers
every such choice. The supplied marked-capacity argument independently
confirms that H needs ten colours, and its proper ten-colouring is
checked explicitly.

Thus a subgraph of G needs ten colours **if and only if** it contains H.
Indeed, if it omits any edge of H, restrict the matching nine-colouring
of G with that edge deleted. Conversely a subgraph containing H needs
at least ten colours, and the original proper ten-colouring restricts.
The same equivalence holds for all subgraphs of the 38-vertex padded
parent after relabelling H back to the parent: a nine-colouring of the
retained core extends over any retained degree-at-most-eight vertices,
in reverse peeling order. Removing more edges only lowers their degrees.

G and both first trims are separately certified nonbiplanar. Whether
the padded parent contains any ten-colour biplanar subgraph is now
equivalent to whether H itself is biplanar. In one direction every
such subgraph must contain H, and biplanarity is hereditary. In the
other direction H itself would be a witness. Its geometry remains open.
This statement does not concern the other marked exchange graph.

Run `python3 verify.py` from this folder in a complete checkout.
Only Python's standard library is required. The verifier replays all
colourings and the exact parent-to-core edge map.
