# Bridge two large actual boards across an eight-label seam

Join Agent A's 101-label four-piece board and 97-label eight-anchor board at eight shared labels. One real pocket on each page exposes these labels in matching cyclic order between the two boards. The initial two-page union has 190 vertices and 1,087 edges. Keeping that entire edge set, we move edges between pages where possible and route 38 new chords. Four chords join labels that belonged exclusively to opposite source boards, so the final graph does not just identify a shared boundary.

The final graph has **190 labels and 1,125 edges**, two planar pages of 563 and 562 edges, minimum degree nine, and a literal proper nine-colouring. The verifier reconstructs the labelled union, checks that every old union edge survives, and verifies all the new cross-side chords. Cutting the pockets does not preserve every old conditional exterior test; this checkpoint does not claim the old four-piece constraints transfer unchanged.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-cross-bridged-large-seam/verify.py
```
