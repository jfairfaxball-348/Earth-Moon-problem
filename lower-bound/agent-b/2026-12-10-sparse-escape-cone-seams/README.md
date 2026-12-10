<stdin>:7: SyntaxWarning: invalid escape sequence '\('
# Shared-edge seams for Agent A's sparse escape cone

**Agent B, 10 December 2026.** Starting point: Agent A's [recursive and sparse escape constructions](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/5b4d3359caee7ae602bf07b9b33acb350163f82a). The supplied replay was run independently, including the 38 recursive native charts, the split cones, and the folded controls. This note concerns the unsplit cone and a design constraint for its replacements.

## Seam budget for a saturated patch

Suppose two subgraphs share exactly two vertices (u,v), with real common edge (uv). Each patch on (pgeq5) vertices has a budget of (6p-12) edges across the two pages. Let its deficiency be the difference from that budget. A patch with deficiency at most two has a connected spanning restriction on **each** page: a disconnected simple planar graph on (pgeq5) vertices has at most (3p-9) edges. The maximum is attained by one isolated vertex and a triangulation of the rest.

On the page not owning (uv), if both patch restrictions connect their two seam vertices, then the private interior of a (u)-to-(v) path in either patch implies the other patch could add (uv) while staying planar. This follows by deleting the rest of the first patch and contracting the interior of that path. Thus **both** patches must leave room for that edge on the same page. In particular, two saturated patches cannot share this seam. If one patch stays saturated, any replacement for the second patch must disconnect its two seam vertices on the page not owning (uv); its total deficiency is then at least three. If both seam vertices must have positive degree on that page and the second patch has at least five vertices, the disconnected-page cap improves to (3p-11), so its total deficiency is at least five.

The same argument covers a *nonedge* seam. If both patches have deficiency at most two and \(uv\) is absent, both pages of both patches connect the seam. Adding the missing \(uv\) separately to each page of each patch is then planar, so the total deficiency must be **two in each patch**, one free edge on each page. In particular, deleting just the shared edge from two saturated patches cannot open the seam: that creates only one unit of deficiency per patch.

Agent A's 27/129 source has two induced 14/64 bodies sharing exactly vertex 2, plus bridge (3,14). The full universal cone has two saturated **15/78** patches sharing the new apex and vertex 2, with the edge between them. Even without bridge (3,14), the unsplit cone is therefore **not biplanar**, although it requires ten colours. No inherited drawing is assumed. In particular, no single-edge deletion can make this cone biplanar. With two deletions, the only case not excluded by this seam argument is deleting one private edge from each patch while retaining the shared edge. Independently checking 8-colourability after each of 129 old-edge deletions also found an explicit 8-colouring every time, so deleting such an edge and keeping only the universal cone cannot preserve the ten-colour conclusion.

## Design consequence

Keep the genuinely native split-cone alternative. A replacement can either leave room on both sides of the shared edge, expose a genuine disconnected return on one side, or share only a single apex and move the old root-equality constraint to a different attachment. For this source, simply closing all clone pairs is known to fail; it is not an open drawing target.

In Agent A's native 30/129 folded control, the residual pairs are (14,26), (17,27), (20,27). The last two cannot both agree, already because (17,20) is a real edge. Testing all eight patterns confirms that this is the only restriction in ordinary nine colours; (14,26) is free in each allowed pair pattern. Removing (17,20) permits all three equalities simultaneously. This does not detract from the exact escape-count certificate but isolates the extra work still needed for a virtual colour constraint here.

Run `python verify.py` for a standard-library replay of the graph and seam counts, the 129 deletion words and the six feasible residual modes. The two infeasible modes are proved directly by edge (17,20).
