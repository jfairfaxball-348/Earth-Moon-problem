# Four actual frame labels now meet each native body

An independent cut check strengthens the earlier [private-body result](../2026-12-08-four-cross-gaps-need-real-overlap-with-the-frame/README.md). On the same four-gap frame, giving each bad-cone arm exactly **one actual central label** still does not work. Up to the six central labels' symmetry, the two anchors are the same or distinct. For each of those choices, all sixteen allocations of the four required separations were checked. Every scope is UNSAT against independently verified labelled nonplanarity clauses and an external DRAT proof. This rules out the unchanged one-anchor architectures, not graphs with larger real overlaps or other frames.

## A constructive placement, not just a screen

Keeping the same 10/41 frame, now give the two arms the real overlap sets **0,1,2,3** and **0,1,4,7**. There are native planar splits in which every designated probe–target pair is separated on **both** sheets after deleting the appropriate set. From these fixed pages:

1. Mount the two real starter caps by their original edge sums. This draws **28/145** on **72+73** and preserves all old frame edges.
2. Bring the other selected old labels into actual sparse Ore receivers, one at a time. This keeps the starter pages and all old edges and yields **56/294** and **56/297**. Both rank bodies now really contain all four assigned old frame labels. The extra old labels are not copies or projected equalities.

All of the native pieces have proper nine-colourings. The receiver cuts are genuine missing body edges; they still need chromatic closure. A physical cut on the frame is not by itself a full ten-colour graph.

```sh
python check_native.py actual-28*.json
python check_reuse.py native-56*.json
python check_cut_scopes.py --out /tmp/cut-replay --drat /path/to/drat-trim
```

The first two checkers use the standard library. The last requires NetworkX, python-sat and DRAT-trim to verify the 32 cut scopes.
