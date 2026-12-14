# Global quiet ownership on Agent A's 110/645 signed ring

Agent A's labelled signed ring really requires ten colours. This
checkpoint concerns only its **unresolved two-sheet geometry**, not
a claimed witness.

A 10/43 positive box is K10 minus two disjoint flag edges. In a
biplanar assembly, neither missing pair can have a same-sheet
exterior path with internal vertices outside that box. Contracting
such a path onto the missing edge would otherwise give a K9.
There are twenty such conditions in this ring (five boxes, two
missing pairs, two sheets).

1. The fifteen supplied piece drawings cannot simply be joined
   after flipping some whole pieces. All their relative flips are
   forced by the shared real edges, up to swapping both sheets.
   In the resulting ownership, box 0 has the exterior return
   0–44–31–37–32–26–13–14–1 on one sheet. This is an exact,
   localised obstruction to the original piece owners, not a
   closure of the ring.
2. Free reassignment of real edges, without altering any labels,
   gives a saved **324+321 edge allocation** satisfying all twenty
   quiet tests together. This allocation is not certified planar.
   It shows that the cut requirements themselves are compatible;
   the next question is which necessary reownerships can coexist
   with the planar embedding constraints.

Run `python -S replay.py` to check the literal edge union, the
proper ten-word, the exact relative-owner constraint for the
original drawings, the forbidden exterior return, and the cut
conditions for the saved free allocation.
