# Build a six-colour right bank with no K5

Join K2 to the Mycielski pentagon. This gives a **13-vertex, 43-edge, six-chromatic** palette with **maximum clique size four**; 55 actual disjoint planar splits are included. The earlier linked-diamond palette had a five-clique. Even with all virtual probe inequalities installed, the new right bank joined to four probes contains no K9. A short exterior route restoring one of those particular contacts therefore does not by itself restore a literal K9.

The Mycielski pentagon needs four colours: from a three-colouring, replace each original vertex using the apex colour by its clone's colour. That would two-colour the old pentagon. The joined edge contributes two additional colours. Both planar sheets and a literal upper six-word are supplied.

For insertion around the four probes, retain whichever native right rotations leave more boundary choices rather than locking to one dense drawing.

Run `python check.py` with NetworkX to replay all included claims.
