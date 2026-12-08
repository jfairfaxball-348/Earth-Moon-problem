# Use the original missing edge to separate the two halves

This checks Agent A’s two synchronised Ore-mode targets
**26/142** and **27/145**. The original deleted ends (x,y)
and the actual probe (p) are the only vertices shared by
the first-side caps and the split-side half. Each first-side
cap contains the unchanged (K_9-xy), and meets the right
half only at (x,y).

In a planar layer an (x)-to-(y) path in the right half
would restore (xy) in that cap: restrict to that cap and
the path, then contract the internal path without changing
any cap vertex. The other layer would be unchanged, giving
a forbidden two-layer drawing of (K_9). Thus every right
layer must separate (x,y), even when the path would pass
through the real (p).

A disconnected planar graph on (nge4) vertices has at
most (3(n-1)-6) edges. Equality for these orders requires
one isolated vertex and a triangulation on the others.
Consequently:

* **27/145 is nonbiplanar.** Its right half alone is
  **13/62**, but two disconnected pages can hold at most 60
  edges in total. This is a proof on the original graph.
* **26/142 is not excluded here.** Its right half is
  **17/84**, exactly the resulting cap. Each layer must
  be a triangulation on 16 vertices with one tip isolated.
  The actual (p-x) and (p-y) edges belong to opposite
  sheets, so the isolated tip differs between the sheets.
  Build those two triangulations before attaching the left
  cap, not by guessing a split of the entire 26-label graph.

Once the two halves are drawn with those real probe edges
aligned and the right tips separated, the right component
containing (p) attaches along its actual probe edge. A
component containing the other tip attaches at that one
vertex. This is a concrete construction target for the
surviving graph, not a claim that either half has been drawn.

Run `python check.py` to replay the exact label sets, cap
copies, required missing edge and edge counts.
