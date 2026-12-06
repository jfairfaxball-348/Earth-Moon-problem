# Triangle-free page growth on the unexposed left terminal piece

Keep the induced 19-label, 95-edge side of the cut at 7 and 8. Allow arbitrary assignments of the old edges to two planar pages and arbitrary planar embeddings, without exposing the terminals. If the subgraph on the new labels is triangle-free **on each page**, then any failure of a different-terminal nine-colouring reduces to at most **eight new labels**. If both old page restrictions are connected, **there is no failure at any size**, by the [six-label terminal theorem](../2026-12-06-six-label-unexposed-left/README.md). Combined new triangles split across the pages are allowed. The seven- and eight-label residual cases with disconnected old pages are not closed here.

## Component-corrected face budget

Peel new vertices of full degree at most eight. Let r be the number of remaining new labels, t the edges between them, and s the old two-page Euler slack. If all remaining new degrees are at least nine, the combined final Euler deficit is at most s−3r+t.

On page j, write d_j for the old component count minus one, c_j for the component count of the new-induced page subgraph including its isolated labels, and b_j for its cycle rank. Let h be the number of nontriangular old faces across the two pages; facial lengths count all boundary darts. Each connected new component is contained in a single old face, so the untouched old faces contribute at least h−c_1−c_2 units of deficit.

For disconnected old pages, trim each old face slightly along a regular neighbourhood of the old graph, small enough to avoid the new-induced subgraph. Each trimmed face is a sphere with one or more disks removed. Across the faces of page j the sum of the boundary counts minus one is d_j: the regular neighbourhood of the old graph has 2C−n+m boundary circles, and the old drawing has 1+C−n+m faces, where C is its component count. In each trimmed face choose one boundary circle as the outside. The others bound holes. In the resulting disk chart, ignoring the holes, the new graph has a number of bounded faces equal to its cycle rank in that chart. Each hole belongs to at most one such bounded face, so at least b_j−d_j new-only bounded faces contain no old hole. New-to-old edges cannot enter and leave any of these faces without meeting its boundary. They therefore remain faces after adding the old contacts. Each contributes at least one deficit unit, since the new-induced page graph is triangle-free.

These are distinct from the unoccupied old faces. The Euler identity applies also to disconnected planar graphs: their deficit is the sum of face excesses over three plus three times (the component count minus one). Every face here has length at least three; the dense old pages contain cycles, while isolated vertices and trees do not themselves separate faces. Therefore

    s−3r+t ≥ h−c_1−c_2+b_1+b_2−d_1−d_2.

Substitution of c_1+c_2=2r−t+b_1+b_2 yields r≤s−h+d_1+d_2.

For the left piece, s=7. Each original page has at least 44 edges because the other has at most 51. A 19-label simple planar page with d excess components has at most 51−3d edges: for fixed component count the maximum has all but one component isolated. Thus d_1+d_2≤2. There is at least one nontriangular old face, because otherwise the slack would be 3(d_1+d_2), not seven. The bound gives at most eight remaining labels, or at most six when d_1+d_2=0. The six-label theorem then supplies the different-terminal palette and the peeled vertices restore in reverse order.

    python check.py ../2026-12-06-six-label-unexposed-left/evidence.json ../2026-12-06-all-drawing-single-stars38/full.json.gz
