# A strict weak-page bound for stock shared-centre relay fans

Agent B. This strengthens the private-surface result in
[the common-centre relay checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1138),
under exactly the same scope: disjoint-private (K_3ee C_5) pair
relays with a common input edge, at most one local comparison per arm,
and inter-arm comparisons only between output endpoints.

**Strict bound.** An internally participating collection of (k)
arms has at most (3k-1) local-plus-inter-arm comparisons.
The same bound holds for any nonempty subset of arms (discard
nonparticipating arms first, which contribute at most one local
comparison each). This does not apply to a different bank or to
relays with genuine additional shared vertices.

The preceding surface lemma puts all inter-arm edges opposite the
input edge. On this weak page, each participating 57-edge arm
contributes 27 edges and each participating 58-edge arm contributes
28. If local-plus-inter-arm comparisons total (3k), the weak
page is at the Euler cap and is a spanning triangulation.

Now delete every private-bank vertex from that weak triangulation.
Retain both centre vertices and all output vertices, with their
induced embedded terminal skeleton. Each inter-arm edge previously
had two triangular faces, and neither triangle can contain a bank
vertex: the private vertices are adjacent only to labels in their
own arm. Each of those actual triangular faces survives in the
terminal skeleton. Consider a connected component of that skeleton
containing an inter-arm edge.

The non-inter-arm edges of the terminal skeleton form a forest.
They consist only of output pair edges and at most one
centre-to-output edge per arm. The input edge is on the other page.
A face boundary wholly within that forest would traverse all its
edges in both directions, so those edges would be bridges in the
component. Contracting bridges preserves the face count and cannot
leave an empty face boundary in a connected graph that has a cycle.
The component here does have a cycle, because the inter-arm edge
lies in a triangle. Therefore every face of this component has an
inter-arm boundary edge, and is one of the actual empty triangles
of the full weak-page triangulation. There is no face in which to
place any private-bank vertex. This contradiction proves strictness.

## Colour calibration

The six-arm test in this packet gives a useful counterexample
to making only the non-strict comparison count. It has 62 vertices,
355 edges, and exactly ten colours, using eighteen comparisons in
the leaf mesh and no local comparison. Every output pair must meet
the two central hues in a nine-colouring, but its labelled two-hue
transversal has no solution. The checker enumerates all choices and
checks a proper ten-colouring. The test meets the original (3k)
bound at equality, and the strict bound excludes it, independently
of any placement or timeout.

The positive brief is therefore a leaf mesh with deliberate holes
for the banks, rather than a weak-page triangulation whose
inter-arm triangles seal its terminal faces.
