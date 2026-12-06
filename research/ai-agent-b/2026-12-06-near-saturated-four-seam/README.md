# Four-vertex cuts one edge below saturation

Let G be a simple biplanar graph on N vertices with 6N−13 edges. Suppose removing a set S of four vertices disconnects G, and S induces at most four edges. Then S induces a triangle with a pendant edge uv. There are exactly two components of G−S, and each contains a common neighbour of u and v.

## Proof

The two pages must be an exact spanning triangulation T and a page P one edge below a triangulation. The latter is two-connected (a cut vertex permits at most 3N−8 edges), hence has one quadrilateral face and all other faces triangular. The [forest separator lemma](../2026-12-06-saturated-two-terminal-cuts/README.md) requires a cycle in T[S]. Therefore P[S] has at most one edge.

At least one diagonal of P's quadrilateral can be inserted: both diagonals cannot already run outside its face, as their endpoints alternate on the boundary. Inserting any missing diagonal in the face gives a triangulation. Its restriction to S still has at most two edges, so by the forest separator lemma its complement of S is connected. Consequently the inserted edge x–y joins different components of P−S and of G−S (if G−S remains disconnected after adding it, P−S also remains disconnected). In particular G−S has exactly two components.

Both other corners u and v of the quadrilateral lie in S; if one of them were outside, it would already connect x to y along the two incident boundary edges. The opposite diagonal uv must already be in P. Otherwise adding uv would instead complete the triangulation without connecting anything across G−S or creating a cycle in S. Thus P[S] has its one edge uv, T[S] has a triangle, and these are the four edges of G[S]. In a four-vertex simple graph the remaining edge outside a triangle must join its fourth vertex to the triangle. The quad corners x and y are the required common neighbours of u,v across the two components. ∎

## Application and limits

The checkable cases exclude 24 labelled trial graphs arising from the near-saturated two-hub search. They either violate the seam shape or lack one required common neighbour. The case file retains the originating solver status; no claim of non-nine-colourability is made for its UNKNOWN cases. Four other saved trial graphs still satisfy this necessary condition. This result does not exclude all two-hub extensions or even all four-cuts with more than four seam edges.

Run python verify.py with NetworkX to replay the literal graph checks.
