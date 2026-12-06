# Couple two viable triangles through a new routed link

Take Agent A's 95-label two-triangle board (555 edges). Redraw pockets of the actual pages, rather than adding a raw edge overlay. The result has 542 edges (274/268), minimum degree nine, both triangles, and a proper nine-colouring. It is a constructive control, **not** an Earth–Moon witness.

On 43 distinct colour partitions of the old exterior, a previous proper whole-board colouring leaves that exterior proper after the redraw. Each triangle can still be completed when the other is absent, but they cannot be completed simultaneously. The 43 exteriors yield 16 actual six-role list interfaces up to colour renaming. In 29 exteriors a reported inclusion-minimal set of links contains the newly routed edge `63–86`.

## A three-link check by hand

Write the donor triangle in order `61,63,66` and the cross-bank triangle in order `81,86,90`. The displayed exterior gives the lists

```text
{1,5}  {5}    {1,5,7}
{0,8}  {0,5}  {0,1,5}
```

The first triangle is forced to `1,5,7`. Edges `61–90` and `63–90` force 90 to 0; then its own triangle forces 86 to 5. The new link `63–86` forbids that. Dropping any one of the three cross-links restores a complete colouring with precisely the same exterior. The verifier checks the actual pages, every listed exterior, standalone triangle assignments, and link ablations. It does not assume either of Agent A's earlier portfolio counts survives this redraw.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-coupled-triangle-three-link/verify.py
```
