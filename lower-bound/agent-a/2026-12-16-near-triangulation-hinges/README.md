# Two-vertex cuts in near-triangulated pages

A reusable ownership-clause screen for the 24/126 rung of [the open 47/261 target](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476). No additional cut orbit is closed by this packet.

**Two-separator budget.** Let a simple 2-connected planar graph with n vertices and m edges have k≥2 components after deleting a and b. Put d=3n−6−m. If ab is an edge then d≥k−1; otherwise d≥k.

For each component C the shore C∪{a,b} has at least three vertices. If ab is present, summing the shore Euler bounds counts ab k times, so subtract k−1. If ab is absent, each other component has a path between a and b with interior outside this shore: 2-connectivity forces each component to contact both. Keep just this path outside the shore and contract it down to edge ab. This is a planar minor and shows that the shore can be augmented by ab while still planar. The shore therefore has at most 3|C| edges minus one. Summing gives the second bound.

**Near-triangulation corollary.** On n≥5 vertices with at least 3n−7 edges, a planar graph is 2-connected: an isolate, disconnected partition or cut vertex gives at most 3n−8 edges by summing the planar bounds on the parts (a one-edge part at a cut vertex contributes at most one). If it has a two-vertex cut, its endpoints are adjacent, there are precisely two shores and each shore attains its planar Euler cap. In particular this cut is unique: each shore is a maximal planar graph, so it remains connected on deleting two vertices (a triangular shore can leave just one vertex), and deleting any other pair leaves one of the common endpoints to connect the shores.

**Static ownership clauses.** On such a page, select an intended private shore X and proposed separating pair {a,b}. If there is an owned edge from X to the rest outside X∪{a,b}, the implication is void. Otherwise the shore must contain ab and at least 3|X|−1 further edges. The included generator emits these implications using signed edge-ownership literals. If the allowed input graph can't supply ab or the necessary shore capacity, the clause just requires some cross edge. Selection and size limits make the screen incomplete, not unsound. The clauses require a guaranteed near-triangulation budget; do not use them on a page with arbitrary Euler slack.

On the seven cap-61 cut orbits of the [24/126 rung](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1486), the dense uncut page has 65 or 66 edges and the large cut shore is at most one edge below its Euler cap. Therefore the clauses are valid on those two pieces, separately; small cut shores are not assumed near-triangular. An exploratory local batch with broad clause limits hit scratch-resource limits without any new verified verdict. Prefer short boundaries and small shores for a follow-up pass.

Replay the planted-separator and open-boundary smoke controls with `python hinges.py`.
