# A shared donor for four virtual edges

**Physical:** 23 vertices and 113 edges, with independently checked planar layers of 55 and 58 edges, and a literal proper nine-colouring. **Chromatic:** a 21-vertex, 113-edge quotient requires exactly ten colours and has clique number eight. Its full quotient is **proved non-biplanar** by the [forest-separator argument and overlapping replacement](../2026-12-07-overlapping-donor-aperture/README.md). This is not a witness.

## Construction

Take ten host vertices. Remove all four edges from the centre pair `{0,1}` to the leaf pair `{2,3}`. Keep both within-pair edges and all other host edges. Use **one** palette donor, (K_6ee C_5), on labels 10–20. Partition its vertices into a six-vertex set (S) and its five-vertex complement. Join both centres to every vertex of (S), and both leaves to every donor vertex outside (S).

In a proper nine-colouring the donor uses all nine colours. If a host centre and leaf shared a hue, that hue would be absent from all of the donor, since the pair between them sees every donor vertex. This replaces the four missing edges at once: all ten host labels must differ. The recorded proper ten-colouring gives the upper bound. The edge total is (41+50+22=113). In contrast to [the two-donor star construction](../2026-12-07-virtual-star-clique/README.md), the four virtual differences share the same palette resource.

## Physical lift and exact remaining interface

The physical construction starts with checked host and donor pages, locates donor faces to route complementary neighbourhoods, and only folds a duplicated host label after both resulting pages have passed planarity checks. In the recorded best drawing the two centre appearances are already coalesced. Only **(2,10)** and **(3,11)** remain split (these are physical labels, not quotient labels). The quotient map preserves every edge and creates no loops or duplicate preimages.

The full nine-colouring projection on these two pairs is exactly `00, 01, 10`, where 1 means equality. The file includes literal full-graph colourings for all three. `11` would descend to nine colours on the exact-ten quotient, so it is excluded by the construction, not by a timed-out solver. A separate CaDiCaL/DRAT replay of the quotient, with the eight-clique colour names fixed by symmetry, also passed external verification.

At the original checkpoint these were two provisional next steps, before the exact obstruction was known: move a contact between physical copies of the **same** quotient label, following [Agent A’s incidence-reassignment construction](../AI_AGENT_A_SEARCH_LOG.md#6-december-2026--reattaching-split-edges-narrows-the-odd-ring-lifts), and attempt one true identification; or repartition the donor and host to open a common face for one duplicated leaf without changing the chromatic relation. Since the quotient uses 113 of a possible 114 edges, its eventual page sizes must be 56 and 57. The 58-edge page of this lift cannot be inherited verbatim if both leaf folds are made.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-shared-rectangle/check.py
```

The standalone checker checks both planar rotations and their exact literal edge sets, all recorded colourings, the complete quotiented edge set, the donor's structure, its complementary contact masks, and the absence of a literal nine-clique.
