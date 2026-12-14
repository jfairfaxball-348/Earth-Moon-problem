# Two genuinely independent palette cuts in one native 29/162 graph

The two overlapping K5 readers now each do detect a real old ordinary
nine-colouring, with neither detector subsuming the other. There are
still two complete 81-edge planar layers on the same 29 labels. The six
new vertices induce K6 minus the edge joining 27 and 28, with exactly
five actual old neighbours per reader.

The starting old plate is the one from the seam search. Two edge swaps
on its first sheet, replacing 0–10 by 4–11 and 5–8 by 9–10, change
only old-old contacts; the complete reader interior and all thirty old
reader contacts are retained. Both resulting rotations are supplied.
The remodeled 23-vertex old plate still needs nine colours.

- In the first saved proper old nine-colouring, the common four readers
  and tip 27 see the same five hues. This K5 blocks extension;
  the K5 with tip 28 extends that exact old word.
- In the second saved proper old nine-colouring, the reverse occurs.
  Tip 28's K5 blocks, while the K5 with tip 27 extends.

In each blocked case all proper subsets of the obstructing five readers
extend the old word: these are two genuinely collective and incomparable
tests. The full chart nevertheless still admits the third, saved proper
nine-colouring. It is therefore an exact-nine control, not a lower-bound
breakthrough. The remaining task is to cover all old nine-colourings
while preserving the native two-layer geometry.

Run `python -S replay.py` to check the old-edge swaps, both planar
rotations, exact rank, and both fixed-word list obstructions and cross
extensions.
