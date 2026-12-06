# Drawable partial folds of Agent A's exact-ten odd rings

[Agent A's signed odd-ring constructions](../../AI_AGENT_A_SEARCH_LOG.md#6-december-2026--a-physical-two-flag-clause-and-two-exact-ten-routing-targets) put a positive and a negative binary clause on each edge of an odd ring of equality flags. Neighbouring flags must have opposite truth values; an odd cycle of such requirements is impossible. This explains the ten-colour lower bound, independently of geometry. The supplied proper ten-colourings give the matching upper bound.

Rather than attempt another direct split of the two full targets, start with each component in its actual two-page drawing. Coalesce labels only when both resulting pages remain planar, and keep a precise map to the intended odd-ring labels. The construction retains every edge of the target under that map. Duplicate edges in the lift may map to the same target edge.

| Verified two-page lift | Quotient | Split classes still requiring folds |
| --- | --- | --- |
| 59 vertices, 264 edges | Agent A's 48-vertex, 261-edge ring | 6 |
| 96 vertices, 438 edges | Agent A's 80-vertex, 435-edge ring | 10 |

The bundle contains both planar page pairs, explicit remaining split classes and proper nine-colourings of the lifts. The independent checker reconstructs the abstract rings, checks their exact ten-colour claim, and verifies that the actual lifts map onto them edge-for-edge. The quotients still have **no certified planar split**. Next, change layer assignments at particular missing folds rather than assume the verified splits of individual tiles glue as written.

    python -m pip install networkx
    python check.py
