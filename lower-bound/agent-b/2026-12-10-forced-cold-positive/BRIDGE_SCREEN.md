# Why two ordinary 13-site rank-seven Ore authorities cannot close the shared-edge bridge

Let F1,F2 be disjoint rank-seven graphs on 13 sites with 41 edges and a K6. In each carrier add actual vertices a,b,p_i, adjacent to every private site of F_i, and actual edges a--b and a--p_i, not b--p_i. Identify the actual a,b across the carriers and add p_1--p_2. Its ordinary chromatic number is exactly ten: in nine colours a and b take the two hues outside each rank-seven authority, so both p_i must take b's hue. A ten-word gives the private bodies the same seven colours, a,b different extra colours, and one probe the tenth.

There is a rigorous geometric obstruction to precisely this architecture, independent of inherited layer ownership. The shared-edge strategy is better used with a different rank or an additional physical support.

Assume a two-layer drawing and call the layer containing p_1--p_2 the bridge layer. In each 16-site carrier H_i, b and p_i must lie in different components in the bridge layer after deleting a. Otherwise contract the other carrier's exclusive b-to-probe path and the bridge into an extra edge b--p_i. This gives two planar layers on H_i plus its missing edge, which contains K9 (a,b,p_i and a K6 in F_i).

A planar graph on 16 sites whose removal of a separates two vertices has at most 40 edges. The bound is by summing the planar bounds on components joined at a; equality needs a single bridge from a to a singleton, and a triangulation on all other 15 vertices. Each H_i has 82 edges, so its bridge restriction must have exactly 40, and its other sheet is a 42-edge triangulation.

If a--b belongs to the bridge layer, the two triangulations on the other layer share nonadjacent a,b. An exclusive a-to-b path in either triangulation would add the missing edge to the other by contraction, impossible by Euler. Thus a--b belongs to the other layer. In the bridge layer the singleton branch of either H_i must now be p_i: b cannot be a singleton branch attached to a since their edge is elsewhere. Removing p_i leaves a triangulation on 15 sites, and again two such triangulations overlap only at nonadjacent a,b in the same layer, an impossibility by the same path contraction.

This is not a barrier to the rank-eight proposal, where one shared site is inside the authority, or to overlaps with three or more actual sites.
