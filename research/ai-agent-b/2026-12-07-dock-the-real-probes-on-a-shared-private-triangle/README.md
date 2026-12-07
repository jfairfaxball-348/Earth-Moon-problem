# Dock the actual probes after joining two bodies

In the compact chart, some **existing** probe edges can be placed on one sheet while their endpoints remain cofacial on the other sheet. This gives a real edge and an optional temporary marker, not a second actual edge. The two archived examples use actual probe neighbours 1 and 8.

Use these local placements to attach the two bodies at one actual private vertex, then dock both real probes through a marked frame seam. In a rank-eight exact **33/184** all its edges are drawn on 37 vertices (89+95). In a rank-seven exact **44/250**, all edges are drawn on 50 vertices (123+127), with all three original probes. In each, the shared private position and the two original probes of its two donors are *one literal triangle on one sheet*. This improves the previous shared-body result where a probe remained duplicated. The checked larger drawings still admit nine colours, and neither original split has been verified.

Separately, mount the two compact two-hole donors on the new right bank formed by joining a four-clique to the pair of linked diamonds. This gives exact **35/191** and **35/192**, with full proper-nine 39-vertex drawings (96+95 and 98+94). This is a different eight-colour right bank, not the old pentagon under relabelling; the diamond tip equalities prove its chromatic contribution. Both probes are actual. Four reserves remain copied.

`python check.py` replays each colour argument and all the geometry with NetworkX.
