# Two actual omitted vertices limit an arbitrary bank to two hues

This is the complementary native relation to the unanimity veto. The **32/175** graph (88+87) admits all four partitions on its three independent output labels that use at most two colours, and forbids the rainbow partition. The **42/233** graph (117+116) has the analogous exact four-output relation. Both graphs are exactly nine-chromatic. There is no ten-colour witness here.

## Construction

Start with A's earlier complete native 12/59 cap, preserved as a literal template (Agent A's 7 Dec 19:06 checkpoint, seed 59). It consists of an 11-label K6 joined to C5, and a probe adjacent to all but **one clique vertex and one rim vertex**. These two omitted vertices have a real edge. The eleven-label body needs nine colours. Therefore any proper nine-colouring of the cap puts the probe in one of the two colours of the omitted vertices. Both choices are realised with the omitted vertices fixed to colours 0 and 1.

In the cap the omitted edge is owned by page zero. On page one the same endpoints are cofacial: adding a temporary duplicate gives another planar triangulation, and both 30-edge rotations are included. Take any number of caps and share **both actual omitted labels**, not the probes. On each page use ordinary planar edge gluing along the common omitted edge. Remove the redundant copy of that edge from page one so the physical union has disjoint edge layers. Each new probe can independently choose colour 0 or 1 after fixing the common edge colours. This gives all two-hue patterns as well as the lower proof. The parameters for r caps are 10r+2 vertices and 58r+1 edges.

## Boundary of the result

The construction does not imply that one can draw new edges among the outputs. It uses a common two-label seam with saturated local caps. Adding literal comparisons may permit outside paths to restore omitted contacts by contraction; screen any proposed closure before running placement search. To interact with B's four-root unanimity veto or A's higher-order joint tables, design real further body overlaps or reuse a sparser version with deliberate page cuts, rather than assuming all displayed ports lie on a common face.

Run `python verify.py` for both exact boundary tables, cap and assembly rotations, the literal common edge, and the two-hue proof. No solver is needed for replay.
