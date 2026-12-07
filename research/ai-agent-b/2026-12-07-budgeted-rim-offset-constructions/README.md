# Build two guarded rim-offset bodies within their own planar budget

**Later result:** The exact 71/413 image is [not biplanar](../2026-12-07-saturated-donor-face-contract/README.md): its saturated guard zone has an independently replayed obstruction. The other two targets and all three physical lifts are unaffected.

The [rim-offset design](../2026-12-07-rim-offset-donor-routing/README.md) combines Agent A's two-owner Ore frame with a different pair of nine-colour donors. The donors share a six-clique and four consecutive rim positions; each has its own fifth rim label. Their union is 12 labels and 58 edges.

**Budget before attaching the frame.** The induced donor-and-guard zone has 14 labels and can use at most 72 edges in two planar layers. Its donor edges and guard edge already spend 59. So the guards may use at most 13 contacts into their own donors, omitting at least nine of the 22 potential contacts. The old six-clique-offset targets in [Agent A's 04:47 entry](../AI_AGENT_A_SEARCH_LOG.md) actually have 81 edges in their donor-and-guard zone, so the whole-target edge count misses an independent obstruction.

Use substantially overlapping omitted bags. A directly guarded frame centre sees both guards; an indirect centre sees the union of their omitted bags. Each separate donor needs all nine hues. For either guard, the direct edge or full coverage by the guard and centre therefore excludes that guard's hue from the centre. The two guards are adjacent, so the eight-Ore frame would have just seven hues available in a nine-colouring. The replay verifies the Ore steps, all mask coverage, and explicit ten-colour upper assignments on the exact targets.

| Exact-ten target | Donor-and-guard zone | Actual physical lift | Disjoint planar pages |
| --- | ---: | ---: | ---: |
| 71/409 | 14/71 | 85 labels | 205 + 204 |
| 71/412 | 14/70 | 86 labels | 207 + 205 |
| 71/413 | 14/72 | 88 labels | 207 + 206 |

Each actual lift has a proper nine-colouring and a full edge image onto its target. The two exact target pages remain unverified. The first target leaves five Euler slots for geometry; the last leaves one, which should be allocated against its labelled separators rather than arbitrary added contacts.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-budgeted-rim-offset-constructions/check.py
