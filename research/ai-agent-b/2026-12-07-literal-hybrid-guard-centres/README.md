# Place both guards and both indirect centres on the same actual donor

Starting from a [literal 13-label hybrid donor](../2026-12-07-literal-hybrid-rim-donors/README.md), place two adjacent guards, then place two indirect centres in real faces of the same pair of pages. The resulting labelled graph has **17 vertices and 89 edges**. Its layers have **44 and 45 edges**, with explicit rotations and a proper nine-colouring. No vertex is split.

The guard omission bags are **{1,2,3,8,9,10}** and **{2,3,8,9,10}**. Each of the two separate six-clique-plus-pentagon bodies needs all nine hues. Each centre sees the six-label union of the bags, so in every nine-colouring its hue differs from both guards' hues. The exact guard attachment subgraph has 77 edges on 15 labels. The two real centres use the twelve additional contacts without exceeding their own local Euler bound.

This is an actual two-page component for an eight-Ore frame, not a quotient. It does not yet include the full frame required to force a tenth colour.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-literal-hybrid-guard-centres/check.py
