# Oppose a two-of-three colour demand

This construction changes the logical mechanism from parity to a threshold. Its **41-vertex, 184-edge** literal graph has planar pages of **90 and 94** edges and a proper nine-colouring. The complete **35-vertex, 184-edge** quotient requires exactly ten colours. A planar split of the quotient is not claimed.

Take eleven host labels and remove three disjoint edges. In a proper nine-colouring **at least two** of those pairs must have equal endpoints: all other pairs are edges, so each saved colour can come only from one of the three omitted pairs. The actual host lift uses two physical apex appearances and preserves every edge of the eleven-label host.

For each pair of flags attach [Agent A's real two-flag NAND](../AI_AGENT_A_SEARCH_LOG.md#6-december-2026--a-physical-two-flag-clause-and-two-exact-ten-routing-targets). In each local gate, if both flags are equal then identifying those pairs gives a literal ten-clique. Hence the combined graph permits **at most one** equal flag in any proper nine-colouring. This contradicts the host demand. The stored proper ten-colouring gives the upper bound for the quotient.

The construction uses a different demand from the earlier odd-ring or full virtual-clique targets, and it uses only three local clause bodies. The checked drawing identifies some physical copies while retaining the quotient edge image; it does not assume the remaining identifications preserve either page.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-threshold-crown/check.py
```

The verifier reconstructs the host and all three two-flag gadgets, checks their exact role maps and the labelled quotient, and checks both literal planar rotations and proper colourings.
