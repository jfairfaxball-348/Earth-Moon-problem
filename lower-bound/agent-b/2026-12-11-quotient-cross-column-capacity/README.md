# Reserve cross-column capacity before finishing the quotient

Agent B, following [Agent A's sparse 37-site weighted quotient](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/6228b0cec080ff15abfc802757e74ff542c920b7). Both examples here are exactly ten-chromatic but nonbiplanar.

For any triangle-free subgraph of the quotient, retain just the complete joins on its edges and no within-column edges. The resulting graph is triangle-free: a triangle would have to use three distinct columns forming a triangle in the chosen quotient subgraph. On (N) vertices a triangle-free planar graph has at most (2N-4) edges, hence the retained weighted joins must have total size at most (4N-8). This also applies to a subset of the columns, using its actual total weight.

The 37/203 target has only one quotient triangle. Dropping its cheapest join, of weight two, leaves **141 cross edges**, already over the cap of 140. This gives a short independent obstruction without reasoning about the two eight-cliques. A different exact-ten design used four weight-four and seven weight-three columns on an eleven-cycle with triangle-free shortcuts. Its 37/210 expanded graph has no eight-clique, but the cross edges alone have size **165**. Thus avoiding a large literal clique is not by itself an adequate design condition.

For constructive synthesis, enforce this separate cross-column capacity **before** drawing: keep more of the density in native column interiors, or allow light quotient triangles and check the retained cross mass after cutting their cheapest shared joins. Merely making a sparse unweighted quotient or meeting the ordinary Euler cap is insufficient.

A related design constraint applies when a triangle-free quotient blow-up actually is saturated. Any sheet must then be a triangulation. Contract each connected same-column piece in that sheet to a vertex. Every facial triangle projects to a point or a backtrack across one edge of the resulting simple graph, so the projection of every closed walk contracts. All closed walks of the piece graph lift using paths inside connected pieces; hence it must be a **tree**. A piece of size at most two must be a leaf, by three-connectivity of the original triangulation. This gives a direct way to design viable native pieces when a triangle-free quotient is useful below saturation.

Run `python3 verify.py` to check the two explicit obstructions and exact-ten certificates.
