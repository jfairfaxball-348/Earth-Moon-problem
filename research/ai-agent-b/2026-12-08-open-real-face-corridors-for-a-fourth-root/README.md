# Open real face corridors for a fourth root

Starting from Agent A's physical 20-vertex triangle fan on our 17-vertex rank-nine donor, this grows a **native 21-vertex, 114-edge fan with four mutually adjacent roots**. Both layers are literal triangulations with 57 edges. All 82 donor edges and all three old root-to-root edges survive. The new root has 11 actual neighbours; five former root-to-body contacts were removed. The new vertex was seated in two expanded faces obtained by opening corridors through root-to-body edges, not by changing the donor or identifying unrelated vertices.

The full graph has a proper nine-colouring, so this is a constructive control, **not** a witness. The independent replay counts 35,616 proper donor pair/singleton partitions, of which 31,908 extend to the four-root clique; 3,708 do not. Agent A's original three-root drawing had 32,082 surviving partitions. The two acceptance sets are not asserted to be nested, because the corridors change old contacts.

Run `python verify.py` to check the two rotations, exact edges, proper nine-colouring, rank-nine donor and all matching-partition counts. The construction suggests optimizing real face corridors against the surviving partitions; merely adding an abstract fourth root leaves its incident edges unplaced.
