# A stronger cumulative redraw

This alternative to the [first cumulative control](../2026-12-06-cumulative-live-palette-repair/README.md) starts from the same [preceding 95-label graph](../2026-12-06-rewired-bank-against-live-palettes/README.md).

The newest routed bank retains **six** of that graph’s seven explicit palette obstructions. It also rejects **eighteen distinct proper colourings of the entire preceding graph**. Each of those eighteen colourings remains proper on the rebuilt host with only the newest bank removed; a literal Hall obstruction shows why it cannot extend over that bank. The six earlier banks keep their independent deletion certificates.

Both labelled pages are planar and disjoint, and the rebuilt 95-label, 556-edge graph still has a full 9-core and a proper nine-colouring. The counts measure which concrete colourings this redraw removes, not how close the graph is to needing ten.

**Replay:** `python verify.py` with NetworkX.
