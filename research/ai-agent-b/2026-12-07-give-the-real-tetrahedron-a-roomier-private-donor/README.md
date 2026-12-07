# Give the real probe tetrahedron a roomier private donor

The [six-plus-four construction](../2026-12-07-put-a-real-probe-tetrahedron-over-a-six-hue-palette/README.md) previously used four compact bodies. It also works when a compact is replaced by the [native four-hole Hajós body](../2026-12-07-use-a-real-shared-seam-to-grow-a-four-hole-nine-donor/README.md), including mixed versions with more than one large body. The wider body provides different actual attachment positions; one entire planar sheet still contains the four original probes and all six edges of their tetrahedron.

- Exact **67/382**: 1 native four-hole Hajós donor(s); full proper-nine **75**-label drawing, 192+190 edges.
- Exact **77/449**: 2 native four-hole Hajós donor(s); full proper-nine **88**-label drawing, 222+227 edges.

Every target edge has one real edge in the full drawing, with checked labelled projection. The larger real drawings still admit nine colours, while the exact targets admit ten but not nine. The native exact split remains unverified. The labels and donor maps in the receipt support attempts to route a private cross-bank rim while keeping the tetrahedron on its original sheet.

Run `python check.py` with NetworkX to verify the right palette, both donor types, all support fans, both colourings and the planar layers.
