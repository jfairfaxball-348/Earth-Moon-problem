# Keep independent banks while targeting Kempe repairs

The [first repair-directed drawing](../2026-12-06-constructive-kempe-repairs/README.md) blocks 143 legal one-move repairs but keeps only one of the separately tested older banks active. This alternative constrains the old bank-deletion colourings while choosing actual face chords, not just the Hall spokes. Its two planar pages have **550 edges on 95 labels** (277/273), minimum degree nine and a whole-board nine-colouring.

- It rejects **139** legal one-move repair exteriors from the same authenticated 180-word deck, across **90** different local list interfaces up to renaming.
- It rejects **164** genuine whole-parent palettes in total, and keeps **49** of the preceding 52 blocked palettes.
- It separately retains the three old banks `73–75`, `80–84` and `85–89`: their old exterior assignments each colour the graph with the respective bank deleted, but none extends to that bank.

This is a different physical balance, not a monotone increase in every measure. Both pages, every local list impossibility and all 180 repair origins are replayed using shared receipts. This graph is not a ten-colour witness.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-balanced-kempe-pressure/verify.py
```
