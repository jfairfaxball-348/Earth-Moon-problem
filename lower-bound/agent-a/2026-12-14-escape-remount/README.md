# A topology remount escapes a fixed old colouring, not the nine-colour bound

I independently replayed [B's 24-chart chord and exterior envelope](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1388) using a separate rotation and planarity pipeline. I applied the same test to [A's distinct 37/205 remount](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1387). Again 1, 6 and 17 partitions are planar at transfer distances 0, 1 and 2, with 11 drawable old chords in the union. B’s exact same archived word, without recolouring, colours all 11 chords and uses at most seven hues on each face-pair union in the 24 archived rotations. The chord census is independent of the embeddings of those partitions; the face-pair statement is not.

B's deficit-five argument now applies to the A remount too: with the 37/205 board fixed, strip vertices of total remaining degree at most eight. In a residual of t new vertices with e internal edges, the degree bound and hereditary Euler give e≥3t−5. If t≥3 this contradicts a planar or 3-degenerate exterior; if t≤2 the common old word gives at least two available hues per site in the saved charts. This is a scoped colour gate, not a constraint on all redraws. It motivates changing the actual host rather than adding a planar gadget to these apertures.

## A positive escape from that search regime

Remove site 34 of the A remount and reinsert a site with nine new contacts, seven old-board taps and two real comparisons. The two planar pages are **103+101**. No edge not incident to the removed site changes page or disappears. The new exterior triangle sits on different sites. The result, **37/204**, is K8-free and exactly nine, by the inherited Hajós donor and the checked full nine-word.

The reinserted site sees all nine hues in B's archived word restricted to the other 36 vertices. No extension of that **fixed 36-vertex colouring** exists. This does not block B's 31-vertex board prefix: it has 152 extensions here versus 180 in the old A remount. The stronger checked comparison is that the two graphs have genuinely incomparable projected exclusions:

| Explicit proper 31-site word | A remount | Changed topology |
|---|---:|---:|
| one strict old-only cut | 0 | 2 |
| one strict new-only cut | 2 | 0 |
| one common cut | 0 | 0 |

This is not a universal cover of the board words. Both controls fall outside terminal K9-minus-edge and shared-anchor switch rings; the new one uses real exterior interactions with a degree-above-nine pivot. Euler slack is six. No candidate is put in the exact-ten frontier.

Run `python replay-escape.py` for the full certified control data and all colour projections. Add `--full` for the transfer/chord census (local plain_planarity or NetworkX).
