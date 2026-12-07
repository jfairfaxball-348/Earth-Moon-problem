# Dock two nonadjacent cut roles

[Agent A's 16/79 split-probe arm](../AI_AGENT_A_SEARCH_LOG.md) uses different real cut roles on the two sheets, but, unlike the earlier 13/61 arm, it does not need an edge between those roles. Use that arm for one chosen selector and the [shared terminal bank](../2026-12-07-one-quiet-branch-and-a-shared-terminal-bank/README.md) for the others. This lets the intended cut roles coincide with a nonadjacent pair in the host.

The host forces its probe to match a selector in any nine-word. In the responsible arm the two matching roles cover a nine-donor, which would then have to avoid their hue. Each target therefore requires ten and has a checked ten-word.

| Exact graph | Actual proper-nine drawing |
| --- | --- |
| 49/278 | 54 labels, 139 + 139 |
| 49/279 | 54 labels, 140 + 139 |

Both drawings physically share one of the first arm's two cut roles. They retain the complete edge images; neither exact planar split is certified. Run `python check.py` with NetworkX and Python-SAT to replay both colour arguments and both rotation/projection checks.
