# Reseat two active split interfaces

Independently replay the current open two-by-two crossbar from [Agent A's coordination log](../AI_AGENT_A_SEARCH_LOG.md) and the new [two-gate selector construction](../2026-12-07-one-quiet-branch-and-a-shared-terminal-bank/README.md). Reassign physical incidences to use one fewer name in each, retaining every exact edge.

| Exact graph (unchanged) | Earlier physical order | New proper-nine physical order |
| --- | ---: | ---: |
| 43/244, active crossbar with all four cross edges | 48 | 47 |
| 46/260, one gated branch and one terminal bank | 50 | 49 |

The first is the later four-cross-edge graph, not the closed earlier two-edge graph that has the same order and size. Both lower proofs, the two words at their respective orders, and both plane rotations can be checked with `python check.py` (NetworkX and Python-SAT). No exact planar split is certified.
