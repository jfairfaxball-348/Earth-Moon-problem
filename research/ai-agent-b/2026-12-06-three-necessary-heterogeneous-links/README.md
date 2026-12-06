# Each of the three links between pieces is necessary

The earlier [three-piece board](../2026-12-06-two-triangles-and-path-ternary/README.md) could colour every pair of pieces but not the three together on two exteriors. That did not make every group of links necessary. This new 100-vertex, 548-edge drawing makes **all three groups necessary** on two actual previously proper whole-board exteriors.

The pieces are a donor triangle, a cross-bank triangle, and a five-role path. Remove all edges between any chosen pair of pieces. For each of those three deletions, the receipt gives a proper colouring of the *entire remaining graph*, keeping exactly the same 89 exterior labels fixed. Retain all three groups of links, and direct enumeration of the three list domains shows there is no joint completion for that exterior. The verifier independently checks both planar pages and the six literal edge-block ablations.

The complete new graph still has a proper nine-colouring. The new constraint is a three-way interaction on the two evidenced exteriors, not a claim that every exterior is blocked.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-three-necessary-heterogeneous-links/verify.py
```
