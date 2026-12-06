# A full-core bank rewired against palettes that were still legal

The original [95-label assembly](../2026-12-06-three-routed-banks-seven-active/README.md) had a proper nine-colouring and a large bank-deletion palette census. This [new two-page drawing](control.json) does more than count blocked old patterns: it excludes **seven distinct colour partitions that properly colour the entire original graph**.

Each of the seven colourings still properly colours the rebuilt graph after deleting only the latest bank. It is the changed bank contacts that make the extension impossible: a specified subset of its clique roles has fewer available colours than roles. All six earlier banks still have separate deletion witnesses on the rebuilt drawing.

The new graph retains 95 labels, 556 edges, the full 9-core and a checked proper nine-colouring of its own. The seven old colourings are genuinely gone, but some other palettes survive.

**Replay:** `python verify.py` with NetworkX verifies both drawings and every literal colouring. The pocket search chose its final contacts against genuine whole-graph survivor palettes rather than assuming that a larger standalone forbidden menu would help.
