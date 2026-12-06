# Saturated universal-apex tests on 21-vertex roots

Each listed old graph (B) has 21 vertices and 99 edges. A universal new apex would yield a graph on 22 vertices and 120 edges, exactly the sum of two planar Euler caps. Thus both pages of any legal split would have to be triangulations.

The archive gives three finite conclusions:

- On seven of the named roots, a universal apex is impossible **under any page reassignment**. Each root has a literal edge with no common old neighbour. The edge has only one triangle after adding the apex, whereas a physical page triangulation would need two distinct incident triangular faces.
- On two other roots, any split of the universal-apex graph, **if it exists**, requires at least twelve of the 99 old edges to change pages from the supplied base assignments. Ordinary SAT refutations exclude all assignments with at most eleven old transfers. No conclusion about unrestricted reassignment of these two roots is claimed here.
- On the two bounded roots, all 301 legal old page assignments reached by zero, one or two transfers have an explicit cut in one old page. This gives a short independent explanation of the first few levels: deleting the apex from a triangulation must leave a biconnected graph.

The listed singleton palettes have the new interpretation that **only** a universal apex can obstruct nine-colouring if one vertex is added with the old graph induced. If the new vertex misses an old vertex (b), use the recorded old palette with (b) alone in the ninth colour and assign that same spare colour to the new vertex.

## Why the finite formulas suffice

We assign each original edge and each apex spoke to one page, enforcing the two page edge caps and the transfer bound. For every triangle and page there is a face variable. Selecting a face requires its three edges on that page. A page edge must have exactly two incident selected faces. Additional clauses enforce minimum degree three in each page. These are necessary for a saturated planar page. Unsatisfiability of this static formula already rules out the bounded split; no assumed rotation system or unproved planar heuristic is used.

For the small-transfer articulation check, the neighbours of each vertex of a simple triangulation occur on a cycle. A path can be rerouted around a removed vertex along that cycle, and around a second removed vertex using the same cycle with one vertex deleted. Thus a triangulation on at least four vertices is 3-connected, and deleting the apex leaves 2-connectivity.

**Replay:** Run **python verify.py** with NetworkX and Python-SAT. It checks the singleton palettes, thin old-edge witnesses, all 301 page choices and cut witnesses, and the two bounded placement formulas. **python verify.py --checker /path/to/drat-trim** additionally checks or regenerates the original-style external RUP/DRAT proofs. The evidence contains exact hashes of the independently accepted traces if their bytes are omitted.
