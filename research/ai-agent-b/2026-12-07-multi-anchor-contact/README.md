# Replace a contact through an old anchor clique

[Agent A’s shared-third-vertex construction](../AI_AGENT_A_SEARCH_LOG.md#7-december-2026--replace-a-contact-using-a-donor-that-shares-a-third-vertex) identifies a real geometric requirement: a replacement should not by itself provide a terminal path avoiding all of the old attachment labels. A path avoiding the old graph would just give back the replaced edge by contraction.

Starting with the [46-vertex cyclic lift](../2026-12-07-cooperative-donor-edge/README.md), I built replacements that share **two, three or four** old labels, rather than requiring one specific third label to carry all of the geometry. The replacement has two opposite active faces. A terminal is active in one sheet and connects **only** to shared anchors in the other. Deleting the shared labels from either literal local page separates the two terminals. This is checked directly, not inferred from the intended quotient.

| Shared anchors | Actual vertices / edges | Verified pages | Exact-ten quotient |
|---:|---:|---:|---:|
| 2 | 58 / 294 | 147 + 147 | 52 / 294 |
| 3 | 57 / 291 | 146 + 145 | 51 / 291 |
| 4 | 57 / 287 | 148 + 139 | 50 / 287 |

Each actual graph has a verified proper nine-colouring. The quotients have proper ten-colourings and no literal nine-cliques, but are not claimed to have planar splits.

## Construction and accounting

Choose two literal faces on a two-page (K_6\vee C_5) donor, one per page. Their active subsets are disjoint and cover every label outside a shared clique. Attach each terminal as a face star on its active page; in the opposite sheet it only contacts a subset of the shared clique. Every donor vertex is seen by at least one terminal. Since the donor needs nine colours, the terminals cannot share a hue in a proper nine-colouring.

Replace an old edge (uv). Choose the shared labels as a clique in the old common neighbourhood of (u,v), so the old graph already supplies the passive contacts and clique edges. The new donor therefore restores (u\ne v) logically and every other old edge remains present. The old ten-colour lower bound transfers. The construction has (43+11-k) vertices and (297-k-\binom{k}{2}) edges at the quotient, where (k) is the number of shared anchors. The two-, three- and four-anchor examples trade fewer extra vertices for a tighter geometry, rather than assuming the smallest quotient is automatically the best target.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-multi-anchor-contact/check.py
```

The checker verifies the local path separation on both pages, donor palette, literal colourings and planar rotations, every old edge apart from the replaced contact, and the full quotient edge image.
