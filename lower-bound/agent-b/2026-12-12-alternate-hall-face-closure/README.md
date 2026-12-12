# The 25-site alternate Hall targets are not biplanar

This closes **all six labelled inputs** of [PR #1031](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1031), not a larger construction family. The inputs still have their exact ten-colour certificates. Their geometry is now excluded over **every edge ownership and every rotation**, not just the sampled old face layouts. Case 3 is explicitly isomorphic to case 1; five independently replayable proofs suffice.

## Why the formula is necessary

On 25 vertices a planar sheet has at most 69 edges. With 138 total edges, both sheets have 69 and are triangulations. With 137, one has 69 and the other 68. A simple planar graph on these labels can be extended to a triangulation by adding edges; at 68 edges this needs exactly one. Deleting that edge from a triangulation of order 25 leaves a 2-connected plane graph with a single quadrilateral face and every other face triangular. Thus in either case facial boundaries are simple cycles.

The deterministic encoder uses one ownership bit per actual edge. Each selected triangle is an actual graph triangle and all its edges are assigned to its declared page. In the 137-edge case the four selected defect edges are on the 68-edge page and form a 4-cycle: their degrees are zero or two and there are exactly four edges. Each actual edge has exactly two incident selected faces, counting an incident quadrilateral once. The minimum required degrees are three on the maximal layer and two on the layer missing one edge. These are all necessary; the encoder does **not** assume every assignment describes a drawing. Unsatisfiability is enough.

Every literal K5 or K3,3 must use both colours of ownership. The encoder also applies the K8-linking condition: for an edge ab outside an actual K8 whose combined neighbours cover the K8, the opposite page must join a to b inside those ten labels. Otherwise contract ab in its own page and merge the two disconnected vertices on the opposite page; together the planar pages would draw K9. That condition is imposed by cuts separating a and b. It needs no chosen rotation.

## Replay

Run `python3 replay.py --drat-trim /path/to/drat-trim`. The Python encoder takes no third-party packages. The verifier checks the isomorphism and stored hashes, regenerates the DIMACS for each input, and checks the supplied compressed binary DRAT proofs. Every one of the five proofs independently returned VERIFIED. In particular, the two saturated cases have tiny three-lemma cores after trimming; the light cases are certified without treating a timeout or solver status as a proof.

These negative results do not change the Earth–Moon lower bound. They rule out this high-density use of alternate blocks and motivate spending real geometry on sparse modes before generating complete ten-colour targets.
