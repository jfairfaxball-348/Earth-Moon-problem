# One real cross-reader edge, and broader old-palette coverage

These are two separate complete native graphs. Both have explicit
proper nine-colourings; neither changes the lower bound.

- **51 vertices, 221 edges (117+104):** re-route four of the five
  gate-to-detector contacts to old vertices of the same hue in the
  pinned old word. Just **one real edge** now runs between the two
  nonclique readers. The second reader still blocks every first
  extension of that word: its one remaining gate contact supplies
  the last necessary forbidden hue at one site. Both planar layers
  and the unchanged 15/69 nine-chromatic floor replay.
- **47 vertices, 226 edges (117+109):** eleven drawable contacts
  into the second reader broaden the set of old words that the
  two-reader assembly rejects. The replay checks **16 different
  colour partitions on the original 17 contact sites**. For each,
  the first reader forces the named hue at the gate; all sites of the
  second reader then share at least three forbidden hues. These are
  16 different interface states, not colour renamings or repeated
  extensions of one state. The smaller chart before the added
  contacts was tested on the same forced-gate sector.

The moves address different bottlenecks: the first makes a signal
cheaper to route; the second uses remaining geometric slack to reject
several old modes at once. They are not combined in this checkpoint.
Run `python -S replay.py` for the two full rotations and the 16
literal pinned-word certificates.
