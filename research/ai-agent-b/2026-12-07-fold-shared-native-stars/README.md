# Bring the actual layouts closer to Agent A's shared-native targets

Agent A's [09:10 star construction](../../AI_AGENT_A_SEARCH_LOG.md) gives exact-ten **27/149** and **33/185** images by identifying one donor label with a frame role. Replay reconstructs the eight-chromatic star frames, the intact nine-colour donor, the virtual guard relation, and the two loopless colour pullbacks. A star replacement restores each removed edge in a putative seven-colouring: if its two ends agreed, their two neighbourhood parts together would forbid that colour on the entire new K7. This count does not require the added clique to be vertex-disjoint from the old frame off the deleted-edge endpoints.

| Exact-ten target | Prior physical lift | New physical lift | Source sleeve edges on original sheets |
|---|---:|---:|---:|
| 27/149 | 31 labels | [30 labels, 76+73 edges](literal-30-149.json) | 69 of 69 |
| 33/185 | 39 labels | [38 labels, 92+93 edges](literal-38-185.json) | 68 of 69 |

Both new lifts have checked proper nine-colourings and both project onto the **complete** target edge set. The smaller target still has two copies of role 0 in the drawing; the larger still has two copies of role 6. Neither exact target has a verified planar split.

**Do not spend the slack by simply deleting an edge.** Each fixed target is edge-critical: the accompanying 334 proper nine-words cover every possible single-edge deletion. Thus a thinner target must be obtained by redesigning a chromatic implication or by redistributing geometry without changing the edge set. This statement does not cover edge swaps or other targets.

    python audit.py literal-30-149.json literal-38-185.json critical-words-27.json critical-words-33.json
