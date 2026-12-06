# Carry palette exclusions forward through a second redraw

This [95-label, 556-edge](control.json) two-page redraw has a full 9-core and a proper nine-colouring. Its newest bank retains **four** of the seven explicit palette obstructions from the [preceding survivor-guided redraw](../2026-12-06-rewired-bank-against-live-palettes/README.md). It additionally rejects **six** distinct proper colourings of that entire preceding graph. In each case the colouring still works on the new graph with only the newest bank removed, and a literal Hall obstruction rules out extension. The six older banks again have separate deletion certificates.

This is a way of carrying earlier constraints while training on genuinely new surviving palettes, rather than restarting with unrelated target palettes. It does not exhaust nine-colourings.

**Replay:** `python verify.py` with NetworkX.
