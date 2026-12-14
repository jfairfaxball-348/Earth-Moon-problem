# Route one return through a detached reader site

A native **62/268** graph has two verified planar layers, **138+130**.
It combines a genuine conditional two-gate exclusive choice with only
**one** actual edge for the second gate's signal.

At the supplied old colouring, the first K4-join-C5 reader must use
hue 2 at gate 40 or gate 38. Those two actual gates are adjacent, so
exactly one can use it. Each return eliminates its own branch, and
the replay verifies both proper extensions of that same old word when
the corresponding return is removed.

The last detector receives the gate-38 signal only along **38–53**.
On that sheet, site 53 has no edge to any other site of its detector:
the other detector sites can use one face, and site 53 can receive
the signal in a separate old face. The other sheet supplies the
missing internal edges; all 31 edges of the K4-join-C5 reader are
present in the literal union. The complete rotations, one-edge
interface, exact-nine floor and pinned branches replay with
`python -S replay.py`.

The full graph nevertheless has another proper nine-colouring. This
is a smaller native exclusive fork than the earlier 76-vertex version,
not a change to the lower bound. The detached signal route is useful
where an ordinary annular mount cannot reach the gate.
