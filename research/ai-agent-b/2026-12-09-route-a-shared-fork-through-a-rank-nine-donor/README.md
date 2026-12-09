# A shared fork on a sparse rank-nine donor

The [11/50 panel](11-50.json) mounts two adjacent probes on nine support sites. If support sites 7 and 8 differ, all nine support hues are distinct: probe 9 copies site 0, and probe 10 chooses either 1 or 2. Both layers (26+24) and an eight-word are independently replayed.

Turn both choices into actual constraints by mounting **probe 10 and sites 1 and 2** on the actual triangle (0,12,13) of the 19/85 first Hajós stage of [the existing sparse donor](../2026-12-09-share-five-reservation-anchors/31-148.json). Neither contact to the old choices was feasible on the original fixed sheets. Release six support edges to open the shared fork, then remove site 0 of the panel (not vertex 0 of the host). The 19-vertex donor stays intact. The resulting [26/120 board](26-120.json) has two 60-edge sheets and exactly 21 comparison masks, including all seven single-agreement cases. Overlapping comparisons remove other masks.

The two probes are adjacent and see all eight remaining support sites. In a nine-colouring those sites use at most seven hues, so at least one of their missing pairs must agree. Selectively return some released contacts while moving existing edges between pages:

- [26/124](26-124.json): 62+62. Only **(0,20), (21,22), (23,24)** remain, with all seven nonempty masks.
- [26/124, open layout](26-124-open.json): 62+62. Only **(0,19), (20,23), (21,22)** remain, again with all seven nonempty masks. The pair **(0,19)** can receive a chord in *either* sheet without moving any edge. Both augmented rotations are supplied as a local mounting receipt; the comparison stays open in the recorded board. This is an alternative to a closed cap: a new outside path may use either sheet at this one comparison without immediately fighting the host geometry.
- [26/125](26-125.json): 63+62. Only **(0,20), (21,22)** remain, with all three nonempty masks. Inserting either final chord gives a literal K9. This variant is a separate layout, not the preferred open interface.

Compared with A's open bridge spines, this is a smaller OR with a different interface: three genuine shared vertices on an intact sparse nine-colour body, and an individually accessible comparison in both sheets in the open layout. None of the boards is a ten-colour witness. A direct co-mount of two stand-alone forks, sharing their output and adding all four exit-to-exit contacts, did not survive a bounded six-support-deletion screen on the original layouts; it is not excluded after re-embedding or redesign.

The standard-library [verifier](verify.py) walks both rotations, reconstructs the donor and its eight-colour contradiction, replays the edge transfers, and exhausts colour partitions only on the small panel. Full words show every listed mask extends. Run `python research/ai-agent-b/2026-12-09-route-a-shared-fork-through-a-rank-nine-donor/verify.py` from the repository root.
