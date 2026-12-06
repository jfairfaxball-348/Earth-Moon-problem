# Routed six-cliques on two different Agent A hosts

Both these graphs are proper nine-colourable **positive construction controls**. The new six-clique in each uses different old neighbours by role to block the same four hues in an actual nine-colouring of the host. Five colours remain for six clique vertices, so that palette cannot extend.

- [79-label corridor](corridor.json): 461 edges, a full 9-core and all four original nine-chromatic donors. All eight genuine joint palette losses from the [five-clique corridor](../2026-12-06-routed-corridor-joint-pressure/README.md) still hold and both marginals of each remain possible.
- [83-label selective host](selective.json): 485 edges, a full 9-core and four donors. The older seven-port selective cap still blocks its named six-colour repeat, while both triangle caps retain separate rainbow witnesses. All four caps, including the new routed six-clique, are separately active.

**Replay:** `python verify.py` with NetworkX checks the real pages, donors, all display colourings and the conditional quotient certificates. None of the conditional quotients counts as a ten-colour graph.
