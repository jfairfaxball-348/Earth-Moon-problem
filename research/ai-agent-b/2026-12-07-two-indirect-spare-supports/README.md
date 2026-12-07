# Give every spare-filter shell two indirect regulator contacts

The [single-centre spare filters](../2026-12-07-single-centre-spare-filters/README.md) can hang an entire donor from just the centre and one regulator. To open a different set of routing options, keep **at least two regulators indirect at every centre**. Each indirect regulator sees all the donor labels missed by the centre. Replace the regulator clique by a clique joined to an odd pentagon, which gives the same minimum number of regulator hues without requiring that many mutually adjacent vertices.

The spare-colour proof is unchanged: under nine colours every centre avoids the entire regulator palette, and the frame requires one more colour than is left. The extra contacts do not make the exact target automatically drawable. They produce new targets that are three-connected rather than hanging off a pair of attachment labels.

| Regulator / centre frame | Actual proper-nine drawing | Planar pages | Exact-ten image |
| --- | ---: | ---: | ---: |
| (K_4\vee C_5) / triangle | 54 labels / 251 edges | 124 + 127 | 45 labels / 251 edges |
| (K_3\vee C_5) / four-clique | 66 labels / 311 edges | 156 + 155 | 56 labels / 311 edges |

All contacts, page rotations, and ten-colour target words are replayed. The physical drawings remain nine-colourable; neither exact-ten image has a two-page certificate.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-two-indirect-spare-supports/check.py
