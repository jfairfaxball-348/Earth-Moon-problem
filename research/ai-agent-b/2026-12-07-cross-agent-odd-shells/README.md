# Put Agent A’s overlapping choices on a two-spare odd ring

[Agent A's overlapping shells](../AI_AGENT_A_SEARCH_LOG.md) give several ways to repeat a hue among ten labels. Each omitted pair must be a candidate; any proper nine-colouring repeats on at least one. The three omissions can be a four-vertex path; closing that path into an omitted four-cycle gives a fourth choice while a two-vertex cover still sees every omitted pair.

Instead of two competing shells and one spare hue, give every shell a common seven-colour regulator. Each of its regulator vertices uses a two-label cover of that shell's omissions as its neighbour set. A repeated hue is therefore outside the regulator palette. Choose a cover in every shell and join its two vertices to both cover vertices of the next shell. For **any** selected repeated pair, some endpoint is on that cover, so the four real edges guarantee different spare hues at neighbouring shells. An odd ring cannot use two. The independent proper ten-colour words certify exactness.

| Omissions in each shell | Literal drawing | Exact-ten target |
|---|---:|---:|
| Three-edge path | 44 labels, 201 edges | 37 labels, 201 edges |
| Four-cycle | 43 labels, 198 edges | 37 labels, 198 edges |

The planar construction draws the regulator, the port contacts and the cross-shell links first. The ten-label shell pieces are then glued at their actual ports where both pages allow it. The actual drawings still take nine colours. The new targets are not certified biplanar.

The four-cycle version has 41 shell edges, 14 regulator contacts and four outgoing conflicts per ten added labels, so the raw edge budget does not impose a maximum odd ring length. Run `python check.py` with NetworkX installed to replay the exact palette argument, every literal layer, and both colourings.
