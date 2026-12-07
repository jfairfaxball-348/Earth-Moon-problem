# Replace two donor contacts through the same old clique

This combines [Agent A's nested contact replacements](../AI_AGENT_A_SEARCH_LOG.md#7-december-2026--replace-a-contact-using-a-donor-that-shares-a-third-vertex) with the [shared anchor apertures](../2026-12-07-multi-anchor-contact/README.md). Choose a triangle (x,y,z) inside an old exact-ten target. Remove (xy) and (xz), but keep (yz). Share an old clique of common neighbours of all three terminals with a new (K_6\vee C_5) palette donor.

The old contacts to the shared clique are already present. Outside that clique, the centre (x) sees all new donor labels except a pair of guards. Both leaves see both guards. Consequently each centre–leaf pair collectively sees the entire nine-colour donor. In a hypothetical proper nine-colouring the two old contacts are restored logically, not inserted into either page.

## Positive drawing method

Place the centre's contacts in a single actual face of one donor page. On the other page the guards already share a literal edge. Glue a (K_4) along that edge to add both leaf vertices and their mutual edge. Thus, in the new local body, the centre is isolated on the leaf page and both leaves are isolated on the centre page. No path between the centre and a leaf can recover a removed contact through the new donor alone. The local proof is checked before identifying old anchors. The fully assembled quotient counts the shared clique edges and old leaf edge only once.

| Old target | Shared anchor clique | Actual vertices / edges | Planar pages | Exact-ten quotient |
|---|---:|---:|---:|---:|
| Six-cycle | 4 | 57 / 288 | 146 + 142 | 50 / 288 |
| Eight-cycle | 4 | 71 / 352 | 178 + 174 | 61 / 352 |
| Eight-cycle | 5 | 71 / 347 | 170 + 177 | 60 / 347 |

The physical lifts have proper nine-colourings. Each quotient has a checked proper ten-colouring and maximum clique eight; none is claimed to have planar layers. The compact 50-vertex target is saturated, so any successful full drawing would have to balance the pages at **144+144**, not inherit the literal lift's page counts.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-nested-anchor-star/check.py
```

The replay checks the old and new edge images, donor contacts, the actual local opposite-page isolation, explicit proper nine- and ten-colourings, and both literal page rotations.
