# Put the packet on two poles and sew the other page

**Subsequent result:** The [backbone-aperture argument](../2026-12-07-backbone-apertures-and-ore-windows/README.md) rules out this precise labelled image. It also gives replacement Ore-frame targets with more room.

The [pole-and-rim target](../2026-12-07-one-packet-pole-rim/README.md) has a second, nonisomorphic version. Put the shared donor on **both** poles of the edge-joined pentagon rather than one pole and one rim vertex. The frame still needs five colours, and either pole's otherwise available regulator hue is blocked by the shared donor. This gives another **23-label, 123-edge exact-ten image**, with a literal **34-label proper-nine lift** and pages **62 + 61**.

In either image the separator has labels (r,x,y) and the single real edge (xy). The 1-fill page owns (xy) and can be built around two triangular disks. Its temporary crossing joins one of three eligible donor labels to one of seven (pole/rim) or nine (two poles) eligible frame labels. The 2-fill page starts with the separator independent:

- **One crossing:** the other fill must create a separator edge. It must be a temporary copy of (xy); neither pair involving (r) has a common donor neighbour. The temporary copy only exists during triangulation and is deleted from that page.
- **Two crossings with disjoint endpoints:** both crossings have opposite face vertices (x,y). Flip either crossing to its opposite separator edge. The other crossing keeps its two incident faces, so the one-cross rule forces the same opposite pair. Both of these crossings must also avoid the first page's crossing endpoints: the original contacts to (x,y) cannot be used on both pages.
- **Two crossings sharing an endpoint:** the two new edges can share a triangle with an old edge, so the previous argument does not assert the same opposite pair. The construction search retains these cases.

| Target | 1-fill aperture choices | 2-fill choices with a temporary copy of (xy) | Disjoint 2-cross choices |
| --- | ---: | ---: | ---: |
| Pole and rim | 21 | 252 | 630 |
| Two poles | 27 | 432 | 1512 |

The last two columns count compatible locations summed over first-page apertures, not complete drawings. Meeting-cross cases are additional. The checker rebuilds both targets and these counts. Neither exact-ten image yet has a certified two-page split.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-two-pole-sewing/check.py
