# Distribute the six residual branches over three native hinges

> **Correction:** The exact target is nonbiplanar. The cycle allocation below is valid, but a fill between different hinges lacks two face corners; matching on equal hinges requires both pages to use the same real spokes. See [two corners per fill](../2026-12-07-two-corners-per-fill/README.md). The exact ten-word and 94-label proper-nine lift remain valid.

The [common-hinge reduction](../2026-12-07-private-leaf-cone-reduction/README.md) shows why six branch cuts cannot all use the same hinge with only six filling edges. If each page has just three fills, its branch pairing must close a separator cycle for every pair. A single common hinge makes each pair demand a triangle using that hinge’s real edges to the two residual pivots, so both pages cannot meet the demands.

Instead assign the six leaves to central hinge labels **0, 5, 5, 0, 8, 8**, respectively in pivot order **7, 4, 6, 9, 3, 11**. All three candidate hinges are actual covered K6 vertices of the central donor. The first geometry lead uses one genuine Hajós-stretched leaf, so the **new 82/474 target** still needs six fills; neither the vertex set of a nine-donor nor the colour contradiction was sacrificed. The projected graph has exact ten, with an independently checked upper word, and passes all induced Euler bounds.

There is now an explicit consistent pair-cycle assignment. On **both sheets** pair leaves (indexed from zero) **(0,1), (2,4), (3,5)**. Use these real central cycles, in the same order:

| Page | Separator cycles |
|---|---|
| First | 0–4–7–0; 3–5–6–3; 0–8–9–0 |
| Second | 0–1–5–0; 1–5–8–1; 0–1–8–11–0 |

The cycle edges on the two pages are disjoint. This is a checked combinatorial allocation, **not** a physical split. The actual 94-label lift keeps the common vertex real and has a proper nine-colouring; four relocated-hinge contacts still use physical copies. The target's next whole-frame solve can reserve the stated cycles and look only for three fill edges between the paired leaf interiors on each page.

    python audit.py actual-spread-82-474.json
