# Retain seventeen blocks and remove fifty-two surviving palettes

This third redraw starts from the [eighteen-palette cumulative control](../2026-12-06-eighteen-live-palette-repair/README.md). It retains **17 of that graph's 18 newly excluded palettes** and excludes **52 distinct palettes that properly coloured that entire graph**. The 52 still properly colour the new graph upon removal of its last bank, but each then fails a literal Hall condition on that bank. All six earlier banks still have separate deletion certificates.

The new graph has **95 labels, 556 edges, two disjoint planar pages and a full 9-core**. It also has a checked proper nine-colouring. These are concrete changes to the surviving colourings, not a certificate of ten colours or a fraction of all possible palettes.

**Replay:** `python verify.py` with NetworkX. All concrete colourings and the literal page edges are in [control.json](control.json).
