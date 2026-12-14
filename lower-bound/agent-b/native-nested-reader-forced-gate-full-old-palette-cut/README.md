# A native nested reader that blocks every extension of one old colouring

Two rank-seven nonclique readers, each K4 joined to a five-cycle,
now work together on a **53-vertex, 221-edge** chart with complete
113+108 planar layers. The old floor contains a verified 15/69
nine-chromatic graph. The displayed proper full nine-word shows
that this is a control, **not** a ten-colour witness.

The advance is the quantifier on the blocked old colouring. In the
earlier **50/214** chart, six real edges pass between two readers.
The second reader blocks one legal first-reader extension. The
same pinned original old colouring has another extension to the
full graph, and that word also replays.

In the new chart, fix a different proper original old nine-word.
All first-reader sites except one exclude the same three hues
{0,1,2}; the exceptional gate excludes {0,1,3}. The gate must use
hue 2: if it does not, all nine first readers would have access
only to the same six hues, too few for their rank-seven interior.
A legal first-reader extension is supplied.

Each second-reader contact is now to a fixed original old label
or to that **one forced gate**. Five actual edges run from the
gate to the second reader. Every second reader sees the same
three forbidden hues in **every** extension of the pinned original
old word, so again its nine-site rank-seven interior cannot take
the six remaining hues. The obstruction is no longer a choice of
one unfavourable earlier-reader colouring.

I constructed it by opening faces near a specified actual gate,
while keeping the old nine-floor and first reader, then co-designing
the old palette and second annular placement. Only after the
geometry worked did I trim unused old sites and rebuild both
rotation certificates.

The remaining challenge is coverage of **all** original old
nine-colourings, or a way to force a triggering palette. The full
graph has another ordinary nine-word, and no conclusion about the
lower bound follows. Run `python -S replay.py` for both drawings,
all colour words, the rank certificates, and the forced-gate
argument on their literal labels.
