# Share a true neighbour and use a longer probe ring

### A shared private vertex that already meets both probes

The [compact-overlap correction](../2026-12-07-guard-the-compact-overlap-with-an-existing-contact/README.md) explains why sharing a missing neighbour of a compact probe can restore a forbidden edge. Instead, take one *already adjacent* private vertex from each of two donors. Identify those vertices before docking the frame. The resulting continuous drawing contains a single actual shared vertex, not copies representing two private points. The identification avoids that specific forbidden-edge argument; this is not a proof that the original target is biplanar.

Two examples are exact **33/184** on a rank-eight bank, with a complete 37-vertex proper-nine drawing (92+92), and exact **44/248** on a rank-seven bank, with a complete 49-vertex proper-nine drawing (122+126). The former retains one actual probe, the latter retains two. Both shared private vertices have actual neighbours in both donor bodies. These are not the closed omitted-position 33/184 or the earlier edge-exchange 33/184.

### Five original probes on an odd ring

Use the same seven-colour K4-join-C5 bank with **five distinct probes forming a cycle**, rather than a triangle. Every probe must avoid the right palette, and an odd cycle cannot use the at most two colours left in a nine-colouring. All five body charts here use the compact two-hole donor. Exact **69/399** and **69/401** have complete proper-nine 79-vertex drawings (194+205 and 197+204). All five probes have their actual labels; ten reserve names still have copies. This is a different probe architecture, not a claim that the original graphs can yet be split.

`python check.py` (NetworkX) replays the exact colour arguments, the nonloop identification, the literal sheets, proper words, and the two true parent adjacencies to the shared role.
