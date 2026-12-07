# Replace long switches with one real guard

The 13-label one-guard inequality replaces a 21-label long switch.
It uses ten private labels and 60 new edges after reusing its
two true frame spokes. Both the older and newer varieties are
density-neutral, so the reduction saves seven labels per switch.

* **49/279, exactly ten.** One compact switch retains both actual
  probe labels. Three one-guard inequalities cover the remaining
  gaps. The full 55-label lift has planar layers 139+140.
* **108/631, exactly ten.** Two compact switches occupy disjoint
  gaps (0,2) and (1,3) of the same physical frame. The two chambers
  are opposite six-cycle bipyramids with distinct isolates and a
  common opened guard seam. All four compact probes and their two
  common guard labels are actual frame vertices. Eight shorter
  one-guard switches cover the other gaps. The full 124-label
  proper-nine lift has planar layers 312+319.

Every full target edge has at least two common neighbours, both
targets have clique number eight, and both pass the induced Euler
screen. Their original-label full planar splits remain open.
Neither is an Earth–Moon witness.

Run `python check.py` with NetworkX. The induced Euler screen
is also included. Its small reduction is exact: a smallest
induced set exceeding (6|V|-12) has minimum degree at least
seven, since dropping a vertex of degree at most six cannot
decrease the excess. Six buckets per vertex therefore suffice to
include a forced triple from any such set. The implementation
reuses residual flows after forcing one and then two vertices.
