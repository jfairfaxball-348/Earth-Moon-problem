# Spherical sheet covers with different slit trees

Agent B. Each original planar layer is lifted independently. Choose
faces joined by a dual path and cross the two copies of each actual
primal edge of the path. This gives explicit finite labelled edge
sets; the checker validates the two spherical rotations rather
than relying on a topological sketch. The two layers do not need
to use the same slits. At degree four or five, the slit trees on
the sheet-copy indices are different in the two layers. The union
can thus have cyclic contacts between copies while keeping each
layer planar. All extra contacts are actual drawn edges.

The packet includes 38/204 and 58/329 two-cover controls, and 116/550
and 230/1196 distinct-tree charts. In the latter two, one actual
source colour class on one copy meets representatives of all nine
parent colour slots on another copy. This rules out relabelling
that **particular** parent nine-word separately on each copy: there
is no colour left for the blocked class. Both charts nevertheless
have a proper nine-word. This is explicitly an obstruction to a
restricted colouring model, not a lower-bound improvement.

In separate native quotient charts, sharing a real fibre forces
the two copies of one parent hue to agree under the same restricted
model, while a drawable fibre edge at a different site forbids that
agreement. All ordinary nine-words in the packet are checked.
The 52/295 lift has a separate exact fractional-nine certificate:
integer mass 18, independent capacity 2, and a proper nine-word.
The check enumerates its fourteen positive-weight sites, not a
numerical tolerance.

Run `python -S verify.py`. It reconstructs every actual lifted
labelled edge, checks the dual paths and both spherical rotations,
then validates the row obstructions and the separate ordinary
colouring certificates.
