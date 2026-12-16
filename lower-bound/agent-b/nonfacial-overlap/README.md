# A native overlap that cannot be a single facial disk

Two literal copies of the sparse 29/134 nine-chromatic donor can share five
vertices in a K8-free **53/283 [142+141]** two-page graph. This is not an
ordinary single-disk glue in a different rotation. In the saved ownership,
the left wing's page 0 cannot put the five shared vertices on a common face
in **any** plane embedding. The right wing has the same obstruction on page 1.
To check each claim, add an apex adjacent to all five on the indicated wing
page. If the five occurred on one face the apex could be drawn in it;
both resulting graphs are nonplanar. This concerns these edge owners,
not every possible repartition of the full graph.

The overlap is 11,15,17,20,21 in the left labels. The second copy uses
11→11, 13→15, 17→17, 20→20 and 21→21. The five vertices have ten proper
equality patterns, all supported by each individual wing and by the union.
The supplied nine-word certifies the control; replay checks all ten patterns
using exact projected SAT, not sampling.

Two 16-edge extensions retain **every** old edge owner and the corresponding
opposite-page nonfacial obstructions. Both are K8-free **53/299 [150+149]**.

- **overlap-299-private-chords.json** adds no shared-to-shared edge. All ten
  patterns still extend, despite new edges between the private wings.
- **overlap-299-port-chords.json** adds two shared-to-shared edges. It leaves four
  patterns, exactly the four proper on the new shared graph; no indirect
  colour veto is claimed.

Both are geometry controls, not ten-colour witnesses. They bypass the earlier
single-common-face assembly hypotheses without depending on one saturated
face. The next useful target is an overlapping pair with different
port menus, rather than further increasing edge count on this symmetric pair.

    python replay-nonfacial-overlap.py
