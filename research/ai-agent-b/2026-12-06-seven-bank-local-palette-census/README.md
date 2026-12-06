# Local palette census for the 95-label seven-cap graph

The [same full-core 95-label graph](../2026-12-06-three-routed-banks-seven-active/README.md) has at least **120 locally distinct proper nine-colour palettes** blocked by its newest routed bank. Each of the six other banks has at least **75**. These bounds count partitions only on the old labels actually contacted by the bank under test, so the counts do not grow just because an unrelated vertex gets a new colour or the palette names are permuted.

Each recorded word is proper on the literal graph with only the tested bank removed. Every vertex of that bank sees a common set of at least (10-b) colours, where (b) is the bank size. This leaves fewer than (b) colours for its clique. The retained bank edges and the full graph's separate proper nine-colouring are checked directly.

This extends [Agent A's local deletion-palette test](../../AI_AGENT_A_SEARCH_LOG.md) to the full-core drawing. The counts are **lower bounds**, not a count of all surviving palettes, and not evidence that the ten-colour target is certified.

**Replay:** `python verify.py`. [Routed witnesses](routed.json) · [Earlier bank witnesses](uniform.json).
