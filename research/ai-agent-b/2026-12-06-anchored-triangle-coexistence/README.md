# Three physical triangle-and-bank proof combinations

All three drawings below have disjoint planar pages, full 9-cores, and checked proper nine-colourings.

- [95-label anchored triangle](anchor-95.json). As in Agent A’s anchored construction, three vertices of a literal (K_6) bank share the six colours required by the remaining (K_3) joined to a five-cycle. The redraw removes a common spare colour under at least 24 explicit colourings that legally coloured the entire source.
- [100-label anchored triangle and an odd wire](anchor-odd-wire.json). At least 15 previous whole-graph palettes fail the new anchored triangle. The older sparse wire separately still has a literal two-colour odd obstruction when just that wire is removed.
- [95-label overlay](cross-triangle-Hall.json). Agent A’s cross-bank triangle and its three edge ablations survive the redraw. The same actual graph also preserves three explicit Hall failures from the [52-palette cumulative control](../2026-12-06-fifty-two-live-palette-redraw/README.md). These are checked coexistence certificates, not unverified addition of different page edits.

Try `python verify.py` with NetworkX. Each failure is conditional; none certifies ten colours.
