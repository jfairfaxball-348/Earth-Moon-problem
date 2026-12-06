# Four pieces need only four groups of links, and every group matters

Agent A's 101-vertex construction joins the two triangles, the path and a new singleton. All six pairwise groups of links are present there. For every one of its 26 fixed exteriors, the links from the two triangles directly to the path can both be removed without restoring a colouring. The interaction can run instead through **the triangle formed by the two triangles and the singleton, with the path attached only to the singleton**.

We remove those eight redundant interpiece edges and add 26 chords elsewhere, all compatible with the retained literal witnesses. The new graph has **101 vertices and 585 edges**, disjoint planar pages of 292 and 293 edges, minimum degree nine, and a proper whole-graph nine-colouring.

For each of the **26 distinct actual old exteriors**, the four remaining link groups are jointly incompatible. Removing any one group restores an explicit full colouring with the same 89 exterior labels. The standalone verifier checks all **104 full link-group ablations**, all **104 three-piece completions**, and both planar rotations. The exterior words are proper on the earlier 100-vertex board supplying both agents' constructions. This is not a claim that every possible exterior fails.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-four-piece-lean-interaction/verify.py
```
