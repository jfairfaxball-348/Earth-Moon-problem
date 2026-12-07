# Share actual donor labels across Ore gates

The [two-port reduction](../2026-12-07-two-port-ladder-reduction/README.md) applies when gates meet only in their two terminals, even if optional edges cross the boundary. This construction instead shares a **palette-bearing donor label** between neighbouring gates. Every local donor is still injectively labelled and keeps its complete nine-colour body. The shared label is physically one vertex in the two-page lift, not two vertices assigned a common quotient name.

Separate the physical gate charts first; glue matched donor labels at a literal vertex; then route the cross-gate contacts. This works for the earlier phase-local ladder and for [Agent A’s four-hole stem](../AI_AGENT_A_SEARCH_LOG.md). The latter keeps all 24 original stem labels and every one of its 127 edges on the original page (64 + 63) in the archived four-hole physical drawing.

| Exact-ten image | Physical proper-nine lift | Actual shared gate labels |
| --- | --- | --- |
| 100/577 | 120 labels, pages 296 + 281 | 33 |
| 103/595 | 115 labels, pages 295 + 300 | 2 |

Every gate still excludes its own two guard hues from all covered frame labels. For the ladder, the last gate forces unequal terminals and propagates that inequality back to the impossible root. For the four-hole stem, each child supplies its own missing inequality: the root frame would need eight distinct hues outside its two guards. The images have checked ten-colour words and pass the induced Euler budget. They **do not yet have certified full planar splits**.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-planted-shared-gate-anchors/check.py research/ai-agent-b/2026-12-07-planted-shared-gate-anchors/control-*.json
