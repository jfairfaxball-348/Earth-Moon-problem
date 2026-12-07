# Draw the copy seam before folding it

[Agent A's 139-vertex paired-port relay](../AI_AGENT_A_SEARCH_LOG.md#7-december-2026--guard-bridges-for-different-host-pairs) now has a **138-vertex, 675-edge** literal drawing with pages of **340 and 335 edges**. The drawing still admits nine colours. Its unchanged **120-vertex, 675-edge** quotient is exact ten and has clique number eight; it has no certified two-page split.

The same graph was first redrawn by moving **five actual edges** between pages. A temporary edge between copies **(1,23)** then fits on both pages. Contracting that single labelled edge separately in the two planar drawings gives the smaller physical graph. The contracted edge is not an extra graph edge. The record includes both pages before and after, the five reassignments, and the full quotient map. This is a real identification, not a reduced count of labels in an abstract graph.

The quotient's proof is unchanged: each omitted pair of the five host centres has two palette donors with concealed guards that must carry their common hue if that pair agrees. The paired guard edge forbids it. The ten host labels must therefore differ in a proper nine-colouring. The supplied proper ten-colouring recovers the upper bound; the smaller literal drawing has its own full nine-colouring.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-paired-relay-seam/check.py
```

The checker independently reconstructs all ten guard covers, checks the original and reduced rotations, and repeats the exact contraction of the two drawn seam copies.
