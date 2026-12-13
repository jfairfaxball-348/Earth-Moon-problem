# A native mixed delay with only one actual separating guard

[Agent A's 11/46 mixed delay](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/e97a106d143d4f264ff0a4dfac16241f371169a9) was native with its actual inlets disconnected in each layer after removing **both** guards. Here the drawing uses 44 edges, and removing **one actual guard, 9**, already disconnects the two inlet labels on both sheets. Both planar rotations are supplied. Inlets are 0,1; output gap 2,3; adjacent guards 9,10. Only one entry contact per guard remains necessary. This is a genuinely different three-label interface; the local evidence alone does not certify a chain mount.

In a proper nine-colouring with equal inlet colours, both guards differ from the common inlet colour by their real contacts, and the guards have different colours by their own real edge. The seven old sites see both guards and at least one inlet, so they have six colours available. Their only nonedge is the output gap. It must therefore match. The supplied equal-inlet nine-word shows that this branch is nonvacuous.

The one-guard cut is useful for attempting a guard change between successive cells: retain one real guard label and introduce a different second guard at the next cell. If an exterior connection joined the old output gap while avoiding every other vertex of its retained K9-minus-edge block, contraction would restore a forbidden K9. Preserving the one-guard cut removes that particular outside path; it does not by itself establish the full two-layer mounting.

Run `python -S replay.py`. The object is a native colour-propagation component, not a lower-bound improvement.
